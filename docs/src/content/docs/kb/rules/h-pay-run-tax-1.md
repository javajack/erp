---
title: "H-PAY-RUN-TAX: rules 001 to 120"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 1 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-run-tax-001"></a>

### H-PAY-RUN-TAX-001 · Eligible employees for assignment

`permission` · trigger `api:hrms.payroll.doctype.bulk_salary_structure_assignment.bulk_salary_structure_assignment.BulkSalaryStructureAssignment.get_employees` · applies to Bulk Salary Structure Assignment · confidence high

Apply supplied advanced filters alongside equality on each populated company, employment type, branch, department, designation and grade. Respect Employee permissions and return identifier, name and grade with grade default base pay or zero and zero variable pay. A missing grade match leaves the employee eligible. The query requests dictionaries without an explicit sort or page limit.

**Conditions**

- Only active employees who joined by `from_date` and have no relieving date or leave strictly later qualify. Exclude any submitted assignment starting exactly then, regardless of structure.

**Evidence** [bulk_salary_structure_assignment.py L20–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L20-L62) `BulkSalaryStructureAssignment.get_employees`

**Tests cited** `TestBulkSalaryStructureAssignment.test_get_employees`, `TestBulkSalaryStructureAssignment.test_bulk_assign_structure_respects_employee_user_permissions`

---

<a id="h-pay-run-tax-002"></a>

### H-PAY-RUN-TAX-002 · Dispatch bulk assignment

`automation` · trigger `api:hrms.payroll.doctype.bulk_salary_structure_assignment.bulk_salary_structure_assignment.BulkSalaryStructureAssignment.bulk_assign_structure` · applies to Bulk Salary Structure Assignment · confidence high

Accept POST only. Check structure, effective date and company in that order and require selected employees. Run immediately through 30 rows, otherwise queue with timeout 3000 and show a blue queue alert. The endpoint passes no date pair to the shared validator and does not repeat employee selection.

**Conditions**

- The selection and all required values must be present before dispatch.

**Refused when**

- A missing value stops the action and identifies the required field.
- An empty list stops assignment and requests an employee selection.

**Evidence** [bulk_salary_structure_assignment.py L64–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L64-L77) `BulkSalaryStructureAssignment.bulk_assign_structure`; [utils.py L979–991](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L979-L991) `validate_bulk_tool_fields`; [bulk_salary_structure_assignment.py L65–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L65-L77) `BulkSalaryStructureAssignment.bulk_assign_structure`

**Tests cited** `TestBulkSalaryStructureAssignment.test_bulk_assign_structure`

---

<a id="h-pay-run-tax-003"></a>

### H-PAY-RUN-TAX-003 · Assign each selected employee

`automation` · trigger `called-by:bulk_assign_structure` · applies to Bulk Salary Structure Assignment · confidence high

Save and submit an assignment using the row employee, base and variable pay and the tool’s structure, company, currency, payable account, effective date and tax slab. Substitute the company default if no payable account was supplied. Surround each attempt with a savepoint and on exception roll back that attempt, log and collect the employee as failed. The worker expects all three input keys on every row. A missing employee identifier can also break the failure handler when it tries to identify the row.

**Conditions**

- Process every supplied row independently.

**Steps**

1. Save and submit an assignment using the row employee, base and variable pay and the tool’s structure, company, currency, payable account, effective date and tax slab.
2. Substitute the company default if no payable account was supplied.
3. Surround each attempt with a savepoint and on exception roll back that attempt, log and collect the employee as failed.

**Refused when**

- Missing both accounts fails that employee and requests a company default.
- Currency outside assignment and company currencies fails that employee with the allowed currencies.

**Evidence** [bulk_salary_structure_assignment.py L79–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L79-L121) `BulkSalaryStructureAssignment._bulk_assign_structure`; [salary_structure.py L281–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L281-L322) `create_salary_structure_assignment`

**Tests cited** `TestBulkSalaryStructureAssignment.test_bulk_assign_structure`, `TestBulkSalaryStructureAssignment.test_bulk_assign_structure_respects_employee_user_permissions`

---

<a id="h-pay-run-tax-004"></a>

### H-PAY-RUN-TAX-004 · Report bulk progress

`automation` · trigger `called-by:_bulk_assign_structure` · applies to Bulk Salary Structure Assignment · confidence high

After each attempt publish percentage complete. After commit send the session user successful employee and assignment links and failed employee identifiers.

**Formula**

Progress = processed count × 100 / selection size.

**Evidence** [bulk_salary_structure_assignment.py L104–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L104-L121) `BulkSalaryStructureAssignment._bulk_assign_structure`

---

<a id="h-pay-run-tax-005"></a>

### H-PAY-RUN-TAX-005 · Bulk assignment selectors

`defaulting` · trigger `client` · applies to Bulk Salary Structure Assignment · confidence high

Disable normal save and use assignment as the primary action. On refresh or company change request the company default payable and reload employees. Reload on date, branch, department, employment type, designation or grade change using advanced filters or an empty list. Without a date show an empty grid.

**Conditions**

- Limit structures to submitted active company records and slabs to enabled submitted company records in the selected currency. Limit payable choices to company liability leaves in company or structure currency.

**Steps**

1. Disable normal save and use assignment as the primary action.
2. On refresh or company change request the company default payable and reload employees.
3. Reload on date, branch, department, employment type, designation or grade change using advanced filters or an empty list.
4. Without a date show an empty grid.

**Edge cases**

- Without a date show an empty grid.

**Evidence** [bulk_salary_structure_assignment.js L4–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L4-L106) `<module>`

---

<a id="h-pay-run-tax-006"></a>

### H-PAY-RUN-TAX-006 · Edit selected compensation

`defaulting` · trigger `client` · applies to Bulk Salary Structure Assignment · confidence high

Rendering the employee grid clears selection. Allow numeric editing only for base and variable with minimum zero. While rows are checked offer bulk currency inputs that replace the chosen column for every checked index, removing these actions on deselection. An empty grid requests a date when absent and otherwise reports no unassigned employees matching the filters. The editor returns a numeric conversion of the input.

**Conditions**

- Bulk editing requires checked rows.

**Evidence** [bulk_salary_structure_assignment.js L109–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L109-L192) `<module>`; [bulk_salary_structure_assignment.js L194–239](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L194-L239) `<module>`; [bulk_salary_structure_assignment.js L109–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L109-L151) `<module>`

---

<a id="h-pay-run-tax-007"></a>

### H-PAY-RUN-TAX-007 · Confirm assignment

`validation` · trigger `client` · applies to Bulk Salary Structure Assignment · confidence high

Extract employee, base and variable from checked rows and check the form and selection as described in [H-PAY-RUN-TAX-514](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-514). Warn with employee identifiers for falsy base values and proceed only on acceptance. Confirm the count in all cases before sending the rows with the form frozen.

**Conditions**

- A falsy base requires an extra confirmation.

**Steps**

1. Extract employee, base and variable from checked rows and invoke mandatory field validation.
2. Warn with employee identifiers for falsy base values and proceed only on acceptance.
3. Confirm the count in all cases before sending the rows with the form frozen.

**Evidence** [bulk_salary_structure_assignment.js L241–301](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L241-L301) `<module>`

---

<a id="h-pay-run-tax-008"></a>

### H-PAY-RUN-TAX-008 · Inactive employee gate

`validation` · trigger `validate` · applies to Employee Benefit Application, Employee Incentive, Retention Bonus, Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

The shared employee check accepts a document, mapping or identifier. It looks up a supplied employee and blocks the transaction only for Inactive status. Missing identifiers and other statuses pass this particular check.

**Conditions**

- An employee identifier is present and its status is Inactive.

**Refused when**

- An inactive employee stops validation with a link identifying the employee.

**Evidence** [employee_benefit_application.py L17–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L17-L19) `EmployeeBenefitApplication.validate`; [employee_incentive.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L13-L14) `EmployeeIncentive.validate`; [retention_bonus.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L14-L15) `RetentionBonus.validate`; [employee_tax_exemption_declaration.py L20–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L20-L22) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_proof_submission.py L18–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L18-L20) `EmployeeTaxExemptionProofSubmission.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-pay-run-tax-009"></a>

### H-PAY-RUN-TAX-009 · Require benefit rows

`validation` · trigger `validate` · applies to Employee Benefit Application · confidence high

After the duplicate check, refresh limits and validate amounts only when the application has benefit rows. Otherwise stop validation.

**Conditions**

- The application table is empty.

**Refused when**

- An empty table produces a refusal explaining that the structure provides no applicable benefits.

**Edge cases**

- Otherwise stop validation.

**Evidence** [employee_benefit_application.py L19–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L19-L24) `EmployeeBenefitApplication.validate`

---

<a id="h-pay-run-tax-010"></a>

### H-PAY-RUN-TAX-010 · Unique submitted benefit application

`validation` · trigger `validate` · applies to Employee Benefit Application · confidence high

Look for any submitted application for the same employee and payroll period, without excluding the current name. Draft and cancelled applications do not block validation.

**Conditions**

- A matching submitted application exists.

**Refused when**

- Refuse a duplicate and identify the employee, application and period.

**Edge cases**

- Draft and cancelled applications do not block validation.

**Porting notes**

- The existence check alone cannot serialize simultaneous submissions.

**Evidence** [employee_benefit_application.py L74–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L74-L84) `EmployeeBenefitApplication.validate_duplicate_on_payroll_period`

---

<a id="h-pay-run-tax-011"></a>

### H-PAY-RUN-TAX-011 · Assignment effective on benefit date

`validation` · trigger `called-by:get_benefit_details` · applies to Employee Benefit Claim, Employee Benefit Application · confidence high

Select the most recent submitted assignment for the employee starting on or before the requested date. Return only its name, without a secondary tie breaker.

**Conditions**

- Only assignments effective by the requested date qualify.

**Refused when**

- If no assignment qualifies, refuse with the employee and date.

**Evidence** [employee_benefit_claim.py L218–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L218-L235) `get_salary_structure_assignment`

---

<a id="h-pay-run-tax-012"></a>

### H-PAY-RUN-TAX-012 · Refresh assignment ceilings

`defaulting` · trigger `validate` · applies to Employee Benefit Application · confidence high

Use the employee assignment effective on the application date. Convert its overall maximum to a number and index its Employee Benefit Detail rows by component, restricted to assignment parent type and name. Overwrite each application row maximum from that index. A missing overall maximum becomes zero. Duplicate assignment details use the last returned amount for the component with no explicit ordering. A missing effective assignment stops the refresh.

**Conditions**

- Every requested component must occur in the assignment.

**Refused when**

- An unknown component stops validation and identifies the assignment and component.
- If there is no submitted assignment effective by the application date, identify the employee and date and stop.

**Evidence** [employee_benefit_application.py L26–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L26-L48) `EmployeeBenefitApplication.set_max_benefit_amounts`; [employee_benefit_claim.py L218–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L218-L235) `get_salary_structure_assignment`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="h-pay-run-tax-013"></a>

### H-PAY-RUN-TAX-013 · Individual benefit limits

`validation` · trigger `validate` · applies to Employee Benefit Application · confidence high

Check every requested benefit before summing. Accept a positive amount up to and including its component maximum.

**Conditions**

- The amount is absent, nonpositive or above its row maximum.

**Refused when**

- Missing or nonpositive amounts require a positive amount for the named component.
- An excess is refused with the component and its ceiling.

**Evidence** [employee_benefit_application.py L50–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L50-L65) `EmployeeBenefitApplication.validate_max_benefit`

---

<a id="h-pay-run-tax-014"></a>

### H-PAY-RUN-TAX-014 · Aggregate benefit ceiling

`calculation` · trigger `validate` · applies to Employee Benefit Application · confidence high

Sum numeric benefit amounts and round the sum to two places before comparison. Equality passes and this routine does not write a total back to the form. Apply the system rounding policy in [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230).

**Conditions**

- The rounded sum exceeds `max_benefits`.

**Refused when**

- An excess stops validation with the original sum and maximum.

**Formula**

Reject if rounded(sum of amounts, 2) &gt; `max_benefits`.

**Evidence** [employee_benefit_application.py L65–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L65-L72) `EmployeeBenefitApplication.validate_max_benefit`; [employee_benefit_application.py L50–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L50-L52) `EmployeeBenefitApplication.validate_max_benefit`

---

<a id="h-pay-run-tax-015"></a>

### H-PAY-RUN-TAX-015 · Populate benefit choices

`defaulting` · trigger `api:hrms.payroll.doctype.employee_benefit_application.employee_benefit_application.EmployeeBenefitApplication.set_benefit_components_and_currency` · applies to Employee Benefit Application · confidence high

Clear existing rows before looking up the employee assignment effective on the application date. Read benefits by parent name alone. When rows exist, copy assignment currency and maximum and append the components and ceilings without requested amounts. With no rows leave the header values unchanged.

**Conditions**

- Assignment lookup must succeed and header changes require at least one benefit.

**Refused when**

- If the lookup returns no assignment, report the employee and date and stop.

**Edge cases**

- With no rows leave the header values unchanged.

**Evidence** [employee_benefit_application.py L87–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L87-L118) `EmployeeBenefitApplication.set_benefit_components_and_currency`

---

<a id="h-pay-run-tax-016"></a>

### H-PAY-RUN-TAX-016 · Refresh application components

`defaulting` · trigger `client` · applies to Employee Benefit Application · confidence high

On selecting an employee or changing the date, request replacement components and currency when both values exist. Otherwise clear the table and refresh fields. Clearing the employee alone bypasses the employee handler.

**Conditions**

- The employee change has a value or the date changed.

**Evidence** [employee_benefit_application.js L4–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.js#L4-L23) `<module>`

---

<a id="h-pay-run-tax-017"></a>

### H-PAY-RUN-TAX-017 · Display application balance

`calculation` · trigger `client` · applies to Employee Benefit Application · confidence high

After an amount edit or row removal, clear benefits for a strictly zero maximum. Otherwise include the full numeric amount only for rows whose integer conversion is positive. Write total and remaining benefit without clamping a deficit.

**Conditions**

- An amount changes or a row is removed.

**Formula**

`remaining_benefit` = `max_benefits` − `total_amount`.

**Evidence** [employee_benefit_application.js L25–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.js#L25-L50) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-018"></a>

### H-PAY-RUN-TAX-018 · Refresh claim allowances

`defaulting` · trigger `api:hrms.payroll.doctype.employee_benefit_claim.employee_benefit_claim.EmployeeBenefitClaim.get_benefit_details` · applies to Employee Benefit Claim · confidence high

Validation calls the same lookup before date, amount and duplicate checks. Locate the company period at the payroll date, then the effective assignment and component. Set annual benefit from the component amount and eligibility from the claim calculator including current accrual. Missing period or component sets both outputs to zero. An effective assignment is required even with a submitted application. A missing assignment inside a period stops validation before the outputs are written.

**Conditions**

- Only resolve an assignment inside a period and only calculate eligibility with a matching component.

**Steps**

1. Find the payroll period for the claim date.
2. If a period exists, resolve the assignment and component.
3. Write both benefit amounts, using zero for missing period or component.

**Refused when**

- Report the employee and payroll date if no submitted assignment starts by that date.

**Edge cases**

- Missing period or component sets both outputs to zero.

**Evidence** [employee_benefit_claim.py L17–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L17-L20) `EmployeeBenefitClaim.validate`; [employee_benefit_claim.py L96–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L96-L122) `EmployeeBenefitClaim.get_benefit_details`; [employee_benefit_claim.py L218–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L218-L235) `get_salary_structure_assignment`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`

