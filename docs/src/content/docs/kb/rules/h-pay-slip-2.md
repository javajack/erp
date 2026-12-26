---
title: "H-PAY-SLIP: rules 121 to 240"
description: "Rule catalogue for Salary structures, components and salary slip calculation, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Salary structures, components and salary slip calculation](/kb/payroll/h-pay-slip/). Source: `frappe/hrms` at `e1cfb4c16c63`.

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-122"></a>

### H-PAY-SLIP-122 · Bound and bisect

`calculation` · trigger `called-by:solve_base_for_ctc` · applies to Salary Structure Assignment · confidence high

Start at zero and scale or one. For up to 20 probes move low to high and double high while its cost falls short. On exhaustion return the rounded high and its cost. Otherwise halve the interval up to 60 times while width exceeds tolerance, moving low for below-target midpoint cost and high otherwise. Return high rounded to 2 places and its reevaluated cost.

**Conditions**

- Start at zero and scale or one.
- For up to 20 probes move low to high and double high while its cost falls short.
- On exhaustion return the rounded high and its cost.
- Otherwise halve the interval up to 60 times while width exceeds tolerance, moving low for below-target midpoint cost and high otherwise.

**Steps**

1. Start at zero and scale or one.
2. For up to 20 probes move low to high and double high while its cost falls short.
3. On exhaustion return the rounded high and its cost.
4. Otherwise halve the interval up to 60 times while width exceeds tolerance, moving low for below-target midpoint cost and high otherwise.
5. Return high rounded to 2 places and its reevaluated cost.

**Formula**

midpoint = (low + high) ÷ 2

**Evidence** [utils.py L236–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L236-L257) `_bisect_base_for_ctc`; [utils.py L181–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L184) `<module>`

---

<a id="h-pay-slip-123"></a>

### H-PAY-SLIP-123 · Annual period scale

`defaulting` · trigger `called-by:EmployeePromotion.get_revised_salary` · applies to Salary Structure Assignment · confidence high

Use cached structure frequency. Monthly means 12, Fortnightly 26, Bimonthly 24, Weekly 52 and Daily 365 periods per year. Unrecognized frequencies use 12.

**Steps**

1. Use cached structure frequency.
2. Monthly means 12, Fortnightly 26, Bimonthly 24, Weekly 52 and Daily 365 periods per year.
3. Unrecognized frequencies use 12.

**Evidence** [utils.py L260–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L260-L266) `get_periods_per_year`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`

---

<a id="h-pay-slip-124"></a>

### H-PAY-SLIP-124 · Cost breakdown

`calculation` · trigger `called-by:EmployeePromotion.get_revised_salary, called-by:compute_compensation` · applies to Salary Structure Assignment · confidence high

Employee Promotion uses the revised assignment when both structure and revised base exist. Job Offer uses its prospective assignment after determining base and cost. Both supply annual periods and the regional omission list, empty by default. Keep nonstatistical earnings, employer contributions and deductions with nonzero numeric defaults. Return an empty list if neither earnings nor contributions qualify before omissions. Otherwise show earnings at default amounts, gross, non-omitted contributions at default amounts, total cost and take-home, in that order. Mark the three summaries, indicate statutory costs when contributions were hidden and flag take-home as subject to tax. Use assignment currency, with no explicit rounding of the cycle or annual values.

**Conditions**

- Only employer contribution display is filtered by the omission list.
- Only deductions included in totals reduce take-home.

**Formula**

gross = annual gross ÷ periods. Cycle cost = supplied cost ÷ periods. Take-home = gross − sum of qualifying deductions included in totals. Each yearly value equals its cycle amount multiplied by periods.

**Evidence** [utils.py L269–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L269-L309) `get_breakup_rows`; [utils.py L274–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L274-L281) `get_breakup_rows.row`; [utils.py L283–286](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L283-L286) `get_breakup_rows.payable`; [job_offer.py L288–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L288-L289) `get_components_left_out_of_offer`; [job_offer.py L292–336](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L292-L336) `compute_compensation`; [employee_promotion.py L70–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L70-L82) `EmployeePromotion.get_revised_salary`; [employee_promotion.py L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L87-L94) `EmployeePromotion.get_revised_assignment`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-125"></a>

### H-PAY-SLIP-125 · Day settings endpoint

`integration` · trigger `api:hrms.payroll.utils.get_payroll_settings_for_payment_days` · applies to Salary Slip · confidence high

Return a cached dictionary from Payroll Settings with `payroll_based_on`, `consider_unmarked_attendance_as`, `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays`.

**Conditions**

- Return a cached dictionary from Payroll Settings with `payroll_based_on`, `consider_unmarked_attendance_as`, `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays`.

**Settings**

- Payroll Settings supplies the four choices for the caller.

**Evidence** [utils.py L312–324](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L312-L324) `get_payroll_settings_for_payment_days`

---

<a id="h-pay-slip-126"></a>

### H-PAY-SLIP-126 · Salary slip filter predicates

`integration` · trigger `called-by:get_data` · applies to Salary Slip · confidence high

Build equality filters only for supplied truthy department, branch, company, month, year and payment mode. Compare integer month and year to the slip start date. Return an empty list when none apply.

**Conditions**

- Build equality filters only for supplied truthy department, branch, company, month, year and payment mode.
- Return an empty list when none apply.

**Steps**

1. Build equality filters only for supplied truthy department, branch, company, month, year and payment mode.
2. Compare integer month and year to the slip start date.
3. Return an empty list when none apply.

**Evidence** [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`

---

