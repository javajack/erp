---
title: "H-PAY-RUN-TAX: rules 601 to 612"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 6 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-run-tax-601"></a>

### H-PAY-RUN-TAX-601 · Assignment component defaults

`report` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

For each structure row normalize a truthy condition and formula by trimming outer whitespace and joining lines with spaces. Treat empty inputs as absent. If a supplied condition evaluates false, retain the row with a zero default and a failed condition flag without updating the shared abbreviation. Otherwise use the numeric fixed amount or, with formula mode and a formula, evaluate and round the result at row amount precision under [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230).

**Conditions**

- The report fallback uses these rows only when the evaluated preview map is absent. A formula requires both a met condition and the formula flag.

**Steps**

1. Write each met default by abbreviation even if zero. Copy the result, original numeric amount, condition outcome, normalized expressions, precision and component flags to a fresh evaluated row.

**Refused when**

- An unresolved name reports a possible missing field.
- A syntax failure reports malformed syntax.
- Other expression failures report an invalid formula or condition.

**Evidence** [employee_ctc_break_up.py L114–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L114-L132) `SalaryBreakupReport.set_employer_contribution_details`; [salary_structure_assignment.py L291–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L291-L297) `SalaryStructureAssignment.get_evaluated_components`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`; [salary_structure_assignment.py L476–540](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L476-L540) `SalaryStructureAssignment._evaluate_component_table`; [utils.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L39-L45) `sanitize_expression`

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

- The selection in [H-PAY-RUN-TAX-603](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-603) succeeds. Only nonzero supplements can stage benefit payouts.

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

**Refused when**

- The separate assignment lookup requires the same employee and structure and one submitted assignment effective by actual start, latest first. Failure identifies the employee and required date, even if a later assignment matched the initial search.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L135–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L152) `SalarySlip.validate`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [salary_slip.py L357–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L357-L387) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L411–451](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L411-L451) `SalarySlip.check_sal_struct`; [salary_slip.py L896–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L896-L918) `SalarySlip.set_salary_structure_assignment`; [salary_slip.py L121–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L121-L126) `SalarySlip.actual_start_date`; [salary_slip.py L1278–1283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1278-L1283) `SalarySlip._set_evaluated_components`; [salary_slip.py L1285–1292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1285-L1292) `SalarySlip._get_ssa_doc`; [salary_structure.py L348–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L348-L368) `make_salary_slip`; [salary_structure.py L371–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L414) `_make_salary_slip`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2378–2385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2378-L2385) `SalarySlip.pull_emp_details`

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
2. Overlay the three dates on a fresh copy of the current evaluation context for each offset. Evaluate condition and formula as in [H-PAY-RUN-TAX-602](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-602) and convert the result to a number, including zero for a failed condition.

**Refused when**

- Daily formula projection reads an unassigned local date and fails on its first iteration.
- An unknown name reports a possible missing field.
- Invalid syntax stops calculation with a syntax error.
- Other evaluation failures report an invalid condition or formula.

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

1. With an exemption-permitting slab set the standard field and calculate [H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-608). With any attached slab write the total from [H-PAY-RUN-TAX-526](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-526) less the populated standard field as declaration. Thus a standard amount can appear in the declaration field when personal exemptions are disabled.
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

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L151–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L151-L157) `SalarySlip.validate`; [salary_slip.py L2438–2460](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2438-L2460) `SalarySlip.compute_year_to_date`; [salary_slip.py L2462–2480](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2462-L2480) `SalarySlip.compute_month_to_date`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [utils.py L115–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L143) `get_fiscal_years`

---

<a id="h-pay-run-tax-612"></a>

### H-PAY-RUN-TAX-612 · Component year balances

`calculation` · trigger `validate` · applies to Salary Slip, Payroll Entry · confidence high

For each current earning, deduction and employer contribution sum Salary Detail amounts joined by parent to other submitted slips of this employee matching the component. Use the annual boundaries of [H-PAY-RUN-TAX-611](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-611). This direct query adds no permission, company, parent type, child field or inclusion predicate. Write the numeric sum or zero plus this row’s own amount back to its year-to-date field.

**Conditions**

- The historical start is at least period opening and the historical end is strictly before period close. Exclude the current slip by name.

**Formula**

Component year amount = historical component sum + current row amount.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L151–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L151-L157) `SalarySlip.validate`; [salary_slip.py L2482–2508](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2482-L2508) `SalarySlip.compute_component_wise_year_to_date`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

---
