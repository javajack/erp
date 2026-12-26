---
title: "H-REST: rules 001 to 120"
description: "Rule catalogue for India payroll rules, APIs, setup and hooks, part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [India payroll rules, APIs, setup and hooks](/kb/hr/h-rest/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-rest-001"></a>

### H-REST-001 · Refresh cached resources after commit

`automation` · trigger `called-by:refetch_resource` · applies to HRMS · confidence high

Publish the real-time event `hrms:refetch_resource` after commit with the supplied string or list as `cache_key`. Target the supplied user or, if falsey, the session user.

**Edge cases**

- Callers publish these keys: `hrms:employee` (to the employee user), `hrms:attendance_calendar_events`, `hrms:my_claims` and `hrms:team_claims`, `hrms:notifications`, `hrms:my_attendance_requests` and `hrms:team_attendance_requests`, `hrms:my_shift_requests` and `hrms:team_shift_requests`, `hrms:employee_advance_balance`, and `hrms:my_leaves` and `hrms:team_leaves`. A team key is sent without a user, so it reaches only the session user.

**Evidence** [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`; [employee_master.py L94–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L94-L94) `publish_update`; [attendance.py L257–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L257-L257) `Attendance.publish_update`; [expense_claim.py L190–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L190-L193) `ExpenseClaim.publish_update`; [pwa_notification.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L11-L11) `PWANotification.on_update`; [attendance_request.py L376–377](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L376-L377) `AttendanceRequest.publish_update`; [shift_request.py L36–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L36-L39) `ShiftRequest.publish_update`; [employee_advance.py L77–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L77-L77) `EmployeeAdvance.publish_update`; [leave_application.py L153–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L153-L154) `LeaveApplication.publish_update`

---

<a id="h-rest-002"></a>

### H-REST-002 · Choose payroll region

`defaulting` · trigger `called-by:allow_regional` · applies to HRMS · confidence high

Use the supplied company or the local company flag. If either supplies a company, return its cached country directly, even if blank. Otherwise prefer the country flag and finally the country in System Settings.

**Conditions**

- A company takes precedence over either country default.

**Settings**

- System Settings `country` is the last fallback.

**Evidence** [__init__.py L18–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L18-L30) `get_region`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`

---

<a id="h-rest-003"></a>

### H-REST-003 · Dispatch a regional function

`integration` · trigger `called-by:allow_regional` · applies to HRMS · confidence high

Resolve the region at invocation without passing a company, using [H-REST-002](/kb/rules/h-rest-1/#h-rest-002). Look up the original module and function name together under that region in `regional_overrides`. Call the last registered target with all original arguments and return its result. Without regional entries or a matching path, call the original instead.

**Conditions**

- The function has the regional decorator.

**Evidence** [__init__.py L33–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L33-L54) `allow_regional`; [__init__.py L44–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L44-L52) `allow_regional.caller`; [__init__.py L145–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L145-L153) `allow_regional.caller`

---

<a id="h-rest-004"></a>

### H-REST-004 · Route Indian payroll calls

`integration` · trigger `called-by:hrms.hr.utils` · applies to HRMS · India-specific · confidence high

Register the India implementations of annual house rent allowance (HRA), rental period relief and marginal tax relief against the corresponding HR utilities. These utilities use the ERPNext regional decorator. Without an override the rent calls yield empty mappings and marginal relief yields null.

**Conditions**

- The resolved region must be India and the corresponding override must win dispatch.

**Evidence** [hooks.py L317–323](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L317-L323) `<module>`; [utils.py L767–771](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L767-L771) `calculate_annual_eligible_hra_exemption`; [utils.py L774–778](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L774-L778) `calculate_hra_exemption_for_period`; [utils.py L781–785](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L781-L785) `calculate_tax_with_marginal_relief`

---

<a id="h-rest-005"></a>

### H-REST-005 · Install Indian payroll extensions

`automation` · trigger `on_update` · applies to Company · India-specific · confidence high

On Company update with the country change flag set, call the country setup before salary component creation. India creates custom fields with updates enabled by default, then report access and then the gratuity rule. Its removal routine calls custom field deletion only.

**Conditions**

- The `country_change` flag is set. ERPNext sets it when the country of an existing company changes, and also when a company with no accounts gets its default accounts created (unless `ignore_chart_of_accounts` is set). The company country is India.

**Refused when**

- The country dispatcher ignores import errors but logs other setup failures and reports the country and error.

**Edge cases**

- Removal through this routine deletes only the custom field definitions; the report role assignment and the gratuity rule remain.

**Evidence** [setup.py L11–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L11-L14) `setup`; [setup.py L22–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L22-L24) `make_custom_fields`; [setup.py L17–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L17-L19) `uninstall`; [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [company.py L41–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L41-L51) `run_regional_setup`; [hooks.py L182–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L182-L189) `<module>`; [company.py L441–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L441-L452) `Company.on_update`; [company.py L699–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L699-L703) `Company.check_country_change`

---

<a id="h-rest-006"></a>

### H-REST-006 · Indian deduction and banking fields

`data-model` · trigger `called-by:setup` · applies to Employee, Salary Component · India-specific · confidence high

Add the untranslated `component_type` selector after Salary Component description for deductions only. Allow blank, Provident Fund, Additional Provident Fund, Provident Fund Loan and Professional Tax. On Employee add a column after `bank_ac_no`, then print-hidden `ifsc_code` and `micr_code` shown for Bank salary mode only. Put print-hidden `pan_number` after `payroll_cost_center`, then `provident_fund_account`. All four data fields suppress translation.

**Conditions**

- India fields are installed. The selector requires Deduction and the bank fields require Bank for display.

**Evidence** [setup.py L27–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L27-L81) `get_custom_fields`

---

<a id="h-rest-007"></a>

### H-REST-007 · Indian rent configuration and declaration fields

`data-model` · trigger `called-by:setup` · applies to Company, Employee Tax Exemption Declaration · India-specific · confidence high

After the Company payroll payable default add a collapsible group of Salary Component links for basic pay, HRA and, after a column break, arrears. After declaration rows add monthly rent as currency. When rent is present show the metro checkbox and read-only structure HRA, then a column break and read-only annual and monthly exemptions, all amounts in currency fields.

**Conditions**

- India fields are installed. Declaration details depend on `monthly_house_rent`.

**Evidence** [setup.py L82–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L82-L167) `get_custom_fields`

---

<a id="h-rest-008"></a>

### H-REST-008 · Indian rent proof and tax limit fields

`data-model` · trigger `called-by:setup` · applies to Employee Tax Exemption Proof Submission, Income Tax Slab · India-specific · confidence high

After proof rows add a currency field for rent paid. Only when populated show the metro flag, rental start and end, a column break and read-only currency values for monthly rent, monthly exemption and total eligible relief. Add the currency threshold `marginal_relief_limit` after `column_break_pdmy` on Income Tax Slab, visible only for INR with `tax_relief_limit` greater than zero.

**Conditions**

- India fields are installed. Proof details depend on `house_rent_payment_amount`. Slab visibility requires positive relief and INR.

**Evidence** [setup.py L168–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L168-L243) `get_custom_fields`

---

<a id="h-rest-009"></a>

### H-REST-009 · Give access to Income Tax Deductions

`permission` · trigger `called-by:setup` · applies to Custom Role · India-specific · confidence high

Insert a Custom Role for Income Tax Deductions with HR User, HR Manager and Employee, bypassing insert permissions. Leave an existing report assignment unchanged.

**Conditions**

- No Custom Role exists for this report.

**Evidence** [setup.py L246–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L246-L255) `add_custom_roles_for_reports`

---

<a id="h-rest-010"></a>

### H-REST-010 · Seed Indian gratuity

`defaulting` · trigger `called-by:setup` · applies to Gratuity Rule · India-specific · confidence high

Create Indian Standard Gratuity Rule using the current slab, rounded work experience and a five-year minimum. Set both year bounds to zero on the single row and its earnings fraction to 15 / 26. Skip permission and mandatory checks.

**Conditions**

- Gratuity Rule is defined and the named rule does not exist. Otherwise skip creation.

**Edge cases**

- The rule is inserted without any applicable earnings component, and mandatory checks are skipped, so the components have to be added before it can produce an amount.

**Evidence** [setup.py L258–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L258-L281) `create_gratuity_rule_for_india`

---

<a id="h-rest-011"></a>

### H-REST-011 · Seed UAE contract gratuities

`defaulting` · trigger `called-by:setup` · applies to Gratuity Rule · confidence high

UAE setup inserts limited contract, unlimited termination and unlimited resignation rules in that order, ignoring duplicates, permissions and mandatory checks. All use exact completed years and a one-year minimum. Limited sums prior slabs and both unlimited rules use the current slab. Limited and termination store lower bound, upper bound and earnings fraction triples (0, 1, 0), (1, 5, 21/30), (5, 0, 1). Resignation stores (0, 1, 0), (1, 3, 1/3 × 21/30), (3, 5, 2/3 × 21/30), (5, 0, 21/30).

**Conditions**

- UAE setup runs through regional country setup: on a Company country change, or once for each distinct Company country by the post-installation patch of [H-REST-092](/kb/rules/h-rest-1/#h-rest-092).

**Edge cases**

- Gratuity Rule requires `applicable_earnings_component`, but the seeded records carry none and are inserted with mandatory checks ignored, so no earnings component is configured by this seeding.
- A rule that already exists under the same name is left as it is.

**Evidence** [setup.py L11–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/united_arab_emirates/setup.py#L11-L15) `create_gratuity_rules_for_uae`; [setup.py L7–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/united_arab_emirates/setup.py#L7-L8) `setup`; [setup.py L18–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/united_arab_emirates/setup.py#L18-L57) `get_gratuity_rules`; [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [create_country_fixtures.py L6–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/post_install/create_country_fixtures.py#L6-L9) `execute`; [gratuity_rule.json L39–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L39-L46) `<module>`

---

<a id="h-rest-012"></a>

### H-REST-012 · Require both pay components

`validation` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

For annual Indian rent relief look up basic and HRA components together by document company. Stop before assignment selection if either is falsey. Otherwise start both pay totals and both exemptions at zero.

**Conditions**

- The annual routine runs for a rent declaration or a proof with normalized monthly rent.

**Settings**

- Company `basic_component` and `hra_component` identify the salary rows.

**Refused when**

- When either component is missing, direct the user to configure both on the linked Company.

**Evidence** [utils.py L11–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L11-L26) `calculate_annual_eligible_hra_exemption`

---

<a id="h-rest-013"></a>

### H-REST-013 · Select effective salary assignments

`validation` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

Read all submitted assignments for this employee starting within the inclusive payroll period, ordered by start ascending. If empty or the earliest starts after the period start, prepend the most recent submitted earlier assignment, if present, using descending start and limit one. Clamp every start in memory to at least the period start and collect the resulting dates in order.

**Conditions**

- Both components exist. Missing assignments block only `docstatus` equal to 1.

**Refused when**

- If no assignment remains at submission, require a submitted salary structure before submitting this document.

**Edge cases**

- Other document states can proceed with an empty list. No company filter or tie breaker is specified.

**Evidence** [utils.py L25–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L25-L37) `calculate_annual_eligible_hra_exemption`; [utils.py L677–701](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L677-L701) `get_salary_assignments`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_multiple_assignments`

---

<a id="h-rest-014"></a>

### H-REST-014 · Partition earnings by effective dates

`calculation` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

For each assignment check for Salary Detail with that structure as parent, Salary Structure as parent type, earnings as parent field and the configured HRA component. Skip both pay amounts if absent. Otherwise preview the components, read the structure payroll frequency and add the scaled basic and HRA separately over the inclusive interval.

**Conditions**

- The structure has an HRA earning. The next start comes from all assignments, including skipped structures.

**Edge cases**

- Equal starts can produce an end before the start. No clipping beyond the initial start adjustment occurs.

**Formula**

The interval ends one day before the next clamped start, falling back to payroll period end for a missing next index or falsey end. Each total sums the corresponding scaled previews.

**Evidence** [utils.py L39–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L39-L54) `calculate_annual_eligible_hra_exemption`; [utils.py L79–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L79-L88) `has_hra_component`; [utils.py L91–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L91-L103) `get_end_date_for_assignment`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_multiple_assignments`

---

<a id="h-rest-015"></a>

### H-REST-015 · Read earnings from a preview

`calculation` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence medium

Create a cached Salary Slip mapping without child tables for the structure, mapping total earnings to gross pay, name to structure and retaining currency. Bypass mapping permissions but check Employee read access when supplied. Set employee and supplied posting date to use the effective start, run date details if frequency exists, load employee data, compute working days in preview mode without a corrected leave value and compute net pay. Read the resulting earnings in order. In preview mode total working days and payment days both equal the calendar days of the slip period, and holidays, attendance, leave without pay and joining or relieving dates do not reduce them. The slip period is derived from the frequency and the posting date, so the amounts are those of one full period at the effective start.

**Conditions**

- An HRA-bearing assignment requests a preview with `for_preview` equal to 1.

**Steps**

1. Initialize both amounts to zero.
2. Replace basic on a matching component, otherwise replace HRA on its match.
3. Return once both are truthy or after exhausting the rows.

**Refused when**

- The preview refuses a supplied employee when the caller lacks read permission.

**Edge cases**

- Equal component identifiers favor basic. Zero does not stop the scan.

**Open questions**

- The component amounts follow the Salary Slip computation of the assignment base, formulas and rounding, which belongs to the payroll package and is not restated here.

**Formula**

Each result is the last matching earning amount visited, initially zero.

**Evidence** [utils.py L106–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L106-L123) `get_component_amt_from_salary_slip`; [salary_structure.py L371–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L419) `_make_salary_slip`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_multiple_assignments`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_submitted_by_employee`

---

<a id="h-rest-016"></a>

### H-REST-016 · Scale each component by frequency

`calculation` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

Use calendar days including both endpoints for Daily, complete groups of seven days for Weekly and complete groups of fourteen for Fortnightly, flooring the group count even for negative intervals. Monthly counts endpoint months inclusively irrespective of day. Bimonthly takes half that count without flooring. Multiply the preview amount by this factor without currency conversion or rounding.

**Conditions**

- The caller supplies a frequency, preview amount and both effective dates.

**Refused when**

- An empty or unrecognized payroll frequency makes the accumulation fail.

**Edge cases**

- A frequency that is empty or not one of the five listed returns no number, and adding it to the running total raises an error that stops the rent calculation.
- An end date before the start date gives a zero or negative day or month count, so the component can be subtracted from the total.

**Formula**

Days = end minus start in days + 1. Months = 12 × year difference + month number difference + 1. Pay = amount × days, floor(days / 7) × amount, floor(days / 14) × amount, months × amount or months / 2 × amount respectively.

**Evidence** [utils.py L145–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L145-L157) `get_component_pay`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `date_diff`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`; [utils.py L50–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L50-L54) `calculate_annual_eligible_hra_exemption`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_daily_payroll_frequency`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_weekly_payroll_frequency`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_fortnightly_payroll_frequency`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_bimonthly_payroll_frequency`

---

<a id="h-rest-017"></a>

### H-REST-017 · Find the least annual allowance

`calculation` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

Compare actual annual HRA, annualized rent less a tenth of annual basic and a location-dependent portion of annual basic. Use half of basic for a truthy metro flag and two fifths otherwise. Convert the two terms of the rent difference separately to floating point after multiplication, stripping commas on strings and substituting zero on conversion failure. This calculation ignores its structure argument and does not round or clamp the minimum.

**Conditions**

- The annual caller has nonzero HRA and monthly rent.

**Formula**

Exemption = minimum of annual HRA, float(monthly rent × 12) − float(annual basic × 0.1), and annual basic × (0.5 for metro or 0.4 otherwise).

**Evidence** [utils.py L126–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L126-L142) `calculate_hra_exemption`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`

---

<a id="h-rest-018"></a>

### H-REST-018 · Return annual and monthly eligibility

`calculation` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

If total HRA and monthly rent are both truthy, calculate the minimum in [H-REST-017](/kb/rules/h-rest-1/#h-rest-017) using total basic, total HRA, monthly rent and metro flag, passing the last iterated structure. Retain only a positive result and divide it by 12 for monthly eligibility without rounding. Return `hra_amount`, `annual_exemption` and `monthly_exemption` even when both exemptions stay zero.

**Conditions**

- Both inputs must be truthy for calculation. Only a positive annual exemption produces a monthly amount.

**Formula**

Monthly eligibility = positive annual eligibility / 12, otherwise zero.

**Evidence** [utils.py L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L23-L23) `calculate_annual_eligible_hra_exemption`; [utils.py L56–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L56-L76) `calculate_annual_eligible_hra_exemption`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_multiple_assignments`

---

<a id="h-rest-019"></a>

### H-REST-019 · Require both rental dates

`validation` · trigger `called-by:calculate_hra_exemption_for_period` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

A proof with a truthy rent payment must supply both rental endpoints before period relief can be computed. With no payment the routine skips date validation.

**Conditions**

- The rent payment is truthy.

**Refused when**

- If either rental date is missing, ask the user for the rental dates.

**Evidence** [utils.py L160–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L160-L162) `validate_house_rent_dates`; [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `calculate_hra_exemption_for_period`

---

<a id="h-rest-020"></a>

### H-REST-020 · Require fifteen inclusive days

`validation` · trigger `called-by:calculate_hra_exemption_for_period` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

Subtract rental start from rental end in calendar days. Reject a difference below 14, including reversed dates. Exactly 14 passes because the interval includes both endpoints.

**Conditions**

- Rent paid is truthy and both dates are present.

**Refused when**

- For a shorter interval tell the user the rental must span at least 15 days.

**Evidence** [utils.py L164–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L164-L165) `validate_house_rent_dates`; [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `calculate_hra_exemption_for_period`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `date_diff`

---

<a id="h-rest-021"></a>

### H-REST-021 · Detect rental endpoints already claimed

`validation` · trigger `called-by:calculate_hra_exemption_for_period` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

Fetch names of submitted proofs for the same employee and payroll period if either stored endpoint falls inside the proposed range, including equality. Continue if no name matches. No order, limit or current-name exclusion is specified.

**Conditions**

- Rent paid is truthy and dates pass the preceding checks.

**Refused when**

- Any match blocks relief and identifies the first matching proof as overlapping.

**Edge cases**

- A stored interval strictly surrounding the proposed one escapes this test.
- The separate document uniqueness check in [H-REST-194](/kb/rules/h-rest-2/#h-rest-194) can still reject the proof after the rent calculation.

**Porting notes**

- No locking accompanies the overlap query.

**Evidence** [utils.py L167–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L167-L183) `validate_house_rent_dates`; [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `calculate_hra_exemption_for_period`

---

<a id="h-rest-022"></a>

### H-REST-022 · Normalize rent and prorate relief

`calculation` · trigger `called-by:EmployeeTaxExemptionProofSubmission.calculate_hra_exemption (during validate, India override of calculate_hra_exemption_for_period)` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

For a truthy rent payment (`house_rent_payment_amount`, the rent for the whole rental period) the routine validates the rental dates, then converts the inclusive number of rental days into months of 30 days, rounded to the nearest half month with ties going to the even number of half months. The payment divided by this factor is written to `monthly_house_rent`, and the annual relief calculation ([H-REST-012](/kb/rules/h-rest-1/#h-rest-012) to [H-REST-018](/kb/rules/h-rest-1/#h-rest-018)) then runs on the document. The returned mapping is that result extended with `monthly_house_rent` and `total_eligible_hra_exemption`, which is the unrounded monthly exemption multiplied by the factor. Without a payment nothing is returned and no dates are checked.

**Conditions**

- The India override is selected ([H-REST-002](/kb/rules/h-rest-1/#h-rest-002) to [H-REST-004](/kb/rules/h-rest-1/#h-rest-004)).
- The proof carries a truthy `house_rent_payment_amount`; the caller and this routine both test it.
- Rental dates pass the checks of [H-REST-019](/kb/rules/h-rest-1/#h-rest-019) to [H-REST-021](/kb/rules/h-rest-1/#h-rest-021). A falsey monthly exemption leaves the eligible total zero.

**Edge cases**

- Because the dates must span at least 15 days the factor is never less than half a month.
- The sign of the rent payment is not checked here.
- The caller rounds each output to its field precision afterwards ([H-REST-024](/kb/rules/h-rest-1/#h-rest-024) and [H-REST-025](/kb/rules/h-rest-1/#h-rest-025)).

**Formula**

Factor = round to nearest integer with even ties (inclusive days / 30 × 2), then divide by 2. Total eligible = monthly exemption × factor if present, else zero.

**Evidence** [utils.py L186–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L204) `calculate_hra_exemption_for_period`; [employee_tax_exemption_proof_submission.py L38–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L38-L43) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`; [utils.py L164–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L164-L165) `validate_house_rent_dates`

**Tests cited** `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`

---

<a id="h-rest-023"></a>

### H-REST-023 · Cap Indian tax before surcharges

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Income Tax Slab · India-specific · confidence high

The slab caller returns two zeros at or below the relief threshold. Above it, compute base tax first. With a truthy marginal limit and earnings strictly between the thresholds, reduce tax to the excess above the lower threshold only if smaller. Otherwise return tax unchanged. The caller adopts a truthy result before surcharge and other charges and returns final tax and the combined charges.

**Conditions**

- India dispatch applies. The upper limit must be truthy and both comparisons strict. Excess must be below tax for a reduction.
- The India override is selected ([H-REST-002](/kb/rules/h-rest-1/#h-rest-002) to [H-REST-004](/kb/rules/h-rest-1/#h-rest-004)); otherwise no relief is applied.

**Steps**

1. Use [H-REST-205](/kb/rules/h-rest-2/#h-rest-205) for base tax and [H-REST-206](/kb/rules/h-rest-2/#h-rest-206) for subsequent charges.

**Settings**

- Income Tax Slab `tax_relief_limit` and `marginal_relief_limit` define the open interval.

**Edge cases**

- Comparisons in the override default falsey limits to zero but subtraction uses the original lower field. No currency guard is applied here.

**Formula**

Inside the open interval, tax = min(base tax, annual taxable earnings − relief limit). No rounding occurs here.

**Evidence** [utils.py L207–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L207-L222) `calculate_tax_with_marginal_relief`; [income_tax_slab.py L22–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L22-L43) `calculate_tax_by_tax_slab`

**Tests cited** `TestSalarySlip.test_tax_payable_with_tax_relief_and_marginal_relief_limits`

---

<a id="h-rest-024"></a>

### H-REST-024 · Apply relief to document totals

`state` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

During validation reset the three rent outputs on each document to zero. For a declaration with monthly rent and a nonempty result, add annual relief to `total_exemption_amount` and write structure HRA, annual and monthly exemptions. For proof with rent paid and a nonempty result, add total eligible relief to `exemption_amount` and write monthly relief, monthly rent and total eligible relief. Round each updated total and output separately to its own field precision under [H-REST-025](/kb/rules/h-rest-1/#h-rest-025).

**Conditions**

- Active employee and declaration checks and initial totals precede relief. The duplicate check precedes declaration relief but follows proof relief. Without rent or a result skip the additions.

**Steps**

1. Use [H-REST-193](/kb/rules/h-rest-2/#h-rest-193) for initial checks, [H-REST-194](/kb/rules/h-rest-2/#h-rest-194) for the document duplicate check and [H-REST-195](/kb/rules/h-rest-2/#h-rest-195) for ordinary amounts.

**Evidence** [utils.py L70–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L70-L76) `calculate_annual_eligible_hra_exemption`; [utils.py L199–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L199-L204) `calculate_hra_exemption_for_period`; [employee_tax_exemption_declaration.py L20–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L20-L28) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_declaration.py L40–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L40-L57) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [employee_tax_exemption_proof_submission.py L18–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L18-L26) `EmployeeTaxExemptionProofSubmission.validate`; [employee_tax_exemption_proof_submission.py L38–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L38-L54) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption`, `TestEmployeeTaxExemptionProofSubmission.test_india_hra_exemption`

---

<a id="h-rest-025"></a>

### H-REST-025 · Round rent outputs at field precision

`calculation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · India-specific · confidence high

Strip commas from numeric strings and convert to float, using zero for missing values or conversion failures. With precision supplied, use the system rounding method. Legacy scales by ten to the precision and rounds to eight decimal places before rounding to an integer, taking exact halves to even for zero precision and toward positive infinity otherwise. Divide back by the scale.

**Conditions**

- The document writes a returned rent amount with field precision.

**Steps**

1. For modern banker rounding, scale the absolute value, round to 12 places and return zero if zero. When epsilon is below half and the fractional part differs from half by less than epsilon, take the even neighbor. Otherwise round to nearest with even ties. Restore sign and divide by scale.
2. For commercial rounding return zero for zero. For finite inputs whose unit in the last place reaches a quarter precision step, quantize the exact float as decimal with half ties away from zero and return float. Otherwise add one such unit in the input direction and round to precision.

**Settings**

- System Settings `rounding_method` defaults here to legacy banker rounding when unset.

**Refused when**

- An unrecognized rounding method stops the operation and identifies the unsupported method.

**Formula**

Scale = 10 raised to precision. Modern epsilon = 2 raised to (binary logarithm of scaled rounded magnitude − 52).

**Evidence** [utils.py L70–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L70-L76) `calculate_annual_eligible_hra_exemption`; [employee_tax_exemption_declaration.py L44–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L44-L57) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [employee_tax_exemption_proof_submission.py L42–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L42-L54) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1336) `rounded`

**Tests cited** `TestEmployeeTaxExemptionDeclaration.test_india_hra_exemption_with_daily_payroll_frequency`

---

<a id="h-rest-026"></a>

### H-REST-026 · Identify the session user

`integration` · trigger `api:hrms.api.get_current_user_info` · applies to User · confidence high

Read the session User by name and return the identifier, first and full names and user image. Add the roles resolved for that user.

**Evidence** [__init__.py L32–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L32-L39) `get_current_user_info`

---

<a id="h-rest-027"></a>

### H-REST-027 · Resolve active employee

`integration` · trigger `api:hrms.api.get_current_employee_info` · applies to Employee · confidence high

Look up one Active Employee whose `user_id` equals the session user. Return the identifier, first and employee names, designation, department, company, reporting manager and linked user. No explicit tie ordering or replacement for an absent row is supplied.

**Conditions**

- Only Active rows qualify.

**Evidence** [__init__.py L43–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L43-L60) `get_current_employee_info`

---

<a id="h-rest-028"></a>

### H-REST-028 · List visible employees

`report` · trigger `api:hrms.api.get_all_employees` · applies to Employee · confidence high

Use the permission-aware employee list with limit 999999 and no explicit ordering or status filter. Return identifier, employee name, designation, department, company, manager, user, image and status.

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L64–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L64-L79) `get_all_employees`

---

<a id="h-rest-029"></a>

### H-REST-029 · Limit manager name lookup

`permission` · trigger `api:hrms.api.get_reports_to_employee_name` · applies to Employee · confidence high

Read the reporting manager of the session user’s active employee. Return that manager’s employee name or empty text for a falsey name, without imposing a manager status test.

**Conditions**

- The manager must exist and equal the requested employee.

**Refused when**

- Deny access when the manager link is absent or differs from the requested employee.

**Evidence** [__init__.py L83–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L83-L90) `get_reports_to_employee_name`

---

<a id="h-rest-030"></a>

### H-REST-030 · Require a session employee

`permission` · trigger `called-by:get_current_employee` · applies to Employee · confidence high

Take the name from the active employee result for the session user. Pass that identifier to self-service queries only when truthy.

**Conditions**

- The caller uses the session employee helper.

**Refused when**

- A falsey name triggers permission denial identifying the missing employee.

**Edge cases**

- If the lookup itself returns null, accessing the name can fail before that check.

**Evidence** [__init__.py L93–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L93-L97) `get_current_employee`; [__init__.py L43–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L43-L60) `get_current_employee_info`

---

<a id="h-rest-031"></a>

### H-REST-031 · Expose mobile HR preferences

`integration` · trigger `api:hrms.api.get_hr_settings` · applies to HR Settings · confidence high

Return only the typed HR Settings values for mobile check-in, geolocation, preventing leave self-approval, multiple expense currencies and employee naming. Do not apply additional defaults here.

**Settings**

- HR Settings exposes `allow_employee_checkin_from_mobile_app`, `allow_geolocation_tracking`, `prevent_self_leave_approval`, `enable_multi_currency_expense_claim` and `emp_created_by`.
- Mobile check-in defaults on. Geolocation, preventing self-approval and multiple expense currencies default off. Employee naming defaults to Naming Series with Employee Number and Full Name as alternatives.

**Evidence** [__init__.py L102–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L102-L110) `get_hr_settings`; [hr_settings.json L74–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L74-L95) `<module>`; [hr_settings.json L289–324](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L289-L324) `<module>`

---

<a id="h-rest-032"></a>

### H-REST-032 · Count unread notifications

`report` · trigger `api:hrms.api.get_unread_notifications_count` · applies to PWA Notification · confidence high

Count every PWA Notification addressed to the session user with `read` equal to zero. Exclude other recipients and read items.

**Conditions**

- Recipient and unread flag must both match.

**Evidence** [__init__.py L115–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L115-L119) `get_unread_notifications_count`

---

<a id="h-rest-033"></a>

### H-REST-033 · Mark notifications read

`state` · trigger `api:hrms.api.mark_all_notifications_as_read` · applies to PWA Notification · confidence high

On POST set `read` to 1 for every unread PWA Notification addressed to the session user. Preserve modification timestamps and leave all other rows unchanged.

**Conditions**

- Only POST is accepted. The recipient must be the session user and `read` must equal zero.

**Evidence** [__init__.py L122–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L122-L130) `mark_all_notifications_as_read`

---

<a id="h-rest-034"></a>

### H-REST-034 · Read push capability

`integration` · trigger `api:hrms.api.are_push_notifications_enabled` · applies to Push Notification Settings · confidence high

Return the push relay setting as stored. If the framework signals that the record does not exist, return false. Other exceptions propagate.

**Settings**

- Push Notification Settings `enable_push_notification_relay` supplies the result.

**Evidence** [__init__.py L134–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L134-L139) `are_push_notifications_enabled`

---

<a id="h-rest-035"></a>

### H-REST-035 · Build the attendance calendar

`report` · trigger `api:hrms.api.get_attendance_calendar_events` · applies to Attendance, Holiday · confidence high

Check inclusive length before resolving the current employee. Load holiday dates and all submitted attendance for that employee within the inclusive dates. For each date in ascending order emit a year-month-day key with zero-padded month and day, preferring attendance status over Holiday. Omit unmarked days and return an empty map for a reversed interval.

**Conditions**

- The range must contain at most 366 days. The session must resolve to an active employee under [H-REST-030](/kb/rules/h-rest-1/#h-rest-030).

**Refused when**

- If inclusive length exceeds 366 days, refuse and show both endpoints and the permitted length.

**Edge cases**

- For duplicate attendance dates the last fetched status wins without explicit ordering.

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L144–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L144-L162) `get_attendance_calendar_events`; [__init__.py L165–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L165-L171) `get_attendance_for_calendar`; [__init__.py L174–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L174-L179) `get_holidays_for_calendar`; [utils.py L205–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L205-L212) `validate_date_range_length`

---

<a id="h-rest-036"></a>

### H-REST-036 · Follow holiday list changes

`report` · trigger `called-by:get_attendance_calendar_events` · applies to Holiday List Assignment · confidence high

For calendar dates, order submitted assignments by assignee and start. Clip each assignment through the day before its successor to the requested interval. Use employee ranges first, company ranges for gaps and the earliest employee assignment then earliest company assignment before either takes effect. Merge adjoining ranges with identical lists. Fetch holidays in date order across these lists within the outer bounds and retain dates inside the matching list intervals, including weekly offs.

**Conditions**

- Calendar lookup suppresses missing-list exceptions. With no assignment return no holidays.

**Evidence** [__init__.py L174–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L174-L179) `get_holidays_for_calendar`; [holiday_list.py L39–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L39-L57) `get_holiday_dates_between_range`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`; [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L215) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`

---

<a id="h-rest-037"></a>

### H-REST-037 · Read active workflow

`permission` · trigger `api:hrms.api.get_workflow` · applies to Workflow · confidence high

Check read permission on the requested type. Resolve its active Workflow name from cache or a single lookup by document type and active flag, caching misses as empty text. Return the workflow document or an empty mapping if absent.

**Conditions**

- The caller can read the type.

**Refused when**

- Deny workflow access if read permission on the type fails.

**Evidence** [__init__.py L826–831](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L826-L831) `get_workflow`; [workflow.py L35–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L35-L41) `get_workflow_name`

---

<a id="h-rest-038"></a>

### H-REST-038 · Expose a replacement status

`defaulting` · trigger `called-by:request list APIs` · applies to Shift Request, Attendance Request, Leave Application, Expense Claim · confidence high

For the active workflow of a listed document type return the configured state field only if `override_status` is falsey. Otherwise, including when no workflow exists, return null.

**Conditions**

- An active workflow must allow status replacement.

**Settings**

- Workflow `override_status` suppresses the state projection when checked.

**Evidence** [__init__.py L834–847](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L834-L847) `get_workflow_state_field`; [workflow.py L35–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L35-L41) `get_workflow_name`

---

<a id="h-rest-039"></a>

### H-REST-039 · Filter personal and approval lists

`permission` · trigger `called-by:request list APIs` · applies to Shift Request, Attendance Request, Leave Application, Expense Claim · confidence high

Personal mode selects the supplied employee and excludes cancelled documents with `docstatus` equal to 2. Approval mode selects drafts with `docstatus` zero and excludes that employee. With an active workflow restrict its state field to source states of transitions whose allowed role belongs to the supplied approver or, when absent, the session user. No transition condition is evaluated here.

**Conditions**

- Approval mode requires `for_approval`, false by default. Workflow lookup uses [H-REST-037](/kb/rules/h-rest-1/#h-rest-037).

**Refused when**

- In approval mode the workflow lookup refuses a caller who lacks read permission on the document type.

**Edge cases**

- Without a session role lookup returns Guest. An empty role match supplies an empty state list.
- The `employee` and `approver_id` values come from the caller and are not compared with the session user. A different approver identifier changes which workflow states or approver are filtered; which rows can be seen still depends on list permissions.

**Evidence** [__init__.py L259–293](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L259-L293) `get_filters`; [__init__.py L850–852](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L850-L852) `get_allowed_states_for_workflow`; [__init__.py L405–411](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L405-L411) `get_roles`; [__init__.py L826–831](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L826-L831) `get_workflow`

---

<a id="h-rest-040"></a>

### H-REST-040 · Filter drafts without workflow

`permission` · trigger `called-by:get_filters` · applies to Shift Request, Attendance Request, Leave Application, Expense Claim · confidence high

For other employees’ drafts without workflow, allow Shift Request status Draft, Approved or Rejected, Leave Application status Open, Approved or Rejected and Expense Claim status Draft only. With an approver identifier also require the shift `approver`, `leave_approver` or `expense_approver` respectively to match. Attendance Request adds neither condition.

**Conditions**

- Approval mode is on and there is no workflow. The approver filter requires a supplied truthy identifier.

**Evidence** [__init__.py L266–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L266-L288) `get_filters`

---

<a id="h-rest-041"></a>

### H-REST-041 · List Shift Request records

`report` · trigger `api:hrms.api.get_shift_requests` · applies to Shift Request · confidence high

Use [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040) with the supplied employee, approval mode off by default and an optional approver. Return permitted rows by descending creation with the optional limit passed through, default null. Include identifier, employee identifier and name, creation and shift type, start, end, status, approver and document status. When [H-REST-038](/kb/rules/h-rest-1/#h-rest-038) supplies a field, include its value and label each row with its name in `workflow_state_field`.

**Conditions**

- Personal and approval restrictions follow [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040). State projection requires a truthy field.

**Refused when**

- The list engine rejects a negative effective limit and requires a nonnegative integer under [H-REST-196](/kb/rules/h-rest-2/#h-rest-196).

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L183–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L183-L218) `get_shift_requests`

---

<a id="h-rest-042"></a>

### H-REST-042 · List Attendance Request records

`report` · trigger `api:hrms.api.get_attendance_requests` · applies to Attendance Request · confidence high

Use [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040) with the supplied employee, approval mode off by default and no approver. Return permitted rows by descending creation with the optional limit passed through, default null. Include identifier, employee identifier and name, creation and reason, start, end, holiday inclusion, shift and document status. When [H-REST-038](/kb/rules/h-rest-1/#h-rest-038) supplies a field, include its value and label each row with its name in `workflow_state_field`.

**Conditions**

- Personal and approval restrictions follow [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040). State projection requires a truthy field.

**Refused when**

- The list engine rejects a negative effective limit and requires a nonnegative integer under [H-REST-196](/kb/rules/h-rest-2/#h-rest-196).

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L222–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L222-L256) `get_attendance_requests`

---

<a id="h-rest-043"></a>

### H-REST-043 · List Leave Application records

`report` · trigger `api:hrms.api.get_leave_applications` · applies to Leave Application · confidence high

Use [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040) with the supplied employee, approval mode off by default and an optional approver. Return permitted rows by descending posting date with the optional limit passed through, default null. Include identifier, employee identifier and name, creation and posting date (requested twice), leave type, status, document status, start, end, half-day indicator and date, description, days, balance and approver. When [H-REST-038](/kb/rules/h-rest-1/#h-rest-038) supplies a field, include its value and label each row with its name in `workflow_state_field`.

**Conditions**

- Personal and approval restrictions follow [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040). State projection requires a truthy field.

**Refused when**

- The list engine rejects a negative effective limit and requires a nonnegative integer under [H-REST-196](/kb/rules/h-rest-2/#h-rest-196).

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L356–398](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L356-L398) `get_leave_applications`

---

<a id="h-rest-044"></a>

### H-REST-044 · List Expense Claim records

`report` · trigger `api:hrms.api.get_expense_claims` · applies to Expense Claim · confidence high

Use [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040) with the supplied employee, approval mode off by default and an optional approver. Return permitted rows by descending posting date with the optional limit passed through, default null. Include identifier, employee identifier and name, creation and posting date (requested twice), currency, `approval_status` and `status`, expense approver, claimed amount, company and detail expense type. Group by claim identifier and count non-null detail expense types as `total_expenses`. When [H-REST-038](/kb/rules/h-rest-1/#h-rest-038) supplies a field, include its value and label each row with its name in `workflow_state_field`.

**Conditions**

- Personal and approval restrictions follow [H-REST-039](/kb/rules/h-rest-1/#h-rest-039) and [H-REST-040](/kb/rules/h-rest-1/#h-rest-040). State projection requires a truthy field.

**Refused when**

- The list engine rejects a negative effective limit and requires a nonnegative integer under [H-REST-196](/kb/rules/h-rest-2/#h-rest-196).

**Edge cases**

- The grouped PostgreSQL query skips ordering under [H-REST-196](/kb/rules/h-rest-2/#h-rest-196).

**Porting notes**

- The unaggregated detail type is ambiguous when types differ. Strict grouping may reject it.
- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L526–566](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L526-L566) `get_expense_claims`

---

<a id="h-rest-045"></a>

### H-REST-045 · Include ancestor approvers

`report` · trigger `called-by:approval detail APIs` · applies to Department Approver · confidence high

Return an empty list without a department. Otherwise read its tree bounds and select enabled departments whose left bound is no greater and right bound no smaller. Join matching Department Approver rows to User by approver identifier and return user name and full name without sorting, deduplication or a user-enabled check.

**Conditions**

- The parent must be in the selected departments and the parent field must equal the requested field.

**Evidence** [__init__.py L483–508](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L483-L508) `get_department_approvers`

---

<a id="h-rest-046"></a>

### H-REST-046 · Choose shift approvers

`defaulting` · trigger `api:hrms.api.get_shift_request_approvers` · applies to Employee · confidence high

Read the cached employee department and `shift_request_approver`. With a department build the department list under [H-REST-045](/kb/rules/h-rest-1/#h-rest-045). If the approver is missing and department exists, use its Department Approver at index 1 under `shift_request_approver`. Read the cached full name. Prepend the chosen user and full name only if the identifier exists and is absent from that list. Return only the list, without moving an existing match.

**Conditions**

- The caller must have read access to the specified employee. Department fallback requires a missing personal choice and a department.

**Refused when**

- If Employee read access fails, deny the request.

**Evidence** [__init__.py L297–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L297-L325) `get_shift_request_approvers`

---

<a id="h-rest-047"></a>

### H-REST-047 · Choose leave approvers

`defaulting` · trigger `api:hrms.api.get_leave_approval_details` · applies to Employee · confidence high

Read the cached employee department and `leave_approver`. If the approver is missing and department exists, use its Department Approver at index 1 under `leave_approvers`. Read the cached full name and build the department list under [H-REST-045](/kb/rules/h-rest-1/#h-rest-045). Append the chosen user and full name only if the identifier exists and is absent from that list. Return the chosen identifier and full name, list and mandatory setting.

**Conditions**

- The caller must have read access to the specified employee. Department fallback requires a missing personal choice and a department.

**Settings**

- HR Settings `leave_approver_mandatory_in_leave_application` defaults off and supplies `is_mandatory`.

**Refused when**

- If Employee read access fails, deny the request.

**Evidence** [__init__.py L452–480](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L452-L480) `get_leave_approval_details`; [hr_settings.json L85–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L85-L96) `<module>`

---

<a id="h-rest-048"></a>

### H-REST-048 · Choose expense approvers

`defaulting` · trigger `api:hrms.api.get_expense_approval_details` · applies to Employee · confidence high

Read the cached employee department and `expense_approver`. If the approver is missing and department exists, use its Department Approver at index 1 under `expense_approvers`. Read the cached full name and build the department list under [H-REST-045](/kb/rules/h-rest-1/#h-rest-045). Append the chosen user and full name only if the identifier exists and is absent from that list. Return the chosen identifier and full name, list and mandatory setting.

**Conditions**

- The caller must have read access to the specified employee. Department fallback requires a missing personal choice and a department.

**Settings**

- HR Settings `expense_approver_mandatory_in_expense_claim` defaults off and supplies `is_mandatory`.

**Refused when**

- If Employee read access fails, deny the request.

**Evidence** [__init__.py L629–655](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L629-L655) `get_expense_approval_details`; [hr_settings.json L85–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L85-L96) `<module>`

---

<a id="h-rest-049"></a>

### H-REST-049 · Return assigned shift times

`report` · trigger `api:hrms.api.get_shifts` · applies to Shift Assignment · confidence high

Inner join the current employee’s active submitted Shift Assignments to Shift Type by type name. Return assignment identifier, shift type, start and end dates and type start and end times in ascending start date order, without limiting to today.

**Conditions**

- The session must resolve to an active employee under [H-REST-030](/kb/rules/h-rest-1/#h-rest-030). Only Active submitted assignments with matching types qualify.

**Evidence** [__init__.py L329–351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L329-L351) `get_shifts`

---

<a id="h-rest-050"></a>

### H-REST-050 · List employee holidays

`report` · trigger `api:hrms.api.get_holidays_for_employee` · applies to Holiday · confidence high

Use the last registered holiday resolver. With the HRMS hook, order submitted assignments by assignee and start and choose the latest effective employee assignment today, then company, then earliest employee or earliest company if none effective. Return an empty list if missing. For that list return all non-weekly Holiday identifiers, dates and descriptions by ascending date, removing HTML and surrounding whitespace and replacing falsey descriptions with empty text.

**Conditions**

- The caller must have read access to the specified employee. Only rows with `weekly_off` zero qualify.

**Refused when**

- If Employee read access fails, deny the request.

**Evidence** [__init__.py L430–448](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L430-L448) `get_holidays_for_employee`; [employee.py L427–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L431) `get_holiday_list_for_employee`; [hooks.py L416–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L416-L416) `<module>`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`

---

<a id="h-rest-051"></a>

### H-REST-051 · Select available leave types

`permission` · trigger `api:hrms.api.get_leave_types` · applies to Leave Application · confidence high

Use the supplied date or today if falsey. Return the keys of the current leave allocation map ([H-REST-052](/kb/rules/h-rest-1/#h-rest-052)) followed by the permitted Leave Type names with `is_lwp` equal to 1, without deduplication. The access check lets through the employee user, the employee's leave approver (the `leave_approver` field or, when that is empty and a department exists, the first indexed department leave approver) and any user with Employee read permission.

**Conditions**

- The session user is the employee user, the leave approver or an Employee reader. No leave application identifier is supplied.

**Refused when**

- Deny access when the caller is neither employee user nor designated leave approver and lacks Employee read permission.

**Evidence** [__init__.py L512–521](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L512-L521) `get_leave_types`; [leave_application.py L1009–1052](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1052) `get_leave_details`; [leave_application.py L1601–1614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1601-L1614) `validate_leave_access`; [leave_application.py L1573–1583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1573-L1583) `get_employee_leave_approver`

---

<a id="h-rest-052"></a>

### H-REST-052 · Group current leave allocations

`calculation` · trigger `api:hrms.api.get_leave_balance_map` · applies to Leave Application · confidence high

Group submitted, unexpired, paid Leave Ledger Entry rows by employee and type for allocations and adjustments starting by the requested date. Left join both source types by transaction name. Require ordinary entries to end on or after that date. For carried rows require their end within a joined source interval, a joined start by the date and a joined end on or after it.

**Conditions**

- The employee matches and expired and leave-without-pay flags are zero.

**Formula**

Allocation = sum of carried days + sum of new days. Bounds are earliest start and latest end.

**Evidence** [__init__.py L402–426](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L402-L426) `get_leave_balance_map`; [leave_application.py L1107–1183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1107-L1183) `get_leave_allocation_records`; [leave_application.py L1015–1024](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1015-L1024) `get_leave_details`

---

<a id="h-rest-053"></a>

### H-REST-053 · Calculate available days

`calculation` · trigger `api:hrms.api.get_leave_balance_map` · applies to Leave Application · confidence high

Use signed usage over the entire allocation, including future leave. Find one submitted carried allocation ledger end within the period for this employee and type without sorting. With expiry and carried days, split usage through expiry and after it, shifting absolute excess over carried days to later usage as a negative and capping earlier usage at negative carried days. Drop the carried balance strictly after expiry. Include the first unordered submitted expired non-carried allocation ledger value starting at or after period start and ending strictly before period end, or zero.

**Conditions**

- The employee and leave type must match. The non-payroll, non-consumption balance is requested.

**Edge cases**

- The ordinary result used here is uncapped. For the separate consumption result, cap positive remaining carry at inclusive days to its expiry, then cap any positive combined result at inclusive days to allocation end. Leave nonpositive values unchanged.

**Formula**

Balance = total allocation + signed usage + manual expiry. With carry and expiry use new allocation + later usage + manual expiry + (carried days + earlier usage through expiry, or zero after expiry).

**Evidence** [__init__.py L402–426](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L402-L426) `get_leave_balance_map`; [leave_application.py L1015–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1015-L1043) `get_leave_details`; [leave_application.py L1080–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1080-L1104) `get_leave_balance_on`; [leave_application.py L1202–1248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1202-L1248) `get_remaining_leaves`; [leave_application.py L1251–1269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1251-L1269) `get_manually_expired_leaves`; [leave_application.py L1272–1287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1272-L1287) `get_new_and_cf_leaves_taken`; [leave_application.py L954–973](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L954-L973) `get_allocation_expiry_for_cf_leaves`

---

<a id="h-rest-054"></a>

### H-REST-054 · Count signed leave use

`calculation` · trigger `api:hrms.api.get_leave_balance_map` · applies to Leave Application · confidence high

Select submitted negative or expired ledger rows for the employee and type overlapping the interval including containment. Sum recorded days for fully contained encashments and applications. Skip expired allocations and partial encashments. For partially overlapping applications clip to the interval, infer a half day from fractional ledger days and look up its date only then. Subtract the recomputed day count.

**Conditions**

- Half-day adjustment requires fractional usage and either a single clipped date or a half-day date inside the clip.

**Settings**

- When Leave Type `include_holiday` is falsey subtract employee holidays in the clipped range.

**Refused when**

- Recomputing clipped days is refused when the caller has no leave access to the employee, or when no holiday list is found for a leave type that excludes holidays.

**Edge cases**

- The recomputation of a partly overlapping application does not use the holiday list stored on the ledger row. For a leave type that excludes holidays it looks up the employee holiday lists again, and fails with an error when none is assigned.
- A leave encashment only partly inside the interval is ignored.

**Formula**

Recomputed days = inclusive days − applicable half day − excluded holiday count.

**Evidence** [__init__.py L402–426](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L402-L426) `get_leave_balance_map`; [leave_application.py L1290–1349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1290-L1349) `get_leaves_for_period`; [leave_application.py L1352–1380](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1352-L1380) `get_leave_entries`; [leave_application.py L977–1005](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L977-L1005) `get_number_of_leave_days`; [leave_application.py L1384–1393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1384-L1393) `get_holidays`; [leave_application.py L1391–1393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1391-L1393) `get_holidays`; [holiday_list.py L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L45-L52) `get_holiday_dates_between_range`

---

<a id="h-rest-055"></a>

### H-REST-055 · Return the leave balance map

`report` · trigger `api:hrms.api.get_leave_balance_map` · applies to Leave Application · confidence high

For today return each allocation type mapped to `allocated_leaves` from total allocation and `balance_leaves` from remaining leave under [H-REST-052](/kb/rules/h-rest-1/#h-rest-052) through [H-REST-054](/kb/rules/h-rest-1/#h-rest-054). Round each separately using [H-REST-025](/kb/rules/h-rest-1/#h-rest-025) at integer system float precision or two places if falsey. Omit types without allocation.

**Conditions**

- Resolve the current employee under [H-REST-030](/kb/rules/h-rest-1/#h-rest-030) and check leave access under [H-REST-051](/kb/rules/h-rest-1/#h-rest-051).

**Steps**

1. The underlying details also derive expired days as total allocation less remaining and taken, rounding positive results and replacing other results with zero. The map omits expired, taken and pending values.

**Settings**

- System Settings `float_precision` controls leave rounding.

**Refused when**

- Deny access when the caller is neither employee user nor designated leave approver and lacks Employee read permission.

**Evidence** [__init__.py L402–426](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L402-L426) `get_leave_balance_map`; [leave_application.py L1009–1052](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1052) `get_leave_details`; [leave_application.py L1601–1614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1601-L1614) `validate_leave_access`; [leave_application.py L1573–1583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1573-L1583) `get_employee_leave_approver`

---

<a id="h-rest-056"></a>

### H-REST-056 · Aggregate employee claims

`calculation` · trigger `api:hrms.api.get_expense_claim_summary` · applies to Expense Claim · confidence high

Aggregate noncancelled claims for the session employee in one query. Use approval status for four conditional sums, contributing zero outside each case. Take the first result including an ungrouped company and label it with that company’s default currency. No conversion, rounding or empty-sum replacement occurs.

**Conditions**

- Resolve the employee under [H-REST-030](/kb/rules/h-rest-1/#h-rest-030) and exclude `docstatus` equal to 2.

**Edge cases**

- With no noncancelled claim the four sums are empty (null) rather than zero, the company is empty and so is the currency.

**Porting notes**

- Mixed companies or currencies can make this label misleading. Strict SQL grouping may fail.

**Formula**

Pending sums Draft claimed amounts. Approved sums Approved sanctioned amounts. Claimed in approved sums Approved claimed amounts. Rejected sums Rejected claimed amounts.

**Evidence** [__init__.py L570–614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L570-L614) `get_expense_claim_summary`

---

<a id="h-rest-057"></a>

### H-REST-057 · Read an expense type description

`permission` · trigger `api:hrms.api.get_expense_type_description` · applies to Expense Claim Type · confidence high

Check read access at Expense Claim Type level, then return the description by the requested type identifier.

**Conditions**

- Type read permission is required.

**Refused when**

- Deny the lookup when the caller cannot read Expense Claim Type.

**Evidence** [__init__.py L618–620](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L618-L620) `get_expense_type_description`

---

<a id="h-rest-058"></a>

### H-REST-058 · List expense types

`report` · trigger `api:hrms.api.get_expense_claim_types` · applies to Expense Claim Type · confidence high

List permitted Expense Claim Type identifiers and descriptions with no explicit filter, ordering or limit override.

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L624–625](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L624-L625) `get_expense_claim_types`

---

<a id="h-rest-059"></a>

### H-REST-059 · Compute advance balances

`calculation` · trigger `api:hrms.api.get_employee_advance_balance` · applies to Employee Advance · confidence high

Return the current employee’s submitted advances whose paid amount tests true and whose status is Paid, Partially Paid or Unpaid. Order by descending posting date and include identifier, employee, status, purpose, paid amount, balance, date and currency. Do not round, convert, coalesce or filter the computed balance.

**Conditions**

- Resolve the employee under [H-REST-030](/kb/rules/h-rest-1/#h-rest-030). Paid amount must test true even for Unpaid status.

**Edge cases**

- Zero and negative balances can remain.

**Formula**

Balance = paid amount − (claimed amount + returned amount).

**Evidence** [__init__.py L660–686](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L660-L686) `get_employee_advance_balance`

---

<a id="h-rest-060"></a>

### H-REST-060 · Map currency symbols

`report` · trigger `api:hrms.api.get_currency_symbols` · applies to Currency · confidence high

Read all Currency names and symbols without filters or ordering. Key by name and substitute that name whenever the symbol is falsey.

**Edge cases**

- No permission check is made; every signed-in user receives all currencies.

**Evidence** [__init__.py L702–707](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L702-L707) `get_currency_symbols`

---

<a id="h-rest-061"></a>

### H-REST-061 · Map company currencies

`report` · trigger `api:hrms.api.get_company_currencies` · applies to Company · confidence high

Read permitted companies with name and default currency using list defaults. Return company name mapped to the currency and its symbol under [H-REST-060](/kb/rules/h-rest-1/#h-rest-060). Skip entries missing from the currency map.

**Conditions**

- The currency must occur in the map.

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L691–698](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L691-L698) `get_company_currencies`

---

<a id="h-rest-062"></a>

### H-REST-062 · Fetch company account defaults

`permission` · trigger `api:hrms.api.get_company_cost_center_and_expense_account` · applies to Company · confidence high

Return the specified company’s cost center and both default payable accounts for expense claims and payroll in one mapping. No fallback account is chosen.

**Conditions**

- Company read permission is required.

**Refused when**

- Refuse the lookup if the caller cannot read this company.

**Evidence** [__init__.py L711–718](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L711-L718) `get_company_cost_center_and_expense_account`

---

<a id="h-rest-063"></a>

### H-REST-063 · Select supported form fields

`permission` · trigger `api:hrms.api.get_doctype_fields` · applies to DocType · confidence high

Check read permission on the requested type, or for a child table on the parent found by a table DocField pointing to it, using empty text if absent. Preserve metadata order and exclude `amended_from`. Keep only Link, Select, Small Text, Text, Long Text, Text Editor, Table, Check, Data, Float, Int, Section Break, Date, Time, Datetime and Currency.

**Conditions**

- The type must be readable and each field must meet both filters.

**Refused when**

- Deny the field list when the read check fails.

**Evidence** [__init__.py L723–731](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L723-L731) `get_doctype_fields`; [__init__.py L11–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L11-L28) `<module>`; [meta.py L870–881](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L870-L881) `get_parent_dt`

---

<a id="h-rest-064"></a>

### H-REST-064 · Map state colors

`report` · trigger `api:hrms.api.get_doctype_states` · applies to DocType · confidence high

Map every metadata state title to its lowercased color for the supplied type. Later duplicate titles overwrite earlier entries.

**Edge cases**

- No permission check is made on the document type. A state without a color causes an error.

**Evidence** [__init__.py L735–737](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L735-L737) `get_doctype_states`

---

<a id="h-rest-065"></a>

### H-REST-065 · List writable fields

`permission` · trigger `api:hrms.api.get_permitted_fields_for_write` · applies to DocType · confidence high

For a core document type other than User, or when all valid columns are default fields, return the valid columns directly. Otherwise start with the metadata default fields and the optional fields that are valid columns, then add the value fields (virtual ones included) at permission levels the session user may write, or all value fields when the type defines no permissions. The request passes no parent type, so for a child table no further field is added and only the default and optional fields are returned. No document type permission check is made beyond this level filtering.

**Conditions**

- The call asks for write permission and passes no parent type or user.

**Evidence** [__init__.py L857–858](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L857-L858) `get_permitted_fields_for_write`; [__init__.py L219–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L219-L265) `get_permitted_fields`; [meta.py L688–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L688-L729) `Meta.get_permitted_fieldnames`

---

<a id="h-rest-066"></a>

### H-REST-066 · List linked files

`permission` · trigger `api:hrms.api.get_attachments` · applies to File · confidence high

Check read access to the target document. Return permitted files matching its type and stringified name with identifier, filename, URL and privacy flag using list defaults.

**Conditions**

- Both target keys must match.

**Refused when**

- Deny the attachment list when target read access fails.

**Porting notes**

- [H-REST-196](/kb/rules/h-rest-2/#h-rest-196) describes framework ordering and limit handling.

**Evidence** [__init__.py L742–748](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L742-L748) `get_attachments`

---

<a id="h-rest-067"></a>

### H-REST-067 · Gate uploads by filename

`validation` · trigger `api:hrms.api.upload_base64_file` · applies to File · confidence high

For POST check target write access even though type and name default to null. Decode base64 then infer MIME type from the filename. Accept PNG, JPEG, GIF, PDF, classic and Open XML Word and Excel, OpenDocument text and spreadsheet, plain text, QuickTime and MP4 video, CSV and MP4, WebM and Ogg audio.

**Conditions**

- POST, target write access and an allowed inferred MIME type are required.

**Refused when**

- Deny the upload if target write permission fails.
- Reject unknown or unlisted types with guidance mentioning only JPEG, PNG, PDF, text and Microsoft documents.

**Edge cases**

- Decode errors can occur before the type check.

**Evidence** [__init__.py L751–768](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L751-L768) `upload_base64_file`; [handler.py L30–48](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L30-L48) `<module>`

---

<a id="h-rest-068"></a>

### H-REST-068 · Store a private attachment

`state` · trigger `api:hrms.api.upload_base64_file` · applies to File · confidence high

The upload is first checked as [H-REST-067](/kb/rules/h-rest-1/#h-rest-067) states: write permission on the target, then a type taken from the file name only (the content is not inspected for its type). An accepted JPEG is opened and, only when width times height is at most the imaging library pixel ceiling, turned according to its EXIF orientation and encoded again as JPEG; other content is kept as decoded. A private File in the Home folder is then inserted and returned, with the supplied file name, target type, target name and optional field.

**Conditions**

- The upload passed validation. Re-encoding requires a JPEG MIME prefix and an image within the pixel limit.

**Refused when**

- A file whose type, guessed from its name, is not in the allowed list is refused with a message naming the accepted document kinds.
- The upload is refused when the caller lacks write permission on the target.

**Porting notes**

- Image loading itself may reject malformed or oversized inputs.

**Evidence** [__init__.py L763–792](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L763-L792) `upload_base64_file`

---

<a id="h-rest-069"></a>

### H-REST-069 · Delete an attachment

`permission` · trigger `api:hrms.api.delete_attachment` · applies to File · confidence high

On POST look up target type and name by File identifier. If both exist check target write access. Otherwise skip that check. Invoke normal File deletion by identifier.

**Conditions**

- POST is required. The additional permission check needs both target fields.

**Refused when**

- Refuse deletion when a fully linked target fails write permission.

**Edge cases**

- When no `File` record has the given identifier, the lookup of the two target fields returns nothing and unpacking it fails, so the call ends in an error before any deletion.

**Evidence** [__init__.py L795–802](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L795-L802) `delete_attachment`

---

<a id="h-rest-070"></a>

### H-REST-070 · Return a printable data URL

`integration` · trigger `api:hrms.api._download_pdf` · applies to printable documents · confidence high

Use the document type’s default print format or Standard when falsey. Request a PDF for the given name. Encode response bytes as base64 text in UTF-8 and return a data URL using the response type.

**Conditions**

- The PDF renderer must complete before encoding.

**Steps**

1. Load the named document. Permit rendering if `ignore_print_permissions` is set, the user can read or print the document, website permission holds or a nonempty string key passes validation with a result other than explicit false.
2. Render in the print language. Set the response content to the bytes, type to `pdf` and filename to the name with spaces and slashes changed to hyphens and a PDF extension.

**Refused when**

- On any renderer exception report the download failure with the underlying reason.
- If all permission routes fail, deny printing and surface the failure through the download error.

**Evidence** [__init__.py L806–821](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L806-L821) `_download_pdf`; [print_format.py L404–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/print_format.py#L404-L435) `download_pdf`; [printview.py L612–626](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/printview.py#L612-L626) `validate_print_permission`

---

<a id="h-rest-071"></a>

### H-REST-071 · Offer configured social logins

`integration` · trigger `api:hrms.api.oauth.oauth_providers (called by the mobile login page)` · applies to Social Login Key · confidence high

Allow guests to list enabled social providers by ascending name. Skip a falsey decrypted secret. Require stored client identifier, base URL and a truthy key mapping, preferring provider login configuration over database keys. Return identifier, provider name, icon and authorization URL. Build that URL with provider callback and a fresh 32-character state cached for 600 seconds against /hrms, merging additional provider authorization data last.

**Conditions**

- Social login must be enabled and all credential and URL checks must pass.

**Steps**

1. Before checking the other credentials, read at most one encrypted authentication row by document type, provider name and `client_secret` field. Only a successful but falsey decryption skips that provider.
2. The callback address is the `redirect_uri` of the site `<provider>_login` configuration when set; otherwise the redirect URL stored on the provider, made absolute with the site URL.

**Refused when**

- A missing authentication row or empty stored password stops enumeration and identifies the missing provider credential.
- A decryption validation failure stops enumeration and returns its validation error.

**Edge cases**

- The stored secret of the Social Login Key record is read before the site configuration is consulted. A provider whose client identifier and secret exist only in the `<provider>_login` site configuration, with no stored secret, therefore does not fall back to the configuration: the read raises the missing-password error and no provider list is returned at all.

**Evidence** [oauth.py L4–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/oauth.py#L4-L33) `oauth_providers`; [oauth.py L83–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/oauth.py#L83-L92) `get_oauth_keys`; [oauth.py L98–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/oauth.py#L98-L105) `create_oauth_state`; [oauth.py L121–136](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/oauth.py#L121-L136) `get_oauth2_authorize_url`; [password.py L23–48](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L23-L48) `get_decrypted_password`; [oauth.py L154–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/oauth.py#L154-L165) `get_redirect_uri`; [Login.vue L191–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/frontend/src/views/Login.vue#L191-L194) `<module>`

---

<a id="h-rest-072"></a>

### H-REST-072 · Expose password login policy

`integration` · trigger `api:hrms.api.system_settings.get_user_pass_login_disabled` · applies to System Settings · confidence high

Allow guests to read the system switch disabling username and password login. Return the stored setting without local coercion.

**Settings**

- System Settings `disable_user_pass_login` supplies this flag.

**Evidence** [system_settings.py L4–6](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/system_settings.py#L4-L6) `get_user_pass_login_disabled`

---

<a id="h-rest-073"></a>

### H-REST-073 · Run installation in dependency order

`automation` · trigger `called-by:after_install` · applies to HRMS · confidence high

The installation hook announces setup, runs initialization and reports success only on completion. Any exception is reported and rethrown.

**Conditions**

- HRMS installation reached its post-install hook.

**Steps**

1. Create core custom fields with validation bypassed, rename Employee details, group the form and conditionally create loan fields.
2. Seed reference records, appointment template, email templates and HR defaults in order.
3. Build nonstandard users, apply singleton defaults, configure reposting and create role profiles.
4. Run patches, grant HR permissions and restrict employee cost to company.
5. For a new HR site apply the default app rule.

**Refused when**

- If initialization fails, recommend reinstalling or filing an issue and propagate the exception.

**Evidence** [install.py L6–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/install.py#L6-L21) `after_install`; [hooks.py L104–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L104-L104) `<module>`; [setup.py L16–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L16-L34) `after_install`

---

<a id="h-rest-074"></a>

### H-REST-074 · Choose the initial application

`defaulting` · trigger `called-by:after_install; setup wizard task added by get_setup_stages` · applies to HRMS · confidence high

The default application is set for a new HR site, which is one with a truthy site flag `sk_hrms` where `frappe` is not yet among the apps that completed the setup wizard. For such a site `hrms` is written to the System Settings `default_app` only when the current value is falsey; an existing choice is kept. It is applied at the end of installation and, when the site still qualified while the setup stages were built, again as a setup wizard task ([H-REST-105](/kb/rules/h-rest-1/#h-rest-105)).

**Conditions**

- The site is new under both tests and the default is empty.

**Settings**

- System Settings `default_app` preserves an existing choice.

**Evidence** [setup.py L33–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L33-L34) `after_install`; [subscription_utils.py L78–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L78-L79) `is_new_hr_site`; [subscription_utils.py L73–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L73-L75) `set_hrms_as_default_app`; [setup_wizard.py L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup_wizard.py#L21-L29) `get_setup_stages`

---

<a id="h-rest-075"></a>

### H-REST-075 · Group Employee tabs

`state` · trigger `called-by:after_install; patches add_employee_overview_tab (label only) and add_employee_profile_fields (layout only)` · applies to Employee · confidence high

Set `basic_details_tab` to Details and `profile_tab` to Background without field validation. If a non-system Employee field order exists, stop. Otherwise store the computed order as JSON, turn personal details, employment details and profile into noncollapsible sections, and label contact, attendance and leave, salary and profile as Personal, Employment, Payroll and Background respectively.

**Conditions**

- Only the first two label writes survive the custom-order guard.

**Edge cases**

- Each property setter insert first deletes an existing setter for the same document type, property and field, so the two tab labels overwrite a site's own labels even when its field order is preserved.

**Evidence** [setup.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L50-L56) `rename_employee_details_tab`; [setup.py L61–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L61-L72) `<module>`; [setup.py L75–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L75-L101) `set_employee_form_layout`; [add_employee_overview_tab.py L6–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v16_0/add_employee_overview_tab.py#L6-L11) `execute`; [add_employee_profile_fields.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v16_0/add_employee_profile_fields.py#L16-L19) `execute`; [property_setter.py L39–48](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/property_setter/property_setter.py#L39-L48) `PropertySetter.validate`

---

<a id="h-rest-076"></a>

### H-REST-076 · Move complete field groups

`state` · trigger `called-by:set_employee_form_layout` · applies to Employee · confidence high

Start from Employee DocType field order and identify original tabs and the subset that remain tabs. Move personal details under contact, then employment details and profile in sequence under attendance and leave. Each move removes the source through just before the next original tab or end, then inserts it at the destination’s end before the next retained tab or form end.

**Conditions**

- The installer found no site-defined field order.

**Edge cases**

- If one of the named section or tab fields is not among the standard Employee fields, the position lookup raises an error and the layout step fails.

**Evidence** [setup.py L104–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L104-L125) `get_employee_field_order`; [setup.py L112–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L112-L116) `get_employee_field_order.up_to_next`; [setup.py L61–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L61-L65) `<module>`

---

<a id="h-rest-077"></a>

### H-REST-077 · Protect employee cost to company

`permission` · trigger `called-by:after_install; patch restrict_employee_ctc` · applies to Employee · confidence high

Set Employee `ctc` permission level to 1 without field validation. For HR Manager, HR User and Employee add a read permission there if no custom permission exists for that role, parent and level. Explicitly enable write for both HR roles even on existing entries. Leave the Employee write flag untouched.

**Conditions**

- Only missing level rules are added. The existence test does not filter by ownership.

**Porting notes**

- Adding or updating a custom permission rule first copies all standard Employee permissions into custom rules when none exist, so later changes to the shipped permissions no longer apply to this document type.

**Evidence** [setup.py L158–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L158-L168) `restrict_employee_ctc`; [setup.py L147–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L147-L155) `<module>`; [permissions.py L721–758](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L721-L758) `add_permission`; [restrict_employee_ctc.py L4–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v16_0/restrict_employee_ctc.py#L4-L5) `execute`; [permissions.py L714–718](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L714-L718) `setup_custom_perms`

**Tests cited** `TestEmployeeCTC.test_ctc_is_on_permission_level_1`

---

<a id="h-rest-078"></a>

### H-REST-078 · Expose company payable accounts

`data-model` · trigger `called-by:after_install` · applies to Company · confidence high

After `purchase_expense_contra_account` add an HR and payroll tab and settings section with Account links for default expense claim payable, employee advance and, across a column, payroll payable. None copy. The two payable links ignore user permissions and display only on saved companies.

**Conditions**

- Only the advance link lacks the saved-record condition.

**Evidence** [setup.py L191–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L191-L240) `get_custom_fields`

---

<a id="h-rest-079"></a>

### H-REST-079 · Add departmental controls

`data-model` · trigger `called-by:after_install` · applies to Department · confidence high

After disabled add a section with payroll Cost Center, then across a column a list-visible Leave Block List. Add Department Approver tables for shift, leave and expenses in that order. Their first rows supply departmental defaults.

**Evidence** [setup.py L241–296](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L241-L296) `get_custom_fields`

---

<a id="h-rest-080"></a>

### H-REST-080 · Link skills to designation

`data-model` · trigger `called-by:after_install` · applies to Designation · confidence high

After description add a quick-entry Appraisal Template link, then a required skills section with a Designation Skill table.

**Evidence** [setup.py L297–319](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L297-L319) `get_custom_fields`

---

<a id="h-rest-081"></a>

### H-REST-081 · Extend employee profile

`data-model` · trigger `called-by:after_install` · applies to Employee · confidence high

Add a leading Profile tab, saved-record Vue profile, hidden Employee Profile Section table and Overview tab with saved-record HTML. Add list-visible Employment Type ignoring user permissions after department, populated-only read-only applicant and offer links under employment, grade after branch and default shift after holiday list. After health details add collapsible insurance with provider and provider-dependent number, followed by a documents section with Employee Document rows.

**Conditions**

- Profile component and overview content require saved records. Applicant and offer depend on their own values and insurance number depends on provider.

**Evidence** [setup.py L320–433](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L320-L433) `get_custom_fields`

---

<a id="h-rest-082"></a>

### H-REST-082 · Set employee approval and payroll links

`defaulting` · trigger `called-by:after_install` · applies to Employee · confidence high

After default shift add User links for expense, leave and across a column shift request approvers, all ignoring user permissions. After salary mode add the employee advance Account and a column with payroll Cost Center. Fetch the department payroll cost center only into an empty employee value.

**Conditions**

- Existing cost center values are preserved.

**Evidence** [setup.py L434–490](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L434-L490) `get_custom_fields`

---

<a id="h-rest-083"></a>

### H-REST-083 · Extend project and time records

`data-model` · trigger `called-by:after_install` · applies to Task, Project, Timesheet, Terms and Conditions · confidence high

Give Project and Task a read-only currency total for expense claims after costing amount. Only Task specifies company default currency. Add a read-only, noncopying, print-hidden Salary Slip link after `column_break_3` on Timesheet. Add a checked HR flag after buying on Terms and Conditions.

**Evidence** [setup.py L491–531](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L491-L531) `get_custom_fields`

---

<a id="h-rest-084"></a>

### H-REST-084 · Insert setup records independently

`automation` · trigger `called-by:after_install` · applies to HRMS · confidence high

For each fixture or email template create a new document, apply values and ignore mandatory checks if its conventional parent field exists but is empty. Insert under a savepoint ignoring permissions and duplicates. On insert exception clear the latest message, roll back to that savepoint, print the traceback and log the setup error for these records. Continue with later records.

**Conditions**

- These fixtures have no custom condition or exception handler.

**Edge cases**

- The names passed by these setup routines go through a `_` function that returns its input unchanged, so the records are created with their English names whatever the installer's language.
- A record that already exists is skipped silently and is not updated.

**Evidence** [setup.py L534–624](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L534-L624) `make_fixtures`; [setup.py L693–693](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L693-L693) `setup_notifications`; [setup_wizard.py L699–737](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/page/setup_wizard/setup_wizard.py#L699-L737) `make_records`; [setup_wizard.py L740–743](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/page/setup_wizard/setup_wizard.py#L740-L743) `show_document_insert_error`; [install_fixtures.py L11–15](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/page/setup_wizard/install_fixtures.py#L11-L15) `_`; [setup.py L5–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L5-L7) `<module>`

---

<a id="h-rest-085"></a>

### H-REST-085 · Seed expense, service and leave choices

`defaulting` · trigger `called-by:after_install` · applies to Expense Claim Type, Vehicle Service Item, Leave Type · confidence high

Seed expense names and types Calls, Food, Medical, Others and Travel, and vehicle service items Brake Oil, Brake Pad, Clutch Plate, Engine Oil, Oil Change and Wheels. Include holidays in all five leave types. Casual Leave allows encashment and carry-forward and caps continuous days at 3. Compensatory Off, Sick Leave, Privilege Leave and Leave Without Pay disable both options. Mark Compensatory Off compensatory and Leave Without Pay unpaid.

**Evidence** [setup.py L534–592](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L534-L592) `make_fixtures`

---

<a id="h-rest-086"></a>

### H-REST-086 · Seed hiring records

`defaulting` · trigger `called-by:after_install` · applies to Employment Type, Job Applicant Source, Offer Term, Email Account · confidence high

Create employment types Full-time, Part-time, Probation, Contract, Commission, Piecework, Intern and Apprentice. Seed Website Listing, Walk In, Employee Referral and Campaign as applicant sources. Seed offer terms for joining date, annual salary, probationary period, employee benefits, working hours, stock options, department, job description, responsibilities, annual leave, notice period and incentives. Set up jobs@example.com to append to Job Applicant.

**Evidence** [setup.py L593–624](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L593-L624) `make_fixtures`

---

<a id="h-rest-087"></a>

### H-REST-087 · Ensure a default appointment letter

`defaulting` · trigger `called-by:after_install` · applies to Appointment Letter Template · confidence high

Installation keeps any template already flagged `is_default`. Otherwise, if a template with the translated name Standard Appointment Letter exists, it is flagged as default by a direct database write. If none exists, it is inserted as default with permissions bypassed, using the bundled HTML body with each line stripped, the lines joined and the result wrapped in a read-mode editor container. Saving a template as default through the document clears the default flag on all others without changing their modification time; the direct write does not run that step.

**Conditions**

- No existing default is found for creation or promotion.

**Evidence** [setup.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L22-L22) `after_install`; [appointment_letter_template.py L33–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L33-L49) `create_default_template`; [appointment_letter_template.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L29-L30) `get_default_template`; [appointment_letter_template.py L21–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L21-L26) `get_default_letter_body`; [appointment_letter_template.py L10–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L10-L18) `AppointmentLetterTemplate.on_update`

---

<a id="h-rest-088"></a>

### H-REST-088 · Prepare notification templates

`defaulting` · trigger `called-by:after_install` · applies to Email Template · confidence high

Create session-owned Email Templates with subject matching each name. Leave approval and leave status use the same bundled leave body. Interview reminder, interview feedback reminder and exit questionnaire each use their own bundled HTML. Insert in that order using [H-REST-084](/kb/rules/h-rest-1/#h-rest-084).

**Steps**

1. Use the record names Leave Approval Notification, Leave Status Notification, Interview Reminder, Interview Feedback Reminder and Exit Questionnaire Notification respectively.

**Evidence** [setup.py L627–693](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L627-L693) `setup_notifications`

---

<a id="h-rest-089"></a>

### H-REST-089 · Save initial HR preferences

`defaulting` · trigger `called-by:after_install` · applies to HR Settings · confidence high

Set employee creation to Naming Series. Assign the matching leave approval, leave status, interview, feedback and exit templates. Enable interview and feedback reminders, set the advance reminder interval to 15 minutes and save HR Settings.

**Settings**

- HR Settings `send_interview_reminder` and `send_interview_feedback_reminder` are enabled. The `remind_before` value is 00:15:00.

**Porting notes**

- Saving HR Settings runs its own validation. With `emp_created_by` equal to Naming Series this makes the Employee `naming_series` field visible and mandatory, gives existing employees without a series the default one and hides the employee number field.
- Most of these values are reset later in the same installation by [H-REST-090](/kb/rules/h-rest-1/#h-rest-090).

**Evidence** [setup.py L696–710](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L696-L710) `update_hr_defaults`; [hr_settings.py L16–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L16-L24) `HRSettings.validate`; [hr_settings.py L35–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L35-L43) `HRSettings.set_naming_series`; [naming.py L9–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L33) `set_by_naming_series`

---

<a id="h-rest-090"></a>

### H-REST-090 · Reapply singleton metadata defaults

`defaulting` · trigger `called-by:after_install` · applies to HR Settings, Payroll Settings · confidence high

After the HR preferences and user types, installation reads the name and default of every field definition of HR Settings and then of Payroll Settings. For each, it loads the settings record, assigns every listed field its metadata default, including an empty value for fields without a default, and saves with mandatory checks ignored. In a successful save this replaces the values written by [H-REST-089](/kb/rules/h-rest-1/#h-rest-089): the notification template links without a default are cleared and `send_interview_reminder` and `send_interview_feedback_reminder` return to off. A validation error raised for one settings record is swallowed, leaving that record as it was, and processing continues.

**Conditions**

- Only types with field rows are loaded. Other exceptions propagate.

**Settings**

- HR Settings defaults both interview reminder flags to off, `remind_before` to 00:15:00 and `emp_created_by` to Naming Series.
- Payroll Settings defaults `payroll_based_on` to Leave and `daily_wages_fraction_for_half_day` to 0.5.

**Porting notes**

- This later pass overwrites earlier template and reminder choices.
- Saving Payroll Settings also runs its validation (the half-day wage fraction falls back to 0.5) and its update step, which sets the hidden and print-hidden properties of Salary Slip `rounded_total` and clears the cache.

**Evidence** [setup.py L713–729](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L713-L729) `set_single_defaults`; [setup.py L23–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L23-L27) `after_install`; [hr_settings.json L123–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L123-L150) `<module>`; [hr_settings.json L188–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L188-L219) `<module>`; [hr_settings.json L72–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L72-L80) `<module>`; [payroll_settings.json L38–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L38-L44) `<module>`; [payroll_settings.json L65–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L65-L72) `<module>`; [payroll_settings.py L13–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L13-L17) `PayrollSettings.validate`; [payroll_settings.py L24–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L24-L37) `PayrollSettings.on_update`

---

<a id="h-rest-091"></a>

### H-REST-091 · Create the HR profile

`permission` · trigger `called-by:after_install` · applies to Role Profile · confidence high

Create the HR Role Profile with HR User, HR Manager, Leave Approver and Expense Approver in order, ignoring insert permissions. Preserve an existing profile unchanged.

**Conditions**

- The named role profile must be absent.

**Evidence** [setup.py L732–742](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L732-L742) `create_default_role_profiles`; [setup.py L950–957](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L950-L957) `<module>`

---

<a id="h-rest-092"></a>

### H-REST-092 · Apply ordered data patches

`automation` · trigger `called-by:after_install` · applies to HRMS · confidence medium

Set `in_patch` true, take the final dotted segment of each configured name and run its HRMS post-install `execute` method, including entries with ERPNext prefixes. Skip empty segments and reset the flag to false even on failure.

**Conditions**

- The patch list runs in configured order until an exception propagates.

**Steps**

1. Move tax slabs, payroll reports and notifications and payroll settings, then update shift dates, multicurrency payroll, resignation reason, leave ledger company, birthday reminder naming and training attendance.
2. Set payroll cost centers, employee advance and expense claim statuses, delete employee transfer property type and set payroll entry status.
3. For each distinct Company country run regional setup then salary component creation. Finally update leave type allocation timing and performance module data.

**Open questions**

- What legacy data transformations are required inside each external patch for a particular upgrade history?

**Evidence** [setup.py L768–782](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L768-L782) `run_post_install_patches`; [setup.py L745–765](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L745-L765) `get_post_install_patches`; [create_country_fixtures.py L6–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/post_install/create_country_fixtures.py#L6-L9) `execute`

---

<a id="h-rest-093"></a>

### H-REST-093 · Grant HR operating permissions

`permission` · trigger `called-by:after_install; patch add_default_hr_role_permissions` · applies to Custom DocPerm · confidence high

For HR User and HR Manager add level-zero rules and explicitly enable reading Role and Currency and reading, writing, creating and deleting Project and Task. Also enable HR Manager to read Email Account. Existing non-owner rules skip creation but still receive the specified property updates.

**Conditions**

- The extra email permission applies only to HR Manager.

**Porting notes**

- The first custom rule for a document type copies all of its standard permissions into custom rules, which then replace the shipped ones.

**Evidence** [setup.py L1058–1085](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L1058-L1085) `add_default_hr_permissions`; [permissions.py L721–758](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L721-L758) `add_permission`; [add_default_hr_role_permissions.py L4–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v16_0/add_default_hr_role_permissions.py#L4-L5) `execute`; [permissions.py L714–718](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L714-L718) `setup_custom_perms`

---

<a id="h-rest-094"></a>

### H-REST-094 · Enable expense claim reposting

`defaulting` · trigger `called-by:after_install` · applies to Accounts Settings · confidence high

Installation appends to Accounts Settings `repost_allowed_types` one row for every entry of the `repost_allowed_doctypes` hook, gathered across all installed applications, and saves once. HRMS itself contributes Expense Claim. The routine does not check for rows already present.

**Settings**

- Accounts Settings `repost_allowed_types` receives the hook entries.

**Edge cases**

- ERPNext's own installer appends its hook entries (Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry, Purchase Receipt) in the same way, so those types are appended a second time when HRMS is installed afterwards.

**Evidence** [setup.py L1088–1092](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L1088-L1092) `setup_repost_defaults`; [hooks.py L419–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L419-L419) `<module>`; [install.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L83-L87) `setup_repost_defaults`; [hooks.py L804–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L810) `<module>`

---

<a id="h-rest-095"></a>

### H-REST-095 · Rebuild Employee Self Service

`permission` · trigger `called-by:after_install; patch update_ess_user_access` · applies to User Type · confidence high

For each configured user type first insert a missing named role as custom with desk access, bypassing permissions. For a new Employee Self Service type set the matching role and scope permissions through Employee `user_id`. For an existing cached type preserve its header and empty its document rows. Merge the loan matrix only when the actual role is Employee Self Service and lending is installed. Append permissions then save ignoring links and permissions.

**Conditions**

- Role creation requires a truthy missing role. Existing type rows are replaced even if locally edited.

**Steps**

1. Saving the user type has the permission and user side effects of [H-REST-215](/kb/rules/h-rest-2/#h-rest-215) and [H-REST-216](/kb/rules/h-rest-2/#h-rest-216).

**Evidence** [setup.py L815–820](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L815-L820) `add_non_standard_user_types`; [setup.py L823–863](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L823-L863) `get_user_types_data`; [setup.py L874–878](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L874-L878) `create_custom_role`; [setup.py L881–903](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L881-L903) `create_user_type`; [update_ess_user_access.py L4–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v14_0/update_ess_user_access.py#L4-L5) `execute`

---

<a id="h-rest-096"></a>

### H-REST-096 · Populate self-service rights

`permission` · trigger `called-by:create_user_type` · applies to User Type · confidence high

Grant read alone on Holiday List, Company, Salary Slip, Expense Claim Type, Leave Type, Training Program and Employee Checkin. Grant Employee read and write. Grant read, write, create and delete on Employee Benefit Application, Expense Claim, Employee Advance, Leave Application, Attendance Request, Compensatory Leave Request, Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Shift Request, Employee Grievance, Employee Referral and Travel Request. Give Timesheet and Training Feedback those four plus submit, cancel and amend.

**Conditions**

- For each missing type append one row with every specified flag set to 1. Existing types in the starting rows are skipped without merging.

**Evidence** [setup.py L823–863](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L823-L863) `get_user_types_data`; [setup.py L906–917](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L906-L917) `append_docperms_to_user_type`

---

<a id="h-rest-097"></a>

### H-REST-097 · Integrate lending at installation

`automation` · trigger `after_app_install; called-by:after_install (fields only); patch add_loan_docperms_to_ess (permissions only)` · applies to User Type · confidence high

During HR setup create loan fields only if lending is installed. On later lending installation create them with validation bypassed, then load Employee Self Service and append missing Loan and Loan Product read rows and a Loan Application row allowing read, write, create, delete and submit. Preserve existing rows even if different. Save ignoring links and permissions.

**Conditions**

- The other-app hook returns immediately unless the app is lending.

**Evidence** [setup.py L171–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L171-L178) `after_app_install`; [setup.py L786–788](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L786-L788) `create_salary_slip_loan_fields`; [setup.py L791–798](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L791-L798) `add_lending_docperms_to_ess`; [setup.py L866–871](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L866-L871) `get_lending_docperms_for_ess`; [setup.py L906–917](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L906-L917) `append_docperms_to_user_type`; [hooks.py L125–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L125-L125) `<module>`; [add_loan_docperms_to_ess.py L6–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v15_0/add_loan_docperms_to_ess.py#L6-L8) `execute`

---

<a id="h-rest-098"></a>

### H-REST-098 · Add salary loan amounts

`data-model` · trigger `called-by:after_install` · applies to Salary Slip · confidence high

After base deductions add a repayment section dependent on total loan repayment and a print-hidden Salary Slip Loan table. Follow with a section shown for nonzero document status containing principal and interest and across a column total repayment. All three amounts default to zero and are read-only in company default currency.

**Conditions**

- Loan integration is being installed. Details are hidden on drafts.

**Evidence** [setup.py L960–1016](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L960-L1016) `get_salary_slip_loan_fields`

---

<a id="h-rest-099"></a>

### H-REST-099 · Require a payroll repayment account

`data-model` · trigger `called-by:after_install` · applies to Loan, Loan Repayment · confidence high

Add an unchecked `repay_from_salary` on Loan after status for Employee applicants and on Loan Repayment after the term flag. On repayment show and require a payroll payable Account after payment account only when salary repayment is selected. Add a hidden, initially unchecked employee-based payroll accounting flag after salary repayment with an Employee applicant dependency.

**Conditions**

- Loan integration is installed. Account display and mandatory status depend on salary repayment.

**Evidence** [setup.py L1017–1054](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L1017-L1054) `get_salary_slip_loan_fields`

---

<a id="h-rest-100"></a>

### H-REST-100 · Detach lending

`automation` · trigger `before_app_uninstall` · applies to User Type · confidence high

Before removing lending delete its payroll custom fields, then remove every Employee Self Service row for Loan, Loan Application and Loan Product using a snapshot of the rows. Retain other entries and save ignoring links and permissions.

**Conditions**

- Other app names do nothing.

**Evidence** [setup.py L181–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L181-L188) `before_app_uninstall`; [setup.py L801–811](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L801-L811) `remove_lending_docperms_from_ess`; [setup.py L866–871](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L866-L871) `get_lending_docperms_for_ess`; [hooks.py L132–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L132-L132) `<module>`

---

<a id="h-rest-101"></a>

### H-REST-101 · Refresh select permissions after migration

`automation` · trigger `after_migrate` · applies to User Type · confidence medium

When requested clear `ignore_select_perm`, fetch all nonstandard User Types, load each by name, ignore link checks and save normally. Clear the request flag after the loop. Without the request flag make no changes.

**Conditions**

- The `update_select_perm_after_migrate` flag must be truthy. Only `is_standard` zero qualifies.

**Porting notes**

- A failed save can leave the request flag set.

**Open questions**

- No Python code under the sources sets `update_select_perm_after_migrate`; unless something outside them does, the after-migration hook does nothing.

**Evidence** [setup.py L920–931](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L920-L931) `update_select_perm_after_install`; [hooks.py L105–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L105-L105) `<module>`

---

<a id="h-rest-102"></a>

### H-REST-102 · Remove custom field definitions

`state` · trigger `called-by:before_uninstall` · applies to Custom Field · confidence high

For each supplied type delete Custom Field records matching both type and membership in its given field names. Clear the metadata cache for that type after each deletion.

**Conditions**

- The supplied map determines all targets. No ownership check is made.

**Porting notes**

- The definitions are removed with a direct database delete, so no document delete events run.

**Evidence** [setup.py L934–947](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L934-L947) `delete_custom_fields`

---

<a id="h-rest-103"></a>

### H-REST-103 · Undo form and country changes

`state` · trigger `before_uninstall` · applies to Employee, Company · confidence high

Delete core fields and then loan fields even without an installed lending app. Delete Employee setters for the basic details label regardless of origin. Remove only system-generated order, converted tab field type and collapsibility and grouped label setters from [H-REST-075](/kb/rules/h-rest-1/#h-rest-075). Then delete the cost-to-company permission level setter regardless of origin. Invoke each distinct Company country’s regional uninstall, ignoring import and attribute errors.

**Conditions**

- The HRMS removal hook runs. Only grouped layout deletions require the system flag.

**Refused when**

- Log other regional cleanup failures and stop with the country and underlying reason.

**Edge cases**

- Removal does not undo the custom permission rules, user type, roles, role profile, seeded master records, email templates, settings values or repost type rows created at installation; the cleanup routine only deletes the listed custom fields and property setters and calls the regional cleanups.

**Evidence** [setup.py L37–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L37-L44) `before_uninstall`; [setup.py L47–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L47-L47) `<module>`; [setup.py L61–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L61-L72) `<module>`; [setup.py L147–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L147-L147) `<module>`; [setup.py L128–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L128-L144) `get_employee_layout_setters`; [company.py L20–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L20-L38) `delete_company_fixtures`

---

<a id="h-rest-104"></a>

### H-REST-104 · Report removal outcome

`automation` · trigger `before_uninstall` · applies to HRMS · confidence high

The uninstall hook announces customization removal, invokes setup cleanup and reports success when it returns. Report and rethrow any exception.

**Conditions**

- HRMS is being removed.

**Refused when**

- On cleanup failure advise retrying or reporting an issue and propagate the original exception.

**Evidence** [uninstall.py L6–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/uninstall.py#L6-L21) `before_uninstall`; [hooks.py L116–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L116-L116) `<module>`

---

<a id="h-rest-105"></a>

### H-REST-105 · Plan HR setup tasks

`automation` · trigger `called-by:setup_wizard_stages` · applies to Setup Wizard · confidence high

Without `sk_hrms` return no stages. Otherwise provide one personalization stage with a persona capture task, using narrowed arguments or null for falsey wizard input. Add the default app task with null arguments only if the site is new under [H-REST-074](/kb/rules/h-rest-1/#h-rest-074) when stages are built. Both tasks and the stage carry personalization failure feedback.

**Conditions**

- The HR site flag is enabled. The second task additionally requires incomplete framework setup.

**Settings**

- Site configuration `sk_hrms` enables the stage.

**Evidence** [setup_wizard.py L8–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup_wizard.py#L8-L36) `get_setup_stages`; [hooks.py L107–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L107-L109) `<module>`; [subscription_utils.py L78–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/subscription_utils.py#L78-L79) `is_new_hr_site`

---

<a id="h-rest-106"></a>

### H-REST-106 · Restrict wizard telemetry

`integration` · trigger `called-by:capture_user_persona` · applies to Setup Wizard · confidence high

With wizard input take implementing audience, size, industry and existing system from persona-prefixed keys, country and language directly and truth values for leave and attendance, payroll, recruitment and performance modules. For a truthy persona send only these fields as HRMS `user_persona_submitted` properties even after a resumed setup mutates arguments. Skip falsey personas.

**Conditions**

- Capture requires a truthy persona.

**Evidence** [setup_wizard.py L72–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup_wizard.py#L72-L85) `capture_user_persona`; [setup_wizard.py L56–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup_wizard.py#L56-L69) `persona_from_wizard_args`; [setup_wizard.py L42–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup_wizard.py#L42-L53) `<module>`

---

<a id="h-rest-107"></a>

### H-REST-107 · Check each appraisal weight total

`validation` · trigger `validate` · applies to Appraisal, Appraisal Template, Employee Performance Feedback · confidence high

Validate Appraisal key results then self ratings, Appraisal Template goals then rating criteria, and Employee Performance Feedback ratings independently. Skip empty tables. Strip commas and float-convert each `per_weightage`, treating missing or invalid values as zero. Sum before rounding to two places using [H-REST-025](/kb/rules/h-rest-1/#h-rest-025).

**Conditions**

- Only populated tables are checked.

**Refused when**

- If the rounded total differs from 100, refuse and identify the table, required percentage and actual unrounded total.

**Evidence** [appraisal.py L9–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/appraisal.py#L9-L21) `AppraisalMixin.validate_total_weightage`; [appraisal.py L17–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L17-L24) `Appraisal.validate`; [appraisal_template.py L14–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.py#L14-L16) `AppraisalTemplate.validate`; [employee_performance_feedback.py L15–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L15-L20) `EmployeePerformanceFeedback.validate`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="h-rest-108"></a>

### H-REST-108 · Notify assigned approvers

`automation` · trigger `after_insert` · applies to Leave Application, Expense Claim, Shift Request · confidence high

After insert take the cached Employee user as sender and use `leave_approver` for leave, `expense_approver` for expenses or `approver` for shifts. Insert a PWA Notification bypassing permissions, referencing document type and name and identifying the requesting employee and request.

**Conditions**

- Skip when the recipient is absent or equals the sender.

**Evidence** [pwa_notifications.py L33–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L33-L50) `PWANotificationsMixin.notify_approver`; [pwa_notifications.py L60–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L60-L67) `PWANotificationsMixin._get_doc_approver`; [pwa_notifications.py L69–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L69-L70) `PWANotificationsMixin._get_employee_user`; [leave_application.py L74–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L74-L75) `LeaveApplication.after_insert`; [expense_claim.py L52–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L52-L53) `ExpenseClaim.after_insert`; [shift_request.py L41–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L41-L42) `ShiftRequest.after_insert`

---

<a id="h-rest-109"></a>

### H-REST-109 · Notify employees about decisions

`automation` · trigger `on_update` · applies to Leave Application, Expense Claim, Shift Request · confidence high

On update monitor `approval_status` for expenses and `status` for leave and shifts. When changed to Approved or Rejected, send from session user to cached employee user unless identical. Insert a PWA Notification ignoring permissions with type and name references and a decision message naming the document, outcome and cached sender full name.

**Conditions**

- Status must change to a decision and sender must differ from recipient. The separate leave email switch does not gate this call.

**Edge cases**

- There is no explicit missing-recipient guard here.
- A record that has no earlier saved version counts as changed, so one first saved already Approved or Rejected also notifies the employee.

**Evidence** [pwa_notifications.py L10–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L10-L31) `PWANotificationsMixin.notify_approval_status`; [pwa_notifications.py L52–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L52-L58) `PWANotificationsMixin._get_doc_status_field`; [pwa_notifications.py L69–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L69-L70) `PWANotificationsMixin._get_employee_user`; [pwa_notifications.py L72–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L72-L73) `PWANotificationsMixin._get_user_name`; [leave_application.py L96–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L96-L104) `LeaveApplication.on_update`; [expense_claim.py L175–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L175-L178) `ExpenseClaim.on_update`; [shift_request.py L28–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L28-L31) `ShiftRequest.on_update`; [document.py L958–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L958-L973) `Document.has_value_changed`

---

<a id="h-rest-110"></a>

### H-REST-110 · Locate guest requests by IP

`integration` · trigger `api:hrms.utils.get_country` · applies to HRMS · confidence high

Expose the lookup to guests and templates. Cache by request IP in module memory. On a miss disregard supplied fields and request country code, country, region name and city from the pro.ip-api.com JSON service using the configured key. Cache and return parsed JSON or an empty mapping on parsing exception.

**Conditions**

- Only uncached addresses cause a request.

**Settings**

- Site `ip-api-key` supplies the service key.

**Porting notes**

- Network errors precede the catch. No explicit timeout or expiry is set.

**Evidence** [__init__.py L8–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L8-L30) `get_country`; [hooks.py L94–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L94-L98) `<module>`

---

<a id="h-rest-111"></a>

### H-REST-111 · Enumerate inclusive dates

`calculation` · trigger `called-by:get_date_range (shift type backfill, monthly attendance sheet) and generate_date_range (adjacent shift search)` · applies to HRMS · confidence high

The list helper returns dates from start through end, one calendar day apart. The generator does the same lazily unless reverse is true, in which case it starts at end and steps backwards. A reversed input interval produces no dates either way.

**Conditions**

- Reverse defaults to false.

**Formula**

Count = max(0, end minus start in days + 1).

**Evidence** [__init__.py L33–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L33-L36) `get_date_range`; [__init__.py L39–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L39-L46) `generate_date_range`; [shift_type.py L308–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L308-L308) `ShiftType.get_dates_for_attendance`

---

<a id="h-rest-112"></a>

### H-REST-112 · Choose employee contact

`defaulting` · trigger `called-by:get_employee_email (used by Employee Promotion and Leave Application)` · applies to Employee · confidence high

Read the identified Employee once. Return the first truthy value among `prefered_email`, `user_id` and `company_email`, otherwise return `personal_email` even when blank.

**Edge cases**

- An employee identifier that does not exist yields no record, and reading a field from it raises an error.
- The preference field order is fixed; no other contact preference of the employee is consulted.

**Evidence** [__init__.py L49–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L49-L62) `get_employee_email`

---

<a id="h-rest-113"></a>

### H-REST-113 · Expose HR-only setup

`defaulting` · trigger `extend_bootinfo` · applies to HRMS · confidence high

On boot set `hr_only_setup` to the boolean value of site configuration `sk_hrms`. A falsey value disables the indicator.

**Settings**

- The site flag `sk_hrms` sets the boot indicator.

**Evidence** [__init__.py L65–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L65-L66) `extend_bootinfo`; [hooks.py L111–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L111-L111) `<module>`

---

<a id="h-rest-114"></a>

### H-REST-114 · Count current-month holidays

`report` · trigger `api:hrms.utils.custom_method_for_charts.get_upcoming_holidays` · applies to Holiday · confidence high

The holidays number card finds one Employee linked to the session user, whatever its status. For an employee it takes the holiday list effective today under [H-REST-050](/kb/rules/h-rest-1/#h-rest-050) without raising when there is none (the ERPNext lookup is replaced by the HRMS one through the `employee_holiday_list` hook). Only when no employee exists does it take the user's default company (else the global default) and that company's latest submitted direct assignment effective by today. Without a list it returns zero; otherwise it returns the number of Holiday rows of that one list dated from the first to the last day of the current month, past days and weekly offs included.

**Conditions**

- The company fallback applies only when no employee is linked to the user, and there an assignment starting in the future does not qualify.

**Edge cases**

- For an employee with no assignment effective yet, the HRMS lookup falls back to the earliest one, so a future list can be counted.
- A change of holiday list within the month is ignored: only the list effective today is counted.

**Evidence** [custom_method_for_charts.py L11–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/custom_method_for_charts.py#L11-L29) `get_upcoming_holidays`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`; [holiday_list.py L294–306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L294-L306) `get_assigned_holiday_list`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`; [hooks.py L416–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L416-L416) `<module>`; [employee.py L427–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L431) `get_holiday_list_for_employee`; [holidays_in_this_month.json L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/number_card/holidays_in_this_month/holidays_in_this_month.json#L13-L13) `<module>`

---

<a id="h-rest-115"></a>

### H-REST-115 · Serve the mobile shell

`integration` · trigger `called-by:website route` · applies to HRMS · confidence high

Nested /hrms paths are routed to the uncached mobile page. Its handler obtains the session CSRF token, commits the database transaction explicitly and returns a new mapping holding the token, the boot data and the local site name. The website renderer merges that returned mapping into the page context it already has; the existing context is not discarded.

**Evidence** [hrms.py L5–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/hrms.py#L5-L15) `get_context`; [hooks.py L86–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L86-L89) `<module>`; [template_page.py L161–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/page_renderers/template_page.py#L161-L164) `TemplatePage.update_context`

---

<a id="h-rest-116"></a>

### H-REST-116 · Protect development boot data

`permission` · trigger `api:hrms.www.hrms.get_context_for_dev` · applies to HRMS · confidence high

Allow guest POST requests for mobile boot data only in developer mode. Return the boot mapping directly on success.

**Conditions**

- POST and a truthy `developer_mode` are required.

**Settings**

- Site `developer_mode` gates the endpoint.

**Refused when**

- When developer mode is off refuse the call and explain the development restriction.

**Evidence** [hrms.py L18–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/hrms.py#L18-L22) `get_context_for_dev`

---

<a id="h-rest-117"></a>

### H-REST-117 · Prepare mobile boot data

`defaulting` · trigger `called-by:get_context and get_context_for_dev of the mobile app` · applies to HRMS · confidence high

The mobile boot data holds the local site name, the site's `socketio_port` or 9000, its `push_relay_server_url` or empty text, the default route /hrms and the local language. The layout direction is right-to-left for the languages ar, he, fa and ps and left-to-right otherwise. Translation messages for the language are added before the data is returned.

**Conditions**

- Port and relay defaults apply to falsey settings.

**Settings**

- Site `socketio_port` and `push_relay_server_url` supply connection details.

**Evidence** [hrms.py L25–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/hrms.py#L25-L39) `get_boot`; [hrms.py L42–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/hrms.py#L42-L43) `get_default_route`; [jinja_globals.py L160–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/jinja_globals.py#L160-L165) `is_rtl`; [boot.py L437–441](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/boot.py#L437-L441) `load_translations`

---

<a id="h-rest-118"></a>

### H-REST-118 · Serve the roster shell

`integration` · trigger `called-by:website route` · applies to HRMS · confidence high

A website request for a nested path under `/hr` is routed to the `roster` page. The page handler (`get_context`) reads the session's CSRF token, explicitly commits the database transaction, and returns a new mapping that holds only `csrf_token`. The website renderer merges that returned mapping into the page context it already has; it does not discard the existing context. The handler performs no login or role check of its own.

**Conditions**

- The nested-path route rule applies to paths of the form `/hr/<path:app_path>`.

**Steps**

1. Call `get_csrf_token`. If the session has no token yet, it generates a random one and, outside test runs, force-saves the session.
2. Commit the transaction explicitly.
3. Return a fresh mapping containing `csrf_token`.
4. The renderer calls `update` on its own context with the returned mapping.

**Edge cases**

- The browser application, not the page handler, deals with signed-out visitors: when loading the current user information fails, it sends the browser to the login page with a redirect back to `/hr/roster`.

**Porting notes**

- The explicit commit exists in a page request that the framework would otherwise roll back for a read-only HTTP method unless a commit flag is set.
- The HTML template served for this page is produced by the roster front-end build and is not a checked-in source file; its source entry page writes `csrf_token` into a global variable of the browser window.

**Evidence** [roster.py L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/roster.py#L4-L9) `get_context`; [hooks.py L86–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L86-L89) `<module>`; [sessions.py L233–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/sessions.py#L233-L243) `get_csrf_token`; [template_page.py L161–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/page_renderers/template_page.py#L161-L164) `TemplatePage.update_context`; [app.py L447–451](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/app.py#L447-L451) `sync_database`; [index.html L14–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/index.html#L14-L16) `<module>`; [package.json L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/package.json#L9-L10) `<module>`; [Home.vue L23–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/views/Home.vue#L23-L29) `<module>`

---

<a id="h-rest-119"></a>

### H-REST-119 · Assemble the public jobs page

`integration` · trigger `called-by:jobs page` · applies to Job Opening · confidence high

Disable page caching and set the jobs page body class. Link guests back to home at / and other users to their account at /me. Parse filters with page length 20 and provide openings, page count, available filters and sort selection.

**Conditions**

- The guest breadcrumb applies only to Guest.

**Evidence** [index.py L10–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L10-L22) `get_context`

---

<a id="h-rest-120"></a>

### H-REST-120 · Parse jobs parameters

`calculation` · trigger `called-by:get_context` · applies to Job Opening · confidence high

The jobs page reads its URL query parameters with every parameter as a list of values. For `company`, `department`, `employment_type` and `location`, the whole list is kept as that field's filter, without trimming, de-duplicating or removing empty strings. The search text is the first value of `query`, or empty text when `query` is absent. The sort choice is the first value of `sort` if it is non-empty, otherwise null; it is not checked against a list of permitted values. The first value of `page` is converted to an integer and turned into a result offset. All other parameters are ignored.

**Conditions**

- The offset is zero when `page` is absent.
- The jobs page calls this with a page length of 20.

**Edge cases**

- A `page` value that is not integer text, including an empty one, raises a conversion error that is not caught, so the page request fails.
- A `page` value of zero or below is not clamped and produces a negative offset.
- A selected filter parameter with an empty value is still applied as a filter value.

**Open questions**

- The code does not show how the database layer treats a negative offset.

**Formula**

offset = (integer(first `page` value) − 1) × page length; page length defaults to 20.

**Evidence** [index.py L112–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L112-L131) `get_filters_txt_sort_offset`; [index.py L17–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/www/jobs/index.py#L17-L19) `get_context`

---
