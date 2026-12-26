---
title: "H-HR-RPT: rules 121 to 224"
description: "Rule catalogue for HR reports and pages, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [HR reports and pages](/kb/hr/h-hr-rpt/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-hr-rpt-121"></a>

### H-HR-RPT-121 · Employee Exits run and columns

`report` · trigger `report:Employee Exits` · applies to Employee, Exit Interview, Full and Final Statement · confidence high

The Employee Exits report lists employees with a relieving date together with their exit interview and full and final statement. Columns are employee, name, joining and relieving dates, exit interview, interview status, final decision, full and final statement, department, designation and reporting manager. It adds a chart and summary figures.

**Conditions**

- The browser defaults the dates to the last 12 months up to today.

**Evidence** [employee_exits.py L12–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L12-L18) `execute`; [employee_exits.py L21–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L21-L85) `get_columns`; [employee_exits.js L1–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.js#L1-L99) `<module>`

---

<a id="h-hr-rpt-122"></a>

### H-HR-RPT-122 · Exit rows

`report` · trigger `called-by:execute` · applies to Employee, Exit Interview, Full and Final Statement · confidence high

Only employees with a non-empty relieving date whom the user may see are read. Exit Interview and Full and Final Statement are left-joined by employee; a joined record that is cancelled removes that joined row, so an employee whose only interview or statement is cancelled does not appear at all. Rows are distinct and ordered by relieving date, oldest first; several interviews or statements multiply the rows.

**Evidence** [employee_exits.py L88–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L88-L133) `get_data`

---

<a id="h-hr-rpt-123"></a>

### H-HR-RPT-123 · Exit filters on dates and employee

`report` · trigger `called-by:get_data` · applies to Employee · confidence high

With both dates the relieving date must lie between them inclusive; with only one it is bounded on that side. Company, department, designation, employee and `reports_to` filter by equality.

**Evidence** [employee_exits.py L136–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L136-L161) `get_conditions`

---

<a id="h-hr-rpt-124"></a>

### H-HR-RPT-124 · Exit filters on interview and settlement

`report` · trigger `called-by:get_data` · applies to Exit Interview, Full and Final Statement · confidence high

`interview_status` and `final_decision` match the interview's status and employee status. The pending flags keep rows with no exit interview, with no questionnaire reference (`reference_document_name`) or with no full and final statement.

**Evidence** [employee_exits.py L163–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L163-L180) `get_conditions`

**Tests cited** `TestEmployeeExits.test_pending_exit_interviews_summary`, `TestEmployeeExits.test_pending_exit_questionnaire_summary`, `TestEmployeeExits.test_pending_fnf_summary`

---

<a id="h-hr-rpt-125"></a>

### H-HR-RPT-125 · Exit decision chart

`calculation` · trigger `called-by:execute` · applies to Exit Interview · confidence high

With rows, a donut counts decisions: Employee Retained, Exit Confirmed, and everything else (including no interview) as Decision Pending. Without rows there is no chart.

**Evidence** [employee_exits.py L183–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L183-L208) `get_chart_data`

---

<a id="h-hr-rpt-126"></a>

### H-HR-RPT-126 · Exit summary figures

`calculation` · trigger `called-by:execute` · applies to Employee · confidence high

With rows the summary shows the number of rows as total resignations, and the numbers of rows without an exit interview, without a full and final statement and without a questionnaire. The total is red when above 0, the pending figures blue when above 0, otherwise green. Counts are per row, not per distinct employee.

**Evidence** [employee_exits.py L211–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L211-L245) `get_report_summary`

**Tests cited** `TestEmployeeExits.test_employee_exits_summary`

---

<a id="h-hr-rpt-127"></a>

### H-HR-RPT-127 · Hours utilisation run

`validation` · trigger `report:Employee Hours Utilization Based On Timesheet` · applies to Timesheet, HR Settings · confidence high

The report parses `from_date` and `to_date`, takes the day span as the difference in days, and refuses a span of 0 or less. It also refuses when HR Settings `standard_working_hours` is empty or zero. It then builds columns, rows, summary and chart.

**Conditions**

- The browser requires company and dates, defaulting to the last month up to today.

**Settings**

- HR Settings `standard_working_hours` is the daily capacity.

**Refused when**

- The From Date is not before the To Date.
- Standard Working Hours is not set in HR Settings.

**Formula**

day_span = to_date - from_date in days

**Evidence** [employee_hours_utilization_based_on_timesheet.py L10–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L10-L11) `execute`; [employee_hours_utilization_based_on_timesheet.py L17–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L17-L24) `EmployeeHoursReport.__init__`; [employee_hours_utilization_based_on_timesheet.py L26–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L26-L30) `EmployeeHoursReport.validate_dates`; [employee_hours_utilization_based_on_timesheet.py L32–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L32-L40) `EmployeeHoursReport.validate_standard_working_hours`; [employee_hours_utilization_based_on_timesheet.py L42–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L42-L48) `EmployeeHoursReport.run`; [employee_hours_utilization_based_on_timesheet.js L1–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.js#L1-L59) `<module>`

---

<a id="h-hr-rpt-128"></a>

### H-HR-RPT-128 · Utilisation columns

`report` · trigger `report:Employee Hours Utilization Based On Timesheet` · applies to Timesheet · confidence high

Columns are employee, department, total hours, billed, non-billed and untracked hours, utilisation including all tracked hours and utilisation of billed hours only.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L50–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L50-L97) `EmployeeHoursReport.generate_columns`

---

<a id="h-hr-rpt-129"></a>

### H-HR-RPT-129 · Utilisation row assembly

`report` · trigger `called-by:EmployeeHoursReport.run` · applies to Timesheet · confidence high

Time logs are aggregated per employee, names and departments are attached, the department filter is applied if given, figures are calculated, and rows are sorted by utilisation including non-billed hours, highest first. Only employees with time logs appear.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L99–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L99-L118) `EmployeeHoursReport.generate_data`

**Tests cited** `TestEmployeeUtilization.test_utilization_report_with_required_filters_only`

---

<a id="h-hr-rpt-130"></a>

### H-HR-RPT-130 · Department filter

`report` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Employee · confidence high

When a department is filtered, only employees whose Employee record department equals it are kept; there is no handling of sub-departments.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L120–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L120-L127) `EmployeeHoursReport.filter_stats_by_department`

**Tests cited** `TestEmployeeUtilization.test_utilization_report_for_department`

---

<a id="h-hr-rpt-131"></a>

### H-HR-RPT-131 · Time logs counted

`report` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Timesheet · confidence high

Time log rows are read from submitted Timesheets with an employee, which the user is permitted to see, whose `start_date` and `end_date` both lie within the period inclusive. Timesheets straddling a boundary are excluded entirely. Employee, company and project filters narrow the rows, project at row level.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L129–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L129-L166) `EmployeeHoursReport.generate_filtered_time_logs`

**Tests cited** `TestEmployeeUtilization.test_cancelled_timesheets_are_excluded`, `TestEmployeeUtilization.test_utilization_report_for_project`

---

<a id="h-hr-rpt-132"></a>

### H-HR-RPT-132 · Billed and non-billed hours

`calculation` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Timesheet · confidence high

Each row's hours are rounded to 2 decimals and added to billed hours when `is_billable` is set, otherwise to non-billed hours, per employee.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L168–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L168-L179) `EmployeeHoursReport.generate_stats_by_employee`

---

<a id="h-hr-rpt-133"></a>

### H-HR-RPT-133 · Employee names and departments

`report` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Employee · confidence high

