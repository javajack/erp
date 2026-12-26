---
title: "H-PAY-SLIP: rules 122 to 249"
description: "Rule catalogue for Salary structures, components and salary slip calculation, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Salary structures, components and salary slip calculation](/kb/payroll/h-pay-slip/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-slip-122"></a>

### H-PAY-SLIP-122 · CTC solver fallback: find an upper bound for the base

`calculation` · trigger `called-by:solve_base_for_ctc` · applies to Salary Structure Assignment, Job Offer, Employee Promotion · confidence high

When the cost-to-company (CTC) solver has to fall back to bisection, it first looks for a base amount whose yearly CTC reaches the target (`target_ctc`). The lower bound starts at 0 and the upper bound starts at `scale`, the starting estimate passed by the caller, or at 1 if that estimate is zero. Up to 20 times, the CTC at the upper bound is evaluated: if it is greater than or equal to the target the search for a bound stops; otherwise the old upper bound becomes the lower bound and the upper bound is doubled. If all 20 checks fall short, no bisection takes place: the upper bound after the last doubling (never yet evaluated) is rounded to 2 decimals and returned together with the CTC evaluated at that rounded base, even though it may be far below the target.

**Conditions**

- Reached only through `solve_base_for_ctc`, both when the two initial probes rise with the base but linear projection fails and when they do not rise.
- The caller has already returned (0, 0) for a target of zero or less.

**Steps**

1. Set the lower bound to 0 and the upper bound to the starting estimate, or 1 when the estimate is zero.
2. Repeat at most 20 times: stop if CTC(upper) is at least the target, else set lower to upper and double upper.
3. If the 20 attempts are used up, round the upper bound to 2 decimals and return it with its CTC.

**Edge cases**

