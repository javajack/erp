---
title: "H-PAY-SLIP: rules 241 to 360"
description: "Rule catalogue for Salary structures, components and salary slip calculation, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Salary structures, components and salary slip calculation](/kb/payroll/h-pay-slip/). Source: `frappe/hrms` at `e1cfb4c16c63`.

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
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `payroll_based_on` selects the calculation.

**Formula**

outside days = weighted leading days + weighted trailing days

**Evidence** [salary_slip.py L623–631](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L623-L631) `SalarySlip._get_days_outside_period`; [salary_slip.py L632–646](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L632-L646) `SalarySlip._get_days_outside_period._get_days`; [salary_slip.py L648–655](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L648-L655) `SalarySlip._get_days_outside_period`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L553–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`; [salary_slip.py L585–603](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L585-L603) `SalarySlip.get_unmarked_days`

**Tests cited** `TestSalarySlip.test_payment_days_for_mid_joinee_including_holidays`, `TestSalarySlip.test_payment_days_for_mid_joinee_including_holidays_and_unmarked_days`, `TestSalarySlip.test_payment_days_for_mid_joinee_excluding_holidays`

**Audit** round 1: faithful, then none-needed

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
- Payroll Settings `daily_wages_fraction_for_half_day` supplies the paid share. Both `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` gate holiday attendance.
- Payroll Settings `payroll_based_on` selects the calculation.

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

**Formula**

days = actual end − actual start + 1 − excluded holiday count + half holiday restoration

**Evidence** [salary_slip.py L695–719](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L695-L719) `SalarySlip.get_payment_days`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L553–553](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L553-L553) `SalarySlip.get_working_days_details`; [salary_slip.py L301–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L301-L313) `SalarySlip.validate_dates`; [salary_slip.py L139–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L139-L143) `SalarySlip.validate`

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

`integration` · trigger `validate` · applies to Salary Slip · confidence high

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

**Evidence** [salary_slip.py L721–736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L721-L736) `SalarySlip.get_holidays_for_employee`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`

**Tests cited** `TestSalarySlip.test_holidays_resolved_from_holiday_list_assigned_during_slip_period`

---

<a id="h-pay-slip-246"></a>

### H-PAY-SLIP-246 · Half holiday cache

`integration` · trigger `validate` · applies to Salary Slip · confidence high

For each assigned range use a separate half-day key. Only null cache entries require a lookup of flagged half holidays in the inclusive range including weekly offs. Cache even empty results and concatenate.

**Conditions**

- For each assigned range use a separate half-day key.
- Only null cache entries require a lookup of flagged half holidays in the inclusive range including weekly offs.
- Cache even empty results and concatenate.

**Steps**

1. For each assigned range use a separate half-day key.
2. Only null cache entries require a lookup of flagged half holidays in the inclusive range including weekly offs.
3. Cache even empty results and concatenate.

**Evidence** [salary_slip.py L738–756](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L738-L756) `SalarySlip.get_half_day_holidays_for_employee`; [holiday_list.py L8–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L8-L36) `get_holiday_dates_between`

**Tests cited** `TestSalarySlip.test_salary_slip_with_half_day_holiday`

---

<a id="h-pay-slip-247"></a>

### H-PAY-SLIP-247 · Leave by date

`integration` · trigger `validate` · applies to Salary Slip · confidence high

Select submitted Approved applications for the employee overlapping the interval inclusively with null or empty slip link and a leave type marked unpaid or partially paid. Map every inclusive application date even outside the interval to its record and type attributes. Later results overwrite earlier dates without an explicit sort.

**Conditions**

- Select submitted Approved applications for the employee overlapping the interval inclusively with null or empty slip link and a leave type marked unpaid or partially paid.
- Later results overwrite earlier dates without an explicit sort.

**Steps**

1. Select submitted Approved applications for the employee overlapping the interval inclusively with null or empty slip link and a leave type marked unpaid or partially paid.
2. Map every inclusive application date even outside the interval to its record and type attributes.
3. Later results overwrite earlier dates without an explicit sort.

**Evidence** [salary_slip.py L2667–2705](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2667-L2705) `get_lwp_or_ppl_for_date_range`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_leave_application`, `TestSalarySlip.test_payment_days_calculation_for_lwp_on_month_boundaries`

**Audit** round 2: incomplete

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

**Formula**

unpaid days = sum of leave weight × unpaid share × holiday weight

**Evidence** [salary_slip.py L758–800](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L758-L800) `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L507–520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L507-L520) `SalarySlip.get_working_days_details`; [salary_slip.py L2667–2705](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2667-L2705) `get_lwp_or_ppl_for_date_range`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_leave_application`, `TestSalarySlip.test_partially_paid_leave_lwp_is_consistent_across_payroll_based_on`, `TestSalarySlip.test_payment_days_calculation_for_lwp_on_month_boundaries`, `TestSalarySlip.test_lwp_on_half_day_holiday`

**Audit** round 1: incomplete, then corrected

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

**Evidence** [salary_slip.py L802–813](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L802-L813) `SalarySlip.get_leave_type_map`; [salary_slip.py L815–834](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L815-L834) `SalarySlip.get_employee_attendance`; [salary_slip.py L846–849](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L846-L849) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L805–811](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L805-L811) `SalarySlip.get_leave_type_map._get_leave_type_map`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_attendance`

---

<a id="h-pay-slip-250"></a>

### H-PAY-SLIP-250 · Attendance exclusions

`validation` · trigger `validate` · applies to Salary Slip · confidence high

Ignore Half Day and On Leave records with a supplied type outside the unpaid map. When holiday marks do not count, skip Absent and Half Day on full holidays and any mapped leave excluding holidays there. Remaining named types are indexed directly.

**Conditions**

- Ignore Half Day and On Leave records with a supplied type outside the unpaid map.
- When holiday marks do not count, skip Absent and Half Day on full holidays and any mapped leave excluding holidays there.

**Edge cases**

- An Absent row with an unmapped leave type can reach the direct lookup.