Names and departments of all employees in the result are read in one query without permission filtering; an id with no Employee record gets neither. With no rows nothing is read.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L181–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L181-L197) `EmployeeHoursReport.set_employee_department_and_name`

**Tests cited** `TestEmployeeUtilization.test_employee_metadata_is_fetched_in_one_query`

---

<a id="h-hr-rpt-134"></a>

### H-HR-RPT-134 · Utilisation percentages

`calculation` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Timesheet, HR Settings · confidence high

Total capacity is standard working hours times the day span, rounded to 2 decimals, and is the same for every employee; holidays, weekends and leave are not removed. Untracked hours are capacity minus billed and non-billed, rounded to 2 decimals and set to 0 when negative. Utilisation is tracked hours (or billed hours alone) over capacity times 100, rounded to 2 decimals.

**Edge cases**

- Because the day span excludes one end of the range while logs include both, capacity is one day short of the days counted.

**Formula**

total = standard_working_hours * day_span; per_util = (billed + non_billed) / total * 100; per_util_billed_only = billed / total * 100

**Evidence** [employee_hours_utilization_based_on_timesheet.py L199–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L199-L210) `EmployeeHoursReport.calculate_utilizations`; [employee_hours_utilization_based_on_timesheet.py L27–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L27-L27) `EmployeeHoursReport.validate_dates`

**Tests cited** `TestEmployeeUtilization.test_utilization_report_for_single_employee`

---

<a id="h-hr-rpt-135"></a>

### H-HR-RPT-135 · Utilisation summary

`calculation` · trigger `called-by:EmployeeHoursReport.run` · applies to Timesheet · confidence high

With rows, the summary shows the unweighted average of both utilisation figures over employees, rounded to 2 decimals, red below 70 and green otherwise, plus total billed and total non-billed hours. Total untracked hours are accumulated but not shown. With no rows the summary is empty.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L212–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L212-L252) `EmployeeHoursReport.generate_report_summary`

**Tests cited** `TestEmployeeUtilization.test_report_summary_data`

---

<a id="h-hr-rpt-136"></a>

### H-HR-RPT-136 · Utilisation chart

`report` · trigger `called-by:EmployeeHoursReport.run` · applies to Timesheet · confidence high

A stacked bar chart shows billed, non-billed and untracked hours by employee name for the first 30 rows.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L254–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L254-L279) `EmployeeHoursReport.generate_chart_data`

---

<a id="h-hr-rpt-137"></a>

### H-HR-RPT-137 · Employee Leave Balance run

`validation` · trigger `report:Employee Leave Balance` · applies to Leave Ledger Entry · confidence high

The report refuses a To Date on or before the From Date, then returns per leave type and employee the opening balance, allocated, taken, expired and closing figures with a chart. Columns are leave type, employee, name and those five figures.

**Refused when**

- The From Date is greater than or equal to the To Date.

**Evidence** [employee_leave_balance.py L21–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L21-L28) `execute`; [employee_leave_balance.py L31–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L31-L84) `get_columns`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_leave_balance`

---

<a id="h-hr-rpt-138"></a>

### H-HR-RPT-138 · Leave balance filter defaults

`defaulting` · trigger `client` · applies to Leave Period · confidence high

The browser requires company and both dates, pre-fills the dates from the Leave Period returned for today and the user's company, defaults `employee_status` to Active and `consolidate_leave_types` to on, and pre-selects the current employee for a user restricted by Employee user permissions.

**Evidence** [employee_leave_balance.js L1–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.js#L1-L84) `<module>`

---

<a id="h-hr-rpt-139"></a>

### H-HR-RPT-139 · Which employee and leave type rows appear

`report` · trigger `called-by:execute` · applies to Leave Ledger Entry · confidence high

Leave types are taken in name order and, within each, the selected employees. A pair without ledger entries is skipped, as is a pair whose five figures are all zero. When more than one employee is selected and `consolidate_leave_types` is on, a heading row with the leave type precedes its employee rows (only when there are any) and the rows omit the leave type; otherwise every row carries it. Rounding precision is System Settings `float_precision` as an integer, which is 0 when unset.

**Settings**

- System Settings `float_precision` sets the rounding of all figures.

**Evidence** [employee_leave_balance.py L87–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L87-L116) `get_data`; [employee_leave_balance.py L168–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L168-L170) `get_leave_types`

**Tests cited** `TestEmployeeLeaveBalance.test_zero_balance_rows_are_excluded`, `TestEmployeeLeaveBalance.test_zero_rows_and_empty_headings_hidden_when_consolidated`

---

<a id="h-hr-rpt-140"></a>

### H-HR-RPT-140 · Employees in the leave balance report

`permission` · trigger `called-by:get_data` · applies to Employee · confidence high

Employees are those the user is permitted to list, filtered by company, department, employee id and `employee_status` when given.

**Evidence** [employee_leave_balance.py L173–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L173-L190) `get_employees`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_permission_filter`, `TestEmployeeLeaveBalance.test_employee_status_filter`

---

<a id="h-hr-rpt-141"></a>

### H-HR-RPT-141 · Pairs having ledger entries

`report` · trigger `called-by:get_data` · applies to Leave Ledger Entry · confidence high

A pair is evaluated only if a submitted Leave Ledger Entry for the employee and leave type starts on or before the To Date. With no employees there are no pairs.

**Evidence** [employee_leave_balance.py L145–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L145-L165) `get_pairs_with_ledger_entries`

---

<a id="h-hr-rpt-142"></a>

### H-HR-RPT-142 · Leave balance figures

`calculation` · trigger `called-by:get_data` · applies to Leave Ledger Entry · confidence high

