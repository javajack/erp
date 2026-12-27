---
title: "H-HR-RPT: rules 166 to 252"
description: "Rule catalogue for HR reports and pages, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [HR reports and pages](/kb/hr/h-hr-rpt/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-hr-rpt-166"></a>

### H-HR-RPT-166 · Leave type columns

`report` · trigger `called-by:get_columns` · applies to Leave Type · confidence high

In the summarised view every Leave Type in the system, read without permission or company restriction, gets a Float column labelled with its name and keyed by the scrubbed name, whether or not anyone took it.

**Edge cases**

- A Leave Type whose scrubbed name equals another column key would share that column's value.

**Evidence** [monthly_attendance_sheet.py L191–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L191-L197) `get_columns_for_leave_types`

---

<a id="h-hr-rpt-167"></a>

### H-HR-RPT-167 · Finding a person

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.search_employees;client` · applies to Employee · confidence high

The search text is cut to 140 characters. It returns at most 20 Active employees of the company whose name or id contains the text, ordered by name; with no text, the first 20 in tree order (`lft`). The chart access check runs first. Each match carries only id, name, image, designation and department name, and the text is used inside a pattern match without escaping. A non-empty text matches when either `employee_name` or the record id contains it, and matches are ordered by `employee_name`.

**Refused when**

- The user may not see the chart of the company (chart access rule).

**Evidence** [organizational_chart.py L202–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L202-L214) `search_employees`; [organizational_chart.py L17–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L17-L18) `<module>`; [organizational_chart.py L39–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L39-L56) `check_access`; [organizational_chart.py L203–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L203-L214) `search_employees`

**Tests cited** `TestOrganizationalChart.test_search_employees`

---

<a id="h-hr-rpt-168"></a>

### H-HR-RPT-168 · Dates of the period

`calculation` · trigger `called-by:get_columns_for_days;called-by:get_attendance_status_for_summarized_view;called-by:get_attendance_status_for_detailed_view` · applies to Attendance · confidence high

With basis Month the period is every day from 1 to the last day of the chosen month and year. With Date Range it is every date from `start_date` to `end_date` inclusive. Any other basis gives an empty list.

**Evidence** [monthly_attendance_sheet.py L214–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L214-L225) `get_dates_in_period`; [__init__.py L33–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L33-L36) `get_date_range`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarised_view_with_date_range_across_month_boundary`

---

<a id="h-hr-rpt-169"></a>

### H-HR-RPT-169 · Days in the month

`calculation` · trigger `called-by:get_dates_in_period;called-by:get_date_range_from_filters` · applies to Attendance · confidence high

The number of days in the month is the calendar length of the chosen `month` in the chosen `year` (both converted to integers), leap years included.

**Evidence** [monthly_attendance_sheet.py L228–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L228-L229) `get_total_days_in_month`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-170"></a>

### H-HR-RPT-170 · Period condition of the attendance sheet

`calculation` · trigger `called-by:get_attendance_records;called-by:get_employee_related_details;called-by:get_attendance_summary_and_days;called-by:get_leave_summary;called-by:get_entry_exits_summary` · applies to Attendance, Employee · confidence high

The period test of the Monthly Attendance Sheet is applied to whichever date field is given. For Month, the date's month and year must equal the filters. For Date Range, the date must be on or after `start_date` and on or before `end_date`. Any other filter basis gives no condition.

**Evidence** [monthly_attendance_sheet.py L232–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L232-L236) `get_date_condition`

---

<a id="h-hr-rpt-171"></a>

### H-HR-RPT-171 · Attendance sheet rows and grouping

`report` · trigger `called-by:execute` · applies to Attendance, Employee · confidence high