---

<a id="h-pay-run-tax-019"></a>

### H-PAY-RUN-TAX-019 · Choose benefit source

`defaulting` · trigger `called-by:get_benefit_details` · applies to Employee Benefit Claim, Employee Benefit Application · confidence high

Prefer the submitted employee application for the period. Without one use the supplied assignment only when applications are optional. Join the chosen child table to the selected salary component by name and restrict to the chosen parent. Take the first amount, payout method, name and payment day dependency or return no detail without a parent or match. Application details come from Employee Benefit Application Detail and assignment details from Employee Benefit Detail. Applications are optional by default. There is no explicit ordering of matching component rows.

**Conditions**

- An eligible parent and matching component must exist.

**Settings**

- Payroll Settings `mandatory_benefit_application` prevents assignment fallback.

**Evidence** [employee_benefit_claim.py L124–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L124-L150) `EmployeeBenefitClaim.get_component_details`; [salary_slip.py L2547–2578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2547-L2578) `<module>`; [payroll_settings.json L196–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L196-L202) `<module>`

---

<a id="h-pay-run-tax-020"></a>

### H-PAY-RUN-TAX-020 · Preview current accrual

`calculation` · trigger `called-by:get_benefit_details` · applies to Employee Benefit Claim · confidence high

For components accrued per cycle and payable only upon claim, preview a slip for the assigned structure and employee at the payroll date. Take the first matching accrued benefit amount. Return zero for no match or any other payout method. Use the latest submitted assignment effective by that date and enforce employee read rights. Take zero only for an absent amount key on a matched row. A present null is returned unchanged. Preview uses the full inclusive cycle for both working and payment days.

**Conditions**

- Only the accrual on claim method invokes a preview.

**Refused when**

- Deny the preview when the employee cannot be read.

**Formula**

Current accrual = first matching preview amount or zero.

