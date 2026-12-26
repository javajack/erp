---
title: "H-PAY-SLIP: rules 251 to 373"
description: "Rule catalogue for Salary structures, components and salary slip calculation, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Salary structures, components and salary slip calculation](/kb/payroll/h-pay-slip/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-slip-251"></a>

### H-PAY-SLIP-251 · Attendance-based loss

`calculation` · trigger `validate` · applies to Salary Slip · confidence high

Outside preview, Attendance mode reads submitted employee absences, half days and leave from slip start through actual end. Skip half days and leave with a named type outside the unpaid or partial-pay map. Unless both holiday settings allow marks, ignore full-holiday absences, half days and leave whose type excludes holidays. A mapped half day adds one minus the half-day wage share to unpaid days, with no further holiday reduction. Mapped leave adds one day or 0.5 on a half holiday. Multiply either leave weight by one minus the numeric paid fraction for partially paid types. Absences separately add one or 0.5 respectively. Half holidays are distinguished only when holidays are excluded.

**Conditions**

- The payroll basis must be Attendance outside preview.
- The half-day wage share defaults to 0.5 if its converted value is falsy.
- Only mapped leave contributes unpaid days.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.

**Refused when**

- A surviving absence with a nonempty unmapped leave type fails the direct type lookup.

**Edge cases**

- A Half Day record without a leave type adds nothing here; absent half days are counted separately ([H-PAY-SLIP-240](/kb/rules/h-pay-slip-2/#h-pay-slip-240)).
- A half day of leave is not reduced further on a half holiday.
- On a full holiday, leave of a type that includes holidays still counts even when marked holiday attendance is ignored.

**Formula**

unpaid = sum of weighted leave. Absent = sum of day fractions on absence rows.

**Evidence** [salary_slip.py L873–894](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L873-L894) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L802–813](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L802-L813) `SalarySlip.get_leave_type_map`; [salary_slip.py L815–834](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L815-L834) `SalarySlip.get_employee_attendance`; [salary_slip.py L846–849](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L846-L849) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L805–811](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L805-L811) `SalarySlip.get_leave_type_map._get_leave_type_map`; [salary_slip.py L836–871](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L836-L871) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`; [salary_slip.py L507–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L507-L515) `SalarySlip.get_working_days_details`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_attendance`, `TestSalarySlip.test_partially_paid_leave_lwp_is_consistent_across_payroll_based_on`, `TestSalarySlip.test_absent_on_half_day_holiday`, `TestSalarySlip.test_half_day_absent_on_half_day_holiday`, `TestSalarySlip.test_half_day_lwp_on_half_day_holiday`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-252"></a>

### H-PAY-SLIP-252 · Submit salary

`state` · trigger `on_submit` · applies to Salary Slip · confidence high

On submission, a slip with `net_pay` below zero is refused before anything else; zero is allowed. Otherwise the slip writes its current status to the database, sets the `salary_slip` link of every timesheet on the slip to this slip (recomputing each timesheet’s status and saving it) and requests the loan repayment entries (rule [H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)).

**Conditions**

- The slip is being submitted.

**Steps**