<a id="h-pay-slip-127"></a>

### H-PAY-SLIP-127 · Available years

`integration` · trigger `api:hrms.payroll.utils.get_years` · applies to Salary Slip · confidence high

List distinct end-date years across slips without a status filter, descending and newline separated. If no rows return, supply the current year alone.

**Conditions**

- List distinct end-date years across slips without a status filter, descending and newline separated.
- If no rows return, supply the current year alone.

**Steps**

1. List distinct end-date years across slips without a status filter, descending and newline separated.
2. If no rows return, supply the current year alone.

**Evidence** [utils.py L347–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L347-L360) `get_years`

---

<a id="h-pay-slip-128"></a>

### H-PAY-SLIP-128 · Preserve author formatting

`state` · trigger `before_validate, on_update` · applies to Salary Component · confidence high

Before validation save the original condition and formula and flatten trimmed lines for processing. After update write each original back individually if different.

**Conditions**

- Before validation save the original condition and formula and flatten trimmed lines for processing.
- After update write each original back individually if different.

**Steps**

1. Before validation save the original condition and formula and flatten trimmed lines for processing.
2. After update write each original back individually if different.

**Evidence** [salary_component.py L15–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L15-L17) `SalaryComponent.before_validate`; [salary_component.py L25–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L25-L30) `SalaryComponent.on_update`; [utils.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L39-L45) `sanitize_expression`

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

`automation` · trigger `clear_cache` · applies to Salary Component · confidence high

Evict both the salary component seed map and company tax component map before invoking normal document cache clearing.

**Conditions**

- Evict both the salary component seed map and company tax component map before invoking normal document cache clearing.

**Evidence** [salary_component.py L32–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L32-L40) `SalaryComponent.clear_cache`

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-135"></a>

### H-PAY-SLIP-135 · Find synchronization targets

`integration` · trigger `api:hrms.payroll.doctype.salary_component.salary_component.SalaryComponent.get_structures_to_be_updated` · applies to Salary Component · confidence high

Join structures to details by parent name, returning structure names where the component matches and the structure is not cancelled. Neither distinctness nor a parent type filter is requested.

**Conditions**

- Join structures to details by parent name, returning structure names where the component matches and the structure is not cancelled.

**Steps**

1. Join structures to details by parent name, returning structure names where the component matches and the structure is not cancelled.
2. Neither distinctness nor a parent type filter is requested.

**Evidence** [salary_component.py L99–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L99-L110) `SalaryComponent.get_structures_to_be_updated`

**Tests cited** `TestSalaryComponent.test_update_salary_structures`

**Audit** round 1: faithful, then none-needed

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

For formula changes copy the formula mode and clear the formula value if the component uses fixed amounts. Set the requested field directly, update all rows, record a version attributed to the component and clear structure cache. Other fields receive the supplied value unchanged.

**Conditions**

- For formula changes copy the formula mode and clear the formula value if the component uses fixed amounts.

**Steps**

1. For formula changes copy the formula mode and clear the formula value if the component uses fixed amounts.
2. Set the requested field directly, update all rows, record a version attributed to the component and clear structure cache.
3. Other fields receive the supplied value unchanged.

**Porting notes**

- The endpoint does not restrict field names to the two browser choices or run ordinary save validation.

**Evidence** [salary_component.py L113–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L113-L116) `SalaryComponent.update_salary_structures`; [salary_component.py L140–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L140-L155) `SalaryComponent.update_salary_structures`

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

**Evidence** [salary_component.js L10–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L10-L39) `<module>`

**Audit** round 1: faithful, then none-needed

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

Enabling flexible benefits or variable tax clears formula, condition, formula mode, statistics, both exclusion flags and payment-day dependence. Flexible activation also blanks formula and zeros amount. Deactivation blanks payout method. With flexibility enabled, method changes set accrual only for the two accrual methods. Either change to variable tax clears arrears.

**Conditions**

- Enabling flexible benefits or variable tax clears formula, condition, formula mode, statistics, both exclusion flags and payment-day dependence.
- With flexibility enabled, method changes set accrual only for the two accrual methods.
- Either change to variable tax clears arrears.

**Steps**

1. Enabling flexible benefits or variable tax clears formula, condition, formula mode, statistics, both exclusion flags and payment-day dependence.
2. Flexible activation also blanks formula and zeros amount.
3. Deactivation blanks payout method.
4. With flexibility enabled, method changes set accrual only for the two accrual methods.
5. Either change to variable tax clears arrears.

**Evidence** [salary_component.js L68–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L68-L91) `<module>`; [salary_component.js L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L105-L110) `<module>`; [salary_component.js L187–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L187-L197) `<module>`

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

**Evidence** [salary_component.js L41–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L41-L54) `<module>`; [salary_component.js L112–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L112-L172) `<module>`

---

<a id="h-pay-slip-143"></a>

### H-PAY-SLIP-143 · Prepare expressions

`defaulting` · trigger `before_validate, before_update_after_submit` · applies to Salary Structure · confidence high

Before validation and before submitted edits, trim conditions and formulas in earnings, deductions and employer contributions using empty text for missing values. Keep trimmed originals and use flattened expressions for checking.

**Conditions**

- Before validation and before submitted edits, trim conditions and formulas in earnings, deductions and employer contributions using empty text for missing values.
- Keep trimmed originals and use flattened expressions for checking.

**Steps**

1. Before validation and before submitted edits, trim conditions and formulas in earnings, deductions and employer contributions using empty text for missing values.
2. Keep trimmed originals and use flattened expressions for checking.