**Evidence** [salary_slip.py L836–871](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L836-L871) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`

**Tests cited** `TestSalarySlip.test_consider_marked_attendance_on_holidays`, `TestSalarySlip.test_consider_marked_attendance_on_holidays_with_half_day_on_holiday`

---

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

**Formula**

unpaid = sum of weighted leave. Absent = sum of day fractions on absence rows.

**Evidence** [salary_slip.py L873–894](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L873-L894) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L802–813](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L802-L813) `SalarySlip.get_leave_type_map`; [salary_slip.py L815–834](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L815-L834) `SalarySlip.get_employee_attendance`; [salary_slip.py L846–849](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L846-L849) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L805–811](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L805-L811) `SalarySlip.get_leave_type_map._get_leave_type_map`; [salary_slip.py L836–871](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L836-L871) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`; [salary_slip.py L507–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L507-L515) `SalarySlip.get_working_days_details`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L129-L133) `SalarySlip.actual_end_date`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_attendance`, `TestSalarySlip.test_partially_paid_leave_lwp_is_consistent_across_payroll_based_on`, `TestSalarySlip.test_absent_on_half_day_holiday`, `TestSalarySlip.test_half_day_absent_on_half_day_holiday`, `TestSalarySlip.test_half_day_lwp_on_half_day_holiday`

---

<a id="h-pay-slip-252"></a>

### H-PAY-SLIP-252 · Submit salary

`state` · trigger `on_submit` · applies to Salary Slip · confidence high

Before any submission side effect reject negative net. Otherwise set slip status, update linked statuses passing the slip name and request loan repayments. Zero net is allowed.

**Conditions**

- Before any submission side effect reject negative net.
- Otherwise set slip status, update linked statuses passing the slip name and request loan repayments.
- Zero net is allowed.

**Steps**

1. Before any submission side effect reject negative net.
2. Otherwise set slip status, update linked statuses passing the slip name and request loan repayments.
3. Zero net is allowed.

**Refused when**

- A negative net must be corrected before submission.

**Evidence** [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-253"></a>

### H-PAY-SLIP-253 · Automatic delivery

`automation` · trigger `on_submit` · applies to Salary Slip · confidence high

After nonnegative net pay passes submission checks and loan processing runs, the slip requests email only outside payroll-entry and patch runs when the integer delivery setting is nonzero. Payroll Entry separately requests delivery for newly submitted slips if its delivery setting is truthy. Independently of the slip email gate, mark Gratuity or Leave Encashment Paid only through submitted Additional Salary for this employee dated within the inclusive slip interval and linked from earnings. Insert one Employee Benefit Ledger row per staged component with its transaction type, amount and slip reference. No matching award or no staged components leaves the corresponding records unchanged.

**Conditions**

- Net must be nonnegative.
- Both run flags must be off and the delivery setting enabled for direct email.
- Award updates require a matching submitted earning link.
- Posting requires staged components and reads the payroll period name.

**Steps**

1. After the net check and repayment call, evaluate the direct email gate.
2. Update qualifying award references and then post the staged benefit movements.

**Settings**

- Payroll Settings `email_salary_slip_to_employee` enables automatic delivery.

**Refused when**

- A negative net must be corrected before submission.
- A ledger component other than Earning is refused.
- Staged entries without a payroll period fail when reading its name.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Payout records consumption. | Accrual records entitlement. | Use each staged amount unchanged. | Delete rows by slip. |

**Evidence** [salary_slip.py L202–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L202-L210) `SalarySlip.on_submit`; [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`; [salary_slip.py L212–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L212-L234) `SalarySlip.update_payment_status_for_gratuity_and_leave_encashment`; [salary_slip.py L236–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L236-L244) `SalarySlip.create_benefits_ledger_entry`; [employee_benefit_ledger.py L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L11-L18) `EmployeeBenefitLedger.validate`; [employee_benefit_ledger.py L21–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L21-L73) `create_employee_benefit_ledger_entry`; [salary_slip.py L246–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L250) `SalarySlip.on_cancel`; [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`; [payroll_entry.py L358–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L358-L361) `PayrollEntry.email_salary_slip`; [payroll_entry.py L1840–1842](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1840-L1842) `submit_salary_slips_for_employees`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [salary_slip.py L1488–1516](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1488-L1516) `SalarySlip.add_current_period_employee_benefits`; [salary_slip.py L1700–1709](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1700-L1709) `SalarySlip.add_additional_salary_components`

**Tests cited** `TestSalarySlip.test_email_salary_slip`, `TestSalarySlip.test_email_salary_slip_with_email_template`, `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

**Audit** round 1: incomplete, then corrected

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

**Evidence** [salary_slip.py L212–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L212-L234) `SalarySlip.update_payment_status_for_gratuity_and_leave_encashment`

---

<a id="h-pay-slip-255"></a>

### H-PAY-SLIP-255 · Benefit posting

`posting` · trigger `on_submit, on_cancel` · applies to Salary Slip · confidence high

Only for staged components insert one Employee Benefit Ledger record each with employee identity, company, posting date, slip, period, component, amount, transaction type, remarks and yearly and flexible values defaulting to zero. Flexible flag equal to one attaches the benefit parent as assignment for Employee Benefit Detail or application otherwise. For those rows fill a falsy yearly value from matching parent and component amount or zero. Cancellation deletes all rows keyed by slip.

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

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Payout records consumption. | Accrual records entitlement. | Use each staged amount unchanged. | Delete rows by slip. |

**Evidence** [salary_slip.py L236–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L236-L244) `SalarySlip.create_benefits_ledger_entry`; [employee_benefit_ledger.py L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L11-L18) `EmployeeBenefitLedger.validate`; [employee_benefit_ledger.py L21–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L21-L73) `create_employee_benefit_ledger_entry`; [salary_slip.py L246–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L250) `SalarySlip.on_cancel`; [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_of_accrual_component_records_no_payout`, `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-256"></a>

### H-PAY-SLIP-256 · Cancel sequence

`state` · trigger `on_cancel` · applies to Salary Slip · confidence high

Refresh status and linked statuses, update award payments, delete benefit rows for this slip, cancel linked repayments, remove pending emails and publish the update in that order.

**Conditions**

- Refresh status and linked statuses, update award payments, delete benefit rows for this slip, cancel linked repayments, remove pending emails and publish the update in that order.

**Evidence** [salary_slip.py L246–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L254) `SalarySlip.on_cancel`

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-258"></a>

### H-PAY-SLIP-258 · Employee notification

`automation` · trigger `on_update, on_cancel` · applies to Salary Slip · confidence high

On update and cancellation look up the cached employee user. If present publish the salary slip update event with employee identifier to that user after commit. Otherwise send nothing.

**Conditions**

- On update and cancellation look up the cached employee user.
- If present publish the salary slip update event with employee identifier to that user after commit.
- Otherwise send nothing.

**Steps**

1. On update and cancellation look up the cached employee user.
2. If present publish the salary slip update event with employee identifier to that user after commit.
3. Otherwise send nothing.

**Evidence** [salary_slip.py L190–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L190-L191) `SalarySlip.on_update`; [salary_slip.py L269–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L269-L279) `SalarySlip.publish_update`; [salary_slip.py L254–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L254-L254) `SalarySlip.on_cancel`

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

`integration` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.make_salary_slip_from_timesheet` · applies to Salary Slip · confidence high

Require read permission on the source. Ignore the optional target and make a fresh slip with employee identity, timesheet mode, dates, modification time as posting date, total hours and one timesheet row. Run active structure selection.

**Conditions**

- Require read permission on the source.
- Ignore the optional target and make a fresh slip with employee identity, timesheet mode, dates, modification time as posting date, total hours and one timesheet row.

**Steps**

1. Require read permission on the source.
2. Ignore the optional target and make a fresh slip with employee identity, timesheet mode, dates, modification time as posting date, total hours and one timesheet row.
3. Run active structure selection.

**Refused when**

- Read denial prevents use of this timesheet.
- No active assignment blocks generation.

**Evidence** [salary_slip.py L2708–2718](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2708-L2718) `make_salary_slip_from_timesheet`; [salary_slip.py L2743–2752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2743-L2752) `set_missing_values`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-261"></a>

### H-PAY-SLIP-261 · Timesheet structure requirements

`validation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.make_salary_slip_from_timesheet` · applies to Salary Slip · confidence high

Check the cached selected structure’s timesheet mode and wage component. Only after both checks load employee and working day details and return the populated slip.

**Conditions**

- Only after both checks load employee and working day details and return the populated slip.

**Refused when**

- Absent settings or disabled timesheet mode require a timesheet structure.
- No wage component requires configuring one.

**Evidence** [salary_slip.py L2709–2712](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2709-L2712) `make_salary_slip_from_timesheet`; [salary_slip.py L2720–2740](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2720-L2740) `make_salary_slip_from_timesheet`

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

<a id="h-pay-slip-263"></a>

### H-PAY-SLIP-263 · Bulk email admission

`automation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.enqueue_email_salary_slips` · applies to Salary Slip · confidence high

Accept POST with a list or decode JSON text. Deduplicate in first occurrence order before checking the limit. Verify read permission on every slip before queuing one email task and linking queue status. No submission check is made here.

**Conditions**

- Accept POST with a list or decode JSON text.
- Deduplicate in first occurrence order before checking the limit.
- Verify read permission on every slip before queuing one email task and linking queue status.

**Steps**

1. Accept POST with a list or decode JSON text.
2. Deduplicate in first occurrence order before checking the limit.
3. Verify read permission on every slip before queuing one email task and linking queue status.
4. No submission check is made here.

**Refused when**

- More than 2500 distinct slips requires a smaller batch.
- Any unreadable slip blocks the whole request.

**Evidence** [salary_slip.py L2790–2813](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2790-L2813) `enqueue_email_salary_slips`

---

<a id="h-pay-slip-264"></a>

### H-PAY-SLIP-264 · Email worker

`automation` · trigger `called-by:enqueue_email_salary_slips` · applies to Salary Slip · confidence high

Load each named slip in input order and invoke individual delivery. The loop has no per-slip exception handling.

**Conditions**

- Load each named slip in input order and invoke individual delivery.

**Steps**

1. Load each named slip in input order and invoke individual delivery.
2. The loop has no per-slip exception handling.

**Evidence** [salary_slip.py L2816–2819](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2816-L2819) `email_salary_slips`

---

<a id="h-pay-slip-265"></a>

### H-PAY-SLIP-265 · Optional lending

`integration` · trigger `called-by:SalarySlip.get_emp_and_working_day_details, called-by:SalarySlip.calculate_net_pay, on_submit, on_cancel` · applies to Salary Slip · confidence high

The Lending installation check wraps four separate operations. Employee detail loading requests loan accrual and demand, net calculation requests repayment totals, successful nonnegative submission requests repayment creation and cancellation requests repayment cancellation. Each helper returns without changing the slip when Lending is absent.

**Conditions**

- Each wrapped operation requires Lending in the installed application list.

**Refused when**

- A negative net must be corrected before submission.

**Evidence** [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [salary_slip_loan_utils.py L24–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L25) `set_loan_repayment`; [salary_slip_loan_utils.py L89–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L89-L90) `process_loan_interest_accrual_and_demand`; [salary_slip_loan_utils.py L119–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L120) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L161–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L161-L162) `cancel_loan_repayment_entry`; [salary_slip.py L947–947](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L947-L947) `SalarySlip.calculate_net_pay`; [salary_slip.py L387–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L387-L387) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`; [salary_slip.py L252–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L252-L252) `SalarySlip.on_cancel`

---

<a id="h-pay-slip-266"></a>

### H-PAY-SLIP-266 · Salary-serviced loans

`integration` · trigger `called-by:set_loan_repayment` · applies to Salary Slip · confidence high

Read submitted loans for the employee applicant and company flagged for repayment through payroll with status other than Closed. Include account, interest income account, product and term flag.

**Conditions**

- Read submitted loans for the employee applicant and company flagged for repayment through payroll with status other than Closed.
- Include account, interest income account, product and term flag.

**Steps**

1. Read submitted loans for the employee applicant and company flagged for repayment through payroll with status other than Closed.
2. Include account, interest income account, product and term flag.

**Evidence** [salary_slip_loan_utils.py L74–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L74-L86) `_get_loan_details`

---

<a id="h-pay-slip-267"></a>

### H-PAY-SLIP-267 · Populate loan deductions

`defaulting` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip, Salary Slip Loan · confidence medium

With lending enabled zero repayment, interest and principal totals. If there are no supplied rows, calculate each eligible loan’s dues at slip end. Append only nonzero payable amounts with loan, interest, payable principal and loan and interest accounts. Normalize missing rows to an empty list.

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

**Evidence** [salary_slip_loan_utils.py L24–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L51) `set_loan_repayment`; [loan_repayment.py L3232–3267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3232-L3267) `calculate_amounts`

---

<a id="h-pay-slip-268"></a>

### H-PAY-SLIP-268 · Check loan totals

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip, Salary Slip Loan · confidence high

With Lending installed, reset repayment, principal and interest totals to zero. For each generated or supplied row recalculate dues at slip end under Loan read permission. Accept payment up to and including the payable amount. Add the row’s interest, principal and total independently without checking that the first two sum to the third. An empty list leaves the reset totals at zero.

**Conditions**

- Only installed Lending runs the helper.
- Each processed row requires access to its loan.

**Refused when**

- A payment above dues identifies the row, loan and permitted amount.
- Loan read denial blocks recalculation.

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

With a payroll entry take its payable account even if empty. Only without an entry take the company default. The slip helper uses cached reads and the lending helper uses ordinary reads.

**Conditions**

- With a payroll entry take its payable account even if empty.
- Only without an entry take the company default.

**Steps**

1. With a payroll entry take its payable account even if empty.
2. Only without an entry take the company default.
3. The slip helper uses cached reads and the lending helper uses ordinary reads.

**Settings**

- Company `default_payroll_payable_account` supplies the standalone account.

**Evidence** [salary_slip_loan_utils.py L172–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L172-L180) `get_payroll_payable_account`; [salary_slip.py L2654–2664](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2654-L2664) `get_payroll_payable_account`

---

<a id="h-pay-slip-271"></a>

### H-PAY-SLIP-271 · Submit loan repayments

`posting` · trigger `on_submit, on_cancel` · applies to Salary Slip, Salary Slip Loan · confidence medium

With Lending installed and net pay nonnegative, submission normalizes missing loan rows to an empty list and skips falsy payments. For each remaining row, insert then save a Normal Repayment using the loan, employee, company, product, slip posting date, slip end as value date or today if missing, interest, principal and total. Use the payroll run payable if a run exists, otherwise the company default. Pass the employee accounting setting and enable the party waiver only when that setting is off. After successful submission reset the waiver to false and store the repayment name on the child row. On cancellation with Lending installed, cancel each linked repayment regardless of payment amount.

**Conditions**

- Both operations require installed Lending.
- Creation requires a nonnegative slip and a truthy row payment.
- Cancellation requires a repayment link.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` controls party handling.
- Company `default_payroll_payable_account` supplies the standalone account.

**Refused when**

- A negative net must be corrected before submission.

**Porting notes**

- A failed submission can bypass the subsequent waiver reset.

**Open questions**

- Which downstream general ledger splits apply for each lending product and repayment allocation?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| loan | Supply the payroll payable account to Lending. | Lending allocates the loan settlement. | Pass total payment, interest and principal without conversion. | Cancel each linked Loan Repayment. |

**Evidence** [salary_slip_loan_utils.py L119–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L158) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L161–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L161-L169) `cancel_loan_repayment_entry`; [loan_repayment.py L2750–2786](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2750-L2786) `create_repayment_entry`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [salary_slip.py L193–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L200) `SalarySlip.on_submit`; [salary_slip.py L252–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L252-L252) `SalarySlip.on_cancel`; [salary_slip_loan_utils.py L172–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L172-L180) `get_payroll_payable_account`

**Tests cited** `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_value_date_for_future_payroll`

**Audit** round 2: inaccurate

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

**Evidence** [salary_slip.py L928–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L928-L937) `SalarySlip.calculate_net_pay`; [payroll_period.py L99–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L137) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`; [salary_slip.py L102–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L102-L107) `SalarySlip.joining_date`; [salary_slip.py L110–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L110-L115) `SalarySlip.relieving_date`

**Tests cited** `TestSalarySlip.test_tax_period_for_mid_month_payroll_period`, `TestSalarySlip.test_tax_in_relieving_month_when_tax_depends_on_payment_days`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-slip-273"></a>

### H-PAY-SLIP-273 · Net calculation order

`automation` · trigger `called-by:SalarySlip.validate, called-by:SalarySlip.process_salary_structure, called-by:SalarySlip.process_salary_based_on_working_days, called-by:SalarySlip.get_future_period_non_taxable_earnings` · applies to Salary Slip · confidence high

After the period step, calculate earnings only with a structure. Always total day-adjusted earnings and round numeric gross times the numeric exchange rate at base gross precision. Calculate deductions only with a structure, then request loan processing gated by installed Lending and regional deductions. Calculate structure employer contributions if a structure exists and then invoke regional employer contributions regardless. These contributions are separate from gross, deductions and net. Normalize row precision, set net and compute the tax breakdown unless explicitly skipped. Regional hooks default to no action without a matching override.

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

**Evidence** [salary_slip.py L920–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L920-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L939–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L939-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L966–968](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L966-L968) `SalarySlip.apply_regional_deductions`; [salary_slip.py L971–973](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L971-L973) `SalarySlip.apply_regional_employer_contributions`; [__init__.py L18–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L18-L54) `allow_regional`; [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay.set_gross_pay_and_base_gross_pay`; [salary_slip.py L928–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L928-L937) `SalarySlip.calculate_net_pay`; [salary_slip.py L975–982](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L982) `SalarySlip.set_net_pay`; [salary_slip.py L1065–1067](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1067) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`; [salary_slip.py L151–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L151-L152) `SalarySlip.validate`; [salary_slip.py L2375–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2375-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2389–2390](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2389-L2390) `SalarySlip.process_salary_based_on_working_days`; [salary_slip.py L1150–1154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1150-L1154) `SalarySlip.get_future_period_non_taxable_earnings`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L24–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L26) `<module>`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`, `TestSalarySlipEmployerContributions.test_employer_contributions_populated_on_slip`, `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`, `TestSalarySlipEmployerContributions.test_employer_contribution_not_in_taxable_ctc`

---

<a id="h-pay-slip-274"></a>

### H-PAY-SLIP-274 · Component sums

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

The slip sums each requested table from zero, skipping rows excluded from totals. Gross uses earnings with day adjustment enabled and takes the first value of each adjusted pair. The deduction call leaves that option off and rounds stored amounts individually to row precision. Neither call rounds the aggregate here.

**Conditions**

- The row must participate in totals.
- Only the gross call requests day adjustment.

**Porting notes**

- Gross calculation can reapply the payment-day helper even to rows whose update initially skipped it.

**Formula**

total = sum of included adjusted or precision-rounded amounts

**Evidence** [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L975–982](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L982) `SalarySlip.set_net_pay`

**Tests cited** `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`, `TestSalaryStructure.test_amount_totals`

**Audit** round 1: faithful, then none-needed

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

**Formula**

net = gross − deductions − loan repayment. Base net = round(net × exchange rate, base net precision).

**Evidence** [salary_slip.py L975–990](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L990) `SalarySlip.set_net_pay`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [data.py L1242–1247](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1247) `rounded`; [salary_slip.py L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L182-L188) `SalarySlip.set_net_total_in_words`; [salary_slip.py L315–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L315-L316) `SalarySlip.is_rounding_total_disabled`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`, `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`, `TestSalaryStructure.test_amount_totals`

---

<a id="h-pay-slip-276"></a>

### H-PAY-SLIP-276 · Written pay

`defaulting` · trigger `called-by:SalarySlip.set_net_pay` · applies to Salary Slip · confidence high

Convert both totals to words using slip and company currencies respectively. Use net and base net when rounded totals are disabled, otherwise the respective rounded values.

**Conditions**

- Convert both totals to words using slip and company currencies respectively.
- Use net and base net when rounded totals are disabled, otherwise the respective rounded values.

**Steps**

1. Convert both totals to words using slip and company currencies respectively.
2. Use net and base net when rounded totals are disabled, otherwise the respective rounded values.

**Settings**

- Payroll Settings `disable_rounded_total` selects unrounded amounts for wording.

**Evidence** [salary_slip.py L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L182-L188) `SalarySlip.set_net_total_in_words`; [salary_slip.py L315–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L315-L316) `SalarySlip.is_rounding_total_disabled`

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

**Audit** round 1: incomplete, then corrected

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

**Evidence** [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1278–1283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1278-L1283) `SalarySlip._set_evaluated_components`; [salary_slip.py L1285–1292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1285-L1292) `SalarySlip._get_ssa_doc`

**Tests cited** `TestSalarySlipEmployerContributions.test_employer_contributions_populated_on_slip`, `TestSalarySlipEmployerContributions.test_no_additional_salary_leaks_into_employer_contributions`, `TestSalarySlipEmployerContributions.test_employer_contributions_reset_on_reload`

---

<a id="h-pay-slip-280"></a>

### H-PAY-SLIP-280 · Slip expression scopes

`defaulting` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

For each table create a fresh employee and assignment context, resolving assignment if missing. Overlay slip fields except ctc. Shallow-copy for defaults, then seed abbreviations from earnings, deductions and employer contributions using actual and default amounts separately or zero. Process evaluated rows in order.

**Conditions**

- For each table create a fresh employee and assignment context, resolving assignment if missing.
- Overlay slip fields except ctc.
- Shallow-copy for defaults, then seed abbreviations from earnings, deductions and employer contributions using actual and default amounts separately or zero.

**Steps**

1. For each table create a fresh employee and assignment context, resolving assignment if missing.
2. Overlay slip fields except ctc.
3. Shallow-copy for defaults, then seed abbreviations from earnings, deductions and employer contributions using actual and default amounts separately or zero.
4. Process evaluated rows in order.

**Evidence** [salary_slip.py L1294–1298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1294-L1298) `SalarySlip.add_structure_components`; [salary_slip.py L1381–1404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1381-L1404) `SalarySlip.get_data_for_eval`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

**Tests cited** `TestSalarySlip.test_component_amount_dependent_on_another_payment_days_based_component`, `TestSalarySlip.test_component_default_amount_against_statistical_component`, `TestSalarySlip.test_ctc_in_statistical_component_formula`

---

<a id="h-pay-slip-281"></a>

### H-PAY-SLIP-281 · Slip expression result

`calculation` · trigger `called-by:SalarySlip.add_structure_component` · applies to Salary Slip · confidence high

Use a per-slip copy of the allowed globals. A false supplied condition returns no amount. Otherwise use the fixed amount unless formula mode and text are both present, then evaluate at carried precision. Write a truthy result to the abbreviation and return even a zero result.

**Conditions**

- Otherwise use the fixed amount unless formula mode and text are both present, then evaluate at carried precision.
- Write a truthy result to the abbreviation and return even a zero result.

**Steps**

1. Use a per-slip copy of the allowed globals.
2. A false supplied condition returns no amount.
3. Otherwise use the fixed amount unless formula mode and text are both present, then evaluate at carried precision.
4. Write a truthy result to the abbreviation and return even a zero result.

**Formula**

amount = rounded expression when enabled and present, fixed amount otherwise

**Evidence** [salary_slip.py L79–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L79-L81) `SalarySlip.__init__`; [salary_slip.py L1406–1417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1406-L1417) `SalarySlip.eval_condition_and_formula`

**Tests cited** `TestSalarySlip.test_component_condition_based_on_leave_without_pay`, `TestSalarySlip.test_component_amount_dependent_on_another_payment_days_based_component`, `TestSalarySlipSafeEval.test_safe_eval_for_salary_slip`

**Audit** round 2: incomplete

---

<a id="h-pay-slip-282"></a>

### H-PAY-SLIP-282 · Slip evaluation errors

`validation` · trigger `called-by:SalarySlip.eval_condition_and_formula` · applies to Salary Slip · confidence high

Route expression errors to row diagnostics and stop. Distinguish unresolved names, invalid syntax and other failures.

**Conditions**

- A name, syntax or other evaluation exception has occurred.

**Refused when**

- An unknown name suggests a missing field.
- A syntax failure requires a valid expression.
- Other evaluation failures require checking formula or condition.

**Evidence** [salary_slip.py L1419–1440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1419-L1440) `SalarySlip.eval_condition_and_formula`

---

<a id="h-pay-slip-283"></a>

### H-PAY-SLIP-283 · Statistical and accrual context

`calculation` · trigger `called-by:SalarySlip.add_structure_components` · applies to Salary Slip · confidence high

In timesheet mode the designated wage bypasses structure evaluation. For other statistical or accrual rows the slip writes the floating result into default context and creates no ordinary pay row here. Only day-dependent rows scale the result by numeric payment days over integer working days, using zero if the original working count is falsy. They write the precision-rounded value to actual context but keep the scaled value before that rounding for accrual staging. A condition failure suppresses staging even if the day calculation converts the missing result to zero.

**Conditions**

- Only statistical or accrual rows enter this branch.
- Scaling requires day dependence.
- Accrual staging requires an earning, a non-null original evaluation and the staging attribute.

**Refused when**

- A truthy fractional working count that truncates to zero causes division by zero.

**Porting notes**

- A positive fractional denominator below one truncates to zero.

**Formula**

adjusted value = evaluation × payment days ÷ integer working days

**Evidence** [salary_slip.py L1300–1327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1300-L1327) `SalarySlip.add_structure_component`; [salary_slip.py L1328–1351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1328-L1351) `SalarySlip.add_structure_component`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [salary_slip.py L1406–1417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1406-L1417) `SalarySlip.eval_condition_and_formula`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSalarySlip.test_do_not_show_statistical_component_in_slip`, `TestSalarySlip.test_statistical_component_based_on_payment_days`, `TestSalarySlip.test_component_default_amount_against_statistical_component`, `TestSalaryStructureAssignment.test_get_evaluated_components_excludes_timesheet_wage`

---

<a id="h-pay-slip-284"></a>

### H-PAY-SLIP-284 · Stage structure accrual

`state` · trigger `called-by:SalarySlip.add_structure_components` · applies to Salary Slip · confidence high

For an accrual earning with a non-null result and available staging list, append the adjusted amount even if zero to accrued benefits and stage an Accrual with flexible flag off. Other statistical rows do not stage transactions.

**Conditions**

- For an accrual earning with a non-null result and available staging list, append the adjusted amount even if zero to accrued benefits and stage an Accrual with flexible flag off.

**Steps**

1. For an accrual earning with a non-null result and available staging list, append the adjusted amount even if zero to accrued benefits and stage an Accrual with flexible flag off.
2. Other statistical rows do not stage transactions.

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

**Evidence** [salary_slip.py L1352–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1352-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1313–1316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1313-L1316) `SalarySlip.add_structure_component`

**Tests cited** `TestSalarySlip.test_default_amount`, `TestSalarySlip.test_zero_value_component`, `TestSalarySlip.test_salary_component_for_payment_days_zero`

---

<a id="h-pay-slip-286"></a>

### H-PAY-SLIP-286 · Component metadata

`integration` · trigger `called-by:SalarySlip.add_additional_salary_components` · applies to Salary Slip · confidence high

Read cached master data aliasing name to `salary_component` and abbreviation to abbr. Retrieve payment-day dependence, both exclusion flags, taxable, flexible, variable tax, accrual and exemption flags. This lookup does not project the full-tax choice.

**Conditions**

- Retrieve payment-day dependence, both exclusion flags, taxable, flexible, variable tax, accrual and exemption flags.

**Steps**

1. Read cached master data aliasing name to `salary_component` and abbreviation to abbr.
2. Retrieve payment-day dependence, both exclusion flags, taxable, flexible, variable tax, accrual and exemption flags.
3. This lookup does not project the full-tax choice.

**Evidence** [salary_slip.py L2632–2651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2632-L2651) `get_salary_component_data`

---

<a id="h-pay-slip-287"></a>

### H-PAY-SLIP-287 · Match a row

`integration` · trigger `called-by:SalarySlip.add_structure_component, called-by:SalarySlip.add_additional_salary_components` · applies to Salary Slip · confidence high

For a structure update the first unlinked row for the same component in the target table wins. With Additional Salary, choose the first same-component row linked to that document or, only for overwrite, an unlinked row. Neither kind of match has priority over an earlier eligible row. Leave the selection empty if none qualifies.

**Conditions**

- The component must match in the target group.
- Only the additional pay caller supplies a linked record on these paths.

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

**Audit** round 1: inaccurate, then corrected

---

<a id="h-pay-slip-289"></a>

### H-PAY-SLIP-289 · New detail fields

`defaulting` · trigger `called-by:SalarySlip.add_structure_component, called-by:SalarySlip.add_additional_salary_components` · applies to Salary Slip · confidence high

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

`calculation` · trigger `called-by:SalarySlip.add_structure_component, called-by:SalarySlip.add_additional_salary_components` · applies to Salary Slip, Salary Detail · confidence high

For Additional Salary overwrite, keep the prior default and round the numeric incoming amount less the numeric default at additional amount precision. For additive pay set the default to zero and use the incoming amount as the increment. Both paths copy recurrence, link and immediate-tax choice from Additional Salary. A structure call supplies no additional record, so use its supplied default or, if falsy, the amount, clear the increment and copy the component’s immediate-tax choice. Store the incoming amount before any day adjustment.

**Conditions**

- Only Additional Salary supplies overwrite and recurrence.
- A falsy ordinary default falls back to the incoming amount.

**Formula**

overwrite increment = round(amount − prior default, additional precision)

**Evidence** [salary_slip.py L1879–1901](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1879-L1901) `SalarySlip.update_component_row`; [salary_slip.py L1825–1835](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1835) `SalarySlip.update_component_row`; [salary_slip.py L1372–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1372-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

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

**Formula**

ratio = payment days ÷ integer working days. Adjusted increment = round(increment × ratio). Amount = round(default × ratio) + adjusted increment.

**Evidence** [salary_slip.py L2203–2232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2203-L2232) `SalarySlip.get_amount_based_on_payment_days`; [salary_slip.py L1903–1916](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1903-L1916) `SalarySlip.update_component_row`; [salary_slip.py L1918–1923](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1918-L1923) `SalarySlip.update_component_amount_based_on_payment_days`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L2118–2121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2118-L2121) `SalarySlip.get_taxable_earnings`; [salary_slip.py L2140–2146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2140-L2146) `SalarySlip.get_taxable_earnings`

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

**Formula**

result pair = adjusted amount and increment, each optionally rounded to integer

**Evidence** [salary_slip.py L2203–2221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2203-L2221) `SalarySlip.get_amount_based_on_payment_days`; [salary_slip.py L2234–2253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2234-L2253) `SalarySlip.get_amount_based_on_payment_days`; [salary_slip.py L1918–1923](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1918-L1923) `SalarySlip.update_component_amount_based_on_payment_days`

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

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-295"></a>

### H-PAY-SLIP-295 · Merge extra pay

`state` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

For earnings or deductions, select enabled submitted Additional Salary for this employee and type. Recurring records must cover slip end inclusively, while single payments must fall within the inclusive slip range. Load each component and apply its zero-removal policy except for variable tax. Skip numeric zero only when removal applies and overwrite is off. Pass the stored amount, additional record, recurrence and removal policy to the updater.

**Conditions**

- The employer contribution pass returns before this lookup.
- Only a second overwrite of the same component conflicts.

**Settings**

- Salary Component `remove_if_zero_valued` does not suppress a tax overwrite.

**Refused when**

- A second overwrite for the same component blocks the period and identifies its boundaries.

**Evidence** [salary_slip.py L1653–1681](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1681) `SalarySlip.add_additional_salary_components`; [additional_salary.py L302–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L302-L349) `get_additional_salaries`; [additional_salary.py L351–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L351-L368) `get_additional_salaries`; [salary_slip.py L1268–1272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1268-L1272) `SalarySlip.calculate_component_amounts`

**Tests cited** `TestAdditionalSalary.test_overwrite_salary_structure_amount`, `TestAdditionalSalary.test_zero_overwrite_sets_structure_amount_to_zero`, `TestAdditionalSalary.test_zero_overwrite_removes_zero_valued_component`, `TestAdditionalSalary.test_zero_overwrite_of_tax_component_is_kept`, `TestAdditionalSalary.test_overwrite_tax_component`, `TestSalarySlip.test_salary_component_for_additional_salary_zero`

**Audit** round 2: faithful

---

<a id="h-pay-slip-296"></a>

### H-PAY-SLIP-296 · Stage claim payments

`state` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

For nonzero extra earnings with ledger staging available, record a Payout when a benefit claim references a flexible component or when the component accrues. Set the flexible flag for claim references only. Zero and deduction rows stage nothing.

**Conditions**

- For nonzero extra earnings with ledger staging available, record a Payout when a benefit claim references a flexible component or when the component accrues.
- Set the flexible flag for claim references only.
- Zero and deduction rows stage nothing.

**Steps**

1. For nonzero extra earnings with ledger staging available, record a Payout when a benefit claim references a flexible component or when the component accrues.
2. Set the flexible flag for claim references only.
3. Zero and deduction rows stage nothing.

**Edge cases**

- The claim remark reads `ref_docname` although selection only projects `ref_doctype` among reference fields.

**Evidence** [salary_slip.py L1683–1709](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1683-L1709) `SalarySlip.add_additional_salary_components`; [additional_salary.py L311–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L311-L322) `get_additional_salaries`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_of_accrual_component_records_no_payout`

---

<a id="h-pay-slip-297"></a>

### H-PAY-SLIP-297 · Benefit source

`defaulting` · trigger `called-by:SalarySlip.add_employee_benefits` · applies to Salary Slip · confidence high

Find a submitted employee benefit application for the period. Prefer its application details. If none exists and applications are optional use the assignment and Employee Benefit Detail. If mandatory and missing return no parent or type.

**Conditions**

- Find a submitted employee benefit application for the period.
- If none exists and applications are optional use the assignment and Employee Benefit Detail.
- If mandatory and missing return no parent or type.

**Steps**

1. Find a submitted employee benefit application for the period.
2. Prefer its application details.
3. If none exists and applications are optional use the assignment and Employee Benefit Detail.
4. If mandatory and missing return no parent or type.

**Settings**

- Payroll Settings `mandatory_benefit_application` prevents assignment fallback.

**Evidence** [salary_slip.py L2547–2578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2547-L2578) `get_benefits_details_parent`

---

<a id="h-pay-slip-298"></a>

### H-PAY-SLIP-298 · Select accruing benefits

`integration` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

Skip without a period or benefit parent. Join the chosen parent’s detail table to components requiring both flexible and accrual flags. Retrieve annual amount, payout method, day and integer choices and final-cycle option. Calculate and add benefits only for a nonempty selection.

**Conditions**

- Skip without a period or benefit parent.
- Join the chosen parent’s detail table to components requiring both flexible and accrual flags.
- Calculate and add benefits only for a nonempty selection.

**Steps**

1. Skip without a period or benefit parent.
2. Join the chosen parent’s detail table to components requiring both flexible and accrual flags.
3. Retrieve annual amount, payout method, day and integer choices and final-cycle option.
4. Calculate and add benefits only for a nonempty selection.

**Evidence** [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`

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

**Evidence** [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`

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

**Porting notes**

- Dependent benefits have no denominator guard.

**Formula**

initial share = yearly amount ÷ total periods × applicable day ratio

**Evidence** [salary_slip.py L1518–1559](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1518-L1559) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [payroll_period.py L99–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L137) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`, `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-301"></a>

### H-PAY-SLIP-301 · Benefit method choice

`state` · trigger `called-by:SalarySlip.get_current_period_employee_benefit_amounts` · applies to Salary Slip · confidence high

Default to accruing the supplied share. Route period-end and per-cycle claim methods to their respective handlers. Other methods retain the original amount and accrual status.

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

**Formula**

last payout = max(accrued + capped share − ledger paid − current claims, 0)

**Evidence** [salary_slip.py L1596–1618](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1596-L1618) `SalarySlip._get_final_period_benefit_payout`; [salary_slip.py L1522–1532](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1522-L1532) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1546–1551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1546-L1551) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-303"></a>

### H-PAY-SLIP-303 · Claim-based accrual

`calculation` · trigger `called-by:SalarySlip._get_benefit_amount_and_transaction_type` · applies to Salary Slip · confidence high

For accrual per cycle with payment on claim, use ledger accruals and payouts for this employee, component and period, with zero for missing totals. Count the cycle as final when slip end reaches or passes period end. Add matching additional earning amounts to paid. If paid exceeds accrued reduce the cycle share by that excess. Cap only for a strictly positive remaining yearly entitlement below the reduced share. Keep accrual unless this is the last cycle and final payout is enabled. Then pay the nonnegative balance using the reduced share and updated paid total.

**Conditions**

- The payout method specifies accrual per cycle with payment on claim.
- Only linked earnings for this component count as current claims.
- The cap requires a strictly positive remainder less than the calculated share.
- Settlement requires both a final cycle and the final payout option.

**Settings**

- Benefit `final_cycle_accrual_payout` enables settlement on the last cycle.
- The component payout method selects accrual per cycle with payment on claim.

**Formula**

last payout = max(accrued + adjusted share − updated paid, 0)

**Evidence** [salary_slip.py L1620–1651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1620-L1651) `SalarySlip._get_claim_based_benefit_payout`; [salary_slip.py L1522–1532](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1522-L1532) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1546–1551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1546-L1551) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`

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

**Evidence** [salary_slip.py L1478–1516](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1478-L1516) `SalarySlip.add_current_period_employee_benefits`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`, `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-305"></a>

### H-PAY-SLIP-305 · Tax component precedence

`integration` · trigger `called-by:SalarySlip.calculate_component_amounts` · applies to Salary Slip · confidence high

Collect evaluated deductions with variable flag equal to one and neither formula nor nonzero floating amount. Record all other names separately. If empty use variable rows already on the slip. Only for a new slip still lacking candidates request master defaults and alert even if that yields none.

**Conditions**

- Collect evaluated deductions with variable flag equal to one and neither formula nor nonzero floating amount.
- If empty use variable rows already on the slip.
- Only for a new slip still lacking candidates request master defaults and alert even if that yields none.

**Steps**

1. Collect evaluated deductions with variable flag equal to one and neither formula nor nonzero floating amount.
2. Record all other names separately.
3. If empty use variable rows already on the slip.
4. Only for a new slip still lacking candidates request master defaults and alert even if that yields none.

**Evidence** [salary_slip.py L1711–1734](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1711-L1734) `SalarySlip.add_tax_components`

**Tests cited** `TestSalarySlip.test_variable_tax_component`

---

<a id="h-pay-slip-306"></a>

### H-PAY-SLIP-306 · Tax master fallback

`integration` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

Cache enabled variable tax masters left joined to accounts, grouped by account company or a default bucket for missing company. Return the company list if present, else the default list or empty. Do not merge buckets or deduplicate.

**Conditions**

- Cache enabled variable tax masters left joined to accounts, grouped by account company or a default bucket for missing company.
- Return the company list if present, else the default list or empty.

**Steps**

1. Cache enabled variable tax masters left joined to accounts, grouped by account company or a default bucket for missing company.
2. Return the company list if present, else the default list or empty.
3. Do not merge buckets or deduplicate.

**Edge cases**

- Multiple account rows can repeat a component in the same bucket.

**Evidence** [salary_slip.py L1754–1766](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1754-L1766) `SalarySlip.get_tax_components`; [salary_slip.py L1768–1798](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1768-L1798) `SalarySlip._fetch_tax_components_by_company`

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

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-slip-308"></a>

### H-PAY-SLIP-308 · Manual tax decision

`state` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip · confidence high

Find the first variable deduction linked to additional pay. Without one return false. Otherwise retain the linked amount and component. Return true for overwrite, else remove that deduction and return false.

**Conditions**

- Without one return false.
- Otherwise retain the linked amount and component.
- Return true for overwrite, else remove that deduction and return false.

**Steps**

1. Find the first variable deduction linked to additional pay.
2. Without one return false.
3. Otherwise retain the linked amount and component.
4. Return true for overwrite, else remove that deduction and return false.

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

**Evidence** [salary_slip.py L2009–2031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2009-L2031) `SalarySlip.get_income_tax_slabs`

---

<a id="h-pay-slip-311"></a>

### H-PAY-SLIP-311 · Historical detail query

`calculation` · trigger `called-by:SalarySlip.get_taxable_earnings_for_prev_period` · applies to Salary Slip · confidence high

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

**Formula**

history = sum of selected field over matching details

**Evidence** [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`, `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

---

<a id="h-pay-slip-312"></a>

### H-PAY-SLIP-312 · Assignment openings

`defaulting` · trigger `called-by:SalarySlip.get_taxable_earnings_for_prev_period` · applies to Salary Slip · confidence high

If assignment start predates payroll period start return zero. Otherwise return the requested assignment field or zero. The supplied query dates do not further constrain this lookup.

**Conditions**

- If assignment start predates payroll period start return zero.
- Otherwise return the requested assignment field or zero.

**Steps**

1. If assignment start predates payroll period start return zero.
2. Otherwise return the requested assignment field or zero.
3. The supplied query dates do not further constrain this lookup.

**Evidence** [salary_slip.py L2048–2051](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2048-L2051) `SalarySlip.get_opening_for`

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

**Audit** round 1: incomplete, then corrected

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

**Audit** round 1: incomplete, then corrected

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

**Formula**

structured contribution = amount − increment. Extra contribution = increment + applicable future recurrence.

**Evidence** [salary_slip.py L2112–2138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2112-L2138) `SalarySlip.get_taxable_earnings`

**Tests cited** `TestSalarySlip.test_tax_for_payroll_period`, `TestSalarySlip.test_tax_for_recurring_additional_salary`, `TestSalarySlip.test_consistent_future_earnings_irrespective_of_payment_days`

**Audit** round 1: faithful, then none-needed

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

**Formula**

exempt structured share = deduction amount − incremental deduction

**Evidence** [salary_slip.py L2140–2163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2140-L2163) `SalarySlip.get_taxable_earnings`

**Tests cited** `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-317"></a>

### H-PAY-SLIP-317 · Recurring projection

`calculation` · trigger `called-by:SalarySlip.get_taxable_earnings` · applies to Salary Slip · confidence high

Use relief date whenever present, otherwise the cached additional salary end. Cap at period end. Count calendar month difference from slip start, subtracting one when positive and month numbers match. Multiply the stored monthly increment only by a positive resulting count, otherwise return zero.

**Conditions**

- Use relief date whenever present, otherwise the cached additional salary end.
- Count calendar month difference from slip start, subtracting one when positive and month numbers match.
- Multiply the stored monthly increment only by a positive resulting count, otherwise return zero.

**Steps**

1. Use relief date whenever present, otherwise the cached additional salary end.
2. Cap at period end.
3. Count calendar month difference from slip start, subtracting one when positive and month numbers match.
4. Multiply the stored monthly increment only by a positive resulting count, otherwise return zero.

**Edge cases**

- A relief date replaces the recurrence end even when relief is later.

**Formula**

months = 12 × year difference + month difference − same-month positive adjustment

**Evidence** [salary_slip.py L2165–2190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2165-L2190) `SalarySlip.get_future_recurring_period`; [salary_slip.py L2192–2201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2192-L2201) `SalarySlip.get_future_recurring_additional_amount`

**Tests cited** `TestSalarySlip.test_tax_for_recurring_additional_salary`

---

<a id="h-pay-slip-318"></a>

### H-PAY-SLIP-318 · Structured income forecast

`calculation` · trigger `called-by:SalarySlip.compute_taxable_earnings_for_year` · applies to Salary Slip · confidence high

Compute the full cycle under the slab exemption switch. Multiply taxable income and its pre-exemption counterpart by ordinary rounded remaining periods less one, with no zero floor. Recompute on payment days for current structured earnings, add back exempt amount for current pre-exemption earnings and take extra and immediate-tax earnings from this second pass.

**Conditions**

- Compute the full cycle under the slab exemption switch.
- Multiply taxable income and its pre-exemption counterpart by ordinary rounded remaining periods less one, with no zero floor.
- Recompute on payment days for current structured earnings, add back exempt amount for current pre-exemption earnings and take extra and immediate-tax earnings from this second pass.

**Steps**

1. Compute the full cycle under the slab exemption switch.
2. Multiply taxable income and its pre-exemption counterpart by ordinary rounded remaining periods less one, with no zero floor.
3. Recompute on payment days for current structured earnings, add back exempt amount for current pre-exemption earnings and take extra and immediate-tax earnings from this second pass.

**Formula**

future income = full cycle income × (round(remaining periods) − 1)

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

When the slab permits exemptions, select a submitted proof for the employee and period if proof-based taxation is enabled, otherwise a submitted declaration. Use the proof exemption or the declaration total, taking zero for a missing or falsy result without switching sources. When the slab disallows exemptions, skip both lookups. In either case add the numeric standard exemption if configured, even when no submission amount was used.

**Conditions**

- Only an exemption-enabled slab permits proof or declaration selection.
- The proof flag chooses between the two submitted sources.
- A truthy standard amount is added independently.

**Settings**

- Income Tax Slab `allow_tax_exemption` gates submission lookup only.
- Slip `deduct_tax_for_unsubmitted_tax_exemption_proof` selects proof over declaration.
- Income Tax Slab `standard_tax_exemption_amount` applies independently.

**Formula**

Total exemption = selected submission amount or zero, plus the numeric standard amount or zero.

**Evidence** [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

---

<a id="h-pay-slip-321"></a>

### H-PAY-SLIP-321 · Outside income

`calculation` · trigger `called-by:SalarySlip.compute_taxable_earnings_for_year` · applies to Salary Slip · confidence high

Sum submitted Employee Other Income amounts for the employee, payroll period and company. A null aggregate becomes zero.

**Conditions**

- Sum submitted Employee Other Income amounts for the employee, payroll period and company.
- A null aggregate becomes zero.

**Steps**

1. Sum submitted Employee Other Income amounts for the employee, payroll period and company.
2. A null aggregate becomes zero.

**Formula**

outside income = sum of qualifying amounts

**Evidence** [salary_slip.py L2282–2295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2282-L2295) `SalarySlip.get_income_form_other_sources`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

**Audit** round 1: faithful, then none-needed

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

**Audit** round 1: incomplete, then corrected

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

**Audit** round 1: faithful, then none-needed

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

Default current share to one. Without override take the first unlinked matching deduction or its master. If day-dependent and integer working days are nonzero, use payment days divided by integer working days. Replace the current whole period in remaining periods with this share. Use the additional amount directly in override mode, otherwise divide outstanding tax only for a positive adjusted divisor and use zero for a nonpositive divisor.

**Conditions**

- The overwrite flag bypasses the payment-day lookup and divisor test.
- Ordinary day adjustment requires both nonzero integer dependence and nonzero integer working days.
- Ordinary division requires a strictly positive adjusted period count.

**Steps**

1. Resolve the current share and replace the current whole period with it.
2. Use the override or calculate the ordinary structured share.

**Formula**

ordinary current structured tax = (annual structured tax − previous paid) ÷ (remaining periods − 1 + share) for positive divisor

**Evidence** [salary_slip.py L1955–1978](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1955-L1978) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestSalarySlip.test_variable_tax_with_zero_remaining_sub_periods`, `TestSalarySlip.test_tax_in_joining_month_when_tax_depends_on_payment_days`, `TestSalarySlip.test_tax_in_relieving_month_when_tax_depends_on_payment_days`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-329"></a>

### H-PAY-SLIP-329 · Immediate tax and stored breakdown

`calculation` · trigger `called-by:SalarySlip.calculate_variable_tax` · applies to Salary Slip · confidence high

Start immediate tax at zero. For nonzero immediate-tax additions in either mode, recompute annual tax on total taxable income and subtract annual structured tax. Add this difference to the current structured amount only outside overwrite mode. Floor at zero before multiplying by the payment-day share. The share is one for an overwrite, otherwise it is payment days divided by integer working days only for a day-dependent component with nonzero integer working days and one in other cases. Store prior paid, annual and current structured tax, immediate tax and both current amounts under this component.

**Conditions**

- The second annual calculation requires nonzero immediate-tax earnings.
- Only ordinary components may use a fractional share or include immediate tax.

**Formula**

current adjusted tax = max(0, current structured + applicable immediate tax) × share

**Evidence** [salary_slip.py L1980–2007](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1980-L2007) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`; [salary_slip.py L1955–1978](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1955-L1978) `SalarySlip.calculate_variable_tax`

**Tests cited** `TestSalarySlip.test_tax_for_recurring_additional_salary`, `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestSalarySlip.test_tax_in_joining_month_when_tax_depends_on_payment_days`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-330"></a>

### H-PAY-SLIP-330 · Slip cost for tax display

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

Skip breakdown without a payroll period. Reset standard exemption, declaration and pre-tax deductions to zero. Compute nontaxable earnings. If prior taxable earnings attribute exists sum pre-exemption past, current and future structured earnings, current extras, unclaimed benefits and nontaxable earnings for slip cost. Otherwise use zero. Add outside income for total earnings.

**Conditions**

- Skip breakdown without a payroll period.
- Reset standard exemption, declaration and pre-tax deductions to zero.
- If prior taxable earnings attribute exists sum pre-exemption past, current and future structured earnings, current extras, unclaimed benefits and nontaxable earnings for slip cost.
- Otherwise use zero.
- Add outside income for total earnings.

**Steps**

1. Skip breakdown without a payroll period.
2. Reset standard exemption, declaration and pre-tax deductions to zero.
3. Compute nontaxable earnings.
4. If prior taxable earnings attribute exists sum pre-exemption past, current and future structured earnings, current extras, unclaimed benefits and nontaxable earnings for slip cost.
5. Otherwise use zero.
6. Add outside income for total earnings.

**Formula**

total earnings = slip cost + other income

**Evidence** [salary_slip.py L1065–1079](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1079) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1115–1126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1115-L1126) `SalarySlip.compute_ctc`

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

**Formula**

nontaxable = past amounts + current ordinary + future ordinary + combined extras

**Evidence** [salary_slip.py L1128–1148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1128-L1148) `SalarySlip.compute_non_taxable_earnings`; [salary_slip.py L1163–1190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1163-L1190) `SalarySlip.get_non_taxable_earnings_for_current_period`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1150–1161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1150-L1161) `SalarySlip.get_future_period_non_taxable_earnings`; [salary_slip.py L1065–1073](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1073) `SalarySlip.compute_income_tax_breakup`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`

**Audit** round 2: incomplete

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

**Formula**

future ordinary = full-day ordinary nontaxable amount × (ceil(remaining) − 1)

**Evidence** [salary_slip.py L1150–1161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1150-L1161) `SalarySlip.get_future_period_non_taxable_earnings`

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

**Formula**

annual deductible = historical + current + projected

**Evidence** [salary_slip.py L1192–1221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1192-L1221) `SalarySlip.compute_annual_deductions_before_tax_calculation`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1065–1099](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1099) `SalarySlip.compute_income_tax_breakup`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

---

<a id="h-pay-slip-334"></a>

### H-PAY-SLIP-334 · Future deduction context

`calculation` · trigger `called-by:SalarySlip.compute_annual_deductions_before_tax_calculation` · applies to Salary Slip · confidence medium

Default offset to one. Monthly shifts start, end and posting independently by offset months. For other frequencies move both boundaries by 6 days per Weekly offset, 13 per Fortnightly or zero for unhandled frequencies and use shifted start as posting. Daily reads an unassigned local start and can fail. Overlay these dates on a copy of current context and float-convert the evaluated result.

**Conditions**

- For other frequencies move both boundaries by 6 days per Weekly offset, 13 per Fortnightly or zero for unhandled frequencies and use shifted start as posting.
- Overlay these dates on a copy of current context and float-convert the evaluated result.

**Steps**

1. Default offset to one.
2. Monthly shifts start, end and posting independently by offset months.
3. For other frequencies move both boundaries by 6 days per Weekly offset, 13 per Fortnightly or zero for unhandled frequencies and use shifted start as posting.
4. Daily reads an unassigned local start and can fail.
5. Overlay these dates on a copy of current context and float-convert the evaluated result.

**Refused when**

- The Daily branch can raise an unbound local error before evaluation.

**Edge cases**

- Bimonthly has no distinct shift branch.

**Porting notes**

- The Weekly and Fortnightly offsets differ from inclusive pay-cycle lengths. Preserve this difference when reproducing projections.

**Open questions**

- What result should replace the unbound local failure for a Daily projection?

**Formula**

projection = floating formula result in shifted context

**Evidence** [salary_slip.py L1223–1247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1223-L1247) `SalarySlip.get_amount_from_formula`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-335"></a>

### H-PAY-SLIP-335 · Displayed taxable amount

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

Skip the display calculation without a payroll period. Otherwise reset standard exemption, declaration and pre-tax deductions to zero. With a slab allowing exemptions, show its standard amount and compute annual exempt deductions. With any slab, declaration equals total exemptions less the displayed standard amount, so a configured standard amount appears in declaration when the exemption switch is off. Subtract nontaxable earnings, pre-tax deductions, declaration and displayed standard from total earnings. Starting at zero, sum prior paid and current payment-day-adjusted tax across all entries in the component map for tax deducted to date.

**Conditions**

- The breakdown must be requested and a payroll period must exist.
- Only a present slab supplies a declaration.
- Only an exemption-enabled slab populates the separate standard and deduction fields.

**Settings**

- Income Tax Slab `allow_tax_exemption` gates submission lookup only.
- Slip `deduct_tax_for_unsubmitted_tax_exemption_proof` selects proof over declaration.
- Income Tax Slab `standard_tax_exemption_amount` applies independently.

**Refused when**

- A component entry missing either required tax value fails the direct lookup.

**Formula**

annual taxable = total earnings − nontaxable − deductions − declaration − standard

**Evidence** [salary_slip.py L1065–1099](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1099) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1249–1256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1249-L1256) `SalarySlip.get_income_tax_deducted_till_date`; [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`; [salary_slip.py L962–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L962-L963) `SalarySlip.calculate_net_pay`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestSalarySlip.test_income_tax_unchanged_on_submit_with_exempted_additional_deduction`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-slip-336"></a>

### H-PAY-SLIP-336 · Tax display roll-forward

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

When the breakdown runs with a period, sum prior paid and current day-adjusted tax across the component map, starting at zero. With both annual and current structured tax attributes, future deductions equal annual structured tax plus immediate tax less that cumulative amount. Display current adjusted tax separately and add only cumulative and future amounts for total tax. Missing immediate and current adjusted amounts default to zero. The scalar amounts come from the last component calculated, while the cumulative sum spans the map. Without both structured attributes leave the three outputs unchanged.

**Conditions**

- A period and requested breakdown are required.
- The last three writes require both structured attributes.

**Refused when**

- A component entry missing either required tax value fails the direct lookup.

**Formula**

total tax = tax through current slip + remaining deductions

**Evidence** [salary_slip.py L1249–1256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1249-L1256) `SalarySlip.get_income_tax_deducted_till_date`; [salary_slip.py L1101–1113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1101-L1113) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1065–1067](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1067) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L962–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L962-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1947–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1947-L1953) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1955–1997](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1955-L1997) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1099–1099](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1099-L1099) `SalarySlip.compute_income_tax_breakup`

**Tests cited** `TestSalarySlip.test_income_tax_breakup_fields`, `TestSalarySlip.test_income_tax_breakup_when_tax_added_via_additional_salary`, `TestSalarySlip.test_tax_in_joining_month_when_tax_depends_on_payment_days`, `TestSalarySlip.test_opening_balances_excluded_from_tax_calculation`

---

<a id="h-pay-slip-337"></a>

### H-PAY-SLIP-337 · Email content

`defaulting` · trigger `called-by:SalarySlip.on_submit` · applies to Salary Slip · confidence high

Read cached employee `prefered_email` and payroll settings. Default to a period-based subject and attachment notice. If a template is configured render subject and response using the slip dictionary. Encryption generates a password and adds policy instructions only without a template.

**Conditions**

- If a template is configured render subject and response using the slip dictionary.
- Encryption generates a password and adds policy instructions only without a template.

**Steps**

1. Read cached employee `prefered_email` and payroll settings.
2. Default to a period-based subject and attachment notice.
3. If a template is configured render subject and response using the slip dictionary.
4. Encryption generates a password and adds policy instructions only without a template.

**Settings**

- Payroll Settings `email_template` replaces both defaults and `encrypt_salary_slips_in_emails` enables `password_policy`.

**Evidence** [salary_slip.py L2314–2333](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2314-L2333) `SalarySlip.email_salary_slip`

**Tests cited** `TestSalarySlip.test_email_salary_slip`, `TestSalarySlip.test_email_salary_slip_with_email_template`, `TestSalarySlip.test_pdf_password_uses_system_date_format`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-338"></a>

### H-PAY-SLIP-338 · PDF password interpolation

`defaulting` · trigger `called-by:SalarySlip.email_salary_slip` · applies to Salary Slip · confidence high

Use cached employee fields as named policy inputs. Wrap datetimes before dates preserving through microseconds and use system date or datetime rendering for ordinary text conversion. Leave other values alone. Interpolate the policy against the resulting map.

**Conditions**

- Wrap datetimes before dates preserving through microseconds and use system date or datetime rendering for ordinary text conversion.

**Steps**

1. Use cached employee fields as named policy inputs.
2. Wrap datetimes before dates preserving through microseconds and use system date or datetime rendering for ordinary text conversion.
3. Leave other values alone.
4. Interpolate the policy against the resulting map.

**Evidence** [salary_slip.py L2615–2623](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2615-L2623) `format_dates_in_system_format`; [salary_slip.py L2600–2601](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2600-L2601) `SystemFormattedDate.__str__`; [salary_slip.py L2607–2612](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2607-L2612) `SystemFormattedDatetime.__str__`; [salary_slip.py L2626–2629](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2626-L2629) `generate_password_for_pdf`

**Tests cited** `TestSalarySlip.test_pdf_password_uses_system_date_format`

---

<a id="h-pay-slip-339"></a>

### H-PAY-SLIP-339 · Queue slip print

`automation` · trigger `called-by:email_salary_slips` · applies to Salary Slip · confidence high

For a receiver attach the named slip print with the chosen password. Set sender, sole recipient, subject, body and slip reference. Schedule after posting date only when it is future. Outside tests enqueue asynchronously on the short queue with timeout 300, otherwise send directly. Without a receiver notify and skip sending.

**Conditions**

- For a receiver attach the named slip print with the chosen password.
- Schedule after posting date only when it is future.
- Outside tests enqueue asynchronously on the short queue with timeout 300, otherwise send directly.
- Without a receiver notify and skip sending.

**Steps**

1. For a receiver attach the named slip print with the chosen password.
2. Set sender, sole recipient, subject, body and slip reference.
3. Schedule after posting date only when it is future.
4. Outside tests enqueue asynchronously on the short queue with timeout 300, otherwise send directly.
5. Without a receiver notify and skip sending.

**Settings**

- Payroll Settings `sender_email` supplies the sender.

**Evidence** [salary_slip.py L2334–2353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2334-L2353) `SalarySlip.email_salary_slip`

**Tests cited** `TestSalarySlip.test_email_salary_slip`, `TestSalarySlip.test_email_salary_slip_with_email_template`, `TestSalarySlip.test_cancel_salary_slip_deletes_unsent_email`

---

<a id="h-pay-slip-340"></a>

### H-PAY-SLIP-340 · Timesheet link and status

`state` · trigger `on_submit, on_cancel` · applies to Salary Slip · confidence high

For each named sheet set the slip link on submission and clear on cancellation. Bypass submitted edit validation, recompute status and save. Begin from document state. Rounded billing percentage at least 100 gives Billed, strictly between zero and 100 gives Partially Billed. A slip link supersedes with Payslip and both invoice and slip give Completed.

**Conditions**

- For each named sheet set the slip link on submission and clear on cancellation.
- Rounded billing percentage at least 100 gives Billed, strictly between zero and 100 gives Partially Billed.
- A slip link supersedes with Payslip and both invoice and slip give Completed.

**Steps**

1. For each named sheet set the slip link on submission and clear on cancellation.
2. Bypass submitted edit validation, recompute status and save.
3. Begin from document state.
4. Rounded billing percentage at least 100 gives Billed, strictly between zero and 100 gives Partially Billed.
5. A slip link supersedes with Payslip and both invoice and slip give Completed.

**Evidence** [salary_slip.py L2355–2362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2355-L2362) `SalarySlip.update_status`; [salary_slip.py L197–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L197-L198) `SalarySlip.on_submit`; [salary_slip.py L247–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L247-L248) `SalarySlip.on_cancel`; [hooks.py L169–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L169-L169) `<module>`; [employee_timesheet.py L9–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_timesheet.py#L9-L23) `EmployeeTimesheet.set_status`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

**Audit** round 2: incomplete

---

<a id="h-pay-slip-341"></a>

### H-PAY-SLIP-341 · Persist slip status

`state` · trigger `on_submit, on_cancel, on_discard` · applies to Salary Slip · confidence high

Write an explicit truthy status directly or compute it if omitted. Discard writes Cancelled directly.

**Conditions**

- Write an explicit truthy status directly or compute it if omitted.

**Steps**

1. Write an explicit truthy status directly or compute it if omitted.
2. Discard writes Cancelled directly.

**Evidence** [salary_slip.py L2364–2368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2364-L2368) `SalarySlip.set_status`; [salary_slip.py L2543–2544](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2543-L2544) `SalarySlip.on_discard`

**Tests cited** `TestSalarySlip.test_status_on_discard`

---

<a id="h-pay-slip-342"></a>

### H-PAY-SLIP-342 · Mapped slip processing

`automation` · trigger `called-by:_make_salary_slip.postprocess` · applies to Salary Slip · confidence high

If frequency is present resolve dates. Pull cached employee bank, account number and salary mode into slip payment fields when available. Calculate working days with preview and reversal arguments before net pay.

**Conditions**

- If frequency is present resolve dates.
- Pull cached employee bank, account number and salary mode into slip payment fields when available.
- Calculate working days with preview and reversal arguments before net pay.

**Steps**

1. If frequency is present resolve dates.
2. Pull cached employee bank, account number and salary mode into slip payment fields when available.
3. Calculate working days with preview and reversal arguments before net pay.

**Evidence** [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2378–2385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2378-L2385) `SalarySlip.pull_emp_details`

**Tests cited** `TestSalaryStructure.test_amount_totals`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-slip-343"></a>

### H-PAY-SLIP-343 · Reprice edited leave

`automation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.SalarySlip.process_salary_based_on_working_days` · applies to Salary Slip · confidence high

Recompute working days using current unpaid leave as the override. Then recalculate net pay without explicitly refreshing cumulative fields here.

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

Reset gross. In timesheet mode equal to one invoke hourly totals. Otherwise reset deductions, sum all present earning and deduction amounts at individual precision without exclusion checks and subtract deductions and loan repayment from gross. In both modes refresh base totals.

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

**Evidence** [salary_slip.py L2392–2408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2392-L2408) `SalarySlip.set_totals`

---

<a id="h-pay-slip-345"></a>

### H-PAY-SLIP-345 · Interactive hourly total

`calculation` · trigger `called-by:SalarySlip.set_totals` · applies to Salary Slip · confidence high

When timesheet mode equals one the interactive totals call resets gross but preserves deductions. Only a nonempty timesheet list resets hours and sums truthy row hours. Otherwise the existing hours remain in use. Multiply hours by hourly rate, convert the hourly rate at the exchange rate and replace every earning matching the cached structure wage component. Add all earnings rounded to their own amount precision, then subtract existing deductions without separately subtracting loans.

**Conditions**

- Timesheet mode must equal one.
- Only a nonempty list replaces stored hours.

**Formula**

hourly interactive net = accumulated gross − stored deductions

**Evidence** [salary_slip.py L2419–2436](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2419-L2436) `SalarySlip.calculate_total_for_salary_slip_based_on_timesheet`; [salary_slip.py L2393–2398](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2393-L2398) `SalarySlip.set_totals`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`