1. Refuse negative net pay.
2. Store the slip status.
3. Link the timesheets to the slip.
4. Create the loan repayment entries.
5. Handle email delivery, award status and benefit ledger entries ([H-PAY-SLIP-253](/kb/rules/h-pay-slip-3/#h-pay-slip-253), [H-PAY-SLIP-254](/kb/rules/h-pay-slip-3/#h-pay-slip-254), [H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255)).

**Refused when**

- A negative net must be corrected before submission.

**Edge cases**

- The stored status is Withheld when a salary withholding is linked, otherwise Submitted.

**Evidence** [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`; [salary_slip.py L2355–2368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2355-L2368) `SalarySlip.update_status`; [salary_slip.py L290–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L290-L299) `SalarySlip.get_status`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-253"></a>

### H-PAY-SLIP-253 · Automatic delivery

`automation` · trigger `on_submit` · applies to Salary Slip · confidence high

On submission, after the net pay check and the loan processing, the slip emails itself to the employee only when the run is neither a payroll entry run (`via_payroll_entry`) nor a patch (`in_patch`) and the integer value of the Payroll Settings field `email_salary_slip_to_employee` is nonzero. Payroll Entry handles delivery for the slips it submits, gated by its own reading of the setting.

**Conditions**

- Net pay is not negative.
- Both run flags are off and the delivery setting is on.

**Settings**

- Payroll Settings `email_salary_slip_to_employee` enables automatic delivery.

**Evidence** [salary_slip.py L202–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L202-L210) `SalarySlip.on_submit`; [payroll_entry.py L358–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L358-L361) `PayrollEntry.email_salary_slip`; [payroll_entry.py L1840–1842](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1840-L1842) `submit_salary_slips_for_employees`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestSalarySlip.test_email_salary_slip`, `TestSalarySlip.test_email_salary_slip_with_email_template`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-254"></a>

### H-PAY-SLIP-254 · Settle related awards

`state` · trigger `on_submit, on_cancel` · applies to Salary Slip · confidence high

Find submitted Additional Salary for this employee dated inclusively within the slip with a Gratuity or Leave Encashment reference. Update referenced status only for names linked by an earning. Use Paid for a submitted slip and Unpaid otherwise. No matches do nothing.

**Conditions**

- Find submitted Additional Salary for this employee dated inclusively within the slip with a Gratuity or Leave Encashment reference.
- Update referenced status only for names linked by an earning.
- Use Paid for a submitted slip and Unpaid otherwise.

**Steps**

1. Find submitted Additional Salary for this employee dated inclusively within the slip with a Gratuity or Leave Encashment reference.
2. Update referenced status only for names linked by an earning.
3. Use Paid for a submitted slip and Unpaid otherwise.
4. No matches do nothing.

**Edge cases**

- A recurring Additional Salary has no payroll date and is therefore not found by this search.
- The status is written directly to the database; cancelling the slip sets Unpaid without checking other payments of the award.

**Evidence** [salary_slip.py L212–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L212-L234) `SalarySlip.update_payment_status_for_gratuity_and_leave_encashment`

---

<a id="h-pay-slip-255"></a>

### H-PAY-SLIP-255 · Benefit posting

`posting` · trigger `on_submit, on_cancel` · applies to Salary Slip · confidence high

Only for staged components insert one Employee Benefit Ledger record each with employee identity, company, posting date, slip, period, component, amount, transaction type, remarks and yearly and flexible values defaulting to zero. Flexible flag equal to one attaches the benefit parent as assignment for Employee Benefit Detail or application otherwise. For those rows fill a falsy yearly value from matching parent and component amount or zero. Cancellation deletes all rows keyed by slip. The row is inserted without bypassing permissions, and the shipped Employee Benefit Ledger definition grants `create` to no role, so by code reading only the user Administrator passes the insert unless the site adds a custom permission.

**Conditions**

- Only for staged components insert one Employee Benefit Ledger record each with employee identity, company, posting date, slip, period, component, amount, transaction type, remarks and yearly and flexible values defaulting to zero.
- Flexible flag equal to one attaches the benefit parent as assignment for Employee Benefit Detail or application otherwise.
- For those rows fill a falsy yearly value from matching parent and component amount or zero.
- Cancellation deletes all rows keyed by slip.

**Steps**

1. Only for staged components insert one Employee Benefit Ledger record each with employee identity, company, posting date, slip, period, component, amount, transaction type, remarks and yearly and flexible values defaulting to zero.
2. Flexible flag equal to one attaches the benefit parent as assignment for Employee Benefit Detail or application otherwise.
3. For those rows fill a falsy yearly value from matching parent and component amount or zero.
4. Cancellation deletes all rows keyed by slip.

**Refused when**

- A ledger component other than Earning is refused.
- The submitting user lacks `create` permission on Employee Benefit Ledger: the insert raises a permission error and the submission fails.

**Open questions**

- Whether real sites grant `create` on Employee Benefit Ledger through custom permissions; this was established by reading code, not by running it.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Payout records consumption. | Accrual records entitlement. | Use each staged amount unchanged. | Delete rows by slip. |

**Evidence** [salary_slip.py L236–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L236-L244) `SalarySlip.create_benefits_ledger_entry`; [employee_benefit_ledger.py L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L11-L18) `EmployeeBenefitLedger.validate`; [employee_benefit_ledger.py L21–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L21-L73) `create_employee_benefit_ledger_entry`; [salary_slip.py L246–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L250) `SalarySlip.on_cancel`; [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`; [document.py L725–730](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L730) `Document.insert`; [permissions.py L105–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L105-L110) `has_permission`; [employee_benefit_ledger.json L148–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L148-L190) `<module>`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_of_accrual_component_records_no_payout`, `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-256"></a>

### H-PAY-SLIP-256 · Cancel sequence

`state` · trigger `on_cancel` · applies to Salary Slip · confidence high

Cancelling a salary slip stores the Cancelled status, clears the `salary_slip` link of its timesheets (recomputing their status), sets the status of referenced Gratuity or Leave Encashment documents to Unpaid where an earning row links the Additional Salary (rule [H-PAY-SLIP-254](/kb/rules/h-pay-slip-3/#h-pay-slip-254)), deletes this slip’s benefit ledger rows, cancels linked loan repayment entries, removes unsent emails and publishes the update, in that order. The framework then refuses the cancellation if a submitted document still links to the slip, which rolls these changes back.

**Conditions**

- The slip is being cancelled.

**Edge cases**

- A submitted Payroll Correction that references the slip in `salary_slip_reference` is such a link.

**Evidence** [salary_slip.py L246–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L254) `SalarySlip.on_cancel`; [salary_slip.py L290–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L290-L292) `SalarySlip.get_status`; [salary_slip.py L2355–2362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2355-L2362) `SalarySlip.update_status`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [payroll_correction.json L108–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L108-L113) `<module>`; [salary_slip.py L212–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L212-L234) `SalarySlip.update_payment_status_for_gratuity_and_leave_encashment`

**Tests cited** `TestSalarySlip.test_cancel_salary_slip_deletes_unsent_email`, `TestSalarySlip.test_cancel_salary_slip_keeps_sent_email`

---

<a id="h-pay-slip-257"></a>

### H-PAY-SLIP-257 · Withdraw pending delivery

`automation` · trigger `on_cancel, on_trash` · applies to Salary Slip · confidence high

Select only Not Sent email queue records referencing this type and name. If any exist delete recipients by parent first and queue records second. Sent and other statuses remain.

**Conditions**

- Select only Not Sent email queue records referencing this type and name.
- If any exist delete recipients by parent first and queue records second.

**Steps**

1. Select only Not Sent email queue records referencing this type and name.
2. If any exist delete recipients by parent first and queue records second.
3. Sent and other statuses remain.

**Evidence** [salary_slip.py L256–267](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L256-L267) `SalarySlip.delete_unsent_emails`

**Tests cited** `TestSalarySlip.test_cancel_salary_slip_deletes_unsent_email`, `TestSalarySlip.test_cancel_salary_slip_keeps_sent_email`, `TestSalarySlip.test_delete_salary_slip_deletes_unsent_email`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-258"></a>

### H-PAY-SLIP-258 · Employee notification

`automation` · trigger `on_update (insert, save and submit), on_cancel` · applies to Salary Slip · confidence high

After a slip is inserted, saved or submitted, and when it is cancelled, the system looks up the employee’s user. If there is one, it publishes the realtime event for salary slip updates, carrying the employee identifier, to that user only, after the database commit. Without a user nothing is sent.

**Evidence** [salary_slip.py L190–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L190-L191) `SalarySlip.on_update`; [salary_slip.py L269–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L269-L279) `SalarySlip.publish_update`; [salary_slip.py L254–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L254-L254) `SalarySlip.on_cancel`; [document.py L1795–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1799) `Document.run_post_save_methods`

---

<a id="h-pay-slip-259"></a>

### H-PAY-SLIP-259 · Delete slip

`state` · trigger `on_trash` · applies to Salary Slip · confidence high

Without custom naming request reversal of the default series if the deleted name was last. The framework locks the series counter and decrements only on equality. Always delete benefit ledger records by slip and clean up unsent emails.

**Conditions**

- Without custom naming request reversal of the default series if the deleted name was last.
- The framework locks the series counter and decrements only on equality.

**Steps**

1. Without custom naming request reversal of the default series if the deleted name was last.
2. The framework locks the series counter and decrements only on equality.
3. Always delete benefit ledger records by slip and clean up unsent emails.

**Evidence** [salary_slip.py L281–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L281-L288) `SalarySlip.on_trash`; [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`; [naming.py L462–491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L462-L491) `revert_series_if_last`

**Tests cited** `TestSalarySlip.test_delete_salary_slip_deletes_unsent_email`

---

<a id="h-pay-slip-260"></a>

### H-PAY-SLIP-260 · Initialize from timesheet

`integration` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.make_salary_slip_from_timesheet, client` · applies to Salary Slip · confidence high

From a Timesheet, a new unsaved Salary Slip is prepared after checking read permission on that sheet; the optional target argument is ignored. The slip takes the sheet's employee and name, timesheet mode 1, the sheet's start and end dates, its last modification time as posting date, its total hours, and one timesheet row (the later loading step replaces the timesheet rows, rule [H-PAY-SLIP-261](/kb/rules/h-pay-slip-3/#h-pay-slip-261)). The system then looks for the latest-dated assignment of an active submitted structure; without one it refuses. The client offers the action on a submitted Timesheet that has an employee and no slip link, to users who may create slips; the server method itself checks neither the sheet's document state nor an existing link.

**Conditions**

- Require read permission on the source.
- Ignore the optional target and make a fresh slip with employee identity, timesheet mode, dates, modification time as posting date, total hours and one timesheet row.

**Refused when**

- Missing read permission on the Timesheet is refused.
- No active assigned salary structure for the employee is refused.

**Evidence** [salary_slip.py L2708–2718](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2708-L2718) `make_salary_slip_from_timesheet`; [salary_slip.py L2743–2752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2743-L2752) `set_missing_values`; [timesheet.js L5–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/timesheet.js#L5-L20) `<module>`; [salary_slip.py L415–442](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L415-L442) `SalarySlip.check_sal_struct`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-261"></a>

### H-PAY-SLIP-261 · Timesheet structure requirements

`validation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.make_salary_slip_from_timesheet` · applies to Salary Slip · confidence high

The selected structure must be configured for timesheet-based slips and name a wage `salary_component`. Then the slip runs the full employee loading routine (rule [H-PAY-SLIP-388](/kb/rules/h-pay-slip-4/#h-pay-slip-388)) and is returned unsaved. That routine clears the component tables and, since the structure is timesheet-based, replaces the single mapped timesheet row with all of the employee's sheets whose start date falls within the slip dates and whose status is Submitted, Billed or Partially Billed.

**Conditions**

- Runs after a structure has been found.

**Steps**

1. Check the structure's timesheet mode.
2. Check its wage component.
3. Load employee, working day, timesheet and structure data.

**Refused when**

- A structure whose settings cannot be read or that is not timesheet-based is refused.
- A timesheet structure without a wage component is refused.

**Edge cases**

- The source sheet itself drops out if its status is no longer one of the three, for example once it is already paid by another slip.

**Evidence** [salary_slip.py L2709–2712](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2709-L2712) `make_salary_slip_from_timesheet`; [salary_slip.py L2720–2740](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2720-L2740) `make_salary_slip_from_timesheet`; [salary_slip.py L358–385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L358-L385) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L389–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L389-L409) `SalarySlip.set_time_sheet`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-262"></a>

### H-PAY-SLIP-262 · Period index

`data-model` · trigger `on_doctype_update` · applies to Salary Slip · confidence high

On document type update add a composite slip index ordered by employee, start and end date.

**Conditions**

- On document type update add a composite slip index ordered by employee, start and end date.

**Evidence** [salary_slip.py L2786–2787](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2786-L2787) `on_doctype_update`

---

<a id="h-pay-slip-264"></a>

### H-PAY-SLIP-264 · Email worker

`automation` · trigger `called-by:enqueue_email_salary_slips` · applies to Salary Slip · confidence high

The bulk email job loads each named slip in the given order and sends it through the single-slip email routine. It checks neither the slip's document state nor the automatic-email setting. There is no per-slip error handling, so a failure on one slip stops the remaining ones.

**Evidence** [salary_slip.py L2816–2819](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2816-L2819) `email_salary_slips`

---

<a id="h-pay-slip-265"></a>

### H-PAY-SLIP-265 · Optional lending

`integration` · trigger `called-by:SalarySlip.get_emp_and_working_day_details, called-by:SalarySlip.calculate_net_pay, on_submit, on_cancel` · applies to Salary Slip · confidence high

Four slip operations run only when the `lending` application is installed; without it each returns nothing and leaves the slip unchanged. Loading employee details calls the loan interest accrual and demand processing for the employee's loans (rule [H-PAY-SLIP-269](/kb/rules/h-pay-slip-3/#h-pay-slip-269)), even before the slip is saved. Net pay calculation computes loan repayments. Submission of a slip with non-negative net creates repayment entries, and cancellation cancels them. Payroll Entry uses the same guard when it deducts repayments from a bank entry.

**Conditions**

- Each wrapped operation requires Lending in the installed application list.

**Refused when**

- A negative net must be corrected before submission.

**Evidence** [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [salary_slip_loan_utils.py L24–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L25) `set_loan_repayment`; [salary_slip_loan_utils.py L89–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L89-L90) `process_loan_interest_accrual_and_demand`; [salary_slip_loan_utils.py L119–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L120) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L161–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L161-L162) `cancel_loan_repayment_entry`; [salary_slip.py L947–947](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L947-L947) `SalarySlip.calculate_net_pay`; [salary_slip.py L387–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L387-L387) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`; [salary_slip.py L252–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L252-L252) `SalarySlip.on_cancel`; [payroll_entry.py L1152–1154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1154) `PayrollEntry.process_loan_repayments_for_bank_entry`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-266"></a>

### H-PAY-SLIP-266 · Salary-serviced loans

`integration` · trigger `called-by:set_loan_repayment` · applies to Salary Slip · confidence high

Loans serviced through payroll are all submitted Loan records whose applicant is the slip's employee, whose company is the slip's company, which are flagged `repay_from_salary` and whose status is not Closed. The name, loan account, interest income account, product and term-loan flag are read without permission filtering.

**Conditions**

- Read submitted loans for the employee applicant and company flagged for repayment through payroll with status other than Closed.
- Include account, interest income account, product and term flag.

**Edge cases**

- The applicant type is not filtered, and no posting or disbursement date limits the selection.

**Evidence** [salary_slip_loan_utils.py L74–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L74-L86) `_get_loan_details`

---

<a id="h-pay-slip-267"></a>

### H-PAY-SLIP-267 · Populate loan deductions

`defaulting` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip, Salary Slip Loan · confidence medium

With lending enabled zero repayment, interest and principal totals. If there are no supplied rows, calculate each eligible loan’s dues at slip end. Append only nonzero payable amounts with loan, interest, payable principal and loan and interest accounts. Normalize missing rows to an empty list. Eligible loans are submitted Loan records (`docstatus` 1) of the employee and company with `repay_from_salary` set to 1 and a status other than Closed.

**Conditions**

- With lending enabled zero repayment, interest and principal totals.
- If there are no supplied rows, calculate each eligible loan’s dues at slip end.
- Append only nonzero payable amounts with loan, interest, payable principal and loan and interest accounts.
- Normalize missing rows to an empty list.
- The helper runs only with Lending installed and generates rows only when the supplied loan list is empty.

**Steps**

1. With lending enabled zero repayment, interest and principal totals.
2. If there are no supplied rows, calculate each eligible loan’s dues at slip end.
3. Append only nonzero payable amounts with loan, interest, payable principal and loan and interest accounts.
4. Normalize missing rows to an empty list.

**Refused when**

- Loan read denial prevents retrieving amounts.

**Open questions**

- How does the external lending engine allocate arrears, charges and interest across demands?

**Evidence** [salary_slip_loan_utils.py L24–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L51) `set_loan_repayment`; [loan_repayment.py L3232–3267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3232-L3267) `calculate_amounts`; [salary_slip_loan_utils.py L74–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L74-L86) `_get_loan_details`

---

<a id="h-pay-slip-268"></a>

### H-PAY-SLIP-268 · Check and total loan rows

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip, Salary Slip Loan · confidence high

With Lending installed, each net pay calculation resets the slip's total repayment, interest and principal to zero; rows are generated when the slip has none (rule [H-PAY-SLIP-267](/kb/rules/h-pay-slip-3/#h-pay-slip-267)). For every row, dues are recalculated at slip end, which requires read permission on the loan. A row whose `total_payment` exceeds the payable amount is refused; no rounding precedes the comparison. The row's interest, principal and total are then added to the slip totals independently, without checking that interest plus principal equals the total.

**Conditions**

- Only installed Lending runs the helper.
- Each processed row requires access to its loan.

**Refused when**

- A payment above dues identifies the row, loan and permitted amount.
- Loan read denial blocks recalculation.

**Edge cases**

- Existing rows are kept as they are on recalculation: their amounts are only checked, not refreshed, and a loan that appears later is not added while any row exists.
- A user can lower a row's total while its interest and principal stay unchanged.

**Formula**

loan deduction = sum of row payments

**Evidence** [salary_slip_loan_utils.py L53–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L53-L71) `set_loan_repayment`; [loan_repayment.py L3232–3244](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3232-L3244) `calculate_amounts`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L24–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L25) `set_loan_repayment`; [salary_slip.py L947–947](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L947-L947) `SalarySlip.calculate_net_pay`; [salary_slip_loan_utils.py L28–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L28-L35) `set_loan_repayment`

---

<a id="h-pay-slip-269"></a>

### H-PAY-SLIP-269 · Loan demand compatibility

`automation` · trigger `called-by:SalarySlip.get_emp_and_working_day_details` · applies to Salary Slip · confidence medium

When lending is installed and eligible loans exist, process only term loans. If Loan Demand exists accrue interest then process daily demands by slip end, product and loan. Otherwise invoke legacy term accrual with those keys.

**Conditions**

- When lending is installed and eligible loans exist, process only term loans.
- If Loan Demand exists accrue interest then process daily demands by slip end, product and loan.
- Otherwise invoke legacy term accrual with those keys.

**Steps**

1. When lending is installed and eligible loans exist, process only term loans.
2. If Loan Demand exists accrue interest then process daily demands by slip end, product and loan.
3. Otherwise invoke legacy term accrual with those keys.

**Open questions**

- Does the installed lending version provide the legacy routine on sites without Loan Demand?

**Evidence** [salary_slip_loan_utils.py L89–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L89-L116) `process_loan_interest_accrual_and_demand`

---

<a id="h-pay-slip-270"></a>

### H-PAY-SLIP-270 · Repayment account

`defaulting` · trigger `called-by:make_loan_repayment_entry` · applies to Salary Slip · confidence high

The payroll payable account for a slip is the `payroll_payable_account` of its Payroll Entry when the slip is linked to a run, even if that value is empty; only without a run is it the company's `default_payroll_payable_account`. Loan repayment creation uses the lending helper's version, with uncached reads; a second version in the slip module has the same precedence with cached reads.

**Conditions**

- With a payroll entry take its payable account even if empty.
- Only without an entry take the company default.

**Steps**

1. With a payroll entry take its payable account even if empty.
2. Only without an entry take the company default.
3. The slip helper uses cached reads and the lending helper uses ordinary reads.

**Settings**

- Company `default_payroll_payable_account` supplies the standalone account.

**Edge cases**

- The slip module's own helper with cached reads has no caller in the cited code; repayment creation uses the lending helper.

**Evidence** [salary_slip_loan_utils.py L172–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L172-L180) `get_payroll_payable_account`; [salary_slip.py L2654–2664](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2654-L2664) `get_payroll_payable_account`

---

<a id="h-pay-slip-271"></a>

### H-PAY-SLIP-271 · Submit loan repayments

`posting` · trigger `on_submit, on_cancel` · applies to Salary Slip, Salary Slip Loan · confidence medium

On submission of a slip with non-negative net pay and Lending installed, each loan row with a nonzero `total_payment` creates a Normal Repayment: it is inserted, saved and submitted with the loan, employee, company, product, the row's interest, principal and total (no conversion), the slip posting date, the slip end date as value date (today if missing), the payroll payable account and the employee-wise accounting setting. Lending's validation then replaces the posting date with the current time, recalculates dues at the value date and allocates the payment, so the slip's posting date does not become the ledger date. When employee-wise accounting is off the party requirement is waived around submission and reset to false afterwards. The repayment name is stored on the loan row. Cancelling the slip cancels every linked repayment, whatever its amount.

**Conditions**

- Both operations require installed Lending.
- Creation requires a nonnegative slip and a truthy row payment.
- Cancellation requires a repayment link.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` controls party handling.
- Company `default_payroll_payable_account` supplies the standalone account.

**Refused when**

- A negative net pay is refused before any repayment is created.
- Lending refuses a repayment whose paid amount is zero.
- Lending refuses a normal repayment above the payable amount when the loan product validates normal repayments.
- Lending refuses a waiver above the overdue amount (not reached for Normal Repayment).

**Edge cases**

- The link on the loan row is not cleared on cancellation.

**Porting notes**

- A failure during submission can bypass the reset of the party waiver flag.
- The repayment is validated more than once (insert, save and submit).

**Open questions**

- Which further general ledger splits apply for penalty or charge allocations of a lending product?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| loan | Supply the payroll payable account to Lending. | Lending allocates the loan settlement. | Pass total payment, interest and principal without conversion. | Cancel each linked Loan Repayment. |

**Evidence** [salary_slip_loan_utils.py L119–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L158) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L161–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L161-L169) `cancel_loan_repayment_entry`; [loan_repayment.py L2750–2786](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2750-L2786) `create_repayment_entry`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`; [salary_slip.py L252–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L252-L252) `SalarySlip.on_cancel`; [salary_slip_loan_utils.py L172–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L172-L180) `get_payroll_payable_account`; [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`; [loan_repayment.py L119–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L119-L126) `LoanRepayment.validate`; [loan_repayment.py L152–164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L152-L164) `LoanRepayment.validate`; [loan_repayment.py L1105–1133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1105-L1133) `LoanRepayment.validate_amount`

**Tests cited** `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_value_date_for_future_payroll`

**Audit** round 2 (before the re-read): inaccurate

---

<a id="h-pay-slip-272"></a>

### H-PAY-SLIP-272 · Period factors

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

With a payroll period, net calculation passes the employee, slip dates, frequency, period and both cached employment dates and stores only the remaining factor. Without a period it leaves that field unchanged. The helper reloads employment dates only if both are absent. Total uses the original period, while remaining runs from slip start through the earlier of relief and period end. A later joining date changes only an unused local start. This caller leaves day dependence off, so Monthly uses month counts even on a prorated slip. Other frequencies or explicit day dependence divide inclusive interval days by inclusive slip days.

**Conditions**

- Only slips with a period refresh the remaining factor.
- Monthly uses month counts when day dependence is off.
- Only earlier relief shortens the remaining interval.

**Steps**

1. Resolve the period and employment inputs.
2. Choose the month or day calculation for the original and remaining intervals.
3. Store only the remaining factor.

**Formula**

Months equal 12 times the year difference plus the month difference, plus one when the ending day is at least the starting day. The day factor equals inclusive interval days divided by inclusive slip days.

**Evidence** [salary_slip.py L928–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L928-L937) `SalarySlip.calculate_net_pay`; [payroll_period.py L99–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L137) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`; [salary_slip.py L102–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L102-L107) `SalarySlip.joining_date`; [salary_slip.py L110–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L110-L115) `SalarySlip.relieving_date`; [payroll_period.py L99–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L115) `get_period_factor`; [payroll_period.py L137–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L137-L137) `get_period_factor`

**Tests cited** `TestSalarySlip.test_tax_period_for_mid_month_payroll_period`, `TestSalarySlip.test_tax_in_relieving_month_when_tax_depends_on_payment_days`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-273"></a>

### H-PAY-SLIP-273 · Net calculation order

`automation` · trigger `called-by:SalarySlip.validate, called-by:SalarySlip.process_salary_structure, called-by:SalarySlip.process_salary_based_on_working_days, called-by:SalarySlip.get_future_period_non_taxable_earnings` · applies to Salary Slip · confidence high

After the period step, calculate earnings only with a structure. Always total day-adjusted earnings and round numeric gross times the numeric exchange rate at base gross precision. Calculate deductions only with a structure, then request loan processing gated by installed Lending and regional deductions. Calculate structure employer contributions if a structure exists and then invoke regional employer contributions regardless. These contributions are separate from gross, deductions and net, so employer contribution rows never change net pay. Normalize row precision, set net and compute the tax breakdown unless explicitly skipped. Regional hooks default to no action without a matching override. Gross pay and total deduction skip rows marked `do_not_include_in_total`.

**Conditions**

- Only structure component passes need a structure.
- Gross, loan and regional calls run independently of that check.
- The breakdown is requested by default and returns immediately without a period.
- Loan processing requires Lending to be installed.

**Settings**

- The `regional_overrides` hook supplies region-dependent adjustments.
- The company flag selects company country, otherwise the country flag or system country determines the region.

**Porting notes**

- Gross is computed before the final row precision pass. The interactive total endpoint follows different inclusion rules.
- The pinned sources register no regional override for either of the two slip hooks.

**Evidence** [salary_slip.py L920–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L920-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L939–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L939-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L966–968](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L966-L968) `SalarySlip.apply_regional_deductions`; [salary_slip.py L971–973](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L971-L973) `SalarySlip.apply_regional_employer_contributions`; [__init__.py L18–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L18-L54) `allow_regional`; [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay.set_gross_pay_and_base_gross_pay`; [salary_slip.py L928–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L928-L937) `SalarySlip.calculate_net_pay`; [salary_slip.py L975–982](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L982) `SalarySlip.set_net_pay`; [salary_slip.py L1065–1067](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1067) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`; [salary_slip.py L151–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L151-L152) `SalarySlip.validate`; [salary_slip.py L2375–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2375-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2389–2390](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2389-L2390) `SalarySlip.process_salary_based_on_working_days`; [salary_slip.py L1150–1154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1150-L1154) `SalarySlip.get_future_period_non_taxable_earnings`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L24–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L26) `<module>`; [salary_slip.py L2301–2303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2301-L2303) `SalarySlip.get_component_totals`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`, `TestSalarySlipEmployerContributions.test_employer_contributions_populated_on_slip`, `TestSalarySlipEmployerContributions.test_employer_contribution_not_in_taxable_ctc`, `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`

---

<a id="h-pay-slip-274"></a>

### H-PAY-SLIP-274 · Component sums

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

The slip sums each requested table from zero, skipping rows excluded from totals. Gross uses earnings with day adjustment enabled and takes the first value of each adjusted pair. The deduction call leaves that option off and rounds stored amounts individually to row precision. Neither call rounds the aggregate here.

**Conditions**

- The row must participate in totals.
- Only the gross call requests day adjustment.

**Edge cases**

- Gross re-runs the payment-day calculation on every included earning, including arrear, payroll correction, benefit claim and accrual rows whose stored amount was not adjusted, so gross can differ from the sum of the stored row amounts.
- The flag that excludes a row from accounts plays no part in these totals.

**Porting notes**

- Gross calculation can reapply the payment-day helper even to rows whose update initially skipped it.

**Formula**

total = sum of included adjusted or precision-rounded amounts

**Evidence** [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L975–982](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L982) `SalarySlip.set_net_pay`; [salary_slip.py L1904–1913](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1904-L1913) `SalarySlip.update_component_row`

**Tests cited** `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`, `TestSalaryStructure.test_amount_totals`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-275"></a>

### H-PAY-SLIP-275 · Final net and conversions

`calculation` · trigger `called-by:SalarySlip.set_net_pay` · applies to Salary Slip · confidence high

The slip sums included deductions at individual row precisions and rounds their sum times exchange rate at base deduction precision. It subtracts numeric deductions and loan repayment from gross. Round net to whole units for the slip total. Separately multiply unrounded net by the rate, round to base net precision, then round that base net to whole units and apply base net precision again. Convert and round the hourly rate at base hourly precision only for a truthy rate. Finally refresh both amounts in words.

**Conditions**

- Excluded deductions are skipped.
- Only a truthy hourly rate updates the base rate.

**Settings**

- Payroll Settings `disable_rounded_total` selects unrounded amounts for wording.

**Edge cases**

- The `net_pay` value itself is not rounded to any precision here.
- Rounded totals are computed whether or not rounded totals are disabled.
- A negative net is allowed at this step and refused only at submission.

**Formula**

net = gross − deductions − loan repayment. Base net = round(net × exchange rate, base net precision).

**Evidence** [salary_slip.py L975–990](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L990) `SalarySlip.set_net_pay`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [data.py L1242–1247](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1247) `rounded`; [salary_slip.py L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L182-L188) `SalarySlip.set_net_total_in_words`; [salary_slip.py L315–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L315-L316) `SalarySlip.is_rounding_total_disabled`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`, `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`, `TestSalaryStructure.test_amount_totals`

---

<a id="h-pay-slip-276"></a>

### H-PAY-SLIP-276 · Written pay

`defaulting` · trigger `called-by:SalarySlip.set_net_pay, SalarySlip.set_base_totals` · applies to Salary Slip · confidence high

Whenever totals are set, the slip writes the amount in words in two currencies: `total_in_words` in the slip currency and `base_total_in_words` in the company currency. It uses `net_pay` and `base_net_pay` when rounded totals are disabled, and `rounded_total` and `base_rounded_total` otherwise.

**Settings**

- Payroll Settings `disable_rounded_total` selects unrounded amounts for wording.

**Evidence** [salary_slip.py L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L182-L188) `SalarySlip.set_net_total_in_words`; [salary_slip.py L315–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L315-L316) `SalarySlip.is_rounding_total_disabled`; [salary_slip.py L315–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L315-L316) `SalarySlip.is_rounding_total_disabled`; [salary_slip.py L2410–2416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2410-L2416) `SalarySlip.set_base_totals`; [salary_slip.py L990–990](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L990-L990) `SalarySlip.set_net_pay`

---

<a id="h-pay-slip-277"></a>

### H-PAY-SLIP-277 · Numeric conversion

`calculation` · trigger `called-by:SalarySlip.set_net_pay` · applies to Salary Slip · confidence high

Float conversion strips commas from text, returns zero for null or ordinary conversion failure and rounds only for a supplied precision. Direct rounding defaults to whole units and converts precision to integer with zero fallback. An explicit method takes priority over the system choice, then legacy banker’s rounding applies. The slip rounds net to whole units. Independently it multiplies unrounded numeric net by the numeric exchange rate and rounds to base net precision. It rounds that base net to whole units and applies base net precision again.

**Conditions**

- A non-null precision triggers rounding during float conversion.
- Direct rounding uses the method argument only if truthy.

**Settings**

- System Settings `rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Unknown methods raise an invalid rounding error even through float conversion.

**Formula**

Slip rounded total = whole-unit net. Base net = round(net × exchange rate, base net precision). Base rounded total = round(whole-unit base net, base net precision).

**Evidence** [salary_slip.py L983–985](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L983-L985) `SalarySlip.set_net_pay`; [data.py L1123–1162](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1162) `flt`; [data.py L1242–1261](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1261) `rounded`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-278"></a>

### H-PAY-SLIP-278 · Rounding mechanics

`calculation` · trigger `called-by:SalarySlip.set_net_pay` · applies to Salary Slip · confidence high

Legacy banker rounding scales by ten to the precision, rounds to 8 decimals, then rounds integral ties to even at zero precision or toward positive infinity otherwise. Banker rounding works on scaled magnitude rounded to 12 decimals, using even ties within a strict epsilon of half when epsilon is below half, otherwise nearest even. Restore sign and undo scaling. Commercial rounding adds one signed floating spacing before ordinary rounding, except for finite values with spacing at least a quarter step where exact decimal half-up applies. Both modern branches return zero for zero.

**Conditions**

- Legacy banker rounding scales by ten to the precision, rounds to 8 decimals, then rounds integral ties to even at zero precision or toward positive infinity otherwise.
- Banker rounding works on scaled magnitude rounded to 12 decimals, using even ties within a strict epsilon of half when epsilon is below half, otherwise nearest even.
- Commercial rounding adds one signed floating spacing before ordinary rounding, except for finite values with spacing at least a quarter step where exact decimal half-up applies.
- Both modern branches return zero for zero.

**Steps**

1. Legacy banker rounding scales by ten to the precision, rounds to 8 decimals, then rounds integral ties to even at zero precision or toward positive infinity otherwise.
2. Banker rounding works on scaled magnitude rounded to 12 decimals, using even ties within a strict epsilon of half when epsilon is below half, otherwise nearest even.
3. Restore sign and undo scaling.
4. Commercial rounding adds one signed floating spacing before ordinary rounding, except for finite values with spacing at least a quarter step where exact decimal half-up applies.
5. Both modern branches return zero for zero.

**Formula**

banker epsilon = scaled magnitude × two raised to negative 52

**Evidence** [salary_slip.py L983–985](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L983-L985) `SalarySlip.set_net_pay`; [data.py L1263–1338](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1338) `_round_away_from_zero`

---

<a id="h-pay-slip-279"></a>

### H-PAY-SLIP-279 · Component passes

`automation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

Reset accrued benefits and staged ledger items on the earnings pass. Lazily resolve assignment if its attribute is absent and cache its document and evaluated rows for reuse. Add structure rows first. Employer contributions stop there. Otherwise add extra pay, then benefits for earnings or tax for deductions.

**Conditions**

- Reset accrued benefits and staged ledger items on the earnings pass.
- Lazily resolve assignment if its attribute is absent and cache its document and evaluated rows for reuse.
- Otherwise add extra pay, then benefits for earnings or tax for deductions.

**Steps**

1. Reset accrued benefits and staged ledger items on the earnings pass.
2. Lazily resolve assignment if its attribute is absent and cache its document and evaluated rows for reuse.
3. Add structure rows first.
4. Employer contributions stop there.
5. Otherwise add extra pay, then benefits for earnings or tax for deductions.

**Porting notes**

- The assignment document and evaluated rows stay cached on the slip object, so repeated calculations on one object reuse them even if the assignment changed in between.
- Only the earnings pass resets the accrued benefit and staging lists.

**Evidence** [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1278–1283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1278-L1283) `SalarySlip._set_evaluated_components`; [salary_slip.py L1285–1292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1285-L1292) `SalarySlip._get_ssa_doc`

**Tests cited** `TestSalarySlipEmployerContributions.test_employer_contributions_populated_on_slip`, `TestSalarySlipEmployerContributions.test_no_additional_salary_leaks_into_employer_contributions`, `TestSalarySlipEmployerContributions.test_employer_contributions_reset_on_reload`

---

<a id="h-pay-slip-280"></a>

### H-PAY-SLIP-280 · Slip expression scopes

`defaulting` · trigger `called-by:SalarySlip.add_structure_components, SalarySlip.calculate_variable_tax` · applies to Salary Slip · confidence high

The evaluation context is rebuilt for each table pass. It starts from zero for every component abbreviation, then new-document defaults of Salary Slip, then the assignment fields, then the employee fields, each overriding the earlier. The slip’s own fields except `ctc` are laid over these. A shallow copy becomes the default-amount context. Finally, for existing earnings, deductions and employer contribution rows, each abbreviation is set to the default amount in the default context and to the amount in the actual context, or zero.

**Evidence** [salary_slip.py L1294–1298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1294-L1298) `SalarySlip.add_structure_components`; [salary_slip.py L1381–1404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1381-L1404) `SalarySlip.get_data_for_eval`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`; [utils.py L99–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L99-L115) `get_component_eval_context`

**Tests cited** `TestSalarySlip.test_component_amount_dependent_on_another_payment_days_based_component`, `TestSalarySlip.test_component_default_amount_against_statistical_component`, `TestSalarySlip.test_ctc_in_statistical_component_formula`

---

<a id="h-pay-slip-281"></a>

### H-PAY-SLIP-281 · Slip expression result

`calculation` · trigger `called-by:SalarySlip.add_structure_component, SalarySlip.get_amount_from_formula and the default amount calculation` · applies to Salary Slip · confidence high

The slip evaluates a component row with its own copy of the allowed functions. If the row has a condition that evaluates false, no amount is returned. Otherwise the fixed `amount` is used unless `amount_based_on_formula` is set and a formula is present; then the formula result is converted to a number rounded to the row’s `precision` with the system rounding method (legacy banker’s rounding when unset). An empty or unconvertible result becomes zero. A nonzero result is stored under the row abbreviation for later rows, while zero is returned without being stored.

**Conditions**

- Otherwise use the fixed amount unless formula mode and text are both present, then evaluate at carried precision.
- Write a truthy result to the abbreviation and return even a zero result.

**Refused when**

- A name in the condition or formula cannot be resolved.
- The condition or formula has a syntax error.
- Any other evaluation failure; each message names the parent document, the row number and the error.

**Edge cases**

- A row without a carried precision is not rounded.
- Projection of future exempted deductions also uses this evaluation, with shifted dates.

**Formula**

amount = round(formula result, row precision) when formula mode applies, else the fixed amount

**Evidence** [salary_slip.py L79–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L79-L81) `SalarySlip.__init__`; [salary_slip.py L1406–1417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1406-L1417) `SalarySlip.eval_condition_and_formula`; [salary_slip.py L1418–1440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1418-L1440) `SalarySlip.eval_condition_and_formula`; [salary_slip.py L1211–1217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1211-L1217) `SalarySlip.compute_annual_deductions_before_tax_calculation`; [salary_slip.py L1244–1247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1244-L1247) `SalarySlip.get_amount_from_formula`; [salary_slip.py L1370–1370](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1370-L1370) `SalarySlip.add_structure_component`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1259](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1259) `rounded`; [utils.py L161–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L161-L178) `throw_error_message`

**Tests cited** `TestSalarySlip.test_component_condition_based_on_leave_without_pay`, `TestSalarySlip.test_component_amount_dependent_on_another_payment_days_based_component`, `TestSalarySlipSafeEval.test_safe_eval_for_salary_slip`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-282"></a>

### H-PAY-SLIP-282 · Slip evaluation errors

`validation` · trigger `called-by:SalarySlip.eval_condition_and_formula (structure rows, default amounts and projections)` · applies to Salary Slip · confidence high

When evaluating a row’s condition or formula fails, the slip stops with a message that names the parent document, its row number and the underlying error. Unresolved names, syntax errors and all other failures carry different titles and hints.

**Conditions**

- A name, syntax or other evaluation exception has occurred.

**Refused when**

- A name used in the condition or formula is unknown.
- The condition or formula has a syntax error.
- Any other evaluation failure occurs.

**Evidence** [salary_slip.py L1419–1440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1419-L1440) `SalarySlip.eval_condition_and_formula`; [utils.py L161–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L161-L178) `throw_error_message`

---

<a id="h-pay-slip-283"></a>

### H-PAY-SLIP-283 · Statistical and accrual context

`calculation` · trigger `called-by:SalarySlip.add_structure_components` · applies to Salary Slip · confidence high

In timesheet mode the designated wage component is skipped here. For a statistical or accrual row no pay row is added by this branch: the floating full-cycle result, or zero when the condition fails, is written under the component abbreviation in the default context, and a nonzero result has also been written to the actual context by the evaluator, with or without day dependence. A day-dependent row then scales the result by payment days over the integer working days, using zero when the original working count is falsy, and writes the value rounded at the row precision to the actual context. The scaled value before that rounding is what accrual staging uses. Staging happens only for an accrual component in earnings whose condition produced a non-null result; rule [H-PAY-SLIP-284](/kb/rules/h-pay-slip-3/#h-pay-slip-284) states what is written.

**Conditions**

- Only statistical or accrual rows enter this branch.
- Scaling requires day dependence.
- Accrual staging requires an accrual component, the earnings pass, a non-null original evaluation and the slip having the benefit staging list; a statistical row that is not an accrual component is never staged.

**Refused when**

- A truthy fractional working count that truncates to zero causes division by zero.

**Porting notes**

- A positive fractional denominator below one truncates to zero.

**Formula**

adjusted value = evaluation × payment days ÷ integer working days

**Evidence** [salary_slip.py L1300–1327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1300-L1327) `SalarySlip.add_structure_component`; [salary_slip.py L1328–1351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1328-L1351) `SalarySlip.add_structure_component`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [salary_slip.py L1406–1417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1406-L1417) `SalarySlip.eval_condition_and_formula`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSalarySlip.test_do_not_show_statistical_component_in_slip`, `TestSalarySlip.test_statistical_component_based_on_payment_days`, `TestSalarySlip.test_component_default_amount_against_statistical_component`, `TestSalaryStructureAssignment.test_get_evaluated_components_excludes_timesheet_wage`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="h-pay-slip-284"></a>

### H-PAY-SLIP-284 · Stage structure accrual

`state` · trigger `called-by:SalarySlip.add_structure_components` · applies to Salary Slip · confidence high

For an earnings row of an accrual component whose condition produced a non-null result, on a slip that has the benefit staging list (`benefit_ledger_components`), the slip appends a row to `accrued_benefits` with the component and the adjusted amount, even when the amount is zero. It also stages a benefit ledger entry with the component and amount, `is_accrual` 1, `transaction_type` Accrual, `flexible_benefit` 0 and a fixed remark saying the accrual component came from the salary structure. Other statistical rows stage nothing.

**Conditions**

- Accrual component, earnings pass, non-null evaluation and existing staging list.

**Steps**

1. Append the component and amount to `accrued_benefits`.
2. Stage the Accrual entry for writing on submission (rule [H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255)).

**Evidence** [salary_slip.py L1313–1316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1313-L1316) `SalarySlip.add_structure_component`; [salary_slip.py L1328–1351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1328-L1351) `SalarySlip.add_structure_component`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-285"></a>

### H-PAY-SLIP-285 · Ordinary row admission

`defaulting` · trigger `called-by:SalarySlip.add_structure_components` · applies to Salary Slip · confidence high

Outside statistical and accrual handling, accept a truthy result, a non-null formula-mode result, or a non-null result when zero removal is off and the abbreviation currently has no value. Otherwise skip the update. Prefer the assignment default unless its condition failed, then reevaluate against default data. Record that default and pass it with the actual amount and zero policy to the row updater.

**Conditions**

- Outside statistical and accrual handling, accept a truthy result, a non-null formula-mode result, or a non-null result when zero removal is off and the abbreviation currently has no value.
- Otherwise skip the update.
- Prefer the assignment default unless its condition failed, then reevaluate against default data.
- Record that default and pass it with the actual amount and zero policy to the row updater.

**Steps**

1. Outside statistical and accrual handling, accept a truthy result, a non-null formula-mode result, or a non-null result when zero removal is off and the abbreviation currently has no value.
2. Otherwise skip the update.
3. Prefer the assignment default unless its condition failed, then reevaluate against default data.
4. Record that default and pass it with the actual amount and zero policy to the row updater.

**Settings**

- Salary Component `remove_if_zero_valued` controls retention.

**Edge cases**

- When a result is not admitted, for example because the condition became false, a row already on the slip is left unchanged; only employee detail loading empties the tables.
- An admitted row with zero amount and zero default is still not appended when zero removal is on.

**Evidence** [salary_slip.py L1352–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1352-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1313–1316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1313-L1316) `SalarySlip.add_structure_component`; [salary_slip.py L1861–1862](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1861-L1862) `SalarySlip.update_component_row`; [salary_slip.py L361–365](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L361-L365) `SalarySlip.get_emp_and_working_day_details`

**Tests cited** `TestSalarySlip.test_default_amount`, `TestSalarySlip.test_zero_value_component`, `TestSalarySlip.test_salary_component_for_payment_days_zero`

---

<a id="h-pay-slip-286"></a>

### H-PAY-SLIP-286 · Component master flags for a slip row

`integration` · trigger `called-by:SalarySlip.add_additional_salary_components, SalarySlip.add_tax_components, SalarySlip.calculate_variable_tax, SalarySlip.add_current_period_employee_benefits, SalarySlip.add_earning_for_hourly_wages` · applies to Salary Slip · confidence high

When the slip has to build a row for a component that did not come from the structure (additional pay, calculated tax, flexible benefit payout or the timesheet wage), it reads the Salary Component through a cached query. It returns the name as `salary_component`, the abbreviation as `abbr`, and the payment-day dependence, both exclusion flags, taxable, flexible benefit, variable tax, accrual and tax exemption flags. The lookup returns neither `deduct_full_tax_on_selected_payroll_date`, `statistical_component` nor `remove_if_zero_valued`, so rows built from it carry no immediate-tax choice of their own.

**Conditions**

- The query is cached per component.

**Evidence** [salary_slip.py L2632–2651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2632-L2651) `get_salary_component_data`; [salary_slip.py L469–477](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L469-L477) `SalarySlip.add_earning_for_hourly_wages`; [salary_slip.py L1484–1502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1484-L1502) `SalarySlip.add_current_period_employee_benefits`; [salary_slip.py L1750–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1750-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1957–1965](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1957-L1965) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1897–1899](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1897-L1899) `SalarySlip.update_component_row`; [salary_slip.py L1661–1667](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1661-L1667) `SalarySlip.add_additional_salary_components`; [salary_slip.py L1316–1320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1316-L1320) `SalarySlip.add_structure_component`

---

<a id="h-pay-slip-287"></a>

### H-PAY-SLIP-287 · Match a row

`integration` · trigger `called-by:SalarySlip.update_component_row (from structure rows, additional pay, tax, flexible benefit payouts and the timesheet wage)` · applies to Salary Slip · confidence high

For a structure update the first unlinked row for the same component in the target table wins. With Additional Salary, choose the first same-component row linked to that document or, only for overwrite, an unlinked row. Neither kind of match has priority over an earlier eligible row. Leave the selection empty if none qualifies.

**Conditions**

- The component must match in the target group.
- Only the additional pay caller supplies a linked record on these paths.

**Edge cases**

- Additive additional pay only matches a row already linked to the same record, so it otherwise gets its own row beside the structure row.

**Evidence** [salary_slip.py L1825–1845](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1845) `SalarySlip.update_component_row`; [salary_slip.py L1372–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1372-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`

**Tests cited** `TestAdditionalSalary.test_non_recurring_additional_salary`, `TestAdditionalSalary.test_overwrite_salary_structure_amount`

---

<a id="h-pay-slip-288"></a>

### H-PAY-SLIP-288 · Replacement cleanup

`state` · trigger `called-by:SalarySlip.add_additional_salary_components` · applies to Salary Slip · confidence high

When an Additional Salary overwrite reaches the row updater, select the first same-component row that is unlinked or linked to that document. Keep this match, rows of other components, and rows linked to other Additional Salary documents. Remove all other rows for this component before deciding whether to insert or update. The structure caller supplies no Additional Salary, and neither it nor additive pay triggers cleanup.

**Conditions**

- A supplied Additional Salary record must request overwrite.
- Zero overwrites still reach cleanup.

**Evidence** [salary_slip.py L1847–1858](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1847-L1858) `SalarySlip.update_component_row`; [salary_slip.py L1372–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1372-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`; [salary_slip.py L1825–1845](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1845) `SalarySlip.update_component_row`

**Tests cited** `TestAdditionalSalary.test_overwrite_salary_structure_amount`, `TestAdditionalSalary.test_zero_overwrite_sets_structure_amount_to_zero`, `TestAdditionalSalary.test_zero_overwrite_removes_zero_valued_component`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="h-pay-slip-289"></a>

### H-PAY-SLIP-289 · New detail fields

`defaulting` · trigger `called-by:SalarySlip.add_structure_component, SalarySlip.add_additional_salary_components, SalarySlip.add_tax_components, SalarySlip.add_current_period_employee_benefits, SalarySlip.add_earning_for_hourly_wages` · applies to Salary Slip · confidence high

When no match exists, skip insertion only if amount and default are both falsy and zero removal is requested. Otherwise append and copy payment-day dependence, component, abbreviation, both exclusions, accrual, taxable, flexible, variable tax and exemption flags. Existing rows retain their flags.

**Conditions**

- When no match exists, skip insertion only if amount and default are both falsy and zero removal is requested.
- Otherwise append and copy payment-day dependence, component, abbreviation, both exclusions, accrual, taxable, flexible, variable tax and exemption flags.

**Steps**

1. When no match exists, skip insertion only if amount and default are both falsy and zero removal is requested.
2. Otherwise append and copy payment-day dependence, component, abbreviation, both exclusions, accrual, taxable, flexible, variable tax and exemption flags.
3. Existing rows retain their flags.

**Evidence** [salary_slip.py L1860–1877](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1860-L1877) `SalarySlip.update_component_row`; [salary_slip.py L1372–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1372-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`; [salary_slip.py L1825–1845](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1845) `SalarySlip.update_component_row`

**Tests cited** `TestSalarySlip.test_zero_value_component`, `TestSalarySlip.test_salary_component_for_additional_salary_zero`

---

<a id="h-pay-slip-290"></a>

### H-PAY-SLIP-290 · Separate incremental pay

`calculation` · trigger `called-by:SalarySlip.add_structure_component, SalarySlip.add_additional_salary_components, SalarySlip.add_tax_components, SalarySlip.add_current_period_employee_benefits, SalarySlip.add_earning_for_hourly_wages` · applies to Salary Slip, Salary Detail · confidence high

For Additional Salary overwrite, keep the prior default and round the numeric incoming amount less the numeric default at additional amount precision. For additive pay set the default to zero and use the incoming amount as the increment. Both paths copy recurrence, link and immediate-tax choice from Additional Salary. A structure call supplies no additional record, so use its supplied default or, if falsy, the amount, clear the increment and copy the component’s immediate-tax choice. Store the incoming amount before any day adjustment.

**Conditions**

- Only Additional Salary supplies overwrite and recurrence.
- A falsy ordinary default falls back to the incoming amount.

**Edge cases**

- Tax, flexible benefit payout and timesheet wage calls take the non-additional branch, so on an existing unlinked row of the same component they replace both amount and default rather than add to them.
- An overwrite on a newly appended row has no prior default, so the whole amount becomes the increment.

**Formula**

overwrite increment = round(amount − prior default, additional precision)

**Evidence** [salary_slip.py L1879–1901](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1879-L1901) `SalarySlip.update_component_row`; [salary_slip.py L1825–1835](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1835) `SalarySlip.update_component_row`; [salary_slip.py L1372–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1372-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [salary_slip.py L1750–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1750-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1497–1502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1497-L1502) `SalarySlip.add_current_period_employee_benefits`; [salary_slip.py L469–477](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L469-L477) `SalarySlip.add_earning_for_hourly_wages`

**Tests cited** `TestAdditionalSalary.test_overwrite_salary_structure_amount`, `TestAdditionalSalary.test_zero_overwrite_sets_structure_amount_to_zero`, `TestSalarySlip.test_default_amount`

---

<a id="h-pay-slip-291"></a>

### H-PAY-SLIP-291 · Post-update adjustment

`state` · trigger `called-by:SalarySlip.add_structure_component, called-by:SalarySlip.add_additional_salary_components` · applies to Salary Slip, Salary Detail · confidence high

Bypass the payment-day update for accrual rows or additional pay referencing Arrear, Payroll Correction or Employee Benefit Claim. Otherwise replace amount with the first adjusted result and remove the row if zero and removal requested. Write the resulting amount to the abbreviation when a truthy context is provided, even after removal.

**Conditions**

- Bypass the payment-day update for accrual rows or additional pay referencing Arrear, Payroll Correction or Employee Benefit Claim.
- Otherwise replace amount with the first adjusted result and remove the row if zero and removal requested.
- Write the resulting amount to the abbreviation when a truthy context is provided, even after removal.

**Steps**

1. Bypass the payment-day update for accrual rows or additional pay referencing Arrear, Payroll Correction or Employee Benefit Claim.
2. Otherwise replace amount with the first adjusted result and remove the row if zero and removal requested.
3. Write the resulting amount to the abbreviation when a truthy context is provided, even after removal.

**Evidence** [salary_slip.py L1903–1916](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1903-L1916) `SalarySlip.update_component_row`; [salary_slip.py L1918–1923](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1918-L1923) `SalarySlip.update_component_amount_based_on_payment_days`; [salary_slip.py L1825–1835](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1835) `SalarySlip.update_component_row`; [salary_slip.py L1372–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1372-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`; [salary_slip.py L1825–1845](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1845) `SalarySlip.update_component_row`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_removes_zero_valued_component`, `TestAdditionalSalary.test_zero_overwrite_of_accrual_component_records_no_payout`, `TestSalarySlip.test_salary_component_for_payment_days_zero`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-292"></a>

### H-PAY-SLIP-292 · Day proration

`calculation` · trigger `called-by:SalarySlip.update_component_amount_based_on_payment_days, called-by:SalarySlip.get_component_totals, called-by:SalarySlip.get_taxable_earnings` · applies to Salary Slip, Salary Detail · confidence high

For an unlinked row with a falsy default, preserve both stored amounts before final rounding. Otherwise prorate only with a structure, nonzero integer day-dependence flag and nonzero integer working days, excluding linked rows with a truthy default. A designated wage additionally requires joining after start or relief before end. Scale the numeric default and increment separately, rounding each at its own precision before adding. The update caller stores only the resulting amount. Gross and payment-day tax calculations can request the pair again even if initial row adjustment was bypassed.

**Conditions**

- The row must pass the structure, day, overwrite and wage guards for proration.
- The update caller skips accrual rows and additional pay from arrears, corrections or benefit claims.
- Only included earnings enter the gross call.

**Edge cases**

- A default of zero does not identify a linked payment as an overwrite in the ratio guard.
- `total_working_days` can be fractional when half-day holidays are excluded, but it is truncated here while payment days are not, so the ratio can exceed one and the prorated amount can exceed the default.

**Formula**

ratio = payment days ÷ integer working days. Adjusted increment = round(increment × ratio). Amount = round(default × ratio) + adjusted increment.

**Evidence** [salary_slip.py L2203–2232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2203-L2232) `SalarySlip.get_amount_based_on_payment_days`; [salary_slip.py L1903–1916](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1903-L1916) `SalarySlip.update_component_row`; [salary_slip.py L1918–1923](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1918-L1923) `SalarySlip.update_component_amount_based_on_payment_days`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L2118–2121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2118-L2121) `SalarySlip.get_taxable_earnings`; [salary_slip.py L2140–2146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2140-L2146) `SalarySlip.get_taxable_earnings`; [salary_slip.py L518–522](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L518-L522) `SalarySlip.get_working_days_details`; [salary_slip.py L551–551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L551-L551) `SalarySlip.get_working_days_details`

**Tests cited** `TestSalarySlip.test_payment_days_in_salary_slip_based_on_timesheet`, `TestSalarySlip.test_component_amount_dependent_on_another_payment_days_based_component`, `TestSalarySlip.test_default_amount`, `TestSalarySlip.test_tax_in_joining_month_when_tax_depends_on_payment_days`, `TestSalarySlip.test_tax_in_relieving_month_when_tax_depends_on_payment_days`

---

<a id="h-pay-slip-293"></a>

### H-PAY-SLIP-293 · Proration fallbacks

`calculation` · trigger `called-by:SalarySlip.get_amount_based_on_payment_days` · applies to Salary Slip, Salary Detail · confidence high

After the preserve and proration branches, a dependent non-wage row with falsy payment days gets zero for both amounts. Otherwise, if amount is falsy and increment is truthy, use the floating increment as amount unless both a link and a default exist. After any branch, round both results independently to whole units if the master requests it, using zero for empty values. Return both values. The row updater writes only the first one and can remove a zero row if requested.

**Conditions**

- Only rows that bypass preservation and proration reach the fallbacks.
- The first fallback takes priority over the second.
- Whole-unit rounding is independent of the branch.

**Settings**

- Salary Component `round_to_the_nearest_integer` selects whole units.

**Edge cases**

- An overwritten linked row (nonzero default) is not prorated, but is still zeroed when payment days are zero and the component depends on them.
- Whole-unit rounding follows the system `rounding_method`, which defaults to the legacy banker's method.

**Formula**

result pair = adjusted amount and increment, each optionally rounded to integer

**Evidence** [salary_slip.py L2203–2221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2203-L2221) `SalarySlip.get_amount_based_on_payment_days`; [salary_slip.py L2234–2253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2234-L2253) `SalarySlip.get_amount_based_on_payment_days`; [salary_slip.py L1918–1923](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1918-L1923) `SalarySlip.update_component_amount_based_on_payment_days`; [data.py L1242–1254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1254) `rounded`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_sets_structure_amount_to_zero`, `TestSalarySlip.test_salary_component_for_payment_days_zero`, `TestSalarySlip.test_salary_component_for_additional_salary_zero`

---

<a id="h-pay-slip-294"></a>

### H-PAY-SLIP-294 · Final row precision

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip, Salary Detail · confidence high

For every earning, deduction and employer contribution round amount to that row’s amount precision, leaving defaults and incremental fields alone.

**Conditions**

- For every earning, deduction and employer contribution round amount to that row’s amount precision, leaving defaults and incremental fields alone.

**Formula**

stored amount = round(amount, row precision)

**Evidence** [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

**Tests cited** `TestSalarySlipEmployerContributions.test_employer_contributions_populated_on_slip`, `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-295"></a>

### H-PAY-SLIP-295 · Merge extra pay

`state` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

For the earnings pass and the deductions pass the slip merges submitted, enabled Additional Salary records of this employee whose type is Earning or Deduction respectively. A recurring record qualifies when `from_date` is on or before slip end and `to_date` is on or after slip end; a one-off record qualifies when `payroll_date` lies within the slip dates, both ends included. No company or currency filter and no ordering are applied. For each record the slip reads the component's flags and treats the component's zero-removal option as off for a variable tax component. A record with numeric amount zero is skipped only when zero removal applies and the record does not overwrite. Every other record is handed to the row updater with its stored amount, unconverted, its recurrence flag and the zero-removal choice.

**Conditions**

- The employer contribution pass returns before this lookup.
- Only a second overwrite of the same component conflicts.

**Settings**

- Salary Component `remove_if_zero_valued` does not suppress a tax overwrite.

**Refused when**

- A second overwrite for the same component blocks the period and identifies its boundaries.

**Edge cases**

- A recurring record that ends before slip end is not paid on that slip at all, even if it covers part of the period.
- A zero amount with overwrite still reaches the row updater, so it can remove the structure amount.

**Evidence** [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`; [additional_salary.py L302–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L302-L349) `get_additional_salaries`; [additional_salary.py L351–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L351-L368) `get_additional_salaries`; [salary_slip.py L1268–1272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1268-L1272) `SalarySlip.calculate_component_amounts`

**Tests cited** `TestAdditionalSalary.test_overwrite_salary_structure_amount`, `TestAdditionalSalary.test_zero_overwrite_sets_structure_amount_to_zero`, `TestAdditionalSalary.test_zero_overwrite_removes_zero_valued_component`, `TestAdditionalSalary.test_zero_overwrite_of_tax_component_is_kept`, `TestAdditionalSalary.test_overwrite_tax_component`, `TestSalarySlip.test_salary_component_for_additional_salary_zero`

**Audit** round 2 (before the re-read): faithful

---

<a id="h-pay-slip-296"></a>

### H-PAY-SLIP-296 · Stage claim payments

`state` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

After an earnings row from Additional Salary is applied, the slip stages an Employee Benefit Ledger payout when the record's amount is numerically nonzero, the slip has a benefit staging list, and either the record references an Employee Benefit Claim on a flexible benefit component or the component is an accrual component. The staged amount is the Additional Salary amount as stored, not the slip row amount after payment-day adjustment. A claim reference stages it as a flexible benefit with a claim remark (even for a non-flexible accrual component); otherwise it is staged as a non-flexible accrual component payout. Deduction records and zero amounts stage nothing; rule [H-PAY-SLIP-253](/kb/rules/h-pay-slip-3/#h-pay-slip-253) covers writing the staged entries on submission.

**Conditions**

- For nonzero extra earnings with ledger staging available, record a Payout when a benefit claim references a flexible component or when the component accrues.
- Set the flexible flag for claim references only.
- Zero and deduction rows stage nothing.

**Steps**

1. For nonzero extra earnings with ledger staging available, record a Payout when a benefit claim references a flexible component or when the component accrues.
2. Set the flexible flag for claim references only.
3. Zero and deduction rows stage nothing.

**Edge cases**

- The claim remark reads `ref_docname`, but the selection query returns only `ref_doctype` among the reference fields, so the claim name in the remark is empty.

**Evidence** [salary_slip.py L1683–1709](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1683-L1709) `SalarySlip.add_additional_salary_components`; [additional_salary.py L311–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L311-L322) `get_additional_salaries`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_of_accrual_component_records_no_payout`

---

<a id="h-pay-slip-297"></a>

### H-PAY-SLIP-297 · Benefit source

`defaulting` · trigger `called-by:SalarySlip.add_employee_benefits, EmployeeBenefitClaim.get_component_details, api:hrms.payroll.doctype.employee_benefit_claim.employee_benefit_claim.get_benefit_components` · applies to Salary Slip · confidence high

To find an employee's flexible benefit lines for a payroll period, the system looks for a submitted Employee Benefit Application of that employee and period. If one exists it is the source, read from Employee Benefit Application Detail. If none exists and `mandatory_benefit_application` is off, the passed Salary Structure Assignment is the source, read from Employee Benefit Detail. If none exists and the setting is on, both returned values are empty.

**Conditions**

- The application must be submitted.

**Settings**

- Payroll Settings `mandatory_benefit_application` prevents assignment fallback.

**Edge cases**

- If several submitted applications match, the query states no ordering.
- The assignment fallback is returned without checking that it has any benefit lines.

**Evidence** [salary_slip.py L2547–2578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2547-L2578) `get_benefits_details_parent`; [salary_slip.py L1447–1452](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1447-L1452) `SalarySlip.add_employee_benefits`; [employee_benefit_claim.py L124–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L124-L131) `EmployeeBenefitClaim.get_component_details`; [employee_benefit_claim.py L174–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L174-L193) `get_benefit_components`

---

<a id="h-pay-slip-298"></a>

### H-PAY-SLIP-298 · Select accruing benefits

`integration` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

In the earnings pass the slip selects flexible benefits only when it has a payroll period. It takes the benefit details from the employee’s submitted Employee Benefit Application for that period. When there is none and the Payroll Settings field `mandatory_benefit_application` is off, it falls back to the Employee Benefit Detail rows of the salary structure assignment. Without a parent it stops. Otherwise it selects the rows whose component is both a flexible benefit and an accrual component, with annual amount, payout method, payment-day, rounding and final-cycle options, and prices and adds them when any exist.

**Conditions**

- The slip has a payroll period.

**Settings**

- Payroll Settings `mandatory_benefit_application` disables the assignment fallback.

**Edge cases**

- Flexible components without the accrual flag are not selected here.

**Evidence** [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L2547–2578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2547-L2578) `get_benefits_details_parent`

---

<a id="h-pay-slip-299"></a>

### H-PAY-SLIP-299 · Ledger balances

`calculation` · trigger `called-by:SalarySlip.get_current_period_employee_benefit_amounts` · applies to Salary Slip · confidence high

For the employee, payroll period and requested components sum all Employee Benefit Ledger amounts by component and transaction type. There is no date cutoff or exclusion of the current slip.

**Conditions**

- For the employee, payroll period and requested components sum all Employee Benefit Ledger amounts by component and transaction type.

**Steps**

1. For the employee, payroll period and requested components sum all Employee Benefit Ledger amounts by component and transaction type.
2. There is no date cutoff or exclusion of the current slip.

**Formula**

balance by type = sum of matching amounts

**Evidence** [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L1534–1535](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1534-L1535) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1546–1551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1546-L1551) `SalarySlip.get_current_period_employee_benefit_amounts`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-300"></a>

### H-PAY-SLIP-300 · Cycle entitlement

`calculation` · trigger `called-by:SalarySlip.add_employee_benefits` · applies to Salary Slip · confidence high

For eligible flexible accrual benefits, use the total period factor for this employee, slip dates, frequency and payroll period with day dependence off. A cycle is final if slip end reaches or exceeds period end. Divide the yearly amount by that factor or take zero for a falsy factor. Only day-dependent benefits then multiply by payment days over integer working days, without a zero guard. Pass the share, benefit, final flag and employee-period ledger totals for Accrual and Payout by component, each defaulting to zero, to the payout policy. Round its result at Employee Benefit Detail amount precision and then optionally round the amount or zero to whole units. Write the classification and amount onto each original benefit and return the same collection.

**Conditions**

- The slip has a payroll period and a benefit parent with matching flexible accrual details.
- Only a nonzero factor permits division.
- Day scaling and whole-unit rounding depend on separate component flags.

**Steps**

1. Determine final-cycle status, total periods, balances and detail precision.
2. Calculate the cycle share and apply any day weighting before calling the payout policy.
3. Round, write the flag and amount on each input row, and return the collection.

**Settings**

- Benefit `round_to_the_nearest_integer` adds integer rounding.

**Refused when**

- For a day-dependent benefit a working-day count converting to zero causes division by zero.

**Edge cases**

- The period factor is taken without joining or relieving dates from the caller, so for Monthly it counts the months of the whole payroll period.
- Zero or negative results are still written back and are skipped only at staging ([H-PAY-SLIP-304](/kb/rules/h-pay-slip-3/#h-pay-slip-304)).

**Porting notes**

- Dependent benefits have no denominator guard.

**Formula**

initial share = yearly amount ÷ total periods × applicable day ratio

**Evidence** [salary_slip.py L1518–1559](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1518-L1559) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [payroll_period.py L99–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L137) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`; [salary_slip.py L1535–1539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1535-L1539) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1549–1559](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1549-L1559) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1538–1539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1538-L1539) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1478–1486](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1478-L1486) `SalarySlip.add_current_period_employee_benefits`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`, `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-301"></a>

### H-PAY-SLIP-301 · Benefit method choice

`state` · trigger `called-by:SalarySlip.get_current_period_employee_benefit_amounts` · applies to Salary Slip · confidence high

Default to accruing the supplied share. Route period-end and per-cycle claim methods to their respective handlers (rules [H-PAY-SLIP-302](/kb/rules/h-pay-slip-3/#h-pay-slip-302) and [H-PAY-SLIP-303](/kb/rules/h-pay-slip-3/#h-pay-slip-303), which state the amount and accrual flag each one sets). Other methods retain the original amount and accrual status.

**Conditions**

- The payout method determines which handler runs.

**Steps**

1. Default to accruing the supplied share.
2. Route period-end and per-cycle claim methods to their respective handlers.
3. Other methods retain the original amount and accrual status.

**Evidence** [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`

---

<a id="h-pay-slip-302"></a>

### H-PAY-SLIP-302 · Period-end payout

`calculation` · trigger `called-by:SalarySlip._get_benefit_amount_and_transaction_type` · applies to Salary Slip · confidence high

For period-end settlement, use ledger accruals and payouts for this employee, component and period, with zero for missing totals. Count the cycle as final when slip end reaches or passes period end. Add amounts of matching earnings linked to additional salary to ledger paid. Reduce the cycle share to yearly amount less accrued only if that remainder is strictly positive and below the share. Accrue except on the last cycle, when the resulting balance is paid with a zero floor.

**Conditions**

- The payout method specifies period-end settlement.
- Only linked earnings for this component count as current claims.
- The cap requires a strictly positive remainder less than the calculated share.
- Only a final cycle pays the balance.

**Settings**

- The component payout method selects period-end settlement.

**Edge cases**

- When the yearly amount is already reached or exceeded, the remainder is not positive and no cap applies, so the full share is still accrued.
- On the final cycle only a Payout is produced; the share of that cycle is not recorded separately as an accrual.

**Formula**

last payout = max(accrued + capped share − ledger paid − current claims, 0)

**Evidence** [salary_slip.py L1596–1618](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1596-L1618) `SalarySlip._get_final_period_benefit_payout`; [salary_slip.py L1522–1532](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1522-L1532) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1546–1551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1546-L1551) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-303"></a>

### H-PAY-SLIP-303 · Claim-based accrual

`calculation` · trigger `called-by:SalarySlip._get_benefit_amount_and_transaction_type` · applies to Salary Slip · confidence high

For a flexible benefit whose payout method is to accrue every cycle and pay only on claim, the current cycle starts from its calculated share. Amounts already paid are the ledger payouts for this employee, component and payroll period plus the current amounts of this slip's earnings for the component that are linked to an Additional Salary. If paid exceeds accrued, the share is reduced by the excess. If the yearly amount minus accrued is strictly positive and smaller than that reduced share, the share is cut to that remainder. The cycle stays an accrual unless slip end reaches or passes the period end and `final_cycle_accrual_payout` is set, in which case it becomes a payout of accrued plus share minus paid, floored at zero.

**Conditions**

- The payout method is the accrue-per-cycle, pay-on-claim option.
- Only earnings rows with a truthy `additional_salary` and the same component count as current claims.
- Settlement needs both the last cycle and the final payout option.

**Settings**

- Benefit `final_cycle_accrual_payout` enables settlement on the last cycle.
- The component payout method selects accrual per cycle with payment on claim.

**Edge cases**

- When the yearly amount is already fully accrued (remainder zero or negative) no yearly cap is applied, so the full share is still returned.
- The reduction for over-payment can make the share zero or negative in a non-final cycle; the caller adds nothing for an amount that is not above zero.

**Formula**

last payout = max(accrued + adjusted share − updated paid, 0)

**Evidence** [salary_slip.py L1620–1651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1620-L1651) `SalarySlip._get_claim_based_benefit_payout`; [salary_slip.py L1522–1532](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1522-L1532) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1546–1551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1546-L1551) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`; [salary_slip.py L1479–1482](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1479-L1482) `SalarySlip.add_current_period_employee_benefits`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-304"></a>

### H-PAY-SLIP-304 · Stage flexible results

`state` · trigger `called-by:SalarySlip.add_employee_benefits` · applies to Salary Slip · confidence high

Skip amounts at or below zero and masters no longer flexible. Append accruals to accrued benefits or update the earnings row for a payout. Stage each accepted transaction with component, accrual flag, floating amount, corresponding type, flexible flag on, yearly value default zero and type-specific remarks.

**Conditions**

- Skip amounts at or below zero and masters no longer flexible.
- Append accruals to accrued benefits or update the earnings row for a payout.
- Stage each accepted transaction with component, accrual flag, floating amount, corresponding type, flexible flag on, yearly value default zero and type-specific remarks.

**Steps**

1. Skip amounts at or below zero and masters no longer flexible.
2. Append accruals to accrued benefits or update the earnings row for a payout.
3. Stage each accepted transaction with component, accrual flag, floating amount, corresponding type, flexible flag on, yearly value default zero and type-specific remarks.

**Edge cases**

- A payout row is not prorated again by payment days, because the selected component is an accrual component.

**Evidence** [salary_slip.py L1478–1516](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1478-L1516) `SalarySlip.add_current_period_employee_benefits`; [salary_slip.py L1901–1913](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1901-L1913) `SalarySlip.update_component_row`; [salary_slip.py L2635–2648](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2635-L2648) `get_salary_component_data`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`, `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-305"></a>

### H-PAY-SLIP-305 · Tax component precedence

`integration` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

In the deductions pass the slip collects tax candidates from the evaluated structure deductions: rows flagged variable on taxable salary that have no formula and a numerically zero fixed amount. The structure condition of the row is not tested here, so a candidate whose condition is false is still calculated. All other structure deductions are only recorded as other components. If there is no candidate, every deduction already on the slip that is flagged variable is used (so two such rows of one component list it twice). Only for an unsaved slip that still has none, the master components of the company are used and a non-blocking notice is shown, even if that list is empty.

**Conditions**

- Candidate test: variable flag equal to 1, empty formula, zero amount.

**Steps**

1. Take qualifying structure rows.
2. Else take variable rows on the slip.
3. Else, for a new slip, take master components and notify.

**Evidence** [salary_slip.py L1711–1734](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1711-L1734) `SalarySlip.add_tax_components`; [salary_structure_assignment.py L485–536](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L485-L536) `SalaryStructureAssignment._evaluate_component_table`

**Tests cited** `TestSalarySlip.test_variable_tax_component`

---

<a id="h-pay-slip-306"></a>

### H-PAY-SLIP-306 · Tax master fallback

`integration` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

The fallback tax components come from a cached map of all enabled Salary Components flagged variable on taxable salary, grouped by the company of each account row; a component with no company account goes to the `default` group. The slip returns the list of its company if the map has one, otherwise the `default` list, otherwise an empty list. The two lists are never merged, so once a company has its own group, components without accounts are ignored for it. The cache is cleared when a Salary Component's cache is cleared.

**Conditions**

- Cache enabled variable tax masters left joined to accounts, grouped by account company or a default bucket for missing company.
- Return the company list if present, else the default list or empty.

**Steps**

1. Cache enabled variable tax masters left joined to accounts, grouped by account company or a default bucket for missing company.
2. Return the company list if present, else the default list or empty.
3. Do not merge buckets or deduplicate.

**Edge cases**

- Multiple account rows can repeat a component in the same bucket.

**Evidence** [salary_slip.py L1754–1766](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1754-L1766) `SalarySlip.get_tax_components`; [salary_slip.py L1768–1798](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1768-L1798) `SalarySlip._fetch_tax_components_by_company`; [salary_component.py L31–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L31-L40) `SalaryComponent.clear_cache`

**Tests cited** `TestSalarySlip.test_variable_tax_component`

---

<a id="h-pay-slip-307"></a>

### H-PAY-SLIP-307 · Run withholding calculation

`automation` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

Clear the tax map. Only with candidates, a period and a structure, require an assigned enabled slab effective by period start and compute annual income. Independently inspect the first variable deduction linked to Additional Salary and retain its amount and component. If overwrite is enabled, initialize that component, calculate it directly and return without the ordinary loop. Otherwise remove that linked row if present and continue. For each ordinary candidate initialize its map entry and warn without calculating if the period is missing. Only a populated entry drives a deduction update using current tax before day adjustment.

**Conditions**

- Annual setup needs candidates, a payroll period and a structure.
- The first linked variable deduction decides overwrite handling.
- An ordinary calculation needs a period and a populated entry to update the row.

**Steps**

1. Prepare the component map and any annual calculation.
2. Check for a linked variable deduction and exit after processing an overwrite.
3. Process remaining ordinary candidates and update only those with calculated data.

**Refused when**

- A missing slab requires updating the linked assignment.
- A disabled slab cannot be used.
- A later effective date requires a slab valid by period start.
- An overwrite without a payroll period fails on the period-start lookup because it bypasses the ordinary warning guard.

**Evidence** [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`; [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1941–1944](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1941-L1944) `SalarySlip.calculate_variable_tax`; [salary_slip.py L2009–2031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2009-L2031) `SalarySlip.get_income_tax_slabs`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_of_tax_component_is_kept`, `TestAdditionalSalary.test_overwrite_tax_component`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-308"></a>

### H-PAY-SLIP-308 · Manual tax decision

`state` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

Before ordinary tax calculation, the slip takes the first deduction row that is flagged variable on taxable salary and linked to an Additional Salary. Without one, ordinary calculation proceeds. Otherwise it reads that record's amount and overwrite flag and remembers the amount and component. If the record overwrites the structure amount, the caller calculates only this component and stops. If it does not overwrite, that row is removed from the slip, so the additional amount is not deducted as entered, and ordinary calculation proceeds.

**Conditions**

- Without one return false.
- Otherwise retain the linked amount and component.
- Return true for overwrite, else remove that deduction and return false.

**Edge cases**

- Only the first linked variable deduction row is examined; further ones stay as they are.

**Evidence** [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_of_tax_component_is_kept`, `TestAdditionalSalary.test_overwrite_tax_component`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

---

<a id="h-pay-slip-309"></a>

### H-PAY-SLIP-309 · Tax period gate

`validation` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

For an ordinary candidate the slip creates a component map entry, then checks for a containing payroll period. Without one it warns about the dates and component and returns without calculating tax, leaving a newly initialized entry empty and skipping its deduction update. A period permits ordinary calculation. A linked overwrite enters variable tax directly and bypasses this warning.

**Conditions**

- The warning guard belongs only to ordinary candidates.
- An empty map entry prevents the ordinary deduction update.

**Refused when**

- The direct overwrite path fails on the period-start lookup when there is no period.

**Evidence** [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1941–1944](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1941-L1944) `SalarySlip.calculate_variable_tax`

---

<a id="h-pay-slip-310"></a>

### H-PAY-SLIP-310 · Validate tax basis

`validation` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

Read the slab named on the effective assignment and use its cached document. It must be enabled and effective by payroll period start inclusive.

**Conditions**

- Read the slab named on the effective assignment and use its cached document.
- It must be enabled and effective by payroll period start inclusive.
- The assignment must supply an enabled slab valid at period start.

**Refused when**

- A missing slab requires updating the linked assignment.
- A disabled slab cannot be used.
- A later effective date requires a slab valid by period start.

**Edge cases**

- This routine tests neither the slab's company, its currency nor its document status.

**Evidence** [salary_slip.py L2009–2031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2009-L2031) `SalarySlip.get_income_tax_slabs`

---

<a id="h-pay-slip-311"></a>

### H-PAY-SLIP-311 · Historical detail query

`calculation` · trigger `called-by:SalarySlip.get_taxable_earnings_for_prev_period, SalarySlip.get_tax_paid_in_period, SalarySlip.compute_non_taxable_earnings, SalarySlip.get_non_taxable_earnings_for_current_period, SalarySlip.compute_annual_deductions_before_tax_calculation` · applies to Salary Slip · confidence high

Sum details joined by parent to submitted slips of the employee with both start and end inside the inclusive supplied window. Require matching parent table and flexible flag default zero. Apply taxable flag even for zero when supplied, but exemption, variable tax and component only for truthy filters. Select amount by default or `additional_amount` for any other selector. Return floating zero for no sum.

**Conditions**

- Sum details joined by parent to submitted slips of the employee with both start and end inside the inclusive supplied window.
- Require matching parent table and flexible flag default zero.
- Apply taxable flag even for zero when supplied, but exemption, variable tax and component only for truthy filters.
- Select amount by default or `additional_amount` for any other selector.
- Return floating zero for no sum.

**Steps**

1. Sum details joined by parent to submitted slips of the employee with both start and end inside the inclusive supplied window.
2. Require matching parent table and flexible flag default zero.
3. Apply taxable flag even for zero when supplied, but exemption, variable tax and component only for truthy filters.
4. Select amount by default or `additional_amount` for any other selector.
5. Return floating zero for no sum.

**Edge cases**

- No company or currency filter is applied and stored amounts are summed without exchange conversion.
- The current slip is not excluded by name; only submitted slips are summed.

**Formula**

history = sum of selected field over matching details

**Evidence** [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1128–1132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1128-L1132) `SalarySlip.compute_non_taxable_earnings`; [salary_slip.py L1166–1172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1166-L1172) `SalarySlip.get_non_taxable_earnings_for_current_period`; [salary_slip.py L1198–1203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1198-L1203) `SalarySlip.compute_annual_deductions_before_tax_calculation`; [salary_slip.py L2033–2042](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2033-L2042) `SalarySlip.get_taxable_earnings_for_prev_period`; [salary_slip.py L2098–2106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2098-L2106) `SalarySlip.get_tax_paid_in_period`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`, `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

---

<a id="h-pay-slip-312"></a>

### H-PAY-SLIP-312 · Assignment openings

`defaulting` · trigger `called-by:SalarySlip.get_taxable_earnings_for_prev_period, SalarySlip.get_tax_paid_in_period` · applies to Salary Slip · confidence high

Opening figures for tax (`taxable_earnings_till_date` and `tax_deducted_till_date`) come from the slip's Salary Structure Assignment. If the assignment's `from_date` is earlier than the payroll period start the opening is zero; otherwise it is the requested assignment field, or zero when empty. The date window passed to this routine does not further limit the opening.

**Conditions**

- If assignment start predates payroll period start return zero.
- Otherwise return the requested assignment field or zero.

**Steps**

1. If assignment start predates payroll period start return zero.
2. Otherwise return the requested assignment field or zero.
3. The supplied query dates do not further constrain this lookup.

**Evidence** [salary_slip.py L2048–2051](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2048-L2051) `SalarySlip.get_opening_for`; [salary_slip.py L2044–2046](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2044-L2046) `SalarySlip.get_taxable_earnings_for_prev_period`; [salary_slip.py L2108–2110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2108-L2110) `SalarySlip.get_tax_paid_in_period`

**Tests cited** `TestSalarySlip.test_salary_slip_generation_against_opening_entries_in_ssa`, `TestSalarySlip.test_opening_balances_excluded_from_tax_calculation`

---

<a id="h-pay-slip-313"></a>

### H-PAY-SLIP-313 · Prior taxable income

`calculation` · trigger `called-by:SalarySlip.compute_taxable_earnings_for_year` · applies to Salary Slip · confidence high

From payroll period start through this slip’s start inclusive, sum taxable non-flexible earnings from submitted slips for this employee with both endpoints inside the window. Add the assignment’s taxable earnings to date or zero only when its effective date is on or after period start. If the slab allows exemptions, subtract non-flexible exempt deductions from the same history. Return both the net and the subtracted amount, zero when disabled. Empty history contributes zero.

**Conditions**

- Both slip dates must fall inside the closed window and the parent must be submitted.
- An earlier assignment contributes no opening.
- Only an exemption-enabled slab permits subtraction.

**Settings**

- Income Tax Slab `allow_tax_exemption` controls the deduction subtraction.

**Formula**

prior taxable = taxable history + opening − allowed deductions

**Evidence** [salary_slip.py L2033–2046](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2033-L2046) `SalarySlip.get_taxable_earnings_for_prev_period`; [salary_slip.py L994–996](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L994-L996) `SalarySlip.compute_taxable_earnings_for_year`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L2048–2051](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2048-L2051) `SalarySlip.get_opening_for`

**Tests cited** `TestSalarySlip.test_salary_slip_generation_against_opening_entries_in_ssa`, `TestSalarySlip.test_opening_balances_excluded_from_tax_calculation`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-314"></a>

### H-PAY-SLIP-314 · Paid tax opening

`calculation` · trigger `called-by:SalarySlip.calculate_variable_tax` · applies to Salary Slip · confidence high

Sum non-flexible variable-tax deductions for the requested component on submitted employee slips whose start and end both fall between payroll period start and current slip start inclusive. Missing history contributes zero. Add the assignment’s tax deducted to date or zero only when the assignment starts on or after payroll period start. Each component calculation uses that same applicable opening.

**Conditions**

- The component filter applies for a supplied component.
- Both historical dates must qualify, with submitted status and non-flexible variable deductions.
- The opening is suppressed for earlier assignments.

**Formula**

prior tax = historical component tax + opening tax

**Evidence** [salary_slip.py L2098–2110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2098-L2110) `SalarySlip.get_tax_paid_in_period`; [salary_slip.py L1941–1944](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1941-L1944) `SalarySlip.calculate_variable_tax`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L2048–2051](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2048-L2051) `SalarySlip.get_opening_for`

**Tests cited** `TestSalarySlip.test_salary_slip_generation_against_opening_entries_in_ssa`, `TestSalarySlip.test_opening_balances_excluded_from_tax_calculation`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-315"></a>

### H-PAY-SLIP-315 · Split taxable earnings

`calculation` · trigger `called-by:SalarySlip.compute_current_and_future_taxable_earnings` · applies to Salary Slip · confidence high

In payment-day mode use the adjusted amount pair. Otherwise use stored amount for a nonzero increment or default amount when no increment exists, treating missing values as zero. For taxable rows add amount less increment to structured income and increment to extra income. For a nonzero recurring increment also project future additions using the stored increment. Count only the current increment toward immediate tax if flagged.

**Conditions**

- Otherwise use stored amount for a nonzero increment or default amount when no increment exists, treating missing values as zero.
- For taxable rows add amount less increment to structured income and increment to extra income.
- For a nonzero recurring increment also project future additions using the stored increment.
- Count only the current increment toward immediate tax if flagged.

**Steps**

1. In payment-day mode use the adjusted amount pair.
2. Otherwise use stored amount for a nonzero increment or default amount when no increment exists, treating missing values as zero.
3. For taxable rows add amount less increment to structured income and increment to extra income.
4. For a nonzero recurring increment also project future additions using the stored increment.
5. Count only the current increment toward immediate tax if flagged.

**Edge cases**

- Rows excluded from the slip total are still counted here if they are taxable; only the taxable flag is tested.
- An overwrite that lowers a structure amount gives a negative increment, which lowers additional income, and a recurring one projects that negative amount too.
- An immediate-tax flag acts only on the current increment, never on projected months.

**Formula**

structured contribution = amount − increment. Extra contribution = increment + applicable future recurrence.

**Evidence** [salary_slip.py L2112–2138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2112-L2138) `SalarySlip.get_taxable_earnings`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`, `TestSalarySlip.test_tax_for_recurring_additional_salary`, `TestSalarySlip.test_consistent_future_earnings_irrespective_of_payment_days`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-316"></a>

### H-PAY-SLIP-316 · Exempt deductions

`calculation` · trigger `called-by:SalarySlip.compute_current_and_future_taxable_earnings` · applies to Salary Slip · confidence high

Only if allowed, process exempt deductions using stored amount pairs or adjusted pairs in payment-day mode. Subtract amount less increment from structured income and add that difference to exemptions. Subtract the increment from extra income and, for a nonzero recurring increment, subtract its future amount using the original increment. Leave the immediate-tax accumulator unchanged.

**Conditions**

- Only if allowed, process exempt deductions using stored amount pairs or adjusted pairs in payment-day mode.
- Subtract amount less increment from structured income and add that difference to exemptions.
- Subtract the increment from extra income and, for a nonzero recurring increment, subtract its future amount using the original increment.

**Steps**

1. Only if allowed, process exempt deductions using stored amount pairs or adjusted pairs in payment-day mode.
2. Subtract amount less increment from structured income and add that difference to exemptions.
3. Subtract the increment from extra income and, for a nonzero recurring increment, subtract its future amount using the original increment.
4. Leave the immediate-tax accumulator unchanged.

**Edge cases**

- Unlike earnings, a deduction without an increment contributes its stored current `amount`, not `default_amount`, so an amount already reduced for payment days is what gets projected.
- The taxable flag of the deduction row is not tested; only `exempted_from_income_tax`.

**Formula**

exempt structured share = deduction amount − incremental deduction

**Evidence** [salary_slip.py L2140–2163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2140-L2163) `SalarySlip.get_taxable_earnings`; [salary_slip.py L2118–2125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2118-L2125) `SalarySlip.get_taxable_earnings`

**Tests cited** `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-317"></a>

### H-PAY-SLIP-317 · Recurring projection

`calculation` · trigger `called-by:SalarySlip.get_taxable_earnings` · applies to Salary Slip · confidence high

To project a recurring increment, the slip takes the employee's relieving date if any, otherwise the Additional Salary's `to_date`, and caps it at the payroll period end. It counts calendar months from the slip start date to that date as twelve times the year difference plus the month difference, then subtracts one if the count is positive and both dates fall in the same month number. The projected amount is the full monthly increment (not reduced for payment days) times that count when it is positive, otherwise zero.

**Conditions**

- Used only for rows with a nonzero increment that are marked recurring.

**Edge cases**

- The count is in calendar months whatever the payroll frequency is.
- A relieving date replaces the recurrence end even when it is later than the recurrence end.
- A relieving date before the slip start month yields no projection.

**Formula**

months = 12 × year difference + month difference − same-month positive adjustment

**Evidence** [salary_slip.py L2165–2190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2165-L2190) `SalarySlip.get_future_recurring_period`; [salary_slip.py L2192–2201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2192-L2201) `SalarySlip.get_future_recurring_additional_amount`; [salary_slip.py L2129–2135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2129-L2135) `SalarySlip.get_taxable_earnings`

**Tests cited** `TestSalarySlip.test_tax_for_recurring_additional_salary`

---

<a id="h-pay-slip-318"></a>

### H-PAY-SLIP-318 · Structured income forecast

`calculation` · trigger `called-by:SalarySlip.compute_taxable_earnings_for_year` · applies to Salary Slip · confidence high

The slip first computes taxable earnings for a full cycle, with exempt deductions applied only if the slab allows exemptions, and keeps the whole result as `current_taxable_earnings`. Future structured earnings are that taxable figure times the remaining periods rounded to the nearest integer (ties to even) minus one. The future pre-exemption figure first adds back the exempt amount of the same result, then uses the same factor. A second computation on payment days is kept as `current_taxable_earnings_for_payment_days`; it supplies current structured earnings, their pre-exemption value, current additional income and the full-tax subset.

**Edge cases**

- The factor has no floor at zero.

**Formula**

future = full-cycle taxable × (round(remaining periods) − 1)

**Evidence** [salary_slip.py L1031–1063](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1031-L1063) `SalarySlip.compute_current_and_future_taxable_earnings`

**Tests cited** `TestSalarySlip.test_tax_for_recurring_additional_salary`, `TestSalarySlip.test_consistent_future_earnings_irrespective_of_payment_days`, `TestSalarySlip.test_tax_period_for_mid_month_payroll_period`

---

<a id="h-pay-slip-319"></a>

### H-PAY-SLIP-319 · Annual tax inputs

`defaulting` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

Compute prior taxable income from period start through slip start, restore its exemptions for the pre-exemption figure and compute current and future earnings. Force proof-based taxation when slip end reaches or passes period end. Otherwise retain the existing choice. Set unclaimed taxable benefits to zero and retrieve exemptions and other income.

**Conditions**

- Compute prior taxable income from period start through slip start, restore its exemptions for the pre-exemption figure and compute current and future earnings.
- Force proof-based taxation when slip end reaches or passes period end.
- Otherwise retain the existing choice.
- Set unclaimed taxable benefits to zero and retrieve exemptions and other income.

**Steps**

1. Compute prior taxable income from period start through slip start, restore its exemptions for the pre-exemption figure and compute current and future earnings.
2. Force proof-based taxation when slip end reaches or passes period end.
3. Otherwise retain the existing choice.
4. Set unclaimed taxable benefits to zero and retrieve exemptions and other income.

**Evidence** [salary_slip.py L992–1014](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L992-L1014) `SalarySlip.compute_taxable_earnings_for_year`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`, `TestSalarySlip.test_income_tax_breakup_fields`

---

<a id="h-pay-slip-320"></a>

### H-PAY-SLIP-320 · Exemption source

`calculation` · trigger `called-by:SalarySlip.compute_taxable_earnings_for_year, called-by:SalarySlip.compute_income_tax_breakup` · applies to Salary Slip · confidence high

Total tax exemption is built as follows. When the slab allows exemptions, the slip reads one submitted proof submission of this employee and payroll period if `deduct_tax_for_unsubmitted_tax_exemption_proof` is set, otherwise one submitted declaration, and takes its exemption total, or zero if none or zero; it never falls back from one source to the other. The slab's `standard_tax_exemption_amount`, if set, is then added whether or not exemptions are allowed. The proof flag is forced on by the slip itself when the payroll period ends on or before the slip end date.

**Conditions**

- Only an exemption-enabled slab permits proof or declaration selection.
- The proof flag chooses between the two submitted sources.
- A truthy standard amount is added independently.

**Settings**

- Income Tax Slab `allow_tax_exemption` gates submission lookup only.
- Slip `deduct_tax_for_unsubmitted_tax_exemption_proof` selects proof over declaration.
- Income Tax Slab `standard_tax_exemption_amount` applies independently.

**Edge cases**

- In the last cycle of a period a declaration is ignored: without a submitted proof only the standard amount is deducted.

**Formula**

Total exemption = selected submission amount or zero, plus the numeric standard amount or zero.

**Evidence** [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`; [salary_slip.py L1002–1010](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1002-L1010) `SalarySlip.compute_taxable_earnings_for_year`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

---

<a id="h-pay-slip-321"></a>

### H-PAY-SLIP-321 · Outside income

`calculation` · trigger `called-by:SalarySlip.compute_taxable_earnings_for_year, SalarySlip.compute_income_tax_breakup` · applies to Salary Slip · confidence high

Income from other sources is the sum of `amount` over submitted Employee Other Income records of this employee for the slip's payroll period and company; no matching record gives zero. The same figure feeds annual taxable income and the income shown in the tax breakdown.

**Conditions**

- Sum submitted Employee Other Income amounts for the employee, payroll period and company.
- A null aggregate becomes zero.

**Formula**

outside income = sum of qualifying amounts

**Evidence** [salary_slip.py L2282–2295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2282-L2295) `SalarySlip.get_income_form_other_sources`; [salary_slip.py L1012–1013](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1012-L1013) `SalarySlip.compute_taxable_earnings_for_year`; [salary_slip.py L1077–1079](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1077-L1079) `SalarySlip.compute_income_tax_breakup`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-322"></a>

### H-PAY-SLIP-322 · Two annual bases

`calculation` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

Annual taxable earnings combine prior taxable earnings, current and projected structured taxable earnings, additional earnings and outside income. Unclaimed taxable benefits are set to zero. Subtract total exemptions including the standard amount even if submission-based exemptions are disabled. Remove only current additions marked for immediate taxation to get the structured base, without a floor.

**Conditions**

- The tax setup requires candidates, a payroll period and a structure.
- The submission portion of exemptions requires slab permission.

**Settings**

- Income Tax Slab `allow_tax_exemption` gates submission lookup only.
- Slip `deduct_tax_for_unsubmitted_tax_exemption_proof` selects proof over declaration.
- Income Tax Slab `standard_tax_exemption_amount` applies independently.

**Formula**

structured base = total taxable earnings − immediate-tax additions

**Evidence** [salary_slip.py L1015–1029](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1015-L1029) `SalarySlip.compute_taxable_earnings_for_year`; [salary_slip.py L992–1014](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L992-L1014) `SalarySlip.compute_taxable_earnings_for_year`; [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`; [salary_slip.py L1737–1739](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1737-L1739) `SalarySlip.add_tax_components`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`, `TestSalarySlip.test_tax_for_recurring_additional_salary`, `TestSalarySlip.test_income_tax_breakup_fields`

---

<a id="h-pay-slip-323"></a>

### H-PAY-SLIP-323 · Annual slab calculation

`calculation` · trigger `called-by:SalarySlip.calculate_variable_tax` · applies to Salary Slip · confidence high

Ordinary variable tax and an Additional Salary overwrite both load prior component tax through slip start, including any eligible opening, and compute annual tax in slip context on the base excluding immediate-tax additions. Income at or below the relief limit yields zero tax and charges. Otherwise apply band tax, substitute any truthy regional relief result, then apply surcharge and other charges. The default surcharge leaves tax unchanged and adds zero. Keep combined tax and discard the separate charge subtotal. In overwrite mode use the linked amount for the current structured share and omit any immediate-tax difference from the current deduction, even when computed. Floor the current amount at zero.

**Conditions**

- Ordinary calculation needs a period.
- An overwrite on the first linked variable deduction enters directly and still needs period data.
- Only income above the relief limit reaches band calculation.
- Only a truthy immediate-tax addition causes a second calculation.

**Settings**

- The slab’s `tax_relief_limit` is an inclusive zero-tax threshold.

**Refused when**

- An overwrite without a period fails while reading its start.

**Formula**

annual tax = relieved band tax + surcharge + other charges

**Evidence** [salary_slip.py L1941–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1941-L1953) `SalarySlip.calculate_variable_tax`; [income_tax_slab.py L22–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L22-L43) `calculate_tax_by_tax_slab`; [income_tax_slab.py L112–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L112-L116) `apply_surcharge_with_marginal_relief`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`; [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1955–1997](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1955-L1997) `SalarySlip.calculate_variable_tax`; [salary_slip.py L2098–2110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2098-L2110) `SalarySlip.get_tax_paid_in_period`; [salary_slip.py L2048–2051](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2048-L2051) `SalarySlip.get_opening_for`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1026–1029](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1026-L1029) `SalarySlip.compute_taxable_earnings_for_year`; [salary_slip.py L1381–1404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1381-L1404) `SalarySlip.get_data_for_eval`; [salary_slip.py L1971–1978](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1971-L1978) `SalarySlip.calculate_variable_tax`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`, `TestSalarySlip.test_tax_payable_with_tax_relief_and_marginal_relief_limits`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestAdditionalSalary.test_zero_overwrite_of_tax_component_is_kept`, `TestAdditionalSalary.test_overwrite_tax_component`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-324"></a>

### H-PAY-SLIP-324 · Progressive bands

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Salary Slip · confidence high

Expose `annual_taxable_earning` in the local context. Sort bands by floating lower limit, skipping false nonempty trimmed conditions. If a lower limit is one above the previous accepted upper limit, use that upper limit as start. A falsy upper limit ends at income and an absent upper value clears the previous boundary. Accumulate only where income exceeds adjusted start.

**Conditions**

- If a lower limit is one above the previous accepted upper limit, use that upper limit as start.
- A falsy upper limit ends at income and an absent upper value clears the previous boundary.
- Accumulate only where income exceeds adjusted start.

**Steps**

1. Expose `annual_taxable_earning` in the local context.
2. Sort bands by floating lower limit, skipping false nonempty trimmed conditions.
3. If a lower limit is one above the previous accepted upper limit, use that upper limit as start.
4. A falsy upper limit ends at income and an absent upper value clears the previous boundary.
5. Accumulate only where income exceeds adjusted start.

**Edge cases**

- A band skipped by its condition does not update the previous upper limit used for the one-unit continuity test.
- No rounding is applied to band contributions or to their sum.

**Formula**

band contribution = (min(income, end) − start) × `percent_deduction` × 0.01

**Evidence** [salary_slip.py L1947–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1947-L1953) `SalarySlip.calculate_variable_tax`; [income_tax_slab.py L46–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L46-L66) `calculate_base_tax_from_tax_slabs`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`

---

<a id="h-pay-slip-325"></a>

### H-PAY-SLIP-325 · Slab condition evaluation

`validation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Salary Slip · confidence high

For nonempty trimmed band conditions use the framework safe evaluator with supplied globals and locals. Without globals use numeric conversion, round and date helpers. A false result skips the band.

**Conditions**

- For nonempty trimmed band conditions use the framework safe evaluator with supplied globals and locals.
- Without globals use numeric conversion, round and date helpers.

**Refused when**

- Unknown names indicate missing fields.
- Malformed expressions identify slab condition syntax.
- Other failures report invalid slab expressions.

**Evidence** [salary_slip.py L1947–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1947-L1953) `SalarySlip.calculate_variable_tax`; [income_tax_slab.py L51–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L51-L54) `calculate_base_tax_from_tax_slabs`; [income_tax_slab.py L84–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L84-L109) `eval_tax_slab_condition`

---

<a id="h-pay-slip-326"></a>

### H-PAY-SLIP-326 · India marginal relief

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Salary Slip · India-specific · confidence high

Regional selection uses the flagged company country when present, otherwise the country flag or system country. The last matching override wins. In India, with a truthy marginal limit and annual taxable income strictly above the tax relief limit and strictly below the marginal limit, reduce tax to the excess over the relief limit if that excess is smaller. Otherwise retain band tax.

**Conditions**

- Regional selection uses the flagged company country when present, otherwise the country flag or system country.
- In India, with a truthy marginal limit and annual taxable income strictly above the tax relief limit and strictly below the marginal limit, reduce tax to the excess over the relief limit if that excess is smaller.
- Otherwise retain band tax.

**Steps**

1. Regional selection uses the flagged company country when present, otherwise the country flag or system country.
2. The last matching override wins.
3. In India, with a truthy marginal limit and annual taxable income strictly above the tax relief limit and strictly below the marginal limit, reduce tax to the excess over the relief limit if that excess is smaller.
4. Otherwise retain band tax.

**Settings**

- Income Tax Slab `marginal_relief_limit` and `tax_relief_limit` delimit the open interval.

**Formula**

eligible tax = min(band tax, income − relief limit)

**Evidence** [salary_slip.py L1947–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1947-L1953) `SalarySlip.calculate_variable_tax`; [income_tax_slab.py L33–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L33-L36) `calculate_tax_by_tax_slab`; [utils.py L781–785](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L781-L785) `calculate_tax_with_marginal_relief`; [hooks.py L317–323](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L317-L323) `<module>`; [utils.py L207–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L207-L222) `calculate_tax_with_marginal_relief`; [__init__.py L121–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L155) `allow_regional`

**Tests cited** `TestSalarySlip.test_tax_payable_with_tax_relief_and_marginal_relief_limits`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-327"></a>

### H-PAY-SLIP-327 · Compound other taxes

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Salary Slip · confidence high

Process charges in stored order after surcharge. Skip when a nonzero minimum exceeds taxable income or a nonzero maximum is below it. Apply each qualifying percentage to the running tax and add the charge to both tax and accumulated other charges.

**Conditions**

- Process charges in stored order after surcharge.
- Skip when a nonzero minimum exceeds taxable income or a nonzero maximum is below it.
- Apply each qualifying percentage to the running tax and add the charge to both tax and accumulated other charges.

**Steps**

1. Process charges in stored order after surcharge.
2. Skip when a nonzero minimum exceeds taxable income or a nonzero maximum is below it.
3. Apply each qualifying percentage to the running tax and add the charge to both tax and accumulated other charges.

**Formula**

charge = running tax × percent ÷ 100

**Evidence** [salary_slip.py L1947–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1947-L1953) `SalarySlip.calculate_variable_tax`; [income_tax_slab.py L38–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L38-L43) `calculate_tax_by_tax_slab`; [income_tax_slab.py L69–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L69-L81) `calculate_other_charges`

**Tests cited** `TestSalarySlip.test_tax_payable_with_tax_relief_and_marginal_relief_limits`

---

<a id="h-pay-slip-328"></a>

### H-PAY-SLIP-328 · Spread the outstanding tax

`calculation` · trigger `called-by:SalarySlip.calculate_variable_tax` · applies to Salary Slip · confidence high

To spread annual tax, the slip first sets the current period's share to one. Unless a tax overwrite applies, it takes the first deduction row of the component that is not linked to Additional Salary, or the component master if there is none; if that depends on payment days and integer working days are nonzero, the share is payment days divided by integer working days. The divisor is remaining periods minus one plus the share. In overwrite mode the current structured tax is the Additional Salary amount. Otherwise it is annual structured tax minus tax already paid, divided by the divisor if the divisor is strictly positive, else zero. No rounding happens here, and the value is negative when more tax was already paid than is due.

**Conditions**

- The overwrite flag bypasses the payment-day lookup and divisor test.
- Ordinary day adjustment requires both nonzero integer dependence and nonzero integer working days.
- Ordinary division requires a strictly positive adjusted period count.

**Steps**

1. Resolve the current share and replace the current whole period with it.
2. Use the override or calculate the ordinary structured share.

**Edge cases**

- With remaining periods of zero the structured share does not raise a division error.
- In the joining month with payment-day dependent tax the current period counts as a fraction of a period.

**Formula**

ordinary current structured tax = (annual structured tax − previous paid) ÷ (remaining periods − 1 + share) for positive divisor

**Evidence** [salary_slip.py L1955–1978](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1955-L1978) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`

**Tests cited** `TestSalarySlip.test_variable_tax_with_zero_remaining_sub_periods`, `TestSalarySlip.test_tax_in_joining_month_when_tax_depends_on_payment_days`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-329"></a>

### H-PAY-SLIP-329 · Immediate tax and stored breakdown

`calculation` · trigger `called-by:SalarySlip.calculate_variable_tax` · applies to Salary Slip · confidence high

Start immediate tax at zero. For nonzero immediate-tax additions in either mode, recompute annual tax on total taxable income and subtract annual structured tax. Add this difference to the current structured amount only outside overwrite mode. Floor at zero before multiplying by the payment-day share. The share is one for an overwrite, otherwise it is payment days divided by integer working days only for a day-dependent component with nonzero integer working days and one in other cases. Store prior paid, annual and current structured tax, immediate tax and both current amounts under this component.

**Conditions**

- The second annual calculation requires nonzero immediate-tax earnings.
- Only ordinary components may use a fractional share or include immediate tax.

**Edge cases**

- The immediate-tax difference is also scaled by the payment-day share, so a partial month deducts only that share of it when the row is later adjusted.
- A negative structured share can absorb part or all of the immediate tax before the zero floor.
- `current_tax_amount` is the value written to the deduction row; the day-scaled value is only kept for the breakdown.

**Formula**

current adjusted tax = max(0, current structured + applicable immediate tax) × share

**Evidence** [salary_slip.py L1980–2007](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1980-L2007) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`; [salary_slip.py L1955–1978](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1955-L1978) `SalarySlip.calculate_variable_tax`

**Tests cited** `TestSalarySlip.test_tax_in_joining_month_when_tax_depends_on_payment_days`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-330"></a>

### H-PAY-SLIP-330 · Slip cost and total earnings for the tax display

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

The breakdown is skipped without a payroll period. Otherwise it first resets `standard_tax_exemption_amount`, `tax_exemption_declaration` and `deductions_before_tax_calculation` to zero, computes `non_taxable_earnings` and then `ctc`. When prior taxable earnings were computed, `ctc` is the sum of the pre-exemption past, current and future structured earnings, current additional earnings, unclaimed benefits and nontaxable earnings; otherwise it is zero. It stores the other income of the employee in `income_from_other_sources` and sets `total_earnings` to `ctc` plus that income.

**Conditions**

- The breakdown was not skipped by the caller and a payroll period exists.

**Edge cases**

- Without tax calculation in this run, `ctc` is zero even when nontaxable earnings exist.
- Other income is the sum of submitted Employee Other Income for this employee, payroll period and company, or zero.

**Formula**

total earnings = ctc + income from other sources

**Evidence** [salary_slip.py L1065–1079](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1079) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1115–1126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1115-L1126) `SalarySlip.compute_ctc`; [salary_slip.py L2282–2295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2282-L2295) `SalarySlip.get_income_form_other_sources`; [salary_slip.py L962–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L962-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L2282–2295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2282-L2295) `SalarySlip.get_income_form_other_sources`; [salary_slip.py L962–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L962-L963) `SalarySlip.calculate_net_pay`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestSalarySlipEmployerContributions.test_employer_contribution_not_in_taxable_ctc`

---

<a id="h-pay-slip-331"></a>

### H-PAY-SLIP-331 · Nontaxable earnings

`calculation` · trigger `called-by:SalarySlip.compute_income_tax_breakup` · applies to Salary Slip · confidence high

Sum prior nontaxable earning amounts and separately their additional amounts. Include only non-flexible details on this employee’s submitted slips with both dates from payroll period start through current slip start inclusive. For current nontaxable earnings with a nonzero increment add only that increment to the extra bucket, plus projected increments if linked and recurring. A row with no increment adds its full amount to ordinary earnings. Add projected ordinary earnings from the repriced copy. The two history sums can count an increment twice.

**Conditions**

- The breakdown requires a payroll period.
- Include only non-flexible details on this employee’s submitted slips with both dates from payroll period start through current slip start inclusive.
- Only linked recurring increments receive the additional projection.

**Edge cases**

- A current row with an increment contributes only the increment; the rest of its amount is not added here.
- The projected increment of a recurring extra is the increment times the future month count of [H-PAY-SLIP-317](/kb/rules/h-pay-slip-3/#h-pay-slip-317).
- The future ordinary projection ([H-PAY-SLIP-332](/kb/rules/h-pay-slip-3/#h-pay-slip-332)) is not floored at zero.

**Formula**

nontaxable = past amounts + current ordinary + future ordinary + combined extras

**Evidence** [salary_slip.py L1128–1148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1128-L1148) `SalarySlip.compute_non_taxable_earnings`; [salary_slip.py L1163–1190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1163-L1190) `SalarySlip.get_non_taxable_earnings_for_current_period`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1150–1161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1150-L1161) `SalarySlip.get_future_period_non_taxable_earnings`; [salary_slip.py L1065–1073](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1073) `SalarySlip.compute_income_tax_breakup`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-332"></a>

### H-PAY-SLIP-332 · Nontaxable projection

`calculation` · trigger `called-by:SalarySlip.compute_non_taxable_earnings` · applies to Salary Slip · confidence high

Copy the slip and set payment days equal to working days. Recalculate net with breakdown disabled to prevent recursion. Sum nontaxable earnings without additional links and multiply by ceiling remaining periods less one.

**Conditions**

- Recalculate net with breakdown disabled to prevent recursion.
- Sum nontaxable earnings without additional links and multiply by ceiling remaining periods less one.

**Steps**

1. Copy the slip and set payment days equal to working days.
2. Recalculate net with breakdown disabled to prevent recursion.
3. Sum nontaxable earnings without additional links and multiply by ceiling remaining periods less one.

**Edge cases**

- With less than one remaining period the factor is negative, and no floor applies.
- The projection filter does not exclude flexible benefit rows, whereas the historical sum does.

**Formula**

future ordinary = full-day ordinary nontaxable amount × (ceil(remaining) − 1)

**Evidence** [salary_slip.py L1150–1161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1150-L1161) `SalarySlip.get_future_period_non_taxable_earnings`; [salary_slip.py L2076–2076](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2076-L2076) `SalarySlip.get_salary_slip_details`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_consistent_future_earnings_irrespective_of_payment_days`

---

<a id="h-pay-slip-333"></a>

### H-PAY-SLIP-333 · Annual exempt deductions

`calculation` · trigger `called-by:SalarySlip.compute_income_tax_breakup` · applies to Salary Slip · confidence high

With a payroll period and an exemption-enabled slab, sum historical exempt deductions. Include only non-flexible details on this employee’s submitted slips with both dates from payroll period start through current slip start inclusive. Add every current exempt deduction amount. For each exempt evaluated deduction in formula mode, evaluate every positive integer offset below the ceiling of remaining periods. Otherwise multiply the evaluated row’s fixed amount by that ceiling less one without a zero floor. Return the sum or zero.

**Conditions**

- The breakdown must run with a payroll period and a slab permitting exemptions.
- Include only non-flexible details on this employee’s submitted slips with both dates from payroll period start through current slip start inclusive.
- Only exempt rows enter current and future sums.

**Settings**

- Income Tax Slab `allow_tax_exemption` enables pre-tax deductions.

**Edge cases**

- A fixed future amount comes from the evaluated assignment row without testing its condition or applying payment days.
- Formula projections use the context left by the last structure pass.

**Formula**

annual deductible = historical + current + projected

**Evidence** [salary_slip.py L1192–1221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1192-L1221) `SalarySlip.compute_annual_deductions_before_tax_calculation`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1065–1099](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1099) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1294–1298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1294-L1298) `SalarySlip.add_structure_components`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

---

<a id="h-pay-slip-334"></a>

### H-PAY-SLIP-334 · Future deduction context

`calculation` · trigger `called-by:SalarySlip.compute_annual_deductions_before_tax_calculation` · applies to Salary Slip · confidence high

To project a formula deduction, dates are shifted by a sub-period offset (default one). Monthly adds that many months to start, end and posting dates. Weekly shifts start and end by 6 days per offset and Fortnightly by 13, and the posting date becomes the shifted start. Any other non-Daily frequency, including Bimonthly, is not shifted. The Daily branch reads a local start date before it is assigned and so fails. The shifted dates are laid over a copy of the current context, the row is evaluated and the result is converted to a number, zero when its condition is false.

**Conditions**

- For other frequencies move both boundaries by 6 days per Weekly offset, 13 per Fortnightly or zero for unhandled frequencies and use shifted start as posting.
- Overlay these dates on a copy of current context and float-convert the evaluated result.

**Refused when**

- A Daily slip that needs this projection fails with an unbound local variable error.

**Edge cases**

- The Daily failure occurs only when an exempt formula deduction has more than one remaining period.

**Porting notes**

- The Weekly and Fortnightly offsets differ from inclusive pay-cycle lengths. Preserve this difference when reproducing projections.

**Formula**

projection = floating formula result in shifted context

**Evidence** [salary_slip.py L1223–1247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1223-L1247) `SalarySlip.get_amount_from_formula`; [salary_slip.py L1214–1215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1214-L1215) `SalarySlip.compute_annual_deductions_before_tax_calculation`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-335"></a>

### H-PAY-SLIP-335 · Displayed taxable amount

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

After the earnings totals ([H-PAY-SLIP-330](/kb/rules/h-pay-slip-3/#h-pay-slip-330)), if a tax slab was loaded and it allows exemptions, the slip shows the slab’s standard exemption and computes the annual exempt deductions. With any loaded slab, `tax_exemption_declaration` is total exemptions less the displayed standard amount, so a configured standard amount appears there when the exemption switch is off. `annual_taxable_amount` is total earnings minus nontaxable earnings, pre-tax deductions, declaration and displayed standard, with no floor.

**Conditions**

- The breakdown must be requested and a payroll period must exist.

**Settings**

- Income Tax Slab `allow_tax_exemption` gates the standard amount display and pre-tax deductions.
- Income Tax Slab `standard_tax_exemption_amount` is part of total exemptions regardless of that switch.

**Edge cases**

- Without a slab the three figures stay zero.

**Formula**

annual taxable = total earnings − nontaxable − deductions − declaration − standard

**Evidence** [salary_slip.py L1065–1099](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1099) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`; [salary_slip.py L962–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L962-L963) `SalarySlip.calculate_net_pay`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-336"></a>

### H-PAY-SLIP-336 · Tax display roll-forward

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

The breakdown sets `income_tax_deducted_till_date` to the sum, over all entries of the tax component map and starting at zero, of tax paid earlier and the current payment-day tax. Only when both the annual and the current structured tax amounts exist on the slip, `future_income_tax_deductions` is annual structured tax plus `full_tax_on_additional_earnings` minus tax to date, `current_month_income_tax` is `current_tax_amount_for_payment_days`, and `total_income_tax` is tax to date plus future deductions. Otherwise these three are left unchanged.

**Conditions**

- A period and requested breakdown are required.
- The last three writes require both structured attributes.

**Refused when**

- A component entry missing either required tax value fails the direct lookup.

**Edge cases**

- Future deductions may be negative.
- The two lookups pass zero in the filter position of the getter, so zero is not used as a fallback; an absent value would be empty and the addition would fail. The tax calculation normally sets both.
- The scalar tax amounts come from the last component calculated, while tax to date covers the whole map.

**Formula**

total tax = tax to date + future deductions

**Evidence** [salary_slip.py L1249–1256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1249-L1256) `SalarySlip.get_income_tax_deducted_till_date`; [salary_slip.py L1101–1113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1101-L1113) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1065–1067](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1067) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L962–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L962-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1947–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1947-L1953) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1955–1997](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1955-L1997) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1099–1099](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1099-L1099) `SalarySlip.compute_income_tax_breakup`; [document.py L2448–2463](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2448-L2463) `Document.get`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestSalarySlip.test_tax_in_joining_month_when_tax_depends_on_payment_days`, `TestSalarySlip.test_opening_balances_excluded_from_tax_calculation`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-337"></a>

### H-PAY-SLIP-337 · Email content

`defaulting` · trigger `called-by:SalarySlip.on_submit, PayrollEntry.email_salary_slip, email_salary_slips` · applies to Salary Slip · confidence high

To email a slip, the system reads the employee's `prefered_email`. The default subject names the slip's start and end dates and the default body is a short note to see the attachment. If `email_template` is configured, subject and body are both rendered from that template with all slip fields as context. If `encrypt_salary_slips_in_emails` is on, a password is generated from `password_policy`, and only when no template is configured a line stating the password format is appended to the body.

**Conditions**

- If a template is configured render subject and response using the slip dictionary.
- Encryption generates a password and adds policy instructions only without a template.

**Settings**

- Payroll Settings `email_template` replaces both defaults and `encrypt_salary_slips_in_emails` enables `password_policy`.

**Edge cases**

- The password is generated before the recipient is checked, so a faulty policy fails even for an employee without email.

**Evidence** [salary_slip.py L2314–2333](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2314-L2333) `SalarySlip.email_salary_slip`; [salary_slip.py L202–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L202-L207) `SalarySlip.on_submit`; [payroll_entry.py L358–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L358-L361) `PayrollEntry.email_salary_slip`; [salary_slip.py L2816–2819](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2816-L2819) `email_salary_slips`

**Tests cited** `TestSalarySlip.test_email_salary_slip`, `TestSalarySlip.test_email_salary_slip_with_email_template`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-338"></a>

### H-PAY-SLIP-338 · PDF password interpolation

`defaulting` · trigger `called-by:SalarySlip.email_salary_slip` · applies to Salary Slip · confidence high

The PDF password is the `password_policy` text with named placeholders filled from all fields of the employee record. Date and datetime values are wrapped so that a plain placeholder prints them in the system date or datetime format, while attribute access and explicit format specifiers on the placeholder still work on the underlying value. Other values are used as they are. A placeholder that names no employee field makes generation fail.

**Conditions**

- Wrap datetimes before dates preserving through microseconds and use system date or datetime rendering for ordinary text conversion.

**Refused when**

- Saving Payroll Settings with emailing and encryption enabled but no password policy is refused.

**Edge cases**

- Payroll Settings refuses to be saved with slip emailing and encryption both on and no policy (cited for information).

**Evidence** [salary_slip.py L2615–2623](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2615-L2623) `format_dates_in_system_format`; [salary_slip.py L2600–2601](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2600-L2601) `SystemFormattedDate.__str__`; [salary_slip.py L2607–2612](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2607-L2612) `SystemFormattedDatetime.__str__`; [salary_slip.py L2626–2629](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2626-L2629) `generate_password_for_pdf`; [payroll_settings.py L19–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L19-L22) `PayrollSettings.validate_password_policy`

**Tests cited** `TestSalarySlip.test_pdf_password_uses_system_date_format`

---

<a id="h-pay-slip-339"></a>

### H-PAY-SLIP-339 · Queue slip print

`automation` · trigger `called-by:SalarySlip.on_submit, PayrollEntry.email_salary_slip, email_salary_slips` · applies to Salary Slip · confidence high

When the employee has a preferred email, the slip is printed to an attachment named after the slip, protected with the password if one was generated, and mailed to that single address with `sender_email` as sender and a reference back to the slip. If the posting date is after today the mail is scheduled to be sent then, otherwise it has no delay. Outside tests the send call is queued as a background job on the short queue with a 300 second timeout; in tests it is called directly. Without an address a message naming the employee is shown and nothing is sent.

**Conditions**

- For a receiver attach the named slip print with the chosen password.
- Schedule after posting date only when it is future.
- Outside tests enqueue asynchronously on the short queue with timeout 300, otherwise send directly.
- Without a receiver notify and skip sending.

**Settings**

- Payroll Settings `sender_email` supplies the sender.

**Porting notes**

- The attachment is rendered in the calling request; only the send call is deferred.

**Evidence** [salary_slip.py L2334–2353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2334-L2353) `SalarySlip.email_salary_slip`; [salary_slip.py L202–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L202-L207) `SalarySlip.on_submit`; [salary_slip.py L2816–2819](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2816-L2819) `email_salary_slips`

**Tests cited** `TestSalarySlip.test_email_salary_slip`, `TestSalarySlip.test_email_salary_slip_with_email_template`, `TestSalarySlip.test_cancel_salary_slip_deletes_unsent_email`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-340"></a>

### H-PAY-SLIP-340 · Timesheet link and status

`state` · trigger `on_submit, on_cancel` · applies to Salary Slip · confidence high

On submission (after the non-negative net check) each timesheet row with a sheet gets its `salary_slip` set to this slip; on cancellation it is cleared, without checking which slip it pointed to. The sheet is saved with submitted-edit validation bypassed after its status is recomputed: Draft, Submitted or Cancelled from the document state (a missing state counts as Draft); Billed when `per_billed`, rounded at that field's precision, is at least 100; Partially Billed when it is above 0 and below 100. A slip link overrides these with Payslip, and a slip link together with a sales invoice gives Completed.

**Conditions**

- Rows without `time_sheet` are skipped.
- The status logic is the HRMS override of Timesheet.

**Edge cases**

- A sales invoice without a slip link does not itself produce Completed.

**Evidence** [salary_slip.py L2355–2362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2355-L2362) `SalarySlip.update_status`; [salary_slip.py L197–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L197-L198) `SalarySlip.on_submit`; [salary_slip.py L247–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L247-L248) `SalarySlip.on_cancel`; [hooks.py L169–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L169-L169) `<module>`; [employee_timesheet.py L9–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_timesheet.py#L9-L23) `EmployeeTimesheet.set_status`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-341"></a>

### H-PAY-SLIP-341 · Persist slip status

`state` · trigger `on_submit, on_cancel, on_discard` · applies to Salary Slip · confidence high

The slip status is written straight to the database without running validation. On submission and cancellation the status is computed from the slip's current state by the status routine and stored; a caller can instead pass a non-empty status to be stored as is. Discarding a draft slip stores Cancelled.

**Conditions**

- An empty status argument means compute it.

**Evidence** [salary_slip.py L2364–2368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2364-L2368) `SalarySlip.set_status`; [salary_slip.py L2543–2544](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2543-L2544) `SalarySlip.on_discard`; [salary_slip.py L196–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L196-L197) `SalarySlip.on_submit`; [salary_slip.py L246–247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L247) `SalarySlip.on_cancel`

**Tests cited** `TestSalarySlip.test_status_on_discard`

---

<a id="h-pay-slip-342"></a>

### H-PAY-SLIP-342 · Fill a mapped or report-built slip

`automation` · trigger `called-by:_make_salary_slip.postprocess, report:Income Tax Computation` · applies to Salary Slip · confidence high

When a slip is built from a Salary Structure or by the Income Tax Computation report, one routine completes it: if a payroll frequency is set it derives the slip dates, then copies the employee's payment details, then calculates working days (passing the preview flag and any reversed unpaid days), then calculates net pay. The copy takes `salary_mode`, `bank_name` and `bank_ac_no` from the cached employee into `mode_of_payment`, `bank_name` and `bank_account_no`, overwriting existing values even with blanks whenever the employee record is found.

**Conditions**

- The report calls it for projected future slips in preview mode and for a sample slip without preview mode.

**Evidence** [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2378–2385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2378-L2385) `SalarySlip.pull_emp_details`; [income_tax_computation.py L166–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L166-L176) `IncomeTaxComputationReport.get_future_salary_slips`; [income_tax_computation.py L535–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L535-L550) `IncomeTaxComputationReport.get_data_for_eval`

**Tests cited** `TestSalaryStructure.test_amount_totals`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-343"></a>

### H-PAY-SLIP-343 · Reprice edited leave

`automation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.SalarySlip.process_salary_based_on_working_days` · applies to Salary Slip · confidence high

Recompute working days using current unpaid leave as the override. Then recalculate net pay without explicitly refreshing cumulative fields here. Rules [H-PAY-SLIP-236](/kb/rules/h-pay-slip-2/#h-pay-slip-236) and [H-PAY-SLIP-273](/kb/rules/h-pay-slip-3/#h-pay-slip-273) state the day and pay fields these two steps write.

**Conditions**

- Then recalculate net pay without explicitly refreshing cumulative fields here.

**Steps**

1. Recompute working days using current unpaid leave as the override.
2. Then recalculate net pay without explicitly refreshing cumulative fields here.

**Evidence** [salary_slip.py L2387–2390](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2387-L2390) `SalarySlip.process_salary_based_on_working_days`

**Tests cited** `TestSalarySlip.test_payment_days`

---

<a id="h-pay-slip-344"></a>

### H-PAY-SLIP-344 · Interactive total refresh

`calculation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.SalarySlip.set_totals` · applies to Salary Slip · confidence high

Reset gross. In timesheet mode equal to one invoke hourly totals. Otherwise reset deductions, sum all present earning and deduction amounts at individual precision without exclusion checks and subtract deductions and loan repayment from gross. In both modes refresh base totals. The base totals step multiplies gross pay, total deduction and net pay by `exchange_rate`, sets `rounded_total` and `base_rounded_total` by rounding net pay and base net pay, and rewrites the amounts in words. Unlike the full recalculation, these base figures are not rounded to field precision.

**Conditions**

- Otherwise reset deductions, sum all present earning and deduction amounts at individual precision without exclusion checks and subtract deductions and loan repayment from gross.
- In both modes refresh base totals.

**Steps**

1. Reset gross.
2. In timesheet mode equal to one invoke hourly totals.
3. Otherwise reset deductions, sum all present earning and deduction amounts at individual precision without exclusion checks and subtract deductions and loan repayment from gross.
4. In both modes refresh base totals.

**Formula**

regular interactive net = sum of earnings − sum of deductions − loan payments

**Evidence** [salary_slip.py L2392–2408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2392-L2408) `SalarySlip.set_totals`; [salary_slip.py L2410–2416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2410-L2416) `SalarySlip.set_base_totals`

---

<a id="h-pay-slip-345"></a>

### H-PAY-SLIP-345 · Interactive hourly total

`calculation` · trigger `called-by:SalarySlip.set_totals` · applies to Salary Slip · confidence high

When timesheet mode equals one the interactive totals call resets gross but preserves deductions. Only a nonempty timesheet list resets hours and sums truthy row hours. Otherwise the existing hours remain in use. Multiply hours by hourly rate, convert the hourly rate at the exchange rate and replace every earning matching the cached structure wage component. Add all earnings rounded to their own amount precision, then subtract existing deductions without separately subtracting loans.

**Conditions**

- Timesheet mode must equal one.
- Only a nonempty list replaces stored hours.

**Edge cases**

- If no earning row matches the wage component, none is added.
- Every earning row is added to gross, including rows marked excluded from the total; hours times rate is not adjusted for payment days.
- The wage row's `default_amount` is not updated.

**Formula**

hourly interactive net = accumulated gross − stored deductions

**Evidence** [salary_slip.py L2419–2436](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2419-L2436) `SalarySlip.calculate_total_for_salary_slip_based_on_timesheet`; [salary_slip.py L2393–2398](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2393-L2398) `SalarySlip.set_totals`; [salary_slip.py L469–477](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L469-L477) `SalarySlip.add_earning_for_hourly_wages`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-346"></a>

### H-PAY-SLIP-346 · Interactive base amounts

`calculation` · trigger `called-by:SalarySlip.set_totals, client` · applies to Salary Slip · confidence high

Multiply gross, total deduction and net by the floating exchange rate without explicit field rounding. Round net and base net independently to whole units using zero for empty amounts, then rewrite the net and base amounts in words (rule [H-PAY-SLIP-276](/kb/rules/h-pay-slip-3/#h-pay-slip-276)).

**Conditions**

- Multiply gross, total deduction and net by the floating exchange rate without explicit field rounding.
- Round net and base net independently to whole units using zero for empty amounts, then refresh wording.

**Steps**

1. Multiply gross, total deduction and net by the floating exchange rate without explicit field rounding.
2. Round net and base net independently to whole units using zero for empty amounts, then refresh wording.

**Edge cases**

- Whole-unit rounding follows the system `rounding_method`, legacy banker's rounding by default.
- The client requests this refresh for a draft slip with earnings or deductions when the exchange rate, a row amount, a timesheet link or a row removal changes.

**Formula**

base amount = original × exchange rate

**Evidence** [salary_slip.py L2410–2416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2410-L2416) `SalarySlip.set_base_totals`; [salary_slip.js L320–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L320-L345) `<module>`; [salary_slip.js L136–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L136-L138) `<module>`; [data.py L1242–1254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1254) `rounded`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`

---

<a id="h-pay-slip-347"></a>

### H-PAY-SLIP-347 · Cumulative boundaries

`defaulting` · trigger `called-by:SalarySlip.compute_year_to_date` · applies to Salary Slip · confidence high

Year-to-date bounds are the start and end of the payroll period that contains both slip dates for the company. Without such a period, they are the start and end of the company's fiscal year containing the slip start date.

**Conditions**

- Prefer payroll period boundaries when available.
- Otherwise use fiscal year start and end for the slip start date and company.

**Refused when**

- When there is no payroll period and no active fiscal year covers the slip start date, the fiscal year lookup refuses.

**Evidence** [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`; [utils.py L133–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L133-L143) `get_fiscal_years`; [salary_slip.py L116–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L116-L119) `SalarySlip.payroll_period`

**Tests cited** `TestSalarySlip.test_year_to_date_computation`, `TestSalarySlip.test_component_wise_year_to_date_computation`

---

<a id="h-pay-slip-348"></a>

### H-PAY-SLIP-348 · Cumulative pay

`calculation` · trigger `called-by:SalarySlip.validate` · applies to Salary Slip · confidence high

Use the containing payroll period or the company fiscal year covering slip start. Under the caller’s list permissions, sum net and gross separately on other submitted slips of this employee starting on or after the period start and ending strictly before its end. There is no explicit company, currency or current-date cutoff on those slips. Add the current values to the respective numeric sums or zero and store both totals.

**Conditions**

- Payroll period takes priority over fiscal year.
- Only other visible submitted employee slips within the stated bounds qualify.

**Refused when**

- If the caller lacks read and select roles and has no shared records, the query reports insufficient access.

**Edge cases**

- A later submitted slip inside the bounds can enter the sum of an earlier slip that is recalculated.
- The end bound is strict, so another slip ending exactly on the period end date is never included.
- The company-currency fields `base_year_to_date` and `base_month_to_date`, labelled by the client, are not assigned here.

**Formula**

year-to-date net or gross = qualifying sum + current value

**Evidence** [salary_slip.py L2438–2460](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2438-L2460) `SalarySlip.compute_year_to_date`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`; [salary_slip.py L118–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L118-L119) `SalarySlip.payroll_period`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [salary_slip.js L150–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L150-L192) `<module>`

**Tests cited** `TestSalarySlip.test_year_to_date_computation`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-349"></a>

### H-PAY-SLIP-349 · Monthly net

`calculation` · trigger `called-by:SalarySlip.validate` · applies to Salary Slip · confidence high

Under the caller’s list permissions, sum net pay on other submitted slips for this employee starting on or after the first day of the month containing slip start and ending strictly before this slip starts. Add that numeric sum or zero to current net pay and store the monthly total.

**Conditions**

- Exclude this slip and any invisible or unsubmitted slip.
- The lower start bound is inclusive and the upper end bound is exclusive.

**Refused when**

- If the caller lacks read and select roles and has no shared records, the query reports insufficient access.

**Formula**

month-to-date = earlier net sum + current net

**Evidence** [salary_slip.py L2462–2480](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2462-L2480) `SalarySlip.compute_month_to_date`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-350"></a>

### H-PAY-SLIP-350 · Component accumulation

`calculation` · trigger `called-by:SalarySlip.validate` · applies to Salary Slip · confidence high

Use the containing payroll period or the company fiscal year covering slip start. For each current earning, deduction and employer contribution, sum detail amounts for the same component across other submitted employee slips starting on or after period start and ending strictly before period end. The direct join does not constrain the historical child table or impose a cutoff at the current slip. Add this row’s amount to the numeric sum or zero.

**Conditions**

- The payroll period takes priority over fiscal year.
- Only other submitted employee slips inside the stated bounds contribute.

**Edge cases**

- Unlike the slip-level totals, this query applies no list permission restriction.
- Two current rows of one component each get the history plus only their own amount.
- Rows excluded from totals and employer contribution rows are accumulated too; no exchange conversion is applied.

**Porting notes**

- One aggregate query runs per row.

**Formula**

row cumulative = matching history + current row

**Evidence** [salary_slip.py L2482–2508](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2482-L2508) `SalarySlip.compute_component_wise_year_to_date`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`

**Tests cited** `TestSalarySlip.test_component_wise_year_to_date_computation`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-351"></a>

### H-PAY-SLIP-351 · Leave snapshot

`calculation` · trigger `called-by:SalarySlip.validate` · applies to Salary Slip · confidence high

On each validation the slip first empties its leave details. If `show_leave_balances_in_salary_slip` is on, it asks for the employee's leave types with allocations as of slip end. For each it stores the allocated days, the days used (negated ledger movement from allocation start to slip end), the days pending approval, the expired days and the available balance. Available is allocated plus the negative days taken and manually expired days; where unused carried-forward leave has an expiry date, carried days count only up to that date. Expired is allocated minus available minus used, kept only if positive. Pending is the sum of total days of Open applications with either end inside the interval. Values are rounded at `float_precision`, or 2 if unset.

**Conditions**

- The display option gates the query and repopulation only.
- The employee user, leave approver or a user with employee read access may request this snapshot.
- Only types returned by the allocation service produce rows.

**Settings**

- Payroll Settings `show_leave_balances_in_salary_slip` enables rows. System Settings `float_precision` controls precision.

**Refused when**

- With no leave application supplied, access requires the employee user, leave approver or employee read permission.

**Edge cases**

- Types without an allocation get no row.
- The access check can make slip validation fail for a user who is neither the employee, the leave approver nor able to read the employee.

**Formula**

expired = max(allocated − remaining − taken, 0)

**Evidence** [salary_slip.py L2522–2541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2541) `SalarySlip.add_leave_balances`; [leave_application.py L1009–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1043) `get_leave_details`; [leave_application.py L1601–1614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1601-L1614) `validate_leave_access`; [leave_application.py L1186–1199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1186-L1199) `get_leaves_pending_approval_for_period`; [leave_application.py L1080–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1080-L1104) `get_leave_balance_on`; [leave_application.py L1218–1248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1218-L1248) `get_remaining_leaves`

---

<a id="h-pay-slip-352"></a>

### H-PAY-SLIP-352 · Remove accrual reference

`state` · trigger `on_cancel` · applies to Journal Entry, Salary Slip · confidence high

On Journal Entry cancellation find slips linked by `journal_entry` with document status below cancelled. Set the link on each to empty text. Ignore cancelled slips and empty results.

**Conditions**

- On Journal Entry cancellation find slips linked by `journal_entry` with document status below cancelled.
- Set the link on each to empty text.
- Ignore cancelled slips and empty results.

**Steps**

1. On Journal Entry cancellation find slips linked by `journal_entry` with document status below cancelled.
2. Set the link on each to empty text.
3. Ignore cancelled slips and empty results.

**Evidence** [salary_slip.py L2581–2590](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2581-L2590) `unlink_ref_doc_from_salary_slip`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-353"></a>

### H-PAY-SLIP-353 · Slip selectors

`defaulting` · trigger `client` · applies to Salary Slip · confidence high

Expose component and amount for editing in earning and deduction grids. Filter sheets by employee and components by lowercase earning or deduction type. Use the standard employee query.

**Conditions**

- Expose component and amount for editing in earning and deduction grids.

**Steps**

1. Expose component and amount for editing in earning and deduction grids.
2. Filter sheets by employee and components by lowercase earning or deduction type.
3. Use the standard employee query.

**Evidence** [salary_slip.js L4–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L4-L43) `<module>`

---

<a id="h-pay-slip-354"></a>

### H-PAY-SLIP-354 · Browser period

`defaulting` · trigger `client` · applies to Salary Slip · confidence high

On a nonempty start request an end using frequency, defaulting to monthly. Advance one month, 14 days, 7 days or one day for monthly, fortnightly, weekly or daily and subtract a day. Bimonthly returns a blank end. Apply a returned end and reload details on end change.

**Conditions**

- On a nonempty start request an end using frequency, defaulting to monthly.
- Advance one month, 14 days, 7 days or one day for monthly, fortnightly, weekly or daily and subtract a day.
- Apply a returned end and reload details on end change.

**Steps**

1. On a nonempty start request an end using frequency, defaulting to monthly.
2. Advance one month, 14 days, 7 days or one day for monthly, fortnightly, weekly or daily and subtract a day.
3. Bimonthly returns a blank end.
4. Apply a returned end and reload details on end change.

**Evidence** [salary_slip.js L50–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L50-L73) `<module>`; [payroll_entry.py L1637–1659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1637-L1659) `get_end_date`

---

<a id="h-pay-slip-355"></a>

### H-PAY-SLIP-355 · Currency and letterhead

`defaulting` · trigger `client` · applies to Salary Slip · confidence high

A company change fills a blank letterhead if the company has a default. Currency changes request exchange and label refresh. For a draft with currency, matching currencies set unit rate, hide the rate and clear its description. Foreign currency requests that the form hide `section_break_43` and fetch a slip-to-company rate. A truthy response sets the numeric rate, displays it and describes the currency pair. Rate edits request totals.

**Conditions**

- Exchange updates require draft status and a currency.
- Only differing currencies trigger external rate retrieval.

**Edge cases**

- The script asks to hide `section_break_43`; the loan fields that the application adds to Salary Slip use other field names ([H-PAY-SLIP-383](/kb/rules/h-pay-slip-4/#h-pay-slip-383)), and no definition of `section_break_43` was found in the application sources.

**Porting notes**

- The section identifier targeted by the client differs from both section names installed for Lending. Actual visibility depends on the form metadata.

**Evidence** [salary_slip.js L75–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L75-L89) `<module>`; [salary_slip.js L101–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L101-L142) `<module>`; [setup.py L960–982](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L960-L982) `get_salary_slip_loan_fields`; [salary_slip.js L86–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L86-L99) `<module>`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`

---

<a id="h-pay-slip-356"></a>

### H-PAY-SLIP-356 · Currency display

`defaulting` · trigger `client` · applies to Salary Slip · confidence high

On refresh, show hourly wages and timesheets only when the integer timesheet flag equals one. Hide formula, abbreviation, statistical and variable-tax columns in both earnings and deductions. With employee and currency present, label hourly rate, gross, deduction, net, rounded total, words, year and month totals and gross year total in slip currency and their base counterparts in company currency. Show base fields and exchange rate only for foreign currency. In both grids label amount, year-to-date, default, additional, flexible-benefit tax and additional-salary tax in slip currency, then refresh fields. Missing employee or currency skips only dynamic labeling and its visibility changes.

**Conditions**

- Refresh always toggles hourly controls and hides the specified grid columns.
- Currency labels require both employee and slip currency.
- Base fields and exchange rate require differing currencies.

**Evidence** [salary_slip.js L91–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L91-L99) `<module>`; [salary_slip.js L144–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L144-L221) `<module>`; [salary_slip.js L249–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L249-L254) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-357"></a>

### H-PAY-SLIP-357 · Day refresh actions

`automation` · trigger `client` · applies to Salary Slip · confidence high

Frequency changes toggle hourly controls and clear end. Timesheet changes toggle those controls and reload details. Employee changes also reload if an employee exists, refreshing the form and currency afterward. Leave edits request repricing only with employee and both dates. Show hourly controls only for timesheet mode.

**Conditions**

- Employee changes also reload if an employee exists, refreshing the form and currency afterward.
- Leave edits request repricing only with employee and both dates.
- Show hourly controls only for timesheet mode.

**Steps**

1. Frequency changes toggle hourly controls and clear end.
2. Timesheet changes toggle those controls and reload details.
3. Employee changes also reload if an employee exists, refreshing the form and currency afterward.
4. Leave edits request repricing only with employee and both dates.
5. Show hourly controls only for timesheet mode.

**Evidence** [salary_slip.js L223–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L223-L269) `<module>`

---

<a id="h-pay-slip-358"></a>

### H-PAY-SLIP-358 · Day explanation

`integration` · trigger `client` · applies to Salary Slip · confidence high

During setup and validation of drafts display payroll basis, unmarked attendance policy and a settings link. Indicate holiday attendance as enabled only when both holiday inclusion and marked holiday settings are enabled.

**Conditions**

- Indicate holiday attendance as enabled only when both holiday inclusion and marked holiday settings are enabled.

**Steps**

1. During setup and validation of drafts display payroll basis, unmarked attendance policy and a settings link.
2. Indicate holiday attendance as enabled only when both holiday inclusion and marked holiday settings are enabled.

**Evidence** [salary_slip.js L43–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L43-L48) `<module>`; [salary_slip.js L271–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L271-L308) `<module>`

---

<a id="h-pay-slip-359"></a>

### H-PAY-SLIP-359 · Interactive refresh events

`automation` · trigger `client` · applies to Salary Slip · confidence high

Request server totals and refresh fields after exchange rate or detail amount changes, sheet selection or removal, or earning or deduction removal. Require a draft Salary Slip and a truthy earnings or deductions table.

**Conditions**

- Request server totals and refresh fields after exchange rate or detail amount changes, sheet selection or removal, or earning or deduction removal.
- Require a draft Salary Slip and a truthy earnings or deductions table.

**Steps**

1. Request server totals and refresh fields after exchange rate or detail amount changes, sheet selection or removal, or earning or deduction removal.
2. Require a draft Salary Slip and a truthy earnings or deductions table.

**Edge cases**

- Removing an employer contribution row does not request new totals.

**Evidence** [salary_slip.js L311–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L311-L345) `<module>`; [salary_slip.js L136–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L136-L138) `<module>`

---

<a id="h-pay-slip-360"></a>

### H-PAY-SLIP-360 · Manual detail defaults

`defaulting` · trigger `client` · applies to Salary Slip · confidence high

After successful retrieval of a selected component copy condition, formula mode, statistical, payment-day, both exclusion, variable tax, taxable and flexible flags. Copy formula when formula-based and amount otherwise. Refresh all three groups. Switching formula mode on clears amount and switching off clears formula. On this form the switch counts as on only when its value is strictly the number 1.

**Conditions**

- After successful retrieval of a selected component copy condition, formula mode, statistical, payment-day, both exclusion, variable tax, taxable and flexible flags.
- Copy formula when formula-based and amount otherwise.
- Switching formula mode on clears amount and switching off clears formula.

**Steps**

1. After successful retrieval of a selected component copy condition, formula mode, statistical, payment-day, both exclusion, variable tax, taxable and flexible flags.
2. Copy formula when formula-based and amount otherwise.
3. Refresh all three groups.
4. Switching formula mode on clears amount and switching off clears formula.

**Evidence** [salary_slip.js L347–390](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L347-L390) `<module>`

---

<a id="h-pay-slip-362"></a>

### H-PAY-SLIP-362 · Amendment precedence

`naming` · trigger `called-by:set_new_name` · applies to Additional Salary, Arrear, Payroll Correction, Salary Slip, Salary Structure, Salary Structure Assignment, Salary Withholding · confidence high

The naming routine runs the pre-naming hook and clears the name except for prompt naming, UUID naming or import. Automatic sequence and UUID handling return before the amendment check. For an `amended_from` link, use the document-specific action or global default. Default Naming assigns nothing at this step. Otherwise append a hyphen and one to a first predecessor, or replace an amended predecessor’s final hyphen segment with its integer value plus one, using zero if conversion fails. If the document now has a name, return before naming rules, controller naming, metadata, hash fallback and final name validation. Otherwise ordinary naming continues.

**Conditions**

- An amendment requires a predecessor and must reach the amendment branch.
- Only a non-default action generates a suffix.
- A name present after amendment handling causes early return.

**Settings**

- Amended Document Naming Settings action overrides Document Naming Settings `default_amend_naming`.

**Refused when**

- A supplied invalid UUID string is refused in the earlier UUID branch.

**Evidence** [salary_slip.py L87–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L87-L89) `SalarySlip.autoname`; [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [naming.py L564–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L581) `_set_amended_name`; [additional_salary.json L125–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L125-L134) `<module>`; [arrear.json L31–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L31-L39) `<module>`; [payroll_correction.json L36–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L36-L46) `<module>`; [salary_slip.json L366–378](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L366-L378) `<module>`; [salary_structure.json L228–239](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L228-L239) `<module>`; [salary_structure_assignment.json L146–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L146-L157) `<module>`; [salary_withholding.json L143–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L143-L154) `<module>`; [naming.py L142–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L142-L177) `set_new_name`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="h-pay-slip-363"></a>

### H-PAY-SLIP-363 · Field precision

`defaulting` · trigger `called-by:SalarySlip.set_precision_for_component_amounts` · applies to Salary Slip · confidence high

Cache precision by parent table or main document and field. For Currency, Float and Percent honor truthy explicit precision converted to integer. Otherwise use configured currency precision even zero for currency fields. If absent take number format precision, preferring the currency format when enabled and present. Other numeric types handled here use integer float precision or 3. Missing or unsupported fields return null.

**Conditions**

- For Currency, Float and Percent honor truthy explicit precision converted to integer.
- Otherwise use configured currency precision even zero for currency fields.
- If absent take number format precision, preferring the currency format when enabled and present.
- Missing or unsupported fields return null.

**Steps**

1. Cache precision by parent table or main document and field.
2. For Currency, Float and Percent honor truthy explicit precision converted to integer.
3. Otherwise use configured currency precision even zero for currency fields.
4. If absent take number format precision, preferring the currency format when enabled and present.
5. Other numeric types handled here use integer float precision or 3.
6. Missing or unsupported fields return null.

**Settings**

- System defaults `currency_precision` and `float_precision` set decimal places. System Settings `use_number_format_from_currency` enables a per-currency override of format.

**Evidence** [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `get_field_precision`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`

---

<a id="h-pay-slip-364"></a>

### H-PAY-SLIP-364 · Integer denominator

`defaulting` · trigger `called-by:SalarySlip.get_amount_based_on_payment_days` · applies to Salary Slip · confidence high

An integer conversion first tries direct conversion, then conversion through a floating number. Both truncate fractions toward zero. Null or failed conversion returns the supplied fallback, zero by default. Thus ordinary proration tests the truncated working count.

**Conditions**

- Both truncate fractions toward zero.
- Null or failed conversion returns the supplied fallback, zero by default.

**Steps**

1. An integer conversion first tries direct conversion, then conversion through a floating number.
2. Both truncate fractions toward zero.
3. Null or failed conversion returns the supplied fallback, zero by default.
4. Thus ordinary proration tests the truncated working count.

**Evidence** [salary_slip.py L2210–2225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2210-L2225) `SalarySlip.get_amount_based_on_payment_days`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="h-pay-slip-365"></a>

### H-PAY-SLIP-365 · Lending payment source

`validation` · trigger `on_submit` · applies to Salary Slip, Salary Slip Loan · confidence high

For the default Normal Repayment type, a supplied payroll payable turns on salary repayment when the payroll fields exist. A new salary repayment reads employee accounting policy. Use payroll payable for salary repayment and the ordinary payment account otherwise.

**Conditions**

- For the default Normal Repayment type, a supplied payroll payable turns on salary repayment when the payroll fields exist.
- Use payroll payable for salary repayment and the ordinary payment account otherwise.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` is reread on new salary repayments.

**Refused when**

- A salary repayment without payroll payable requires that account.
- Failure to resolve a payment account prevents posting.

**Evidence** [salary_slip_loan_utils.py L135–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L135-L155) `make_loan_repayment_entry`; [loan_repayment.py L885–894](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L885-L894) `LoanRepayment.set_missing_values`; [loan_repayment.py L2606–2630](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2606-L2630) `LoanRepayment.get_payment_account`; [loan_repayment.json L366–375](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L366-L375) `<module>`; [loan_repayment.py L2750–2785](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2750-L2785) `create_repayment_entry`

---

<a id="h-pay-slip-366"></a>

### H-PAY-SLIP-366 · Lending principal and interest

`posting` · trigger `on_submit, on_cancel` · applies to Salary Slip, Salary Slip Loan · confidence high

For normal salary repayment with loan accounting enabled, test allocated principal and interest separately for positivity after currency precision rounding, default 2. Debit payroll payable and credit loan for principal and interest receivable for interest using the paid amounts in both account and ledger currency fields. Use the repayment cost center, loan reference and posting date or current date on repost. Keep the applicant on credits and omit debit party for customer or disabled employee accounting. On cancellation reverse by repayment voucher at current date.

**Conditions**

- For normal salary repayment with loan accounting enabled, test allocated principal and interest separately for positivity after currency precision rounding, default 2.
- Debit payroll payable and credit loan for principal and interest receivable for interest using the paid amounts in both account and ledger currency fields.
- Use the repayment cost center, loan reference and posting date or current date on repost.
- Keep the applicant on credits and omit debit party for customer or disabled employee accounting.
- On cancellation reverse by repayment voucher at current date.

**Steps**

1. For normal salary repayment with loan accounting enabled, test allocated principal and interest separately for positivity after currency precision rounding, default 2.
2. Debit payroll payable and credit loan for principal and interest receivable for interest using the paid amounts in both account and ledger currency fields.
3. Use the repayment cost center, loan reference and posting date or current date on repost.
4. Keep the applicant on credits and omit debit party for customer or disabled employee accounting.
5. On cancellation reverse by repayment voucher at current date.

**Settings**

- The integer currency precision (`currency_precision`) defaults to 2 when falsy.
- The employee accounting flag controls party handling on salary-funded debits.

**Refused when**

- For the separate write-off interest branch a missing loan account is refused.
- Ordinary positive interest needs an interest receivable account.
- If payroll payable cannot be resolved for a salary repayment, posting requires a payment account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payroll payable | Loan account for principal and product interest receivable for interest | Use the respective positive allocations without local conversion. | Reverse the Loan Repayment voucher on the current date. |

**Evidence** [salary_slip_loan_utils.py L135–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L135-L155) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L162–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L162-L169) `cancel_loan_repayment_entry`; [loan_repayment.py L293–296](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L293-L296) `LoanRepayment.on_submit`; [loan_repayment.py L790–791](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L790-L791) `LoanRepayment.on_cancel`; [loan_repayment.py L2252–2278](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2252-L2278) `LoanRepayment.make_gl_entries`; [loan_repayment.py L2300–2312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2300-L2312) `LoanRepayment.get_gl_map`; [loan_repayment.py L2530–2585](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2530-L2585) `LoanRepayment.add_gl_entry`; [loan_repayment.py L2618–2621](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2618-L2621) `LoanRepayment.get_payment_account`; [loan_repayment.py L2279–2298](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2279-L2298) `LoanRepayment.get_gl_map`; [loan_repayment.py L2606–2629](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2606-L2629) `LoanRepayment.get_payment_account`; [loan_repayment.json L366–375](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L366-L375) `<module>`

**Tests cited** `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

---

<a id="h-pay-slip-367"></a>

### H-PAY-SLIP-367 · Payment-mode report: mode columns and which slips are counted

`report` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Slip · confidence high

The report first collects the distinct payment modes of all submitted Salary Slips, ignoring the report filters and the user permissions; if there is none it returns no columns and no rows. The columns are Branch, one currency column per payment mode and a Total column. Figures come only from submitted slips that the running user is permitted to see and that satisfy the filters ([H-PAY-SLIP-126](/kb/rules/h-pay-slip-2/#h-pay-slip-126)).

**Conditions**

- Slip status is submitted (`docstatus` 1).

**Edge cases**

- A payment mode used only on slips outside the filters or outside the user permissions still gets a column.

**Evidence** [salary_payments_based_on_payment_mode.py L14–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L24) `execute`; [salary_payments_based_on_payment_mode.py L46–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L46-L55) `get_payment_modes`; [salary_payments_based_on_payment_mode.py L27–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L27-L43) `get_columns`; [salary_payments_based_on_payment_mode.py L76–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L76-L87) `get_data`; [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`

---

<a id="h-pay-slip-368"></a>

### H-PAY-SLIP-368 · Employee cost presentation

`report` · trigger `report:Employee CTC Break-up` · applies to Salary Structure Assignment · confidence high

Show component, type, formula or amount, cycle amount labelled by frequency, annual amount and cost percentage with hidden currency. Display earnings, deductions, tax, employer contributions, net then gross. Outside tax add abbreviation and show formula or fixed cycle amount with a dash for missing values. Include employee profile, structure, assignment date, slab and monetary summaries in assignment currency to 2 places. For earning, deduction and employer contribution rows the dash appears for any falsy value, so a fixed amount of zero also shows as a dash. Each of the four groups starts with a bold total row (Earnings, Deductions, Tax Deductions, Employer Contributions), even when the group is empty, and component rows are indented.

**Conditions**

- Show component, type, formula or amount, cycle amount labelled by frequency, annual amount and cost percentage with hidden currency.
- Outside tax add abbreviation and show formula or fixed cycle amount with a dash for missing values.
- Include employee profile, structure, assignment date, slab and monetary summaries in assignment currency to 2 places.

**Formula**

cycle cost = round(annual cost ÷ multiplier, 2)

**Evidence** [salary_structure_assignment.js L76–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L76-L91) `<module>`; [employee_ctc_break_up.py L66–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L66-L83) `SalaryBreakupReport.get_data`; [employee_ctc_break_up.py L162–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L162-L173) `SalaryBreakupReport.set_abbr_type_and_formula`; [employee_ctc_break_up.py L229–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L229-L321) `SalaryBreakupReport.get_columns`; [employee_ctc_break_up.py L181–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L181-L200) `SalaryBreakupReport.set_totals_row_for_component_types`; [employee_ctc_break_up.py L232–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L232-L234) `SalaryBreakupReport.indent_salary_components`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-369"></a>

### H-PAY-SLIP-369 · Employee cost visibility

`permission` · trigger `after_install, patch:hrms.patches.v16_0.restrict_employee_ctc` · applies to Employee, Salary Structure Assignment · confidence high

During installation HRMS sets the employee cost field (`ctc`) to permission level one. For HR Manager, HR User and Employee it requests creation of a missing custom permission at that level. Creation defaults to read access. HRMS explicitly enables write for both HR roles, leaving any existing Employee permission unchanged. Employee fields enter the assignment evaluation context.

**Conditions**

- The creation check uses document type, role and level.
- Only the two HR roles receive the explicit write update.

**Edge cases**

- Sites that upgrade receive the same restriction through a patch.
- Formula evaluation loads the whole employee document, so the field permission level does not keep the value out of the context.

**Evidence** [salary_structure_assignment.py L438–440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L438-L440) `SalaryStructureAssignment._get_component_eval_context`; [utils.py L109–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L109-L115) `get_component_eval_context`; [setup.py L16–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L16-L31) `after_install`; [setup.py L147–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L147-L168) `restrict_employee_ctc`; [setup.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L9-L9) `<module>`; [permissions.py L721–758](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L721-L758) `add_permission`; [restrict_employee_ctc.py L4–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v16_0/restrict_employee_ctc.py#L4-L5) `execute`

**Tests cited** `TestEmployeeCTC.test_ctc_is_on_permission_level_1`

---

<a id="h-pay-slip-371"></a>

### H-PAY-SLIP-371 · Salary repayment flags

`data-model` · trigger `schema` · applies to Loan, Loan Repayment, Salary Slip · confidence high

The Loan salary collection flag defaults off and is displayed for employee applicants. Loan Repayment also defaults the flag off. Enabling it displays and requires the payroll payable account. The hidden employee accounting flag defaults off and has an employee applicant display condition.

**Conditions**

- The Loan salary collection flag defaults off and is displayed for employee applicants.
- Enabling it displays and requires the payroll payable account.

**Evidence** [salary_slip_loan_utils.py L119–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L148) `make_loan_repayment_entry`; [setup.py L1017–1054](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L1017-L1054) `get_salary_slip_loan_fields`

---

<a id="h-pay-slip-372"></a>

### H-PAY-SLIP-372 · Withheld payment basis

`calculation` · trigger `called-by:PayrollEntry.make_bank_entry` · applies to Payroll Entry, Salary Withholding, Journal Entry · confidence high

After checking run write access and payment account, clear employee totals and read the employee accounting setting. Select submitted slips linked to this run and fully inside its dates, taking only Withheld slips for release and excluding them otherwise. Include details counted in totals or excluded from totals but included in accounts. For nonstatistical components add earnings and subtract deductions, also accumulating each category by employee when enabled. With Lending, subtract the last selected row’s repayment once per employee and record nonzero repayments by employee if the map is populated. Only a positive run balance creates a draft crediting the payment account and debiting payroll payable, split by employee when the map has entries. Only release writes the saved journal name to all selected cycles.

**Conditions**

- Payroll Entry write access and a payment account are required.
- Release selects Withheld slips only. Ordinary payment excludes them.
- Only a positive run balance after loans creates a draft.
- Only a populated employee map produces employee debits.
- The master statistical flag excludes a component from category sums.
- Lending must be installed for repayment processing.

**Steps**

1. Check permission and payment account before resetting employee totals.
2. Select the slip details and compute the run balance and optional employee balances.
3. Deduct loan repayments once per employee when Lending is installed.
4. Save a draft only for a positive balance, linking selected cycles only for release.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` enables per-employee accumulation and requires parties on the journal.

**Refused when**

- Lack of payroll write rights prevents payment creation.
- Missing payment account requires setting one on the payroll run.

**Edge cases**

- Employer contribution rows never enter the amount.
- Rows excluded from the slip total but included in accounts do enter it, so the payment can differ from the sum of net pay.
- Nothing here checks for an earlier bank entry of the run, so calling again creates another draft.
- Amounts are added without rounding until journal lines are built.
- A run balance of zero or below returns nothing.

**Porting notes**

- The detail query has no explicit ordering. Multiple slips for one employee can make the selected repayment order-dependent.

**Formula**

bank amount = eligible earnings − eligible deductions − loan repayments

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The draft debits payroll payable in total or by employee and cost center. | The draft credits the payment account once. | Use the payment account for the credit and employee debit conversions and the payable account for a combined debit. Round each account-currency line at journal debit precision. | The payment call only saves a draft. Cancellation of a submitted release clears the linked cycle journal and release flag and recomputes withholding status. |

**Evidence** [payroll_entry.py L1058–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1058-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [payroll_entry.py L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L32-L32) `<module>`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L527–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L527-L571) `PayrollEntry.get_payroll_cost_centers_for_employee`; [payroll_entry.py L1169–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1169-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L782–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L827) `PayrollEntry.make_journal_entry`; [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`, `TestPayrollEntry.test_bank_entry_without_payment_account`, `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-373"></a>

### H-PAY-SLIP-373 · Employee payment allocation

`posting` · trigger `called-by:PayrollEntry.make_bank_entry` · applies to Payroll Entry, Salary Withholding, Journal Entry · confidence high

With employee accounting enabled, accumulate nonstatistical earnings and deductions separately by employee and keep the first truthy structure. Subtract deductions and applicable loan repayments from earnings, defaulting missing amounts to zero. For a positive run skip zero employee balances but retain negative ones. Convert each balance using the payment account, multiplying by the run rate and using unit journal rate for company currency, otherwise retaining the amount and run rate. Cache allocations by employee from the newest submitted matching structure assignment effective by run end, indexing percentages by center. If empty, allocate 100 percent to the employee payroll center, then department center if available, then run center in order of preference. Debit payroll payable for each converted percentage share rounded at journal debit precision with employee party, run reference, dimensions, center and exchange rate. Save the draft against a single payment credit and link all selected cycles only for withheld release.

**Conditions**

- Payroll Entry write access and a payment account are required.
- Release selects Withheld slips only. Ordinary payment excludes them.
- Only a positive run balance after loans creates a draft.
- Only a populated employee map produces employee debits.
- The accounting option must be enabled for category accumulation.
- Only installed Lending contributes the last selected repayment per employee.
- A matching assignment must be submitted and effective by run end.
- Fallback applies only without an allocation.

**Steps**

1. Accumulate amounts by employee and category.
2. Calculate the net and convert each nonzero amount using payment account currency.
3. Resolve percentages and round each center debit independently.
4. Save the draft and update cycle references only for withheld release.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` enables per-employee accumulation and requires parties on the journal.

**Refused when**

- Lack of payroll write rights prevents payment creation.
- Missing payment account requires setting one on the payroll run.

**Edge cases**

- Center percentages are not normalised and each line is rounded on its own, with no adjustment for a rounding remainder.
- The assignment used for centers matches only the employee's first recorded structure.

**Formula**

Employee net = earnings − deductions − loan repayment. Center debit = round(converted employee net × percentage ÷ 100, journal debit precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The draft debits payroll payable in total or by employee and cost center. | The draft credits the payment account once. | Use the payment account for the credit and employee debit conversions and the payable account for a combined debit. Round each account-currency line at journal debit precision. | The payment call only saves a draft. Cancellation of a submitted release clears the linked cycle journal and release flag and recomputes withholding status. |

**Evidence** [payroll_entry.py L1058–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1058-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [payroll_entry.py L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L32-L32) `<module>`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L527–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L527-L571) `PayrollEntry.get_payroll_cost_centers_for_employee`; [payroll_entry.py L1169–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1169-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L782–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L827) `PayrollEntry.make_journal_entry`; [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`, `TestPayrollEntry.test_skip_bank_entry_for_employees_with_zero_amount`

**Audit** round 1 (before the re-read): incomplete, then corrected

---