**Evidence** [salary_structure.py L19–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L19-L23) `SalaryStructure.before_validate`; [salary_structure.py L161–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L161-L167) `SalaryStructure.sanitize_condition_and_formula_fields`; [utils.py L39–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L39-L48) `sanitize_expression`; [salary_structure.py L22–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L22-L23) `SalaryStructure.before_update_after_submit`

**Tests cited** `TestSalaryStructure.test_whitespaces_in_formula_conditions_fields`

---

<a id="h-pay-slip-144"></a>

### H-PAY-SLIP-144 · Restore structure text

`state` · trigger `on_update, on_update_after_submit` · applies to Salary Structure · confidence high

On ordinary and post-submit updates replace all component conditions and formulas with saved originals and write parent and children directly.

**Conditions**

- On ordinary and post-submit updates replace all component conditions and formulas with saved originals and write parent and children directly.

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

**Audit** round 1: faithful, then none-needed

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

**Evidence** [salary_structure.py L114–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L114-L116) `SalaryStructure.validate_amount`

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

**Evidence** [salary_structure.py L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L105-L112) `SalaryStructure.validate_component_based_on_tax_slab`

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

---

<a id="h-pay-slip-150"></a>

### H-PAY-SLIP-150 · Hourly replacement warning

`validation` · trigger `validate` · applies to Salary Structure · confidence high

Only for timesheet structures warn at the first earning matching the wage component that hourly pay will supersede it. The warning uses the parent index.

**Conditions**

- Only for timesheet structures warn at the first earning matching the wage component that hourly pay will supersede it.

**Evidence** [salary_structure.py L146–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L146-L159) `SalaryStructure.validate_timesheet_component`

**Audit** round 1: faithful, then none-needed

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

**Evidence** [salary_structure.py L182–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L182-L229) `SalaryStructure.assign_salary_structure`; [salary_structure.py L178–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L178-L180) `SalaryStructure.get_employees`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`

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

**Evidence** [salary_structure.py L325–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L325-L345) `get_existing_assignments`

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

**Formula**

progress percent = attempts × 100 ÷ count of distinct nonexcluded employees

**Evidence** [salary_structure.py L232–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L232-L278) `assign_salary_structure_for_employees`

**Tests cited** `TestSalaryStructure.test_salary_structures_assignment`, `TestSalaryStructure.test_assign_salary_structure_respects_employee_user_permissions`

---

<a id="h-pay-slip-155"></a>

### H-PAY-SLIP-155 · Payable currency

`validation` · trigger `called-by:assign_salary_structure_for_employees` · applies to Salary Structure · confidence high

Use an explicit payable account or the company default. Accept account currency matching either the requested payroll currency or company currency.

**Conditions**

- Accept account currency matching either the requested payroll currency or company currency.

**Settings**

- Company `default_payroll_payable_account` fills an omitted account.

**Refused when**

- Missing explicit and default accounts require company setup.
- Any third currency requires an account in one of the two allowed currencies.

**Evidence** [salary_structure.py L281–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L281-L308) `create_salary_structure_assignment`

---

<a id="h-pay-slip-156"></a>

### H-PAY-SLIP-156 · Issue assignment

`state` · trigger `called-by:assign_salary_structure_for_employees` · applies to Salary Structure · confidence high

Set employee, structure, company, currency, payable account, effective date, base, variable and slab on the new assignment. Save, submit and return its name.

**Conditions**

- Set employee, structure, company, currency, payable account, effective date, base, variable and slab on the new assignment.

**Steps**

1. Set employee, structure, company, currency, payable account, effective date, base, variable and slab on the new assignment.
2. Save, submit and return its name.

**Evidence** [salary_structure.py L310–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L310-L322) `create_salary_structure_assignment`

**Tests cited** `TestSalaryStructure.test_salary_structures_assignment`

---

<a id="h-pay-slip-157"></a>

### H-PAY-SLIP-157 · Slip mapping access

`permission` · trigger `api:hrms.payroll.doctype.salary_structure.salary_structure.make_salary_slip` · applies to Salary Structure · confidence high

The public method forwards structure, optional target, employee, posting date, print options, preview flag and corrected days. Only the internal mapper accepts permission bypass, off by default. A supplied employee always requires read access.

**Conditions**

- Only the internal mapper accepts permission bypass, off by default.
- A supplied employee always requires read access.

**Refused when**

- Employee read denial prevents slip creation.

**Evidence** [salary_structure.py L348–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L348-L368) `make_salary_slip`; [salary_structure.py L371–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L383) `_make_salary_slip`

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

**Evidence** [salary_structure.py L371–381](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L381) `_make_salary_slip`; [salary_structure.py L395–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L395-L419) `_make_salary_slip`

**Tests cited** `TestSalaryStructure.test_amount_totals`

---

<a id="h-pay-slip-159"></a>

### H-PAY-SLIP-159 · Mapping callback

`defaulting` · trigger `called-by:_make_salary_slip` · applies to Salary Structure · confidence high

The mapper’s postprocessor replaces the target employee only for a supplied employee. Within that branch it sets the posting date only if one was supplied. Without an employee the postprocessor ignores even a supplied posting date. In all cases it runs salary structure processing with the preview flag and corrected days.

**Conditions**

- The posting override requires both employee and posting date.

**Evidence** [salary_structure.py L385–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L385-L393) `_make_salary_slip.postprocess`

---

<a id="h-pay-slip-160"></a>

### H-PAY-SLIP-160 · Preview population

`integration` · trigger `api:hrms.payroll.doctype.salary_structure.salary_structure.get_employees` · applies to Salary Structure · confidence high

List permitted submitted assignments for the structure and return distinct employee names in unspecified order. No date restriction is requested.

**Conditions**

- List permitted submitted assignments for the structure and return distinct employee names in unspecified order.

**Steps**

1. List permitted submitted assignments for the structure and return distinct employee names in unspecified order.
2. No date restriction is requested.

**Refused when**

- Empty results require an assignment before preview.
- If the caller lacks read and select roles and has no shared records, the query reports insufficient access.

**Evidence** [salary_structure.py L422–437](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L422-L437) `get_employees`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`