**Evidence** [employee_benefit_claim.py L152–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L152-L157) `EmployeeBenefitClaim._get_current_month_benefit_amount`; [employee_benefit_claim.py L159–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L159-L171) `EmployeeBenefitClaim.preview_salary_slip_and_fetch_current_month_benefit_amount`; [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`; [salary_structure.py L349–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L349-L368) `make_salary_slip`; [salary_structure.py L371–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L414) `_make_salary_slip`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`

---

<a id="h-pay-run-tax-021"></a>

### H-PAY-RUN-TAX-021 · Claim component search

`permission` · trigger `api:hrms.payroll.doctype.employee_benefit_claim.employee_benefit_claim.get_benefit_components` · applies to Employee Benefit Claim · confidence high

Require Employee read access before checking inputs. Resolve assignment, company period and benefit parent for the employee and date. Return only linked components payable on claim from accruals or claimable in full. Ignore search text and pagination. Missing employee, date or parent gives an empty list, as do lookup exceptions after logging.

**Conditions**

- Employee and date are supplied and the employee is readable.

**Refused when**

- Employee read denial raises a permission error before exception handling.

**Edge cases**

- Missing employee, date or parent gives an empty list, as do lookup exceptions after logging.

**Evidence** [employee_benefit_claim.py L175–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L175-L215) `get_benefit_components`

---

<a id="h-pay-run-tax-022"></a>

### H-PAY-RUN-TAX-022 · Claim payroll date

`validation` · trigger `validate` · applies to Employee Benefit Claim · confidence high

Compare payroll date as a date with today. Today and future dates can proceed to amount checks.

**Conditions**

- The payroll date precedes today.

**Refused when**

- Reject a past date and request a current or future payroll date.

**Evidence** [employee_benefit_claim.py L22–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L22-L28) `EmployeeBenefitClaim.validate_date_and_benefit_claim_amount`

---

<a id="h-pay-run-tax-023"></a>

### H-PAY-RUN-TAX-023 · Claim amount bounds

`validation` · trigger `validate` · applies to Employee Benefit Claim · confidence high

Require a strictly positive claim no larger than the calculated eligibility. Equality with a positive ceiling is accepted.

**Conditions**

- The amount is nonpositive or exceeds `max_amount_eligible`.

**Refused when**

- A nonpositive claim is refused with a request for a positive amount.
- An excess is refused with the employee and eligible limit.

**Evidence** [employee_benefit_claim.py L30–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L30-L38) `EmployeeBenefitClaim.validate_date_and_benefit_claim_amount`

---

<a id="h-pay-run-tax-024"></a>

### H-PAY-RUN-TAX-024 · Monthly claim uniqueness

`validation` · trigger `validate` · applies to Employee Benefit Claim · confidence high

Search from the first through last day of the payroll date’s calendar month for another submitted claim by the same employee for this earning component. Exclude the current name. The search uses neither payroll frequency nor company.

**Conditions**

- Another matching submitted claim exists.

**Refused when**

- Refuse a second claim with employee, component, month and a link to the existing claim.

**Porting notes**

- Concurrent checks could both pass before either submission is visible.

**Evidence** [employee_benefit_claim.py L40–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L40-L58) `EmployeeBenefitClaim.validate_duplicate_claim`; [employee_benefit_claim.py L63–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L63-L77) `EmployeeBenefitClaim.get_existing_claim_for_month`

---

<a id="h-pay-run-tax-025"></a>

### H-PAY-RUN-TAX-025 · Claim salary supplement

`integration` · trigger `on_submit` · applies to Employee Benefit Claim · confidence high

Submit Additional Salary for the claim company, employee, currency, earning component, payroll date and claimed amount. Reference the claim type and name and disable replacement of structure pay.

**Evidence** [employee_benefit_claim.py L60–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L60-L61) `EmployeeBenefitClaim.on_submit`; [employee_benefit_claim.py L79–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L79-L93) `EmployeeBenefitClaim.create_additional_salary`

---

<a id="h-pay-run-tax-026"></a>

### H-PAY-RUN-TAX-026 · Refresh claim form

`defaulting` · trigger `client` · applies to Employee Benefit Claim · confidence high

Search components using employee, payroll date and company. On employee change clear the component, request currency for a selected employee and use a returned value. Clear eligibility and claim when the component is empty. Component selection refreshes benefit details and clearing it resets eligibility and yearly benefit.

**Conditions**

- Currency retrieval requires an employee and benefit retrieval requires a component.

**Evidence** [employee_benefit_claim.js L3–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.js#L3-L48) `<module>`

---

<a id="h-pay-run-tax-027"></a>

### H-PAY-RUN-TAX-027 · Restrict ledger components

`validation` · trigger `validate` · applies to Employee Benefit Ledger · confidence high

Read component type from cache. Only an earning component passes benefit ledger validation.

**Conditions**

- The cached type differs from Earning.

**Refused when**

- Refuse other types with the offending component and the earning requirement.

**Evidence** [employee_benefit_ledger.py L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L11-L18) `EmployeeBenefitLedger.validate`

---

<a id="h-pay-run-tax-028"></a>

### H-PAY-RUN-TAX-028 · Record benefit movements

`posting` · trigger `on_submit` · applies to Employee Benefit Ledger, Salary Slip · confidence high

Insert a benefit ledger record per supplied component with employee, employee name, company, posting date and slip name from the reference, period from arguments and component, amount, transaction type and remarks from the row. Default omitted annual amount and flexibility flag to zero. The deletion argument does not change insertion.

**Conditions**

- The helper returns immediately for absent arguments or a missing or empty component list. The slip calls it only for staged movements after updating linked settlement statuses.

**Edge cases**

- With staged movements the slip reads the period name and the benefit parent and detail type directly. A missing period can fail before any movement is inserted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Accrual increases available benefit | Payout reduces available benefit | Component amount without conversion | Deletion by slip reference on cancellation or deletion |

**Evidence** [employee_benefit_ledger.py L21–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L21-L55) `create_employee_benefit_ledger_entry`; [employee_benefit_ledger.py L73–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L73-L73) `create_employee_benefit_ledger_entry`; [salary_slip.py L236–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L236-L244) `SalarySlip.create_benefits_ledger_entry`; [salary_slip.py L209–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L209-L210) `SalarySlip.on_submit`; [accrued_earnings_report.py L157–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L157-L165) `get_data`; [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`; [salary_slip.py L246–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L250) `SalarySlip.on_cancel`; [salary_slip.py L281–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L281-L288) `SalarySlip.on_trash`; [salary_slip.py L193–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L210) `SalarySlip.on_submit`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-run-tax-029"></a>

### H-PAY-RUN-TAX-029 · Resolve flexible benefit reference

`defaulting` · trigger `called-by:create_employee_benefit_ledger_entry` · applies to Employee Benefit Ledger · confidence high

For a flexibility flag equal to one, record the supplied parent and use Salary Structure Assignment for Employee Benefit Detail or Employee Benefit Application otherwise. If the annual amount is falsy, fetch the parent component amount from the supplied detail type, falling back to zero. Other rows skip reference enrichment.

**Conditions**

- Only flexible rows receive references and only a falsy yearly benefit is replaced.

**Evidence** [employee_benefit_ledger.py L36–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L36-L41) `create_employee_benefit_ledger_entry`; [employee_benefit_ledger.py L56–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L56-L73) `create_employee_benefit_ledger_entry`

---

<a id="h-pay-run-tax-030"></a>

### H-PAY-RUN-TAX-030 · Remove benefit movements

`state` · trigger `on_cancel` · applies to Employee Benefit Ledger · confidence high

On salary slip cancellation or deletion remove all benefit ledger records whose salary slip matches its name. The general deletion routine accepts any supplied reference field and value and physically deletes matches.

**Conditions**

- Only records equal to the supplied reference value are removed.

**Evidence** [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`; [salary_slip.py L246–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L250) `SalarySlip.on_cancel`; [salary_slip.py L281–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L281-L288) `SalarySlip.on_trash`

---

<a id="h-pay-run-tax-031"></a>

### H-PAY-RUN-TAX-031 · Accumulate benefit movements

`calculation` · trigger `called-by:get_max_claim_eligible` · applies to Employee Benefit Ledger · confidence high

For one employee, component and payroll period, sum all ledger amounts separately by transaction type. Default missing accruals and payouts to zero and convert each total at Employee Benefit Detail amount precision before eligibility calculations. Use the precision conversion in [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) separately on each total. No company or document status filter is applied.

**Conditions**

- Employee, component and period must all match.

**Formula**

Movement total per type = sum of matching row amounts.

**Evidence** [employee_benefit_ledger.py L109–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L109-L128) `get_benefit_amount`; [employee_benefit_ledger.py L84–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L84-L91) `get_max_claim_eligible`; [employee_benefit_ledger.py L109–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L109-L128) `get_benefit_amount`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-run-tax-032"></a>

### H-PAY-RUN-TAX-032 · Claim against accruals

`calculation` · trigger `called-by:get_benefit_details` · applies to Employee Benefit Ledger · confidence high

For accruals payable on claim, add current month benefit, default zero, to the precision adjusted accrual. Subtract paid benefits and convert the result at Employee Benefit Detail amount precision. Equality yields zero.

**Conditions**

- The component accrues each cycle and pays only on claim.

**Refused when**

- If payouts exceed augmented accruals, refuse with both totals, benefit and period.

**Formula**

Eligible = rounded accrued balance including current benefit less paid, at detail amount precision.

**Evidence** [employee_benefit_ledger.py L84–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L84-L102) `get_max_claim_eligible`

---

<a id="h-pay-run-tax-033"></a>

### H-PAY-RUN-TAX-033 · Claim against annual allowance

`calculation` · trigger `called-by:get_benefit_details` · applies to Employee Benefit Ledger · confidence high

For a full benefit claim subtract payouts at detail amount precision from the component amount. Do not round the difference again or impose a floor. The initialized eligibility for unhandled methods is zero.

**Conditions**

- The payout method allows a full claim.

**Formula**

Eligible = annual amount − paid.

**Evidence** [employee_benefit_ledger.py L84–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L84-L91) `get_max_claim_eligible`; [employee_benefit_ledger.py L103–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L103-L106) `get_max_claim_eligible`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-034"></a>

### H-PAY-RUN-TAX-034 · Benefit ledger display

`permission` · trigger `client` · applies to Employee Benefit Ledger · confidence high

Refresh locks the ledger form and hides its primary action. The list distinguishes accruals in blue and payouts in orange and leaves other transaction types unchanged.

**Evidence** [employee_benefit_ledger.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.js#L4-L9) `<module>`; [employee_benefit_ledger_list.js L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger_list.js#L1-L12) `<module>`

---

<a id="h-pay-run-tax-035"></a>

### H-PAY-RUN-TAX-035 · Incentive assignment prerequisite

`validation` · trigger `validate` · applies to Employee Incentive · confidence high

After the employee check require some salary structure assignment for that employee. This existence check imposes no date, submission or company condition.

**Conditions**

- No assignment exists for the employee.
- Employee validation must pass first.

**Refused when**

- Refuse the incentive and request a structure assignment.

**Evidence** [employee_incentive.py L13–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L13-L15) `EmployeeIncentive.validate`; [employee_incentive.py L17–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L17-L23) `EmployeeIncentive.validate_salary_structure`

---

<a id="h-pay-run-tax-036"></a>

### H-PAY-RUN-TAX-036 · Submit incentive supplement

`integration` · trigger `on_submit` · applies to Employee Incentive · confidence high

Create and submit Additional Salary with the employee master’s company, incentive employee, currency, component, amount and payroll date. Reference the incentive by type and name and keep structure earnings additive.

**Evidence** [employee_incentive.py L25–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L25-L38) `EmployeeIncentive.on_submit`

---

<a id="h-pay-run-tax-037"></a>

### H-PAY-RUN-TAX-037 · Incentive form choices

`defaulting` · trigger `client` · applies to Employee Incentive · confidence high

Offer active employees. On selection request employee currency and company, using returned values and restricting components to company earnings when company is available. Clearing employee clears company.

**Conditions**

- Only set a component query with a company and fetch currency with an employee.

**Evidence** [employee_incentive.js L4–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.js#L4-L69) `<module>`

---

<a id="h-pay-run-tax-038"></a>

### H-PAY-RUN-TAX-038 · Employee currency lookup

`permission` · trigger `client` · applies to Employee Incentive, Employee Benefit Claim, Retention Bonus, Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

After checking read access use currency from the employee’s latest submitted assignment by descending effective date, even when future dated. Apply a returned currency to the employee’s form.

**Conditions**

- The user selects an employee.

**Refused when**

- Deny lookup without Employee read permission.
- If no currency is returned, instruct the user to assign a structure.

**Evidence** [employee_incentive.js L56–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.js#L56-L69) `<module>`; [employee_benefit_claim.js L16–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.js#L16-L30) `<module>`; [retention_bonus.js L27–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.js#L27-L42) `<module>`; [salary_structure_assignment.py L591–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L591-L605) `get_employee_currency`; [employee_tax_exemption_declaration.js L57–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.js#L57-L76) `<module>`; [employee_tax_exemption_proof_submission.js L66–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.js#L66-L85) `<module>`

---

<a id="h-pay-run-tax-039"></a>

### H-PAY-RUN-TAX-039 · Bonus payment date

`validation` · trigger `validate` · applies to Retention Bonus · confidence high

After checking employee status, compare the bonus payment date to today. Same day payment is permitted.

**Conditions**

- Payment date is earlier than today.

**Refused when**

- A past payment date is refused as too early.

**Evidence** [retention_bonus.py L14–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L14-L17) `RetentionBonus.validate`

---

<a id="h-pay-run-tax-040"></a>

### H-PAY-RUN-TAX-040 · New retention supplement

`integration` · trigger `on_submit` · applies to Retention Bonus · confidence high

Look for an enabled submitted Additional Salary matching employee, component, bonus date, document company and exact reference type and name. When absent, submit one using the employee master company and bonus amount, without overwriting structure pay or explicitly assigning currency. The new record references this bonus by type and name. This branch leaves the bonus link untouched.

**Conditions**

- No matching supplement exists.

**Evidence** [retention_bonus.py L19–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L19-L34) `RetentionBonus.on_submit`; [retention_bonus.py L56–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L56-L69) `RetentionBonus.get_additional_salary`

---

<a id="h-pay-run-tax-041"></a>

### H-PAY-RUN-TAX-041 · Increase existing bonus

`calculation` · trigger `on_submit` · applies to Retention Bonus · confidence medium

For a matching enabled submitted supplement with the same employee, component, date, company and bonus reference, directly increase its amount and store its name on the bonus.

**Conditions**

- An existing salary matches all reference and payroll fields.

**Open questions**

- The controller writes `additional_salary` but the Retention Bonus definition has no such field. Does the target installation add it?

**Formula**

New amount = stored amount + `bonus_amount`.

**Evidence** [retention_bonus.py L36–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L36-L41) `RetentionBonus.on_submit`; [retention_bonus.py L56–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L56-L69) `RetentionBonus.get_additional_salary`; [retention_bonus.json L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L1-L26) `<module>`

---

<a id="h-pay-run-tax-042"></a>

### H-PAY-RUN-TAX-042 · Reverse retention supplement

`state` · trigger `on_cancel` · applies to Retention Bonus · confidence high

Find the enabled submitted supplement by employee, component, date, company and exact bonus reference. Subtract the bonus, cancelling the supplement only at exactly zero. Write any other difference directly, including negative values. Missing matches do nothing.

**Conditions**

- A matching submitted enabled salary exists.

**Edge cases**

- Missing matches do nothing.

**Formula**

Remainder = stored amount − `bonus_amount`.

**Evidence** [retention_bonus.py L43–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L43-L52) `RetentionBonus.on_cancel`; [retention_bonus.py L56–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L56-L69) `RetentionBonus.get_additional_salary`

---

<a id="h-pay-run-tax-043"></a>

### H-PAY-RUN-TAX-043 · Retention selectors

`defaulting` · trigger `client` · applies to Retention Bonus · confidence high

Warn if the company is missing but still filter employees to active staff in the selected company. Offer earning components and apply currency returned for a selected employee.

**Conditions**

- Only query currency for a populated employee.

**Evidence** [retention_bonus.js L4–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.js#L4-L42) `<module>`

---

<a id="h-pay-run-tax-044"></a>

### H-PAY-RUN-TAX-044 · Retention reminder

`automation` · trigger `scheduler:Days Before` · applies to Retention Bonus · confidence high

The enabled date based notification targets HR Manager by email before the bonus payment date. It identifies employee and due date without a print attachment. The notification context hook adds nothing.

**Conditions**

- The bonus is submitted and payment is 14 days away.

**Evidence** [retention_bonus.py L1–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/notification/retention_bonus/retention_bonus.py#L1-L3) `get_context`; [retention_bonus.json L1–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/notification/retention_bonus/retention_bonus.json#L1-L27) `<module>`

---

<a id="h-pay-run-tax-045"></a>

### H-PAY-RUN-TAX-045 · Subcategory ceiling

`validation` · trigger `validate` · applies to Employee Tax Exemption Sub Category · confidence high

Read the parent category maximum. Convert both maxima to numbers and allow equality or a smaller subcategory limit.

**Conditions**

- The numeric subcategory maximum exceeds the parent maximum.

**Refused when**

- Reject the higher limit and show the parent name and maximum.

**Evidence** [employee_tax_exemption_sub_category.py L26–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_sub_category/employee_tax_exemption_sub_category.py#L26-L35) `EmployeeTaxExemptionSubCategory.validate`

---

<a id="h-pay-run-tax-046"></a>

### H-PAY-RUN-TAX-046 · Repeated exemption subcategory

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

After employee validation scan declaration or proof lines in order. Multiple subcategories in the same category are allowed, but each subcategory may occur only once.

**Conditions**

- A subcategory has already occurred in this document.

**Refused when**

- Stop at the repeated subcategory and identify it.

**Evidence** [employee_tax_exemption_declaration.py L20–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L20-L28) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_proof_submission.py L18–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L18-L26) `EmployeeTaxExemptionProofSubmission.validate`; [utils.py L284–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L284-L289) `validate_tax_declaration`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_duplicate_category_in_declaration`, `TestEmployeeTaxExemptionProofSubmission.test_duplicate_category_in_proof_submission`

---

<a id="h-pay-run-tax-047"></a>

### H-PAY-RUN-TAX-047 · Unique exemption document

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

Before declaration totals but after proof calculations, check the same document type for another name with matching employee and period and document status below two. Drafts block duplicates too. Declaration and proof do not conflict with each other.

**Conditions**

- Another draft or submitted document matches type, employee and period.

**Refused when**

- Reject with the existing document type, employee and period.

**Evidence** [employee_tax_exemption_declaration.py L20–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L20-L28) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_proof_submission.py L18–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L18-L26) `EmployeeTaxExemptionProofSubmission.validate`; [utils.py L267–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L267-L281) `validate_duplicate_exemption_for_payroll_period`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_duplicate_entry_for_payroll_period`

---

<a id="h-pay-run-tax-048"></a>

### H-PAY-RUN-TAX-048 · Gross exemption requests

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

Reset total declared to zero and add each numeric declaration amount. For proof, start instead with numeric rent payment and add all numeric proof amounts. Neither gross measure applies a ceiling.

**Formula**

Declared = sum of declarations. Actual = `house_rent_payment_amount` + sum of proofs.

**Evidence** [employee_tax_exemption_declaration.py L30–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L30-L33) `EmployeeTaxExemptionDeclaration.set_total_declared_amount`; [employee_tax_exemption_proof_submission.py L28–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L28-L31) `EmployeeTaxExemptionProofSubmission.set_total_actual_amount`

**Tests cited** `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`

---

<a id="h-pay-run-tax-049"></a>

### H-PAY-RUN-TAX-049 · Cap exemption amounts

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence medium

Refresh each row’s category and maximum from its subcategory if found, otherwise retain row values. Group by category and look up its maximum when absent or falsy. Cap each numeric amount at its truthy row maximum and cap each running category total after every addition at its truthy category maximum. Sum the resulting totals at the destination exemption field precision. The row amounts themselves remain unchanged. Missing amounts contribute zero, and a negative amount can reduce a previously capped running total.

**Conditions**

- Apply a ceiling only when truthy and exceeded.

**Steps**

1. Refresh each row’s category and maximum from its subcategory if found, otherwise retain row values.
2. Group by category and look up its maximum when absent or falsy.
3. Cap each numeric amount at its truthy row maximum and cap each running category total after every addition at its truthy category maximum.
4. Sum the resulting totals at the destination exemption field precision.

**Porting notes**

- The proof test checks an exception class without isolating its cause. Its later assertions refer to methods without invoking them.

**Open questions**

- Which independent validation causes the proof test to expect rejection above the category maximum when this helper caps the amount?

**Formula**

Allowed = sum of capped category accumulators before housing relief.

**Evidence** [employee_tax_exemption_declaration.py L35–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L35-L38) `EmployeeTaxExemptionDeclaration.set_total_exemption_amount`; [employee_tax_exemption_proof_submission.py L33–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L33-L36) `EmployeeTaxExemptionProofSubmission.set_total_exemption_amount`; [utils.py L292–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L292-L325) `get_total_exemption_amount`; [test_employee_tax_exemption_proof_submission.py L34–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/test_employee_tax_exemption_proof_submission.py#L34-L67) `TestEmployeeTaxExemptionProofSubmission.test_exemption_amount_lesser_than_category_max`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_exemption_amount`, `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`, `TestEmployeeTaxExemptionProofSubmission.test_exemption_amount_lesser_than_category_max`

---

<a id="h-pay-run-tax-050"></a>

### H-PAY-RUN-TAX-050 · Declaration housing fields

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration · confidence high

Reset structure housing allowance and annual and monthly exemptions to zero. For nonzero monthly rent request regional relief. Only with a result, add annual relief to the exemption total and set allowance and both exemptions, each converted at its own field precision. The default provider returns no values.

**Conditions**

- Monthly rent and a nonempty regional result are required for enrichment.

**Edge cases**

- Only with a result, add annual relief to the exemption total and set allowance and both exemptions, each converted at its own field precision.

**Formula**

Updated total = prior total + annual relief, converted at total precision.

**Evidence** [employee_tax_exemption_declaration.py L40–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L40-L57) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [utils.py L767–771](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L767-L771) `calculate_annual_eligible_hra_exemption`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_submitted_by_employee`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-051"></a>

### H-PAY-RUN-TAX-051 · Proof housing fields

`calculation` · trigger `validate` · applies to Employee Tax Exemption Proof Submission · confidence high

Reset monthly exemption, monthly rent and eligible total to zero. For a truthy rent payment request regional calculation. Only on a nonempty result add eligible relief to the exemption amount and populate the three fields, each output at its own precision. The default provider returns no values.

**Conditions**

- Rent payment and regional result are truthy.

**Edge cases**

- Only on a nonempty result add eligible relief to the exemption amount and populate the three fields, each output at its own precision.

**Formula**

Updated exemption = prior exemption + total eligible housing relief.

**Evidence** [employee_tax_exemption_proof_submission.py L38–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L38-L54) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`; [utils.py L774–778](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L774-L778) `calculate_hra_exemption_for_period`

**Tests cited** `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`

---

<a id="h-pay-run-tax-052"></a>

### H-PAY-RUN-TAX-052 · Indian housing prerequisites

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

For Indian housing relief require both company components. Take submitted employee assignments starting within the period in effective order. If none starts at period opening, prepend the latest earlier submitted assignment if available. Clamp earlier starts to period opening. Absence of assignments permits a draft with zero amounts.

**Conditions**

- The Indian override runs for monthly rent. The assignment requirement applies at submission.

**Settings**

- Company `basic_component` and `hra_component` identify qualifying earnings.

**Refused when**

- Missing either component requires configuring both in the linked company.
- With no assignments at submitted status, require a submitted structure first.

**Evidence** [employee_tax_exemption_declaration.py L42–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L42-L43) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [hooks.py L317–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L317-L322) `<module>`; [utils.py L11–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L11-L37) `calculate_annual_eligible_hra_exemption`; [utils.py L677–701](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L677-L701) `get_salary_assignments`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_multiple_assignments`

---

<a id="h-pay-run-tax-053"></a>

### H-PAY-RUN-TAX-053 · Indian assignment earnings

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

For each assignment whose structure includes housing in earnings, preview a slip at the adjusted start bypassing mapper permissions but checking employee read access. Read basic and housing earnings starting at zero, stopping when both are truthy. Accumulate each by frequency through the day before the next assignment or through period end for the last. The basic comparison takes priority when the identifiers coincide. Each new match replaces the preceding amount until the early exit.

**Conditions**

- The structure must have an earnings detail matching the housing component.
- Employee read access is required.

**Steps**

1. For each assignment whose structure includes housing in earnings, preview a slip at the adjusted start bypassing mapper permissions but checking employee read access.
2. Read basic and housing earnings starting at zero, stopping when both are truthy.
3. Accumulate each by frequency through the day before the next assignment or through period end for the last.

**Refused when**

- Missing Employee read permission prevents preview.

**Formula**

Annual component = sum of frequency adjusted preview earnings over qualifying intervals.

**Evidence** [employee_tax_exemption_declaration.py L42–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L42-L43) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [utils.py L39–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L39-L54) `calculate_annual_eligible_hra_exemption`; [utils.py L79–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L79-L88) `has_hra_component`; [utils.py L91–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L91-L103) `get_end_date_for_assignment`; [utils.py L106–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L106-L123) `get_component_amt_from_salary_slip`; [salary_structure.py L371–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L414) `_make_salary_slip`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_submitted_by_employee`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_multiple_assignments`

---

<a id="h-pay-run-tax-054"></a>

### H-PAY-RUN-TAX-054 · Indian housing frequency factors

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

Multiply each preview amount by inclusive days for daily pay, whole weeks for weekly pay or whole fortnights for fortnightly pay. Monthly uses inclusive calendar months ignoring day numbers. Bimonthly uses half that month count without flooring. Unrecognized frequencies have no return value.

**Conditions**

- Apply the factor for the assignment frequency.

**Formula**

Days = end − start + 1. Weekly multiplier = floor(days / 7). Fortnightly multiplier = floor(days / 14). Months = year difference × 12 + month difference + 1.

**Evidence** [employee_tax_exemption_declaration.py L42–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L42-L43) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [utils.py L145–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L145-L157) `get_component_pay`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_daily_payroll_frequency`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_weekly_payroll_frequency`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_fortnightly_payroll_frequency`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_bimonthly_payroll_frequency`

---

<a id="h-pay-run-tax-055"></a>

### H-PAY-RUN-TAX-055 · Indian annual rent relief

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

For nonzero allowance and rent take the smallest of annual allowance, annualized rent less a tenth of annual basic and the location share of basic. Floor nonpositive relief at zero. Divide positive relief by twelve even for partial coverage.

**Conditions**

- Housing earnings and monthly rent are truthy.

**Formula**

Annual relief = max(0, min(`annual_hra`, `monthly_house_rent` × 12 − `annual_basic` × 0.1, `annual_basic` × (0.5 for metro else 0.4))). Monthly relief = annual relief / 12.

**Evidence** [employee_tax_exemption_declaration.py L42–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L42-L45) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [utils.py L56–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L56-L75) `calculate_annual_eligible_hra_exemption`; [utils.py L126–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L126-L142) `calculate_hra_exemption`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_multiple_assignments`, `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`

---

<a id="h-pay-run-tax-056"></a>

### H-PAY-RUN-TAX-056 · Indian proof interval

`validation` · trigger `validate` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

When rent is paid require both rental dates and a difference of at least fourteen days. This admits fifteen inclusive days.

**Conditions**

- The Indian proof calculation receives a truthy rent payment.

**Refused when**

- Missing either endpoint requires both rental dates.
- A difference below 14 days fails the minimum rental duration check.

**Evidence** [employee_tax_exemption_proof_submission.py L40–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L40-L41) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`; [hooks.py L317–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L317-L322) `<module>`; [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `calculate_hra_exemption_for_period`; [utils.py L160–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L160-L165) `validate_house_rent_dates`

---

<a id="h-pay-run-tax-057"></a>

### H-PAY-RUN-TAX-057 · Indian overlapping rent

`validation` · trigger `validate` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

For Indian proofs skip the rental overlap check without a truthy rent payment. Otherwise require both dates and at least fourteen elapsed days, then search submitted proofs for the same employee and period with either rental endpoint inside the proposed inclusive range. Return the first conflict without explicit ordering or name exclusion. A strictly enclosing stored interval escapes this test.

**Conditions**

- Rent payment is truthy, both rental dates exist and their difference is at least 14 days.

**Refused when**

- Reject the overlap and identify the first conflicting proof.
- Missing either endpoint requires both rental dates.
- A difference below 14 days fails the minimum rental duration check.

**Edge cases**

- No name exclusion is applied and a strictly enclosing interval escapes this particular search.

**Evidence** [employee_tax_exemption_proof_submission.py L40–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L40-L41) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`; [utils.py L167–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L167-L183) `validate_house_rent_dates`; [utils.py L160–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L160-L165) `validate_house_rent_dates`; [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `calculate_hra_exemption_for_period`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-058"></a>

### H-PAY-RUN-TAX-058 · Indian rent proration

`calculation` · trigger `validate` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

After validating dates, convert inclusive rental days to months of thirty days rounded to the nearest half using ties to even. Store payment divided by that factor as monthly rent before annual calculation. Multiply a truthy monthly exemption by the same factor or use zero.

**Conditions**

- A rent payment is present and dates pass validation.

**Steps**

1. After validating dates, convert inclusive rental days to months of thirty days rounded to the nearest half using ties to even.
2. Store payment divided by that factor as monthly rent before annual calculation.
3. Multiply a truthy monthly exemption by the same factor or use zero.

**Formula**

Factor = round((end − start + 1) / 30 × 2) / 2. Eligible relief = monthly exemption × factor.

**Evidence** [employee_tax_exemption_proof_submission.py L40–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L40-L44) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`; [utils.py L186–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L204) `calculate_hra_exemption_for_period`

**Tests cited** `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`

---

<a id="h-pay-run-tax-059"></a>

### H-PAY-RUN-TAX-059 · Map proof from declaration

`integration` · trigger `api:hrms.payroll.doctype.employee_tax_exemption_declaration.employee_tax_exemption_declaration.make_proof_submission` · applies to Employee Tax Exemption Declaration · confidence high

Map a named declaration into a new or supplied proof submission. Exclude monthly rent and monthly exemption from header copying. Map declaration categories to proof details only for an empty target table. Return the mapped document without submitting it.

**Conditions**

- Only an empty target table receives mapped rows.

**Evidence** [employee_tax_exemption_declaration.py L61–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L61-L78) `make_proof_submission`

---

<a id="h-pay-run-tax-060"></a>

### H-PAY-RUN-TAX-060 · Exemption form selection

`defaulting` · trigger `client` · applies to Employee Tax Exemption Declaration · confidence high

Offer active employees and active subcategories and fetch currency on employee selection. Restrict payroll periods by company when employee and company are set. Otherwise prompt separately for missing values on declarations and prompt for employee on proofs. Submitted declarations offer proof creation. Refresh proof fields on currency change.

**Conditions**

- Both employee and company are required for the period filter. Only submitted declarations expose the creation action.

**Evidence** [employee_tax_exemption_declaration.js L4–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.js#L4-L77) `<module>`; [employee_tax_exemption_proof_submission.js L4–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.js#L4-L33) `<module>`; [employee_tax_exemption_proof_submission.js L62–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.js#L62-L86) `<module>`

---

<a id="h-pay-run-tax-061"></a>

### H-PAY-RUN-TAX-061 · Import declaration details

`defaulting` · trigger `client` · applies to Employee Tax Exemption Proof Submission · confidence high

Show the header attachment only when populated. On a draft proof offer mapping from submitted declarations for the company using creation date, additionally filtering by employee and period when present and presetting employee when available.

**Conditions**

- Only drafts offer import.

**Evidence** [employee_tax_exemption_proof_submission.js L35–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.js#L35-L60) `<module>`

---

<a id="h-pay-run-tax-062"></a>

### H-PAY-RUN-TAX-062 · Slab currency

`defaulting` · trigger `validate` · applies to Income Tax Slab · confidence high

Overwrite the tax slab currency with company currency when company is set. Otherwise retain the entered currency.

**Conditions**

- A company is present.

**Evidence** [income_tax_slab.py L17–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L17-L19) `IncomeTaxSlab.validate`

---

<a id="h-pay-run-tax-063"></a>

### H-PAY-RUN-TAX-063 · Assign submitted slab

`defaulting` · trigger `client` · applies to Income Tax Slab · confidence high

Only submitted slabs offer creation of a salary structure assignment. Open a new assignment with this slab preselected and refresh slab fields on currency changes.

**Conditions**

- Document status equals one for the creation action.

**Evidence** [income_tax_slab.js L4–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.js#L4-L24) `<module>`

---

<a id="h-pay-run-tax-064"></a>

### H-PAY-RUN-TAX-064 · Inclusive relief threshold

`calculation` · trigger `called-by:calculate_variable_tax` · applies to Income Tax Slab · confidence high

Use empty evaluation maps for missing or falsy contexts. At or below the slab relief limit return zero tax and zero charges immediately. Higher income proceeds to progressive tax.

**Conditions**

- Annual taxable earnings do not exceed `tax_relief_limit` for the early exit.

**Formula**

Tax and charges both equal zero through the relief limit.

**Evidence** [income_tax_slab.py L22–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L22-L31) `calculate_tax_by_tax_slab`

**Tests cited** `TestIncomeTaxSlab.test_zero_tax_below_relief_limit`, `TestIncomeTaxSlab.test_tax_calculated_above_relief_limit`

---

<a id="h-pay-run-tax-065"></a>

### H-PAY-RUN-TAX-065 · Order eligible bands

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Income Tax Slab · confidence high

Inject annual taxable earnings into evaluation locals. Sort by numeric lower amount ascending and skip trimmed nonempty conditions evaluating false. For each accepted band whose start is exactly one above the previous accepted upper amount, use that previous upper amount as start. A skipped row does not advance the boundary. Numeric conversion follows [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230), so a missing or unparseable lower amount sorts as zero. Equal lower amounts retain their input order.

**Conditions**

- A previous upper bound exists and the gap equals one for adjustment.

**Formula**

Adjusted start = previous upper bound when original start = previous upper bound + 1, else original start.

**Evidence** [income_tax_slab.py L46–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L46-L59) `calculate_base_tax_from_tax_slabs`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestIncomeTaxSlab.test_shared_boundaries_do_not_tax_the_boundary_twice`, `TestIncomeTaxSlab.test_plus_one_boundaries_match_shared_boundaries`, `TestIncomeTaxSlab.test_fractional_income_is_taxed_in_plus_one_gap`, `TestIncomeTaxSlab.test_slabs_are_applied_in_amount_order_after_conditions`

---

<a id="h-pay-run-tax-066"></a>

### H-PAY-RUN-TAX-066 · Progressive tax accumulation

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Income Tax Slab · confidence high

Use income itself as end for a numerically zero or missing upper amount. Add tax only above the adjusted start. Remember the original upper amount as a number when truthy, otherwise clear it, even if this band contributed nothing. There is no intermediate rounding or overlap correction beyond the adjacent boundary adjustment. Tax starts at zero. A missing or invalid percentage contributes zero. A nonzero upper bound below the start can yield a negative increment because there is no lower clamp.

**Conditions**

- Income strictly exceeds the adjusted start.

**Formula**

Band tax = (min(income, end) − start) × `percent_deduction` × 0.01.

**Evidence** [income_tax_slab.py L56–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L56-L66) `calculate_base_tax_from_tax_slabs`; [income_tax_slab.py L46–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L46-L66) `calculate_base_tax_from_tax_slabs`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestIncomeTaxSlab.test_shared_boundaries_do_not_tax_the_boundary_twice`, `TestIncomeTaxSlab.test_plus_one_boundaries_match_shared_boundaries`, `TestIncomeTaxSlab.test_fractional_income_is_taxed_in_plus_one_gap`, `TestIncomeTaxSlab.test_slabs_are_applied_in_amount_order_after_conditions`

---

<a id="h-pay-run-tax-067"></a>

### H-PAY-RUN-TAX-067 · Evaluate band expression

`validation` · trigger `called-by:calculate_base_tax_from_tax_slabs` · applies to Income Tax Slab · confidence high

Trim and safely evaluate a nonempty expression with supplied locals. Falsy globals select integer and floating conversion, long as integer, rounding, date construction, date conversion and first and last day helpers. Empty input yields no result.

**Conditions**

- The trimmed expression is nonempty.

**Refused when**

- An unresolved name stops calculation with details and a missing field hint.
- Invalid syntax stops calculation with the slab condition syntax problem.
- Any other evaluation exception stops calculation with the underlying formula or condition problem.

**Evidence** [income_tax_slab.py L84–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L84-L109) `eval_tax_slab_condition`

**Tests cited** `TestIncomeTaxSlab.test_slabs_are_applied_in_amount_order_after_conditions`

---

<a id="h-pay-run-tax-068"></a>

### H-PAY-RUN-TAX-068 · Compose tax and charges

`calculation` · trigger `called-by:get_applicable_tax` · applies to Income Tax Slab · confidence high

Replace base tax only with a truthy regional relief result. Then apply the regional surcharge routine and compute other charges on its returned tax. Default relief supplies nothing and default surcharge leaves tax unchanged with zero surcharge. Return final inclusive tax and combined supplementary charges.

**Conditions**

- This stage follows base tax calculation. Falsy relief leaves base tax unchanged.

**Steps**

1. Replace base tax only with a truthy regional relief result.
2. Then apply the regional surcharge routine and compute other charges on its returned tax.
3. Default relief supplies nothing and default surcharge leaves tax unchanged with zero surcharge.
4. Return final inclusive tax and combined supplementary charges.

**Formula**

Reported extras = surcharge + other taxes.

**Evidence** [income_tax_slab.py L29–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L29-L43) `calculate_tax_by_tax_slab`; [income_tax_slab.py L112–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L112-L116) `apply_surcharge_with_marginal_relief`; [utils.py L781–785](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L781-L785) `calculate_tax_with_marginal_relief`

**Tests cited** `TestIncomeTaxSlab.test_cess_computed_on_base_tax`, `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-069"></a>

### H-PAY-RUN-TAX-069 · Indian marginal relief

`calculation` · trigger `called-by:calculate_tax_with_marginal_relief` · applies to Income Tax Slab · India-specific · confidence high

With a configured marginal limit, restrict tax to income above the relief threshold only when income lies strictly between the thresholds and that excess is smaller than tax. Otherwise keep tax unchanged. Missing marginal limit produces no replacement.

**Conditions**

- The marginal limit is truthy and income is strictly above the relief limit and below the marginal limit.

**Settings**

- Income Tax Slab `marginal_relief_limit` controls this regional cap.

**Formula**

Adjusted tax = min(tax, `annual_taxable_earning` − `tax_relief_limit`).

**Evidence** [income_tax_slab.py L33–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L33-L36) `calculate_tax_by_tax_slab`; [hooks.py L317–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L317-L322) `<module>`; [utils.py L207–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L207-L222) `calculate_tax_with_marginal_relief`

---

<a id="h-pay-run-tax-070"></a>

### H-PAY-RUN-TAX-070 · Compound tax charges

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Income Tax Slab · confidence high

Process rows in stored order. Skip income below a nonzero minimum or above a nonzero maximum. Include both endpoints. Apply each percentage to tax including earlier charges and increase both tax and the separate running charge total without intermediate rounding. Each threshold and percentage is numerically converted, treating missing or invalid values as zero. The charge accumulator starts at zero.

**Conditions**

- Annual income satisfies each populated nonzero bound.

**Formula**

Charge = current tax × percent / 100. Next tax = current tax + charge.

**Evidence** [income_tax_slab.py L69–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L69-L81) `calculate_other_charges`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestIncomeTaxSlab.test_other_charges_applied_as_flat_rate`, `TestIncomeTaxSlab.test_other_charges_no_marginal_relief_at_threshold`, `TestIncomeTaxSlab.test_other_charges_skipped_outside_income_range`, `TestIncomeTaxSlab.test_cess_computed_on_base_tax`, `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-071"></a>

### H-PAY-RUN-TAX-071 · Payroll period ordering

`validation` · trigger `validate` · applies to Payroll Period · confidence high

Before overlap checks compare both populated dates. The same date is valid and the comparison is skipped if either is absent.

**Conditions**

- Both dates exist and the end precedes the start.

**Refused when**

- Refuse reversed dates and identify the required order.

**Evidence** [payroll_period.py L15–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L15-L17) `PayrollPeriod.validate`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `<module>`

---

<a id="h-pay-run-tax-072"></a>

### H-PAY-RUN-TAX-072 · Company period overlap

`validation` · trigger `validate` · applies to Payroll Period · confidence high

Give an unnamed record a temporary name composed of New and the type. Search other names in the same company for either endpoint in the proposed inclusive interval or an existing range strictly enclosing it. Shared endpoints conflict.

**Conditions**

- At least one other period matches the overlap test.

**Refused when**

- Refuse with company, proposed dates and a link to the first conflict.

**Evidence** [payroll_period.py L23–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L23-L51) `PayrollPeriod.validate_overlap`

---

<a id="h-pay-run-tax-073"></a>

### H-PAY-RUN-TAX-073 · Cached period lookup

`integration` · trigger `called-by:get_payroll_period` · applies to Payroll Period · confidence high

Return the first company period starting no later than the requested start and ending no earlier than the requested end, with name and dates. Return no result on a miss. Clearing period cache also invalidates this Redis lookup before inherited cleanup. The lookup has no explicit sort or limit and does not independently check the order of the supplied endpoints.

**Conditions**

- Both containment comparisons and company equality must hold.

**Evidence** [payroll_period.py L19–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L19-L21) `PayrollPeriod.clear_cache`; [payroll_period.py L82–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L82-L96) `get_payroll_period`

---

<a id="h-pay-run-tax-074"></a>

### H-PAY-RUN-TAX-074 · Whole period working days

`calculation` · trigger `called-by:direct invocation of get_payroll_period_days` · applies to Payroll Period · confidence high

Default company from Employee. Use the first company period containing both supplied endpoints and count the entire period inclusively. Return period name, working days and calendar days or three false values if absent. There is no explicit period ordering or limit. With holiday inclusion off by default, resolve submitted lists by effective date, employee first and company for gaps. Before both histories use the earliest employee assignment or else the earliest company assignment. Count every returned holiday row once, including half days and weekly days off without deduplication. Unresolved coverage raises an error instead of returning the no-period result.

**Conditions**

- A company period contains both dates. Only subtract holidays when inclusion is off.

**Settings**

- Payroll Settings `include_holidays_in_total_working_days` keeps all calendar days when enabled.

**Refused when**

- If neither the employee nor the company has a resolvable list, stop and request a holiday assignment for the employee, company and date.

**Formula**

Working days = end − start + 1 − excluded employee holiday count.

**Evidence** [payroll_period.py L54–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L54-L79) `get_payroll_period_days`; [utils.py L740–745](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L740-L745) `get_holiday_dates_for_employee`; [utils.py L748–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L748-L764) `get_holidays_for_employee`; [holiday_list.py L60–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L60-L64) `get_holidays_in_ranges`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`; [holiday_list.py L120–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L134) `get_holiday_list_ranges_for_employee`; [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L215) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`; [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`; [payroll_settings.json L51–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L51-L57) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-075"></a>

### H-PAY-RUN-TAX-075 · Monthly projection factors

`calculation` · trigger `called-by:calculate_net_pay` · applies to Payroll Period · confidence high

Fetch cached joining and relieving dates only if neither is supplied. Shorten the effective end to an earlier relief date. The adjusted joining start is unused. For monthly pay independent of payment days count months for the full original period and separately from salary start to effective end.

**Conditions**

- Frequency is Monthly and `depends_on_payment_days` is false.

**Formula**

Months = year difference × 12 + month difference + 1 if end day ≥ start day, otherwise omit the final increment.

**Evidence** [payroll_period.py L99–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L127) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`

---

<a id="h-pay-run-tax-076"></a>

### H-PAY-RUN-TAX-076 · Day based projection factors

`calculation` · trigger `called-by:calculate_net_pay` · applies to Payroll Period · confidence high

For other frequencies or payment day dependent pay use inclusive day counts. Divide original period days and days from salary start to the earlier of period end and relieving date separately by salary interval days. Do not floor, clamp negatives or guard against zero divisor.

**Conditions**

- Frequency is not Monthly or `depends_on_payment_days` is truthy.

**Formula**

Total = full period days / salary days. Remaining = inclusive remaining days / salary days.

**Evidence** [payroll_period.py L110–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L110-L137) `get_period_factor`

---

<a id="h-pay-run-tax-077"></a>

### H-PAY-RUN-TAX-077 · Suggest period dates

`defaulting` · trigger `client` · applies to Payroll Period · confidence high

For a new local period, take the latest visible period end across companies plus one day, falling back to the default year start. On any start change set end to twelve months after start less one day.

**Conditions**

- The initial suggestion requires a new record. End recalculation follows any start change.

**Evidence** [payroll_period.js L4–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.js#L4-L36) `<module>`

---

<a id="h-pay-run-tax-078"></a>

### H-PAY-RUN-TAX-078 · Payroll settings prerequisites

`validation` · trigger `validate` · applies to Payroll Settings · confidence high

Require a password policy only when both slip email and encryption are enabled. After the check replace a falsy half day wage fraction, including zero, with 0.5.

**Conditions**

- Both email and encryption must be enabled for the policy check. The wage default applies only to falsy values.

**Refused when**

- Missing policy under both switches prevents saving and requests a slip password policy.

**Evidence** [payroll_settings.py L13–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L13-L17) `PayrollSettings.validate`; [payroll_settings.py L19–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L19-L22) `PayrollSettings.validate_password_policy`

---

<a id="h-pay-run-tax-079"></a>

### H-PAY-RUN-TAX-079 · Rounded pay visibility

`state` · trigger `on_update` · applies to Payroll Settings · confidence high

Convert the disable switch to an integer and set both screen and print hiding for the rounded total on Salary Slip to that value. Skip field validation for both metadata writes and clear cache afterward.

**Settings**

- Payroll Settings `disable_rounded_total` hides the amount when enabled and restores visibility otherwise.

**Evidence** [payroll_settings.py L24–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L24-L26) `PayrollSettings.on_update`; [payroll_settings.py L28–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L28-L45) `PayrollSettings.toggle_rounded_total`

---

<a id="h-pay-run-tax-080"></a>

### H-PAY-RUN-TAX-080 · Normalize slip password policy

`validation` · trigger `client` · applies to Payroll Settings · confidence high

Offer outgoing accounts as sender. Encryption changes toggle password policy requiredness. On validation warn about spaces or adjacent hyphens in a populated policy, split on spaces or hyphens, discard empty pieces and join with single hyphens. Even leading or trailing hyphens disappear.

**Conditions**

- Normalization runs for a nonempty password policy and continues after the warning.

**Evidence** [payroll_settings.js L4–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.js#L4-L39) `<module>`

---

<a id="h-pay-run-tax-081"></a>

### H-PAY-RUN-TAX-081 · Gratuity band order

`validation` · trigger `validate` · applies to Gratuity Rule · confidence high

For each band allow equal boundaries and treat zero end as open. Reject descending boundaries only when the end is nonzero.

**Conditions**

- `from_year` exceeds a nonzero `to_year`.

**Refused when**

- Stop with the row index and explain the reversed bounds.

**Evidence** [gratuity_rule.py L11–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L11-L16) `GratuityRule.validate`

---

<a id="h-pay-run-tax-082"></a>

### H-PAY-RUN-TAX-082 · Unbounded gratuity band

`validation` · trigger `validate` · applies to Gratuity Rule · confidence high

A row with both limits zero can stand alone. Its presence prevents any other row in the rule.

**Conditions**

- Both ends are zero and the rule has multiple rows.

**Refused when**

- Refuse a combination of the unrestricted band and other bands.

**Evidence** [gratuity_rule.py L18–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L18-L25) `GratuityRule.validate`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-083"></a>

### H-PAY-RUN-TAX-083 · Construct gratuity rule

`defaulting` · trigger `called-by:direct invocation of get_gratuity_rule` · applies to Gratuity Rule · confidence high

Return an unsaved named rule with supplied bands in order and minimum service of one year. Default calculation to current band and `work_experience_calculation_method` to exact completed years unless corresponding arguments are truthy.

**Porting notes**

- The constructor writes `work_experience_calculation_method`, while the calculation reads `work_experience_calculation_function`.

**Evidence** [gratuity_rule.py L28–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L28-L42) `get_gratuity_rule`; [gratuity.py L21–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L21-L35) `Gratuity.gratuity_settings`

---

<a id="h-pay-run-tax-084"></a>

### H-PAY-RUN-TAX-084 · Edit gratuity bands

`validation` · trigger `client` · applies to Gratuity Rule · confidence high

Initialize each added row after the first with the previous end as its start. On editing an end reject it only if it is strictly numeric zero and at most the start. A positive reversed end escapes this browser test.

**Conditions**

- Initialization requires a predecessor. Rejection requires zero end no greater than start.

**Refused when**

- The end edit fails with a warning about the lower bound.

**Evidence** [gratuity_rule.js L23–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.js#L23-L38) `<module>`

---

<a id="h-pay-run-tax-085"></a>

### H-PAY-RUN-TAX-085 · Compute gratuity preview

`calculation` · trigger `api:hrms.payroll.doctype.gratuity.gratuity.Gratuity.calculate_work_experience_and_amount` · applies to Gratuity · confidence high

Cache the chosen rule’s method, days per year, minimum service and calculation basis on first access per document. For Manual use numeric entered experience directly, otherwise compute service. Calculate the amount for that experience and return both. Validation writes both results then derives status. Manual entry bypasses the relief date and minimum years checks. The controller reads `work_experience_calculation_function` as the method.

**Conditions**

- Manual mode bypasses automatic service calculation.

**Steps**

1. Cache the chosen rule’s method, days per year, minimum service and calculation basis on first access per document.
2. For Manual use numeric entered experience directly, otherwise compute service.
3. Calculate the amount for that experience and return both.
4. Validation writes both results then derives status.

**Refused when**

- Missing relief date stops calculation with a request to set it for this employee.
- Insufficient service stops calculation with employee and minimum years.

**Formula**

Experience = numeric `current_work_experience` for Manual, otherwise computed years.

**Evidence** [gratuity.py L14–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L14-L18) `Gratuity.validate`; [gratuity.py L21–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L21-L35) `Gratuity.gratuity_settings`; [gratuity.py L139–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L139-L147) `Gratuity.calculate_work_experience_and_amount`; [gratuity.py L149–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L149-L165) `Gratuity.get_work_experience`; [gratuity.py L167–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L167-L176) `Gratuity.get_total_working_days`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`, `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`

---

<a id="h-pay-run-tax-086"></a>

### H-PAY-RUN-TAX-086 · Net gratuity days

`calculation` · trigger `called-by:get_total_working_days` · applies to Gratuity · confidence high

Subtract joining datetime from relieving datetime in whole days without adding a day. Deduct submitted attendance rows through relief for this employee, with no joining lower bound. Leave mode deducts On Leave rows of unpaid leave types and Attendance mode deducts Absent rows. Other modes deduct nothing.

**Conditions**

- A relieving date is required. Only submitted matching attendance counts.
- Only automatic service calculation invokes the attendance count.

**Settings**

- Payroll Settings `payroll_based_on` defaults to Leave when falsy.

**Refused when**

- Missing relief date stops calculation with a request to set it for this employee.

**Edge cases**

- Leave mode deducts On Leave rows of unpaid leave types and Attendance mode deducts Absent rows.

**Formula**

Service days = elapsed days − qualifying row count.

**Evidence** [gratuity.py L167–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L167-L188) `Gratuity.get_total_working_days`; [gratuity.py L190–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L190-L203) `Gratuity.get_non_working_days`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`, `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-087"></a>

### H-PAY-RUN-TAX-087 · Service qualification

`calculation` · trigger `called-by:get_work_experience` · applies to Gratuity · confidence high

Divide working days by configured annual days or one if falsy. Round to nearest integer with ties to even for the rounding method, otherwise use current experience field precision. Compare the rounded value with minimum service and return it or zero.

**Conditions**

- Automatic experience below minimum fails, equality passes.

**Refused when**

- Insufficient service stops calculation with employee and minimum years.

**Formula**

Years = rounded(`total_working_days` / (`total_working_days_per_year` or 1)).

**Evidence** [gratuity.py L149–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L149-L165) `Gratuity.get_work_experience`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`, `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`

---

<a id="h-pay-run-tax-088"></a>

### H-PAY-RUN-TAX-088 · Required gratuity earnings

`validation` · trigger `called-by:get_applicable_components` · applies to Gratuity · confidence high

Collect all earning component links whose parent is the selected gratuity rule. An empty selection cannot supply the calculation basis.

**Conditions**

- No applicable component rows exist.

**Refused when**

- Stop and link the rule needing earnings.

**Evidence** [gratuity.py L283–294](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L283-L294) `Gratuity.get_applicable_components`

---

<a id="h-pay-run-tax-089"></a>

### H-PAY-RUN-TAX-089 · Latest gratuity slip

`validation` · trigger `called-by:get_total_component_amount` · applies to Gratuity · confidence high

First collect the salary components of all Gratuity Applicable Component rows under the selected rule. Refuse an empty list before searching slips. Then load the entire first submitted Salary Slip for this employee by descending start date without a company, posting date or secondary ordering restriction.

**Conditions**

- The rule has component rows and the employee has a submitted slip.

**Refused when**

- Stop and link the rule needing earnings.
- If no slip qualifies refuse calculation and identify the employee.

**Evidence** [gratuity.py L261–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L261-L265) `Gratuity.get_total_component_amount`; [gratuity.py L314–319](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L314-L319) `get_last_salary_slip`; [gratuity.py L283–294](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L283-L294) `Gratuity.get_applicable_components`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `Database.get_value`

**Tests cited** `TestGratuity.test_gratuity_amount_consistent_irrespective_of_payment_days`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-090"></a>

### H-PAY-RUN-TAX-090 · Gratuity earnings base

`calculation` · trigger `called-by:get_total_component_amount` · applies to Gratuity · confidence high

Sum numeric default amounts of all matching earnings, independent of actual payment days. A matching row with zero value still counts as a match.

**Conditions**

- An earning component occurs in the applicable set.

**Refused when**

- If no earnings match, stop with a link to the rule.

**Formula**

Basis = sum of matching `default_amount` values.

**Evidence** [gratuity.py L267–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L267-L281) `Gratuity.get_total_component_amount`

**Tests cited** `TestGratuity.test_gratuity_amount_consistent_irrespective_of_payment_days`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-091"></a>

### H-PAY-RUN-TAX-091 · Single gratuity rate

`calculation` · trigger `called-by:get_gratuity_amount` · applies to Gratuity · confidence high

In current slab mode scan rule rows in index order. Both endpoints are inclusive and zero end is open. Apply the first matching nonzero fraction to all service years, continuing past matching zero fractions.

**Conditions**

- Service reaches the start and does not exceed a nonzero end. The fraction must be truthy to finish.

**Formula**

Gratuity = component total × experience × `fraction_of_applicable_earnings`.

**Evidence** [gratuity.py L205–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L205-L224) `Gratuity.get_gratuity_amount`; [gratuity.py L296–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L296-L302) `Gratuity.get_gratuity_rule_slabs`; [gratuity.py L304–305](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L304-L305) `Gratuity._is_experience_within_slab`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`

---

<a id="h-pay-run-tax-092"></a>

### H-PAY-RUN-TAX-092 · Cumulative gratuity rates

`calculation` · trigger `called-by:get_gratuity_amount` · applies to Gratuity · confidence high

Start with all years remaining and traverse bands by index. For a nonzero end and both bounds strictly below experience, charge the full band width and subtract that width from remaining years. For a containing band including endpoints or an open band starting by experience, charge all remaining years and stop. Two zero bounds always consume the remainder. Even a completed band alone or a zero fraction counts as a match.

**Conditions**

- The rule sums previous slabs. Test each band against original experience.

**Steps**

1. Start with all years remaining and traverse bands by index.
2. For a nonzero end and both bounds strictly below experience, charge the full band width and subtract that width from remaining years.
3. For a containing band including endpoints or an open band starting by experience, charge all remaining years and stop.
4. Two zero bounds always consume the remainder.
5. Even a completed band alone or a zero fraction counts as a match.

**Formula**

Amount = sum of charged years × component total × applicable fraction for each band.

**Evidence** [gratuity.py L205–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L205-L212) `Gratuity.get_gratuity_amount`; [gratuity.py L226–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L226-L250) `Gratuity.get_gratuity_amount`; [gratuity.py L296–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L296-L302) `Gratuity.get_gratuity_rule_slabs`; [gratuity.py L304–305](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L304-L305) `Gratuity._is_experience_within_slab`; [gratuity.py L307–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L307-L308) `Gratuity._is_experience_beyond_slab`

**Tests cited** `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`

---

<a id="h-pay-run-tax-093"></a>

### H-PAY-RUN-TAX-093 · Final gratuity rounding

`validation` · trigger `called-by:get_gratuity_amount` · applies to Gratuity · confidence high

With a recognized band return the accumulated gratuity converted at amount field precision. Otherwise stop before returning a value. An unknown calculation basis or an empty slab list also leaves the award without a match. Use [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) only on the final award, without intermediate band rounding.

**Conditions**

- No band was recognized for the selected calculation.

**Refused when**

- Report the rule lacking an applicable band.

**Edge cases**

- Otherwise stop before returning a value.

**Evidence** [gratuity.py L252–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L252-L259) `Gratuity.get_gratuity_amount`; [gratuity.py L205–251](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L205-L251) `Gratuity.get_gratuity_amount`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`, `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`

---

<a id="h-pay-run-tax-094"></a>

### H-PAY-RUN-TAX-094 · Gratuity payment state

`state` · trigger `validate` · applies to Gratuity · confidence high

Use Draft for missing or zero document status and Cancelled for two. Submitted records become Paid only with strictly positive paid amount and equal paid and total values converted at paid amount precision. All other submitted cases become Unpaid. Persist changed status when update is requested, else assign in memory.

**Conditions**

- Paid requires submission, positive payment and equality at paid precision. Database update requires a changed value and update flag.

**Evidence** [gratuity.py L37–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L37-L50) `Gratuity.set_status`

**Tests cited** `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`, `TestGratuity.test_settle_gratuity_via_fnf_statement`

---

<a id="h-pay-run-tax-095"></a>

### H-PAY-RUN-TAX-095 · Gratuity through payroll

`integration` · trigger `on_submit` · applies to Gratuity · confidence high

When payment via slip is selected, submit Additional Salary for this employee and company with gratuity component, payroll date and amount. Disable structure overwrite and link the source type and name. Otherwise invoke direct accounting.

**Conditions**

- `pay_via_salary_slip` chooses the supplement route.

**Evidence** [gratuity.py L52–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L52-L56) `Gratuity.on_submit`; [gratuity.py L106–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L106-L117) `Gratuity.create_additional_salary`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`

---

<a id="h-pay-run-tax-096"></a>

### H-PAY-RUN-TAX-096 · Salary settlement status

`state` · trigger `on_submit` · applies to Gratuity · confidence high

On slip submission or cancellation find submitted supplements for the employee dated inside the slip interval referencing gratuity or leave encashment. For supplements actually linked by slip earnings write Paid to the source when the slip is submitted and Unpaid otherwise. Ignore unmatched supplements. There is no company predicate, ordering or limit. The update skips a missing result set and compares against the set of supplement names from earnings only.

**Conditions**

- The exact supplement identifier appears in earnings and meets the employee, date, type and status restrictions.

**Evidence** [gratuity.py L115–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L115-L117) `Gratuity.create_additional_salary`; [salary_slip.py L209–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L209-L234) `<module>`; [salary_slip.py L246–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L249) `SalarySlip.on_cancel`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`

---

<a id="h-pay-run-tax-097"></a>

### H-PAY-RUN-TAX-097 · Gratuity submission and ledger reversal

`posting` · trigger `on_submit, on_cancel` · applies to Gratuity · confidence high

On submission, payment through payroll defaults on. Submit a linked Additional Salary with employee, company, salary component, amount and payroll date, leaving structure pay additive. Otherwise require a truthy amount and build a payable credit against expense with Employee party and gratuity voucher type and name, then an expense debit against payable. Use the gratuity center and the same nominal amount in general and account currency fields. Every cancellation ignores GL Entry, Payment Ledger Entry and Advance Payment Ledger Entry links and rebuilds both rows in cancellation mode, including for payroll awards. Recheck the amount before reversal and persist a changed status afterward.

**Conditions**

- Payroll submission requires the payroll switch. Direct submission and every cancellation require a truthy amount, including a negative value.

**Settings**

- Gratuity `pay_via_salary_slip` defaults on and controls submission only.

**Refused when**

- Zero gratuity stops ledger construction with a total amount error.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Gratuity expense | Employee gratuity payable | Full gratuity in both currency fields | Send both rows to ledger cancellation. |

**Evidence** [gratuity.py L52–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L52-L56) `Gratuity.on_submit`; [gratuity.py L58–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L58-L61) `Gratuity.on_cancel`; [gratuity.py L63–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L63-L65) `Gratuity.create_gl_entries`; [gratuity.py L67–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L67-L104) `Gratuity.get_gl_entries`; [gratuity.py L37–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L37-L50) `Gratuity.set_status`; [gratuity.py L106–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L106-L117) `Gratuity.create_additional_salary`; [gratuity.json L170–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L170-L175) `<module>`

**Tests cited** `TestGratuity.test_gratuity_based_on_current_slab_via_additional_salary`, `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-098"></a>

### H-PAY-RUN-TAX-098 · Reconcile gratuity payments

`calculation` · trigger `called-by:set_total_advance_paid` · applies to Gratuity · confidence high

Take the absolute value after summing linked advance ledger amounts for the company and exact gratuity voucher, excluding delinked rows. Default missing totals to zero. Store paid amount then refresh payment state when within the limit.

**Conditions**

- Only linked rows for this voucher qualify. The payment may equal the gratuity.

**Refused when**

- If paid exceeds the gratuity, reject the excess payment.

**Formula**

Paid = absolute value of signed sum.

**Evidence** [gratuity.py L119–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L119-L136) `Gratuity.set_total_advance_paid`

**Tests cited** `TestGratuity.test_gratuity_based_on_all_previous_slabs_via_payment_entry`, `TestGratuity.test_settle_gratuity_via_fnf_statement`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-099"></a>

### H-PAY-RUN-TAX-099 · Discard gratuity

`state` · trigger `on_discard` · applies to Gratuity · confidence high

Discarding a gratuity writes Cancelled directly to its stored status.

**Evidence** [gratuity.py L310–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L310-L311) `Gratuity.on_discard`

**Tests cited** `TestGratuity.test_status_on_discard`

---

<a id="h-pay-run-tax-100"></a>

### H-PAY-RUN-TAX-100 · Gratuity actions

`defaulting` · trigger `client` · applies to Gratuity · confidence high

Offer earnings and company expense or liability leaf accounts for either accounting field. On employee or rule change fetch experience and amount if both exist. For submitted unpaid direct gratuities offer to obtain and open an employee Payment Entry. List filters color unpaid orange, paid green, submitted blue and drafts and cancellations red.

**Conditions**

- Calculation needs both selectors. Payment requires submitted Unpaid status with payroll payment off.

**Evidence** [gratuity.js L4–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.js#L4-L68) `<module>`; [gratuity_list.js L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity_list.js#L1-L12) `<module>`

---

<a id="h-pay-run-tax-101"></a>

### H-PAY-RUN-TAX-101 · Overtime stage

`defaulting` · trigger `onload` · applies to Payroll Entry · confidence high

For a draft containing employees before salary slips are created, set the overtime step to Submit if drafts exist, else Create if anyone qualifies, else clear it. The lookup returns eligibility and draft existence booleans in that order, both false when disabled. The switch defaults off. Probe for at most one linked draft when enabled. Outside the draft gate leave the step unchanged.

**Conditions**

- The load action requires a draft with employees and no created salary slips.

**Settings**

- Payroll Settings `create_overtime_slip` enables both checks.

**Evidence** [payroll_entry.py L42–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L42-L51) `PayrollEntry.onload`; [payroll_entry.py L1443–1455](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1443-L1455) `PayrollEntry.get_overtime_slip_details`; [payroll_settings.json L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L182-L188) `<module>`; [payroll_entry.py L1442–1455](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1442-L1455) `PayrollEntry.get_overtime_slip_details`

---

<a id="h-pay-run-tax-102"></a>

### H-PAY-RUN-TAX-102 · Recognize completed manual submissions

`state` · trigger `onload` · applies to Payroll Entry · confidence high

On a submitted run lacking the submission flag count all linked submitted slips. Set the transient `submitted_ss` flag only if count equals employee row count and no submitted slip remains eligible for accrual. Otherwise leave the flag unset.

**Conditions**

- Submitted run, no completion flag, matching count and empty unaccrued list are required.

**Evidence** [payroll_entry.py L53–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L53-L60) `PayrollEntry.onload`; [payroll_entry.py L313–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L313-L334) `PayrollEntry.get_sal_slip_list`

**Tests cited** `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`, `TestPayrollEntry.test_accrual_for_partially_manually_submitted_salary_slips`

---

<a id="h-pay-run-tax-103"></a>

### H-PAY-RUN-TAX-103 · Payroll status and headcount

`state` · trigger `validate` · applies to Payroll Entry · confidence high

Count employee rows on validation and derive Draft, Submitted or Cancelled from document status zero or missing, one or two respectively. An explicit truthy status overrides the mapping. The update option writes directly to storage, otherwise change memory only.

**Conditions**

- Use the mapping only without a supplied status.

**Evidence** [payroll_entry.py L62–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L62-L64) `PayrollEntry.validate`; [payroll_entry.py L66–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L66-L73) `PayrollEntry.set_status`

**Tests cited** `TestPayrollEntry.test_payroll_entry_status`

---

<a id="h-pay-run-tax-104"></a>

### H-PAY-RUN-TAX-104 · Salary structure scope

`defaulting` · trigger `called-by:get_employee_list` · applies to Payroll Entry · confidence high

Build run filters from company, currency, payable, dates, timesheet mode, branch, department, designation and grade. Choose submitted active structures matching company, currency and timesheet flag. Require equal frequency only outside timesheet mode. Return no employees without a structure.

**Conditions**

- Submitted active structures must match all applicable run fields.

**Evidence** [payroll_entry.py L212–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L212-L229) `PayrollEntry.make_filters`; [payroll_entry.py L1458–1478](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1458-L1478) `get_salary_structure`; [payroll_entry.py L1889–1907](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1889-L1907) `get_employee_list`

---

<a id="h-pay-run-tax-105"></a>

### H-PAY-RUN-TAX-105 · Assignment overlap for payroll

`validation` · trigger `called-by:get_employee_list` · applies to Payroll Entry · confidence high

Join employees to any submitted assignment using a selected structure and payroll payable account effective by run end. Require the run company, status other than Inactive, joining no later than run end or null, and relief no earlier than run start or null. A superseded assignment can still match.

**Conditions**

- An assignment and employee satisfy all structure, account, date, status and company restrictions.

**Evidence** [payroll_entry.py L1492–1509](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1492-L1509) `get_filtered_employees`

---

<a id="h-pay-run-tax-106"></a>

### H-PAY-RUN-TAX-106 · Narrow employee results

`defaulting` · trigger `called-by:get_employee_list` · applies to Payroll Entry · confidence high

Select distinct requested fields or employee, name, department and designation. If given a search field, match text anywhere in that field or employee name. Exclude names in a supplied employee list and combine populated branch, department, designation and grade equalities. Apply match restrictions unless bypassed and use truthy limit and offset. No ordering is specified before pagination. The lower-level query defaults to tuples while the employee list wrapper requests dictionaries by default.

**Conditions**

- Search, exclusions, organizational filters and pagination each require populated arguments.

**Evidence** [payroll_entry.py L1511–1524](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1511-L1524) `get_filtered_employees`; [payroll_entry.py L1527–1535](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1527-L1535) `set_fields_to_select`; [payroll_entry.py L1538–1545](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1538-L1545) `set_searchfield`; [payroll_entry.py L1548–1557](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1548-L1557) `set_filter_conditions`; [payroll_entry.py L1481–1524](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1481-L1524) `get_filtered_employees`; [payroll_entry.py L1889–1926](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1889-L1926) `get_employee_list`

**Tests cited** `TestPayrollEntry.test_employee_query_searches_only_permitted_employee_fields`

---

<a id="h-pay-run-tax-107"></a>

### H-PAY-RUN-TAX-107 · Employee permission mapping

`permission` · trigger `called-by:get_filtered_employees` · applies to Payroll Entry · confidence high

Unless bypassed, map Employee to name and each link target to its Employee field unless that field ignores user permissions. Later mappings replace earlier ones. For dictionary match conditions require membership for lists and equality for scalars. Skip unmapped keys and nondictionary conditions.

**Conditions**

- `ignore_match_conditions` is false and a mapping exists.

**Evidence** [payroll_entry.py L1515–1516](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1515-L1516) `get_filtered_employees`; [payroll_entry.py L1560–1576](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1560-L1576) `set_match_conditions`; [payroll_entry.py L1579–1585](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1579-L1585) `get_employee_permission_fields`

**Tests cited** `TestPayrollEntry.test_set_match_conditions_maps_permission_doctype_to_employee_field`, `TestPayrollEntry.test_employee_query_searches_only_permitted_employee_fields`

---

<a id="h-pay-run-tax-108"></a>

### H-PAY-RUN-TAX-108 · Remove already paid employees

`validation` · trigger `called-by:get_employee_list` · applies to Payroll Entry · confidence high

After pagination index each result by employee or the first tuple value, retaining the last duplicate. Remove employees with a submitted slip matching both run dates exactly, regardless of run or company. Draft slips do not remove candidates.

**Conditions**

- Only submitted exact date matches remove candidates.

**Evidence** [payroll_entry.py L1909–1926](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1909-L1926) `get_employee_list`; [payroll_entry.py L1588–1601](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1588-L1601) `remove_payrolled_employees`

---

<a id="h-pay-run-tax-109"></a>

### H-PAY-RUN-TAX-109 · Search payroll employees

`permission` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.employee_query` · applies to Payroll Entry · confidence high

Sanitize search arguments and require Employee selection rights and a populated frequency even for timesheet payroll. Allow only name and `employee_name` as search fields, substituting name otherwise. Return paged identifier and employee name pairs via the employee list logic.

**Conditions**

- Permission and frequency are both required.

**Refused when**

- Deny the query without Employee select rights.
- Missing frequency stops the search and requests one.

**Evidence** [payroll_entry.py L1929–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1929-L1953) `employee_query`

**Tests cited** `TestPayrollEntry.test_employee_query_searches_only_permitted_employee_fields`

---

<a id="h-pay-run-tax-110"></a>

### H-PAY-RUN-TAX-110 · Replace employee table

`permission` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.fill_employee_details` · applies to Payroll Entry · confidence high

Require Company select access. Request dictionary candidates bypassing employee match conditions and clear the table. With matches replace rows, recount, mark withholding and return attendance gaps. The empty result diagnostic lists company, currency and payable plus populated branch, department, designation and dates.

**Conditions**

- The company must be selectable and candidates must exist.

**Steps**

1. Require Company select access.
2. Request dictionary candidates bypassing employee match conditions and clear the table.
3. With matches replace rows, recount, mark withholding and return attendance gaps.
4. The empty result diagnostic lists company, currency and payable plus populated branch, department, designation and dates.

**Refused when**

- Deny access without Company select permission.
- An empty result stops filling with the applied criteria.

**Evidence** [payroll_entry.py L232–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L232-L262) `PayrollEntry.fill_employee_details`

**Tests cited** `TestPayrollEntry.test_validate_attendance`

---

<a id="h-pay-run-tax-111"></a>

### H-PAY-RUN-TAX-111 · Withholding lookup

`defaulting` · trigger `called-by:update_employees_with_withheld_salaries` · applies to Payroll Entry · confidence high

Join withholding parents to submitted cycles with exact run dates and release flag different from one. Optionally narrow by employee and return a requested column or employee, parent and cycle records. Set the withheld flag on matching employee rows without clearing others. Neither company nor parent status is checked separately. No distinct, order or limit is requested.

**Conditions**

- Both cycle dates must equal the run boundaries and salary must remain unreleased.

**Evidence** [payroll_entry.py L264–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L264-L269) `PayrollEntry.update_employees_with_withheld_salaries`; [payroll_entry.py L1956–1986](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1956-L1986) `get_salary_withholdings`

---

<a id="h-pay-run-tax-112"></a>

### H-PAY-RUN-TAX-112 · Attendance coverage window

`calculation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.get_employees_with_unmarked_attendance` · applies to Payroll Entry · confidence high

When attendance validation is off return no result. Otherwise left join listed employees to submitted attendance anywhere in the inclusive run and count records per employee regardless of status. Clip employee holiday list ranges to the later of joining and run start and earlier of relief if present and run end. A missing joining date can fail the direct comparison even though employee selection admits null joining dates. Missing holiday ranges contribute no holidays in this bulk check.

**Conditions**

- `validate_attendance` is enabled and the employee exists.

**Formula**

Attendance count = number of submitted attendance rows in the full run.

**Evidence** [payroll_entry.py L1276–1295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1276-L1295) `PayrollEntry.get_employees_with_unmarked_attendance`; [payroll_entry.py L1317–1351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1317-L1351) `PayrollEntry.get_employee_and_attendance_details`; [payroll_entry.py L1353–1362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1353-L1362) `PayrollEntry.get_payroll_dates_for_employee`; [payroll_entry.py L1499–1507](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1499-L1507) `get_filtered_employees`; [payroll_entry.py L1295–1305](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1295-L1305) `PayrollEntry.get_employees_with_unmarked_attendance`

**Tests cited** `TestPayrollEntry.test_validate_attendance`, `TestPayrollEntry.test_validate_attendance_with_holiday_list_assignment`

---

<a id="h-pay-run-tax-113"></a>

### H-PAY-RUN-TAX-113 · Missing attendance days

`calculation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.get_employees_with_unmarked_attendance` · applies to Payroll Entry · confidence high

Skip absent employee details. For each remaining employee subtract both holiday count and attendance count from inclusive employment window days. Return employee, name and gap only for positive results. Holiday attendance can reduce the gap twice. Iterate in run row order using the name on that child row. Return an empty list if no positive gaps remain. Duplicate employee rows can repeat the same gap.

**Conditions**

- The employee has details and a positive unmarked balance.
- The run has attendance validation enabled.

**Formula**

`unmarked_days` = end − start + 1 − holidays − `attendance_count`.

**Evidence** [payroll_entry.py L1295–1315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1295-L1315) `PayrollEntry.get_employees_with_unmarked_attendance`; [payroll_entry.py L1276–1278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1276-L1278) `PayrollEntry.get_employees_with_unmarked_attendance`; [payroll_entry.py L1297–1315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1297-L1315) `PayrollEntry.get_employees_with_unmarked_attendance`

**Tests cited** `TestPayrollEntry.test_validate_attendance`, `TestPayrollEntry.test_validate_attendance_with_holiday_list_assignment`

---

<a id="h-pay-run-tax-114"></a>

### H-PAY-RUN-TAX-114 · Block duplicate salary dates

`validation` · trigger `before_submit` · applies to Payroll Entry · confidence high

Skip an empty employee list. Otherwise check all selected employees for noncancelled slips with both dates exactly equal to the run, without restricting company or payroll entry.

**Conditions**

- Any employee already has a matching draft or submitted slip.

**Refused when**

- Block submission with affected employees and links to duplicate slips.

**Evidence** [payroll_entry.py L85–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L85-L114) `PayrollEntry.validate_existing_salary_slips`

---

<a id="h-pay-run-tax-115"></a>

### H-PAY-RUN-TAX-115 · Require payable account type

`validation` · trigger `before_submit` · applies to Payroll Entry · confidence high

Read the selected account type. Only Payable satisfies the payroll submission check.

**Conditions**

- The account type differs from Payable.

**Refused when**

- Refuse submission and link the account whose type needs correction.

**Evidence** [payroll_entry.py L116–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L116-L128) `PayrollEntry.validate_payroll_payable_account`

---

<a id="h-pay-run-tax-116"></a>

### H-PAY-RUN-TAX-116 · Attendance submission gate

`validation` · trigger `before_submit` · applies to Payroll Entry · confidence high

Check existing slips, then payable account, then missing attendance. Proceed only with a falsy attendance result.

**Conditions**

- The attendance lookup returns at least one gap.
- The run has attendance validation enabled.

**Refused when**

- Block submission and explain that employee attendance remains unmarked.

**Evidence** [payroll_entry.py L75–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L75-L79) `PayrollEntry.before_submit`; [payroll_entry.py L1276–1278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1276-L1278) `PayrollEntry.get_employees_with_unmarked_attendance`

**Tests cited** `TestPayrollEntry.test_validate_attendance`, `TestPayrollEntry.test_validate_attendance_with_holiday_list_assignment`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-117"></a>

### H-PAY-RUN-TAX-117 · Start submitted payroll

`state` · trigger `on_submit` · applies to Payroll Entry · confidence high

Persist Submitted and start salary slip creation. The submission hook records payroll frequency, stored headcount or row count, attendance and timesheet booleans and inclusive duration if both dates exist, plus a first payroll event.

**Evidence** [payroll_entry.py L81–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L81-L83) `PayrollEntry.on_submit`; [hooks.py L242–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L242-L242) `<module>`; [telemetry.py L253–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/telemetry.py#L253-L264) `on_payroll_entry_submit`; [telemetry.py L146–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/telemetry.py#L146-L149) `_duration_days`

**Tests cited** `TestPayrollEntry.test_payroll_entry`, `TestPayrollEntry.test_payroll_entry_status`

---

<a id="h-pay-run-tax-118"></a>

### H-PAY-RUN-TAX-118 · Dispatch slip creation

`automation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.create_salary_slips` · applies to Payroll Entry · confidence high

Require POST and run write permission. For nonempty staff pass employee identifiers, run, dates, timesheet mode, frequency, company, posting date, proof tax choice, rate and currency to the worker. Above 30 rows or with `enqueue_payroll_entry` set, persist Queued, enqueue with timeout 3000 and alert. Otherwise run inline and reload. Disable progress in both cases.

**Conditions**

- Creation requires employees and write access. Queue only above the threshold or when forced.

**Refused when**

- Missing write rights prevent creation.

**Evidence** [payroll_entry.py L271–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L271-L311) `PayrollEntry.create_salary_slips`

**Tests cited** `TestPayrollEntry.test_salary_slip_operation_queueing`

---

<a id="h-pay-run-tax-119"></a>

### H-PAY-RUN-TAX-119 · Insert missing drafts

`automation` · trigger `called-by:create_salary_slips_for_employees` · applies to Payroll Entry · confidence high

Load the cached run. Subtract employees with a noncancelled slip for this company and run contained within the requested dates from the distinct requested employees. Insert one slip per remainder with passed payroll and currency data and the proof tax switch. Set subtraction loses ordering. The run load precedes the protected block. Each insertion uses ordinary permissions and there is no per-employee rollback boundary.

**Conditions**

- Only requested employees without an existing contained run slip receive drafts.

**Steps**

1. Load the cached run.
2. Subtract employees with a noncancelled slip for this company and run contained within the requested dates from the distinct requested employees.
3. Insert one slip per remainder with passed payroll and currency data and the proof tax switch.
4. Set subtraction loses ordering.

**Evidence** [payroll_entry.py L1792–1807](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1792-L1807) `get_existing_salary_slips`; [payroll_entry.py L1711–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1711-L1736) `create_salary_slips_for_employees`; [payroll_entry.py L1736–1764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1736-L1764) `create_salary_slips_for_employees`

**Tests cited** `TestPayrollEntry.test_payroll_entry`

---

<a id="h-pay-run-tax-120"></a>

### H-PAY-RUN-TAX-120 · Finish creation

`state` · trigger `called-by:create_salary_slips` · applies to Payroll Entry · confidence high

When progress is requested report each completed insertion as a percentage of remaining candidates. After the loop persist Submitted, mark slips created and clear errors even if all candidates were excluded. Warn with the excluded employee identifiers when present. The worker defaults to publishing progress, but both dispatch paths disable it. Excluded identifiers are distinct and the warning is orange.

**Conditions**

- The insertion loop completed without exception.

**Formula**

Progress = count × 100 / candidate count.

**Evidence** [payroll_entry.py L1738–1754](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1738-L1754) `create_salary_slips_for_employees`; [payroll_entry.py L294–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L294-L311) `PayrollEntry.create_salary_slips`; [payroll_entry.py L1711–1719](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1711-L1719) `create_salary_slips_for_employees`; [payroll_entry.py L1792–1807](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1792-L1807) `get_existing_salary_slips`

**Tests cited** `TestPayrollEntry.test_salary_slip_operation_failure`

---