- A structure whose CTC does not depend on the base (fixed amounts only) exhausts all 20 attempts when the target exceeds the fixed cost; the caller then detects the flat case and replaces the huge base (see [H-PAY-SLIP-120](/kb/rules/h-pay-slip-1/#h-pay-slip-120)).

**Porting notes**

- Each probe writes the base, rounded to 2 decimals, to the in-memory assignment and re-evaluates every component formula, so one solve can run many full structure evaluations.
- The search assumes CTC does not decrease as the base rises; it is not checked.
- Rounding follows the framework rounding method system setting.

**Formula**

upper after exhaustion = starting upper × 2^20

**Evidence** [utils.py L236–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L236-L245) `_bisect_base_for_ctc`; [utils.py L181–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L184) `<module>`; [utils.py L198–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L198-L212) `solve_base_for_ctc`; [utils.py L194–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L194-L196) `solve_base_for_ctc`; [data.py L1123–1175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1175) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [utils.py L187–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L187-L189) `solve_base_for_ctc`

**Tests cited** `TestJobOffer.test_base_independent_structure_does_not_divide_by_zero`

---

<a id="h-pay-slip-123"></a>

### H-PAY-SLIP-123 · Pay periods per year of a salary structure

`defaulting` · trigger `called-by:compute_compensation, called-by:EmployeePromotion.get_revised_salary` · applies to Salary Structure, Job Offer, Employee Promotion · confidence high

The number of pay periods in a year is taken from the payroll frequency (`payroll_frequency`) of the named Salary Structure, read from the cache: Monthly 12, Fortnightly 26, Bimonthly 24, Weekly 52, Daily 365. A blank or unrecognised frequency counts as 12. The Job Offer and Employee Promotion break-ups use this number to turn yearly gross and CTC into per-period figures and to turn per-period amounts into yearly ones.

**Formula**

periods = lookup(payroll_frequency), else 12

**Evidence** [utils.py L260–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L260-L266) `get_periods_per_year`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`; [job_offer.py L325–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L325-L335) `compute_compensation`; [employee_promotion.py L75–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L75-L82) `EmployeePromotion.get_revised_salary`

**Tests cited** `TestJobOffer.test_yearly_uses_periods_per_year`

---

<a id="h-pay-slip-124"></a>

### H-PAY-SLIP-124 · CTC break-up: which rows are listed and in what order

`report` · trigger `called-by:compute_compensation, called-by:EmployeePromotion.get_revised_salary (Job Offer save and api:hrms.hr.doctype.job_offer.job_offer.get_compensation_details; Employee Promotion save and its revised-salary APIs)` · applies to Job Offer, Employee Promotion · confidence high

The break-up is built from a full-cycle evaluation of every earning, deduction and employer contribution of the structure for the prospective or revised assignment. A component row qualifies only if it is not statistical and its evaluated `default_amount` is not zero (negative amounts qualify). The list holds, in order: each qualifying earning, the Gross Pay summary, each qualifying employer contribution not named in the omission list, the total CTC summary and the take-home summary; individual deductions are never listed. If there is no qualifying earning and no qualifying employer contribution (before the omission list is applied), an empty list is returned even when deductions exist.

**Conditions**

- Job Offer: a Salary Structure and `calculate_component_amount_from` are set; in CTC mode the target is above zero, in base mode the base is non-zero.
- Employee Promotion: both `salary_structure` and `revised_base` are set.
- The omission list is matched by component name and applies to employer contributions only.

**Steps**

1. Evaluate all component tables of the assignment.
2. Keep non-statistical rows with non-zero amounts.
3. Return an empty list if neither earnings nor employer contributions remain.
4. Emit earnings, Gross Pay, shown contributions, total CTC, take-home.

**Edge cases**

- An earning flagged `do_not_include_in_total` is still listed above Gross Pay although it is not part of the gross figure, so the listed earnings need not add up to Gross Pay.
- An earning or contribution whose condition is false for the full cycle evaluates to 0 and is left out.
- Contributions hidden by the omission list still count in the CTC total; the CTC label then states that statutory contributions are included.
- The omission list comes from a regional override point that returns nothing by default, and the India overrides registered by this application do not replace it.
- Job Offer keeps the previously built rows on save when none of its compensation inputs changed.

**Evidence** [utils.py L269–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L269-L309) `get_breakup_rows`; [utils.py L283–286](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L283-L286) `get_breakup_rows.payable`; [salary_structure_assignment.py L278–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L278-L297) `SalaryStructureAssignment.get_evaluated_components`; [salary_structure_assignment.py L491–501](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L491-L501) `SalaryStructureAssignment._evaluate_component_table`; [salary_structure_assignment.py L367–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L367-L371) `SalaryStructureAssignment._evaluate_all_components`; [job_offer.py L287–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L287-L289) `get_components_left_out_of_offer`; [hooks.py L317–323](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L317-L323) `<module>`; [job_offer.py L302–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L302-L335) `compute_compensation`; [job_offer.py L93–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L93-L109) `JobOffer.set_compensation`; [job_offer.py L351–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L351-L361) `get_compensation_details`; [employee_promotion.py L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L87-L94) `EmployeePromotion.get_revised_assignment`

**Tests cited** `TestJobOffer.test_breakup_reads_top_to_bottom`, `TestJobOffer.test_zero_components_are_left_out`, `TestJobOffer.test_breakup_excludes_deductions`, `TestEmployeePromotion.test_ctc_breakup_is_filled_from_revised_base`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-126"></a>

### H-PAY-SLIP-126 · Salary slip filters for the payment-mode report

`report` · trigger `called-by:get_data (report:Salary Payments Based On Payment Mode)` · applies to Salary Slip · confidence high

The shared filter builder returns one condition for each filter that has a truthy value: equality on `department`, `branch`, `company` and `mode_of_payment`, and, for `month` and `year`, equality between the month or year of the slip start date (`start_date`) and the filter value converted to an integer. A missing or empty filter adds no condition, and with no filters the list is empty. The report combines all returned conditions with AND.

**Edge cases**

- Month and year are independent: a month without a year matches that month in every year.
- A year picked from the year list, which is built from slip end dates, is matched here against start dates, so a slip spanning a year end is found only under its start year.
- The report screen offers no payment-mode filter, so that condition applies only when the caller passes it.
- The ECS report defines its own filter builder of the same name, without the payment-mode condition.

**Evidence** [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`; [salary_payments_based_on_payment_mode.py L76–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L76-L87) `get_data`; [utils.py L348–356](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L348-L356) `get_years`; [salary_slip_deductions_report_filters.js L5–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L5-L49) `<module>`; [salary_payments_via_ecs.py L69–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L69-L84) `get_conditions`

---

<a id="h-pay-slip-128"></a>

### H-PAY-SLIP-128 · Preserve author formatting

`state` · trigger `before_validate, on_update` · applies to Salary Component · confidence high

Before validating a Salary Component, the system keeps the original `condition` and `formula` text and replaces each field with a flattened form: surrounding blank space is stripped and the lines are joined with single spaces, and an empty value becomes no value. After the save it writes each original text back to the database if it differs from the flattened one. The stored component therefore keeps the author’s line breaks.

**Conditions**

- Flattening happens on saves of the component.

**Edge cases**

- Indentation inside later lines is kept in the joined text.

**Evidence** [salary_component.py L15–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L15-L17) `SalaryComponent.before_validate`; [salary_component.py L25–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L25-L30) `SalaryComponent.on_update`; [utils.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L39-L45) `sanitize_expression`; [document.py L1745–1747](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1747) `Document.run_before_save_methods`

---

<a id="h-pay-slip-129"></a>

### H-PAY-SLIP-129 · Component abbreviation

`naming` · trigger `validate` · applies to Salary Component · confidence high

Before account, accrual and arrear checks, generate a missing abbreviation from uppercased word initials. Trim supplied or generated text. If another component already has that value, append underscore and a number. Start at one or increment the suffix of the longest then lexically greatest matching numbered value, advancing until free.

**Conditions**

- Before account, accrual and arrear checks, generate a missing abbreviation from uppercased word initials.
- If another component already has that value, append underscore and a number.
- Start at one or increment the suffix of the longest then lexically greatest matching numbered value, advancing until free.

**Porting notes**

- The initial exclusion of self does not constrain suffix lookup. Concurrent allocations may collide.

**Evidence** [salary_component.py L19–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L19-L23) `SalaryComponent.validate`; [salary_component.py L42–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L42-L53) `SalaryComponent.validate_abbr`; [naming.py L534–561](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L534-L561) `append_number_if_name_exists`

---

<a id="h-pay-slip-130"></a>

### H-PAY-SLIP-130 · Invalidate component caches

`automation` · trigger `clear_cache (run by the framework after each save)` · applies to Salary Component · confidence high

Whenever a Salary Component’s document cache is cleared, the system first deletes the two shared caches built from components: the abbreviation value map (`SALARY_COMPONENT_VALUES`) and the tax components by company map (`TAX_COMPONENTS_BY_COMPANY`). It then does the normal cache clearing.

**Evidence** [salary_component.py L32–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L32-L40) `SalaryComponent.clear_cache`; [document.py L1806–1807](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1806-L1807) `Document.run_post_save_methods`

---

<a id="h-pay-slip-131"></a>

### H-PAY-SLIP-131 · Missing accounts

`validation` · trigger `validate` · applies to Salary Component · confidence high

Warn when a nonstatistical component lacks account rows or any row lacks an account. This check neither requires a liability account nor blocks saving.

**Conditions**

- Warn when a nonstatistical component lacks account rows or any row lacks an account.
- This check neither requires a liability account nor blocks saving.

**Evidence** [salary_component.py L55–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L55-L61) `SalaryComponent.validate_accounts`

---

<a id="h-pay-slip-132"></a>

### H-PAY-SLIP-132 · Accrual category

`validation` · trigger `validate` · applies to Salary Component · confidence high

An accrual flag requires an Earning. Unflagged components pass this category check.

**Conditions**

- An accrual flag requires an Earning.

**Refused when**

- A flagged non-earning must stop accruing or change category.

**Evidence** [salary_component.py L63–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L63-L68) `SalaryComponent.validate_accrual_component`

---

<a id="h-pay-slip-133"></a>

### H-PAY-SLIP-133 · Benefit accrual consistency

`validation` · trigger `validate` · applies to Salary Component · confidence high

For flexible benefits require accrual exactly for period-end payout or per-cycle accrual with claim-only payment. Other methods including a missing method require the flag off.

**Conditions**

- For flexible benefits require accrual exactly for period-end payout or per-cycle accrual with claim-only payment.
- Other methods including a missing method require the flag off.

**Refused when**

- Either accrual method without the flag requires enabling accrual.
- Any other flexible method with accrual requires disabling it.

**Edge cases**

- A component that is not a flexible benefit skips this consistency check, so it may be an accrual component with any payout method.

**Evidence** [salary_component.py L70–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L70-L90) `SalaryComponent.validate_accrual_component`

---

<a id="h-pay-slip-134"></a>

### H-PAY-SLIP-134 · No variable tax arrears

`validation` · trigger `validate` · applies to Salary Component · confidence high

Variable taxable-salary calculation and arrear eligibility cannot coexist on the same component.

**Conditions**

- Variable taxable-salary calculation and arrear eligibility cannot coexist on the same component.

**Refused when**

- A variable tax component marked for arrears must lose that flag.

**Evidence** [salary_component.py L92–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L92-L97) `SalaryComponent.valide_arrear_component`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-136"></a>

### H-PAY-SLIP-136 · Authorize structure synchronization

`permission` · trigger `api:hrms.payroll.doctype.salary_component.salary_component.SalaryComponent.update_salary_structures` · applies to Salary Component · confidence high

Accept POST requests. Use the supplied structures or discover targets when the list is empty. Check write permission separately, load and snapshot each structure, then choose the first matching detail in the component type’s table. Skip structures with no match.

**Conditions**

- Use the supplied structures or discover targets when the list is empty.
- Check write permission separately, load and snapshot each structure, then choose the first matching detail in the component type’s table.
- Skip structures with no match.

**Refused when**

- Missing structure write permission stops synchronization.

**Evidence** [salary_component.py L112–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L112-L139) `SalaryComponent.update_salary_structures`; [utils.py L50–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L50-L54) `<module>`

**Tests cited** `TestSalaryComponent.test_update_salary_structures`

---

<a id="h-pay-slip-137"></a>

### H-PAY-SLIP-137 · Persist synchronized value

`state` · trigger `api:hrms.payroll.doctype.salary_component.salary_component.SalaryComponent.update_salary_structures` · applies to Salary Component · confidence high

For each target structure, the row of this component is updated in the database without validating or resubmitting the structure, including submitted structures. For a formula update, the row also takes the component’s `amount_based_on_formula` setting, and the formula is cleared when the component does not use a formula. Any other field name receives the supplied value unchanged. A version entry attributed to the component is saved and the structure cache is cleared. Access checks and the choice of structures are in [H-PAY-SLIP-136](/kb/rules/h-pay-slip-2/#h-pay-slip-136).

**Conditions**

- The structure has a row for the component in the table that matches the component type.

**Edge cases**

- Only the first matching row of the table is changed.
- The supplied text is written as given, without flattening or evaluating it.
- A structure without a matching row is skipped with no version entry.

**Porting notes**

- The endpoint does not restrict field names to the two browser choices and does not run the ordinary save validation. The browser sends the value currently on the component form, or an empty string.

**Evidence** [salary_component.py L113–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L113-L116) `SalaryComponent.update_salary_structures`; [salary_component.py L140–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L140-L155) `SalaryComponent.update_salary_structures`; [salary_component.py L121–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L121-L139) `SalaryComponent.update_salary_structures`; [salary_component.js L153–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L153-L162) `<module>`

**Tests cited** `TestSalaryComponent.test_update_salary_structures`

---

<a id="h-pay-slip-138"></a>

### H-PAY-SLIP-138 · Account selectors

`defaulting` · trigger `client` · applies to Salary Component · confidence high

Restrict accounts to leaves in the row company and liability accounts additionally to the Liability root. The earning group selector requests only flexible benefit groups.

**Conditions**

- The earning group selector requests only flexible benefit groups.

**Steps**

1. Restrict accounts to leaves in the row company and liability accounts additionally to the Liability root.
2. The earning group selector requests only flexible benefit groups.

**Edge cases**

- The Salary Component definition lists no `earning_component_group` field, so that selector has no field to act on.

**Evidence** [salary_component.js L10–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L10-L39) `<module>`; [salary_component.json L12–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L12-L49) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-139"></a>

### H-PAY-SLIP-139 · Component switches

`defaulting` · trigger `client` · applies to Salary Component · confidence high

Restoring inclusion in totals clears account exclusion. Enabling arrears enables payment-day dependence. Choosing Earning enables taxation and disables variable tax. Choosing Deduction clears taxation, flexible benefit and accrual. The type handler has no employer branch.

**Conditions**

- Each change is handled separately for the relevant component switch.

**Steps**

1. Restoring inclusion in totals clears account exclusion.
2. Enabling arrears enables payment-day dependence.
3. Choosing Earning enables taxation and disables variable tax.
4. Choosing Deduction clears taxation, flexible benefit and accrual.
5. The type handler has no employer branch.

**Evidence** [salary_component.js L56–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L56-L66) `<module>`; [salary_component.js L93–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L93-L103) `<module>`

---

<a id="h-pay-slip-140"></a>

### H-PAY-SLIP-140 · Formula reset

`defaulting` · trigger `client` · applies to Salary Component · confidence high

Enabling `is_flexible_benefit` or `variable_based_on_taxable_salary` clears `formula` and `condition` and sets `amount_based_on_formula`, `statistical_component`, `do_not_include_in_total`, `do_not_include_in_accounts` and `depends_on_payment_days` to 0. Enabling flexible benefits additionally blanks `formula` and sets `amount` to 0. Turning flexible benefits off blanks `payout_method`. While flexible benefits are on, choosing either of the two accrual payout methods sets `accrual_component` to 1, and any other value of `payout_method` sets it to 0. Every change of `variable_based_on_taxable_salary`, on or off, sets `arrear_component` to 0.

**Conditions**

- These are browser handlers on the Salary Component form; each runs when its own field changes.

**Evidence** [salary_component.js L68–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L68-L91) `<module>`; [salary_component.js L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L105-L110) `<module>`; [salary_component.js L187–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L187-L197) `<module>`; [salary_component.js L78–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L78-L91) `<module>`; [salary_component.js L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L105-L110) `<module>`; [salary_component.js L187–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L187-L197) `<module>`

---

<a id="h-pay-slip-141"></a>

### H-PAY-SLIP-141 · Structure shortcut

`automation` · trigger `client` · applies to Salary Component · confidence high

Refresh enables expression suggestions. For saved components offer a new structure seeded with a row in earnings, deductions or employer contributions according to type and open it for editing.

**Conditions**

- For saved components offer a new structure seeded with a row in earnings, deductions or employer contributions according to type and open it for editing.

**Steps**

1. Refresh enables expression suggestions.
2. For saved components offer a new structure seeded with a row in earnings, deductions or employer contributions according to type and open it for editing.

**Evidence** [salary_component.js L4–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L4-L8) `<module>`; [salary_component.js L41–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L41-L54) `<module>`; [salary_component.js L174–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L174-L184) `<module>`

---

<a id="h-pay-slip-142"></a>

### H-PAY-SLIP-142 · Synchronization confirmation

`automation` · trigger `client` · applies to Salary Component · confidence high

On saved components offer separate formula and condition actions. Fetch targets and warn if none exist. Otherwise list the targets for confirmation and only then send their names, lowercase field and current value or empty string. Notify success when no exception returns.

**Conditions**

- On saved components offer separate formula and condition actions.
- Fetch targets and warn if none exist.
- Otherwise list the targets for confirmation and only then send their names, lowercase field and current value or empty string.
- Notify success when no exception returns.

**Steps**

1. On saved components offer separate formula and condition actions.
2. Fetch targets and warn if none exist.
3. Otherwise list the targets for confirmation and only then send their names, lowercase field and current value or empty string.
4. Notify success when no exception returns.

**Edge cases**

- The value sent is the one currently on the open form, whether or not the component has been saved.

**Evidence** [salary_component.js L41–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L41-L54) `<module>`; [salary_component.js L112–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L112-L172) `<module>`

---

<a id="h-pay-slip-143"></a>

### H-PAY-SLIP-143 · Prepare expressions

`defaulting` · trigger `before_validate, before_update_after_submit` · applies to Salary Structure · confidence high

Before validation and before a submitted structure is updated, the structure rewrites the `condition` and `formula` of every earnings, deductions and employer contributions row. It first trims the stored text (a missing value becomes empty text) and keeps that trimmed, possibly multi-line, original aside. It then works with a one-line version whose lines are joined by single spaces; an empty expression becomes null for the duration of the checks.

**Conditions**

- Runs on `before_validate` and on `before_update_after_submit`.
- All three component tables are processed.

**Steps**

1. Trim each expression.
2. Keep the trimmed original.
3. Replace the field with the single-line form.

**Evidence** [salary_structure.py L19–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L19-L23) `SalaryStructure.before_validate`; [salary_structure.py L161–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L161-L167) `SalaryStructure.sanitize_condition_and_formula_fields`; [utils.py L39–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L39-L48) `sanitize_expression`; [salary_structure.py L22–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L22-L23) `SalaryStructure.before_update_after_submit`

**Tests cited** `TestSalaryStructure.test_whitespaces_in_formula_conditions_fields`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-144"></a>

### H-PAY-SLIP-144 · Restore structure text

`state` · trigger `on_update, on_update_after_submit` · applies to Salary Structure · confidence high

After an ordinary save and after an update of a submitted structure, every component row of all three tables gets back the trimmed original `condition` and `formula` that were set aside before validation, so users see their multi-line text. The structure then writes the parent and all child rows directly to the database, without running validation again.

**Conditions**

- On ordinary and post-submit updates replace all component conditions and formulas with saved originals and write parent and children directly.

**Porting notes**

- `db_update_all` writes rows directly; no events or checks run for this second write.

**Evidence** [salary_structure.py L35–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L35-L39) `SalaryStructure.on_update`; [salary_structure.py L169–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L169-L176) `SalaryStructure.reset_condition_and_formula_fields`; [salary_structure.py L38–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L38-L39) `SalaryStructure.on_update_after_submit`

**Tests cited** `TestSalaryStructure.test_whitespaces_in_formula_conditions_fields`

---

<a id="h-pay-slip-145"></a>

### H-PAY-SLIP-145 · Master precedence

`defaulting` · trigger `validate` · applies to Salary Structure · confidence high

Before amount, duplicate, tax, dependency, timesheet, formula and benefit checks, refresh all three component tables. When a master exists overwrite payment-day, variable tax, taxable and flexible flags. Copy formula mode, formula and amount only when both amount and formula are falsy, including zero.

**Conditions**

- Before amount, duplicate, tax, dependency, timesheet, formula and benefit checks, refresh all three component tables.
- When a master exists overwrite payment-day, variable tax, taxable and flexible flags.
- Copy formula mode, formula and amount only when both amount and formula are falsy, including zero.

**Steps**

1. Before amount, duplicate, tax, dependency, timesheet, formula and benefit checks, refresh all three component tables.
2. When a master exists overwrite payment-day, variable tax, taxable and flexible flags.
3. Copy formula mode, formula and amount only when both amount and formula are falsy, including zero.

**Evidence** [salary_structure.py L25–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L25-L33) `SalaryStructure.validate`; [salary_structure.py L58–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L58-L82) `SalaryStructure.set_missing_values`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

**Tests cited** `TestSalaryStructure.test_missing_values_set_on_employer_contributions`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-146"></a>

### H-PAY-SLIP-146 · Timesheet net floor

`validation` · trigger `validate` · applies to Salary Structure · confidence high

Only timesheet structures undergo the float-converted net pay floor check. Zero is allowed.

**Conditions**

- Only timesheet structures undergo the float-converted net pay floor check.
- Zero is allowed.

**Refused when**

- A negative timesheet net is refused as below zero.

**Edge cases**

- The stored net pay of a structure is computed only by the browser form, which sets it to zero for timesheet structures; the server never derives it, so this refusal is reachable only with a net pay supplied directly.

**Evidence** [salary_structure.py L114–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L114-L116) `SalaryStructure.validate_amount`; [salary_structure.js L281–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L281-L289) `<module>`; [salary_structure.py L25–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L25-L33) `SalaryStructure.validate`

---

<a id="h-pay-slip-147"></a>

### H-PAY-SLIP-147 · Repeated rows

`validation` · trigger `validate` · applies to Salary Structure · confidence high

Group by component separately in each component table. Repeated rows pass if all have conditions, without proving the conditions mutually exclusive.

**Conditions**

- Group by component separately in each component table.
- Repeated rows pass if all have conditions, without proving the conditions mutually exclusive.

**Refused when**

- A duplicate group containing an unconditional row must be consolidated or given conditions on every row.

**Evidence** [salary_structure.py L84–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L84-L103) `SalaryStructure.validate_repeated_components`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

**Tests cited** `TestSalaryStructure.test_repeated_component_without_condition_is_blocked`, `TestSalaryStructure.test_repeated_component_with_conditions_is_allowed`

---

<a id="h-pay-slip-148"></a>

### H-PAY-SLIP-148 · Slab deduction inputs

`validation` · trigger `validate` · applies to Salary Structure · confidence high

Variable tax deductions must have neither a truthy amount nor a formula. A zero amount alone passes.

**Conditions**

- Variable tax deductions must have neither a truthy amount nor a formula.
- A zero amount alone passes.

**Refused when**

- Any supplied formula or nonzero amount on a variable tax row must be removed.

**Edge cases**

- Master refresh runs before this check: it overwrites the variable tax flag from the component master and, for a row with neither amount nor formula, copies the master amount and formula, which this check can then refuse.

**Evidence** [salary_structure.py L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L105-L112) `SalaryStructure.validate_component_based_on_tax_slab`; [salary_structure.py L25–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L25-L33) `SalaryStructure.validate`; [salary_structure.py L74–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L74-L82) `SalaryStructure.set_missing_values`

---

<a id="h-pay-slip-149"></a>

### H-PAY-SLIP-149 · Double proration

`validation` · trigger `validate` · applies to Salary Structure · confidence high

Collect abbreviations from every payment-day-dependent row across all three tables. For each dependent row with formula text, search for any collected abbreviation between word boundaries including itself, even when formula mode is off.

**Conditions**

- For each dependent row with formula text, search for any collected abbreviation between word boundaries including itself, even when formula mode is off.

**Refused when**

- A match requires disabling day dependence on the consuming component to avoid double reduction.

**Porting notes**

- Abbreviations are interpolated as regular expressions without escaping.

**Evidence** [salary_structure.py L118–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L118-L137) `SalaryStructure.validate_payment_days_based_dependent_component`; [salary_structure.py L139–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L139-L144) `SalaryStructure.get_component_abbreviations`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

**Tests cited** `TestSalarySlip.test_component_amount_dependent_on_another_payment_days_based_component`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-150"></a>

### H-PAY-SLIP-150 · Hourly replacement warning

`validation` · trigger `validate` · applies to Salary Structure · confidence high

Only for timesheet structures warn at the first earning matching the wage component that hourly pay will supersede it. The warning uses the parent index.

**Conditions**

- Only for timesheet structures warn at the first earning matching the wage component that hourly pay will supersede it.

**Evidence** [salary_structure.py L146–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L146-L159) `SalaryStructure.validate_timesheet_component`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-151"></a>

### H-PAY-SLIP-151 · Inactive formula warning

`validation` · trigger `validate` · applies to Salary Structure · confidence high

In each component table warn per row containing formula text while formula mode is off. No value is changed and saving continues.

**Conditions**

- In each component table warn per row containing formula text while formula mode is off.

**Evidence** [salary_structure.py L41–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L41-L56) `SalaryStructure.validate_formula_setup`

---

<a id="h-pay-slip-152"></a>

### H-PAY-SLIP-152 · Assign by employee filters

`automation` · trigger `api:hrms.payroll.doctype.salary_structure.salary_structure.SalaryStructure.assign_salary_structure` · applies to Salary Structure · confidence high

For POST assignment list permitted Active employees by truthy company, grade, department, designation, employee name and branch. Notify on no matches. Above 20 employees queue the batch with timeout 3000, otherwise run inline. Forward structure, payable account, start, base, variable and slab unchanged.

**Conditions**

- For POST assignment list permitted Active employees by truthy company, grade, department, designation, employee name and branch.
- Notify on no matches.
- Above 20 employees queue the batch with timeout 3000, otherwise run inline.

**Steps**

1. For POST assignment list permitted Active employees by truthy company, grade, department, designation, employee name and branch.
2. Notify on no matches.
3. Above 20 employees queue the batch with timeout 3000, otherwise run inline.
4. Forward structure, payable account, start, base, variable and slab unchanged.

**Refused when**

- If the caller lacks read and select roles and has no shared records, the query reports insufficient access.

**Edge cases**

- No structure status check happens in this method; the created assignments run their own validations.
- The structure form offers single and bulk assignment documents and does not call this method.
- A base left empty is applied to every listed employee, and each assignment then falls back to its own schema fetch rules.

**Evidence** [salary_structure.py L182–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L182-L229) `SalaryStructure.assign_salary_structure`; [salary_structure.py L178–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L178-L180) `SalaryStructure.get_employees`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`; [salary_structure.js L124–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L124-L145) `<module>`

**Tests cited** `TestSalaryStructure.test_salary_structures_assignment`, `TestSalaryStructure.test_assign_salary_structure_respects_employee_user_permissions`

---

<a id="h-pay-slip-153"></a>

### H-PAY-SLIP-153 · Batch exclusions

`integration` · trigger `called-by:assign_salary_structure_for_employees` · applies to Salary Structure · confidence high

Return distinct employees in the requested set with a submitted assignment matching structure, company and exact effective date. Notify with names only if any are found.

**Conditions**

- Return distinct employees in the requested set with a submitted assignment matching structure, company and exact effective date.
- Notify with names only if any are found.

**Steps**

1. Return distinct employees in the requested set with a submitted assignment matching structure, company and exact effective date.
2. Notify with names only if any are found.

**Refused when**

- The later assignment date validation refuses an employee who already has a submitted assignment on that date.

**Edge cases**

- An assignment to a different structure on the same date is not excluded here; that employee then fails the assignment date check and is only logged.

**Evidence** [salary_structure.py L325–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L325-L345) `get_existing_assignments`; [salary_structure_assignment.py L113–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L113-L119) `SalaryStructureAssignment.validate_dates`; [salary_structure.py L270–275](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L270-L275) `assign_salary_structure_for_employees`

---

<a id="h-pay-slip-154"></a>

### H-PAY-SLIP-154 · Per-employee transaction

`automation` · trigger `called-by:SalaryStructure.assign_salary_structure` · applies to Salary Structure · confidence high

Read exclusions once. Set a savepoint per employee, skip existing assignments and count each remaining attempt before creation. Append successful names and publish progress after creation. Roll back only to that savepoint and log on exception, continuing the loop. Announce success if any names accumulated.

**Conditions**

- Read exclusions once.
- Set a savepoint per employee, skip existing assignments and count each remaining attempt before creation.
- Append successful names and publish progress after creation.
- Roll back only to that savepoint and log on exception, continuing the loop.
- Announce success if any names accumulated.

**Steps**

1. Read exclusions once.
2. Set a savepoint per employee, skip existing assignments and count each remaining attempt before creation.
3. Append successful names and publish progress after creation.
4. Roll back only to that savepoint and log on exception, continuing the loop.
5. Announce success if any names accumulated.

**Edge cases**

- Failed employees are written to the error log only; the completion message is shown if at least one succeeded and names no failures.

**Formula**

progress percent = attempts × 100 ÷ count of distinct nonexcluded employees

**Evidence** [salary_structure.py L232–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L232-L278) `assign_salary_structure_for_employees`

**Tests cited** `TestSalaryStructure.test_salary_structures_assignment`, `TestSalaryStructure.test_assign_salary_structure_respects_employee_user_permissions`

---

<a id="h-pay-slip-155"></a>

### H-PAY-SLIP-155 · Payable currency

`validation` · trigger `called-by:assign_salary_structure_for_employees, called-by:BulkSalaryStructureAssignment._bulk_assign_structure` · applies to Salary Structure · confidence high

Use an explicit payable account or the company default. Accept account currency matching either the requested payroll currency or company currency.

**Conditions**

- Accept account currency matching either the requested payroll currency or company currency.

**Settings**

- Company `default_payroll_payable_account` fills an omitted account.

**Refused when**

- Missing explicit and default accounts require company setup.
- Any third currency requires an account in one of the two allowed currencies.

**Edge cases**

- Only the account currency is compared here; the company, group flag and account type of an explicit payable account are not checked.

**Evidence** [salary_structure.py L281–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L281-L308) `create_salary_structure_assignment`; [bulk_salary_structure_assignment.py L87–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L87-L97) `BulkSalaryStructureAssignment._bulk_assign_structure`

---

<a id="h-pay-slip-157"></a>

### H-PAY-SLIP-157 · Slip mapping access

`permission` · trigger `api:hrms.payroll.doctype.salary_structure.salary_structure.make_salary_slip` · applies to Salary Structure · confidence high

The public method forwards structure, optional target, employee, posting date, print options, preview flag and corrected days; only internal callers can request a permission bypass, which is off by default. A supplied employee always requires read access, even with the bypass. Unless bypassed, the mapper also requires read access on the structure, and, when strict user permissions are not enabled, create access on the target salary slip.

**Conditions**

- Employee read access is checked whenever an employee is supplied.
- The structure read check is skipped by the internal bypass.
- The target create check is skipped by the bypass or when the system setting `apply_strict_user_permissions` is on.

**Settings**

- System Settings `apply_strict_user_permissions`

**Refused when**

- Employee read denial prevents slip creation.

**Edge cases**

- The mapping declares no validation on the source structure status, so a draft structure can be previewed.
- The method is reached from the structure and assignment form previews, arrear previews, benefit claims, overtime slips and salary slip detail loading.

**Evidence** [salary_structure.py L348–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L348-L368) `make_salary_slip`; [salary_structure.py L371–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L383) `_make_salary_slip`; [mapper.py L68–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L68-L101) `get_mapped_doc`; [salary_structure.py L395–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L395-L412) `_make_salary_slip`; [salary_slip.py L385–385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L385-L385) `SalarySlip.get_emp_and_working_day_details`

---

<a id="h-pay-slip-158"></a>

### H-PAY-SLIP-158 · Map and print

`integration` · trigger `called-by:make_salary_slip` · applies to Salary Structure · confidence high

Map a cached structure into a slip ignoring child tables, mapping total earnings to gross, name to structure and currency to currency. Honor the internal permission switch. After processing, if the print choice converts to a nonzero integer, give the slip an employee preview name and render the requested format. Otherwise return the document.

**Conditions**

- After processing, if the print choice converts to a nonzero integer, give the slip an employee preview name and render the requested format.
- Otherwise return the document.

**Steps**

1. Map a cached structure into a slip ignoring child tables, mapping total earnings to gross, name to structure and currency to currency.
2. Honor the internal permission switch.
3. After processing, if the print choice converts to a nonzero integer, give the slip an employee preview name and render the requested format.
4. Otherwise return the document.

**Edge cases**

- Internal callers that bypass permissions include the India exemption calculation and the cost break-up report, both in preview mode.
- The preview name is built even when no employee was supplied.

**Evidence** [salary_structure.py L371–381](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L381) `_make_salary_slip`; [salary_structure.py L395–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L395-L419) `_make_salary_slip`; [utils.py L107–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L107-L113) `get_component_amt_from_salary_slip`; [employee_ctc_break_up.py L26–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L26-L33) `SalaryBreakupReport.__init__`

**Tests cited** `TestSalaryStructure.test_amount_totals`

---

<a id="h-pay-slip-159"></a>

### H-PAY-SLIP-159 · Mapping callback

`defaulting` · trigger `called-by:_make_salary_slip` · applies to Salary Structure · confidence high

The mapper’s postprocessor replaces the target employee only for a supplied employee. Within that branch it sets the posting date only if one was supplied. Without an employee the postprocessor ignores even a supplied posting date. In all cases it runs salary structure processing with the preview flag and corrected days, which fills the slip dates, payment details, day counts and net pay (rule [H-PAY-SLIP-342](/kb/rules/h-pay-slip-3/#h-pay-slip-342)).

**Conditions**

- The posting override requires both employee and posting date.

**Evidence** [salary_structure.py L385–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L385-L393) `_make_salary_slip.postprocess`

---

<a id="h-pay-slip-162"></a>

### H-PAY-SLIP-162 · Unique benefits

`validation` · trigger `validate` · applies to Salary Structure, Salary Structure Assignment · confidence high

Skip empty benefit lists. Otherwise a component may occur only once across employee benefits.

**Conditions**

- Skip empty benefit lists.
- Otherwise a component may occur only once across employee benefits.

**Refused when**

- A repeated benefit requires removing the duplicate.

**Evidence** [salary_structure.py L477–491](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L477-L491) `validate_max_benefit_for_flexible_benefit`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-163"></a>

### H-PAY-SLIP-163 · Individual benefit ceiling

`validation` · trigger `validate` · applies to Salary Structure, Salary Structure Assignment · confidence high

Look up the component benefit maximum for each row. Enforce only positive limits and accept equality.

**Conditions**

- Look up the component benefit maximum for each row.
- Enforce only positive limits and accept equality.

**Refused when**

- A higher amount must be reduced to the component maximum.

**Evidence** [salary_structure.py L492–507](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L492-L507) `validate_max_benefit_for_flexible_benefit`

---

<a id="h-pay-slip-164"></a>

### H-PAY-SLIP-164 · Aggregate benefit ceiling

`validation` · trigger `validate` · applies to Salary Structure, Salary Structure Assignment · confidence high

Sum all benefit amounts. A truthy overall limit caps this sum, with equality allowed and zero disabling the cap.

**Conditions**

- A truthy overall limit caps this sum, with equality allowed and zero disabling the cap.

**Refused when**

- An excess requires reducing benefits to the overall maximum.

**Edge cases**

- The sum is compared without rounding, so floating point error can matter when the amounts add up exactly to the limit.

**Evidence** [salary_structure.py L481–484](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L481-L484) `validate_max_benefit_for_flexible_benefit`; [salary_structure.py L492–492](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L492-L492) `validate_max_benefit_for_flexible_benefit`; [salary_structure.py L509–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L509-L515) `validate_max_benefit_for_flexible_benefit`

---

<a id="h-pay-slip-165"></a>

### H-PAY-SLIP-165 · Dashboard relations

`integration` · trigger `dashboard` · applies to Salary Structure · confidence high

Find assignments and slips through `salary_structure` and Employee Grade through `default_salary_structure`.

**Evidence** [salary_structure_dashboard.py L1–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure_dashboard.py#L1-L9) `get_data`

---

<a id="h-pay-slip-166"></a>

### H-PAY-SLIP-166 · Payment controls

`defaulting` · trigger `client` · applies to Salary Structure · confidence high

On load offer expression help and restrict payment accounts to company Bank or Cash leaves. Payment mode changes populate the returned account. In timesheet mode display and require wage component and rate, otherwise require payroll frequency. Choosing a payment mode first requires a company on the form; with an empty mode nothing is fetched.

**Conditions**

- On load offer expression help and restrict payment accounts to company Bank or Cash leaves.
- In timesheet mode display and require wage component and rate, otherwise require payroll frequency.

**Steps**

1. On load offer expression help and restrict payment accounts to company Bank or Cash leaves.
2. Payment mode changes populate the returned account.
3. In timesheet mode display and require wage component and rate, otherwise require payroll frequency.

**Refused when**

- Choosing a payment mode while no company is set is refused with a request to select a company first.

**Evidence** [salary_structure.js L4–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L4-L55) `<module>`; [salary_structure.js L182–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L182-L184) `<module>`; [salary_structure.js L243–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L243-L250) `<module>`; [accounts.js L271–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L271-L282) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-167"></a>

### H-PAY-SLIP-167 · Component selection

`defaulting` · trigger `client` · applies to Salary Structure · confidence high

With a company on load, refresh or company change use component search with lowercase earning, deduction or employer contribution and company for the respective grids. On refresh lock taxable, flexible and variable tax flags in earnings and deductions.

**Conditions**

- With a company on load, refresh or company change use component search with lowercase earning, deduction or employer contribution and company for the respective grids.
- On refresh lock taxable, flexible and variable tax flags in earnings and deductions.

**Steps**

1. With a company on load, refresh or company change use component search with lowercase earning, deduction or employer contribution and company for the respective grids.
2. On refresh lock taxable, flexible and variable tax flags in earnings and deductions.

**Porting notes**

- The browser sends lowercase component types. Database collation can change equality results.

**Evidence** [salary_structure.js L58–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L58-L82) `<module>`; [salary_structure.js L169–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L169-L180) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-168"></a>

### H-PAY-SLIP-168 · Display totals

`calculation` · trigger `client` · applies to Salary Structure · confidence high

On currency, amount, earning or deduction removal and validation recompute all earning and deduction amounts as float sums, without exclusion filters. Set net to zero unless timesheet mode equals zero. Update currency labels on currency change and refresh, hiding default amounts on refresh.

**Conditions**

- On currency, amount, earning or deduction removal and validation recompute all earning and deduction amounts as float sums, without exclusion filters.
- Set net to zero unless timesheet mode equals zero.
- Update currency labels on currency change and refresh, hiding default amounts on refresh.

**Steps**

1. On currency, amount, earning or deduction removal and validation recompute all earning and deduction amounts as float sums, without exclusion filters.
2. Set net to zero unless timesheet mode equals zero.
3. Update currency labels on currency change and refresh, hiding default amounts on refresh.

**Edge cases**

- Employer contribution rows are not part of any of these totals.
- The computed `total_earning`, `total_deduction` and `net_pay` fields are hidden in the schema.

**Formula**

ordinary net = sum of earnings − sum of deductions

**Evidence** [salary_structure.js L84–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L84-L124) `<module>`; [salary_structure.js L266–314](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L266-L314) `<module>`; [salary_structure.json L187–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L187-L209) `<module>`

---

<a id="h-pay-slip-169"></a>

### H-PAY-SLIP-169 · Submitted structure actions

`automation` · trigger `client` · applies to Salary Structure · confidence high

For submitted structures offer single or bulk assignment seeded with company and structure, new tax slab and preview. Fetch assigned employees, stop on absent response, use a sole employee directly or require a choice. Open a new window with Classic slip print output using preview mode.

**Conditions**

- For submitted structures offer single or bulk assignment seeded with company and structure, new tax slab and preview.
- Fetch assigned employees, stop on absent response, use a sole employee directly or require a choice.
- Open a new window with Classic slip print output using preview mode.

**Steps**

1. For submitted structures offer single or bulk assignment seeded with company and structure, new tax slab and preview.
2. Fetch assigned employees, stop on absent response, use a sole employee directly or require a choice.
3. Open a new window with Classic slip print output using preview mode.

**Edge cases**

- A preview started from the structure sends no posting date, unlike the preview started from an assignment.

**Evidence** [salary_structure.js L124–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L124-L167) `<module>`; [salary_structure.js L186–241](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L186-L241) `<module>`

---

<a id="h-pay-slip-170"></a>

### H-PAY-SLIP-170 · Browser date helper

`validation` · trigger `client` · applies to Salary Structure · confidence medium

The structure script defines a helper that, when a row has both `from_date` and `to_date` and the end is earlier than the start, clears `to_date` and then throws a date order error, which interrupts the caller. Equal dates or a missing date cause no action. Nothing in the structure script calls this helper, so it has no effect on the form as shipped there.

**Conditions**

- Both `from_date` and `to_date` are filled on the addressed row.

**Refused when**

- The end date is earlier than the start date: the end date is cleared and an error says the start date cannot be later than the end date.

**Open questions**

- No caller of the helper was found in the structure script; whether another script relies on this global name was not established.

**Evidence** [salary_structure.js L253–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L253-L264) `<module>`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-171"></a>

### H-PAY-SLIP-171 · Formula mode changes

`defaulting` · trigger `client` · applies to Salary Structure · confidence high

Provide expression suggestions when rendering a row. Warn once per row about text entered with formula mode off. Enabling the mode clears amount and resets that warning. Disabling clears formula.

**Conditions**

- Provide expression suggestions when rendering a row.
- Warn once per row about text entered with formula mode off.

**Steps**

1. Provide expression suggestions when rendering a row.
2. Warn once per row about text entered with formula mode off.
3. Enabling the mode clears amount and resets that warning.
4. Disabling clears formula.

**Edge cases**

- The warning is raised only for a row whose formula text is non-empty while `amount_based_on_formula` is off.
- This script treats the switch as on when it loosely equals 1.

**Evidence** [salary_structure.js L298–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L298-L302) `<module>`; [salary_structure.js L316–329](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L316-L329) `<module>`; [salary_structure.js L366–375](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L366-L375) `<module>`

---

<a id="h-pay-slip-172"></a>

### H-PAY-SLIP-172 · Copy selected master

`defaulting` · trigger `client` · applies to Salary Structure · confidence high

On nonempty component selection with a successful fetch, copy condition, formula mode, statistical and payment-day choices, both exclusions, variable tax, taxable and flexible flags. Copy formula in formula mode and amount otherwise, refreshing earnings and deductions.

**Conditions**

- On nonempty component selection with a successful fetch, copy condition, formula mode, statistical and payment-day choices, both exclusions, variable tax, taxable and flexible flags.
- Copy formula in formula mode and amount otherwise, refreshing earnings and deductions.

**Steps**

1. On nonempty component selection with a successful fetch, copy condition, formula mode, statistical and payment-day choices, both exclusions, variable tax, taxable and flexible flags.
2. Copy formula in formula mode and amount otherwise, refreshing earnings and deductions.

**Evidence** [salary_structure.js L331–364](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L331-L364) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-173"></a>

### H-PAY-SLIP-173 · Bulk shortcut

`automation` · trigger `client` · applies to Salary Structure · confidence high

On structure list load add an action opening the bulk assignment form without preselecting a structure.

**Conditions**

- On structure list load add an action opening the bulk assignment form without preselecting a structure.

**Evidence** [salary_structure_list.js L1–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure_list.js#L1-L7) `<module>`

---

<a id="h-pay-slip-174"></a>

### H-PAY-SLIP-174 · Assignment workflow

`automation` · trigger `validate, on_update_after_submit` · applies to Salary Structure Assignment · confidence high

Check dates, promotion, company and slab in order. Resolve payable account, check benefit limits, default absent cost centers, check allocations, warn about openings and calculate annual values. Submitted edits explicitly recheck cost centers.

**Conditions**

- Resolve payable account, check benefit limits, default absent cost centers, check allocations, warn about openings and calculate annual values.

**Steps**

1. Check dates, promotion, company and slab in order.
2. Resolve payable account, check benefit limits, default absent cost centers, check allocations, warn about openings and calculate annual values.
3. Submitted edits explicitly recheck cost centers.

**Edge cases**

- The stored cost field allows change after submission, and a submitted save rechecks only cost centers, so neither cost nor annual gross is recomputed after edits to opening balances or cost centers.

**Porting notes**

- Cost center checks also run after submission. Validation normally defaults absent allocations before checking them.

**Evidence** [salary_structure_assignment.py L89–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L89-L105) `SalaryStructureAssignment.validate`; [salary_structure_assignment.py L104–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L104-L105) `SalaryStructureAssignment.on_update_after_submit`; [salary_structure_assignment.json L131–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L131-L137) `<module>`; [salary_structure_assignment.json L220–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L220-L238) `<module>`

---

<a id="h-pay-slip-175"></a>

### H-PAY-SLIP-175 · Effective date uniqueness

`validation` · trigger `validate` · applies to Salary Structure Assignment · confidence high

When the effective date exists search all submitted assignments for that employee and exact date without a company, structure or self exclusion.

**Conditions**

- When the effective date exists search all submitted assignments for that employee and exact date without a company, structure or self exclusion.

**Refused when**

- An existing result raises DuplicateAssignment for an already assigned date.

**Evidence** [salary_structure_assignment.py L107–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L107-L119) `SalaryStructureAssignment.validate_dates`

**Audit** round 2 (before the re-read): faithful

---

<a id="h-pay-slip-176"></a>

### H-PAY-SLIP-176 · Service dates

`validation` · trigger `validate` · applies to Salary Structure Assignment · confidence high

For a supplied start respect known employment boundaries inclusively. The `old_employee` migration flag bypasses only the relief limit.

**Conditions**

- For a supplied start respect known employment boundaries inclusively.
- The `old_employee` migration flag bypasses only the relief limit.

**Refused when**

- An earlier start must be moved to joining or later.
- Unless migrating, a later start must be moved to relief or earlier.

**Evidence** [salary_structure_assignment.py L107–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L107-L112) `SalaryStructureAssignment.validate_dates`; [salary_structure_assignment.py L121–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L121-L134) `SalaryStructureAssignment.validate_dates`

---

<a id="h-pay-slip-177"></a>

### H-PAY-SLIP-177 · Verify promotion

`validation` · trigger `validate` · applies to Salary Structure Assignment · confidence high

Skip empty promotion links. Fetch employee and status, locking the promotion only for a new document or changed link. Even unchanged links must remain valid.

**Conditions**

- Skip empty promotion links.
- Fetch employee and status, locking the promotion only for a new document or changed link.

**Refused when**

- A missing, unsubmitted or different employee promotion requires a submitted promotion belonging to this employee.

**Evidence** [salary_structure_assignment.py L136–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L136-L159) `SalaryStructureAssignment.validate_employee_promotion`

---

<a id="h-pay-slip-178"></a>

### H-PAY-SLIP-178 · Exclusive promotion

`validation` · trigger `validate` · applies to Salary Structure Assignment · confidence high

For new links use a locking read of assignments for that promotion below cancelled status excluding this name. The general lookup returns names and statuses with optional exclusion and optional lock off by default.

**Conditions**

- For new links use a locking read of assignments for that promotion below cancelled status excluding this name.
- The general lookup returns names and statuses with optional exclusion and optional lock off by default.

**Refused when**

- A conflicting draft or submitted assignment blocks reuse and links the first conflict.

**Porting notes**

- Retain the promotion lock and current read together in one transaction.

**Evidence** [salary_structure_assignment.py L159–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L159-L170) `SalaryStructureAssignment.validate_employee_promotion`; [salary_structure_assignment.py L574–587](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L574-L587) `get_promotion_assignments`

---

<a id="h-pay-slip-179"></a>

### H-PAY-SLIP-179 · Structure company

`validation` · trigger `validate` · applies to Salary Structure Assignment · confidence high

Compare assignment company with the cached company of the chosen structure. Only equality passes.

**Conditions**

- Compare assignment company with the cached company of the chosen structure.
- Only equality passes.

**Refused when**

- A mismatch identifies the structure as belonging to a different company.

**Evidence** [salary_structure_assignment.py L172–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L172-L181) `SalaryStructureAssignment.validate_company`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-180"></a>

### H-PAY-SLIP-180 · Tax trigger

`integration` · trigger `called-by:SalaryStructureAssignment.validate_income_tax_slab` · applies to Salary Structure Assignment · confidence high

Scan cached structure deductions in order for the first variable tax row without formula and without a nonzero float amount. Return its component or no result.

**Conditions**

- Scan cached structure deductions in order for the first variable tax row without formula and without a nonzero float amount.

**Steps**

1. Scan cached structure deductions in order for the first variable tax row without formula and without a nonzero float amount.
2. Return its component or no result.

**Evidence** [salary_structure_assignment.py L608–613](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L608-L613) `get_tax_component`

---

<a id="h-pay-slip-181"></a>

### H-PAY-SLIP-181 · Assignment slab

`validation` · trigger `validate` · applies to Salary Structure Assignment · confidence high

Require a slab when the structure tax lookup returns a component. Without a slab otherwise stop checking. Any supplied slab must use assignment currency.

**Conditions**

- Require a slab when the structure tax lookup returns a component.
- Without a slab otherwise stop checking.
- Any supplied slab must use assignment currency.

**Refused when**

- A tax component without a slab raises a mandatory field error.
- A mismatched slab requires the assignment currency.

**Evidence** [salary_structure_assignment.py L183–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L183-L205) `SalaryStructureAssignment.validate_income_tax_slab`

---

<a id="h-pay-slip-182"></a>

### H-PAY-SLIP-182 · Assignment payable fallback

`defaulting` · trigger `validate` · applies to Salary Structure Assignment · confidence high

Preserve an explicit payable. Otherwise try the company default, then a non-group account named by the translated Payroll Payable label in that company and company currency. Store even a missing result.

**Conditions**

- Otherwise try the company default, then a non-group account named by the translated Payroll Payable label in that company and company currency.
- Store even a missing result.

**Steps**

1. Preserve an explicit payable.
2. Otherwise try the company default, then a non-group account named by the translated Payroll Payable label in that company and company currency.
3. Store even a missing result.

**Settings**

- Company `default_payroll_payable_account` takes precedence over the account search.

**Evidence** [salary_structure_assignment.py L207–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L207-L222) `SalaryStructureAssignment.set_payroll_payable_account`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-183"></a>

### H-PAY-SLIP-183 · Reset allocation

`defaulting` · trigger `validate, api:hrms.payroll.doctype.salary_structure_assignment.salary_structure_assignment.SalaryStructureAssignment.set_payroll_cost_centers` · applies to Salary Structure Assignment · confidence high

Clear allocations first. Prefer employee payroll cost center and fall back to department payroll cost center when a department exists. Add one row at 100 percent if found, otherwise leave empty.

**Conditions**

- Prefer employee payroll cost center and fall back to department payroll cost center when a department exists.
- Add one row at 100 percent if found, otherwise leave empty.

**Steps**

1. Clear allocations first.
2. Prefer employee payroll cost center and fall back to department payroll cost center when a department exists.
3. Add one row at 100 percent if found, otherwise leave empty.

**Evidence** [salary_structure_assignment.py L224–231](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L224-L231) `SalaryStructureAssignment.set_payroll_cost_centers`; [salary_structure_assignment.py L233–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L233-L238) `SalaryStructureAssignment.get_payroll_cost_center`; [salary_structure_assignment.py L97–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L97-L98) `SalaryStructureAssignment.validate`

---

<a id="h-pay-slip-184"></a>

### H-PAY-SLIP-184 · Allocation integrity

`validation` · trigger `validate, on_update_after_submit` · applies to Salary Structure Assignment · confidence high

Skip empty allocations. For each row verify company before adding its floating percentage. Compare the unrounded sum to exactly 100.

**Conditions**

- Skip empty allocations.
- For each row verify company before adding its floating percentage.

**Refused when**

- A foreign cost center is refused with row and company identified.
- Any sum other than 100 requires reallocation.

**Porting notes**

- Cost center checks also run after submission. Validation normally defaults absent allocations before checking them.

**Evidence** [salary_structure_assignment.py L240–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L240-L258) `SalaryStructureAssignment.validate_cost_centers`

---

<a id="h-pay-slip-185"></a>

### H-PAY-SLIP-185 · Opening applicability

`defaulting` · trigger `api:hrms.payroll.doctype.salary_structure_assignment.salary_structure_assignment.SalaryStructureAssignment.are_opening_entries_required` · applies to Salary Structure Assignment · confidence high

Return false without a tax component. Look up the first company period containing the effective date inclusively. Return false if the date is at or before that period start, true otherwise including a missing period. The tax component is the first row of the salary structure's `deductions` table that has `variable_based_on_taxable_salary` set, no `formula` and a zero `amount`.

**Conditions**

- Return false without a tax component.
- Return false if the date is at or before that period start, true otherwise including a missing period.

**Steps**

1. Return false without a tax component.
2. Look up the first company period containing the effective date inclusively.
3. Return false if the date is at or before that period start, true otherwise including a missing period.

**Porting notes**

- The payroll period lookup is cached (`redis_cache`), so a port must decide when a changed period becomes visible.

**Evidence** [salary_structure_assignment.py L542–551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L542-L551) `SalaryStructureAssignment.are_opening_entries_required`; [payroll_period.py L82–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L82-L96) `get_payroll_period`; [salary_structure_assignment.py L608–612](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L608-L612) `get_tax_component`

---

<a id="h-pay-slip-186"></a>

### H-PAY-SLIP-186 · Opening warning

`validation` · trigger `validate` · applies to Salary Structure Assignment · confidence high

During validation, the assignment looks for the first structure deduction whose integer variable-tax flag is set, formula is absent and numeric amount is zero. Without a qualifying component it skips the opening warning. It also skips it if a company payroll period contains the effective date inclusively and the date is at or before the period start. Otherwise, even without a period, the assignment advises entering taxable earnings and tax deducted to date only when both are falsy. Either populated balance suppresses the notice and validation continues.

**Conditions**

- The deduction must qualify for variable tax.
- The effective date must fall after the containing period’s start or have no containing period.
- Both opening balances must be falsy.

**Evidence** [salary_structure_assignment.py L260–276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L260-L276) `SalaryStructureAssignment.warn_about_missing_opening_entries`; [salary_structure_assignment.py L542–551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L542-L551) `SalaryStructureAssignment.are_opening_entries_required`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_structure_assignment.py L608–613](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L608-L613) `get_tax_component`; [salary_structure_assignment.py L100–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L100-L102) `SalaryStructureAssignment.validate`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-187"></a>

### H-PAY-SLIP-187 · Shared evaluation order

`calculation` · trigger `called-by:SalarySlip._set_evaluated_components` · applies to Salary Structure Assignment · confidence high

Use one shared context and cached structure, evaluating earnings first. Set `gross_pay` to the sum of default earnings excluding statistical and total-excluded rows. Evaluate deductions then employer contributions and finally invoke regional adjustment. Return all three groups to slip callers, with no separate hourly wage generation.

**Conditions**

- Return all three groups to slip callers, with no separate hourly wage generation.

**Steps**

1. Use one shared context and cached structure, evaluating earnings first.
2. Set `gross_pay` to the sum of default earnings excluding statistical and total-excluded rows.
3. Evaluate deductions then employer contributions and finally invoke regional adjustment.
4. Return all three groups to slip callers, with no separate hourly wage generation.

**Edge cases**

- The same evaluated rows also feed the offer and promotion cost break-up tables.

**Formula**

gross = sum of included nonstatistical earning defaults

**Evidence** [salary_structure_assignment.py L278–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L278-L297) `SalaryStructureAssignment.get_evaluated_components`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`; [utils.py L272–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L272-L272) `get_breakup_rows`

**Tests cited** `TestSalaryStructure.test_salary_structure_deduction_based_on_gross_pay`, `TestSalaryStructureAssignment.test_get_evaluated_components_does_not_mutate_cached_structure`, `TestSalaryStructureAssignment.test_get_evaluated_components_excludes_timesheet_wage`

---

<a id="h-pay-slip-188"></a>

### H-PAY-SLIP-188 · Timesheet configuration

`integration` · trigger `called-by:SalarySlip.get_emp_and_working_day_details` · applies to Salary Structure Assignment · confidence high

Read cached structure timesheet flag, hourly rate and wage component, falling back to an empty mapping. Return integer flag, floating rate and component name.

**Conditions**

- Read cached structure timesheet flag, hourly rate and wage component, falling back to an empty mapping.

**Steps**

1. Read cached structure timesheet flag, hourly rate and wage component, falling back to an empty mapping.
2. Return integer flag, floating rate and component name.

**Evidence** [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`

**Tests cited** `TestSalaryStructureAssignment.test_ctc_for_timesheet_structure_evaluates_base_driven_components`, `TestSalaryStructureAssignment.test_get_evaluated_components_excludes_timesheet_wage`

---

<a id="h-pay-slip-189"></a>

### H-PAY-SLIP-189 · Annual gross and company cost

`calculation` · trigger `validate, called-by:compute_compensation, called-by:_resolve_base_for_target, called-by:EmployeePromotion.get_revised_assignment, called-by:solve_base_for_ctc` · applies to Salary Structure Assignment · confidence high

Reset both values to zero if base or structure is falsy. Otherwise evaluate components and use 12 monthly, 26 fortnightly, 24 bimonthly, 52 weekly or 365 daily cycles, default 12. Annualize the full-cycle sum of earning defaults that are neither statistical nor excluded from totals for gross earnings. For cost also include defaults of excluded nonstatistical earnings and all nonstatistical employer contributions. Round each annual result at its own field precision.

**Conditions**

- Both base and structure must be truthy to compute annual values.

**Edge cases**

- The assignment field `variable` is not added separately to either figure; it counts only if a component formula uses it.
- Gross is read from the context value set before the regional adjustment, so rows the adjustment adds as employer contributions raise cost but not gross.
- The hourly timesheet wage is not generated here, so it is absent from both figures.

**Formula**

annual gross = round(gross × periods). Cost = round((gross + excluded earnings + employer contributions) × periods).

**Evidence** [salary_structure_assignment.py L317–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L317-L350) `SalaryStructureAssignment.calculate_ctc_and_gross`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`; [job_offer.py L342–346](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L342-L346) `_resolve_base_for_target`; [employee_promotion.py L91–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L91-L93) `EmployeePromotion.get_revised_assignment`; [utils.py L198–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L198-L201) `solve_base_for_ctc.ctc_at`; [salary_structure_assignment.py L283–286](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L283-L286) `SalaryStructureAssignment.get_evaluated_components`

**Tests cited** `TestSalaryStructureAssignment.test_ctc_and_annual_gross_exclude_statistical_and_include_employer`, `TestSalaryStructureAssignment.test_regional_ctc_hook_reaches_ctc_but_not_gross`, `TestSalaryStructureAssignment.test_ctc_reset_when_base_missing`, `TestSalaryStructureAssignment.test_do_not_include_in_total_earning_is_in_ctc_but_not_gross`, `TestSalaryStructureAssignment.test_ctc_for_timesheet_structure_evaluates_base_driven_components`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-190"></a>

### H-PAY-SLIP-190 · Regional cost extension

`integration` · trigger `called-by:SalaryStructureAssignment._evaluate_all_components` · applies to Salary Structure Assignment · confidence high

After resolving component abbreviations allow a region-specific cost function to adjust evaluated rows and context. Resolve by module and function name for the current region, using the last registered implementation or doing nothing without a match.

**Conditions**

- After resolving component abbreviations allow a region-specific cost function to adjust evaluated rows and context.
- Resolve by module and function name for the current region, using the last registered implementation or doing nothing without a match.

**Steps**

1. After resolving component abbreviations allow a region-specific cost function to adjust evaluated rows and context.
2. Resolve by module and function name for the current region, using the last registered implementation or doing nothing without a match.

**Settings**

- The `regional_overrides` hook selects the replacement.
- The company flag selects company country, otherwise the country flag or system country determines the region.

**Edge cases**

- No installed application in the inspected sources registers a replacement, so the step currently does nothing.

**Evidence** [salary_structure_assignment.py L380–392](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L380-L392) `SalaryStructureAssignment.apply_regional_ctc_components`; [__init__.py L18–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L18-L54) `allow_regional`

**Tests cited** `TestSalaryStructureAssignment.test_regional_ctc_hook_reaches_ctc_but_not_gross`

---

<a id="h-pay-slip-191"></a>

### H-PAY-SLIP-191 · Employer adjustment

`state` · trigger `called-by:SalaryStructureAssignment.apply_regional_ctc_components` · applies to Salary Structure Assignment · confidence high

Ignore missing masters. Locate the first evaluated employer row by component. Skip creation for floating zero, otherwise create a condition-satisfied row at detail amount precision using master flags and abbreviation. Existing rows lose formula, condition and formula mode even for zero. Round to row precision, replace both amounts, update a present abbreviation in context and return the row.

**Conditions**

- Ignore missing masters.
- Skip creation for floating zero, otherwise create a condition-satisfied row at detail amount precision using master flags and abbreviation.
- Existing rows lose formula, condition and formula mode even for zero.
- Round to row precision, replace both amounts, update a present abbreviation in context and return the row.

**Steps**

1. Ignore missing masters.
2. Locate the first evaluated employer row by component.
3. Skip creation for floating zero, otherwise create a condition-satisfied row at detail amount precision using master flags and abbreviation.
4. Existing rows lose formula, condition and formula mode even for zero.
5. Round to row precision, replace both amounts, update a present abbreviation in context and return the row.

**Edge cases**

- An existing row keeps its earlier `condition_met` value, so a row whose condition failed stays marked as failed even after it receives an amount.
- No production code in the inspected sources calls this helper; it is the extension point for regional code.

**Evidence** [salary_structure_assignment.py L394–436](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L394-L436) `SalaryStructureAssignment.upsert_employer_contribution`; [salary_structure_assignment.py L23–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L23-L37) `<module>`

**Tests cited** `TestSalaryStructureAssignment.test_regional_ctc_hook_reaches_ctc_but_not_gross`

---

<a id="h-pay-slip-192"></a>

### H-PAY-SLIP-192 · Synthetic cycle

`calculation` · trigger `called-by:SalaryStructureAssignment._evaluate_all_components` · applies to Salary Structure Assignment · confidence high

Overlay full-cycle dates on the shared employee and assignment context. Use cycle end for posting, inclusive days for both payment and working days, and zero for unpaid leave, absences and unmarked days.

**Conditions**

- Overlay full-cycle dates on the shared employee and assignment context.
- Use cycle end for posting, inclusive days for both payment and working days, and zero for unpaid leave, absences and unmarked days.

**Steps**

1. Overlay full-cycle dates on the shared employee and assignment context.
2. Use cycle end for posting, inclusive days for both payment and working days, and zero for unpaid leave, absences and unmarked days.

**Edge cases**

- Both day counts are calendar days of the cycle; holiday and attendance settings are not consulted.
- These values replace any assignment or employee field with the same name.

**Formula**

payment days = working days = end − start + 1

**Evidence** [salary_structure_assignment.py L438–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L438-L456) `SalaryStructureAssignment._get_component_eval_context`

**Tests cited** `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_seeds_posting_date`

---

<a id="h-pay-slip-193"></a>

### H-PAY-SLIP-193 · Assignment cycle boundaries

`defaulting` · trigger `called-by:SalaryStructureAssignment._get_component_eval_context` · applies to Salary Structure Assignment · confidence high

For Monthly or empty text use the calendar month of the assignment date. Bimonthly uses days one through 15 if effective by day 15, otherwise day 16 through month end. Weekly, Fortnightly and Daily start on the effective date and end respectively 6, 13 or zero days later.

**Conditions**

- For Monthly or empty text use the calendar month of the assignment date.
- Bimonthly uses days one through 15 if effective by day 15, otherwise day 16 through month end.
- Weekly, Fortnightly and Daily start on the effective date and end respectively 6, 13 or zero days later.

**Steps**

1. For Monthly or empty text use the calendar month of the assignment date.
2. Bimonthly uses days one through 15 if effective by day 15, otherwise day 16 through month end.
3. Weekly, Fortnightly and Daily start on the effective date and end respectively 6, 13 or zero days later.

**Edge cases**

- The exclusion list holds an empty string, not a null: a null frequency goes to the general date helper, which assigns no end date for it and fails.

**Evidence** [salary_structure_assignment.py L458–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L458-L474) `SalaryStructureAssignment._get_full_cycle_dates`; [payroll_entry.py L1625–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1625-L1634) `get_start_end_dates`; [payroll_entry.py L1610–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1610-L1634) `get_start_end_dates`

**Tests cited** `TestSalaryStructureAssignment.test_assignment_dated_before_any_fiscal_year`

---

<a id="h-pay-slip-194"></a>

### H-PAY-SLIP-194 · Full-cycle row

`calculation` · trigger `called-by:SalaryStructureAssignment._evaluate_all_components` · applies to Salary Structure Assignment · confidence high

Normalize condition and formula and convert fixed amount to float. A failing condition keeps the row with zero default and leaves the abbreviation unchanged. Otherwise use the evaluated formula at amount precision when enabled and supplied, else fixed amount, and write the default to the abbreviation. Return fresh rows with original numeric amount, default, condition result, expressions, precision, component, abbreviation, calculation, exclusion, tax, payment-day and benefit flags.

**Conditions**

- A failing condition keeps the row with zero default and leaves the abbreviation unchanged.
- Otherwise use the evaluated formula at amount precision when enabled and supplied, else fixed amount, and write the default to the abbreviation.
- Return fresh rows with original numeric amount, default, condition result, expressions, precision, component, abbreviation, calculation, exclusion, tax, payment-day and benefit flags.

**Steps**

1. Normalize condition and formula and convert fixed amount to float.
2. A failing condition keeps the row with zero default and leaves the abbreviation unchanged.
3. Otherwise use the evaluated formula at amount precision when enabled and supplied, else fixed amount, and write the default to the abbreviation.
4. Return fresh rows with original numeric amount, default, condition result, expressions, precision, component, abbreviation, calculation, exclusion, tax, payment-day and benefit flags.

**Edge cases**

- The fixed amount is not rounded, only formula results are.
- No payment-days proration is applied to the default amount, whatever the row flags say.
- A true condition writes even a zero default over the abbreviation.
- Each condition and formula receives a fresh copy of the helper globals.

**Formula**

default = zero for false condition, rounded expression for active formula, fixed amount otherwise

**Evidence** [salary_structure_assignment.py L476–501](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L476-L501) `SalaryStructureAssignment._evaluate_component_table`; [salary_structure_assignment.py L525–540](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L525-L540) `SalaryStructureAssignment._evaluate_component_table`; [salary_structure_assignment.py L23–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L23-L37) `<module>`

**Tests cited** `TestSalaryStructureAssignment.test_get_evaluated_components_does_not_mutate_cached_structure`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_uncovered_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_custom_field`, `TestSalaryStructureAssignment.test_get_evaluated_components_uses_declared_field_defaults`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-195"></a>

### H-PAY-SLIP-195 · Formula diagnostics

`validation` · trigger `called-by:SalaryStructureAssignment._evaluate_all_components` · applies to Salary Structure Assignment · confidence high

On expression failure stop evaluation with row context and a hint specific to the exception family.

**Conditions**

- On expression failure stop evaluation with row context and a hint specific to the exception family.

**Refused when**

- Unknown names suggest an absent field.
- Syntax errors require correcting expression syntax.
- Other exceptions identify an invalid condition or formula.

**Evidence** [salary_structure_assignment.py L502–523](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L502-L523) `SalaryStructureAssignment._evaluate_component_table`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-196"></a>

### H-PAY-SLIP-196 · Structure on date

`integration` · trigger `called-by:EmployeeBenefitClaim.preview_salary_slip_and_fetch_current_month_benefit_amount, called-by:LeaveEncashment.set_salary_structure, called-by:create_leave_encashment, called-by:OvertimeSlip` · applies to Salary Structure Assignment · confidence high

Return no value if employee or date is missing. Otherwise select one structure from submitted assignments for the employee effective by that date, newest effective date first. No match returns no value.

**Conditions**

- Return no value if employee or date is missing.
- Otherwise select one structure from submitted assignments for the employee effective by that date, newest effective date first.

**Steps**

1. Return no value if employee or date is missing.
2. Otherwise select one structure from submitted assignments for the employee effective by that date, newest effective date first.
3. No match returns no value.

**Edge cases**

- Company, structure status and structure activity are not filtered.

**Evidence** [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`; [leave_encashment.py L33–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L33-L33) `LeaveEncashment.set_salary_structure`; [leave_encashment.py L341–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L341-L341) `create_leave_encashment`; [overtime_slip.py L298–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L298-L299) `OvertimeSlip._calculate_component_based_hourly_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-198"></a>

### H-PAY-SLIP-198 · Assignment link filters

`defaulting` · trigger `client` · applies to Salary Structure Assignment · confidence high

Filter employees by company and structures by company, submitted state and active Yes. Slabs must be submitted, enabled and match company and currency. Limit payable accounts to company liability leaves in assignment or company currency and cost centers to company leaves. The employee picker uses the framework query `erpnext.controllers.queries.employee_query` with the company filter.

**Conditions**

- Slabs must be submitted, enabled and match company and currency.

**Steps**

1. Filter employees by company and structures by company, submitted state and active Yes.
2. Slabs must be submitted, enabled and match company and currency.
3. Limit payable accounts to company liability leaves in assignment or company currency and cost centers to company leaves.

**Evidence** [salary_structure_assignment.js L9–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L9-L57) `<module>`

---

<a id="h-pay-slip-199"></a>

### H-PAY-SLIP-199 · Submitted actions

`automation` · trigger `client` · applies to Salary Structure Assignment · confidence high

Only submitted assignments offer new Payroll Entry, cost breakdown and Classic slip preview. Send employee, company and assignment to the report. For preview send structure, employee and effective date as posting date with print and preview enabled and open a new window. The Payroll Entry action opens a blank new Payroll Entry and copies no value from the assignment.

**Conditions**

- Only submitted assignments offer new Payroll Entry, cost breakdown and Classic slip preview.
- For preview send structure, employee and effective date as posting date with print and preview enabled and open a new window.

**Steps**

1. Only submitted assignments offer new Payroll Entry, cost breakdown and Classic slip preview.
2. Send employee, company and assignment to the report.
3. For preview send structure, employee and effective date as posting date with print and preview enabled and open a new window.

**Refused when**

- A falsy cost blocks the report and focuses the missing cost.

**Evidence** [salary_structure_assignment.js L59–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L59-L100) `<module>`; [salary_structure_assignment.js L139–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L139-L155) `<module>`

---

<a id="h-pay-slip-200"></a>

### H-PAY-SLIP-200 · Employee and account defaults

`defaulting` · trigger `client` · applies to Salary Structure Assignment · confidence high

When employee is selected request server cost defaults only for an existing empty allocation array. Clearing employee clears allocations. A nonempty company change replaces the payable account with its default.

**Conditions**

- When employee is selected request server cost defaults only for an existing empty allocation array.
- A nonempty company change replaces the payable account with its default.

**Steps**

1. When employee is selected request server cost defaults only for an existing empty allocation array.
2. Clearing employee clears allocations.
3. A nonempty company change replaces the payable account with its default.

**Settings**

- Company `default_payroll_payable_account` is copied on company selection.

**Evidence** [salary_structure_assignment.js L102–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L102-L122) `<module>`; [salary_structure_assignment.js L157–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L157-L167) `<module>`

---

<a id="h-pay-slip-201"></a>

### H-PAY-SLIP-201 · Assignment benefit cap

`calculation` · trigger `client` · applies to Salary Structure Assignment · confidence high

Selecting a structure clears benefits on successful retrieval and copies each component and amount. Then and on benefit amount edits overwrite the maximum with the sum of floating amounts, counting missing values as zero.

**Conditions**

- Selecting a structure clears benefits on successful retrieval and copies each component and amount.
- Then and on benefit amount edits overwrite the maximum with the sum of floating amounts, counting missing values as zero.

**Steps**

1. Selecting a structure clears benefits on successful retrieval and copies each component and amount.
2. Then and on benefit amount edits overwrite the maximum with the sum of floating amounts, counting missing values as zero.

**Edge cases**

- Removing a benefit row, or clearing the salary structure, does not recalculate the maximum or clear the copied benefits, because no handler exists for those events.

**Formula**

maximum = sum of benefit amounts

**Evidence** [salary_structure_assignment.js L124–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L124-L137) `<module>`; [salary_structure_assignment.js L188–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L188-L202) `<module>`

---

<a id="h-pay-slip-202"></a>

### H-PAY-SLIP-202 · Opening section

`defaulting` · trigger `client` · applies to Salary Structure Assignment · confidence high

Refresh, employee selection and nonempty date changes request opening applicability only with employee, structure and start present. Show the section for a positive response, hide it otherwise and leave visibility unchanged if prerequisites are missing.

**Conditions**

- Refresh, employee selection and nonempty date changes request opening applicability only with employee, structure and start present.
- Show the section for a positive response, hide it otherwise and leave visibility unchanged if prerequisites are missing.

**Steps**

1. Refresh, employee selection and nonempty date changes request opening applicability only with employee, structure and start present.
2. Show the section for a positive response, hide it otherwise and leave visibility unchanged if prerequisites are missing.

**Edge cases**

- Changing only the salary structure does not rerun the check.

**Evidence** [salary_structure_assignment.js L59–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L59-L61) `<module>`; [salary_structure_assignment.js L102–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L102-L106) `<module>`; [salary_structure_assignment.js L169–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L169-L185) `<module>`

---

<a id="h-pay-slip-203"></a>

### H-PAY-SLIP-203 · Promotion cache

`automation` · trigger `client` · applies to Salary Structure Assignment · confidence high

After save, submission or cancellation evict a linked promotion from browser memory for reloading on next access. Skip unlinked assignments.

**Conditions**

- After save, submission or cancellation evict a linked promotion from browser memory for reloading on next access.
- Skip unlinked assignments.

**Steps**

1. After save, submission or cancellation evict a linked promotion from browser memory for reloading on next access.
2. Skip unlinked assignments.

**Evidence** [salary_structure_assignment.js L4–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L4-L7) `<module>`; [salary_structure_assignment.js L204–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L204-L209) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-204"></a>

### H-PAY-SLIP-204 · Cost report admission

`permission` · trigger `report:Employee CTC Break-up` · applies to Salary Structure Assignment · confidence high

The linked report requires company, employee and assignment in the browser. Default company from the user, employee from the current employee and assignment to latest submitted for that employee unless already set during retrieval. The server requires employee and assignment read access and limits users outside System Manager, HR Manager and HR User to their own employee record. Changing the employee filter first clears the assignment filter.

**Conditions**

- The linked report requires company, employee and assignment in the browser.
- Default company from the user, employee from the current employee and assignment to latest submitted for that employee unless already set during retrieval.
- The server requires employee and assignment read access and limits users outside System Manager, HR Manager and HR User to their own employee record.

**Refused when**

- Missing employee or assignment requires the first missing filter.
- Unprivileged access to another employee is refused.
- Employee read denial blocks reporting.
- Assignment read denial blocks reporting.

**Evidence** [salary_structure_assignment.js L76–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L76-L91) `<module>`; [employee_ctc_break_up.js L4–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.js#L4-L75) `<module>`; [employee_ctc_break_up.py L324–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L324-L371) `execute`

---

<a id="h-pay-slip-205"></a>

### H-PAY-SLIP-205 · Report annualization

`report` · trigger `report:Employee CTC Break-up` · applies to Salary Structure Assignment · confidence high

The linked report uses assignment cost and preview slip amounts, with condition-passing nonstatistical employer defaults. Multiply cycle values by 12 monthly, 24 fortnightly, 6 bimonthly, 52 weekly or 365 daily. Round component annual values and percentage of assignment cost separately to 2 places. Sum displayed components by category, then show preview net and gross annualized without that rounding step.

**Conditions**

- The linked report uses assignment cost and preview slip amounts, with condition-passing nonstatistical employer defaults.
- Sum displayed components by category, then show preview net and gross annualized without that rounding step.

**Refused when**

- Falsy assignment cost requires entering cost first.

**Edge cases**

- The report multiplies `Fortnightly` by 24 and `Bimonthly` by 6, which differs from the factors the assignment uses for its own annual figures ([H-PAY-SLIP-123](/kb/rules/h-pay-slip-2/#h-pay-slip-123)).
- A preview frequency outside the five named values, including an empty one, has no multiplier and the calculation fails.
- Component formula text is looked up among all rows of the structure by component name, without restricting the lookup to the table the slip row came from.
- Components marked as tax are grouped under tax whichever table they came from.

**Formula**

percentage = round(annual × 100 ÷ cost, 2)

**Evidence** [salary_structure_assignment.js L76–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L76-L91) `<module>`; [employee_ctc_break_up.py L14–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L14-L64) `SalaryBreakupReport.__init__`; [employee_ctc_break_up.py L85–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L85-L172) `SalaryBreakupReport.set_salary_component_details`; [employee_ctc_break_up.py L174–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L174-L230) `SalaryBreakupReport.set_totals_row_for_component_types`

---

<a id="h-pay-slip-206"></a>

### H-PAY-SLIP-206 · Withholding workflow

`defaulting` · trigger `validate` · applies to Salary Withholding · confidence high

If withholding frequency is missing, validation checks employee read access and finds the latest submitted assignment for this employee effective on or before withholding start. It takes the frequency from that assignment’s structure. A supplied frequency bypasses this lookup. Validation then checks the cycle limit, rebuilds the end and cycles, rejects overlap with other noncancelled records for that employee including shared endpoints, and finally sets status.

**Conditions**

- Only missing frequency requires the permission and assignment checks.
- The integer cycle count may not exceed 366.
- The overlap check excludes this record.

**Steps**

1. Resolve an absent frequency as of the withholding start.
2. Calculate the overall end and replace the cycle table.
3. Check for conflicts before assigning status.

**Refused when**

- Missing employee access blocks lookup.
- No matching structure requires an assignment by the specified date.
- An integer count above 366 requires reducing the number of cycles.
- Overlapping records require resolving the first linked conflict.
- An unsupported or empty resolved frequency supplies no interval arguments and prevents end-date calculation.

**Evidence** [salary_withholding.py L15–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L15-L21) `SalaryWithholding.validate`; [salary_withholding.py L112–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L112-L134) `get_payroll_frequency`; [salary_withholding.py L23–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L23-L44) `SalaryWithholding.validate_duplicate_record`; [salary_withholding.py L62–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L62-L89) `SalaryWithholding.set_withholding_cycles_and_to_date`; [salary_withholding.py L91–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L91-L95) `SalaryWithholding.get_to_date`; [salary_withholding.py L97–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L97-L106) `SalaryWithholding.get_frequency_kwargs`

**Tests cited** `TestSalaryWithholding.test_set_withholding_cycles_and_to_date`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-207"></a>

### H-PAY-SLIP-207 · Inclusive conflict

`validation` · trigger `validate` · applies to Salary Withholding · confidence high

Check any other noncancelled withholding for the same employee ending on or after this start and beginning on or before this end. Drafts also block.

**Conditions**

- Check any other noncancelled withholding for the same employee ending on or after this start and beginning on or before this end.

**Refused when**

- Overlapping records require resolving the first linked conflict.

**Evidence** [salary_withholding.py L23–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L23-L44) `SalaryWithholding.validate_duplicate_record`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-208"></a>

### H-PAY-SLIP-208 · Withholding status

`state` · trigger `validate, on_discard, called-by:_update_salary_withholdings` · applies to Salary Withholding · confidence medium

Draft and cancelled document states give status Draft and Cancelled. A submitted withholding is Released if every cycle is released, including when there are no cycles, and Withheld otherwise. Validation only assigns the value in memory; after a bank entry changes cycles the database setter sets the field on the document and also writes it immediately with a new modified stamp. Discard sets and persists Cancelled in the same way, while cancelling a submitted record has no handler and leaves the stored status unchanged.

**Conditions**

- The update flag is set only by the cycle release routine.

**Steps**

1. Derive the status from the document state and the cycle release flags.
2. Assign it, or persist it through the database setter when updating.
3. On discard persist Cancelled.

**Edge cases**

- All cycles satisfy the release test when the table is empty.
- The controller defines no cancel handler and validation is what computes status, so a cancelled record can still read Withheld or Released.

**Open questions**

- Whether a framework layer outside this controller rewrites the status field on cancel was not traced.

**Evidence** [salary_withholding.py L46–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L46-L60) `SalaryWithholding.set_status`; [salary_withholding.py L108–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L108-L109) `SalaryWithholding.on_discard`; [document.py L1874–1910](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1874-L1910) `Document.db_set`; [salary_withholding.py L15–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L15-L21) `SalaryWithholding.validate`

**Tests cited** `TestSalaryWithholding.test_salary_withholding`, `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_status_on_discard`

**Audit** round 2 (before the re-read): inaccurate

---

<a id="h-pay-slip-209"></a>

### H-PAY-SLIP-209 · Withholding end

`calculation` · trigger `called-by:SalaryWithholding.set_withholding_cycles_and_to_date` · applies to Salary Withholding · confidence medium

When rebuilding withholding cycles, first reject an integer count above 366. For the end date, convert the requested count to an integer and use one if that result is falsy. Advance the start by one month per Monthly cycle, two months per Bimonthly cycle, 14 days per Fortnightly, 7 per Weekly or one per Daily. Subtract one day to obtain the inclusive end.

**Conditions**

- A supported frequency is required and the integer count cannot exceed 366.

**Refused when**

- An integer count above 366 requires reducing the number of cycles.
- An unsupported or empty resolved frequency supplies no interval arguments and prevents end-date calculation.

**Edge cases**

- A negative cycle count is not refused by this method and puts the end before the start, so no cycle rows are built.
- The end is computed from the start in one step while rows advance one interval at a time, so a month-end start can produce more rows than requested, with the last row ending after the overall end.

**Open questions**

- The month-end drift follows from calendar month addition in the date library and was not executed.

**Formula**

end = start + combined frequency interval − one day

**Evidence** [salary_withholding.py L91–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L91-L95) `SalaryWithholding.get_to_date`; [salary_withholding.py L97–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L97-L106) `SalaryWithholding.get_frequency_kwargs`; [salary_withholding.py L63–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L63-L72) `SalaryWithholding.set_withholding_cycles_and_to_date`; [salary_withholding.py L74–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L74-L89) `SalaryWithholding.set_withholding_cycles_and_to_date`

**Tests cited** `TestSalaryWithholding.test_set_withholding_cycles_and_to_date`

---

<a id="h-pay-slip-210"></a>

### H-PAY-SLIP-210 · Rebuild withholding schedule

`automation` · trigger `api:hrms.payroll.doctype.salary_withholding.salary_withholding.SalaryWithholding.set_withholding_cycles_and_to_date` · applies to Salary Withholding · confidence high

After the count check of [H-PAY-SLIP-209](/kb/rules/h-pay-slip-2/#h-pay-slip-209) the withholding sets `to_date` and empties the `cycles` table. Both the cycle start and the cycle end cursor begin at `from_date`. While the cycle end cursor is earlier than `to_date`, the next cycle end is the cycle start plus one frequency step (one month for Monthly, two months for Bimonthly, 14 days for Fortnightly, 7 days for Weekly, 1 day for Daily) minus one day. An unreleased row (`is_salary_released` 0) with those inclusive dates is appended and the next cycle starts the following day. Cycle ends are not clipped to `to_date`.

**Conditions**

- After the count check set the overall end and clear cycles.
- Initialize both cursors at start.
- While the end cursor precedes the overall end, compute one interval from the start cursor less one day, append an unreleased inclusive cycle and move start to the next day.

**Refused when**

- An integer count above 366 requires reducing the number of cycles.

**Edge cases**

- A one-day interval fails the initial strict comparison, leaving the cycle table empty.

**Porting notes**

- A Bimonthly step here is two months.

**Formula**

cycle_to = cycle_from + one frequency step - 1 day

**Evidence** [salary_withholding.py L62–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L62-L89) `SalaryWithholding.set_withholding_cycles_and_to_date`; [salary_withholding.py L97–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L97-L106) `SalaryWithholding.get_frequency_kwargs`

**Tests cited** `TestSalaryWithholding.test_set_withholding_cycles_and_to_date`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-211"></a>

### H-PAY-SLIP-211 · Withholding frequency

`permission` · trigger `api:hrms.payroll.doctype.salary_withholding.salary_withholding.get_payroll_frequency` · applies to Salary Withholding · confidence high

Check employee read permission. Get the newest submitted employee assignment effective on or before the supplied posting date and return its structure frequency.

**Conditions**

- Get the newest submitted employee assignment effective on or before the supplied posting date and return its structure frequency.

**Refused when**

- Missing employee access blocks lookup.
- No matching structure requires an assignment by the specified date.

**Evidence** [salary_withholding.py L112–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L112-L134) `get_payroll_frequency`

---

<a id="h-pay-slip-212"></a>

### H-PAY-SLIP-212 · Link release payment

`state` · trigger `called-by:PayrollEntry.make_bank_entry` · applies to Salary Withholding, Salary Withholding Cycle · confidence high

When the payroll entry asks to pay withheld salaries and the total after subtracting loan repayments is positive, the payment helper builds a Cash Entry for a cash payment account and a Bank Entry otherwise. The draft voucher is saved, not submitted, and its name is then written in bulk to every withholding cycle named by the selected salary detail rows. Cycle release flags are not touched at this stage.

**Conditions**

- Withheld salaries were requested.
- The total after loan repayments is greater than zero.

**Steps**

1. Subtract loan repayments from the salary total.
2. Create and save the draft payment voucher.
3. Write its name to the journal link of the named cycles.

**Edge cases**

- Cycles are linked from all selected rows, even for an employee whose net payment produces no separate debit line.
- Release happens later, when the linked voucher is submitted.

**Evidence** [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [payroll_entry.py L1094–1108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1094-L1108) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1250–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1250-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L799–815](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L799-L815) `PayrollEntry.make_journal_entry`; [payroll_entry.py L1196–1205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1196-L1205) `PayrollEntry.set_accounting_entries_for_bank_entry`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-213"></a>

### H-PAY-SLIP-213 · Release event selection

`automation` · trigger `on_submit, on_cancel` · applies to Journal Entry, Salary Withholding · confidence high

On Journal Entry submission or cancellation join submitted cycles linked to that entry with parent withholdings for employee and parent identifiers. Stop if empty. Update payroll first then withholding records, passing cancellation only for `on_cancel`.

**Conditions**

- On Journal Entry submission or cancellation join submitted cycles linked to that entry with parent withholdings for employee and parent identifiers.
- Stop if empty.
- Update payroll first then withholding records, passing cancellation only for `on_cancel`.

**Steps**

1. On Journal Entry submission or cancellation join submitted cycles linked to that entry with parent withholdings for employee and parent identifiers.
2. Stop if empty.
3. Update payroll first then withholding records, passing cancellation only for `on_cancel`.

**Evidence** [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`

---

<a id="h-pay-slip-214"></a>

### H-PAY-SLIP-214 · Propagate release

`state` · trigger `called-by:update_salary_withholding_payment_status` · applies to Salary Withholding · confidence high

Set slips matching cycle identifiers to Submitted on release or Withheld on cancellation. Clear `is_salary_withheld` on payroll employee rows for those employees or set it on cancellation. The latter update is unrestricted by payroll run and neither update checks document status.

**Conditions**

- Set slips matching cycle identifiers to Submitted on release or Withheld on cancellation.
- Clear `is_salary_withheld` on payroll employee rows for those employees or set it on cancellation.

**Steps**

1. Set slips matching cycle identifiers to Submitted on release or Withheld on cancellation.
2. Clear `is_salary_withheld` on payroll employee rows for those employees or set it on cancellation.
3. The latter update is unrestricted by payroll run and neither update checks document status.

**Edge cases**

- These are direct bulk writes: no document hooks run and no modified stamp changes.
- A matching slip that is still a draft or already cancelled also receives the new status.

**Evidence** [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-215"></a>

### H-PAY-SLIP-215 · Persist cycle release

`state` · trigger `called-by:update_salary_withholding_payment_status` · applies to Salary Withholding · confidence high

Reload the parent for each result and write the matching cycle’s release flag, true for submission and false for cancellation. Cancellation also clears the journal link. Stop searching after the match and persist recomputed parent status.

**Conditions**

- Reload the parent for each result and write the matching cycle’s release flag, true for submission and false for cancellation.
- Stop searching after the match and persist recomputed parent status.

**Steps**

1. Reload the parent for each result and write the matching cycle’s release flag, true for submission and false for cancellation.
2. Cancellation also clears the journal link.
3. Stop searching after the match and persist recomputed parent status.

**Evidence** [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`

---

<a id="h-pay-slip-216"></a>

### H-PAY-SLIP-216 · Withholding defaults

`defaulting` · trigger `client` · applies to Salary Withholding · confidence high

Selecting an employee requests frequency at the posting date and applies a returned value. Changing the start requests schedule regeneration and refreshes end and cycles. Warn when start or frequency is missing but still call the server.

**Conditions**

- Warn when start or frequency is missing but still call the server.

**Steps**

1. Selecting an employee requests frequency at the posting date and applies a returned value.
2. Changing the start requests schedule regeneration and refreshes end and cycles.
3. Warn when start or frequency is missing but still call the server.

**Edge cases**

- The warning does not return early.
- Changing `payroll_frequency` or `number_of_withholding_cycles` does not regenerate the schedule in the browser; only selecting the start date does.

**Evidence** [salary_withholding.js L4–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.js#L4-L34) `<module>`; [salary_withholding.json L74–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L74-L80) `<module>`

---

<a id="h-pay-slip-217"></a>

### H-PAY-SLIP-217 · Employee sequence

`naming` · trigger `autoname` · applies to Salary Slip · confidence high

Unless a Salary Slip Property Setter for autoname exists, allocate a name under the Sal Slip prefix and employee separated by slashes with a five-digit series. With an override leave naming to the framework.

**Conditions**

- Unless a Salary Slip Property Setter for autoname exists, allocate a name under the Sal Slip prefix and employee separated by slashes with a five-digit series.
- With an override leave naming to the framework.

**Evidence** [salary_slip.py L84–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L84-L85) `SalarySlip.default_series`; [salary_slip.py L87–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L87-L89) `SalarySlip.autoname`; [salary_slip.py L92–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L92-L99) `SalarySlip.has_custom_naming_series`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-218"></a>

### H-PAY-SLIP-218 · Actual service interval

`defaulting` · trigger `validate` · applies to Salary Slip · confidence high

Read joining and relief dates through employee cache. Replace start with joining only when after start and no later than end. Replace end with relief only when at least start and before end. Otherwise retain the respective slip date.

**Conditions**

- Replace start with joining only when after start and no later than end.
- Replace end with relief only when at least start and before end.
- Otherwise retain the respective slip date.

**Steps**

1. Read joining and relief dates through employee cache.
2. Replace start with joining only when after start and no later than end.
3. Replace end with relief only when at least start and before end.
4. Otherwise retain the respective slip date.

**Evidence** [salary_slip.py L102–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L102-L107) `SalarySlip.joining_date`; [salary_slip.py L110–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L110-L115) `SalarySlip.relieving_date`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`

**Tests cited** `TestSalarySlip.test_payment_days_for_mid_joinee_including_holidays`, `TestSalarySlip.test_lwp_calculation_based_on_relieving_date`

---

<a id="h-pay-slip-219"></a>

### H-PAY-SLIP-219 · Period attachment

`defaulting` · trigger `validate` · applies to Salary Slip · confidence high

Take the first company payroll period whose start is at or before slip start and end at or after slip end. Populate `current_payroll_period` only when found and currently empty, preserving an existing value.

**Conditions**

- Take the first company payroll period whose start is at or before slip start and end at or after slip end.
- Populate `current_payroll_period` only when found and currently empty, preserving an existing value.

**Steps**

1. Take the first company payroll period whose start is at or before slip start and end at or after slip end.
2. Populate `current_payroll_period` only when found and currently empty, preserving an existing value.

**Porting notes**

- The period lookup is cached with a Redis cache decorator and requests no ordering, so with overlapping periods the chosen one is not defined.

**Evidence** [salary_slip.py L118–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L118-L119) `SalarySlip.payroll_period`; [salary_slip.py L171–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L171-L172) `SalarySlip.validate`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [payroll_period.py L82–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L82-L83) `get_payroll_period`

---

<a id="h-pay-slip-220"></a>

### H-PAY-SLIP-220 · Slip validation order

`automation` · trigger `validate` · applies to Salary Slip · confidence high

Validation resolves withholding and status, rejects inactive employees, checks dates and checks duplicates before deriving dates for a truthy frequency and missing end. With both earnings and deductions empty it requests employee and day details, otherwise it recalculates days passing existing unpaid leave. It resolves the assignment and calculates net pay, year and month totals and component totals in order. It always clears leave details at this stage and repopulates them as of slip end only if Payroll Settings enables leave balances. It then warns about excess timesheet hours and fills an empty current period link if a containing period exists.

**Conditions**

- Employee detail loading requires an employee and both pay tables empty.
- Leave repopulation requires the display setting.
- The hours warning requires timesheet mode, a truthy limit and hours above its integer value.
- A missing period or an existing link prevents period assignment.

**Steps**

1. Check withholding and status before eligibility, dates and duplicates.
2. Resolve dates when applicable and load or recalculate the day counts.
3. Resolve the assignment and compute net, annual, monthly and component figures.
4. Rebuild leave details before checking the hours limit and payroll period link.

**Settings**

- Payroll Settings `max_working_hours_against_timesheet` controls this alert.
- Payroll Settings `show_leave_balances_in_salary_slip` controls repopulation only.

**Refused when**

- Inactive employees cannot receive a slip.

**Edge cases**

- Dates are derived from the frequency only when the slip has no end date.
- If either pay table already has rows, the salary structure is not reloaded.
- The whole sequence, including recalculation of pay, runs again on submission.

**Porting notes**

- The withholding lookup runs before dates are derived from the frequency.

**Evidence** [salary_slip.py L135–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L157) `SalarySlip.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [salary_slip.py L358–365](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L358-L365) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L2522–2541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2541) `SalarySlip.add_leave_balances`; [salary_slip.py L159–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L159-L172) `SalarySlip.validate`; [document.py L1755–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1755-L1757) `Document.run_before_save_methods`

**Tests cited** `TestSalarySlip.test_employee_status_inactive`, `TestSalarySlip.test_year_to_date_computation`, `TestSalarySlip.test_component_wise_year_to_date_computation`, `TestSalarySlip.test_leave_details`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-221"></a>

### H-PAY-SLIP-221 · Timesheet ceiling alert

`validation` · trigger `validate` · applies to Salary Slip · confidence high

For a timesheet slip with a truthy configured limit, warn if hours strictly exceed its integer value. Equality passes and the warning permits saving.

**Conditions**

- For a timesheet slip with a truthy configured limit, warn if hours strictly exceed its integer value.

**Settings**

- Payroll Settings `max_working_hours_against_timesheet` controls this alert.

**Evidence** [salary_slip.py L159–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L159-L169) `SalarySlip.validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-222"></a>

### H-PAY-SLIP-222 · Match a withholding cycle

`defaulting` · trigger `validate` · applies to Salary Slip · confidence high

On validation the slip looks for a submitted Salary Withholding Cycle whose `from_date` and `to_date` equal the slip’s start and end dates exactly and whose `is_salary_released` flag is not 1, joined to its parent Salary Withholding and filtered by the employee when one is given. From the first match it sets both `salary_withholding` and `salary_withholding_cycle`. With no match it clears `salary_withholding` only and leaves the cycle field as it was.

**Conditions**

- Join submitted cycles to parents by name and require exact start and end and release flag different from one.
- Filter by employee when supplied.
- Set both links from the first match.
- With no match clear the parent only, leaving the cycle field untouched.

**Edge cases**

- The lookup uses the dates the slip has before any derivation from the payroll frequency, so a slip with a blank end date matches nothing.
- Without an employee the employee filter is omitted.
- No ordering is requested among several matches.

**Evidence** [salary_slip.py L174–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L174-L180) `SalarySlip.check_salary_withholding`; [payroll_entry.py L1956–1986](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1956-L1986) `get_salary_withholdings`; [salary_slip.py L135–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L143) `SalarySlip.validate`

**Tests cited** `TestSalaryWithholding.test_salary_withholding`

---

<a id="h-pay-slip-223"></a>

### H-PAY-SLIP-223 · Status precedence

`state` · trigger `validate; called-by:SalarySlip.set_status (on_submit, on_cancel)` · applies to Salary Slip · confidence high

The slip status is derived in this order. A cancelled document (`docstatus` 2) is Cancelled. Otherwise a slip linked to a salary withholding (`salary_withholding`) is Withheld, whether it is draft or submitted. Otherwise `docstatus` 0 gives Draft and `docstatus` 1 gives Submitted.

**Evidence** [salary_slip.py L290–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L290-L299) `SalarySlip.get_status`; [salary_slip.py L2364–2368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2364-L2368) `SalarySlip.set_status`; [salary_slip.py L136–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L136-L137) `SalarySlip.validate`

**Tests cited** `TestSalaryWithholding.test_salary_withholding`

---

<a id="h-pay-slip-224"></a>

### H-PAY-SLIP-224 · Employment and period validity

`validation` · trigger `validate; called-by:SalarySlip.get_emp_and_working_day_details` · applies to Salary Slip · confidence high

Validation checks date order only when both endpoints are supplied and permits equality. A joining date is mandatory. Before deriving dates from frequency, the slip rejects an end before joining and, when relief is known, a start after relief. In those employment comparisons an absent endpoint resolves to today, even though the ordering check skipped it.

**Conditions**

- Ordering requires both dates.
- Employment checks require joining, and the upper bound applies only for a known relieving date.

**Refused when**

- An end before the start requires correcting the interval.
- Missing joining date requires employee setup.
- Joining after the slip end prevents payment.
- Relief before the slip start prevents payment.

**Edge cases**

- A joining date equal to the slip end and a relieving date equal to the slip start are accepted.
- Employee detail loading runs the same checks after deriving dates from the payroll frequency.

**Evidence** [salary_slip.py L301–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L301-L313) `SalarySlip.validate_dates`; [document.py L2272–2293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2293) `Document.validate_from_to_dates`; [salary_slip.py L139–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L139-L143) `SalarySlip.validate`; [data.py L340–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L342) `date_diff`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [salary_slip.py L367–370](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L367-L370) `SalarySlip.get_emp_and_working_day_details`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-225"></a>

### H-PAY-SLIP-225 · Duplicate regular slip

`validation` · trigger `validate` · applies to Salary Slip · confidence high

Outside timesheet mode check other noncancelled slips for exact period and employee. If this slip has a payroll entry, restrict conflicts to that entry. Otherwise any matching entry conflicts.

**Conditions**

- Outside timesheet mode check other noncancelled slips for exact period and employee.
- If this slip has a payroll entry, restrict conflicts to that entry.
- Otherwise any matching entry conflicts.

**Refused when**

- A match reports a slip already exists for the period.

**Edge cases**

- Drafts count as conflicts; only cancelled slips are ignored.
- Because a slip from a payroll entry is compared only with slips of that entry, two slips for one employee and period can exist under different entries or one entry and no entry.
- The check runs before employee detail loading can turn on timesheet mode, so it uses the flag the slip already carries.

**Porting notes**

- There is no lock around the existence test.

**Evidence** [salary_slip.py L318–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L318-L341) `SalarySlip.check_existing`; [salary_slip.py L139–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L139-L147) `SalarySlip.validate`

---

<a id="h-pay-slip-226"></a>

### H-PAY-SLIP-226 · Duplicate timesheet

`validation` · trigger `validate` · applies to Salary Slip · confidence high

In timesheet mode the slip does not test for another slip of the same period. It refuses only when a Timesheet listed on it has the status Payrolled. No code in the pinned sources produces that status: the Timesheet status options do not include it and the HR override sets Payslip or Completed once a slip is linked. In practice this guard therefore does not fire.

**Conditions**

- In timesheet mode inspect each referenced Timesheet status instead of testing the period.
- Only Payrolled triggers this guard.

**Refused when**

- A Payrolled timesheet is identified as already paid.

**Edge cases**

- A timesheet already linked to a submitted slip is not refused by this check.

**Evidence** [salary_slip.py L342–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L342-L349) `SalarySlip.check_existing`; [salary_slip.py L318–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L318-L320) `SalarySlip.check_existing`; [timesheet.json L89–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L89-L96) `<module>`; [employee_timesheet.py L9–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_timesheet.py#L9-L24) `EmployeeTimesheet.set_status`

**Audit** round 2 (before the re-read): faithful

---

<a id="h-pay-slip-227"></a>

### H-PAY-SLIP-227 · Derive slip dates

`defaulting` · trigger `called-by:SalarySlip.validate, SalarySlip.get_emp_and_working_day_details, SalarySlip.process_salary_structure` · applies to Salary Slip · confidence high

Validation, employee detail loading and structure processing request dates only for a truthy frequency. A supplied end leaves both dates untouched. Otherwise the helper uses start or posting date and replaces both dates. For Monthly or Bimonthly it advances fiscal-year start by the input month minus the fiscal start month, adding 12 to a negative offset, and uses the calendar month end. For Bimonthly through day 15 it ends on day 15, otherwise it starts on day 16. Weekly and Fortnightly add 6 and 13 days respectively, and Daily keeps the same date. Only the underlying date helper accepts an empty string as monthly.

**Conditions**

- Slip callers require a frequency and the date setter requires a missing end.
- The employee detail path also requires an employee.
- Month-based calculations require a fiscal year start.

**Refused when**

- Missing fiscal year start prevents deriving month details.

**Edge cases**

- The fiscal year is looked up from the input date without passing the slip company.
- For Monthly the entered start date is replaced by the month start even when it was mid-month.

**Evidence** [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [payroll_entry.py L1605–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1634) `get_start_end_dates`; [payroll_entry.py L1662–1687](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1662-L1687) `get_month_details`; [salary_slip.py L142–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L142-L143) `SalarySlip.validate`; [salary_slip.py L360–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L368) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L2370–2373](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2373) `SalarySlip.process_salary_structure`

**Tests cited** `TestSalarySlip.test_payroll_frequency`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="h-pay-slip-228"></a>

### H-PAY-SLIP-228 · Reload employee pay

`automation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.SalarySlip.get_emp_and_working_day_details` · applies to Salary Slip · confidence high

With an employee clear earnings, deductions, employer contributions and the loans table if present. Resolve dates for a supplied frequency, validate dates, compute days and look for a structure. On success load timesheet mode from assignment, fetching sheets and wages only in that mode, then map the structure. Request loan accrual and demand after the structure branch even if no match.

**Conditions**

- With an employee clear earnings, deductions, employer contributions and the loans table if present.
- Resolve dates for a supplied frequency, validate dates, compute days and look for a structure.
- On success load timesheet mode from assignment, fetching sheets and wages only in that mode, then map the structure.
- Request loan accrual and demand after the structure branch even if no match.

**Steps**

1. With an employee clear earnings, deductions, employer contributions and the loans table if present.
2. Resolve dates for a supplied frequency, validate dates, compute days and look for a structure.
3. On success load timesheet mode from assignment, fetching sheets and wages only in that mode, then map the structure.
4. Request loan accrual and demand after the structure branch even if no match.

**Evidence** [salary_slip.py L357–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L357-L387) `SalarySlip.get_emp_and_working_day_details`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`, `TestSalarySlipEmployerContributions.test_employer_contributions_reset_on_reload`, `TestSalarySlip.test_payment_days_in_salary_slip_based_on_timesheet`

---

<a id="h-pay-slip-229"></a>

### H-PAY-SLIP-229 · Populate timesheets

`integration` · trigger `called-by:SalarySlip.get_emp_and_working_day_details` · applies to Salary Slip · confidence high

When employee detail loading finds a structure and the assignment enables timesheet pay, it rebuilds the sheet list before calculating wages. Clear the table. For this employee include sheets starting within the inclusive slip range in Submitted, Billed or Partially Billed status. Append their identifiers and total hours without clipping by end date.

**Conditions**

- Employee, matching structure and timesheet mode are required on this path.

**Edge cases**

- Timesheets are not filtered by company.
- Timesheets already linked to a slip have another status and are not picked up.

**Evidence** [salary_slip.py L389–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L389-L409) `SalarySlip.set_time_sheet`; [salary_slip.py L360–384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L384) `SalarySlip.get_emp_and_working_day_details`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-230"></a>

### H-PAY-SLIP-230 · Choose active structure

`integration` · trigger `called-by:SalarySlip.get_emp_and_working_day_details, make_salary_slip_from_timesheet` · applies to Salary Slip · confidence high

The system picks the salary structure for a slip from the employee’s submitted Salary Structure Assignments joined to submitted Salary Structures whose `is_active` is Yes. The assignment `from_date` must be on or before the slip start, the slip end or the joining date (any one suffices). Outside timesheet mode, and when the slip has a payroll frequency, the structure frequency must match. The assignment with the latest `from_date` wins and sets `salary_structure`. Without a match the field is cleared, a message is shown and nothing is returned.

**Refused when**

- When no submitted, active structure assignment qualifies, the slip clears its salary structure and tells the user that no active or default Salary Structure was found for the employee on the given dates.
- Creating a slip from a timesheet (`make_salary_slip_from_timesheet`) is refused when that choice finds nothing: the user is told that no active Salary Structure is assigned to the employee, so no Salary Slip can be created.

**Edge cases**

- Company and currency are not filtered.
- The timesheet flag used here is the value the slip held before the chosen structure’s setting is applied.
- An assignment starting after the actual start date can be chosen here and then fail the assignment lookup ([H-PAY-SLIP-231](/kb/rules/h-pay-slip-2/#h-pay-slip-231)).

**Evidence** [salary_slip.py L411–451](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L411-L451) `SalarySlip.check_sal_struct`; [salary_slip.py L374–380](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L374-L380) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L2709–2717](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2709-L2717) `make_salary_slip_from_timesheet`

**Tests cited** `TestSalarySlip.test_payroll_frequency`

---

<a id="h-pay-slip-231"></a>

### H-PAY-SLIP-231 · Bind effective assignment

`integration` · trigger `validate; called-by:SalarySlip._get_ssa_doc, SalarySlip.get_data_for_eval` · applies to Salary Slip · confidence high

Fetch all fields of the latest submitted assignment matching employee and selected structure effective on or before actual start. This separate query can fail even after structure selection.

**Conditions**

- Fetch all fields of the latest submitted assignment matching employee and selected structure effective on or before actual start.
- This separate query can fail even after structure selection.

**Refused when**

- No match requires assignment no later than actual start.

**Edge cases**

- The lookup does not test whether the structure is active.
- A structure first assigned after the actual start date, for example mid-period for an existing employee, is refused.

**Evidence** [salary_slip.py L896–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L896-L918) `SalarySlip.set_salary_structure_assignment`; [salary_slip.py L1285–1292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1285-L1292) `SalarySlip._get_ssa_doc`; [salary_slip.py L1383–1384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1383-L1384) `SalarySlip.get_data_for_eval`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-232"></a>

### H-PAY-SLIP-232 · Hourly pay

`calculation` · trigger `called-by:SalarySlip.get_emp_and_working_day_details` · applies to Salary Slip · confidence high

When employee detail loading finds a structure and the assignment enables timesheet pay, it rebuilds the sheet list before calculating wages. Float-convert the configured hourly rate and multiply by the exchange rate for the base rate. Sum sheet hours with missing values as zero and the slip stores the rate in `hour_rate`, the converted rate in `base_hour_rate` and the hour sum in `total_working_hours`, and hands rate times hours, without explicit rounding, to the hourly wage row updater for the timesheet wage component (rule [H-PAY-SLIP-233](/kb/rules/h-pay-slip-2/#h-pay-slip-233)).

**Conditions**

- Employee, matching structure and timesheet mode are required on this path.

**Formula**

wages = hourly rate × total hours

**Evidence** [salary_slip.py L453–459](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L453-L459) `SalarySlip.add_timesheet_earning_component`; [salary_slip.py L360–384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L384) `SalarySlip.get_emp_and_working_day_details`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-233"></a>

### H-PAY-SLIP-233 · Hourly row precedence

`state` · trigger `called-by:SalarySlip.add_timesheet_earning_component` · applies to Salary Slip · confidence high

When employee detail loading finds a structure and the assignment enables timesheet pay, it rebuilds the sheet list before calculating wages. Replace only the first matching earning amount with the supplied value. If none exists load component metadata and use hourly rate times total hours for both amount and default, independently of the argument.

**Conditions**

- Employee, matching structure and timesheet mode are required on this path.

**Edge cases**

- Replacing an existing row changes only its amount, not its default amount, and applies no proration.
- A new row goes through the ordinary row update; its zero-removal choice is not supplied, so a zero wage still creates a row.
- Employee detail loading empties the earnings table first, so that path always creates the row.

**Evidence** [salary_slip.py L461–478](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L461-L478) `SalarySlip.add_earning_for_hourly_wages`; [salary_slip.py L360–384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L384) `SalarySlip.get_emp_and_working_day_details`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`; [salary_slip.py L453–459](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L453-L459) `SalarySlip.add_timesheet_earning_component`; [salary_slip.py L361–365](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L361-L365) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L1861–1862](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1861-L1862) `SalarySlip.update_component_row`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-234"></a>

### H-PAY-SLIP-234 · Day calculation setup

`calculation` · trigger `validate` · applies to Salary Slip · confidence high

Read cached day settings. Count inclusive calendar days. Preview sets both working and payment days to that count and returns before holiday, leave or correction adjustments. Otherwise recognize marked holiday attendance only if both holiday inclusion and recognition are enabled. A falsy half-day wage fraction becomes 0.5.

**Conditions**

- Preview sets both working and payment days to that count and returns before holiday, leave or correction adjustments.
- Otherwise recognize marked holiday attendance only if both holiday inclusion and recognition are enabled.
- A falsy half-day wage fraction becomes 0.5.

**Steps**

1. Read cached day settings.
2. Count inclusive calendar days.
3. Preview sets both working and payment days to that count and returns before holiday, leave or correction adjustments.
4. Otherwise recognize marked holiday attendance only if both holiday inclusion and recognition are enabled.
5. A falsy half-day wage fraction becomes 0.5.

**Settings**

- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.

**Formula**

calendar days = end − start + 1

**Evidence** [salary_slip.py L480–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L505) `SalarySlip.get_working_days_details`

**Tests cited** `TestSalarySlip.test_consider_marked_attendance_on_holidays`, `TestSalarySlip.test_consider_marked_attendance_on_holidays_with_half_day_on_holiday`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-235"></a>

### H-PAY-SLIP-235 · Working denominator

`calculation` · trigger `validate` · applies to Salary Slip · confidence high

Outside preview, the slip starts with inclusive calendar days and retrieves all holidays. If holidays count, it retains all dates and treats the entire holiday list as full holidays for subsequent checks. Otherwise it separates half holidays, removes only full holidays from the working list and subtracts one per full holiday and 0.5 per half holiday. Zero days pass.

**Conditions**

- Preview bypasses holiday processing.
- Only exclusion mode reduces working days.

**Settings**

- Payroll Settings `include_holidays_in_total_working_days` selects the unreduced count.

**Refused when**

- A negative result indicates too many holidays.

**Formula**

excluded-mode working days = calendar days − full holidays − 0.5 × half holidays

**Evidence** [salary_slip.py L507–523](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L507-L523) `SalarySlip.get_working_days_details`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`

**Tests cited** `TestSalarySlip.test_salary_slip_with_holidays_included`, `TestSalarySlip.test_salary_slip_with_holidays_excluded`, `TestSalarySlip.test_salary_slip_with_half_day_holiday`

---

<a id="h-pay-slip-236"></a>

### H-PAY-SLIP-236 · Reconcile unpaid leave

`defaulting` · trigger `validate; called-by:SalarySlip.get_emp_and_working_day_details, SalarySlip.process_salary_structure, SalarySlip.process_salary_based_on_working_days` · applies to Salary Slip · confidence high

Attendance mode computes actual unpaid days and writes absences. Any other configured basis uses leave applications and does not update absences here. Use actual leave for any falsy override including zero. Keep a differing truthy override with a warning. Store leave and total working days.

**Conditions**

- Any other configured basis uses leave applications and does not update absences here.
- Use actual leave for any falsy override including zero.
- Keep a differing truthy override with a warning.

**Steps**

1. Attendance mode computes actual unpaid days and writes absences.
2. Any other configured basis uses leave applications and does not update absences here.
3. Use actual leave for any falsy override including zero.
4. Keep a differing truthy override with a warning.
5. Store leave and total working days.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.

**Refused when**

- A missing basis requires payroll settings configuration.

**Edge cases**

- Validation of a slip that already has rows passes its stored unpaid leave as the override, so a manual value survives; employee detail loading and structure processing pass none and recompute it.
- Outside Attendance mode any earlier `absent_days` value on the slip is left in place.

**Evidence** [salary_slip.py L525–551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L525-L551) `SalarySlip.get_working_days_details`; [salary_slip.py L145–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L149) `SalarySlip.validate`; [salary_slip.py L2375–2375](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2375-L2375) `SalarySlip.process_salary_structure`; [salary_slip.py L2389–2389](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2389-L2389) `SalarySlip.process_salary_based_on_working_days`; [salary_slip.py L373–373](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L373-L373) `SalarySlip.get_emp_and_working_day_details`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_attendance`, `TestSalarySlip.test_payment_days_based_on_leave_application`, `TestSalarySlip.test_partially_paid_leave_lwp_is_consistent_across_payroll_based_on`

---

<a id="h-pay-slip-237"></a>

### H-PAY-SLIP-237 · Payable attendance

`calculation` · trigger `validate` · applies to Salary Slip · confidence high

Outside preview, if numeric preliminary days do not exceed numeric unpaid leave, the slip sets payment days to zero and skips all absence adjustments. Otherwise it subtracts unpaid leave. Only in Attendance mode it then subtracts recorded absences, transfers unmarked days to absences if configured as Absent and transfers half absences multiplied by the half-day wage share under either policy. Both transfers reduce payment days by the same amount. The share defaults to 0.5 for a falsy converted value. No final floor is applied here.

**Conditions**

- Absence adjustments require Attendance and preliminary days greater than unpaid leave.
- Only the Absent policy deducts unmarked time.

**Settings**

- Payroll Settings `consider_unmarked_attendance_as` defaults to Present.
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `payroll_based_on` selects the calculation.

**Edge cases**

- Absence deductions may take the payment days below zero.
- A negative unmarked count increases the payment days.
- Unmarked days are added into `absent_days`; no separate unmarked figure is stored by this calculation.

**Formula**

positive branch payment = preliminary − unpaid − applicable absences − applicable unmarked − applicable half-absence adjustment

**Evidence** [salary_slip.py L553–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_attendance`, `TestSalarySlip.test_payment_days_considering_half_days_unmarked_as_absent`, `TestSalarySlip.test_payment_days_considering_half_days_unmarked_as_present`, `TestSalarySlip.test_consider_marked_attendance_on_holidays_with_unmarked_attendance`, `TestSalarySlip.test_payment_days`

---

<a id="h-pay-slip-239"></a>

### H-PAY-SLIP-239 · Unmarked days

`calculation` · trigger `called-by:SalarySlip.get_working_days_details` · applies to Salary Slip · confidence high

Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave and unmarked time counts as Absent. Subtract out-of-service days and marked attendance from total working days. If holidays were included and supplied, additionally subtract the count of actual service dates present in that holiday list. Count each such date once and allow negative results. Marked days count submitted attendance rows in the actual interval excluding supplied full holidays and weighting half holidays by 0.5. Outside-service dates carry full weight when holidays count, otherwise zero for full holidays and half for half holidays.

**Conditions**

- Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave and unmarked time counts as Absent.
- Actual dates clip the slip to joining and relief when those dates fall inside it.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `consider_unmarked_attendance_as` defaults to Present.

**Formula**

unmarked = working − outside service − marked − included service holidays

**Evidence** [salary_slip.py L585–603](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L585-L603) `SalarySlip.get_unmarked_days`; [salary_slip.py L657–666](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L657-L666) `SalarySlip._get_number_of_holidays`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L553–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`; [salary_slip.py L623–631](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L623-L631) `SalarySlip._get_days_outside_period`; [salary_slip.py L632–646](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L632-L646) `SalarySlip._get_days_outside_period._get_days`; [salary_slip.py L648–655](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L648-L655) `SalarySlip._get_days_outside_period`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L668–693](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L668-L693) `SalarySlip._get_marked_attendance_days`

**Tests cited** `TestSalarySlip.test_payment_days_considering_half_days_unmarked_as_absent`, `TestSalarySlip.test_payment_days_for_mid_joinee_including_holidays_and_unmarked_days`, `TestSalarySlip.test_marked_attendance_on_half_day_holiday_with_unmarked_days_as_absent`, `TestSalarySlip.test_consider_marked_attendance_on_holidays_with_unmarked_attendance`

---

<a id="h-pay-slip-240"></a>

### H-PAY-SLIP-240 · Half absences

`calculation` · trigger `called-by:SalarySlip.get_working_days_details` · applies to Salary Slip · confidence high

Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave. Count submitted employee Half Day records with secondary status Absent in the inclusive actual interval. Exclude supplied holidays only when marked holiday attendance is disregarded.

**Conditions**

- Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave.
- Actual dates clip the slip to joining and relief when those dates fall inside it.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.

**Formula**

half absence count = number of qualifying records

**Evidence** [salary_slip.py L605–621](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L605-L621) `SalarySlip.get_half_absent_days`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L553–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`

**Tests cited** `TestSalarySlip.test_payment_days_considering_half_days_unmarked_as_absent`, `TestSalarySlip.test_payment_days_considering_half_days_unmarked_as_present`, `TestSalarySlip.test_half_day_absent_on_half_day_holiday`, `TestSalarySlip.test_consider_marked_attendance_on_holidays_with_half_day_on_holiday`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-241"></a>

### H-PAY-SLIP-241 · Outside employment

`calculation` · trigger `called-by:SalarySlip.get_unmarked_days` · applies to Salary Slip · confidence high

Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave and unmarked time counts as Absent. If service starts late count slip start through the day before joining. If service ends early count the day after relief through slip end. With holidays included count all days. Otherwise weight half holidays 0.5 before testing full holidays, which contribute zero, and count remaining days in full.

**Conditions**

- Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave and unmarked time counts as Absent.
- Actual dates clip the slip to joining and relief when those dates fall inside it.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `consider_unmarked_attendance_as` defaults to Present.

**Formula**

outside days = weighted leading days + weighted trailing days

**Evidence** [salary_slip.py L623–631](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L623-L631) `SalarySlip._get_days_outside_period`; [salary_slip.py L632–646](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L632-L646) `SalarySlip._get_days_outside_period._get_days`; [salary_slip.py L648–655](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L648-L655) `SalarySlip._get_days_outside_period`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L553–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`; [salary_slip.py L585–603](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L585-L603) `SalarySlip.get_unmarked_days`

**Tests cited** `TestSalarySlip.test_payment_days_for_mid_joinee_including_holidays`, `TestSalarySlip.test_payment_days_for_mid_joinee_including_holidays_and_unmarked_days`, `TestSalarySlip.test_payment_days_for_mid_joinee_excluding_holidays`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-242"></a>

### H-PAY-SLIP-242 · Marked days

`calculation` · trigger `called-by:SalarySlip.get_unmarked_days` · applies to Salary Slip · confidence high

Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave and unmarked time counts as Absent. Count all submitted employee attendance records in the actual inclusive interval excluding supplied full holidays regardless of attendance status. When half holidays exist subtract 0.5 for each counted record on such dates.

**Conditions**

- Outside preview, the slip reaches this count only in Attendance mode when preliminary days exceed unpaid leave and unmarked time counts as Absent.
- Actual dates clip the slip to joining and relief when those dates fall inside it.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `consider_unmarked_attendance_as` defaults to Present.

**Edge cases**

- Records are counted, not distinct dates, so two submitted records on one date count twice.

**Formula**

marked = row count − 0.5 × matching half holiday count

**Evidence** [salary_slip.py L668–693](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L668-L693) `SalarySlip._get_marked_attendance_days`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L553–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`; [salary_slip.py L585–603](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L585-L603) `SalarySlip.get_unmarked_days`

**Tests cited** `TestSalarySlip.test_marked_attendance_on_half_day_holiday_with_unmarked_days_as_absent`, `TestSalarySlip.test_consider_marked_attendance_on_holidays_with_unmarked_attendance`

---

<a id="h-pay-slip-243"></a>

### H-PAY-SLIP-243 · Preliminary payment days

`calculation` · trigger `called-by:SalarySlip.get_working_days_details` · applies to Salary Slip · confidence high

Outside preview the helper returns zero for joining after slip end. It requires Left status for relief before slip start. Normally validation rejects either disjoint interval before this helper runs. Count actual dates inclusively, moving start forward to joining and end back to relief only if those dates fall inside the slip. If holidays are excluded, subtract all holidays in this interval and restore 0.5 per half holiday.

**Conditions**

- The direct helper checks employment before counting days.
- Holiday adjustment requires exclusion mode.

**Settings**

- Payroll Settings `include_holidays_in_total_working_days` selects the unreduced count.

**Refused when**

- Relief before start requires Left status when this helper runs.
- Missing joining date requires employee setup.
- Joining after the slip end prevents payment.
- Relief before the slip start prevents payment.

**Edge cases**

- Structure processing does not run the employment date checks. There, a Left employee relieved before the slip start gets the full period, because the actual end stays the slip end.
- A joining date after the slip end returns zero before the relieving check.

**Formula**

days = actual end − actual start + 1 − excluded holiday count + half holiday restoration

**Evidence** [salary_slip.py L695–719](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L695-L719) `SalarySlip.get_payment_days`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L553–553](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L553) `SalarySlip.get_working_days_details`; [salary_slip.py L301–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L301-L313) `SalarySlip.validate_dates`; [salary_slip.py L139–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L139-L143) `SalarySlip.validate`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`

**Tests cited** `TestSalarySlip.test_payment_days_for_mid_joinee_including_holidays`, `TestSalarySlip.test_payment_days_for_mid_joinee_excluding_holidays`, `TestSalarySlip.test_salary_slip_with_half_day_holiday`, `TestSalarySlip.test_lwp_calculation_based_on_relieving_date`

---

<a id="h-pay-slip-244"></a>

### H-PAY-SLIP-244 · Effective holiday calendars

`integration` · trigger `validate` · applies to Salary Slip · confidence high

Use submitted employee and company holiday assignments ordered by effective start. Clip each to the requested range ending before the next assignment. Prefer employee coverage then fill gaps from company. For remaining gaps choose latest applicable employee then company or earliest employee then company if neither yet applies. Merge adjacent identical calendars.

**Conditions**

- Clip each to the requested range ending before the next assignment.
- For remaining gaps choose latest applicable employee then company or earliest employee then company if neither yet applies.

**Steps**

1. Use submitted employee and company holiday assignments ordered by effective start.
2. Clip each to the requested range ending before the next assignment.
3. Prefer employee coverage then fill gaps from company.
4. For remaining gaps choose latest applicable employee then company or earliest employee then company if neither yet applies.
5. Merge adjacent identical calendars.

**Refused when**

- Absence of a resolvable calendar requires a holiday assignment for employee or company.

**Evidence** [salary_slip.py L721–725](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L721-L725) `SalarySlip.get_holidays_for_employee`; [holiday_list.py L120–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L257) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L309–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`; [holiday_list.py L281–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L292) `throw_no_holiday_list_assigned`

**Tests cited** `TestSalarySlip.test_holidays_resolved_from_holiday_list_assigned_during_slip_period`

---

<a id="h-pay-slip-245"></a>

### H-PAY-SLIP-245 · Holiday cache

`integration` · trigger `called-by:SalarySlip.get_working_days_details, SalarySlip.get_payment_days` · applies to Salary Slip · confidence high

Key each employee calendar range by list and boundaries. Batch-fetch falsy cache entries by list and inclusive dates ordered by holiday date including weekly offs. Restrict each result to its range, cache date lists and concatenate without deduplication.

**Conditions**

- Key each employee calendar range by list and boundaries.
- Batch-fetch falsy cache entries by list and inclusive dates ordered by holiday date including weekly offs.
- Restrict each result to its range, cache date lists and concatenate without deduplication.

**Steps**

1. Key each employee calendar range by list and boundaries.
2. Batch-fetch falsy cache entries by list and inclusive dates ordered by holiday date including weekly offs.
3. Restrict each result to its range, cache date lists and concatenate without deduplication.

**Porting notes**

- Empty lists are fetched again.
- The whole cache is dropped by the Holiday List update and delete hooks.

**Evidence** [salary_slip.py L721–736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L721-L736) `SalarySlip.get_holidays_for_employee`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`; [holiday_list.py L412–415](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L412-L415) `invalidate_cache`

**Tests cited** `TestSalarySlip.test_holidays_resolved_from_holiday_list_assigned_during_slip_period`

---

<a id="h-pay-slip-246"></a>

### H-PAY-SLIP-246 · Half holiday cache

`integration` · trigger `called-by:SalarySlip.get_working_days_details, SalarySlip.get_payment_days, only when holidays are excluded from working days` · applies to Salary Slip · confidence high

For each assigned range use a separate half-day key. Only null cache entries require a lookup of flagged half holidays in the inclusive range including weekly offs. Cache even empty results and concatenate.

**Conditions**

- For each assigned range use a separate half-day key.
- Only null cache entries require a lookup of flagged half holidays in the inclusive range including weekly offs.
- Cache even empty results and concatenate.

**Steps**

1. For each assigned range use a separate half-day key.
2. Only null cache entries require a lookup of flagged half holidays in the inclusive range including weekly offs.
3. Cache even empty results and concatenate.

**Evidence** [salary_slip.py L738–756](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L738-L756) `SalarySlip.get_half_day_holidays_for_employee`; [holiday_list.py L8–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L8-L36) `get_holiday_dates_between`; [salary_slip.py L510–514](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L510-L514) `SalarySlip.get_working_days_details`; [salary_slip.py L711–715](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L711-L715) `SalarySlip.get_payment_days`

**Tests cited** `TestSalarySlip.test_salary_slip_with_half_day_holiday`

---

<a id="h-pay-slip-247"></a>

### H-PAY-SLIP-247 · Leave by date

`integration` · trigger `called-by:SalarySlip.calculate_lwp_or_ppl_based_on_leave_application (validate, employee detail loading, working-day recalculation and structure processing)` · applies to Salary Slip · confidence high

When working days are calculated from leave applications, the slip builds a map from date to leave. It selects submitted Approved applications of the employee whose `salary_slip` link is null or empty, whose leave type is unpaid or partially paid, and which overlap the slip dates inclusively. Every date of each application, including dates outside the slip, is mapped to the application's name, dates, half-day data, partial-pay flag, fraction and holiday option. When applications share a date the last one returned wins; no sort is stated.

**Conditions**

- Not run for a preview calculation.
- Not run when Payroll Settings `payroll_based_on` is Attendance.

**Refused when**

- An unset `payroll_based_on` refuses the working-day calculation before this lookup is reached.

**Evidence** [salary_slip.py L2667–2705](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2667-L2705) `get_lwp_or_ppl_for_date_range`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L525–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L525-L539) `SalarySlip.get_working_days_details`; [salary_slip.py L762–766](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L762-L766) `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`; [salary_slip.py L2389–2390](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2389-L2390) `SalarySlip.process_salary_based_on_working_days`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_leave_application`, `TestSalarySlip.test_payment_days_calculation_for_lwp_on_month_boundaries`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-248"></a>

### H-PAY-SLIP-248 · Application-based loss

`calculation` · trigger `validate` · applies to Salary Slip · confidence high

For a configured non-attendance basis outside preview, start at zero and map this employee’s submitted, approved unpaid or partially paid applications overlapping the full slip, with null or empty slip links. Later results replace earlier ones per date. Walk supplied working dates until the first after relief, skipping missing leave and full holidays excluded by the type. Convert half-day and partial-pay flags to integers and the paid fraction to float, defaulting failed conversions to zero. A flagged half day on its designated date or a flagged single-date application costs one minus the half-day wage share, otherwise one. For partial pay multiply by one minus the paid fraction, or by one if it is falsy. Halve the result on half holidays excluded by the leave type and sum without rounding.

**Conditions**

- Preview bypasses leave processing.
- A configured payroll basis other than Attendance selects applications.
- Only mapped dates through relief contribute, subject to the leave type’s holiday choice.
- The paid half-day share falls back to 0.5 when its numeric setting is falsy.

**Steps**

1. Build the date map once and initialize the total to zero.
2. Stop after relief and skip missing or excluded dates.
3. Apply half-day, partial-pay and half-holiday weights in order, then add the result.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `include_holidays_in_total_working_days` selects the unreduced count.

**Edge cases**

- Dates before the joining date are not skipped, so approved unpaid leave before joining is still counted.
- The relieving date itself is counted.
- Each mapped application is indexed over its whole span, and the last one returned wins for a shared date, with no explicit order.
- When holidays are included in working days, a leave type that excludes holidays skips half holidays as full holidays.

**Formula**

unpaid days = sum of leave weight × unpaid share × holiday weight

**Evidence** [salary_slip.py L758–800](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L758-L800) `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L507–520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L507-L520) `SalarySlip.get_working_days_details`; [salary_slip.py L2667–2705](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2667-L2705) `get_lwp_or_ppl_for_date_range`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [salary_slip.py L507–520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L507-L520) `SalarySlip.get_working_days_details`; [salary_slip.py L758–775](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L758-L775) `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_leave_application`, `TestSalarySlip.test_partially_paid_leave_lwp_is_consistent_across_payroll_based_on`, `TestSalarySlip.test_payment_days_calculation_for_lwp_on_month_boundaries`, `TestSalarySlip.test_lwp_on_half_day_holiday`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-249"></a>

### H-PAY-SLIP-249 · Attendance input

`integration` · trigger `validate` · applies to Salary Slip · confidence high

Cache a name map for unpaid or partially paid leave types with flags, paid share and holiday treatment. Read submitted employee Absent, Half Day and On Leave rows from slip start through actual end inclusive with date, status, leave type and secondary status.

**Conditions**

- Cache a name map for unpaid or partially paid leave types with flags, paid share and holiday treatment.
- Read submitted employee Absent, Half Day and On Leave rows from slip start through actual end inclusive with date, status, leave type and secondary status.

**Steps**

1. Cache a name map for unpaid or partially paid leave types with flags, paid share and holiday treatment.
2. Read submitted employee Absent, Half Day and On Leave rows from slip start through actual end inclusive with date, status, leave type and secondary status.

**Edge cases**

- The attendance range starts at the slip start, not the actual start, so records dated before joining are read.

**Porting notes**

- The leave type map is cached and dropped when a Leave Type clears its cache.

**Evidence** [salary_slip.py L802–813](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L802-L813) `SalarySlip.get_leave_type_map`; [salary_slip.py L815–834](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L815-L834) `SalarySlip.get_employee_attendance`; [salary_slip.py L846–849](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L846-L849) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L805–811](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L805-L811) `SalarySlip.get_leave_type_map._get_leave_type_map`; [leave_type.py L74–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L74-L78) `LeaveType.clear_cache`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_attendance`

---