---

<a id="h-pay-slip-161"></a>

### H-PAY-SLIP-161 · Component search

`permission` · trigger `api:hrms.payroll.doctype.salary_structure.salary_structure.get_salary_component` · applies to Salary Structure · confidence high

Sanitize search inputs and require component read plus company selection permission when company is supplied. Left join account rows and select enabled components of the requested type matching search field or name by substring. Apply offset and page size before retaining rows with no company or matching company. Return name, account and company triples.

**Conditions**

- Sanitize search inputs and require component read plus company selection permission when company is supplied.
- Left join account rows and select enabled components of the requested type matching search field or name by substring.
- Apply offset and page size before retaining rows with no company or matching company.

**Refused when**

- Missing component read permission prevents search.
- Missing selection permission on the supplied company prevents search.

**Porting notes**

- A company-bearing row indexes the company filter directly.
- The browser sends lowercase component types. Database collation can change equality results.

**Evidence** [salary_structure.py L440–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L440-L474) `get_salary_component`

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

On load offer expression help and restrict payment accounts to company Bank or Cash leaves. Payment mode changes populate the returned account. In timesheet mode display and require wage component and rate, otherwise require payroll frequency.

**Conditions**

- On load offer expression help and restrict payment accounts to company Bank or Cash leaves.
- In timesheet mode display and require wage component and rate, otherwise require payroll frequency.

**Steps**

1. On load offer expression help and restrict payment accounts to company Bank or Cash leaves.
2. Payment mode changes populate the returned account.
3. In timesheet mode display and require wage component and rate, otherwise require payroll frequency.

**Evidence** [salary_structure.js L4–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L4-L55) `<module>`; [salary_structure.js L182–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L182-L184) `<module>`; [salary_structure.js L243–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L243-L250) `<module>`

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

**Formula**

ordinary net = sum of earnings − sum of deductions

**Evidence** [salary_structure.js L84–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L84-L124) `<module>`; [salary_structure.js L266–314](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L266-L314) `<module>`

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

**Evidence** [salary_structure.js L124–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L124-L167) `<module>`; [salary_structure.js L186–241](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L186-L241) `<module>`

---

<a id="h-pay-slip-170"></a>

### H-PAY-SLIP-170 · Browser date helper

`validation` · trigger `client` · applies to Salary Structure · confidence medium

If called with both dates, compare parsed dates and clear the end when it precedes the start. Equal dates pass.

**Conditions**

- If called with both dates, compare parsed dates and clear the end when it precedes the start.

**Refused when**

- A reversed interval prompts correction of the date order.

**Open questions**

- Which form, if any, calls this standalone helper?

**Evidence** [salary_structure.js L253–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L253-L264) `<module>`

**Audit** round 2: incomplete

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

**Porting notes**

- Cost center checks also run after submission. Validation normally defaults absent allocations before checking them.

**Evidence** [salary_structure_assignment.py L89–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L89-L105) `SalaryStructureAssignment.validate`; [salary_structure_assignment.py L104–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L104-L105) `SalaryStructureAssignment.on_update_after_submit`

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

**Audit** round 2: faithful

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

**Audit** round 1: faithful, then none-needed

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-183"></a>

### H-PAY-SLIP-183 · Reset allocation

`defaulting` · trigger `api:hrms.payroll.doctype.salary_structure_assignment.salary_structure_assignment.SalaryStructureAssignment.set_payroll_cost_centers` · applies to Salary Structure Assignment · confidence high

Clear allocations first. Prefer employee payroll cost center and fall back to department payroll cost center when a department exists. Add one row at 100 percent if found, otherwise leave empty.

**Conditions**

- Prefer employee payroll cost center and fall back to department payroll cost center when a department exists.
- Add one row at 100 percent if found, otherwise leave empty.

**Steps**

1. Clear allocations first.
2. Prefer employee payroll cost center and fall back to department payroll cost center when a department exists.
3. Add one row at 100 percent if found, otherwise leave empty.

**Evidence** [salary_structure_assignment.py L224–231](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L224-L231) `SalaryStructureAssignment.set_payroll_cost_centers`; [salary_structure_assignment.py L233–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L233-L238) `SalaryStructureAssignment.get_payroll_cost_center`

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

Return false without a tax component. Look up the first company period containing the effective date inclusively. Return false if the date is at or before that period start, true otherwise including a missing period.

**Conditions**

- Return false without a tax component.
- Return false if the date is at or before that period start, true otherwise including a missing period.

**Steps**

1. Return false without a tax component.
2. Look up the first company period containing the effective date inclusively.
3. Return false if the date is at or before that period start, true otherwise including a missing period.

**Evidence** [salary_structure_assignment.py L542–551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L542-L551) `SalaryStructureAssignment.are_opening_entries_required`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`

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

**Audit** round 1: incomplete, then corrected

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

**Formula**

gross = sum of included nonstatistical earning defaults

**Evidence** [salary_structure_assignment.py L278–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L278-L297) `SalaryStructureAssignment.get_evaluated_components`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`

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