Leaves taken is the negated result of the period leave computation between the two dates (rule [H-HR-RPT-143](/kb/rules/h-hr-rpt-2/#h-hr-rpt-143)). Allocated is new allocation plus carried forward, except that carried forward leaves are left out of it when the opening balance date is an allocation boundary, since they are then the opening balance. Closing is allocated plus opening minus the sum of expired and taken. Expired, taken, allocated, opening and closing are rounded to the report precision; closing is computed before allocated, opening and taken are rounded.

**Formula**

closing = allocated + opening - (expired + taken)

**Evidence** [employee_leave_balance.py L119–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L119-L142) `get_balance_details`

**Tests cited** `TestEmployeeLeaveBalance.test_carry_forwarded_leaves_are_included_when_they_expire`, `TestEmployeeLeaveBalance.test_manually_expired_leaves`

---

<a id="h-hr-rpt-143"></a>

### H-HR-RPT-143 · Leave taken within a period

`calculation` · trigger `called-by:get_balance_details;called-by:get_leave_balance_on` · applies to Leave Ledger Entry, Leave Application · confidence high

Ledger entries for the period are summed with sign. Encashments count only when wholly inside the period. Expiry entries of allocations are skipped by default. A leave application wholly inside counts its recorded ledger value; one straddling a boundary is clipped to the period and its days recomputed, with the half day date and the holiday list stored on the ledger entry, and negated.

**Evidence** [leave_application.py L1290–1349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1290-L1349) `get_leaves_for_period`; [employee_leave_balance.py L120–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L120-L120) `get_balance_details`

---

<a id="h-hr-rpt-144"></a>

### H-HR-RPT-144 · Opening balance

`calculation` · trigger `called-by:get_balance_details` · applies to Leave Ledger Entry · confidence high

Normally the opening balance is the leave balance on the day before the From Date (computed by the leave application balance function). When that day is exactly the end of the previous allocation, the opening balance is instead the carried forward leaves of the period.

**Evidence** [employee_leave_balance.py L193–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L193-L212) `get_opening_balance`

**Tests cited** `TestEmployeeLeaveBalance.test_opening_balance_considers_carry_forwarded_leaves`

---

<a id="h-hr-rpt-145"></a>

### H-HR-RPT-145 · Allocation boundary test

`calculation` · trigger `called-by:get_balance_details` · applies to Leave Allocation · confidence high

The boundary applies when the latest submitted allocation of the employee and leave type that ended before the From Date has a to date equal to the day before the From Date.

**Evidence** [employee_leave_balance.py L215–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L215-L224) `is_opening_balance_on_allocation_boundary`; [leave_allocation.py L459–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L459-L481) `get_previous_allocation`

**Tests cited** `TestEmployeeLeaveBalance.test_opening_balance_on_alloc_boundary_dates`

---

<a id="h-hr-rpt-146"></a>

### H-HR-RPT-146 · Allocated, expired and carried forward gathering

`calculation` · trigger `called-by:get_balance_details` · applies to Leave Ledger Entry · confidence high

The three period figures are obtained by separate ledger sums (rules [H-HR-RPT-147](/kb/rules/h-hr-rpt-2/#h-hr-rpt-147), [H-HR-RPT-148](/kb/rules/h-hr-rpt-2/#h-hr-rpt-148), [H-HR-RPT-149](/kb/rules/h-hr-rpt-2/#h-hr-rpt-149)).

**Evidence** [employee_leave_balance.py L227–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L227-L238) `get_allocated_and_expired_leaves`

---

<a id="h-hr-rpt-147"></a>

### H-HR-RPT-147 · New allocation in the period

`calculation` · trigger `called-by:get_allocated_and_expired_leaves` · applies to Leave Ledger Entry · confidence high

New allocation is the sum of submitted ledger leaves of type Leave Allocation or Leave Adjustment whose from date is in the period, excluding expiry and carry forward entries; 0 when none.

**Evidence** [employee_leave_balance.py L241–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L241-L255) `get_allocated_leaves`

---

<a id="h-hr-rpt-148"></a>

### H-HR-RPT-148 · Expired leaves in the period

`calculation` · trigger `called-by:get_allocated_and_expired_leaves` · applies to Leave Ledger Entry · confidence high

Expired leaves are the absolute value of the sum of submitted Leave Allocation expiry entries (`is_expired`) whose from date or to date lies in the period; 0 when none.

**Evidence** [employee_leave_balance.py L258–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L258-L272) `get_expired_leaves`

---

<a id="h-hr-rpt-149"></a>

### H-HR-RPT-149 · Carried forward leaves in the period

`calculation` · trigger `called-by:get_allocated_and_expired_leaves` · applies to Leave Ledger Entry · confidence high

Carried forward leaves are the sum of submitted, not expired, carry forward Leave Allocation entries whose from date is in the period; 0 when none.

**Evidence** [employee_leave_balance.py L275–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L275-L289) `get_cf_leaves`

---

<a id="h-hr-rpt-150"></a>

### H-HR-RPT-150 · Leave balance chart

`report` · trigger `called-by:execute` · applies to Leave Ledger Entry · confidence high

With no rows there is no chart. Data sets are filled only when an employee filter is set; otherwise the bar chart is empty.

**Evidence** [employee_leave_balance.py L292–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L292-L309) `get_chart_data`

---

<a id="h-hr-rpt-151"></a>

### H-HR-RPT-151 · Leave balance chart data

`report` · trigger `called-by:get_chart_data` · applies to Leave Type · confidence high

Rows are sorted and grouped by employee name; each row with a non-zero closing balance gives one data set named after its leave type, and the employee name is a label when any exists.

**Evidence** [employee_leave_balance.py L312–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L312-L327) `get_dataset_for_chart`

---

<a id="h-hr-rpt-152"></a>

### H-HR-RPT-152 · Leave Balance Summary run

`report` · trigger `report:Employee Leave Balance Summary` · applies to Leave Type, Employee · confidence high

The summary returns one row per employee with id, name, department and one column per Leave Type (all types, ordered by name).

**Conditions**

- The browser requires a date (default today) and company, and defaults `employee_status` to Active.

**Evidence** [employee_leave_balance_summary.py L11–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L11-L20) `execute`; [employee_leave_balance_summary.py L23–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L23-L33) `get_columns`; [employee_leave_balance_summary.js L1–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.js#L1-L55) `<module>`

---

<a id="h-hr-rpt-153"></a>

### H-HR-RPT-153 · Summary employee filters

`report` · trigger `called-by:get_data` · applies to Employee · confidence high

Employees are filtered by company, and by status (from `employee_status`) and department when given. The employee filter is applied to a field called `employee` of the Employee record.

**Evidence** [employee_leave_balance_summary.py L36–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L36-L47) `get_conditions`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_status_filter`

---

<a id="h-hr-rpt-154"></a>

### H-HR-RPT-154 · Summary balances

`calculation` · trigger `called-by:execute` · applies to Leave Allocation, Leave Ledger Entry · confidence high

For each employee the user is permitted to list, the leave details as of the chosen date are fetched; each leave type shows the remaining leaves of its allocation, or 0 when there is no allocation.

**Evidence** [employee_leave_balance_summary.py L50–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L50-L73) `get_data`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_leave_balance_summary`, `TestEmployeeLeaveBalance.test_get_leave_balance_near_alloc_expiry`

---

<a id="h-hr-rpt-155"></a>

### H-HR-RPT-155 · Remaining leaves used by the summary

`calculation` · trigger `called-by:get_data;called-by:get_leave_details` · applies to Leave Allocation, Leave Application · confidence high

Access to the employee's leave is validated first. For every allocation in force on the date, the remaining balance is computed by the leave balance function up to the allocation end, considering all leave of the allocation period, and rounded to System Settings `float_precision`, 2 when unset.

**Conditions**

- The summary does not pass the salary slip flag, so the allocation end date is used.

**Evidence** [leave_application.py L1009–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1043) `get_leave_details`; [employee_leave_balance_summary.py L62–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L62-L62) `get_data`

---

<a id="h-hr-rpt-156"></a>

### H-HR-RPT-156 · Employees working on a holiday

`report` · trigger `report:Employees working on a holiday` · applies to Attendance, Holiday · confidence high

The report lists employee, name, date, attendance status and holiday description for attendance recorded on a holiday.

**Conditions**

- The browser requires both dates (default current year) and company.

**Evidence** [employees_working_on_a_holiday.py L12–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L12-L18) `execute`; [employees_working_on_a_holiday.py L21–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L21-L51) `get_columns`; [employees_working_on_a_holiday.js L1–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.js#L1-L39) `<module>`

**Tests cited** `TestEmployeesWorkingOnAHoliday.test_report`

---

<a id="h-hr-rpt-157"></a>

### H-HR-RPT-157 · Holiday attendance selection

`calculation` · trigger `called-by:execute` · applies to Attendance, Holiday List Assignment · confidence high

Employees of the company (and department) that the user may list are resolved to their holiday lists over the period, and holidays in those ranges are collected, optionally only from the chosen `holiday_list`. With no holidays the report is empty. Otherwise submitted attendance within the period whose status is neither Absent nor On Leave is read, ordered by employee and date, and kept only when its date is a holiday for that employee. Weekly offs count as holidays here, and employee status is not filtered.

**Evidence** [employees_working_on_a_holiday.py L54–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L54-L88) `get_data`; [holiday_list.py L84–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L84-L117) `get_holidays_in_ranges_map`

---

<a id="h-hr-rpt-158"></a>

### H-HR-RPT-158 · Holiday list in effect per date

`calculation` · trigger `called-by:get_holiday_list_ranges_for_employees` · applies to Holiday List Assignment · confidence high

Submitted assignments of the employee and company are used. The employee's own effective ranges come first, company ranges fill gaps, and remaining dates take the latest assignment that started on or before the date (employee before company), or else the earliest assignment. An employee with no assignment at all gets no range.

**Evidence** [holiday_list.py L155–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L155-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L225–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L225-L234) `resolve_holiday_list_assignment`; [holiday_list.py L243–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L243-L250) `get_holiday_list_assignments`; [employees_working_on_a_holiday.py L60–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L60-L62) `get_data`

---

<a id="h-hr-rpt-159"></a>

### H-HR-RPT-159 · Leave Ledger report

`report` · trigger `report:Leave Ledger` · applies to Leave Ledger Entry · confidence high

The Leave Ledger report lists ledger entries with employee, creation date, from and to dates, leaves, leave type, transaction type and name, carry forward, expiry and unpaid flags, company and holiday list.

**Conditions**

- The browser requires both dates and defaults them from the user's year or the Leave Period, and defaults status to Active.

**Evidence** [leave_ledger.py L11–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L11-L15) `execute`; [leave_ledger.py L18–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L18-L116) `get_columns`; [leave_ledger.js L1–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L1-L108) `<module>`

---

<a id="h-hr-rpt-160"></a>

### H-HR-RPT-160 · Leave Ledger selection

`report` · trigger `called-by:execute` · applies to Leave Ledger Entry, Employee · confidence high

Submitted entries whose from date and to date both lie within the period are joined to Employee and filtered by employee, leave type, company, transaction type and name (on the ledger) and department and status (on the employee), ordered by employee, leave type and from date. The query applies no record permission condition.

**Evidence** [leave_ledger.py L119–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L119-L166) `get_data`

**Tests cited** `TestLeaveLedger.test_report_with_filters`

---

<a id="h-hr-rpt-161"></a>

### H-HR-RPT-161 · Leave Ledger total row

`calculation` · trigger `called-by:get_data` · applies to Leave Ledger Entry · confidence high

A total row summing the leaves is appended when both employee and leave type are filtered, or when all rows share one leave type and either an employee is filtered or all rows share one employee. It is labelled with the leave type. With an empty result and both filters set, a total of 0 is still added.

**Evidence** [leave_ledger.py L169–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L169-L196) `add_total_row`

**Tests cited** `TestLeaveLedger.test_totals`

---

<a id="h-hr-rpt-162"></a>

### H-HR-RPT-162 · Monthly Attendance Sheet filter checks

`validation` · trigger `report:Monthly Attendance Sheet` · applies to Attendance · confidence high

The report requires `filter_based_on`; for Month it requires month and year; for Date Range it requires both dates, a start not after the end, and a difference of at most 90 days. A company is always required.

**Conditions**

- The browser applies the same 90 day limit when a date changes, defaults to Month, the current month, status Active and `include_company_descendants` on.

**Refused when**

- No filter basis is chosen.
- Month or year is missing.
- A date of the range is missing.
- The start date is after the end date.
- The range spans more than 90 days.
- No company is chosen.

**Evidence** [monthly_attendance_sheet.py L40–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L40-L58) `execute`; [monthly_attendance_sheet.js L1–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L1-L60) `<module>`; [monthly_attendance_sheet.js L61–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L61-L150) `<module>`; [monthly_attendance_sheet.js L151–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L151-L205) `<module>`

**Tests cited** `TestMonthlyAttendanceSheet.test_validations`

---

<a id="h-hr-rpt-163"></a>

### H-HR-RPT-163 · Monthly Attendance Sheet run

`report` · trigger `report:Monthly Attendance Sheet` · applies to Attendance, Company · confidence high

The companies are the chosen one plus, when `include_company_descendants` is on, its descendants. With no attendance a warning is shown and nothing is returned; if attendance exists but no employee row results, a second warning is shown with the columns. The legend message is added only in the detailed view, and the chart is built from the attendance map.

**Refused when**

- A message (not a refusal) says no attendance records were found.
- A message says none match these criteria.

**Evidence** [monthly_attendance_sheet.py L60–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L60-L80) `execute`

**Tests cited** `TestMonthlyAttendanceSheet.test_monthly_attendance_sheet_report`

---

<a id="h-hr-rpt-164"></a>

### H-HR-RPT-164 · Status legend

`report` · trigger `called-by:execute` · applies to Attendance · confidence high

The legend lists each status with its abbreviation: Present P, Absent A, half day with other half absent HD/A, half day with other half present HD/P, Work From Home WFH, On Leave L, Holiday H, Weekly Off WO.

**Evidence** [monthly_attendance_sheet.py L83–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L83-L105) `get_message`; [monthly_attendance_sheet.py L26–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L26-L35) `<module>`

---

<a id="h-hr-rpt-165"></a>

### H-HR-RPT-165 · Attendance sheet columns

`report` · trigger `called-by:execute;called-by:set_defaults_for_summarized_view` · applies to Attendance · confidence high

A grouping column comes first when `group_by` is set, then employee and name. The summarised view adds total present, leaves, absent, holidays and unmarked days, one column per leave type, and late entry and early exit totals. The detailed view adds shift and one column per day.

**Evidence** [monthly_attendance_sheet.py L108–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L108-L188) `get_columns`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarized_view`

---

<a id="h-hr-rpt-166"></a>

### H-HR-RPT-166 · Leave type columns

`report` · trigger `called-by:get_columns` · applies to Leave Type · confidence high

Every Leave Type gets a numeric column keyed by its scrubbed name.

**Evidence** [monthly_attendance_sheet.py L191–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L191-L197) `get_columns_for_leave_types`

---

<a id="h-hr-rpt-167"></a>

### H-HR-RPT-167 · Day columns

`report` · trigger `called-by:get_columns;called-by:get_chart_data` · applies to Attendance · confidence high

Each date of the period gets a column labelled with day of month and weekday abbreviation and keyed by the date as day, month and year.

**Evidence** [monthly_attendance_sheet.py L200–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L200-L211) `get_columns_for_days`; [monthly_attendance_sheet.py L37–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L37-L37) `<module>`

---

<a id="h-hr-rpt-168"></a>

### H-HR-RPT-168 · Dates of the period

`calculation` · trigger `called-by:get_columns_for_days;called-by:get_attendance_status_for_summarized_view;called-by:get_attendance_status_for_detailed_view` · applies to Attendance · confidence high

For Month the period is every day of the chosen month and year; for Date Range it is every date of the range as given by the framework's date range helper.

**Evidence** [monthly_attendance_sheet.py L214–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L214-L225) `get_dates_in_period`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarised_view_with_date_range_across_month_boundary`

---

<a id="h-hr-rpt-169"></a>

### H-HR-RPT-169 · Days in the month

`calculation` · trigger `called-by:get_dates_in_period;called-by:get_date_range_from_filters` · applies to Attendance · confidence high

The number of days is the calendar length of the chosen month in the chosen year, leap years included.

**Evidence** [monthly_attendance_sheet.py L228–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L228-L229) `get_total_days_in_month`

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

The sheet loads the employees (rule [H-HR-RPT-174](/kb/rules/h-hr-rpt-2/#h-hr-rpt-174)) and their holidays (rule [H-HR-RPT-175](/kb/rules/h-hr-rpt-2/#h-hr-rpt-175)), then builds rows (rule [H-HR-RPT-177](/kb/rules/h-hr-rpt-2/#h-hr-rpt-177)). With `group_by`, grouped employees are flattened for the holiday lookup, and for each non-empty group value with at least one row a header row carrying the value precedes its rows. Employees whose group value is empty are therefore left out of a grouped sheet.

**Evidence** [monthly_attendance_sheet.py L239–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L239-L269) `get_data`

**Tests cited** `TestMonthlyAttendanceSheet.test_attendance_with_group_by_filter`

---

<a id="h-hr-rpt-172"></a>

### H-HR-RPT-172 · Attendance records read

`report` · trigger `called-by:get_attendance_map` · applies to Attendance, Employee · confidence high

Submitted attendance of the selected companies in the period, restricted by the user's permission conditions, is read ordered by employee and date. A Half Day whose `half_day_status` is Present or Absent is renamed to the matching "Half Day/Other Half ..." status. The employee filter applies directly; department (ignored when All Departments), branch, status and `employment_type` are matched on the joined Employee record.

**Evidence** [monthly_attendance_sheet.py L318–366](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L318-L366) `get_attendance_records`

**Tests cited** `TestMonthlyAttendanceSheet.test_attendance_with_employment_type_filter`, `TestMonthlyAttendanceSheet.test_attendance_with_department_and_branch_filter_combined`

---

<a id="h-hr-rpt-173"></a>

### H-HR-RPT-173 · Attendance map by employee and shift

`calculation` · trigger `called-by:execute` · applies to Attendance · confidence high

Records are arranged by employee, then shift, then date; a non-leave record without a shift uses an empty shift. On Leave days are applied after all other records, to every shift row the employee has, overriding what was recorded for that date. An employee with only leave records gets a single row under the shift of the first leave group.

**Evidence** [monthly_attendance_sheet.py L272–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L272-L315) `get_attendance_map`

**Tests cited** `TestMonthlyAttendanceSheet.test_single_shift_with_leaves_in_detailed_view`, `TestMonthlyAttendanceSheet.test_single_leave_record`

---

<a id="h-hr-rpt-174"></a>

### H-HR-RPT-174 · Employees on the attendance sheet

`report` · trigger `called-by:get_data` · applies to Employee · confidence high

Employees of the selected companies are read with designation, grade, department, branch, company and joining date, flagged `joined_in_current_period` when the joining date falls in the period. Employee, department (not All Departments), branch, status and `employment_type` filters apply. With `group_by` they are sorted and grouped by the lower-cased field of that name, an empty value becoming empty text. No record permission condition is applied to this read.

**Evidence** [monthly_attendance_sheet.py L369–433](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L369-L433) `get_employee_related_details`

**Tests cited** `TestMonthlyAttendanceSheet.test_attendance_with_branch_filter`

---

<a id="h-hr-rpt-175"></a>

### H-HR-RPT-175 · Holidays of the sheet employees

`calculation` · trigger `called-by:get_data` · applies to Holiday List Assignment, Holiday · confidence high

For all sheet employees at once, the holiday lists in effect between the period start and end are resolved from the employee's and company's assignments and their holidays collected per employee. With no employees the map is empty.

**Evidence** [monthly_attendance_sheet.py L436–447](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L436-L447) `get_employee_holiday_map`; [holiday_list.py L84–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L84-L117) `get_holidays_in_ranges_map`; [holiday_list.py L155–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L155-L176) `get_holiday_list_ranges_for_employees`

**Tests cited** `TestMonthlyAttendanceSheet.test_multiple_holiday_list_assignments_in_detailed_view`, `TestMonthlyAttendanceSheet.test_multiple_holiday_list_assignments_in_summarized_view`

---

<a id="h-hr-rpt-176"></a>

### H-HR-RPT-176 · Start and end of the period

`calculation` · trigger `called-by:get_employee_holiday_map` · applies to Attendance · confidence high

For Month the period runs from day 01 to the last day of the chosen month and year; for Date Range it is the given start and end dates.

**Evidence** [monthly_attendance_sheet.py L450–457](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L450-L457) `get_date_range_from_filters`

---

<a id="h-hr-rpt-177"></a>

### H-HR-RPT-177 · Which employees get rows

`report` · trigger `called-by:get_data` · applies to Attendance, Employee · confidence high

In the summarised view, an employee whose attendance summary is empty is skipped; otherwise one row is built from zero defaults, then the day totals, leave totals by type and late and early counts. In the detailed view, an employee without entries in the attendance map is skipped; otherwise one row per shift is added, each carrying the employee id and name.

**Evidence** [monthly_attendance_sheet.py L460–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L460-L498) `get_rows`

---

<a id="h-hr-rpt-178"></a>

### H-HR-RPT-178 · Zero defaults of the summary row

`defaulting` · trigger `called-by:get_rows` · applies to Attendance · confidence high

Every numeric (Float) column of the sheet is first set to 0.0, so leave types with no leave show zero.

**Evidence** [monthly_attendance_sheet.py L501–504](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L501-L504) `set_defaults_for_summarized_view`

---

<a id="h-hr-rpt-179"></a>

### H-HR-RPT-179 · Summarised day totals

`calculation` · trigger `called-by:get_rows` · applies to Attendance, Holiday · confidence high

An employee whose attendance sums are all zero or empty gets no row, even if the period has holidays. Total present is full Present or Work From Home days plus the half day present and half day worked portions; total leaves is On Leave days plus half day leave portions; total absent is Absent days plus half day absent portions.

**Formula**

present = full present days + half day present + half day worked; leaves = on leave days + half day leave; absent = absent days + half day absent

**Evidence** [monthly_attendance_sheet.py L513–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L513-L515) `get_attendance_status_for_summarized_view`; [monthly_attendance_sheet.py L531–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L531-L539) `get_attendance_status_for_summarized_view`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarized_view`

---

<a id="h-hr-rpt-180"></a>

### H-HR-RPT-180 · Holidays and unmarked days

`calculation` · trigger `called-by:get_rows` · applies to Attendance, Holiday · confidence high

Each date of the period that has no submitted attendance, and is not before the joining date of an employee who joined within the period, is classified: a weekly off or holiday adds to total holidays, anything else to unmarked days. Future dates of the period are counted too, and no relieving date is considered.

**Evidence** [monthly_attendance_sheet.py L517–529](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L517-L529) `get_attendance_status_for_summarized_view`

---

<a id="h-hr-rpt-181"></a>

### H-HR-RPT-181 · How half days are split in the summary

`calculation` · trigger `called-by:get_attendance_status_for_summarized_view` · applies to Attendance · confidence high

Sums are taken over submitted attendance of the employee, companies and period. A Half Day with a `leave_application` contributes 0.5 to leave; without one it contributes 0.5 to worked (counted as present). Independently, the other half contributes 0.5 to absent when `half_day_status` is Absent and 0.5 to present otherwise. The distinct attendance dates are returned for the unmarked day count. These queries apply no record permission condition.

**Evidence** [monthly_attendance_sheet.py L542–625](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L542-L625) `get_attendance_summary_and_days`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarized_view_with_leave_backed_half_day`

---

<a id="h-hr-rpt-182"></a>

### H-HR-RPT-182 · Detailed day cells

`report` · trigger `called-by:get_rows` · applies to Attendance, Holiday · confidence high

For each shift row and each date, the cell shows the abbreviation of the recorded status; where nothing is recorded and the employee has holidays, the holiday or weekly off status is used. A status with no abbreviation, including a Half Day with no half day status, and dates with neither, are left blank.

**Evidence** [monthly_attendance_sheet.py L628–659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L628-L659) `get_attendance_status_for_detailed_view`; [monthly_attendance_sheet.py L26–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L26-L35) `<module>`

**Tests cited** `TestMonthlyAttendanceSheet.test_detailed_view`

---

<a id="h-hr-rpt-183"></a>

### H-HR-RPT-183 · Holiday or weekly off for a date

`calculation` · trigger `called-by:get_attendance_status_for_summarized_view;called-by:get_attendance_status_for_detailed_view` · applies to Holiday · confidence high

The first holiday entry on the date decides: Weekly Off when marked `weekly_off`, otherwise Holiday. With no entry there is no status.

**Evidence** [monthly_attendance_sheet.py L662–672](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L662-L672) `get_holiday_status`

---

<a id="h-hr-rpt-184"></a>

### H-HR-RPT-184 · Leave totals by type

`calculation` · trigger `called-by:get_rows` · applies to Attendance, Leave Type · confidence high

Submitted attendance with a leave type in the period is grouped by `leave_type`; a Half Day counts 0.5 and any other record 1. Totals are keyed by the scrubbed leave type name. No record permission condition is applied.

**Evidence** [monthly_attendance_sheet.py L675–703](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L675-L703) `get_leave_summary`

---

<a id="h-hr-rpt-185"></a>

### H-HR-RPT-185 · Late entry and early exit totals

`calculation` · trigger `called-by:get_rows` · applies to Attendance · confidence high

The submitted attendance of the employee in the period with `late_entry` set and with `early_exit` set are counted separately.

**Evidence** [monthly_attendance_sheet.py L706–731](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L706-L731) `get_entry_exits_summary`

---

<a id="h-hr-rpt-186"></a>

### H-HR-RPT-186 · Years offered by the sheet filter

`report` · trigger `api:hrms.hr.report.monthly_attendance_sheet.monthly_attendance_sheet.get_attendance_years;client` · applies to Attendance · confidence high

The distinct years of all attendance records, latest first, are returned one per line; with no attendance, the current year. No company, document status or permission filter is applied. The browser uses the first as default.

**Evidence** [monthly_attendance_sheet.py L735–747](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L735-L747) `get_attendance_years`; [monthly_attendance_sheet.js L151–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L151-L205) `<module>`

---

<a id="h-hr-rpt-187"></a>

### H-HR-RPT-187 · Attendance sheet chart

`calculation` · trigger `called-by:execute` · applies to Attendance · confidence high

A line chart has absent, present and leave totals per date. Each shift row contributes: Absent adds 1 to absent, Present or Work From Home adds 1 to present, and a plain Half Day adds 0.5 to present and 0.5 to leave. On Leave adds 1 to leave only once per employee and date.

**Edge cases**

- Half days that carry a half day status were renamed when read (rule [H-HR-RPT-172](/kb/rules/h-hr-rpt-2/#h-hr-rpt-172)), so they match none of these cases and are not charted.

**Evidence** [monthly_attendance_sheet.py L750–792](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L750-L792) `get_chart_data`

**Tests cited** `TestMonthlyAttendanceSheet.test_chart_respects_user_permissions`

---

<a id="h-hr-rpt-188"></a>

### H-HR-RPT-188 · Project Profitability run

`report` · trigger `report:Project Profitability` · applies to Timesheet, Salary Slip, Sales Invoice · confidence high

The report returns profit rows and a utilisation chart; it first fetches rows (rule [H-HR-RPT-189](/kb/rules/h-hr-rpt-2/#h-hr-rpt-189)) and then computes cost and profit (rule [H-HR-RPT-190](/kb/rules/h-hr-rpt-2/#h-hr-rpt-190)).

**Conditions**

- The browser requires company and both dates, defaulting to the last month.

**Evidence** [project_profitability.py L9–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L9-L13) `execute`; [project_profitability.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L16-L19) `get_data`; [project_profitability.js L1–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.js#L1-L59) `<module>`

---

<a id="h-hr-rpt-189"></a>

### H-HR-RPT-189 · Timesheets counted for profitability

`report` · trigger `called-by:get_data` · applies to Timesheet, Salary Slip, Sales Invoice · confidence high

A row exists for each Timesheet linked both to a submitted Salary Slip and to a submitted Sales Invoice; other timesheets are absent. Filters are company, timesheet `start_date` from the start and `end_date` up to the end, customer, employee and project (`parent_project`). The invoice's `base_grand_total` and the slip's `base_gross_pay` are taken whole, so they repeat on every timesheet sharing the invoice or slip. No record permission condition is applied.

**Evidence** [project_profitability.py L22–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L22-L77) `get_rows`

**Tests cited** `TestProjectProfitability.test_project_profitability`

---

<a id="h-hr-rpt-190"></a>

### H-HR-RPT-190 · Utilisation, fractional cost and profit

`calculation` · trigger `called-by:get_data` · applies to Salary Slip, HR Settings · confidence high

Precision is the system `float_precision` default, 2 when unset. Utilisation is total billed hours divided by total working days of the slip times standard working hours, rounded. Fractional cost is base gross pay times utilisation and profit is invoice base grand total minus base gross pay times utilisation, each rounded. Utilisation is a ratio that is not converted to a percentage figure and is not capped. A row whose working days are 0 or less refuses the whole report.

**Refused when**

- A salary slip has total working days of 0 or less.

**Formula**

u = billed hours / (working days * standard hours); cost = pay * u; profit = invoice total - pay * u

**Evidence** [project_profitability.py L80–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L80-L103) `calculate_cost_and_profit`

---

<a id="h-hr-rpt-191"></a>

### H-HR-RPT-191 · Standard working hours required

`validation` · trigger `called-by:calculate_cost_and_profit` · applies to HR Settings · confidence high

The report refuses to run when HR Settings `standard_working_hours` is empty or zero, even when there are no rows.

**Settings**

- HR Settings `standard_working_hours`.

**Refused when**

- Standard Working Hours is not set.

**Evidence** [project_profitability.py L106–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L106-L116) `get_standard_working_hours`; [project_profitability.py L81–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L81-L84) `calculate_cost_and_profit`

---

<a id="h-hr-rpt-192"></a>

### H-HR-RPT-192 · Profitability chart

`report` · trigger `called-by:execute` · applies to Timesheet · confidence high

With rows, a bar chart shows utilisation per row labelled with employee name and timesheet end date; without rows there is no chart.

**Evidence** [project_profitability.py L119–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L119-L135) `get_chart_data`

---

<a id="h-hr-rpt-193"></a>

### H-HR-RPT-193 · Profitability columns

`report` · trigger `report:Project Profitability` · applies to Timesheet · confidence high

Columns are customer, employee, name, sales invoice, timesheet, project, bill amount, cost (gross pay), profit, utilisation, fractional cost (shown as integer), total billed hours (shown as integer), start and end date and a currency column that the row query does not fill.

**Evidence** [project_profitability.py L138–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.py#L138-L219) `get_columns`

---

<a id="h-hr-rpt-194"></a>

### H-HR-RPT-194 · Recruitment Analytics run

`report` · trigger `report:Recruitment Analytics` · applies to Staffing Plan, Job Opening, Job Applicant, Job Offer · confidence high

The report builds a tree from staffing plans to job openings, applicants and offers. Columns are staffing plan, job opening, applicant, applicant name, application status, offer, designation, offer date and offer status.

**Conditions**

- The browser requires company and `on_date`, defaulting to today.

**Evidence** [recruitment_analytics.py L9–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L9-L18) `execute`; [recruitment_analytics.py L21–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L21-L66) `get_columns`; [recruitment_analytics.js L1–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.js#L1-L23) `<module>`

---

<a id="h-hr-rpt-195"></a>

### H-HR-RPT-195 · Recruitment chain

`report` · trigger `called-by:execute` · applies to Staffing Plan, Job Opening · confidence high

The plans are fetched, then openings for those plans, applicants for those openings and offers for those applicants. Only plans having at least one opening produce rows.

**Evidence** [recruitment_analytics.py L69–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L69-L81) `get_data`

---

<a id="h-hr-rpt-196"></a>

### H-HR-RPT-196 · Staffing plans counted

`report` · trigger `called-by:get_data` · applies to Staffing Plan · confidence high

Staffing plans of the company that the user may see and whose `to_date` is strictly after `on_date` are read, joined to their detail lines; a plan without detail lines is not found. No document status filter is applied.

**Evidence** [recruitment_analytics.py L119–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L119-L153) `get_staffing_plan`

---

<a id="h-hr-rpt-197"></a>

### H-HR-RPT-197 · Openings per plan

`report` · trigger `called-by:get_data` · applies to Job Opening · confidence high

Openings the user may list whose staffing plan is in the set and whose company matches are grouped by plan.

**Evidence** [recruitment_analytics.py L156–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L156-L174) `get_job_opening`

---

<a id="h-hr-rpt-198"></a>

### H-HR-RPT-198 · Applicants per opening

`report` · trigger `called-by:get_data` · applies to Job Applicant · confidence high

Applicants the user may list whose `job_title` is one of the openings are grouped by opening.

**Evidence** [recruitment_analytics.py L177–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L177-L195) `get_job_applicant`

---

<a id="h-hr-rpt-199"></a>

### H-HR-RPT-199 · Offers per applicant

`report` · trigger `called-by:get_data` · applies to Job Offer · confidence high

Offers the user may list for those applicants in the company are grouped by applicant, with status, offer date and designation; no document status filter applies.

**Evidence** [recruitment_analytics.py L198–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L198-L214) `get_job_offer`

---

<a id="h-hr-rpt-200"></a>

### H-HR-RPT-200 · Opening rows

`report` · trigger `called-by:get_data` · applies to Job Opening · confidence high

For each plan, every opening adds a row with plan and opening, followed by its applicant rows.

**Evidence** [recruitment_analytics.py L84–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L84-L95) `get_parent_row`

---

<a id="h-hr-rpt-201"></a>

### H-HR-RPT-201 · Applicant rows

`report` · trigger `called-by:get_parent_row` · applies to Job Applicant, Job Offer · confidence high

Each applicant of an opening is an indented row with id, name and status. When the applicant has offers, only the first returned one is shown, with its id, status, designation and offer date written day-month-year.

**Edge cases**

- An offer without an offer date would make the date formatting fail.

**Evidence** [recruitment_analytics.py L98–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.py#L98-L116) `get_child_row`

---

<a id="h-hr-rpt-202"></a>

### H-HR-RPT-202 · Shift Attendance run and columns

`report` · trigger `report:Shift Attendance` · applies to Attendance · confidence high

The report lists submitted attendance with shift timings and late and early durations, plus a chart and summary. Columns are employee, shift, date, status, shift start and end, in and out times, working hours, late entry and early exit durations, department, company, actual shift window and attendance id.

**Conditions**

- The browser requires dates (current month) and company, and defaults `consider_grace_period` on and `include_attendance_without_checkins` off.

**Evidence** [shift_attendance.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L14-L19) `execute`; [shift_attendance.py L22–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L22-L132) `get_columns`; [shift_attendance.js L1–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.js#L1-L97) `<module>`

---

<a id="h-hr-rpt-203"></a>

### H-HR-RPT-203 · Shift Attendance assembly

`report` · trigger `called-by:execute` · applies to Attendance, Employee Checkin · confidence high

Rows with checkins are read and formatted (rule [H-HR-RPT-207](/kb/rules/h-hr-rpt-2/#h-hr-rpt-207)). When `include_attendance_without_checkins` is set, rows without checkins are appended without that formatting. All rows are then sorted by attendance date.

**Evidence** [shift_attendance.py L135–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L135-L141) `get_data`

**Tests cited** `TestShiftAttendance.test_get_attendance_records_without_checkins`

---

<a id="h-hr-rpt-204"></a>

### H-HR-RPT-204 · Base attendance selection

`report` · trigger `called-by:get_attendance_with_checkins;called-by:get_attendance_without_checkins` · applies to Attendance, Shift Type · confidence high

Submitted attendance joined to its Shift Type (records without a shift are excluded), one row per attendance, under the user's permission conditions. `from_date` and `to_date` bound the date inclusively, `employment_type` is matched on the Employee record when non-empty, the two option filters are skipped, and every other filter must equal the Attendance field of the same name.

**Evidence** [shift_attendance.py L246–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L246-L292) `get_base_attendance_query`

**Tests cited** `TestShiftAttendance.test_employment_type_filter`, `TestShiftAttendance.test_user_permission_on_attendance_records`

---

<a id="h-hr-rpt-205"></a>

### H-HR-RPT-205 · Attendance with checkins

`report` · trigger `called-by:get_data` · applies to Attendance, Employee Checkin, Shift Type · confidence high

Only attendance linked from an Employee Checkin is returned, with the shift times of one linked checkin and the shift type's late and early marking settings and grace periods. When grace periods are not considered, a `late_entry` filter additionally requires in time after shift start and an `early_exit` filter requires out time before shift end.

**Evidence** [shift_attendance.py L217–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L217-L243) `get_attendance_with_checkins`

---

<a id="h-hr-rpt-206"></a>

### H-HR-RPT-206 · Attendance without checkins

`report` · trigger `called-by:get_data` · applies to Attendance · confidence high

Attendance of the base selection with no linked Employee Checkin is returned.

**Evidence** [shift_attendance.py L295–306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L295-L306) `get_attendance_without_checkins`

---

<a id="h-hr-rpt-207"></a>

### H-HR-RPT-207 · Formatting of rows with checkins

`calculation` · trigger `called-by:get_data` · applies to Attendance · confidence high

For each row late and early durations are computed, working hours are rounded, and in and out times, shift times and actual shift times are reformatted for display.

**Evidence** [shift_attendance.py L309–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L309-L320) `update_data`

---

<a id="h-hr-rpt-208"></a>

### H-HR-RPT-208 · Late entry duration

`calculation` · trigger `called-by:update_data` · applies to Attendance, Shift Type · confidence high

With grace considered, only rows already flagged `late_entry` get a duration: in time minus shift start plus the grace minutes, the grace being 0 unless the shift type enables late entry marking. Without grace, any row with an in time after shift start is flagged late and its duration is in time minus shift start. A non-zero duration is formatted as text.

**Formula**

late by = in_time - (shift_start + grace)

**Evidence** [shift_attendance.py L348–358](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L348-L358) `update_late_entry`

---

<a id="h-hr-rpt-209"></a>

### H-HR-RPT-209 · Early exit duration

`calculation` · trigger `called-by:update_data` · applies to Attendance, Shift Type · confidence high

With grace considered, only rows flagged `early_exit` get a duration: shift end minus the grace minutes minus out time, the grace being 0 unless early exit marking is enabled. Without grace, any row with an out time before shift end is flagged and the duration is shift end minus out time. A non-zero duration is formatted as text.

**Formula**

early by = (shift_end - grace) - out_time

**Evidence** [shift_attendance.py L361–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L361-L371) `update_early_exit`

---

<a id="h-hr-rpt-210"></a>

### H-HR-RPT-210 · Working hours rounding

`calculation` · trigger `called-by:update_data` · applies to Attendance · confidence high

Working hours are rounded to the system `float_precision` default, 2 when unset.

**Evidence** [shift_attendance.py L323–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L323-L325) `format_float_precision`

---

<a id="h-hr-rpt-211"></a>

### H-HR-RPT-211 · In and out time display

`report` · trigger `called-by:update_data` · applies to Attendance · confidence high

When only one of in time or out time exists and it falls on the attendance date, it is shown as a time of day; otherwise both go through the same-date formatting (rule [H-HR-RPT-212](/kb/rules/h-hr-rpt-2/#h-hr-rpt-212)).

**Evidence** [shift_attendance.py L328–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L328-L335) `format_in_out_time`

---

<a id="h-hr-rpt-212"></a>

### H-HR-RPT-212 · Same-day time display

`report` · trigger `called-by:update_data;called-by:format_in_out_time` · applies to Attendance · confidence high

Two datetimes on the same date are shown as times only; in every other case, including a missing value, both are formatted as date and time.

**Evidence** [shift_attendance.py L338–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L338-L345) `convert_datetime_to_time_for_same_date`

---

<a id="h-hr-rpt-213"></a>

### H-HR-RPT-213 · Shift Attendance summary

`calculation` · trigger `called-by:execute` · applies to Attendance · confidence high

With rows, the summary counts present records (Present or Work From Home), Half Day records, all other statuses as absent records, and rows flagged late entry and early exit. Without rows there is no summary.

**Evidence** [shift_attendance.py L144–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L144-L194) `get_report_summary`

**Tests cited** `TestShiftAttendance.test_report_summary`, `TestShiftAttendance.test_work_from_home_counts_as_present_in_summary`

---

<a id="h-hr-rpt-214"></a>

### H-HR-RPT-214 · Shift Attendance chart

`report` · trigger `called-by:execute` · applies to Attendance · confidence high

With rows, a percentage chart shows the number of rows per shift.

**Evidence** [shift_attendance.py L197–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.py#L197-L214) `get_chart_data`

**Tests cited** `TestShiftAttendance.test_chart`

---

<a id="h-hr-rpt-215"></a>

### H-HR-RPT-215 · Unpaid Expense Claim run

`report` · trigger `report:Unpaid Expense Claim` · applies to Expense Claim · confidence high

The report lists claims still owed with employee, name, claim, posting date, company, department, branch, sanctioned, paid and outstanding amounts. Rows are grouped only when there is data and `group_by` is set.

**Evidence** [unpaid_expense_claim.py L11–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L11-L21) `execute`; [unpaid_expense_claim.py L24–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L24-L91) `get_columns`; [unpaid_expense_claim.js L1–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.js#L1-L64) `<module>`

---

<a id="h-hr-rpt-216"></a>

### H-HR-RPT-216 · Which claims are unpaid

`calculation` · trigger `called-by:execute` · applies to Expense Claim, Payment Ledger Entry · confidence high

Submitted claims with `is_paid` off are joined to Payment Ledger Entries posted against them that are not delinked; the outstanding amount is their sum and only claims with a non-zero sum are listed. Claims with no ledger entry never appear. Filters are employee, company, department and employee branch. Rows are ordered by department, branch or, by default, employee. No record permission condition is applied.

**Formula**

outstanding = sum of payment ledger amount per claim

**Evidence** [unpaid_expense_claim.py L163–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L163-L210) `get_unclaimed_expese_claims`

---

<a id="h-hr-rpt-217"></a>

### H-HR-RPT-217 · Unpaid claims grouped with totals

`calculation` · trigger `called-by:execute` · applies to Expense Claim · confidence high

Each group (Employee, Department or Branch) has a bold header with sums of sanctioned, paid and outstanding amounts, followed by its claims indented. An Employee group is labelled id and name; an empty group value reads Not Set. A final bold Total row sums the groups. Amounts of different companies are added without currency conversion.

**Evidence** [unpaid_expense_claim.py L94–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.py#L94-L160) `build_grouped_result`

---

<a id="h-hr-rpt-218"></a>

### H-HR-RPT-218 · Vehicle Expenses run

`report` · trigger `report:Vehicle Expenses` · applies to Vehicle, Vehicle Log · confidence high

The report lists vehicle logs with vehicle, make, model, location, log, odometer, date, fuel quantity, price, fuel expense, service expense and employee, plus a monthly chart.

**Conditions**

- The browser offers Fiscal Year (default) or Date Range.

**Evidence** [vehicle_expenses.py L13–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L13-L20) `execute`; [vehicle_expenses.py L23–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L23-L60) `get_columns`; [vehicle_expenses.js L1–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.js#L1-L68) `<module>`

---

<a id="h-hr-rpt-219"></a>

### H-HR-RPT-219 · Vehicle log selection and fuel expense

`calculation` · trigger `called-by:execute` · applies to Vehicle, Vehicle Log · confidence high

Submitted Vehicle Logs dated within the period are matched to vehicles by license plate, ordered by date, optionally for one employee or vehicle. Fuel expense is fuel quantity times price. Each row also gets its service expense (rule [H-HR-RPT-221](/kb/rules/h-hr-rpt-2/#h-hr-rpt-221)). No record permission condition is applied.

**Formula**

fuel_expense = fuel_qty * price

**Evidence** [vehicle_expenses.py L63–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L63-L102) `get_vehicle_log_data`

**Tests cited** `TestVehicleExpenses.test_vehicle_expenses_based_on_fiscal_year`

---

<a id="h-hr-rpt-220"></a>

### H-HR-RPT-220 · Report period

`defaulting` · trigger `called-by:get_vehicle_log_data` · applies to Fiscal Year · confidence high

With `filter_based_on` Fiscal Year and a fiscal year chosen, its start and end dates are used; otherwise `from_date` and `to_date`.

**Evidence** [vehicle_expenses.py L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L105-L112) `get_period_dates`

---

<a id="h-hr-rpt-221"></a>

### H-HR-RPT-221 · Service expense of a log

`calculation` · trigger `called-by:get_vehicle_log_data` · applies to Vehicle Service · confidence high

The service expense is the sum of `expense_amount` of the service rows of the submitted log, 0 when none.

**Evidence** [vehicle_expenses.py L115–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L115-L127) `get_service_expense`

---

<a id="h-hr-rpt-222"></a>

### H-HR-RPT-222 · Vehicle expense chart

`calculation` · trigger `called-by:execute` · applies to Vehicle Log · confidence high

Monthly periods are generated from the filters. For each, fuel and service expenses of rows dated within the period, ends included, are summed and shown as two line series; a series is added only if there is at least one period.

**Evidence** [vehicle_expenses.py L130–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.py#L130-L171) `get_chart_data`

---

<a id="h-hr-rpt-223"></a>

### H-HR-RPT-223 · Job application form shows the opening title

`permission` · trigger `api:job_application web form;client` · applies to Job Opening, Job Applicant · confidence high

The public job application web form, open without login, receives a `job_title` parameter naming an opening. When it is non-empty text, the title of that Job Opening is supplied only if the opening is published; otherwise nothing is shared. The browser then displays the title in place of the id in the read-only field.

**Evidence** [job_application.py L4–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.py#L4-L12) `get_context`; [job_application.json L8–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L8-L13) `<module>`

---

<a id="h-hr-rpt-224"></a>

### H-HR-RPT-224 · Resume link check on the application form

`validation` · trigger `client` · applies to Job Applicant · confidence high

When the resume link changes and is not a valid URL, the browser shows a warning. It does not block submission and this file has no server counterpart of the check.

**Evidence** [job_application.json L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.json#L13-L13) `<module>`; [job_application.py L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/web_form/job_application/job_application.py#L4-L4) `get_context`

---