The sheet loads the employees (rule [H-HR-RPT-175](/kb/rules/h-hr-rpt-2/#h-hr-rpt-175)) and then their holidays (rule [H-HR-RPT-176](/kb/rules/h-hr-rpt-2/#h-hr-rpt-176)), flattening the groups for the holiday lookup when `group_by` is set. Without grouping the rows are those of rule [H-HR-RPT-178](/kb/rules/h-hr-rpt-2/#h-hr-rpt-178). With grouping, each non-empty group value is processed in sorted order, and when it yields at least one row, a header row holding only the group value is put before its rows. A group with no rows adds nothing.

**Edge cases**

- Employees whose group value is empty are left out of a grouped sheet, although they still count in the chart.

**Evidence** [monthly_attendance_sheet.py L239–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L239-L269) `get_data`

**Tests cited** `TestMonthlyAttendanceSheet.test_attendance_with_group_by_filter`

---

<a id="h-hr-rpt-172"></a>

### H-HR-RPT-172 · Attendance records read

`report` · trigger `called-by:get_attendance_map` · applies to Attendance, Employee · confidence high

The sheet reads Attendance with docstatus 1, of the searched companies and in the period, with the user's permission conditions on Attendance, taking employee, date, status and shift, ordered by employee and date. A Half Day with `half_day_status` Present or Absent is renamed to the matching Half Day/Other Half status. The `employee` filter is applied to the record. When a `department`, `branch`, `status` or `employment_type` filter is filled, the Employee record is joined and matched on it, a department of All Departments being ignored.

**Evidence** [monthly_attendance_sheet.py L318–366](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L318-L366) `get_attendance_records`

**Tests cited** `TestMonthlyAttendanceSheet.test_attendance_with_employment_type_filter`, `TestMonthlyAttendanceSheet.test_attendance_with_department_and_branch_filter_combined`

---

<a id="h-hr-rpt-173"></a>

### H-HR-RPT-173 · User permission restriction on sheet attendance

`permission` · trigger `called-by:get_attendance_records` · applies to Attendance · confidence high

The permission condition on the sheet's attendance read comes from the user's match filters for Attendance. For each restricted link target, the record's link fields to that target (or its name, when the target is Attendance itself) must be among the allowed values. Unless the system setting `apply_strict_user_permissions` is on, a record with that link field empty is also allowed. This restriction affects the attendance map and therefore the detailed rows and the chart, not the employee list or the summary queries.

**Settings**

- System Settings `apply_strict_user_permissions`: when on, records with an empty restricted link field are hidden.

**Edge cases**

- In the summarised view a user can see totals for employees whose attendance the restriction hides, provided the map is not empty overall.
- When several fields link to the same target, only the condition of the last one is kept.

**Evidence** [utils.py L2914–2941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2914-L2941) `build_qb_match_conditions`; [monthly_attendance_sheet.py L343–347](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L343-L347) `get_attendance_records`; [monthly_attendance_sheet.py L605–610](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L605-L610) `get_attendance_summary_and_days`

---

<a id="h-hr-rpt-174"></a>

### H-HR-RPT-174 · Attendance map by employee and shift

`calculation` · trigger `called-by:execute` · applies to Attendance · confidence high

Attendance records are arranged by employee, then shift, then date, a non-leave record without a shift using an empty shift; a later record for the same key replaces an earlier one. On Leave records are set aside and applied afterwards: each leave date is written as On Leave into every shift row the employee has, replacing any other status. An employee with only leave records gets one row, under the shift of their first leave group, holding all their leave dates.

**Edge cases**

- A leave-only row with no shift keeps an empty value rather than empty text.
- Records of the same employee, shift and date have no defined order, so which wins is not fixed.

**Evidence** [monthly_attendance_sheet.py L288–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L288-L315) `get_attendance_map`

**Tests cited** `TestMonthlyAttendanceSheet.test_single_shift_with_leaves_in_detailed_view`, `TestMonthlyAttendanceSheet.test_single_leave_record`

---

<a id="h-hr-rpt-175"></a>

### H-HR-RPT-175 · Employees on the attendance sheet

`report` · trigger `called-by:get_data` · applies to Employee · confidence high

The sheet's employees are all Employee records of the searched companies, narrowed by the `employee`, `department` (except All Departments), `branch`, `status` and `employment_type` filters. Name, designation, grade, department, branch, company and joining date are read, and `joined_in_current_period` is 1 when the joining date falls in the period, else 0. No record permission condition is applied. With `group_by`, the records are sorted and grouped by the lower-cased field name (branch, grade, department or designation), an empty value becoming empty text.

**Edge cases**

- An employee who left or joined outside the period is still listed when the filters match.

**Evidence** [monthly_attendance_sheet.py L369–433](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L369-L433) `get_employee_related_details`

**Tests cited** `TestMonthlyAttendanceSheet.test_attendance_with_branch_filter`

---

<a id="h-hr-rpt-176"></a>

### H-HR-RPT-176 · Holidays collected per employee

`calculation` · trigger `called-by:get_data (Monthly Attendance Sheet and Employees working on a holiday)` · applies to Holiday List Assignment, Holiday, Employee · confidence high

The holiday list ranges of all employees are resolved at once for the period (rule [H-HR-RPT-155](/kb/rules/h-hr-rpt-1/#h-hr-rpt-155)), for the sheet using each employee's `company`. All Holiday entries of the lists involved, between the earliest range start and latest range end, are read in one query ordered by date, and each employee receives only the entries falling inside their own ranges for that list, both ends inclusive. Weekly offs are included. Employees with no holidays are absent from the result, and with no employees or no ranges it is empty.

**Evidence** [monthly_attendance_sheet.py L436–447](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L436-L447) `get_employee_holiday_map`; [holiday_list.py L76–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L76-L117) `get_holidays_in_ranges_map`

**Tests cited** `TestMonthlyAttendanceSheet.test_multiple_holiday_list_assignments_in_detailed_view`, `TestMonthlyAttendanceSheet.test_multiple_holiday_list_assignments_in_summarized_view`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-177"></a>

### H-HR-RPT-177 · Start and end of the period

`calculation` · trigger `called-by:get_employee_holiday_map` · applies to Attendance · confidence high

With basis Month the period runs from day 01 to the last day of the chosen month and year. With any other basis it runs from `start_date` to `end_date`. Both ends are returned as dates.

**Evidence** [monthly_attendance_sheet.py L450–457](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L450-L457) `get_date_range_from_filters`

---

<a id="h-hr-rpt-178"></a>

### H-HR-RPT-178 · Which employees get rows

`report` · trigger `called-by:get_data` · applies to Attendance, Employee · confidence high

For each employee, in the summarised view, the day totals (rule [H-HR-RPT-180](/kb/rules/h-hr-rpt-2/#h-hr-rpt-180)) are computed and an employee with none is skipped; otherwise one row is made of employee and name, then zero defaults, then day totals, leave totals by type and late and early counts, later values overriding earlier ones. In the detailed view an employee with no entry in the attendance map is skipped; otherwise one row per shift is added and every one carries employee and name.

**Edge cases**

- The summarised view decides inclusion from its own attendance query, not from the permission-filtered map.

**Evidence** [monthly_attendance_sheet.py L460–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L460-L498) `get_rows`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarized_view`

---

<a id="h-hr-rpt-179"></a>

### H-HR-RPT-179 · Zero defaults of the summary row

`defaulting` · trigger `called-by:get_rows` · applies to Attendance · confidence high

Before a summary row is filled, every Float column of the sheet is set to 0.0, so a leave type with no leave shows zero. The column list, including the Leave Type read, is rebuilt for every employee.

**Porting notes**

- The column list and the leave types are queried once per employee row.

**Evidence** [monthly_attendance_sheet.py L501–504](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L501-L504) `set_defaults_for_summarized_view`

---

<a id="h-hr-rpt-180"></a>

### H-HR-RPT-180 · Summarised day totals

`calculation` · trigger `called-by:get_rows` · applies to Attendance, Holiday · confidence high

An employee whose attendance sums are all zero or empty gets no summary row, even if the period has holidays. Total present is the count of Present or Work From Home records plus the half day present and half day worked portions. Total leaves is the count of On Leave records plus half day leave portions. Total absent is the count of Absent records plus half day absent portions. The portions are defined in rule [H-HR-RPT-182](/kb/rules/h-hr-rpt-2/#h-hr-rpt-182); no rounding is applied.

**Formula**

present = full present days + half day present + half day worked; leaves = on leave days + half day leave; absent = absent days + half day absent

**Evidence** [monthly_attendance_sheet.py L513–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L513-L515) `get_attendance_status_for_summarized_view`; [monthly_attendance_sheet.py L531–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L531-L539) `get_attendance_status_for_summarized_view`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarized_view`

---

<a id="h-hr-rpt-181"></a>

### H-HR-RPT-181 · Holidays and unmarked days

`calculation` · trigger `called-by:get_rows` · applies to Attendance, Holiday · confidence high

Each date of the period that has no submitted attendance is classified, except dates before the joining date of an employee who joined within the period. A weekly off or holiday (rule [H-HR-RPT-184](/kb/rules/h-hr-rpt-2/#h-hr-rpt-184)) adds 1 to total holidays; a date with neither adds 1 to unmarked days.

**Edge cases**

- Future dates of the period are counted.
- No relieving date is considered.
- A holiday on which attendance exists is not counted in total holidays.
- For an employee whose joining date is after the period, no date is skipped.

**Evidence** [monthly_attendance_sheet.py L517–529](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L517-L529) `get_attendance_status_for_summarized_view`

---

<a id="h-hr-rpt-182"></a>

### H-HR-RPT-182 · How half days are split in the summary

`calculation` · trigger `called-by:get_attendance_status_for_summarized_view` · applies to Attendance · confidence high

The summary sums the employee's Attendance with docstatus 1, in the searched companies and period. Present or Work From Home counts 1 present, Absent 1 absent, On Leave 1 leave. For a Half Day there are two halves. First, when `leave_application` is filled 0.5 goes to half day leave, otherwise 0.5 to half day worked. Second, when `half_day_status` is Absent 0.5 goes to half day absent, otherwise (including empty) 0.5 to half day present. The distinct attendance dates of the same selection are also returned for the unmarked day count. Neither query applies a record permission condition.

**Edge cases**

- A Half Day with a leave application and other half present gives 0.5 leave and 0.5 present.
- A Half Day without a leave application and other half present gives 1 present.
- A Half Day without a leave application and other half absent gives 0.5 present and 0.5 absent.
- Records of several shifts on one date are each counted.

**Formula**

present = present or work from home records + half day present + half day worked; leaves = on leave records + half day leave; absent = absent records + half day absent

**Evidence** [monthly_attendance_sheet.py L542–625](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L542-L625) `get_attendance_summary_and_days`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarized_view_with_leave_backed_half_day`

---

<a id="h-hr-rpt-183"></a>

### H-HR-RPT-183 · Detailed day cells

`report` · trigger `called-by:get_rows` · applies to Attendance, Holiday · confidence high

In the detailed view each shift row has one cell per date of the period, holding the code of the recorded status. Only when nothing is recorded and the employee has holidays is the date's holiday or weekly off code used (rule [H-HR-RPT-184](/kb/rules/h-hr-rpt-2/#h-hr-rpt-184)). A status without a code, such as a Half Day with no `half_day_status`, and a date with neither, are left blank; in the former case the holiday is not used.

**Edge cases**

- The joining date is not considered, and future holidays are shown.

**Evidence** [monthly_attendance_sheet.py L637–659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L637-L659) `get_attendance_status_for_detailed_view`; [monthly_attendance_sheet.py L26–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L26-L35) `<module>`; [monthly_attendance_sheet.py L324–333](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L324-L333) `get_attendance_records`

**Tests cited** `TestMonthlyAttendanceSheet.test_detailed_view`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-184"></a>

### H-HR-RPT-184 · Holiday or weekly off for a date

`calculation` · trigger `called-by:get_attendance_status_for_summarized_view;called-by:get_attendance_status_for_detailed_view` · applies to Holiday · confidence high

The first holiday entry on the date decides: Weekly Off when marked `weekly_off`, otherwise Holiday. With no entry there is no status.

**Evidence** [monthly_attendance_sheet.py L662–672](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L662-L672) `get_holiday_status`

---

<a id="h-hr-rpt-185"></a>

### H-HR-RPT-185 · Leave totals by type

`calculation` · trigger `called-by:get_rows` · applies to Attendance, Leave Type · confidence high

Leave totals by type sum the employee's Attendance with docstatus 1 in the searched companies and period that has a `leave_type`, grouped by type: a Half Day counts 0.5 and any other record 1. Totals are keyed by the scrubbed leave type name. No record permission condition is applied.

**Edge cases**

- The half is counted whether or not a leave application backs it.
- The type condition lets an empty-text leave type through; only a null one is excluded.
- These columns are computed independently of Total Leaves and need not add up to it.

**Evidence** [monthly_attendance_sheet.py L675–703](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L675-L703) `get_leave_summary`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-186"></a>

### H-HR-RPT-186 · Late entry and early exit totals

`calculation` · trigger `called-by:get_rows` · applies to Attendance · confidence high

For the employee's Attendance with docstatus 1 in the searched companies and period, total late entries is the number of records with `late_entry` equal to 1 and total early exits the number with `early_exit` equal to 1, whatever their status. No record permission condition is applied.

**Evidence** [monthly_attendance_sheet.py L706–731](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L706-L731) `get_entry_exits_summary`

---

<a id="h-hr-rpt-187"></a>

### H-HR-RPT-187 · Years offered by the sheet filter

`report` · trigger `api:hrms.hr.report.monthly_attendance_sheet.monthly_attendance_sheet.get_attendance_years;client` · applies to Attendance · confidence high

`get_attendance_years` returns the distinct years of all Attendance records, latest first, one per line; with no attendance it returns the current year. It applies no company, document status or permission filter. The browser sets these as the year choices and selects the first. The years are loaded when the report page opens.

**Evidence** [monthly_attendance_sheet.py L734–747](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L734-L747) `get_attendance_years`; [monthly_attendance_sheet.js L146–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L146-L155) `<module>`; [monthly_attendance_sheet.js L66–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L66-L71) `<module>`; [monthly_attendance_sheet.js L146–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L146-L156) `<module>`; [monthly_attendance_sheet.py L734–747](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L734-L747) `get_attendance_years`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-188"></a>

### H-HR-RPT-188 · Attendance sheet chart

`calculation` · trigger `called-by:execute` · applies to Attendance · confidence high

The sheet's line chart has one point per date of the period with three series, Absent (red), Present (green) and Leave (blue), taken from every employee and shift of the attendance map. Each shift row adds 1 to absent for Absent, 1 to present for Present or Work From Home, and 0.5 to present and 0.5 to leave for a plain Half Day. On Leave adds 1 to leave once per employee and date, the remaining shifts of that employee being skipped.

**Edge cases**

- Half days with a half day status were renamed when read (rule [H-HR-RPT-172](/kb/rules/h-hr-rpt-2/#h-hr-rpt-172)), so they match none of these cases and are not charted.
- Holidays are not counted.
- Employees left out of the grouped rows are still charted.
- An employee present in two shifts on a date counts twice.

**Evidence** [monthly_attendance_sheet.py L750–792](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L750-L792) `get_chart_data`

**Tests cited** `TestMonthlyAttendanceSheet.test_chart_respects_user_permissions`

---

<a id="h-hr-rpt-189"></a>

### H-HR-RPT-189 · Project Profitability run

`report` · trigger `report:Project Profitability` · applies to Timesheet, Salary Slip, Sales Invoice · confidence high

The Project Profitability report fetches the rows (rule [H-HR-RPT-191](/kb/rules/h-hr-rpt-2/#h-hr-rpt-191)), computes utilisation, cost and profit on them (rule [H-HR-RPT-192](/kb/rules/h-hr-rpt-2/#h-hr-rpt-192)), and returns the columns, rows, no message and the chart (rule [H-HR-RPT-195](/kb/rules/h-hr-rpt-2/#h-hr-rpt-195)).

**Evidence** [project_profitability.py L9–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L9-L13) `execute`; [project_profitability.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L16-L19) `get_data`

**Tests cited** `TestProjectProfitability.test_project_profitability`

---

<a id="h-hr-rpt-190"></a>

### H-HR-RPT-190 · Project Profitability filters and access

`permission` · trigger `client; report:Project Profitability` · applies to Timesheet, Salary Slip, Project · confidence high

The browser requires company (default: the user's), `start_date` (default: one month before today) and `end_date` (default: today), offers customer, employee (limited to the company) and project, and clears the employee when the company changes. The report is defined on Timesheet for HR User, Accounts User, Employee, Projects User, Manufacturing User, Employee Self Service and HR Manager. The row query adds no record permission condition (rule [H-HR-RPT-191](/kb/rules/h-hr-rpt-2/#h-hr-rpt-191)).

**Edge cases**

- Any user holding one of these roles can see the gross pay of other employees through this report.

**Evidence** [project_profitability.js L5–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.js#L5-L59) `<module>`; [project_profitability.json L19–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.json#L19-L44) `<module>`; [project_profitability.py L55–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L55-L77) `get_rows`; [project_profitability.js L1–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.js#L1-L60) `<module>`

---

<a id="h-hr-rpt-191"></a>

### H-HR-RPT-191 · Timesheets counted for profitability

`report` · trigger `called-by:get_data` · applies to Timesheet, Salary Slip, Sales Invoice · confidence high

A row comes from a Timesheet that is listed both on a submitted Salary Slip and on a submitted Sales Invoice; other timesheets are absent. Each filled filter narrows the rows: `company` on the timesheet, `start_date` on or after and `end_date` on or before the timesheet's dates, `customer` on the invoice, `employee` and `project` (`parent_project`) on the timesheet. Duplicate rows are removed. A row carries the invoice's customer name, name and `base_grand_total`, the timesheet's employee, title (as employee name), project, dates and billed hours, and the slip's name, `base_gross_pay` and `total_working_days`. No ordering and no record permission condition is applied.

**Edge cases**

- The invoice total and the gross pay are taken whole, so they repeat on every timesheet sharing the invoice or slip.
- A timesheet on several submitted invoices or slips gives one row per combination.
- The timesheet's own docstatus is not checked.

**Evidence** [project_profitability.py L22–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L22-L77) `get_rows`

**Tests cited** `TestProjectProfitability.test_project_profitability`

---

<a id="h-hr-rpt-192"></a>

### H-HR-RPT-192 · Utilisation, fractional cost and profit

`calculation` · trigger `called-by:get_data` · applies to Salary Slip, HR Settings · confidence high

Before any row, the standard working hours are read (rule [H-HR-RPT-194](/kb/rules/h-hr-rpt-2/#h-hr-rpt-194)). Precision is the system default `float_precision`, or 2 when that is empty or 0. For each row, utilisation is billed hours divided by (total working days of the slip times standard working hours), rounded to that precision. Fractional cost is base gross pay times the rounded utilisation, and profit is the invoice base grand total minus base gross pay times the rounded utilisation, each rounded to the same precision. Missing amounts count as 0. A row whose working days are 0 or less refuses the whole report.

**Settings**

- System default `float_precision` sets the precision (fallback 2).
- The system rounding method decides how halves round; see rule [H-HR-RPT-193](/kb/rules/h-hr-rpt-2/#h-hr-rpt-193).

**Refused when**

- A salary slip on a row has total working days of 0 or less; the message names the slip and links to it.

**Edge cases**

- Utilisation is a ratio that is not converted to a percentage figure and is not capped.
- Profit can be negative.
- The hours are one timesheet's while the days and pay are the whole slip's.

**Formula**

u = round(hours / (days * std), p); cost = round(pay * u, p); profit = round(total - pay * u, p)

**Evidence** [project_profitability.py L80–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L80-L103) `calculate_cost_and_profit`

**Tests cited** `TestProjectProfitability.test_project_profitability`

---

<a id="h-hr-rpt-193"></a>

### H-HR-RPT-193 · Rounding used by the profitability figures

`calculation` · trigger `called-by:calculate_cost_and_profit` · applies to Timesheet · confidence high

The `flt` conversion used for utilisation, fractional cost and profit turns a missing or unconvertible value into 0.0 and, given a precision, rounds with the system setting `rounding_method`. When that is not set the method is Banker's Rounding (legacy); the other choices are Banker's Rounding and Commercial Rounding, and any other name is refused.

**Settings**

- System Settings `rounding_method`.

**Refused when**

- The configured rounding method is unknown.

**Evidence** [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [project_profitability.py L93–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L93-L101) `calculate_cost_and_profit`

---

<a id="h-hr-rpt-194"></a>

### H-HR-RPT-194 · Standard working hours required

`validation` · trigger `called-by:calculate_cost_and_profit` · applies to HR Settings · confidence high

The report reads HR Settings `standard_working_hours` and refuses to run when it is empty or zero. The check happens before the rows are processed, so it also applies when there are no rows.

**Settings**

- HR Settings `standard_working_hours`.

**Refused when**

- Standard Working Hours is not set; the message asks to set it in HR Settings.

**Evidence** [project_profitability.py L106–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L106-L116) `get_standard_working_hours`; [project_profitability.py L81–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L81-L84) `calculate_cost_and_profit`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-195"></a>

### H-HR-RPT-195 · Profitability chart

`report` · trigger `called-by:execute` · applies to Timesheet · confidence high

With at least one row the report shows a bar chart with one bar per row: the value is the row's utilisation and the label is the employee name and the timesheet end date. The single series is named Utilization. With no rows no chart is returned.

**Evidence** [project_profitability.py L119–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L119-L135) `get_chart_data`

---

<a id="h-hr-rpt-196"></a>

### H-HR-RPT-196 · Profitability columns

`report` · trigger `report:Project Profitability` · applies to Timesheet · confidence high

The columns are customer, employee, employee name, Sales Invoice, timesheet, project, Bill Amount (`base_grand_total`), Cost (`base_gross_pay`, the whole gross pay), profit, utilisation, fractional cost (typed Int), total billed hours (typed Int), start date, end date and Currency. The money columns take their currency from the `currency` field, which the row query does not fill.

**Edge cases**

- The amounts are company-currency (base) values, shown without a row currency.

**Evidence** [project_profitability.py L138–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L138-L219) `get_columns`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-197"></a>

### H-HR-RPT-197 · Recruitment Analytics run

`report` · trigger `report:Recruitment Analytics` · applies to Staffing Plan, Job Opening, Job Applicant, Job Offer · confidence high

The Recruitment Analytics report replaces missing filters with an empty set and returns its columns and the rows of rule [H-HR-RPT-198](/kb/rules/h-hr-rpt-2/#h-hr-rpt-198): staffing plan, job opening, job applicant, applicant name, application status, job offer, designation, offer date and job offer status. There is no chart and no total. It is defined on Staffing Plan for the roles HR Manager and HR User.

**Conditions**

- The browser requires `company` (default: the user's) and `on_date` (default: today).

**Edge cases**

- The job offer column names its link target with a lower-case j (`job Offer`), unlike the document type.

**Evidence** [recruitment_analytics.py L9–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L9-L18) `execute`; [recruitment_analytics.py L21–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L21-L66) `get_columns`; [recruitment_analytics.js L5–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.js#L5-L23) `<module>`; [recruitment_analytics.json L17–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.json#L17-L27) `<module>`

---

<a id="h-hr-rpt-198"></a>

### H-HR-RPT-198 · Recruitment chain

`report` · trigger `called-by:execute` · applies to Staffing Plan, Job Opening · confidence high

The report reads the staffing plans (rule [H-HR-RPT-199](/kb/rules/h-hr-rpt-2/#h-hr-rpt-199)), takes their distinct names, reads the openings of those plans (rule [H-HR-RPT-202](/kb/rules/h-hr-rpt-2/#h-hr-rpt-202)), the applicants of those openings (rule [H-HR-RPT-203](/kb/rules/h-hr-rpt-2/#h-hr-rpt-203)) and the offers of those applicants (rule [H-HR-RPT-204](/kb/rules/h-hr-rpt-2/#h-hr-rpt-204)), then emits rows plan by plan. Only plans with at least one returned opening appear, in the order their first opening was returned, not the order the plans were read.

**Evidence** [recruitment_analytics.py L69–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L69-L81) `get_data`

---

<a id="h-hr-rpt-199"></a>

### H-HR-RPT-199 · Staffing plans counted

`report` · trigger `called-by:get_data` · applies to Staffing Plan · confidence high

The plans counted are Staffing Plans of the filtered company whose `to_date` is strictly after `on_date` and that the user is permitted to see, joined to their Staffing Plan Detail lines. A plan with no detail line is not found, and a plan with several lines is returned once per line (the names are de-duplicated afterwards).

**Edge cases**

- No document status condition is applied, so draft and cancelled plans are included.
- The plan's start date is not compared, so a plan that starts after `on_date` counts.
- A plan ending exactly on `on_date` is excluded.

**Evidence** [recruitment_analytics.py L119–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L119-L153) `get_staffing_plan`

---

<a id="h-hr-rpt-200"></a>

### H-HR-RPT-200 · Opening rows

`report` · trigger `called-by:get_data` · applies to Job Opening · confidence high

For a staffing plan, each of its openings adds a row holding only the plan and the opening, immediately followed by that opening's applicant rows (rule [H-HR-RPT-201](/kb/rules/h-hr-rpt-2/#h-hr-rpt-201)). A plan that is not in the opening map adds nothing.

**Evidence** [recruitment_analytics.py L84–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L84-L95) `get_parent_row`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-201"></a>

### H-HR-RPT-201 · Applicant rows

`report` · trigger `called-by:get_parent_row` · applies to Job Applicant, Job Offer · confidence high

Each applicant of an opening is a row indented by 1 with the applicant id, name and status. When the applicant has offers, only the first one returned is shown, with its name, status, designation and offer date written as day-month-year. An opening with no applicants adds no applicant rows.

**Edge cases**

- The offer date is formatted without a null check, so an offer without one would fail the whole report; the offer field is mandatory in the form definition.

**Evidence** [recruitment_analytics.py L98–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L98-L116) `get_child_row`; [job_offer.json L133–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L133-L138) `<module>`

---

<a id="h-hr-rpt-202"></a>

### H-HR-RPT-202 · Openings per plan

`report` · trigger `called-by:get_data` · applies to Job Opening · confidence high

For the distinct staffing plan names, the report reads Job Openings through a permission-checked list, keeping those whose `staffing_plan` is one of the names and whose `company` is the filtered company. They are grouped by plan in the order returned and their names are collected for the applicant read. Opening status and publication are not filtered.

**Evidence** [recruitment_analytics.py L156–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L156-L174) `get_job_opening`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-203"></a>

### H-HR-RPT-203 · Applicants per opening

`report` · trigger `called-by:get_data` · applies to Job Applicant · confidence high

Job Applicants are read through a permission-checked list, keeping those whose `job_title` (the link to the opening) is one of the collected openings, with name, applicant name and status. They are grouped by opening in the order returned and their names are collected for the offer read. No company or status filter is applied.

**Evidence** [recruitment_analytics.py L177–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L177-L195) `get_job_applicant`

---

<a id="h-hr-rpt-204"></a>

### H-HR-RPT-204 · Offers per applicant

`report` · trigger `called-by:get_data` · applies to Job Offer · confidence high

Job Offers are read through a permission-checked list, keeping those whose `job_applicant` is one of the collected applicants and whose `company` is the filtered company, with name, status, `offer_date` and designation. All matching offers are grouped by applicant in the order returned; only the first is displayed (rule [H-HR-RPT-201](/kb/rules/h-hr-rpt-2/#h-hr-rpt-201)). No document status filter is applied.

**Evidence** [recruitment_analytics.py L198–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L198-L214) `get_job_offer`

---

<a id="h-hr-rpt-205"></a>

### H-HR-RPT-205 · Shift Attendance run and columns

`report` · trigger `report:Shift Attendance` · applies to Attendance · confidence high

The Shift Attendance report returns, in this order, fixed columns, the rows of rule [H-HR-RPT-207](/kb/rules/h-hr-rpt-2/#h-hr-rpt-207), no message, the chart of rule [H-HR-RPT-220](/kb/rules/h-hr-rpt-2/#h-hr-rpt-220) and the summary of rule [H-HR-RPT-219](/kb/rules/h-hr-rpt-2/#h-hr-rpt-219). The columns are employee, a hidden employee name, shift, attendance date, status, shift start and end time, in and out time, total working hours, late entry by, early exit by, department, company, actual shift start and end, and the attendance id.

**Evidence** [shift_attendance.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L14-L19) `execute`; [shift_attendance.py L22–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L22-L132) `get_columns`

---

<a id="h-hr-rpt-206"></a>

### H-HR-RPT-206 · Shift Attendance browser filters, highlighting and roles

`defaulting` · trigger `client; report:Shift Attendance` · applies to Attendance · confidence high

The browser requires `from_date` and `to_date` (default: start and end of the current month) and `company` (default: the user's). It offers employee (limited to the company and cleared when it changes), employment type (hidden from users who cannot read Employment Type), shift, department, the Late Entry and Early Exit checks, `consider_grace_period` (on by default) and `include_attendance_without_checkins` (off by default). The in time of a row flagged `late_entry` and the out time of a row flagged `early_exit` are shown red. The report is defined on Attendance for HR User, System Manager, HR Manager, Employee Self Service and Employee.

**Evidence** [shift_attendance.js L5–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.js#L5-L62) `<module>`; [shift_attendance.js L64–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.js#L64-L96) `<module>`; [shift_attendance.json L19–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.json#L19-L38) `<module>`; [shift_attendance.js L1–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.js#L1-L98) `<module>`

---

<a id="h-hr-rpt-207"></a>

### H-HR-RPT-207 · Shift Attendance assembly

`report` · trigger `called-by:execute` · applies to Attendance, Employee Checkin · confidence high

Rows of attendance with checkins (rule [H-HR-RPT-210](/kb/rules/h-hr-rpt-2/#h-hr-rpt-210)) are read and passed through the row formatting (rule [H-HR-RPT-212](/kb/rules/h-hr-rpt-2/#h-hr-rpt-212)). When `include_attendance_without_checkins` is set, the rows of rule [H-HR-RPT-211](/kb/rules/h-hr-rpt-2/#h-hr-rpt-211) are appended after that step, so they are not formatted. All rows are then sorted by attendance date, keeping the existing order within a date.

**Edge cases**

- On the same date, rows with checkins come before rows without.

**Evidence** [shift_attendance.py L135–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L135-L141) `get_data`

**Tests cited** `TestShiftAttendance.test_get_attendance_records_without_checkins`

---

<a id="h-hr-rpt-208"></a>

### H-HR-RPT-208 · Base attendance selection

`report` · trigger `called-by:get_attendance_with_checkins;called-by:get_attendance_without_checkins` · applies to Attendance, Shift Type · confidence high

Both Shift Attendance reads start from Attendance with docstatus 1 inner-joined to its Shift Type, so records without a shift are excluded, and grouped to one row per attendance. Every filter passed is applied in turn: `from_date` and `to_date` bound the attendance date inclusively; a non-empty `employment_type` joins the Employee record and must match it; `consider_grace_period` and `include_attendance_without_checkins` are not conditions; every other filter must equal the Attendance field of the same name. The user's permission conditions on Attendance are then added (rule [H-HR-RPT-209](/kb/rules/h-hr-rpt-2/#h-hr-rpt-209)).

**Edge cases**

- The equality rule covers `employee`, `shift`, `department`, `company`, `late_entry` and `early_exit` as passed by the report page.
- A filter key that is passed with an empty or zero value is still compared, except `employment_type`.

**Open questions**

- Whether the report page omits unticked checkboxes and empty fields from the filters depends on the framework.

**Evidence** [shift_attendance.py L246–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L246-L292) `get_base_attendance_query`; [shift_attendance.js L20–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.js#L20-L85) `<module>`

**Tests cited** `TestShiftAttendance.test_employment_type_filter`, `TestShiftAttendance.test_user_permission_on_attendance_records`

---

<a id="h-hr-rpt-209"></a>

### H-HR-RPT-209 · User permission restriction on Shift Attendance

`permission` · trigger `called-by:get_base_attendance_query` · applies to Attendance · confidence high

The Shift Attendance reads are restricted by the user's match filters on Attendance: the record's link fields to each restricted document type (or its name, for Attendance itself) must be among the allowed values. Unless the system setting `apply_strict_user_permissions` is on, a record with the link field empty is also allowed.

**Settings**

- System Settings `apply_strict_user_permissions`: when on, records with an empty restricted link field are hidden.

**Evidence** [utils.py L2914–2941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2914-L2941) `build_qb_match_conditions`; [shift_attendance.py L291–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L291-L292) `get_base_attendance_query`

**Tests cited** `TestShiftAttendance.test_user_permission_on_attendance_records`

---

<a id="h-hr-rpt-210"></a>

### H-HR-RPT-210 · Attendance with checkins

`report` · trigger `called-by:get_data` · applies to Attendance, Employee Checkin, Shift Type · confidence high

The first read keeps only base-selection attendance linked from at least one Employee Checkin and adds the shift start and end and actual start and end of a linked checkin, plus the Shift Type's `enable_late_entry_marking`, `late_entry_grace_period`, `enable_early_exit_marking` and `early_exit_grace_period`. When `consider_grace_period` is off and the `late_entry` filter is passed, the in time must also be after the checkin's shift start; when the `early_exit` filter is passed, the out time must be before its shift end.

**Edge cases**

- The result is one row per attendance, so with several checkins the database decides which checkin's shift times are used.
- The stored flag filter of rule [H-HR-RPT-208](/kb/rules/h-hr-rpt-2/#h-hr-rpt-208) still applies, so a row that would only be computed as late or early is not found by these filters.

**Evidence** [shift_attendance.py L217–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L217-L243) `get_attendance_with_checkins`

---

<a id="h-hr-rpt-211"></a>

### H-HR-RPT-211 · Attendance without checkins

`report` · trigger `called-by:get_data` · applies to Attendance · confidence high

The second read returns base-selection attendance with no linked Employee Checkin. These rows have only the base fields: no shift times and no late or early durations, raw in and out times and unrounded working hours. Their `late_entry` and `early_exit` flags are the stored ones, and the grace option has no effect on them.

**Evidence** [shift_attendance.py L295–306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L295-L306) `get_attendance_without_checkins`; [shift_attendance.py L136–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L136-L139) `get_data`; [shift_attendance.py L264–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L264-L265) `get_base_attendance_query`

**Tests cited** `TestShiftAttendance.test_get_attendance_records_without_checkins`

---

<a id="h-hr-rpt-212"></a>

### H-HR-RPT-212 · Formatting of rows with checkins

`calculation` · trigger `called-by:get_data` · applies to Attendance · confidence high

Each row with checkins is changed in this order: the late duration is computed (rule [H-HR-RPT-213](/kb/rules/h-hr-rpt-2/#h-hr-rpt-213)), then the early duration (rule [H-HR-RPT-214](/kb/rules/h-hr-rpt-2/#h-hr-rpt-214)), working hours are rounded (rule [H-HR-RPT-216](/kb/rules/h-hr-rpt-2/#h-hr-rpt-216)), in and out times are formatted (rule [H-HR-RPT-217](/kb/rules/h-hr-rpt-2/#h-hr-rpt-217)), and the shift start and end pair and the actual shift start and end pair are each formatted by rule [H-HR-RPT-218](/kb/rules/h-hr-rpt-2/#h-hr-rpt-218). The changes exist only in the report output.

**Evidence** [shift_attendance.py L309–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L309-L320) `update_data`

---

<a id="h-hr-rpt-213"></a>

### H-HR-RPT-213 · Late entry duration

`calculation` · trigger `called-by:update_data` · applies to Attendance, Shift Type · confidence high

With `consider_grace_period` on, only a row stored as `late_entry` gets a duration: in time minus (shift start plus grace), where the grace is the Shift Type's `late_entry_grace_period` in minutes if `enable_late_entry_marking` is on and 0 otherwise. With it off, any row whose in time exists and is after shift start is set as late and gets in time minus shift start; other rows keep their stored flag and get no duration. A non-zero duration is written as text in days, hours, minutes and seconds (rule [H-HR-RPT-215](/kb/rules/h-hr-rpt-2/#h-hr-rpt-215)).

**Edge cases**

- With the grace option on, the duration can be negative when a flagged row's in time is before shift start plus grace.
- With the grace option on, a flagged row without an in time would raise an error, as no check exists.
- The flag set with the option off also feeds the summary counts and the red highlighting.

**Formula**

late by = in_time - (shift_start + grace)

**Evidence** [shift_attendance.py L348–358](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L348-L358) `update_late_entry`

---

<a id="h-hr-rpt-214"></a>

### H-HR-RPT-214 · Early exit duration

`calculation` · trigger `called-by:update_data` · applies to Attendance, Shift Type · confidence high

With `consider_grace_period` on, only a row stored as `early_exit` gets a duration: (shift end minus grace) minus out time, where the grace is the Shift Type's `early_exit_grace_period` in minutes if `enable_early_exit_marking` is on and 0 otherwise. With it off, any row whose out time exists and is before shift end is set as early and gets shift end minus out time; other rows keep their stored flag and get no duration. A non-zero duration is written as text (rule [H-HR-RPT-215](/kb/rules/h-hr-rpt-2/#h-hr-rpt-215)).

**Edge cases**

- With the grace option on, the duration can be negative when a flagged row's out time is after shift end minus grace.
- With the grace option on, a flagged row without an out time would raise an error.

**Formula**

early by = (shift_end - grace) - out_time

**Evidence** [shift_attendance.py L361–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L361-L371) `update_early_exit`

---

<a id="h-hr-rpt-215"></a>

### H-HR-RPT-215 · Text form of late and early durations

`report` · trigger `called-by:update_late_entry; called-by:update_early_exit` · applies to Attendance · confidence high

A duration is cut to whole seconds and written as its non-zero parts of days, hours, minutes and seconds, each suffixed d, h, m or s and separated by spaces. A negative duration gets a leading minus sign. A duration under one second gives empty text.

**Evidence** [data.py L808–839](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L808-L839) `format_duration`; [shift_attendance.py L357–358](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L357-L358) `update_late_entry`

---

<a id="h-hr-rpt-216"></a>

### H-HR-RPT-216 · Working hours rounding

`calculation` · trigger `called-by:update_data` · applies to Attendance · confidence high

Working hours of a row with checkins are rounded to the system default `float_precision`, or 2 when that is empty or 0; a missing value becomes 0.0. The rounding follows the system rounding method, Banker's Rounding (legacy) when none is set.

**Settings**

- System default `float_precision`; System Settings `rounding_method`.

**Evidence** [shift_attendance.py L323–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L323-L325) `format_float_precision`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="h-hr-rpt-217"></a>

### H-HR-RPT-217 · In and out time display

`report` · trigger `called-by:update_data` · applies to Attendance · confidence high

When a row has an in time but no out time and the in time falls on the attendance date, only the in time is reduced to a time of day and the out time stays empty. The same holds the other way round for an out time alone. Every other case, including both present or a single value on another date, is formatted by rule [H-HR-RPT-218](/kb/rules/h-hr-rpt-2/#h-hr-rpt-218) applied to the pair.

**Evidence** [shift_attendance.py L328–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L328-L335) `format_in_out_time`

---

<a id="h-hr-rpt-218"></a>

### H-HR-RPT-218 · Same-day time display

`report` · trigger `called-by:update_data;called-by:format_in_out_time` · applies to Attendance · confidence high

When both values of a pair exist and fall on the same calendar date, each is shown as a time of day. Otherwise, including a shift that crosses midnight or a missing value, each is formatted as date and time in the user's format, a missing value staying empty.

**Edge cases**

- The comparison is between the two values, not with the attendance date.

**Evidence** [shift_attendance.py L338–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L338-L345) `convert_datetime_to_time_for_same_date`; [data.py L785–797](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L785-L797) `format_datetime`

---

<a id="h-hr-rpt-219"></a>

### H-HR-RPT-219 · Shift Attendance summary

`calculation` · trigger `called-by:execute` · applies to Attendance · confidence high

With no rows there is no summary. Otherwise five counts are returned: present records (status Present or Work From Home), Half Day records, absent records (every other status), late entries and early exits (rows whose flag is truthy after formatting, rule [H-HR-RPT-212](/kb/rules/h-hr-rpt-2/#h-hr-rpt-212)). Present is shown green, Half Day blue and the other three red, all as whole numbers.

**Edge cases**

- On Leave records are counted as absent records.

**Evidence** [shift_attendance.py L144–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L144-L194) `get_report_summary`

**Tests cited** `TestShiftAttendance.test_report_summary`, `TestShiftAttendance.test_work_from_home_counts_as_present_in_summary`

---

<a id="h-hr-rpt-220"></a>

### H-HR-RPT-220 · Shift Attendance chart

`report` · trigger `called-by:execute` · applies to Attendance · confidence high

With rows, a percentage chart counts rows per shift, one label per shift (translated) in order of first appearance, in a series named Shift. With no rows there is no chart.

**Evidence** [shift_attendance.py L197–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L197-L214) `get_chart_data`

**Tests cited** `TestShiftAttendance.test_chart`

---

<a id="h-hr-rpt-221"></a>

### H-HR-RPT-221 · Unpaid Expense Claim run

`report` · trigger `report:Unpaid Expense Claim` · applies to Expense Claim · confidence high

The Unpaid Expense Claim report reads the claims of rule [H-HR-RPT-223](/kb/rules/h-hr-rpt-2/#h-hr-rpt-223) and returns the columns employee, employee name, claim, posting date, company, department, branch, sanctioned amount, paid amount and outstanding amount. The rows are grouped (rule [H-HR-RPT-224](/kb/rules/h-hr-rpt-2/#h-hr-rpt-224)) only when there is data and `group_by` is set; otherwise they are returned as read.

**Porting notes**

- The server reads the filters as a mapping and does not guard against no filters at all.

**Evidence** [unpaid_expense_claim.py L11–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L11-L21) `execute`; [unpaid_expense_claim.py L24–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L24-L91) `get_columns`

---

<a id="h-hr-rpt-222"></a>

### H-HR-RPT-222 · Unpaid Expense Claim browser filters and access

`permission` · trigger `client; report:Unpaid Expense Claim` · applies to Expense Claim · confidence high

The browser offers company (default: the user's, not mandatory), department, branch, employee and `group_by` (blank, Employee, Department or Branch). Department and employee choices are limited to the company and both are cleared when it changes. Rows marked bold are shown bold. The report is defined on Expense Claim for HR Manager, Expense Approver and HR User; the claim query itself adds no record permission condition. `branch` is optional, and the report has no date filters.

**Evidence** [unpaid_expense_claim.js L5–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.js#L5-L63) `<module>`; [unpaid_expense_claim.json L16–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.json#L16-L29) `<module>`; [unpaid_expense_claim.py L168–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L168-L210) `get_unclaimed_expese_claims`; [unpaid_expense_claim.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.js#L1-L65) `<module>`

---

<a id="h-hr-rpt-223"></a>

### H-HR-RPT-223 · Which claims are unpaid

`calculation` · trigger `called-by:execute` · applies to Expense Claim, Payment Ledger Entry · confidence high

Expense Claims with docstatus 1 and `is_paid` 0 are inner-joined to the Payment Ledger Entries posted against them (voucher type Expense Claim) that are not delinked, and left-joined to Employee for the branch. The outstanding amount is the sum of the ledger `amount`, in company currency, and only claims whose sum is not zero are listed, so negative balances appear too. The filled filters `employee`, `company`, `department` and `branch` (of the Employee) narrow the result. Rows are ordered by department when grouping by Department, by branch when grouping by Branch, and otherwise by employee.

**Edge cases**

- A claim with no ledger entry never appears.
- There is no date filter.
- No record permission condition is applied.

**Formula**

outstanding = sum of payment ledger amount per claim

**Evidence** [unpaid_expense_claim.py L163–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L163-L210) `get_unclaimed_expese_claims`; [payment_ledger_entry.json L99–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L99-L103) `<module>`

---

<a id="h-hr-rpt-224"></a>

### H-HR-RPT-224 · Unpaid claims grouped with totals

`calculation` · trigger `called-by:execute` · applies to Expense Claim · confidence high

Rows are grouped by the lower-case field of the `group_by` choice (employee, department or branch), groups appearing in the order first met. Each group has a bold header at indent 0 holding the sums of sanctioned, paid and outstanding amounts (a missing amount counting as 0), followed by its claims at indent 1. The header label is put in the employee column: id and name for an Employee group (id alone without a name), otherwise the group value, and Not Set when it is empty. A final bold Total row adds up the group sums. No rounding or currency conversion is applied.

**Edge cases**

- Claims of different companies with different currencies are added together as plain numbers.

**Evidence** [unpaid_expense_claim.py L94–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L94-L160) `build_grouped_result`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-225"></a>

### H-HR-RPT-225 · Vehicle Expenses run

`report` · trigger `report:Vehicle Expenses` · applies to Vehicle, Vehicle Log · confidence high

The Vehicle Expenses report returns columns vehicle, make, model, location, vehicle log, odometer, date, fuel quantity, fuel price, fuel expense, service expense and employee, the rows of rule [H-HR-RPT-227](/kb/rules/h-hr-rpt-2/#h-hr-rpt-227), no message and the chart of rule [H-HR-RPT-230](/kb/rules/h-hr-rpt-2/#h-hr-rpt-230). Missing filters are replaced by an empty set.

**Evidence** [vehicle_expenses.py L13–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L13-L20) `execute`; [vehicle_expenses.py L23–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L23-L60) `get_columns`

---

<a id="h-hr-rpt-226"></a>

### H-HR-RPT-226 · Vehicle Expenses browser filters, total row and access

`defaulting` · trigger `client; report:Vehicle Expenses` · applies to Vehicle, Vehicle Log · confidence high

The browser offers the basis Fiscal Year (default) or Date Range, the fiscal year (default: the user's), `from_date` (default: 12 months before today), `to_date` (default: today), vehicle and employee. Choosing a basis makes its own period fields mandatory and the others optional. The report is defined on Vehicle for the role Fleet Manager, and its definition asks the framework to add a total row. The period fields shown follow the basis: `fiscal_year` for Fiscal Year, `from_date` and `to_date` for Date Range. `vehicle` and `employee` are optional.

**Evidence** [vehicle_expenses.js L5–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.js#L5-L60) `<module>`; [vehicle_expenses.json L2–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.json#L2-L26) `<module>`; [vehicle_expenses.js L1–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.js#L1-L69) `<module>`

---

<a id="h-hr-rpt-227"></a>

### H-HR-RPT-227 · Vehicle log selection and fuel expense

`calculation` · trigger `called-by:execute` · applies to Vehicle, Vehicle Log · confidence high

Vehicle Logs with docstatus 1 and a date within the period (rule [H-HR-RPT-228](/kb/rules/h-hr-rpt-2/#h-hr-rpt-228)), inclusive, are matched to Vehicle records on `license_plate` and ordered by date. The `employee` and `vehicle` filters narrow the logs. Each row's fuel expense is fuel quantity times the log's `price`, unrounded, and each row gets its service expense (rule [H-HR-RPT-229](/kb/rules/h-hr-rpt-2/#h-hr-rpt-229)). No record permission condition is applied.

**Porting notes**

- The service expense is queried once per log row.

**Formula**

fuel_expense = fuel_qty * price

**Evidence** [vehicle_expenses.py L63–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L63-L102) `get_vehicle_log_data`

**Tests cited** `TestVehicleExpenses.test_vehicle_expenses_based_on_fiscal_year`

---

<a id="h-hr-rpt-228"></a>

### H-HR-RPT-228 · Report period

`defaulting` · trigger `called-by:get_vehicle_log_data` · applies to Fiscal Year · confidence high

When `filter_based_on` is Fiscal Year and a fiscal year is filled, the row period is that Fiscal Year's start and end dates; in every other case it is `from_date` to `to_date`.

**Edge cases**

- With basis Fiscal Year and no year, the rows use the two dates, but the chart step then refuses (rule [H-HR-RPT-231](/kb/rules/h-hr-rpt-2/#h-hr-rpt-231)).

**Evidence** [vehicle_expenses.py L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L105-L112) `get_period_dates`

---

<a id="h-hr-rpt-229"></a>

### H-HR-RPT-229 · Service expense of a log

`calculation` · trigger `called-by:get_vehicle_log_data` · applies to Vehicle Service · confidence high

The service expense of a log is the sum of `expense_amount` over the Vehicle Service rows of that log, provided the log has docstatus 1. No rows or no amounts give 0.0.

**Evidence** [vehicle_expenses.py L115–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L115-L127) `get_service_expense`

**Tests cited** `TestVehicleExpenses.test_vehicle_expenses_based_on_fiscal_year`

---

<a id="h-hr-rpt-230"></a>

### H-HR-RPT-230 · Vehicle expense chart

`calculation` · trigger `called-by:execute` · applies to Vehicle Log · confidence high

The chart has one point per monthly period (rule [H-HR-RPT-231](/kb/rules/h-hr-rpt-2/#h-hr-rpt-231)). For each period the fuel expense and the service expense of the rows dated within it, ends included, are summed with missing values as 0. They are shown as two currency line series, Fuel Expenses and Service Expenses, labelled by period. The series are added whenever there is at least one period, even with no rows.

**Evidence** [vehicle_expenses.py L130–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L130-L171) `get_chart_data`

---

<a id="h-hr-rpt-231"></a>

### H-HR-RPT-231 · Monthly periods of the vehicle chart

`calculation` · trigger `called-by:get_chart_data` · applies to Vehicle Log, Fiscal Year · confidence high

The periods are built from the report's fiscal year (used as both first and last) or its date range. With basis Fiscal Year they start at the year's start date; otherwise both `from_date` and `to_date` are required. Periods are one month long; in a date range the first ends at the end of its calendar month, later ones run a month from their start. The last period is cut at the end date. Each is labelled with month and year of its end date, and each start date must resolve to a fiscal year.

**Steps**

1. Resolve the overall start and end dates and validate them.
2. Step month by month until the start passes the end date.

**Refused when**

- Basis Fiscal Year and the year's start or end date cannot be found.
- Basis Fiscal Year and the end is before the start.
- Another basis and a from or to date is missing.
- The framework's date range check rejects the two dates.
- A period start falls in no fiscal year (refused by the fiscal year lookup).

**Evidence** [vehicle_expenses.py L131–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L131-L138) `get_chart_data`; [financial_statements.py L227–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L227-L301) `get_period_list`; [financial_statements.py L322–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L322-L326) `validate_fiscal_year`; [financial_statements.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L329-L333) `validate_dates`

---

<a id="h-hr-rpt-232"></a>

### H-HR-RPT-232 · Job application form shows the opening title

`permission` · trigger `api:job_application web form; client` · applies to Job Opening, Job Applicant · confidence high

When the job application web form is opened with a `job_title` parameter that is non-empty text, the server supplies the job title of that Job Opening only if it has `publish` set; otherwise, or for a non-text value, nothing is supplied. The browser then displays the supplied title in place of the opening id in the read-only field, escaping it, while the stored value stays the id. The opening's status is not checked here.

**Edge cases**

- The Apply Now link of an open Job Opening page points to the opening's `job_application_route`, or to `job_application`, with the opening name as `job_title`.

**Evidence** [job_application.py L4–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.py#L4-L12) `get_context`; [job_application.json L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L10-L10) `<module>`; [job_application.json L40–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L40-L51) `<module>`; [job_opening.html L23–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/templates/generators/job_opening.html#L23-L27) `<module>`

**Tests cited** `TestJobOpening.test_job_application_form_shows_published_job_title`

---

<a id="h-hr-rpt-233"></a>

### H-HR-RPT-233 · Public job application form creates Job Applicants

`permission` · trigger `api:job_application web form` · applies to Job Applicant · confidence high

The published web form at route `job_application` creates Job Applicant records without login. It collects the opening (read-only), full name and email address (both mandatory, the email checked as an Email field), phone number, country, source, cover letter, resume link, resume attachment, currency and a lower and upper expected salary per month. Editing, deleting and multiple submissions are not allowed by the form, and success leads to `/jobs`.

**Open questions**

- How the framework enforces the single-submission and edit settings for guests was not traced.

**Evidence** [job_application.json L2–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L2-L36) `<module>`; [job_application.json L38–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L38-L101) `<module>`; [job_application.json L103–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L103-L152) `<module>`; [job_application.json L165–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L165-L225) `<module>`; [job_application.py L4–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.py#L4-L7) `get_context`

---

<a id="h-hr-rpt-234"></a>

### H-HR-RPT-234 · Resume link check on the application form

`validation` · trigger `client` · applies to Job Applicant · confidence high

On the job application web form, a change of `resume_link` to a value that is not a URL makes the browser show a warning. It does not block submission, and the form's server script performs no such check.

**Open questions**

- Whether the Job Applicant document type validates the link on save is outside this chunk.

**Evidence** [job_application.json L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L10-L10) `<module>`; [job_application.py L4–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.py#L4-L12) `get_context`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-235"></a>

### H-HR-RPT-235 · Pairs having ledger entries

`report` · trigger `called-by:get_data` · applies to Leave Ledger Entry · confidence high

A pair is evaluated only if a submitted Leave Ledger Entry for the employee and leave type starts on or before the To Date. With no employees there are no pairs.

**Evidence** [employee_leave_balance.py L145–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L145-L165) `get_pairs_with_ledger_entries`

---

<a id="h-hr-rpt-236"></a>

### H-HR-RPT-236 · Who may see a public profile

`permission` · trigger `called-by:get_profile` · applies to Employee · confidence high

A user without read permission on the Employee record may see the public profile only when the user is a System User, the user is permitted to open the page `employee-profile`, the person's status is Active and the person's company is one of the companies allowed for the organizational chart (rule [H-HR-RPT-080](/kb/rules/h-hr-rpt-1/#h-hr-rpt-080)). Portal users are refused even though a page with no roles is otherwise open to them. The user type is tested before the page permission.

**Refused when**

- The user is not a System User or may not open the profile page.
- The person is not Active or belongs to a company the user may not see.

**Evidence** [employee_profile.py L165–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L165-L173) `check_access`; [employee_profile.py L39–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L39-L39) `<module>`

---

<a id="h-hr-rpt-237"></a>

### H-HR-RPT-237 · Edit and review flags returned with a profile

`permission` · trigger `called-by:get_profile` · applies to Employee, Bank Details Change Request, Asset Request, Asset Movement · confidence high

The profile marks `is_self` when the person's `user_id` is non-empty and equals the session user. `can_manage` is true only when the user has the private part and write permission on the Employee. Only the person may edit the public part (`can_edit`); details may be edited by the person or a manager of the record (`can_edit_details`); `can_open_record` equals private access. For a private viewer who is not the person, review rights on each request type follow the submit permission on that type, and asset assignment follows create permission on Asset Movement; for the person themselves all of these are false.

**Conditions**

- Choice lists (`options`, rule [H-HR-RPT-238](/kb/rules/h-hr-rpt-2/#h-hr-rpt-238)) are attached only when the viewer is the person or can manage the record.

**Evidence** [employee_profile.py L105–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L105-L130) `get_profile`; [employee_profile.py L82–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L82-L82) `<module>`

**Tests cited** `TestEmployeeProfile.test_self_sees_and_edits_their_own`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-238"></a>

### H-HR-RPT-238 · Choice lists for editable fields

`report` · trigger `called-by:get_profile` · applies to Employee, Department, Asset Category, Employee Document Type, Gender · confidence high

The profile's choice lists give the non-empty options of `blood_group` and `marital_status` from the Employee definition, all Gender names, all Asset Category names and all Employee Document Type records with `has_number` and `has_expiry`, each name list ordered by name. A manager of the record also gets up to 500 names each for branch, employment type, grade and default shift, and up to 500 non-group departments of the person's company ordered by department name.

**Evidence** [employee_profile.py L138–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L138-L162) `get_options`; [employee_profile.py L84–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L84-L84) `<module>`

---

<a id="h-hr-rpt-239"></a>

### H-HR-RPT-239 · Public card of a person

`report` · trigger `called-by:get_profile;called-by:save_details` · applies to Employee · confidence high

The card carries id, name, image, designation, department, branch, company and company email. The manager block (id, name, image) is filled only when `reports_to` points to an Active employee. `reports` is the number of Active employees reporting to the person. `tenure` follows rule [H-HR-RPT-056](/kb/rules/h-hr-rpt-1/#h-hr-rpt-056) and `leave` follows rule [H-HR-RPT-249](/kb/rules/h-hr-rpt-2/#h-hr-rpt-249). The person is first read as a single Employee record with name, employee name, image, designation, department name, branch, company, company email, `reports_to`, joining date, birth date, `user_id` and status, and is absent when the id matches none. The manager lookup and the report count are not limited to one company.

**Evidence** [employee_profile.py L176–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L176-L204) `get_card`; [employee_profile.py L47–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L47-L61) `<module>`

---

<a id="h-hr-rpt-240"></a>

### H-HR-RPT-240 · Bank field set

`data-model` · trigger `called-by:get_private` · applies to Employee · confidence high

The bank fields shown are bank name, account number and IBAN, plus `ifsc_code` when the Employee definition has that field, which the India regional setup adds.

**Evidence** [employee_profile.py L343–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L343-L345) `get_bank_fields`; [employee_profile.py L72–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L72-L72) `<module>`

---

<a id="h-hr-rpt-241"></a>

### H-HR-RPT-241 · Open and decided bank requests

`report` · trigger `called-by:get_private` · applies to Bank Details Change Request · confidence high

The open request is a draft Bank Details Change Request of the employee. The decided request is returned only when no draft exists: it is the single most recently modified submitted request modified within the last 30 days, with the full name of the last modifier as `decided_by`. Submitted requests are not filtered by status, so both approved and rejected ones qualify.

**Evidence** [employee_profile.py L364–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L364-L371) `get_open_bank_request`; [employee_profile.py L374–396](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L374-L396) `get_decided_bank_request`; [employee_profile.py L87–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L87-L87) `<module>`

---

<a id="h-hr-rpt-242"></a>

### H-HR-RPT-242 · Withdrawing your own request

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.withdraw_request;client` · applies to Bank Details Change Request, Asset Request · confidence high

Only Bank Details Change Request and Asset Request can be withdrawn. The user's own open request is discarded as a draft, so the record remains and shows as cancelled. The private part of the profile is returned. The `doctype` is checked against `REQUESTS` before the user's employee and the open request are resolved; `discard` is then called on the request and no reason is recorded.

**Refused when**

- Another document type is named.
- The user has no Active employee record.
- The named request is not the user's own, is not a draft, or is not in status Open.

**Evidence** [employee_profile.py L746–754](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L746-L754) `withdraw_request`; [employee_profile.py L82–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L82-L82) `<module>`; [employee_profile.py L757–762](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L757-L762) `get_own_open_request`; [employee_profile.py L747–754](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L747-L754) `withdraw_request`

**Tests cited** `TestEmployeeProfile.test_withdraw_cancels_only_own_requests`

---

<a id="h-hr-rpt-243"></a>

### H-HR-RPT-243 · Email, phone, date and birth date cleaning

`validation` · trigger `called-by:save_details` · applies to Employee · confidence high

`personal_email` must be a valid email address. `cell_number` and `emergency_phone_number` must pass the framework phone check and contain from 7 to 15 digits after removing non-digits. Date fields are converted to dates. Changing `date_of_birth` also recalculates `date_of_retirement` as birth date plus HR Settings `retirement_age` years, 60 when unset.

**Settings**

- HR Settings `retirement_age` sets the retirement date (default 60).

**Refused when**

- The email address or phone number fails the framework validation.
- A phone number has fewer than 7 or more than 15 digits.

**Edge cases**

- Clearing the birth date returns early and leaves the retirement date unchanged.

**Evidence** [employee_profile.py L577–592](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L577-L592) `clean_value`; [employee_profile.py L73–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L73-L73) `<module>`; [employee_master.py L244–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L244-L253) `get_retirement_date`

---

<a id="h-hr-rpt-244"></a>

### H-HR-RPT-244 · Cleaning one profile section

`validation` · trigger `called-by:save_sections` · applies to Employee · confidence high

A section must be an object whose type is Cover, Headline, Text, Tags, Photos or Links. The title is cut to 140 characters. Cover content is one image (rule [H-HR-RPT-074](/kb/rules/h-hr-rpt-1/#h-hr-rpt-074)); Headline and Text are cut to 5000 characters; Tags keep non-empty trimmed tags of at most 60 characters each, at most 30, stored one per line; Links keep at most 12 entries (rule [H-HR-RPT-073](/kb/rules/h-hr-rpt-1/#h-hr-rpt-073)) and Photos at most 12 images, both stored as JSON. A Cover section without an acceptable image is refused, because its content always goes through the photo check.

**Refused when**

- The section is not an object or has an unknown type.
- A cover or photo image is not an acceptable upload (rule [H-HR-RPT-075](/kb/rules/h-hr-rpt-1/#h-hr-rpt-075)).
- A link does not use http or https (rule [H-HR-RPT-073](/kb/rules/h-hr-rpt-1/#h-hr-rpt-073)).

**Evidence** [employee_profile.py L615–633](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L615-L633) `clean_section`; [employee_profile.py L40–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L40-L45) `<module>`

---

<a id="h-hr-rpt-245"></a>

### H-HR-RPT-245 · Access to the organizational chart

`permission` · trigger `called-by:get_children;called-by:get_all_nodes;called-by:get_directory;called-by:search_employees;called-by:get_path` · applies to Employee, Company · confidence high

Every chart request names a company. The user must be a System User, must be permitted to open the page `organizational-chart`, and the company must be among the allowed companies (rule [H-HR-RPT-080](/kb/rules/h-hr-rpt-1/#h-hr-rpt-080)).

**Refused when**

- The user is not a System User.
- The user may not open the page.
- The company is not allowed for this user.

**Evidence** [organizational_chart.py L39–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L39-L56) `check_access`; [organizational_chart.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L15-L15) `<module>`

**Tests cited** `TestOrganizationalChart.test_chart_access`, `TestOrganizationalChart.test_portal_user_has_no_access`

---

<a id="h-hr-rpt-246"></a>

### H-HR-RPT-246 · Celebration today

`calculation` · trigger `called-by:get_directory` · applies to Employee · confidence high

A birthday is reported when birthday reminders are on and today is the anniversary of birth; otherwise, when anniversary reminders are on and today is the anniversary of joining, the number of years (current year minus joining year) is reported; otherwise nothing. An anniversary means the same month and day in an earlier year, so a leap day date matches only on a leap day.

**Settings**

- HR Settings `send_birthday_reminders` enables the birthday flag and `send_work_anniversary_reminders` the anniversary years.

**Evidence** [organizational_chart.py L186–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L186-L192) `get_celebration`; [organizational_chart.py L195–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L195-L199) `is_anniversary`; [organizational_chart.py L170–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L170-L173) `get_directory`

**Tests cited** `TestOrganizationalChart.test_directory_celebrations`

---

<a id="h-hr-rpt-247"></a>

### H-HR-RPT-247 · Shared employee read of the chart

`report` · trigger `called-by:get_children;called-by:get_nodes;called-by:get_path` · applies to Employee · confidence high

Chart reads select Active employees of the company with the added filters, only the directory fields by default, ordered by employee name by default and without a row limit. They do not apply record permissions, so access must be checked first.

**Evidence** [organizational_chart.py L233–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L233-L246) `get_employees`; [organizational_chart.py L27–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L27-L36) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-248"></a>

### H-HR-RPT-248 · Building chart cards

`report` · trigger `called-by:get_children;called-by:get_all_nodes` · applies to Employee · confidence high

For a set of employees, each card adds the number of direct Active reports, a preview of the first 3 of them by name order, and a manager hover card (rule [H-HR-RPT-085](/kb/rules/h-hr-rpt-1/#h-hr-rpt-085)). Leave status is computed for the listed employees under this company and for visible managers under their own company, and email permission for both. An empty set returns nothing.

**Evidence** [organizational_chart.py L249–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L249-L282) `get_nodes`; [organizational_chart.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L16-L16) `<module>`

---

<a id="h-hr-rpt-249"></a>

### H-HR-RPT-249 · Who is on leave today

`calculation` · trigger `called-by:get_directory;called-by:get_nodes;called-by:get_card` · applies to Leave Application · confidence high

Only submitted, Approved leave applications that end today or later and start no later than 60 days ahead are read, and only their dates and half day information. An employee has a leave status only when one of these covers today. If today's leave is a half day (the leave is a half day and either spans one date or its `half_day_date` is today), the status says half day with no return date.

**Edge cases**

- When more than one approved application covers today, the first one the unordered query returns decides whether it is a half day.
- When more than one approved application covers today, the most recently created one decides whether today is a half day. The read names no order, so the framework applies the default sort of Leave Application, which is `creation` descending, and the first application in that order that covers today is used.

**Evidence** [organizational_chart.py L340–369](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L340-L369) `get_leave_status`; [organizational_chart.py L379–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L379-L383) `get_leave_status`; [organizational_chart.py L397–398](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L397-L398) `get_leave_on`; [organizational_chart.py L401–402](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L401-L402) `is_half_day`; [organizational_chart.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L22-L22) `<module>`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [leave_application.json L350–351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L350-L351) `<module>`

**Tests cited** `TestOrganizationalChart.test_leave_status`

---

<a id="h-hr-rpt-250"></a>

### H-HR-RPT-250 · Leave balance chart

`report` · trigger `called-by:execute` · applies to Leave Ledger Entry · confidence high

With no rows there is no chart. Data sets are filled only when an employee filter is set; otherwise the bar chart is empty.

**Evidence** [employee_leave_balance.py L292–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L292-L309) `get_chart_data`

---

<a id="h-hr-rpt-251"></a>

### H-HR-RPT-251 · Attendance status codes and legend

`report` · trigger `called-by:execute; report:Monthly Attendance Sheet` · applies to Attendance · confidence high

The sheet writes statuses as: Present P, Absent A, half day with other half absent HD/A, half day with other half present HD/P, Work From Home WFH, On Leave L, Holiday H, Weekly Off WO. The legend message lists each status and code in that order with a coloured bar: green, red, orange, purple, green, blue, grey and grey.

**Evidence** [monthly_attendance_sheet.py L83–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L83-L105) `get_message`; [monthly_attendance_sheet.py L26–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L26-L35) `<module>`

---

<a id="h-hr-rpt-252"></a>

### H-HR-RPT-252 · Day columns

`report` · trigger `called-by:get_columns;called-by:get_chart_data` · applies to Attendance · confidence high

Each date of the period (rule [H-HR-RPT-168](/kb/rules/h-hr-rpt-2/#h-hr-rpt-168)) gets a text column of width 65 labelled with the day of month and the weekday abbreviation (Mon to Sun) and keyed by the date written as day-month-year.

**Edge cases**

- The label has no month, so over a range longer than a month two columns can have similar day numbers; the keys stay unique.

**Evidence** [monthly_attendance_sheet.py L200–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L200-L211) `get_columns_for_days`; [monthly_attendance_sheet.py L37–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L37-L37) `<module>`

---