`calculation` · trigger `called-by:SalaryStructureAssignment.validate` · applies to Salary Structure Assignment · confidence high

Reset both values to zero if base or structure is falsy. Otherwise evaluate components and use 12 monthly, 26 fortnightly, 24 bimonthly, 52 weekly or 365 daily cycles, default 12. Annualize the full-cycle sum of earning defaults that are neither statistical nor excluded from totals for gross earnings. For cost also include defaults of excluded nonstatistical earnings and all nonstatistical employer contributions. Round each annual result at its own field precision.

**Conditions**

- Both base and structure must be truthy to compute annual values.

**Formula**

annual gross = round(gross × periods). Cost = round((gross + excluded earnings + employer contributions) × periods).

**Evidence** [salary_structure_assignment.py L317–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L317-L350) `SalaryStructureAssignment.calculate_ctc_and_gross`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`

**Tests cited** `TestSalaryStructureAssignment.test_ctc_and_annual_gross_exclude_statistical_and_include_employer`, `TestSalaryStructureAssignment.test_regional_ctc_hook_reaches_ctc_but_not_gross`, `TestSalaryStructureAssignment.test_ctc_reset_when_base_missing`, `TestSalaryStructureAssignment.test_do_not_include_in_total_earning_is_in_ctc_but_not_gross`, `TestSalaryStructureAssignment.test_ctc_for_timesheet_structure_evaluates_base_driven_components`

**Audit** round 1: faithful, then none-needed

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

**Evidence** [salary_structure_assignment.py L458–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L458-L474) `SalaryStructureAssignment._get_full_cycle_dates`; [payroll_entry.py L1625–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1625-L1634) `get_start_end_dates`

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

**Formula**

default = zero for false condition, rounded expression for active formula, fixed amount otherwise

**Evidence** [salary_structure_assignment.py L476–501](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L476-L501) `SalaryStructureAssignment._evaluate_component_table`; [salary_structure_assignment.py L525–540](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L525-L540) `SalaryStructureAssignment._evaluate_component_table`; [salary_structure_assignment.py L23–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L23-L37) `<module>`

**Tests cited** `TestSalaryStructureAssignment.test_get_evaluated_components_does_not_mutate_cached_structure`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_uncovered_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_custom_field`, `TestSalaryStructureAssignment.test_get_evaluated_components_uses_declared_field_defaults`

**Audit** round 1: faithful, then none-needed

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-196"></a>

### H-PAY-SLIP-196 · Structure on date

`integration` · trigger `called-by:EmployeeBenefitClaim.preview_salary_slip_and_fetch_current_month_benefit_amount` · applies to Salary Structure Assignment · confidence high

Return no value if employee or date is missing. Otherwise select one structure from submitted assignments for the employee effective by that date, newest effective date first. No match returns no value.

**Conditions**

- Return no value if employee or date is missing.
- Otherwise select one structure from submitted assignments for the employee effective by that date, newest effective date first.

**Steps**

1. Return no value if employee or date is missing.
2. Otherwise select one structure from submitted assignments for the employee effective by that date, newest effective date first.
3. No match returns no value.