---

<a id="h-pay-slip-346"></a>

### H-PAY-SLIP-346 · Interactive base amounts

`calculation` · trigger `called-by:SalarySlip.set_totals` · applies to Salary Slip · confidence high

Multiply gross, total deduction and net by the floating exchange rate without explicit field rounding. Round net and base net independently to whole units using zero for empty amounts, then refresh wording.

**Conditions**

- Multiply gross, total deduction and net by the floating exchange rate without explicit field rounding.
- Round net and base net independently to whole units using zero for empty amounts, then refresh wording.

**Steps**

1. Multiply gross, total deduction and net by the floating exchange rate without explicit field rounding.
2. Round net and base net independently to whole units using zero for empty amounts, then refresh wording.

**Formula**

base amount = original × exchange rate

**Evidence** [salary_slip.py L2410–2416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2410-L2416) `SalarySlip.set_base_totals`

**Tests cited** `TestSalarySlip.test_multi_currency_salary_slip`

---

<a id="h-pay-slip-347"></a>

### H-PAY-SLIP-347 · Cumulative boundaries

`defaulting` · trigger `called-by:SalarySlip.compute_year_to_date` · applies to Salary Slip · confidence high

Prefer payroll period boundaries when available. Otherwise use fiscal year start and end for the slip start date and company.

