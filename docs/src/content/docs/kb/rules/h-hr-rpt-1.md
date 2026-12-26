---
title: "H-HR-RPT: rules 001 to 120"
description: "Rule catalogue for HR reports and pages, part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [HR reports and pages](/kb/hr/h-hr-rpt/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-hr-rpt-001"></a>

### H-HR-RPT-001 · Employees by Age chart: company filter

`report` · trigger `client` · applies to Employee · confidence high

The Employees by Age chart offers one filter, `company`, preset to the user default company.

**Evidence** [employees_by_age.js L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.js#L1-L15) `<module>`

---

<a id="h-hr-rpt-002"></a>

### H-HR-RPT-002 · Hiring vs Attrition chart: filters

`defaulting` · trigger `client` · applies to Employee · confidence high

The chart filters are `company` (user default), `from_date` (required, preset to the default year start), `to_date` (preset to the default year end, not required) and `time_interval` (required; Monthly, Quarterly or Yearly; Monthly by default).

**Evidence** [hiring_vs_attrition_count.js L1–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.js#L1-L36) `<module>`

---

<a id="h-hr-rpt-003"></a>

### H-HR-RPT-003 · Appraisal Overview: filters

`report` · trigger `client` · applies to Appraisal · confidence high

`company` is required and preset to the user default; changing it clears the `employee` filter and refreshes. The `employee` choices are limited to that company. `appraisal_cycle`, `department` and `designation` are optional.

**Evidence** [appraisal_overview.js L1–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.js#L1-L52) `<module>`

---

<a id="h-hr-rpt-004"></a>

### H-HR-RPT-004 · Employee Advance Summary: filters

`report` · trigger `client` · applies to Employee Advance · confidence high

`company` is required, preset to the user default, and changing it clears `employee`, whose choices are limited to the company. `from_date` defaults to the start of the current fiscal year and `to_date` to today. `status` may be blank, Draft, Paid, Partially Paid, Unpaid, Claimed or Cancelled; `department` and `branch` accept several values; `advance_account` accepts several accounts of the company whose `account_type` is Receivable; `group_by` may be blank, Employee, Department or Branch. Rows flagged `bold` are shown in bold.

**Evidence** [employee_advance_summary.js L1–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.js#L1-L99) `<module>`

---

<a id="h-hr-rpt-005"></a>

### H-HR-RPT-005 · Employee Analytics: filters

`report` · trigger `client` · applies to Employee · confidence high

`company` (preset to the user default) and `parameter` are both required. The parameter is one of Branch, Grade, Department, Designation or Employment Type.

**Evidence** [employee_analytics.js L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.js#L1-L24) `<module>`

---

<a id="h-hr-rpt-006"></a>

### H-HR-RPT-006 · Employee Birthday: filters

`defaulting` · trigger `client` · applies to Employee · confidence high

The `month` filter is preset to the current month (Jan to Dec) and `company` to the user default.

**Evidence** [employee_birthday.js L1–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.js#L1-L35) `<module>`

---

<a id="h-hr-rpt-007"></a>

### H-HR-RPT-007 · Employee Exits: filters

`report` · trigger `client` · applies to Exit Interview, Employee · confidence high

`from_date` defaults to twelve months before today and `to_date` to today; `company` has no default and changing it clears `employee` and `reports_to`, both limited to the company. Further filters are `department`, `designation`, `interview_status` (Pending, Scheduled, Completed), `final_decision` (Employee Retained, Exit Confirmed) and the check boxes `exit_interview_pending`, `questionnaire_pending` and `fnf_pending`.

**Evidence** [employee_exits.js L1–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.js#L1-L99) `<module>`

---

<a id="h-hr-rpt-008"></a>

### H-HR-RPT-008 · Employee Hours Utilization: filters

`report` · trigger `client` · applies to Timesheet · confidence high

`company`, `from_date` and `to_date` are required; the company is the user default, the dates run from one month before today to today. Changing the company clears `employee`, which is limited to the company. `department` and `project` are optional.

**Evidence** [employee_hours_utilization_based_on_timesheet.js L1–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.js#L1-L60) `<module>`

---

<a id="h-hr-rpt-009"></a>

### H-HR-RPT-009 · Employee Leave Balance: filters

`report` · trigger `client` · applies to Leave Application · confidence high

`from_date`, `to_date` and `company` are required. Changing the company clears `employee`, limited to that company. `employee_status` may be blank, Active, Inactive, Suspended or Left and is Active by default. `consolidate_leave_types` is on by default and shown only while no employee is chosen.

**Evidence** [employee_leave_balance.js L1–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.js#L1-L98) `<module>`

---

<a id="h-hr-rpt-010"></a>

### H-HR-RPT-010 · Employee Leave Balance: period and employee preset on opening

`defaulting` · trigger `client` · applies to Leave Application · confidence high

On opening, the active leave period around today of the user default company is fetched and its first `from_date` and `to_date` fill the date filters. If the user has user permissions on Employee and no employee is chosen, the current employee is filled in.

**Edge cases**

- The first returned period is used without checking that one exists.

**Evidence** [employee_leave_balance.js L1–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.js#L1-L98) `<module>`

---

<a id="h-hr-rpt-011"></a>

### H-HR-RPT-011 · Employee Leave Balance Summary: filters

`report` · trigger `client` · applies to Leave Application · confidence high

`date` (today) and `company` (user default) are required. Changing the company clears `employee`, limited to the company. `department` is optional and `employee_status` (blank, Active, Inactive, Suspended, Left) is Active by default.

**Evidence** [employee_leave_balance_summary.js L1–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.js#L1-L60) `<module>`

---

<a id="h-hr-rpt-012"></a>

### H-HR-RPT-012 · Employees working on a holiday: filters

`report` · trigger `client` · applies to Attendance · confidence high

`from_date`, `to_date` and `company` are required, preset to the start and end of the current year and the user default company. `holiday_list` and `department` are optional.

**Evidence** [employees_working_on_a_holiday.js L1–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.js#L1-L42) `<module>`

---

<a id="h-hr-rpt-013"></a>

### H-HR-RPT-013 · Leave Ledger: filters

`report` · trigger `client` · applies to Leave Ledger Entry · confidence high

`from_date` and `to_date` are required and preset to the default year start and end. Optional filters are `leave_type`, `employee` (limited to the company), employee `status` (Active by default), `company` (user default; changing it clears the employee), `department`, `transaction_type` (Leave Allocation, Leave Application, Leave Encashment or Leave Adjustment) and `transaction_name`.

**Evidence** [leave_ledger.js L1–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L1-L120) `<module>`

---

<a id="h-hr-rpt-014"></a>

### H-HR-RPT-014 · Leave Ledger: leave period preset and colouring

`report` · trigger `client` · applies to Leave Ledger Entry · confidence high

On opening, only if either date filter is empty, the active leave period around today of the default company fills both dates. In the `leaves` column negative values are shown red and all others, including zero, green.

**Edge cases**

- The first returned period is used without checking that one exists.

**Evidence** [leave_ledger.js L1–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L1-L120) `<module>`

---

<a id="h-hr-rpt-015"></a>

### H-HR-RPT-015 · Monthly Attendance Sheet: filters and defaults

`report` · trigger `client` · applies to Attendance · confidence high

`filter_based_on` is Month (default) or Date Range, and the month and year or the start and end date filters are shown accordingly. `month` defaults to the current month. `company` is required (user default) and limits the `employee` and `department` choices. `status` (employee status) is Active by default, `include_company_descendants` is on and `summarized_view` off. Optional filters are `employment_type`, `branch` and `group_by` (Branch, Grade, Department or Designation).

**Evidence** [monthly_attendance_sheet.js L5–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L5-L145) `<module>`

---

<a id="h-hr-rpt-016"></a>

### H-HR-RPT-016 · Monthly Attendance Sheet: mandatory date filters follow the basis

`validation` · trigger `client` · applies to Attendance · confidence high

Choosing Month makes `month` and `year` mandatory and `start_date` and `end_date` optional; choosing Date Range does the reverse. The flags are set only when the basis is changed.

**Evidence** [monthly_attendance_sheet.js L7–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L7-L30) `<module>`; [monthly_attendance_sheet.js L183–187](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L183-L187) `<module>`

---

<a id="h-hr-rpt-017"></a>

### H-HR-RPT-017 · Monthly Attendance Sheet: date range limit

`validation` · trigger `client` · applies to Attendance · confidence high

When `start_date` or `end_date` changes and both are filled, the whole days between them are counted; more than 90 is refused in the browser, otherwise the report refreshes. A difference of exactly 90 days passes, and an end before the start also passes this check.

**Refused when**

- The chosen date range is longer than 90 days.

**Porting notes**

- This limit is a browser check in the report script.

**Evidence** [monthly_attendance_sheet.js L52–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L52-L65) `<module>`; [monthly_attendance_sheet.js L188–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L188-L204) `<module>`

---

<a id="h-hr-rpt-018"></a>

### H-HR-RPT-018 · Monthly Attendance Sheet: year choices

`defaulting` · trigger `client` · applies to Attendance · confidence high

On opening, the `year` choices are loaded as the distinct years of attendance records, latest first, or the current year when there are none, and the first is preselected.

**Evidence** [monthly_attendance_sheet.js L66–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L66-L71) `<module>`; [monthly_attendance_sheet.js L146–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L146-L156) `<module>`; [monthly_attendance_sheet.py L734–747](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L734-L747) `get_attendance_years`

---

<a id="h-hr-rpt-019"></a>

### H-HR-RPT-019 · Monthly Attendance Sheet: cell highlighting

`report` · trigger `client` · applies to Attendance · confidence high

With grouping, the first data column is bold. In the detailed view day cells are coloured by code: HD/P, HD/A, P or WFH, A and L each have their own colour and any other value is grey. The summarized view has no day colouring.

**Evidence** [monthly_attendance_sheet.js L158–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L158-L181) `<module>`

---

<a id="h-hr-rpt-020"></a>

### H-HR-RPT-020 · Project Profitability: filters

`report` · trigger `client` · applies to Project · confidence high

`company`, `start_date` and `end_date` are required; the dates run from one month before today to today. Changing the company clears `employee`, limited to the company. `customer` and `project` are optional.

**Evidence** [project_profitability.js L1–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/project_profitability/project_profitability.js#L1-L60) `<module>`

---

<a id="h-hr-rpt-021"></a>

### H-HR-RPT-021 · Recruitment Analytics: filters

`report` · trigger `client` · applies to Job Opening · confidence high

`company` (user default) and `on_date` (today) are both required.

**Evidence** [recruitment_analytics.js L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.js#L1-L24) `<module>`

---

<a id="h-hr-rpt-022"></a>

### H-HR-RPT-022 · Shift Attendance: filters

`report` · trigger `client` · applies to Attendance · confidence high

`from_date`, `to_date` and `company` are required; the dates are preset to the current month start and end. Changing the company clears `employee`, limited to the company. `employment_type` is hidden from users who cannot read Employment Type. `consider_grace_period` is on and `include_attendance_without_checkins` off by default; `late_entry`, `early_exit`, `shift` and `department` are optional.

**Evidence** [shift_attendance.js L1–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.js#L1-L98) `<module>`

---

<a id="h-hr-rpt-023"></a>

### H-HR-RPT-023 · Shift Attendance: late and early highlighting

`report` · trigger `client` · applies to Attendance · confidence high

The `in_time` of a row flagged `late_entry` and the `out_time` of a row flagged `early_exit` are shown in red.

**Evidence** [shift_attendance.js L1–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/shift_attendance/shift_attendance.js#L1-L98) `<module>`

---

<a id="h-hr-rpt-024"></a>

### H-HR-RPT-024 · Unpaid Expense Claim: filters

`report` · trigger `client` · applies to Expense Claim · confidence high

`company` defaults to the user default and changing it clears `department` and `employee`, both limited to the company. `branch` is optional and `group_by` may be blank, Employee, Department or Branch. Rows flagged `bold` are shown in bold.

**Evidence** [unpaid_expense_claim.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/unpaid_expense_claim/unpaid_expense_claim.js#L1-L65) `<module>`

---

<a id="h-hr-rpt-025"></a>

### H-HR-RPT-025 · Vehicle Expenses: filters

`report` · trigger `client` · applies to Vehicle Log · confidence high

`filter_based_on` is Fiscal Year (default) or Date Range. Fiscal Year shows `fiscal_year` (user default); Date Range shows `from_date` (twelve months before today) and `to_date` (today). `vehicle` and `employee` are optional. The matching fields become mandatory when the basis is changed.

**Evidence** [vehicle_expenses.js L1–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/vehicle_expenses/vehicle_expenses.js#L1-L69) `<module>`

---

<a id="h-hr-rpt-026"></a>

### H-HR-RPT-026 · Employee profile: section types and size limits

`validation` · trigger `api:save_sections` · applies to Employee · confidence high

A profile section must be a Cover, Headline, Text, Tags, Photos or Links section, and at most 20 sections are allowed. A title is cut to 140 characters, headline and text content to 5000, and lists of links or photos to 12 items. Tags are cut to 60 characters each and to 30 tags.

**Refused when**

- The sections are not a list.
- There are more than 20 sections.
- A section is of an unknown type.

**Evidence** [employee_profile.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L39-L45) `<module>`; [employee_profile.py L595–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L595-L605) `save_sections`; [employee_profile.py L615–633](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L615-L633) `clean_section`

---

<a id="h-hr-rpt-027"></a>

### H-HR-RPT-027 · Employee profile: which fields may be changed

`permission` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_details` · applies to Employee · confidence high

The person may change date of birth, gender, blood group, marital status, the contact fields (`cell_number`, `personal_email`, `current_address`, `permanent_address`) and the emergency contact fields. A user who can manage the employee may also change `department`, `branch`, `date_of_joining`, `employment_type`, `grade`, `default_shift`, `notice_number_of_days`, `bank_name`, `bank_ac_no`, `iban` and `ifsc_code`. Any other field is refused.

**Refused when**

- The details are not a set of fields.
- A field outside the permitted list is sent.

**Evidence** [employee_profile.py L62–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L62-L81) `<module>`; [employee_profile.py L535–541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L535-L541) `<module>`

---

<a id="h-hr-rpt-028"></a>

### H-HR-RPT-028 · Employee profile: public card fields

`report` · trigger `called-by:page methods` · applies to Employee · confidence high

The card of a person is read from name, employee name, image, designation, department name, branch, company, company email, manager (`reports_to`), joining date, birth date, `user_id` and status.

**Evidence** [employee_profile.py L47–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L47-L60) `<module>`; [employee_profile.py L133–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L133-L135) `get_person`

---

<a id="h-hr-rpt-029"></a>

### H-HR-RPT-029 · Employee profile: request types handled

`permission` · trigger `called-by:page methods` · applies to Bank Details Change Request, Asset Request · confidence high

The profile handles two kinds of request, Bank Details Change Request and Asset Request. Someone viewing another person may review a kind only with submit permission on it, and only these kinds can be withdrawn here.

**Refused when**

- A document of another type is withdrawn here.

**Evidence** [employee_profile.py L82–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L82-L82) `<module>`; [employee_profile.py L119–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L119-L125) `<module>`; [employee_profile.py L750–753](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L750-L753) `<module>`

---

<a id="h-hr-rpt-030"></a>

### H-HR-RPT-030 · Employee profile: choice list limit

`report` · trigger `called-by:page methods` · applies to Employee · confidence high

For a user who can manage the employee, the branch, employment type, grade, shift and department choices are each limited to 500 entries, sorted by name. Departments are the non group departments of the company, sorted by `department_name`.

**Evidence** [employee_profile.py L84–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L84-L84) `<module>`; [employee_profile.py L150–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L150-L161) `get_options`

---

<a id="h-hr-rpt-031"></a>

### H-HR-RPT-031 · Employee profile: recently decided requests

`report` · trigger `called-by:page methods` · applies to Bank Details Change Request, Asset Request · confidence high

Decided requests stay visible while `modified` is within the last 30 days. Rejected requests are submitted ones with status Rejected, newest first, at most 20 by default. The last decided bank request is shown only while no draft one exists.

**Evidence** [employee_profile.py L87–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L87-L87) `<module>`; [employee_profile.py L327–340](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L327-L340) `get_rejected`; [employee_profile.py L374–389](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L374-L389) `get_decided_bank_request`

---

<a id="h-hr-rpt-032"></a>

### H-HR-RPT-032 · Employee profile: bank details shown masked

`report` · trigger `called-by:page methods` · applies to Employee · confidence high

Bank details are bank name, account number and IBAN, plus `ifsc_code` when the Employee definition has it. The account number and IBAN are masked in the private view.

**Evidence** [employee_profile.py L72–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L72-L72) `<module>`; [employee_profile.py L343–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L343-L345) `get_bank_fields`; [employee_profile.py L248–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L248-L256) `get_private`

---

<a id="h-hr-rpt-033"></a>

### H-HR-RPT-033 · Employee profile: phone numbers

`validation` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_details` · applies to Employee · confidence high

`cell_number` and `emergency_phone_number` must be valid phone numbers containing from 7 to 15 digits.

**Refused when**

- The phone number does not have 7 to 15 digits.

**Evidence** [employee_profile.py L73–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L73-L73) `<module>`; [employee_profile.py L579–582](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L579-L582) `<module>`

---

<a id="h-hr-rpt-034"></a>

### H-HR-RPT-034 · Employee profile: page access

`permission` · trigger `called-by:page methods` · applies to Employee · confidence high

Only desk users (System User) who are permitted on the `PAGE` employee-profile may open profiles.

**Refused when**

- A portal user or a user without the page permission asks for a profile.

**Evidence** [employee_profile.py L39–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L39-L39) `<module>`; [employee_profile.py L168–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L168-L171) `<module>`

---

<a id="h-hr-rpt-035"></a>

### H-HR-RPT-035 · Organizational chart: access check

`permission` · trigger `called-by:page methods` · applies to Employee · confidence high

The user must be a desk user (System User), be permitted on the organizational-chart page, and the requested company must be among the companies the user may see.

**Refused when**

- The user is not a System User.
- The user is not permitted on the page.
- The company is not one the user may see.

**Evidence** [organizational_chart.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L15-L15) `<module>`; [organizational_chart.py L42–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L42-L55) `<module>`

---

<a id="h-hr-rpt-036"></a>

### H-HR-RPT-036 · Organizational chart: team preview size

`report` · trigger `called-by:page methods` · applies to Employee · confidence high

A card shows the number of direct reports and at most 3 of them as a preview.

**Evidence** [organizational_chart.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L16-L16) `<module>`; [organizational_chart.py L274–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L274-L278) `<module>`

---

<a id="h-hr-rpt-037"></a>

### H-HR-RPT-037 · Organizational chart: person search

`report` · trigger `api:search_employees` · applies to Employee · confidence high

Search text is cut to 140 characters and matched within the name or ID of Active employees of the company; at most 20 results are returned, sorted by name, or in tree order (`lft`) when nothing is typed.

**Evidence** [organizational_chart.py L17–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L17-L18) `<module>`; [organizational_chart.py L205–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L205-L214) `search_employees`

---

<a id="h-hr-rpt-038"></a>

### H-HR-RPT-038 · Organizational chart: limit on opening everyone

`validation` · trigger `api:get_all_nodes` · applies to Employee · confidence high

Opening the whole chart at once is refused when the company has more than 1000 Active employees.

**Refused when**

- The company has more than 1000 active employees.

**Evidence** [organizational_chart.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L20-L20) `<module>`; [organizational_chart.py L144–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L144-L151) `get_all_nodes`

---

<a id="h-hr-rpt-039"></a>

### H-HR-RPT-039 · Organizational chart: leave look ahead

`report` · trigger `called-by:page methods` · applies to Leave Application · confidence high

Leave status considers approved, submitted leave applications that have not ended and start no later than 60 days from today.

**Evidence** [organizational_chart.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L22-L22) `<module>`; [organizational_chart.py L345–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L345-L357) `get_leave_status`

---

<a id="h-hr-rpt-040"></a>

### H-HR-RPT-040 · Organizational chart: new joiners and celebrations

`report` · trigger `called-by:page methods` · applies to Employee · confidence high

In the directory a person whose `date_of_joining` is later than 30 days before today is a new joiner. A birthday or work anniversary today is flagged only when the matching HR Settings reminder switch (`send_birthday_reminders`, `send_work_anniversary_reminders`) is on and the original year is before this year.

**Settings**

- HR Settings `send_birthday_reminders` and `send_work_anniversary_reminders`.

**Evidence** [organizational_chart.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L24-L24) `<module>`; [organizational_chart.py L166–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L166-L183) `get_directory`; [organizational_chart.py L186–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L186-L199) `<module>`

---

<a id="h-hr-rpt-041"></a>

### H-HR-RPT-041 · Organizational chart: node data

`report` · trigger `called-by:page methods` · applies to Employee · confidence high

Chart nodes read only name, employee name, image, `reports_to`, designation, department name, branch and company email of Active employees of the company, sorted by employee name unless another order is asked, with no row limit.

**Evidence** [organizational_chart.py L27–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L27-L36) `<module>`; [organizational_chart.py L240–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L240-L246) `get_employees`

---

<a id="h-hr-rpt-042"></a>

### H-HR-RPT-042 · Monthly Attendance Sheet: status codes

`report` · trigger `report:Monthly Attendance Sheet` · applies to Attendance · confidence high

Statuses are shown as Present P, Absent A, half day with other half absent HD/A, half day with other half present HD/P, Work From Home WFH, On Leave L, Holiday H and Weekly Off WO. The legend lists these codes, and a day with no recognised status stays blank.

**Evidence** [monthly_attendance_sheet.py L26–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L26-L35) `<module>`; [monthly_attendance_sheet.py L96–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L96-L103) `<module>`; [monthly_attendance_sheet.py L654–655](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L654-L655) `<module>`

---

<a id="h-hr-rpt-043"></a>

### H-HR-RPT-043 · Monthly Attendance Sheet: day column labels

`report` · trigger `report:Monthly Attendance Sheet` · applies to Attendance · confidence high

Each date of the period has a column labelled with the day of month and the three letter weekday (Mon to Sun).

**Evidence** [monthly_attendance_sheet.py L37–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L37-L37) `<module>`; [monthly_attendance_sheet.py L201–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L201-L209) `get_columns_for_days`

---

<a id="h-hr-rpt-044"></a>

### H-HR-RPT-044 · Employees by Age chart data

`report` · trigger `api:hrms.hr.dashboard_chart_source.employees_by_age.employees_by_age.get_data` · applies to Employee · confidence high

The "Employees by Age" dashboard chart reads the date of birth (`date_of_birth`) of every Employee of the chosen company whose status is Active, using a list query that applies the user's record permissions. The result is returned as one dataset labelled Employees, with one label and one head count per age bracket. The filters arrive as JSON text and are parsed before use. The response is cached by the framework's chart cache wrapper.

**Conditions**

- The chart is requested by the dashboard with a `company` filter, which the browser defaults to the user's default company.

**Edge cases**

- No filter text means the parsed filters are absent and the read of the company fails; the server does not supply a default.

**Evidence** [employees_by_age.py L13–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.py#L13-L44) `get_data`; [employees_by_age.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.js#L1-L11) `<module>`

---

<a id="h-hr-rpt-045"></a>

### H-HR-RPT-045 · Age of each employee

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

For each birth date read for the chart, the age is the number of completed years between that date and the current date. Employees with no date of birth are left out entirely, so they appear in no bracket.

**Formula**

age = completed years of (today - birth date)

**Evidence** [employees_by_age.py L58–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.py#L58-L66) `get_age_list`

---

<a id="h-hr-rpt-046"></a>

### H-HR-RPT-046 · Age brackets and counting

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

The brackets are five-year spans starting at 15 and stepping by 5 while the start is below 80 (each span runs from its start to start plus 4, both ends included), followed by an open bracket of 80 and above. An age is counted in a span when it lies within both ends, and in the open bracket when it is 80 or more. Span labels show both ends; the open label shows 80 followed by a plus sign.

**Edge cases**

- Ages below 15 fall in no bracket and are silently not counted.

**Evidence** [employees_by_age.py L47–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.py#L47-L55) `get_ranges`; [employees_by_age.py L69–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.py#L69-L87) `get_employees_by_age`

---

<a id="h-hr-rpt-047"></a>

### H-HR-RPT-047 · Hiring versus attrition chart

`report` · trigger `api:hrms.hr.dashboard_chart_source.hiring_vs_attrition_count.hiring_vs_attrition_count.get_data` · applies to Employee · confidence high

The "Hiring vs Attrition Count" chart shows, per period, how many employees joined (`date_of_joining`) and how many were relieved (`relieving_date`) in the chosen company. The start is `from_date` from the filters and the end is `to_date`, which becomes today when empty. A series is computed only when the current user is permitted to see the underlying Employee field; otherwise that series receives no records. Period labels are taken from the hiring result and formatted by the chosen `time_interval`.

**Conditions**

- The browser requires `from_date` and `time_interval` (Monthly, Quarterly or Yearly, default Monthly) and defaults company, start and end from the user's defaults.

**Edge cases**

- When the user may not see a date field its series is an empty-data series of the same periods.

**Evidence** [hiring_vs_attrition_count.py L13–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L13-L58) `get_data`; [hiring_vs_attrition_count.js L1–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.js#L1-L36) `<module>`

---

<a id="h-hr-rpt-048"></a>

### H-HR-RPT-048 · Record query for hiring and attrition

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

For one date field the chart reads employees of the company whose date lies from `from_date` to `to_date`, both inclusive, grouped by that date and ordered ascending, with the number of employees per date. The query applies the user's record permissions and does not replace empty values with a default when comparing, so employees without the date are not matched. No status filter is applied, so employees who have since left are included in the hiring series.

**Evidence** [hiring_vs_attrition_count.py L61–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L61-L78) `get_records`

---

<a id="h-hr-rpt-049"></a>

### H-HR-RPT-049 · Bucketing hiring and attrition into periods

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

The per-date counts are accumulated into period-ending dates. Periods start with the period containing the start date and are added until the end date is reached; each period receives every not-yet-used record dated on or before its ending date. For the count chart type the value of a period is the accumulated number of records.

**Evidence** [dashboard_chart.py L306–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/dashboard_chart/dashboard_chart.py#L306-L322) `get_result`; [dateutils.py L95–119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L95-L119) `get_dates_from_timegrain`; [hiring_vs_attrition_count.py L49–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L49-L57) `get_data`

---

<a id="h-hr-rpt-050"></a>

### H-HR-RPT-050 · Period labels

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

A period is labelled from its ending date according to the interval: Monthly as short month name and year, Quarterly as quarter number (month minus 1, integer divided by 3, plus 1) and year, Yearly as the year, and Daily or Weekly as day, month and two digit year.

**Evidence** [dateutils.py L137–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L137-L147) `get_period`; [hiring_vs_attrition_count.py L53–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L53-L53) `get_data`

---

<a id="h-hr-rpt-051"></a>

### H-HR-RPT-051 · Profile request and whom it is for

`permission` · trigger `api:hrms.hr.page.employee_profile.employee_profile.get_profile;client` · applies to Employee · confidence high

Opening an employee profile takes an employee id; when none is given, the Active Employee linked to the session user is used. The request is refused when no id can be determined or when the id matches no Employee record. A user with read permission on that Employee record gets the private part, even after the person has left; any other user must pass the public access check of rule [H-HR-RPT-052](/kb/rules/h-hr-rpt-1/#h-hr-rpt-052).

**Refused when**

- No employee id was given and the user has no Active employee record.
- The requested employee does not exist.

**Evidence** [employee_profile.py L90–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L90-L103) `get_profile`; [employee_profile.py L133–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L133-L135) `get_person`; [employee_profile.py L508–509](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L508-L509) `get_user_employee`

**Tests cited** `TestEmployeeProfile.test_colleague_sees_the_public_part_only`, `TestEmployeeProfile.test_other_company_is_refused`

---

<a id="h-hr-rpt-052"></a>

### H-HR-RPT-052 · Who may see a public profile

`permission` · trigger `called-by:get_profile` · applies to Employee · confidence high

A user without read permission on the Employee record may see the public profile only when the user is a System User, the user is permitted to open the page `employee-profile`, the person's status is Active and the person's company is one of the companies allowed for the organizational chart (rule [H-HR-RPT-092](/kb/rules/h-hr-rpt-1/#h-hr-rpt-092)). Portal users are refused even though a page with no roles is otherwise open to them.

**Refused when**

- The user is not a System User or may not open the profile page.
- The person is not Active or belongs to a company the user may not see.

**Evidence** [employee_profile.py L165–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L165-L173) `check_access`; [employee_profile.py L39–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L39-L39) `<module>`

---

<a id="h-hr-rpt-053"></a>

### H-HR-RPT-053 · Edit and review flags returned with a profile

`permission` · trigger `called-by:get_profile` · applies to Employee, Bank Details Change Request, Asset Request, Asset Movement · confidence high

The profile marks `is_self` when the person's `user_id` is non-empty and equals the session user. `can_manage` is true only when the user has the private part and write permission on the Employee. Only the person may edit the public part (`can_edit`); details may be edited by the person or a manager of the record (`can_edit_details`); `can_open_record` equals private access. For a private viewer who is not the person, review rights on each request type follow the submit permission on that type, and asset assignment follows create permission on Asset Movement; for the person themselves all of these are false.

**Conditions**

- Choice lists (`options`, rule [H-HR-RPT-054](/kb/rules/h-hr-rpt-1/#h-hr-rpt-054)) are attached only when the viewer is the person or can manage the record.

**Evidence** [employee_profile.py L105–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L105-L130) `get_profile`; [employee_profile.py L82–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L82-L82) `<module>`

**Tests cited** `TestEmployeeProfile.test_self_sees_and_edits_their_own`

---

<a id="h-hr-rpt-054"></a>

### H-HR-RPT-054 · Choice lists for editable fields

`report` · trigger `called-by:get_profile` · applies to Employee, Department, Asset Category, Employee Document Type, Gender · confidence high

The profile's choice lists give the non-empty options of `blood_group` and `marital_status` from the Employee definition, all Gender names, all Asset Category names and all Employee Document Type records with `has_number` and `has_expiry`, each name list ordered by name. A manager of the record also gets up to 500 names each for branch, employment type, grade and default shift, and up to 500 non-group departments of the person's company ordered by department name.

**Evidence** [employee_profile.py L138–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L138-L162) `get_options`; [employee_profile.py L84–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L84-L84) `<module>`

---

<a id="h-hr-rpt-055"></a>

### H-HR-RPT-055 · Public card of a person

`report` · trigger `called-by:get_profile;called-by:save_details` · applies to Employee · confidence high

The card carries id, name, image, designation, department, branch, company and company email. The manager block (id, name, image) is filled only when `reports_to` points to an Active employee. `reports` is the number of Active employees reporting to the person. `tenure` follows rule [H-HR-RPT-057](/kb/rules/h-hr-rpt-1/#h-hr-rpt-057) and `leave` follows rule [H-HR-RPT-107](/kb/rules/h-hr-rpt-1/#h-hr-rpt-107).

**Evidence** [employee_profile.py L176–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L176-L204) `get_card`; [employee_profile.py L47–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L47-L61) `<module>`

---

<a id="h-hr-rpt-056"></a>

### H-HR-RPT-056 · Birthday shown on the card

`permission` · trigger `called-by:get_card` · applies to Employee · confidence high

The card shows only the month and day of the birth date, never the year. It is shown to a private viewer, or to anyone when HR Settings `send_birthday_reminders` is on; otherwise it is empty. A person with no date of birth has no birthday.

**Settings**

- HR Settings `send_birthday_reminders` makes the day and month visible to public viewers.

**Evidence** [employee_profile.py L199–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L199-L202) `get_card`; [employee_profile.py L217–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L217-L221) `get_birthday`

---

<a id="h-hr-rpt-057"></a>

### H-HR-RPT-057 · Tenure

`calculation` · trigger `called-by:get_card` · applies to Employee · confidence high

Tenure is empty when there is no joining date or it is in the future. Otherwise the month count is the framework's month difference between today and the joining date, minus 1. When that count is 12 or more the result is whole years (integer division by 12); below that it is months (not below 0) together with the number of days since joining.

**Formula**

months = month_diff(today, date_of_joining) - 1; years = months // 12 if months &gt;= 12

**Evidence** [employee_profile.py L207–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L207-L214) `get_tenure`

---

<a id="h-hr-rpt-058"></a>

### H-HR-RPT-058 · Reading profile sections

`report` · trigger `called-by:get_profile;called-by:save_sections` · applies to Employee · confidence high

The public sections are the child rows of the Employee field `profile_sections`, returned in row order with type, title and parsed content. A Tags section is split into lines, trimmed, with empty lines dropped. Photos and Links sections are decoded from JSON; text that cannot be decoded, or decodes to something that is not a list, yields an empty list. Every other type returns its text, empty text when missing.

**Evidence** [employee_profile.py L224–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L224-L233) `get_sections`; [employee_profile.py L236–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L236-L245) `parse_content`

---

<a id="h-hr-rpt-059"></a>

### H-HR-RPT-059 · Private part of a profile

`report` · trigger `called-by:get_profile;called-by:request_bank_details_change;called-by:review_request` · applies to Employee · confidence high

The private part is built from the Employee record after removing fields the user may not read at field level. It returns personal fields (birth date, gender, blood group, marital status), contact fields, emergency contact fields, employment fields with department and branch, the holiday list currently resolved for the employee, masked bank details, the open and recently decided bank requests, held assets, asset requests and documents. Only the account number and IBAN are masked here.

**Conditions**

- The holiday list lookup does not raise when none is assigned; the value is then empty.

**Evidence** [employee_profile.py L248–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L248-L272) `get_private`; [employee_profile.py L62–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L62-L72) `<module>`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`

---

<a id="h-hr-rpt-060"></a>

### H-HR-RPT-060 · Bank field set

`data-model` · trigger `called-by:get_private` · applies to Employee · confidence high

The bank fields shown are bank name, account number and IBAN, plus `ifsc_code` when the Employee definition has that field, which the India regional setup adds.

**Evidence** [employee_profile.py L343–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L343-L345) `get_bank_fields`; [employee_profile.py L72–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L72-L72) `<module>`

---

<a id="h-hr-rpt-061"></a>

### H-HR-RPT-061 · Masking of bank numbers

`report` · trigger `called-by:get_private;called-by:prepare_bank_request` · applies to Employee, Bank Details Change Request · confidence high

A masked account number or IBAN consists of four bullet characters followed by the last 4 characters of the number. A missing number stays empty.

**Evidence** [employee_profile.py L504–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L504-L505) `mask`

---

<a id="h-hr-rpt-062"></a>

### H-HR-RPT-062 · Asset requests listed on a profile

`report` · trigger `called-by:get_private` · applies to Asset Request, Asset Movement · confidence high

The list holds, in this order: all draft requests of the employee (newest first); among the 20 newest submitted Approved requests, those whose Asset Movement referencing the request is not yet submitted, each carrying the draft movement's name when one exists; and recently rejected requests (rule [H-HR-RPT-063](/kb/rules/h-hr-rpt-1/#h-hr-rpt-063)). Cancelled movements are ignored. An approved request with a submitted movement is dropped.

**Evidence** [employee_profile.py L275–324](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L275-L324) `get_asset_requests`

**Tests cited** `TestEmployeeProfile.test_approved_asset_request_waits_for_its_movement`

---

<a id="h-hr-rpt-063"></a>

### H-HR-RPT-063 · Recently rejected requests

`report` · trigger `called-by:get_asset_requests` · applies to Asset Request · confidence high

Rejected requests shown are submitted requests of the employee with status Rejected whose last modification is not older than 30 days, newest modification first, at most 20.

**Evidence** [employee_profile.py L327–340](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L327-L340) `get_rejected`; [employee_profile.py L87–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L87-L87) `<module>`

**Tests cited** `TestEmployeeProfile.test_rejected_requests_show_with_the_reason`

---

<a id="h-hr-rpt-064"></a>

### H-HR-RPT-064 · Open and decided bank requests

`report` · trigger `called-by:get_private` · applies to Bank Details Change Request · confidence high

The open request is a draft Bank Details Change Request of the employee. The decided request is returned only when no draft exists: it is the single most recently modified submitted request modified within the last 30 days, with the full name of the last modifier as `decided_by`. Submitted requests are not filtered by status, so both approved and rejected ones qualify.

**Evidence** [employee_profile.py L364–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L364-L371) `get_open_bank_request`; [employee_profile.py L374–396](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L374-L396) `get_decided_bank_request`; [employee_profile.py L87–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L87-L87) `<module>`

---

<a id="h-hr-rpt-065"></a>

### H-HR-RPT-065 · Preparing a bank request for display

`report` · trigger `called-by:get_open_bank_request;called-by:get_decided_bank_request` · applies to Bank Details Change Request, File · confidence high

Before a request is returned, its account number and IBAN are masked, the file name of its proof is looked up among files attached to that request, and the name of the last modifier is removed from the record.

**Evidence** [employee_profile.py L399–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L399-L412) `prepare_bank_request`

---

<a id="h-hr-rpt-066"></a>

### H-HR-RPT-066 · Revealing a whole account number

`permission` · trigger `api:hrms.hr.page.employee_profile.employee_profile.get_bank_number;client` · applies to Employee, Bank Details Change Request, Access Log · confidence high

The whole account number and IBAN are returned either from a named change request or from the Employee record. For a request, read permission on it is required and it must belong to the given employee; for the record, read permission on that Employee is required. Field level read permissions are applied before reading, and every successful look writes an Access Log entry naming the document and the method `get_bank_number`.

**Refused when**

- The named request belongs to a different employee (the read permission check itself refuses a user who may not read the request).
- The user may not read the Employee record.

**Evidence** [employee_profile.py L415–435](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L415-L435) `get_bank_number`

**Tests cited** `TestEmployeeProfile.test_whole_bank_number_for_the_employee_and_hr_only`

---

<a id="h-hr-rpt-067"></a>

### H-HR-RPT-067 · Assets held by an employee

`report` · trigger `called-by:get_private` · applies to Asset, Asset Movement · confidence high

Held assets are up to 50 submitted Assets whose `custodian` is the employee. For each, `since` is the latest transaction date of a submitted Asset Movement that lists the asset with this employee as receiver. The list is sorted by that date, latest first, with assets that have no such movement last. With no asset the list is empty.

**Evidence** [employee_profile.py L438–465](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L438-L465) `get_assets`

---

<a id="h-hr-rpt-068"></a>

### H-HR-RPT-068 · Documents of an employee

`report` · trigger `called-by:get_private` · applies to Employee, Employee Document Type · confidence high

The documents are the rows of the Employee field `documents` in row order, followed by one row with status Missing for every Employee Document Type marked `is_required` that the employee has no row for. Every row is annotated with the type's `has_number` and `has_expiry`.

**Evidence** [employee_profile.py L468–501](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L468-L501) `get_documents`

---

<a id="h-hr-rpt-069"></a>

### H-HR-RPT-069 · Acting only on your own record

`permission` · trigger `called-by:save_sections;called-by:request_bank_details_change;called-by:request_asset;called-by:withdraw_request;called-by:remove_document` · applies to Employee · confidence high

Personal actions resolve the employee from the session user among Active employees and are refused when there is none. An employee id passed by the client is not accepted for these actions.

**Refused when**

- The user has no Active employee record.

**Evidence** [employee_profile.py L512–517](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L512-L517) `get_own_employee`; [employee_profile.py L508–509](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L508-L509) `get_user_employee`

---

<a id="h-hr-rpt-070"></a>

### H-HR-RPT-070 · Who may change another person's details

`permission` · trigger `called-by:save_details;called-by:upload_document` · applies to Employee · confidence high

Changing an employee's details or uploading a document requires either write permission on that Employee record or that the record is the user's own. The check also reports whether the user has write permission, which later decides the editable fields and whether the save respects permissions.

**Refused when**

- No employee id could be determined.
- The user lacks write permission and the record is not the user's own.

**Evidence** [employee_profile.py L520–527](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L520-L527) `can_manage_employee`

**Tests cited** `TestEmployeeProfile.test_colleague_cannot_edit_another_employee`

---

<a id="h-hr-rpt-071"></a>

### H-HR-RPT-071 · Which fields may be saved

`validation` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_details;client` · applies to Employee · confidence high

Saving details takes a set of field values and an optional employee id (default: the user's own). The person may send only personal fields (`date_of_birth`, `gender`, `blood_group`, `marital_status`), contact fields and emergency fields; a user with write permission may also send department, branch, `date_of_joining`, `employment_type`, grade, `default_shift`, `notice_number_of_days`, the bank fields and `ifsc_code`. Any other field name refuses the whole request.

**Refused when**

- The submitted values are not a set of fields.
- A field outside the editable list for this user is included.
- A listed field does not exist on the Employee definition.

**Evidence** [employee_profile.py L530–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L530-L550) `save_details`; [employee_profile.py L62–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L62-L81) `<module>`

**Tests cited** `TestEmployeeProfile.test_personal_details_take_only_the_listed_fields`

---

<a id="h-hr-rpt-072"></a>

### H-HR-RPT-072 · Applying and saving detail changes

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_details` · applies to Employee · confidence high

Fields that are masked, or whose permission level the user may not read, are skipped silently; the others are cleaned (rule [H-HR-RPT-073](/kb/rules/h-hr-rpt-1/#h-hr-rpt-073)) and set. A non-empty `bank_ac_no` also sets `salary_mode` to Bank. A user with write permission saves normally; the person without it saves with permission checks bypassed. The response holds the refreshed private part and card.

**Porting notes**

- The bypass relies on the field list and on change tracking of Employee so that HR can see each edit.

**Evidence** [employee_profile.py L543–564](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L543-L564) `save_details`

**Tests cited** `TestEmployeeProfile.test_hr_edits_the_private_part`

---

<a id="h-hr-rpt-073"></a>

### H-HR-RPT-073 · Cleaning a detail value

`validation` · trigger `called-by:save_details` · applies to Employee · confidence high

A value is turned into text, trimmed and cut to 5000 characters; an empty result is stored as empty, or 0 for an Int field. A Select value must be one of the field's options and a Link value must name an existing record. A department must belong to the employee's company. An Int value must be digits only and is stored as a whole number.

**Refused when**

- A Select value is not one of the options.
- A Link value names no record.
- The department belongs to another company.
- An Int value is not a whole number.

**Edge cases**

- A falsy input such as the number 0 is treated as empty text before the check.

**Evidence** [employee_profile.py L567–576](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L567-L576) `clean_value`; [employee_profile.py L583–586](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L583-L586) `clean_value`; [employee_profile.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L43) `<module>`

---

<a id="h-hr-rpt-074"></a>

### H-HR-RPT-074 · Email, phone, date and birth date cleaning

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

<a id="h-hr-rpt-075"></a>

### H-HR-RPT-075 · Replacing your profile sections

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_sections;client` · applies to Employee · confidence high

A user replaces all of their own `profile_sections` with a submitted list. At most 20 sections are allowed; only the first one more than the maximum are processed, to detect the excess. Each is cleaned (rule [H-HR-RPT-076](/kb/rules/h-hr-rpt-1/#h-hr-rpt-076)) and the Employee is saved with permission checks bypassed. The saved sections are returned.

**Refused when**

- The submitted sections are not a list.
- More than 20 sections are submitted.

**Evidence** [employee_profile.py L595–612](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L595-L612) `save_sections`; [employee_profile.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L42-L42) `<module>`

**Tests cited** `TestEmployeeProfile.test_sections_take_only_own_files`

---

<a id="h-hr-rpt-076"></a>

### H-HR-RPT-076 · Cleaning one profile section

`validation` · trigger `called-by:save_sections` · applies to Employee · confidence high

A section must be an object whose type is Cover, Headline, Text, Tags, Photos or Links. The title is cut to 140 characters. Cover content is one image (rule [H-HR-RPT-078](/kb/rules/h-hr-rpt-1/#h-hr-rpt-078)); Headline and Text are cut to 5000 characters; Tags keep non-empty trimmed tags of at most 60 characters each, at most 30, stored one per line; Links keep at most 12 entries (rule [H-HR-RPT-077](/kb/rules/h-hr-rpt-1/#h-hr-rpt-077)) and Photos at most 12 images, both stored as JSON.

**Refused when**

- The section is not an object or has an unknown type.

**Evidence** [employee_profile.py L615–633](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L615-L633) `clean_section`; [employee_profile.py L40–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L40-L45) `<module>`

---

<a id="h-hr-rpt-077"></a>

### H-HR-RPT-077 · Cleaning a link

`validation` · trigger `called-by:clean_section` · applies to Employee · confidence high

A link address is trimmed and must use the http or https scheme. The title falls back to the address and is cut to 140 characters, the address is cut to 1000 characters and the note to 140.

**Refused when**

- The address does not start with http or https.

**Evidence** [employee_profile.py L636–644](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L636-L644) `clean_link`; [employee_profile.py L44–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L44-L44) `<module>`

---

<a id="h-hr-rpt-078"></a>

### H-HR-RPT-078 · Cleaning a photo and taking ownership of the upload

`validation` · trigger `called-by:clean_section` · applies to Employee, File · confidence high

An image address already attached to this Employee is accepted as is. Otherwise it must be the user's own unattached upload (rule [H-HR-RPT-079](/kb/rules/h-hr-rpt-1/#h-hr-rpt-079)), which is then attached to the Employee. The caption is cut to 140 characters.

**Evidence** [employee_profile.py L647–653](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L647-L653) `clean_photo`; [employee_profile.py L44–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L44-L44) `<module>`

---

<a id="h-hr-rpt-079"></a>

### H-HR-RPT-079 · Only your own unused uploads can be used

`permission` · trigger `called-by:clean_photo;called-by:request_bank_details_change;called-by:upload_document` · applies to File · confidence high

A file address is accepted only if it names a File that is not a folder, was created by the session user and is not yet attached to any document type.

**Refused when**

- No such unattached file of the user exists.

**Evidence** [employee_profile.py L656–671](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L656-L671) `get_own_upload`

---

<a id="h-hr-rpt-080"></a>

### H-HR-RPT-080 · Attaching a used upload

`state` · trigger `called-by:clean_photo;called-by:request_bank_details_change;called-by:upload_document` · applies to File · confidence high

An accepted upload is attached by writing the target document type, name and optional field name directly on the File record.

**Evidence** [employee_profile.py L674–679](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L674-L679) `attach_file`

---

<a id="h-hr-rpt-081"></a>

### H-HR-RPT-081 · Requesting a bank details change

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.request_bank_details_change;client` · applies to Bank Details Change Request · confidence high

An employee raises a new request for their own record, or changes their own open request when a name is given. Bank name, account number, IFSC code and IBAN are trimmed and cut to 140 characters. When changing an existing request, an empty account number or IBAN keeps the stored value, while empty bank name and IFSC code clear them; a new request takes all four as sent. The reason is cut to 5000 characters. A proof is required from an own upload for a new request or a changed proof, and is attached to the request's `proof` field after saving.

**Refused when**

- The values are not a set of fields.

**Evidence** [employee_profile.py L682–711](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L682-L711) `request_bank_details_change`; [employee_profile.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L44) `<module>`

**Tests cited** `TestEmployeeProfile.test_bank_change_is_requested_for_own_record`, `TestEmployeeProfile.test_open_requests_are_changed_until_hr_decides`

---

<a id="h-hr-rpt-082"></a>

### H-HR-RPT-082 · Requesting or returning an asset

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.request_asset;client` · applies to Asset Request · confidence high

An employee creates an Asset Request of type Issue or Return for themselves, or edits their own open request. A Return stores the named asset; an Issue stores no asset. Editing keeps the request type and asset. For an Issue, the asset category and `required_by` date are set from the values (empty when not sent); the reason is cut to 5000 characters and the request is saved.

**Refused when**

- The values are not a set of fields.
- A new request names neither Issue nor Return.

**Evidence** [employee_profile.py L714–743](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L714-L743) `request_asset`; [employee_profile.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L43) `<module>`

---

<a id="h-hr-rpt-083"></a>

### H-HR-RPT-083 · Withdrawing your own request

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.withdraw_request;client` · applies to Bank Details Change Request, Asset Request · confidence high

Only Bank Details Change Request and Asset Request can be withdrawn. The user's own open request is discarded as a draft, so the record remains and shows as cancelled.

**Refused when**

- Another document type is named.

**Evidence** [employee_profile.py L746–754](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L746-L754) `withdraw_request`; [employee_profile.py L82–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L82-L82) `<module>`

**Tests cited** `TestEmployeeProfile.test_withdraw_cancels_only_own_requests`

---

<a id="h-hr-rpt-084"></a>

### H-HR-RPT-084 · Only your own open requests can change

`permission` · trigger `called-by:request_bank_details_change;called-by:request_asset;called-by:withdraw_request` · applies to Bank Details Change Request, Asset Request · confidence high

The request is changeable only when its employee is the user's employee, it is still a draft and its status is Open.

**Refused when**

- The request belongs to someone else, is no longer a draft or is not Open.

**Evidence** [employee_profile.py L757–762](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L757-L762) `get_own_open_request`

---

<a id="h-hr-rpt-085"></a>

### H-HR-RPT-085 · Approving or rejecting a request

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.review_request;client` · applies to Bank Details Change Request, Asset Request · confidence high

A reviewer with submit permission on an open draft bank or asset request sets its status to Approved or Rejected and submits it; nobody may review their own request. A rejection stores the reason, cut to 5000 characters, in `rejection_reason` and requires it to be non-empty. Effects of approval on the employee's account are performed by the request document's own submission logic. The requester's private part is returned.

**Refused when**

- The type is not reviewable or the status is not Approved or Rejected.
- The request is not a draft in status Open.
- The reviewer is the requester.
- A rejection has no reason.

**Evidence** [employee_profile.py L765–784](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L765-L784) `review_request`; [employee_profile.py L82–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L82-L82) `<module>`; [employee_profile.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L43) `<module>`

**Tests cited** `TestEmployeeProfile.test_hr_reviews_requests_but_not_their_own`

---

<a id="h-hr-rpt-086"></a>

### H-HR-RPT-086 · Uploading an employee document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.upload_document;client` · applies to Employee, Employee Document Type · confidence high

A document is uploaded for the user or, with write permission, for another employee. The row for the document type is reused or added. The file must be the uploader's own unused upload. The number is stored (cut to 140 characters) only when the type has numbers, the expiry date only when the type expires; remarks are cleared. The status is Verified with today as `verified_on` when a user with write permission uploads for someone else, otherwise Submitted.

**Edge cases**

- A Submitted row keeps any earlier verification date. A user without write permission saves with permission checks bypassed.

**Evidence** [employee_profile.py L787–821](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L787-L821) `upload_document`; [employee_profile.py L44–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L44-L44) `<module>`

**Tests cited** `TestEmployeeProfile.test_document_upload_waits_for_hr`

---

<a id="h-hr-rpt-087"></a>

### H-HR-RPT-087 · Verifying or rejecting a document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.review_document;client` · applies to Employee · confidence high

A user with write permission on the Employee marks an uploaded document Verified or Rejected, never their own. Verification stamps `verified_on` with today. Remarks are trimmed, cut to 5000 characters, and replace any previous remarks.

**Refused when**

- The status is neither Verified nor Rejected.
- The user is reviewing their own document.
- No row with an attachment exists for that type.

**Edge cases**

- Rejecting a previously verified document leaves its verification date in place.

**Evidence** [employee_profile.py L824–843](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L824-L843) `review_document`; [employee_profile.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L43) `<module>`

**Tests cited** `TestEmployeeProfile.test_hr_checks_and_asks_for_documents`

---

<a id="h-hr-rpt-088"></a>

### H-HR-RPT-088 · Asking an employee for a document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.request_document;client` · applies to Employee, Employee Document Type · confidence high

A user with write permission on the Employee sets the row for a document type (adding it if needed) to Pending, with an optional due date, and clears remarks. Any attachment and verification date already on the row are left unchanged.

**Evidence** [employee_profile.py L846–857](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L846-L857) `request_document`

---

<a id="h-hr-rpt-089"></a>

### H-HR-RPT-089 · Removing a document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.remove_document;client` · applies to Employee · confidence high

For another employee, a user with write permission deletes the row. For their own record the person may act only while the row is Submitted or Rejected and has never been verified: a row with a due date goes back to Pending with attachment, number, expiry and remarks cleared; a row without one is deleted. The person's change is saved with permission checks bypassed.

**Refused when**

- No row of that type is on the record.
- The person tries to remove a document that is not Submitted or Rejected, or that HR has verified before.

**Evidence** [employee_profile.py L860–899](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L860-L899) `remove_document`

**Tests cited** `TestEmployeeProfile.test_own_upload_is_removed_until_hr_verifies_it`

---

<a id="h-hr-rpt-090"></a>

### H-HR-RPT-090 · Finding a document row

`data-model` · trigger `called-by:upload_document;called-by:review_document;called-by:remove_document` · applies to Employee · confidence high

The row for a document type is the first row of the employee's documents with that type, or none.

**Evidence** [employee_profile.py L902–903](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L902-L903) `get_document_row`

---

<a id="h-hr-rpt-091"></a>

### H-HR-RPT-091 · Access to the organizational chart

`permission` · trigger `called-by:get_children;called-by:get_all_nodes;called-by:get_directory;called-by:search_employees;called-by:get_path` · applies to Employee, Company · confidence high

Every chart request names a company. The user must be a System User, must be permitted to open the page `organizational-chart`, and the company must be among the allowed companies (rule [H-HR-RPT-092](/kb/rules/h-hr-rpt-1/#h-hr-rpt-092)).

**Refused when**

- The user is not a System User.
- The user may not open the page.
- The company is not allowed for this user.

**Evidence** [organizational_chart.py L39–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L39-L56) `check_access`; [organizational_chart.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L15-L15) `<module>`

**Tests cited** `TestOrganizationalChart.test_chart_access`, `TestOrganizationalChart.test_portal_user_has_no_access`

---

<a id="h-hr-rpt-092"></a>

### H-HR-RPT-092 · Companies a user may see in the chart

`permission` · trigger `called-by:check_access;called-by:get_chart_context` · applies to Company, HR Settings · confidence high

The candidate companies are those the user may list, ordered by name. A user who can read all employees (rule [H-HR-RPT-093](/kb/rules/h-hr-rpt-1/#h-hr-rpt-093)) gets all of them. Otherwise, if HR Settings `show_org_chart_to_all_employees` is off, none. If it is on, only the company of the user's Active employee record, provided it is also a candidate.

**Settings**

- HR Settings `show_org_chart_to_all_employees` opens the user's own company chart to ordinary employees.

**Evidence** [organizational_chart.py L59–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L59-L71) `get_allowed_companies`; [organizational_chart.py L98–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L98-L99) `is_shown_to_all_employees`

**Tests cited** `TestOrganizationalChart.test_chart_hidden_from_employees`, `TestOrganizationalChart.test_employee_sees_whole_company`

---

<a id="h-hr-rpt-093"></a>

### H-HR-RPT-093 · Test for reading every employee

`permission` · trigger `called-by:get_allowed_companies` · applies to Employee · confidence high

A user counts as able to read all employees when there is at least one candidate company, the user has read permission on Employee and has no user permission restricting Employee records. If the framework adds no record condition for Employee this suffices; otherwise the number of Active employees of the candidate companies the user can see must equal the total number of Active employees there.

**Evidence** [organizational_chart.py L74–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L74-L95) `can_read_all_employees`

---

<a id="h-hr-rpt-094"></a>

### H-HR-RPT-094 · Opening context of the chart

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_chart_context;client` · applies to Employee, Company · confidence high

The opening context lists allowed companies, the company to open and the user's Active employee. The company is that employee's company, else the user's default company; if it is not allowed, the first allowed company, or none. `hidden_from_employees` is true when no company is allowed and the chart is not shown to all employees.

**Evidence** [organizational_chart.py L102–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L102-L120) `get_chart_context`

**Tests cited** `TestOrganizationalChart.test_get_chart_context`

---

<a id="h-hr-rpt-095"></a>

### H-HR-RPT-095 · Children and roots of the chart

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_children;client` · applies to Employee · confidence high

With a parent, the chart returns the Active employees of the company who report to it. Without one, it returns every Active employee whose manager is not itself an Active employee of the same company (no manager, a manager elsewhere or inactive). If there is no such root, the result is empty.

**Evidence** [organizational_chart.py L123–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L123-L139) `get_children`

**Tests cited** `TestOrganizationalChart.test_get_children`, `TestOrganizationalChart.test_employee_with_manager_outside_chart_is_a_root`

---

<a id="h-hr-rpt-096"></a>

### H-HR-RPT-096 · Expanding the whole chart

`validation` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_all_nodes;client` · applies to Employee · confidence high

All cards of a company are returned at once only when it has at most 1000 Active employees.

**Refused when**

- The company has more than 1000 Active employees.

**Evidence** [organizational_chart.py L142–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L142-L153) `get_all_nodes`; [organizational_chart.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L20-L20) `<module>`

**Tests cited** `TestOrganizationalChart.test_expand_all_limit`

---

<a id="h-hr-rpt-097"></a>

### H-HR-RPT-097 · Company directory

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_directory;client` · applies to Employee · confidence high

The directory returns all Active employees of the company in tree order (`lft`), each with the card (rule [H-HR-RPT-105](/kb/rules/h-hr-rpt-1/#h-hr-rpt-105)), the manager id, a `new_joiner` flag and a celebration (rule [H-HR-RPT-098](/kb/rules/h-hr-rpt-1/#h-hr-rpt-098)). `new_joiner` is true when the joining date is later than today minus 30 days; the date itself is not sent. Email permission and leave status are computed for all of them at once.

**Settings**

- HR Settings `send_birthday_reminders` and `send_work_anniversary_reminders` enable the celebrations.

**Evidence** [organizational_chart.py L156–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L156-L183) `get_directory`; [organizational_chart.py L24–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L24-L36) `<module>`

**Tests cited** `TestOrganizationalChart.test_get_directory`

---

<a id="h-hr-rpt-098"></a>

### H-HR-RPT-098 · Celebration today

`calculation` · trigger `called-by:get_directory` · applies to Employee · confidence high

A birthday is reported when birthday reminders are on and today is the anniversary of birth; otherwise, when anniversary reminders are on and today is the anniversary of joining, the number of years (current year minus joining year) is reported; otherwise nothing. An anniversary means the same month and day in an earlier year, so a leap day date matches only on a leap day.

**Evidence** [organizational_chart.py L186–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L186-L192) `get_celebration`; [organizational_chart.py L195–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L195-L199) `is_anniversary`

**Tests cited** `TestOrganizationalChart.test_directory_celebrations`

---

<a id="h-hr-rpt-099"></a>

### H-HR-RPT-099 · Finding a person

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.search_employees;client` · applies to Employee · confidence high

The search text is cut to 140 characters. It returns at most 20 Active employees of the company whose name or id contains the text, ordered by name; with no text, the first 20 in tree order (`lft`).

**Evidence** [organizational_chart.py L202–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L202-L214) `search_employees`; [organizational_chart.py L17–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L17-L18) `<module>`

**Tests cited** `TestOrganizationalChart.test_search_employees`

---

<a id="h-hr-rpt-100"></a>

### H-HR-RPT-100 · Path from the top to a person

`calculation` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_path;client` · applies to Employee · confidence high

Starting at the employee, the chart follows `reports_to` while each step is an Active employee of the company, and returns the ids from the top down to the person. It stops when an id repeats, which guards against reporting loops.

**Evidence** [organizational_chart.py L217–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L217-L230) `get_path`

**Tests cited** `TestOrganizationalChart.test_get_path`

---

<a id="h-hr-rpt-101"></a>

### H-HR-RPT-101 · Shared employee read of the chart

`report` · trigger `called-by:get_children;called-by:get_nodes;called-by:get_path` · applies to Employee · confidence high

Chart reads select Active employees of the company with the added filters, only the directory fields by default, ordered by employee name by default and without a row limit. They do not apply record permissions, so access must be checked first.

**Evidence** [organizational_chart.py L233–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L233-L246) `get_employees`; [organizational_chart.py L27–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L27-L36) `<module>`

---

<a id="h-hr-rpt-102"></a>

### H-HR-RPT-102 · Building chart cards

`report` · trigger `called-by:get_children;called-by:get_all_nodes` · applies to Employee · confidence high

For a set of employees, each card adds the number of direct Active reports, a preview of the first 3 of them by name order, and a manager hover card (rule [H-HR-RPT-103](/kb/rules/h-hr-rpt-1/#h-hr-rpt-103)). Leave status is computed for the listed employees under this company and for visible managers under their own company, and email permission for both. An empty set returns nothing.

**Evidence** [organizational_chart.py L249–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L249-L282) `get_nodes`; [organizational_chart.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L16-L16) `<module>`

---

<a id="h-hr-rpt-103"></a>

### H-HR-RPT-103 · What a manager's hover card shows

`permission` · trigger `called-by:get_nodes` · applies to Employee · confidence high

A manager who is Active and in a company the user may see gets the full card plus company; any other manager shows only id, name, image and company. With no manager there is no card.

**Evidence** [organizational_chart.py L285–294](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L285-L294) `get_manager_card`; [organizational_chart.py L297–298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L297-L298) `is_visible`

**Tests cited** `TestOrganizationalChart.test_manager_in_unseen_company_shows_only_who`

---

<a id="h-hr-rpt-104"></a>

### H-HR-RPT-104 · Manager records

`report` · trigger `called-by:get_nodes` · applies to Employee · confidence high

Manager records are read by id without permission filtering, with directory fields, company and status, without a row limit.

**Evidence** [organizational_chart.py L324–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L324-L337) `get_managers`

---

<a id="h-hr-rpt-105"></a>

### H-HR-RPT-105 · Directory card fields

`report` · trigger `called-by:get_directory;called-by:get_nodes;called-by:get_manager_card` · applies to Employee · confidence high

A person card holds id, name, image, designation, department, branch, company email, leave status and whether the user may email the person.

**Evidence** [organizational_chart.py L309–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L309-L321) `get_person`

---

<a id="h-hr-rpt-106"></a>

### H-HR-RPT-106 · Who may be emailed from the chart

`permission` · trigger `called-by:get_directory;called-by:get_nodes` · applies to Employee · confidence high

If the user has no email permission on Employee, nobody can be emailed. Otherwise the set is those listed ids that the user's permitted list of Employee records returns.

**Evidence** [organizational_chart.py L301–306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L301-L306) `get_email_access`

---

<a id="h-hr-rpt-107"></a>

### H-HR-RPT-107 · Who is on leave today

`calculation` · trigger `called-by:get_directory;called-by:get_nodes;called-by:get_card` · applies to Leave Application · confidence high

Only submitted, Approved leave applications that end today or later and start no later than 60 days ahead are read, and only their dates and half day information. An employee has a leave status only when one of these covers today. If today's leave is a half day (the leave is a half day and either spans one date or its `half_day_date` is today), the status says half day with no return date.

**Evidence** [organizational_chart.py L340–369](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L340-L369) `get_leave_status`; [organizational_chart.py L379–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L379-L383) `get_leave_status`; [organizational_chart.py L397–398](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L397-L398) `get_leave_on`; [organizational_chart.py L401–402](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L401-L402) `is_half_day`; [organizational_chart.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L22-L22) `<module>`

**Tests cited** `TestOrganizationalChart.test_leave_status`

---

<a id="h-hr-rpt-108"></a>

### H-HR-RPT-108 · Date the person is back

`calculation` · trigger `called-by:get_leave_status` · applies to Leave Application, Holiday · confidence high

For a full day of leave, the return date starts at tomorrow and moves forward while the date is a holiday of the employee's holiday lists or is covered by another full day of approved leave. A half day does not count as full leave. If no such date is found within 60 days of today, the return date is empty.

**Conditions**

- Holidays, weekly offs included, are read from tomorrow to 60 days ahead for the holiday lists in effect for each employee on leave.

**Evidence** [organizational_chart.py L371–394](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L371-L394) `get_leave_status`; [organizational_chart.py L405–407](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L405-L407) `is_on_full_leave`; [organizational_chart.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L22-L22) `<module>`; [holiday_list.py L84–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L84-L117) `get_holidays_in_ranges_map`

---

<a id="h-hr-rpt-109"></a>

### H-HR-RPT-109 · Appraisal Overview run

`report` · trigger `report:Appraisal Overview` · applies to Appraisal · confidence high

The Appraisal Overview report returns one row per matching appraisal with employee, name, designation, cycle, appraisal, feedback count, average feedback score, goal score, self score, final score and department, plus a bar chart (rule [H-HR-RPT-111](/kb/rules/h-hr-rpt-1/#h-hr-rpt-111)).

**Conditions**

- The browser requires a company and defaults it to the user's company; the employee picker is limited to it.

**Evidence** [appraisal_overview.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L9-L15) `execute`; [appraisal_overview.py L18–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L18-L66) `get_columns`; [appraisal_overview.js L1–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.js#L1-L48) `<module>`

---

<a id="h-hr-rpt-110"></a>

### H-HR-RPT-110 · Appraisal selection and feedback counts

`report` · trigger `called-by:execute` · applies to Appraisal, Employee Performance Feedback · confidence high

Appraisals that are not cancelled (drafts and submitted) and that the user is permitted to see are filtered by `appraisal_cycle`, employee, department, designation and company when given, each by equality. They are ordered by cycle and then final score, highest first. Goal score is the appraisal's `total_score`. The feedback count of an appraisal is the number of submitted Employee Performance Feedback records for it, 0 when none.

**Evidence** [appraisal_overview.py L69–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L69-L124) `get_data`

**Tests cited** `TestAppraisalOverview.test_appraisal_filters`, `TestAppraisalOverview.test_feedback_counts`, `TestAppraisalOverview.test_report_shows_only_permitted_appraisals`

---

<a id="h-hr-rpt-111"></a>

### H-HR-RPT-111 · Appraisal chart

`report` · trigger `called-by:execute` · applies to Appraisal · confidence high

The chart shows goal, self, average feedback and final scores for the first 10 rows of the report, labelled by employee name. Because rows are ordered by cycle first, these are not necessarily the ten best scores overall.

**Evidence** [appraisal_overview.py L127–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L127-L155) `get_chart_data`; [appraisal_overview.py L104–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L104-L105) `get_data`

---

<a id="h-hr-rpt-112"></a>

### H-HR-RPT-112 · Employee Advance Summary without grouping

`report` · trigger `report:Employee Advance Summary` · applies to Employee Advance · confidence high

When no advance matches, a message says no record was found and only columns and an empty list are returned. Without `group_by`, each row's title is the advance name, the outstanding amount is paid minus the sum of claimed and returned amounts, a blank department is taken from the Employee record, and the employee cell reads id, colon and name when a name exists.

**Refused when**

- A message (not a refusal) reports that no record was found.

**Formula**

outstanding_amount = paid_amount - (claimed_amount + return_amount)

**Evidence** [employee_advance_summary.py L11–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L11-L21) `execute`; [employee_advance_summary.py L58–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L58-L65) `execute`; [employee_advance_summary.js L1–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.js#L1-L99) `<module>`

**Tests cited** `TestEmployeeAdvanceSummary.test_employee_advance_summary`

---

<a id="h-hr-rpt-113"></a>

### H-HR-RPT-113 · Employee Advance Summary columns

`report` · trigger `report:Employee Advance Summary` · applies to Employee Advance · confidence high

The columns are title (linking to the advance), employee, advance account, department, branch, company, posting date, advance, paid, claimed, returned and outstanding amounts, status and a hidden currency that formats the money columns.

**Evidence** [employee_advance_summary.py L137–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L137-L225) `get_columns`

---

<a id="h-hr-rpt-114"></a>

### H-HR-RPT-114 · Employee Advance Summary grouping and totals

`calculation` · trigger `report:Employee Advance Summary` · applies to Employee Advance · confidence high

With `group_by` (Employee, Department or Branch) each advance falls under the value of the field of that name, after the department fallback. Each group gets a bold header row with the sums of advance, paid, claimed, returned and outstanding amounts and the currency of its first advance, followed by its advances indented one level. The header label is id and name for an Employee group, otherwise the group value, or Not Set when empty. A final bold Total row adds the group sums and shows the first non-empty group currency; amounts of different currencies are added without conversion. The grouped result also tells the report screen not to add its own total row (the last returned value is 1).

**Conditions**

- `group_by` is set.

**Evidence** [employee_advance_summary.py L23–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L23-L56) `execute`; [employee_advance_summary.py L67–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L67-L134) `execute`

**Tests cited** `TestEmployeeAdvanceSummary.test_employee_advance_summary_grouped_by_employee`

---

<a id="h-hr-rpt-115"></a>

### H-HR-RPT-115 · Which advances are read

`report` · trigger `called-by:execute` · applies to Employee Advance, Employee · confidence high

Advances with docstatus below 2 that the user is permitted to see are read, joined to the Employee record for name, branch and department. Filters are employee, company, status, posting date from `from_date` and up to `to_date` (inclusive), lists of departments, branches and advance accounts. The department filter matches the advance department, or the employee department when the advance has none. Rows are ordered by department, branch or (by default) employee according to `group_by`, then posting date, latest first.

**Evidence** [employee_advance_summary.py L228–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L228-L302) `get_advances`

**Tests cited** `TestEmployeeAdvanceSummary.test_report_shows_only_permitted_advances`

---

<a id="h-hr-rpt-116"></a>

### H-HR-RPT-116 · Employee Analytics run

`validation` · trigger `report:Employee Analytics` · applies to Employee · confidence high

The report requires a company and then returns Active employees for the chosen `parameter` (Branch, Grade, Department, Designation or Employment Type) with a donut chart. Columns are employee, name, birth date, branch, department, designation, gender and company.

**Refused when**

- The company filter is empty.

**Evidence** [employee_analytics.py L10–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L10-L22) `execute`; [employee_analytics.py L25–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L25-L35) `get_columns`; [employee_analytics.js L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.js#L1-L24) `<module>`

---

<a id="h-hr-rpt-117"></a>

### H-HR-RPT-117 · Employees listed by Employee Analytics

`report` · trigger `called-by:execute` · applies to Employee · confidence high

The list holds the employees the user is permitted to see whose status is Active and whose parameter field (the parameter name in lower case with spaces replaced by underscores) is set, further limited by the other filters such as company.

**Evidence** [employee_analytics.py L38–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L38-L57) `get_employees`

---

<a id="h-hr-rpt-118"></a>

### H-HR-RPT-118 · Parameter values

`report` · trigger `called-by:execute` · applies to Branch, Employee Grade, Department, Designation, Employment Type · confidence high

The chart categories are all record names of the parameter's document type; Grade maps to Employee Grade. This read applies no permission or company filter.

**Evidence** [employee_analytics.py L60–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L60-L65) `get_parameters`

---

<a id="h-hr-rpt-119"></a>

### H-HR-RPT-119 · Employee Analytics chart

`calculation` · trigger `called-by:execute` · applies to Employee · confidence high

For each non-empty parameter value the chart counts permitted Active employees of the company having that value; only values with a non-zero count are labelled. A final slice labelled Not Set holds the number of permitted Active employees of the company minus the sum of the labelled counts, and is added even when it is 0.

**Formula**

Not Set slice = permitted active total - sum of labelled counts

**Evidence** [employee_analytics.py L68–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L68-L106) `get_chart_data`

**Tests cited** `TestEmployeeAnalytics.test_branches`, `TestEmployeeAnalytics.test_employee_grade`

---

<a id="h-hr-rpt-120"></a>

### H-HR-RPT-120 · Employee Birthday report

`report` · trigger `report:Employee Birthday` · applies to Employee · confidence high

The report requires a company and a month given as a three letter abbreviation, converted to its calendar month number. It lists Active employees of the company whose date of birth falls in that month and whom the user is permitted to see, with id, name, birth date, branch, department, designation, gender and company. No sort order is applied.

**Conditions**

- The browser defaults the month to the current month and the company to the user's company.

**Refused when**

- The company filter is empty.

**Evidence** [employee_birthday.py L10–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L10-L18) `execute`; [employee_birthday.py L21–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L21-L31) `get_columns`; [employee_birthday.py L34–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L34-L65) `get_employees`; [employee_birthday.py L68–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L68-L82) `get_filtered_month`; [employee_birthday.js L1–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.js#L1-L35) `<module>`

**Tests cited** `TestEmployeeBirthday.test_employee_birth_day_report`, `TestEmployeeBirthday.test_user_permissions_on_employees`

---