**Evidence** [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-197"></a>

### H-PAY-SLIP-197 · Employee currency

`permission` · trigger `api:hrms.payroll.doctype.salary_structure_assignment.salary_structure_assignment.get_employee_currency` · applies to Salary Structure Assignment · confidence high

Require employee read access, then return the currency of the employee’s latest submitted assignment by effective date. No cutoff excludes future dates.

**Conditions**

- Require employee read access, then return the currency of the employee’s latest submitted assignment by effective date.

**Refused when**

- Employee read denial prevents lookup.
- Missing currency requires assigning a structure first.

**Evidence** [salary_structure_assignment.py L590–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L590-L605) `get_employee_currency`

**Tests cited** `TestSalaryStructureAssignment.test_employee_currency_ignores_draft_and_cancelled_assignments`

---

<a id="h-pay-slip-198"></a>

### H-PAY-SLIP-198 · Assignment link filters

`defaulting` · trigger `client` · applies to Salary Structure Assignment · confidence high

Filter employees by company and structures by company, submitted state and active Yes. Slabs must be submitted, enabled and match company and currency. Limit payable accounts to company liability leaves in assignment or company currency and cost centers to company leaves.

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

Only submitted assignments offer new Payroll Entry, cost breakdown and Classic slip preview. Send employee, company and assignment to the report. For preview send structure, employee and effective date as posting date with print and preview enabled and open a new window.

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-204"></a>

### H-PAY-SLIP-204 · Cost report admission

`permission` · trigger `report:Employee CTC Break-up` · applies to Salary Structure Assignment · confidence high

The linked report requires company, employee and assignment in the browser. Default company from the user, employee from the current employee and assignment to latest submitted for that employee unless already set during retrieval. The server requires employee and assignment read access and limits users outside System Manager, HR Manager and HR User to their own employee record.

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

**Audit** round 1: incomplete, then corrected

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-208"></a>

### H-PAY-SLIP-208 · Withholding status

`state` · trigger `validate, on_discard, called-by:_update_salary_withholdings` · applies to Salary Withholding · confidence high

Draft and cancelled document states give Draft and Cancelled respectively. A submitted record is Released if every cycle is released, including the empty case, otherwise Withheld. The update option writes directly instead of assigning in memory. Discard persists Cancelled.

**Conditions**

- A submitted record is Released if every cycle is released, including the empty case, otherwise Withheld.

**Steps**

1. Draft and cancelled document states give Draft and Cancelled respectively.
2. A submitted record is Released if every cycle is released, including the empty case, otherwise Withheld.
3. The update option writes directly instead of assigning in memory.
4. Discard persists Cancelled.

**Edge cases**

- All cycles satisfy the release test when the table is empty.

**Evidence** [salary_withholding.py L46–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L46-L60) `SalaryWithholding.set_status`; [salary_withholding.py L108–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L108-L109) `SalaryWithholding.on_discard`

**Tests cited** `TestSalaryWithholding.test_salary_withholding`, `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_status_on_discard`

**Audit** round 2: inaccurate

---

<a id="h-pay-slip-209"></a>

### H-PAY-SLIP-209 · Withholding end

`calculation` · trigger `called-by:SalaryWithholding.set_withholding_cycles_and_to_date` · applies to Salary Withholding · confidence high

When rebuilding withholding cycles, first reject an integer count above 366. For the end date, convert the requested count to an integer and use one if that result is falsy. Advance the start by one month per Monthly cycle, two months per Bimonthly cycle, 14 days per Fortnightly, 7 per Weekly or one per Daily. Subtract one day to obtain the inclusive end.

**Conditions**

- A supported frequency is required and the integer count cannot exceed 366.

**Refused when**

- An integer count above 366 requires reducing the number of cycles.
- An unsupported or empty resolved frequency supplies no interval arguments and prevents end-date calculation.

**Formula**

end = start + combined frequency interval − one day

**Evidence** [salary_withholding.py L91–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L91-L95) `SalaryWithholding.get_to_date`; [salary_withholding.py L97–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L97-L106) `SalaryWithholding.get_frequency_kwargs`; [salary_withholding.py L63–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L63-L72) `SalaryWithholding.set_withholding_cycles_and_to_date`

**Tests cited** `TestSalaryWithholding.test_set_withholding_cycles_and_to_date`

---

<a id="h-pay-slip-210"></a>

### H-PAY-SLIP-210 · Rebuild withholding schedule

`automation` · trigger `api:hrms.payroll.doctype.salary_withholding.salary_withholding.SalaryWithholding.set_withholding_cycles_and_to_date` · applies to Salary Withholding · confidence high

After the count check set the overall end and clear cycles. Initialize both cursors at start. While the end cursor precedes the overall end, compute one interval from the start cursor less one day, append an unreleased inclusive cycle and move start to the next day. No clipping occurs. A single daily interval produces no rows.

**Conditions**

- After the count check set the overall end and clear cycles.
- Initialize both cursors at start.
- While the end cursor precedes the overall end, compute one interval from the start cursor less one day, append an unreleased inclusive cycle and move start to the next day.

**Steps**

1. After the count check set the overall end and clear cycles.
2. Initialize both cursors at start.
3. While the end cursor precedes the overall end, compute one interval from the start cursor less one day, append an unreleased inclusive cycle and move start to the next day.
4. No clipping occurs.
5. A single daily interval produces no rows.

**Refused when**

- An integer count above 366 requires reducing the number of cycles.

**Edge cases**

- A one-day interval fails the initial strict comparison, leaving the cycle table empty.

**Evidence** [salary_withholding.py L62–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L62-L89) `SalaryWithholding.set_withholding_cycles_and_to_date`

**Tests cited** `TestSalaryWithholding.test_set_withholding_cycles_and_to_date`

**Audit** round 1: faithful, then none-needed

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

When the payroll entry requests withheld salaries and the payment total after loan deductions is positive, set the journal link on cycles named by the supplied slips to the bank entry. The link update leaves release flags unchanged.

**Conditions**

- When the payroll entry requests withheld salaries and the payment total after loan deductions is positive, bulk set the journal link on cycles named by the supplied slips to the bank entry.

**Steps**

1. When the payroll entry requests withheld salaries and the payment total after loan deductions is positive, bulk set the journal link on cycles named by the supplied slips to the bank entry.
2. No release flag is changed here.

**Evidence** [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [payroll_entry.py L1094–1108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1094-L1108) `PayrollEntry.make_bank_entry`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`

**Audit** round 2: incomplete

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

**Evidence** [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`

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

**Evidence** [salary_withholding.js L4–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.js#L4-L34) `<module>`

---

<a id="h-pay-slip-217"></a>

### H-PAY-SLIP-217 · Employee sequence

`naming` · trigger `autoname` · applies to Salary Slip · confidence high

Unless a Salary Slip Property Setter for autoname exists, allocate a name under the Sal Slip prefix and employee separated by slashes with a five-digit series. With an override leave naming to the framework.

**Conditions**

- Unless a Salary Slip Property Setter for autoname exists, allocate a name under the Sal Slip prefix and employee separated by slashes with a five-digit series.
- With an override leave naming to the framework.

**Evidence** [salary_slip.py L84–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L84-L85) `SalarySlip.default_series`; [salary_slip.py L87–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L87-L89) `SalarySlip.autoname`; [salary_slip.py L92–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L92-L99) `SalarySlip.has_custom_naming_series`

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

**Evidence** [salary_slip.py L118–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L118-L119) `SalarySlip.payroll_period`; [salary_slip.py L171–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L171-L172) `SalarySlip.validate`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`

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

**Evidence** [salary_slip.py L135–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L157) `SalarySlip.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [salary_slip.py L358–365](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L358-L365) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L2522–2541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2541) `SalarySlip.add_leave_balances`; [salary_slip.py L159–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L159-L172) `SalarySlip.validate`

**Tests cited** `TestSalarySlip.test_employee_status_inactive`, `TestSalarySlip.test_year_to_date_computation`, `TestSalarySlip.test_component_wise_year_to_date_computation`, `TestSalarySlip.test_leave_details`

**Audit** round 1: incomplete, then corrected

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

---

<a id="h-pay-slip-222"></a>

### H-PAY-SLIP-222 · Match a withholding cycle

`defaulting` · trigger `validate` · applies to Salary Slip · confidence high

Join submitted cycles to parents by name and require exact start and end and release flag different from one. Filter by employee when supplied. Set both links from the first match. With no match clear the parent only, leaving the cycle field untouched.

**Conditions**

- Join submitted cycles to parents by name and require exact start and end and release flag different from one.
- Filter by employee when supplied.
- Set both links from the first match.
- With no match clear the parent only, leaving the cycle field untouched.

**Steps**

1. Join submitted cycles to parents by name and require exact start and end and release flag different from one.
2. Filter by employee when supplied.
3. Set both links from the first match.
4. With no match clear the parent only, leaving the cycle field untouched.

**Evidence** [salary_slip.py L174–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L174-L180) `SalarySlip.check_salary_withholding`; [payroll_entry.py L1956–1986](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1956-L1986) `get_salary_withholdings`

**Tests cited** `TestSalaryWithholding.test_salary_withholding`

---

<a id="h-pay-slip-223"></a>

### H-PAY-SLIP-223 · Status precedence

`state` · trigger `validate` · applies to Salary Slip · confidence high

Cancelled document state wins. Otherwise a withholding link produces Withheld even on drafts. Without it, draft and submitted states produce Draft and Submitted respectively.

**Conditions**

- Otherwise a withholding link produces Withheld even on drafts.
- Without it, draft and submitted states produce Draft and Submitted respectively.

**Steps**

1. Cancelled document state wins.
2. Otherwise a withholding link produces Withheld even on drafts.
3. Without it, draft and submitted states produce Draft and Submitted respectively.

**Evidence** [salary_slip.py L290–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L290-L299) `SalarySlip.get_status`

**Tests cited** `TestSalaryWithholding.test_salary_withholding`

---

<a id="h-pay-slip-224"></a>

### H-PAY-SLIP-224 · Employment and period validity

`validation` · trigger `validate` · applies to Salary Slip · confidence high

Validation checks date order only when both endpoints are supplied and permits equality. A joining date is mandatory. Before deriving dates from frequency, the slip rejects an end before joining and, when relief is known, a start after relief. In those employment comparisons an absent endpoint resolves to today, even though the ordering check skipped it.

**Conditions**

- Ordering requires both dates.
- Employment checks require joining, and the upper bound applies only for a known relieving date.

**Refused when**

- An end before the start requires correcting the interval.
- Missing joining date requires employee setup.
- Joining after the slip end prevents payment.
- Relief before the slip start prevents payment.

**Evidence** [salary_slip.py L301–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L301-L313) `SalarySlip.validate_dates`; [document.py L2272–2293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2293) `Document.validate_from_to_dates`; [salary_slip.py L139–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L139-L143) `SalarySlip.validate`; [data.py L340–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L342) `date_diff`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Audit** round 1: incomplete, then corrected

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

**Porting notes**

- There is no lock around the existence test.

**Evidence** [salary_slip.py L318–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L318-L341) `SalarySlip.check_existing`

---

<a id="h-pay-slip-226"></a>

### H-PAY-SLIP-226 · Duplicate timesheet

`validation` · trigger `validate` · applies to Salary Slip · confidence medium

In timesheet mode inspect each referenced Timesheet status instead of testing the period. Only Payrolled triggers this guard.

**Conditions**

- In timesheet mode inspect each referenced Timesheet status instead of testing the period.
- Only Payrolled triggers this guard.

**Refused when**

- A Payrolled timesheet is identified as already paid.

**Open questions**

- Does a separate installation ever set Payrolled? The bundled timesheet handler sets Payslip or Completed when linked.

**Evidence** [salary_slip.py L342–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L342-L349) `SalarySlip.check_existing`; [salary_slip.py L318–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L318-L320) `SalarySlip.check_existing`

**Audit** round 2: faithful

---

<a id="h-pay-slip-227"></a>

### H-PAY-SLIP-227 · Derive slip dates

`defaulting` · trigger `called-by:SalarySlip.get_date_details` · applies to Salary Slip · confidence high

Validation, employee detail loading and structure processing request dates only for a truthy frequency. A supplied end leaves both dates untouched. Otherwise the helper uses start or posting date and replaces both dates. For Monthly or Bimonthly it advances fiscal-year start by the input month minus the fiscal start month, adding 12 to a negative offset, and uses the calendar month end. For Bimonthly through day 15 it ends on day 15, otherwise it starts on day 16. Weekly and Fortnightly add 6 and 13 days respectively, and Daily keeps the same date. Only the underlying date helper accepts an empty string as monthly.

**Conditions**

- Slip callers require a frequency and the date setter requires a missing end.
- The employee detail path also requires an employee.
- Month-based calculations require a fiscal year start.

**Refused when**

- Missing fiscal year start prevents deriving month details.

**Evidence** [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [payroll_entry.py L1605–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1634) `get_start_end_dates`; [payroll_entry.py L1662–1687](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1662-L1687) `get_month_details`; [salary_slip.py L142–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L142-L143) `SalarySlip.validate`; [salary_slip.py L360–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L368) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L2370–2373](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2373) `SalarySlip.process_salary_structure`

**Tests cited** `TestSalarySlip.test_payroll_frequency`

**Audit** round 1: inaccurate, then corrected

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

**Evidence** [salary_slip.py L389–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L389-L409) `SalarySlip.set_time_sheet`; [salary_slip.py L360–384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L384) `SalarySlip.get_emp_and_working_day_details`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-230"></a>

### H-PAY-SLIP-230 · Choose active structure

`integration` · trigger `validate` · applies to Salary Slip · confidence high

Choose the newest submitted employee assignment to a submitted active Yes structure effective by at least one of start, end or joining date. Require matching frequency only if supplied outside timesheet mode. On failure clear structure and notify without raising here.

**Conditions**

- Require matching frequency only if supplied outside timesheet mode.
- On failure clear structure and notify without raising here.

**Steps**

1. Choose the newest submitted employee assignment to a submitted active Yes structure effective by at least one of start, end or joining date.
2. Require matching frequency only if supplied outside timesheet mode.
3. On failure clear structure and notify without raising here.

**Evidence** [salary_slip.py L411–451](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L411-L451) `SalarySlip.check_sal_struct`

**Tests cited** `TestSalarySlip.test_payroll_frequency`

---

<a id="h-pay-slip-231"></a>

### H-PAY-SLIP-231 · Bind effective assignment

`integration` · trigger `validate` · applies to Salary Slip · confidence high

Fetch all fields of the latest submitted assignment matching employee and selected structure effective on or before actual start. This separate query can fail even after structure selection.

**Conditions**

- Fetch all fields of the latest submitted assignment matching employee and selected structure effective on or before actual start.
- This separate query can fail even after structure selection.

**Steps**

1. Fetch all fields of the latest submitted assignment matching employee and selected structure effective on or before actual start.
2. This separate query can fail even after structure selection.

**Refused when**

- No match requires assignment no later than actual start.

**Evidence** [salary_slip.py L896–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L896-L918) `SalarySlip.set_salary_structure_assignment`

---

<a id="h-pay-slip-232"></a>

### H-PAY-SLIP-232 · Hourly pay

`calculation` · trigger `called-by:SalarySlip.get_emp_and_working_day_details` · applies to Salary Slip · confidence high

When employee detail loading finds a structure and the assignment enables timesheet pay, it rebuilds the sheet list before calculating wages. Float-convert the configured hourly rate and multiply by the exchange rate for the base rate. Sum sheet hours with missing values as zero and send wage value to the earning updater without explicit rounding.

**Conditions**

- Employee, matching structure and timesheet mode are required on this path.

**Formula**

wages = hourly rate × total hours

**Evidence** [salary_slip.py L453–459](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L453-L459) `SalarySlip.add_timesheet_earning_component`; [salary_slip.py L360–384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L384) `SalarySlip.get_emp_and_working_day_details`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-233"></a>

### H-PAY-SLIP-233 · Hourly row precedence

`state` · trigger `called-by:SalarySlip.add_timesheet_earning_component` · applies to Salary Slip · confidence high

When employee detail loading finds a structure and the assignment enables timesheet pay, it rebuilds the sheet list before calculating wages. Replace only the first matching earning amount with the supplied value. If none exists load component metadata and use hourly rate times total hours for both amount and default, independently of the argument.

**Conditions**

- Employee, matching structure and timesheet mode are required on this path.

**Evidence** [salary_slip.py L461–478](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L461-L478) `SalarySlip.add_earning_for_hourly_wages`; [salary_slip.py L360–384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L360-L384) `SalarySlip.get_emp_and_working_day_details`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`; [salary_slip.py L453–459](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L453-L459) `SalarySlip.add_timesheet_earning_component`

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

**Audit** round 1: faithful, then none-needed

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

`defaulting` · trigger `validate` · applies to Salary Slip · confidence high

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

**Evidence** [salary_slip.py L525–551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L525-L551) `SalarySlip.get_working_days_details`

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

- Absence deductions may take the payment count below zero.

**Formula**

positive branch payment = preliminary − unpaid − applicable absences − applicable unmarked − applicable half-absence adjustment

**Evidence** [salary_slip.py L553–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_attendance`, `TestSalarySlip.test_payment_days_considering_half_days_unmarked_as_absent`, `TestSalarySlip.test_payment_days_considering_half_days_unmarked_as_present`, `TestSalarySlip.test_consider_marked_attendance_on_holidays_with_unmarked_attendance`, `TestSalarySlip.test_payment_days`

---

<a id="h-pay-slip-238"></a>

### H-PAY-SLIP-238 · Reinstate corrected days

`validation` · trigger `validate` · applies to Salary Slip · confidence high

For strictly positive corrected days sum reversal days on submitted corrections for this employee joined to slips matching both dates exactly, default zero. No slip status constraint applies. Add the requested days only on exact agreement without an upper clamp.

**Conditions**

- For strictly positive corrected days sum reversal days on submitted corrections for this employee joined to slips matching both dates exactly, default zero.
- Add the requested days only on exact agreement without an upper clamp.

**Refused when**

- A mismatch reports requested and recorded days for that employee and period.

**Evidence** [salary_slip.py L581–583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L581-L583) `SalarySlip.get_working_days_details`; [salary_slip.py L2755–2783](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2755-L2783) `verify_lwp_days_corrected`

**Tests cited** `TestArrear.test_arrear_calculation`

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
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `payroll_based_on` selects the calculation.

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

**Audit** round 1: faithful, then none-needed

---