**Conditions**

- Prefer payroll period boundaries when available.
- Otherwise use fiscal year start and end for the slip start date and company.

**Steps**

1. Prefer payroll period boundaries when available.
2. Otherwise use fiscal year start and end for the slip start date and company.

**Evidence** [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`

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

- A later submitted slip can enter the sum for an earlier slip.

**Formula**

year-to-date net or gross = qualifying sum + current value

**Evidence** [salary_slip.py L2438–2460](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2438-L2460) `SalarySlip.compute_year_to_date`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`; [salary_slip.py L118–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L118-L119) `SalarySlip.payroll_period`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSalarySlip.test_year_to_date_computation`

**Audit** round 1: incomplete, then corrected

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

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-slip-350"></a>

### H-PAY-SLIP-350 · Component accumulation

`calculation` · trigger `called-by:SalarySlip.validate` · applies to Salary Slip · confidence high

Use the containing payroll period or the company fiscal year covering slip start. For each current earning, deduction and employer contribution, sum detail amounts for the same component across other submitted employee slips starting on or after period start and ending strictly before period end. The direct join does not constrain the historical child table or impose a cutoff at the current slip. Add this row’s amount to the numeric sum or zero.

**Conditions**

- The payroll period takes priority over fiscal year.
- Only other submitted employee slips inside the stated bounds contribute.

**Porting notes**

- One aggregate query runs per row.

**Formula**

row cumulative = matching history + current row

**Evidence** [salary_slip.py L2482–2508](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2482-L2508) `SalarySlip.compute_component_wise_year_to_date`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`

**Tests cited** `TestSalarySlip.test_component_wise_year_to_date_computation`

---

<a id="h-pay-slip-351"></a>

### H-PAY-SLIP-351 · Leave snapshot

`calculation` · trigger `called-by:SalarySlip.validate` · applies to Salary Slip · confidence medium

Always clear existing leave details. If display is enabled, request employee allocations as of slip end in salary mode after checking access. For each type, store allocated days, the available display balance, usage as the negated movement from allocation start through slip end, pending days and positive expiry. Pending days sum full durations of open applications for that employee and type with at least one endpoint in the inclusive interval, or zero if absent. Compute expiry before rounding and floor it at zero. Round each quantity at integer system float precision or 2 if falsy.

**Conditions**

- The display option gates the query and repopulation only.
- The employee user, leave approver or a user with employee read access may request this snapshot.
- Only types returned by the allocation service produce rows.

**Settings**

- Payroll Settings `show_leave_balances_in_salary_slip` enables rows. System Settings `float_precision` controls precision.

**Refused when**

- With no leave application supplied, access requires the employee user, leave approver or employee read permission.

**Open questions**

- How do allocation-specific expiry and carry-forward rules affect the external leave balance returned?

**Formula**

expired = max(allocated − remaining − taken, 0)

**Evidence** [salary_slip.py L2522–2541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2541) `SalarySlip.add_leave_balances`; [leave_application.py L1009–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1043) `get_leave_details`; [leave_application.py L1601–1614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1601-L1614) `validate_leave_access`; [leave_application.py L1186–1199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1186-L1199) `get_leaves_pending_approval_for_period`; [leave_application.py L1080–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1080-L1104) `get_leave_balance_on`

**Tests cited** `TestSalarySlip.test_leave_details`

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

**Audit** round 1: incomplete, then corrected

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

**Evidence** [salary_slip.js L311–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L311-L345) `<module>`; [salary_slip.js L136–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L136-L138) `<module>`

---

<a id="h-pay-slip-360"></a>

### H-PAY-SLIP-360 · Manual detail defaults

`defaulting` · trigger `client` · applies to Salary Slip · confidence high

After successful retrieval of a selected component copy condition, formula mode, statistical, payment-day, both exclusion, variable tax, taxable and flexible flags. Copy formula when formula-based and amount otherwise. Refresh all three groups. Switching formula mode on clears amount and switching off clears formula.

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
