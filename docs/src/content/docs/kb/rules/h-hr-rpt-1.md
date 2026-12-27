---
title: "H-HR-RPT: rules 001 to 165"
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

The Employees by Age chart offers one filter, `company`, preset to the user default company. It is a link to Company, and the chart "Employees by Age" takes its data from the server method `get_data` (rule [H-HR-RPT-072](/kb/rules/h-hr-rpt-1/#h-hr-rpt-072)).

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

`from_date`, `to_date` and `company` are required. Changing the company clears `employee`, limited to that company. `employee_status` may be blank, Active, Inactive, Suspended or Left and is Active by default. `consolidate_leave_types` is on by default and shown only while no employee is chosen. `department` is an optional filter.

**Evidence** [employee_leave_balance.js L1–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.js#L1-L98) `<module>`

---

<a id="h-hr-rpt-010"></a>

### H-HR-RPT-010 · Employee Leave Balance: period and employee preset on opening

`defaulting` · trigger `client` · applies to Leave Application · confidence high

On opening, the Employee Leave Balance report asks the server for the leave periods of the user default company with today as both `from_date` and `to_date` (`get_leave_period`). The server returns every Leave Period of that company that is active (`is_active` = 1) and whose `from_date` or `to_date` falls in the asked range, or which strictly contains it; the query has no ordering, and nothing is returned when none matches. The `from_date` and `to_date` of the first returned period overwrite the two date filters. If the user has user permissions on Employee, the current employee is then filled into the `employee` filter, unless one is already chosen.

**Refused when**

- The server refuses the period lookup when the user can read neither Leave Period nor Leave Application.
- The server refuses the period lookup when the user may not select the Company.

**Edge cases**

- The browser reads the first returned period without checking that one exists, so with no matching active period the date fields are not filled and the script errors.

**Evidence** [employee_leave_balance.js L1–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.js#L1-L98) `<module>`; [utils.py L329–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L352) `get_leave_period`

---

<a id="h-hr-rpt-011"></a>

### H-HR-RPT-011 · Employee Leave Balance Summary: filters

`report` · trigger `client` · applies to Leave Application · confidence high

`date` (today) and `company` (user default) are required. Changing the company clears `employee`, limited to the company. `department` is optional and `employee_status` (blank, Active, Inactive, Suspended, Left) is Active by default.

**Evidence** [employee_leave_balance_summary.js L1–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.js#L1-L60) `<module>`

---

<a id="h-hr-rpt-016"></a>

### H-HR-RPT-016 · Monthly Attendance Sheet: mandatory date filters follow the basis

`validation` · trigger `client` · applies to Attendance · confidence high

Choosing Month makes `month` and `year` mandatory and `start_date` and `end_date` optional; choosing Date Range does the reverse. The flags are set only when the basis is changed. After setting the flags the report refreshes.

**Evidence** [monthly_attendance_sheet.js L7–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L7-L30) `<module>`; [monthly_attendance_sheet.js L183–187](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L183-L187) `<module>`

---

<a id="h-hr-rpt-017"></a>

### H-HR-RPT-017 · Monthly Attendance Sheet: date range limit

`validation` · trigger `client` · applies to Attendance · confidence high

When `start_date` or `end_date` changes and both are filled, the whole days between them are counted; more than 90 is refused in the browser, otherwise the report refreshes. A difference of exactly 90 days passes, and an end before the start also passes this check. When either date is empty the check does nothing and the report is not refreshed by this handler. The server repeats the 90 day limit, and also refuses a missing date in Date Range mode and a start date later than the end date.

**Refused when**

- In Month mode the server refuses a missing month or year.
- In Date Range mode the server refuses a missing start or end date.
- In Date Range mode the server refuses a start date later than the end date.
- A range of more than 90 days is refused, by the browser and again by the server.

**Porting notes**

- This limit is a browser check in the report script.

**Evidence** [monthly_attendance_sheet.js L52–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L52-L65) `<module>`; [monthly_attendance_sheet.js L188–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L188-L204) `<module>`; [monthly_attendance_sheet.py L46–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L46-L55) `execute`

---

<a id="h-hr-rpt-021"></a>

### H-HR-RPT-021 · Recruitment Analytics: filters

`report` · trigger `client` · applies to Job Opening · confidence high

`company` (user default) and `on_date` (today) are both required.

**Evidence** [recruitment_analytics.js L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/recruitment_analytics/recruitment_analytics.js#L1-L24) `<module>`

---

<a id="h-hr-rpt-044"></a>

### H-HR-RPT-044 · Path from the top to a person

`calculation` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_path;client` · applies to Employee · confidence high

Starting at the employee, the chart follows `reports_to` while each step is an Active employee of the company, and returns the ids from the top down to the person. It stops when an id repeats, which guards against reporting loops. The chart access check runs first; if the starting employee is not an Active employee of the company the path is empty. The walk adds an employee only when found as Active in the company, and also stops on an empty manager or a manager not found. The collected list is reversed before it is returned.

**Refused when**

- The user is not a System User.
- The user may not open the organizational chart page.
- The company is not one the user may see.

**Evidence** [organizational_chart.py L217–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L217-L230) `get_path`; [organizational_chart.py L39–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L39-L56) `check_access`; [organizational_chart.py L218–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L218-L230) `get_path`

**Tests cited** `TestOrganizationalChart.test_get_path`

---

<a id="h-hr-rpt-045"></a>

### H-HR-RPT-045 · Age of each employee

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

For each birth date read for the chart, the age is the number of completed years between that date and the current date. Employees with no date of birth are left out entirely, so they appear in no bracket.

**Formula**

age = completed years of (today - birth date)

**Evidence** [employees_by_age.py L58–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.py#L58-L66) `get_age_list`

**Audit** round 3 (after the re-read): faithful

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

### H-HR-RPT-047 · Record query for hiring and attrition

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

For one date field the chart reads employees of the company whose date lies from `from_date` to `to_date`, both inclusive, grouped by that date and ordered ascending, with the number of employees per date. The query applies the user's record permissions and does not replace empty values with a default when comparing, so employees without the date are not matched. No status filter is applied, so employees who have since left are included in the hiring series.

**Evidence** [hiring_vs_attrition_count.py L61–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L61-L78) `get_records`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-048"></a>

### H-HR-RPT-048 · Bucketing hiring and attrition into periods

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

The per-date counts are accumulated into period-ending dates. Periods start with the period containing the start date and are added until the end date is reached; each period receives every not-yet-used record dated on or before its ending date. For the count chart type the value of a period is the accumulated number of records.

**Evidence** [dashboard_chart.py L306–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/dashboard_chart/dashboard_chart.py#L306-L322) `get_result`; [dateutils.py L95–119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L95-L119) `get_dates_from_timegrain`; [hiring_vs_attrition_count.py L49–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L49-L57) `get_data`

---

<a id="h-hr-rpt-049"></a>

### H-HR-RPT-049 · Period labels

`calculation` · trigger `called-by:get_data` · applies to Employee · confidence high

A period is labelled from its ending date according to the interval: Monthly as short month name and year, Quarterly as quarter number (month minus 1, integer divided by 3, plus 1) and year, Yearly as the year, and Daily or Weekly as day, month and two digit year.

**Evidence** [dateutils.py L137–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L137-L147) `get_period`; [hiring_vs_attrition_count.py L53–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L53-L53) `get_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-050"></a>

### H-HR-RPT-050 · Profile request and whom it is for

`permission` · trigger `api:hrms.hr.page.employee_profile.employee_profile.get_profile;client` · applies to Employee · confidence high

Opening an employee profile takes an employee id; when none is given, the Active Employee linked to the session user is used. The request is refused when no id can be determined or when the id matches no Employee record. A user with read permission on that Employee record gets the private part, even after the person has left; any other user must pass the public access check of rule [H-HR-RPT-236](/kb/rules/h-hr-rpt-2/#h-hr-rpt-236).

**Refused when**

- No employee id was given and the user has no Active employee record.
- The requested employee does not exist.

**Evidence** [employee_profile.py L90–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L90-L103) `get_profile`; [employee_profile.py L133–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L133-L135) `get_person`; [employee_profile.py L508–509](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L508-L509) `get_user_employee`

**Tests cited** `TestEmployeeProfile.test_colleague_sees_the_public_part_only`, `TestEmployeeProfile.test_other_company_is_refused`

---

<a id="h-hr-rpt-051"></a>

### H-HR-RPT-051 · Approving or rejecting a request

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.review_request;client` · applies to Bank Details Change Request, Asset Request · confidence high

A reviewer with submit permission on an open draft bank or asset request sets its status to Approved or Rejected and submits it; nobody may review their own request. A rejection stores the reason, cut to 5000 characters, in `rejection_reason` and requires it to be non-empty. Effects of approval on the employee's account are performed by the request document's own submission logic. The requester's private part is returned. The guards run in this order: the type must be in `REQUESTS` and the `status` Approved or Rejected; the user needs submit permission; the request must have `docstatus` 0 and status Open; the request's `employee` must differ from the user's employee; a rejection needs a non-empty trimmed `reason`. A reason sent with an approval is ignored.

**Refused when**

- The document type is not one of the two request types, or the status is not Approved or Rejected.
- The reviewer has no submit permission on the request.
- The request is not a draft in status Open.
- The reviewer is the requester.
- A rejection gives no reason.

**Evidence** [employee_profile.py L765–784](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L765-L784) `review_request`; [employee_profile.py L82–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L82-L82) `<module>`; [employee_profile.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L43) `<module>`; [employee_profile.py L766–784](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L766-L784) `review_request`

**Tests cited** `TestEmployeeProfile.test_hr_reviews_requests_but_not_their_own`

---

<a id="h-hr-rpt-052"></a>

### H-HR-RPT-052 · Which fields may be saved

`validation` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_details;client` · applies to Employee · confidence high

Saving details takes a set of field values and an optional employee id (default: the user's own). The person may send only personal fields (`date_of_birth`, `gender`, `blood_group`, `marital_status`), contact fields and emergency fields; a user with write permission may also send department, branch, `date_of_joining`, `employment_type`, grade, `default_shift`, `notice_number_of_days`, the bank fields and `ifsc_code`. Any other field name refuses the whole request. The contact fields are `cell_number`, `personal_email`, `current_address` and `permanent_address`; the emergency fields are `person_to_be_contacted`, `emergency_phone_number` and `relation`; the bank fields are `bank_name`, `bank_ac_no` and `iban`. The method accepts POST only.

**Refused when**

- The submitted values are not a set of fields.
- A field outside the editable list for this user is included.
- A listed field does not exist on the Employee definition.
- No employee id is given and the user has no Active employee record.
- The user has no write permission on the Employee and the record is not their own.

**Evidence** [employee_profile.py L530–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L530-L550) `save_details`; [employee_profile.py L62–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L62-L81) `<module>`; [employee_profile.py L520–527](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L520-L527) `can_manage_employee`

**Tests cited** `TestEmployeeProfile.test_personal_details_take_only_the_listed_fields`

---

<a id="h-hr-rpt-053"></a>

### H-HR-RPT-053 · Replacing your profile sections

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_sections;client` · applies to Employee · confidence high

A user replaces all of their own `profile_sections` with a submitted list. At most 20 sections are allowed; only the first one more than the maximum are processed, to detect the excess. Each is cleaned (rule [H-HR-RPT-244](/kb/rules/h-hr-rpt-2/#h-hr-rpt-244)) and the Employee is saved with permission checks bypassed. The saved sections are returned. The record is the user's Active Employee record. The order is: resolve the user's own employee, parse `sections`, require a list, clean the entries and only then count them against `MAX_SECTIONS`. The child table `profile_sections` is replaced as a whole and the stored sections are read back.

**Refused when**

- The submitted sections are not a list.
- More than `MAX_SECTIONS` (20) sections are submitted.
- The user has no Active employee record.
- One of the processed sections (at most one more than the maximum) is rejected by the section cleaning (rule [H-HR-RPT-244](/kb/rules/h-hr-rpt-2/#h-hr-rpt-244)).

**Evidence** [employee_profile.py L595–612](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L595-L612) `save_sections`; [employee_profile.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L42-L42) `<module>`; [employee_profile.py L512–517](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L512-L517) `get_own_employee`; [employee_profile.py L596–612](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L596-L612) `save_sections`

**Tests cited** `TestEmployeeProfile.test_sections_take_only_own_files`

---

<a id="h-hr-rpt-054"></a>

### H-HR-RPT-054 · Revealing a whole account number

`permission` · trigger `api:hrms.hr.page.employee_profile.employee_profile.get_bank_number;client` · applies to Employee, Bank Details Change Request, Access Log · confidence high

The whole account number and IBAN are returned either from a named change request or from the Employee record. For a request, read permission on it is required and it must belong to the given employee; for the record, read permission on that Employee is required. Field level read permissions are applied before reading, and every successful look writes an Access Log entry naming the document and the method `get_bank_number`. The method takes the employee id and, optionally, the name of a Bank Details Change Request; the values returned are `bank_ac_no` and `iban` unmasked. With `request` given, the request is loaded, read permission is checked, unreadable fields are stripped and only then is its `employee` compared. Without it, read permission on the Employee is checked before loading. The Access Log entry is written after `bank_ac_no` and `iban` have been read, so a refused call logs nothing.

**Refused when**

- A request is named and the user has no read permission on that Bank Details Change Request.
- A request is named and it belongs to a different employee than the one given.
- No request is named and the user may not read the Employee record.

**Edge cases**

- A number the user may not read at field level comes back empty, and the look is still logged.

**Evidence** [employee_profile.py L415–435](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L415-L435) `get_bank_number`; [employee_profile.py L416–435](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L416-L435) `get_bank_number`

**Tests cited** `TestEmployeeProfile.test_whole_bank_number_for_the_employee_and_hr_only`

---

<a id="h-hr-rpt-055"></a>

### H-HR-RPT-055 · Birthday shown on the card

`permission` · trigger `called-by:get_card` · applies to Employee · confidence high

The card shows only the month and day of the birth date, never the year. It is shown to a private viewer, or to anyone when HR Settings `send_birthday_reminders` is on; otherwise it is empty. A person with no date of birth has no birthday.

**Settings**

- HR Settings `send_birthday_reminders` makes the day and month visible to public viewers.

**Evidence** [employee_profile.py L199–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L199-L202) `get_card`; [employee_profile.py L217–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L217-L221) `get_birthday`

---

<a id="h-hr-rpt-056"></a>

### H-HR-RPT-056 · Tenure

`calculation` · trigger `called-by:get_card` · applies to Employee · confidence high

Tenure is empty when there is no joining date or it is in the future. Otherwise the month count is the framework's month difference between today and the joining date, minus 1. When that count is 12 or more the result is whole years (integer division by 12); below that it is months (not below 0) together with the number of days since joining.

**Formula**

months = month_diff(today, date_of_joining) - 1; years = months // 12 if months &gt;= 12

**Evidence** [employee_profile.py L207–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L207-L214) `get_tenure`

---

<a id="h-hr-rpt-057"></a>

### H-HR-RPT-057 · Reading profile sections

`report` · trigger `called-by:get_profile;called-by:save_sections` · applies to Employee · confidence high

The public sections are the child rows of the Employee field `profile_sections`, returned in row order with type, title and parsed content. A Tags section is split into lines, trimmed, with empty lines dropped. Photos and Links sections are decoded from JSON; text that cannot be decoded, or decodes to something that is not a list, yields an empty list. Every other type returns its text, empty text when missing.

**Evidence** [employee_profile.py L224–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L224-L233) `get_sections`; [employee_profile.py L236–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L236-L245) `parse_content`

---

<a id="h-hr-rpt-058"></a>

### H-HR-RPT-058 · Private part of a profile

`report` · trigger `called-by:get_profile;called-by:save_details;called-by:request_bank_details_change;called-by:request_asset;called-by:withdraw_request;called-by:review_request;called-by:upload_document;called-by:review_document;called-by:request_document;called-by:remove_document` · applies to Employee · confidence high

The private part is built from the Employee record after removing fields the user may not read at field level. It returns personal fields (birth date, gender, blood group, marital status), contact fields, emergency contact fields, employment fields with department and branch, the holiday list currently resolved for the employee, masked bank details, the open and recently decided bank requests, held assets, asset requests and documents. Only the account number and IBAN are masked here. This builder runs no permission check of its own, so each caller decides who receives it. The holiday list is the one resolved as of today from the Holiday List Assignments of the employee and the company.

**Conditions**

- The holiday list lookup does not raise when none is assigned; the value is then empty.

**Evidence** [employee_profile.py L248–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L248-L272) `get_private`; [employee_profile.py L62–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L62-L72) `<module>`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`

---

<a id="h-hr-rpt-059"></a>

### H-HR-RPT-059 · Requesting or returning an asset

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.request_asset;client` · applies to Asset Request · confidence high

An employee creates an Asset Request of type Issue or Return for themselves, or edits their own open request. A Return stores the named asset; an Issue stores no asset. Editing keeps the request type and asset. For an Issue, the asset category and `required_by` date are set from the values (empty when not sent); the reason is cut to 5000 characters and the request is saved. A Return edit keeps the stored category and date untouched. The private part of the profile is returned. When a request is named, the submitted `request_type` and `asset` are ignored. For a new request `asset` is taken only for a Return and is empty when not sent.

**Refused when**

- The values are not a set of fields.
- A new request names neither Issue nor Return.
- The user has no Active employee record.
- A named request is not the user's own, is not a draft, or is not in status Open.

**Evidence** [employee_profile.py L714–743](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L714-L743) `request_asset`; [employee_profile.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L43) `<module>`; [employee_profile.py L757–762](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L757-L762) `get_own_open_request`; [employee_profile.py L715–743](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L715-L743) `request_asset`

---

<a id="h-hr-rpt-060"></a>

### H-HR-RPT-060 · Masking of bank numbers

`report` · trigger `called-by:get_private;called-by:prepare_bank_request` · applies to Employee, Bank Details Change Request · confidence high

A masked account number or IBAN consists of four bullet characters followed by the last 4 characters of the number. A missing number stays empty.

**Edge cases**

- A number of four characters or fewer is shown whole after the bullets.

**Evidence** [employee_profile.py L504–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L504-L505) `mask`

---

<a id="h-hr-rpt-061"></a>

### H-HR-RPT-061 · Asset requests listed on a profile

`report` · trigger `called-by:get_private` · applies to Asset Request, Asset Movement · confidence high

The list holds, in this order: all draft requests of the employee (newest first); among the 20 newest submitted Approved requests, those whose Asset Movement referencing the request is not yet submitted, each carrying the draft movement's name when one exists; and recently rejected requests (rule [H-HR-RPT-062](/kb/rules/h-hr-rpt-1/#h-hr-rpt-062)). Cancelled movements are ignored. An approved request with a submitted movement is dropped.

**Edge cases**

- When several non-cancelled movements reference one request, the oldest of them by `creation` decides. The movement read names no order, so the framework applies the default sort of Asset Movement, which is `creation` descending, and each movement read overwrites the previous one for that request. If that oldest movement is submitted the request is dropped from the list, otherwise its name is shown with the request.

**Evidence** [employee_profile.py L275–324](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L275-L324) `get_asset_requests`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [asset_movement.json L158–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L158-L159) `<module>`

**Tests cited** `TestEmployeeProfile.test_approved_asset_request_waits_for_its_movement`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="h-hr-rpt-062"></a>

### H-HR-RPT-062 · Recently rejected requests

`report` · trigger `called-by:get_asset_requests` · applies to Asset Request · confidence high

Rejected requests shown are submitted requests of the employee with status Rejected whose last modification is not older than 30 days, newest modification first, at most 20.

**Evidence** [employee_profile.py L327–340](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L327-L340) `get_rejected`; [employee_profile.py L87–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L87-L87) `<module>`

**Tests cited** `TestEmployeeProfile.test_rejected_requests_show_with_the_reason`

---

<a id="h-hr-rpt-063"></a>

### H-HR-RPT-063 · Requesting a bank details change

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.request_bank_details_change;client` · applies to Bank Details Change Request · confidence high

An employee raises a new request for their own record, or changes their own open request when a name is given. Bank name, account number, IFSC code and IBAN are trimmed and cut to 140 characters. When changing an existing request, an empty account number or IBAN keeps the stored value, while empty bank name and IFSC code clear them; a new request takes all four as sent. The reason is cut to 5000 characters. A proof is required from an own upload for a new request or a changed proof, and is attached to the request's `proof` field after saving. The request is then saved and the private part of the profile is returned. A new request is created for the user's own Active employee record. A proof that is not a file the user uploaded and that is still unattached refuses the call, so a new request without a proof is refused. The user's own employee is resolved and values that do not parse to a set of fields are refused before the request is loaded or created. The request is saved first, and the proof File is attached afterwards only when a new proof was taken on this call.

**Refused when**

- The values are not a set of fields.
- The user has no Active employee record.
- A named request is not the user's own, is not a draft, or is not in status Open.
- The proof needed is not an unattached file uploaded by the user.

**Evidence** [employee_profile.py L682–711](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L682-L711) `request_bank_details_change`; [employee_profile.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L44) `<module>`; [employee_profile.py L757–762](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L757-L762) `get_own_open_request`; [employee_profile.py L656–671](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L656-L671) `get_own_upload`; [employee_profile.py L683–711](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L683-L711) `request_bank_details_change`

**Tests cited** `TestEmployeeProfile.test_bank_change_is_requested_for_own_record`, `TestEmployeeProfile.test_open_requests_are_changed_until_hr_decides`

---

<a id="h-hr-rpt-064"></a>

### H-HR-RPT-064 · Preparing a bank request for display

`report` · trigger `called-by:get_open_bank_request;called-by:get_decided_bank_request` · applies to Bank Details Change Request, File · confidence high

Before a request is returned, its account number and IBAN are masked, the file name of its proof is looked up among files attached to that request, and the name of the last modifier is removed from the record.

**Evidence** [employee_profile.py L399–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L399-L412) `prepare_bank_request`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-065"></a>

### H-HR-RPT-065 · Assets held by an employee

`report` · trigger `called-by:get_private` · applies to Asset, Asset Movement · confidence high

Held assets are up to 50 submitted Assets whose `custodian` is the employee. For each, `since` is the latest transaction date of a submitted Asset Movement that lists the asset with this employee as receiver. The list is sorted by that date, latest first, with assets that have no such movement last. With no asset the list is empty.

**Edge cases**

- When there are more than 50 such Assets, the 50 most recently changed are taken. The asset read names no order, so the framework applies the default sort of Asset, which is `modified` descending. The later sort by `since` only reorders these, and assets with the same `since` value keep that order.

**Evidence** [employee_profile.py L438–465](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L438-L465) `get_assets`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [asset.json L726–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.json#L726-L727) `<module>`

---

<a id="h-hr-rpt-066"></a>

### H-HR-RPT-066 · Documents of an employee

`report` · trigger `called-by:get_private` · applies to Employee, Employee Document Type · confidence high

The documents are the rows of the Employee field `documents` in row order, followed by one row with status Missing for every Employee Document Type marked `is_required` that the employee has no row for. Every row is annotated with the type's `has_number` and `has_expiry`. A required type counts as given when any row for it exists, whatever its status. A row whose type is no longer found has empty `has_number` and `has_expiry`.

**Evidence** [employee_profile.py L468–501](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L468-L501) `get_documents`

---

<a id="h-hr-rpt-067"></a>

### H-HR-RPT-067 · Acting only on your own record

`permission` · trigger `called-by:save_sections;called-by:request_bank_details_change;called-by:request_asset;called-by:withdraw_request;called-by:remove_document` · applies to Employee · confidence high

Personal actions resolve the employee from the session user among Active employees and are refused when there is none. Saving sections and the bank, asset and withdrawal requests take no employee id from the client. Removing a document accepts an employee id and resolves the session user's own only when none is given (rule [H-HR-RPT-096](/kb/rules/h-hr-rpt-1/#h-hr-rpt-096)).

**Refused when**

- The user has no Active employee record.

**Evidence** [employee_profile.py L512–517](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L512-L517) `get_own_employee`; [employee_profile.py L508–509](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L508-L509) `get_user_employee`

---

<a id="h-hr-rpt-068"></a>

### H-HR-RPT-068 · Who may change another person's details

`permission` · trigger `called-by:save_details;called-by:upload_document` · applies to Employee · confidence high

Changing an employee's details or uploading a document requires either write permission on that Employee record or that the record is the user's own. The check also reports whether the user has write permission, which later decides the editable fields and whether the save respects permissions.

**Refused when**

- No employee id could be determined.
- The user lacks write permission and the record is not the user's own.

**Evidence** [employee_profile.py L520–527](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L520-L527) `can_manage_employee`

**Tests cited** `TestEmployeeProfile.test_colleague_cannot_edit_another_employee`

---

<a id="h-hr-rpt-069"></a>

### H-HR-RPT-069 · Applying and saving detail changes

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.save_details` · applies to Employee · confidence high

Fields that are masked, or whose permission level the user may not read, are skipped silently; the others are cleaned (rule [H-HR-RPT-070](/kb/rules/h-hr-rpt-1/#h-hr-rpt-070)) and set. A non-empty `bank_ac_no` also sets `salary_mode` to Bank. A user with write permission saves normally; the person without it saves with permission checks bypassed. The response holds the refreshed private part and card. The `salary_mode` change is decided from the submitted values, so it happens even when the `bank_ac_no` field itself was skipped. A field name that the Employee definition does not have refuses the whole request, and nothing is saved.

**Refused when**

- A submitted field does not exist on the Employee definition.
- The submitted details are not a set of fields.
- A field outside the list this user may change is submitted.

**Porting notes**

- The bypass relies on the field list and on change tracking of Employee so that HR can see each edit.

**Evidence** [employee_profile.py L543–564](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L543-L564) `save_details`; [employee_profile.py L549–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L549-L550) `save_details`; [employee_profile.py L534–541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L534-L541) `save_details`

**Tests cited** `TestEmployeeProfile.test_hr_edits_the_private_part`

---

<a id="h-hr-rpt-070"></a>

### H-HR-RPT-070 · Cleaning a detail value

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

<a id="h-hr-rpt-071"></a>

### H-HR-RPT-071 · Hiring versus attrition chart

`report` · trigger `api:hrms.hr.dashboard_chart_source.hiring_vs_attrition_count.hiring_vs_attrition_count.get_data` · applies to Employee · confidence high

The "Hiring vs Attrition Count" chart shows, per period, how many employees joined (`date_of_joining`) and how many were relieved (`relieving_date`) in the chosen company. The start is `from_date` from the filters and the end is `to_date`, which becomes today when empty. A series is computed only when the current user is permitted to see the underlying Employee field; otherwise that series receives no records. Period labels are taken from the hiring result and formatted by the chosen `time_interval`.

**Conditions**

- The browser requires `from_date` and `time_interval` (Monthly, Quarterly or Yearly, default Monthly) and defaults company, start and end from the user's defaults.

**Edge cases**

- When the user may not see a date field its series is an empty-data series of the same periods.

**Evidence** [hiring_vs_attrition_count.py L13–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.py#L13-L58) `get_data`; [hiring_vs_attrition_count.js L1–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/hiring_vs_attrition_count/hiring_vs_attrition_count.js#L1-L36) `<module>`

---

<a id="h-hr-rpt-072"></a>

### H-HR-RPT-072 · Employees by Age chart data

`report` · trigger `api:hrms.hr.dashboard_chart_source.employees_by_age.employees_by_age.get_data` · applies to Employee · confidence high

The "Employees by Age" dashboard chart reads the date of birth (`date_of_birth`) of every Employee of the chosen company whose status is Active, using a list query that applies the user's record permissions. The result is returned as one dataset labelled Employees, with one label and one head count per age bracket. The filters arrive as JSON text and are parsed before use. The response is cached by the framework's chart cache wrapper. The server parses `filters` when given, lists the birth dates, turns them into ages, builds the brackets and counts the ages per bracket. The other chart arguments, such as `from_date`, `to_date` and `timespan`, do not change the result.

**Conditions**

- The chart is requested by the dashboard with a `company` filter, which the browser defaults to the user's default company.

**Edge cases**

- No filter text means the parsed filters are absent and the read of the company fails; the server does not supply a default.

**Evidence** [employees_by_age.py L13–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.py#L13-L44) `get_data`; [employees_by_age.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.js#L1-L11) `<module>`; [employees_by_age.py L15–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart_source/employees_by_age/employees_by_age.py#L15-L44) `get_data`

---

<a id="h-hr-rpt-073"></a>

### H-HR-RPT-073 · Cleaning a link

`validation` · trigger `called-by:clean_section` · applies to Employee · confidence high

A link address is trimmed and must use the http or https scheme. The title falls back to the address and is cut to 140 characters, the address is cut to 1000 characters and the note to 140.

**Refused when**

- The address does not start with http or https.

**Evidence** [employee_profile.py L636–644](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L636-L644) `clean_link`; [employee_profile.py L44–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L44-L44) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-074"></a>

### H-HR-RPT-074 · Cleaning a photo and taking ownership of the upload

`validation` · trigger `called-by:clean_section` · applies to Employee, File · confidence high

An image address already attached to this Employee is accepted as is. Otherwise it must be the user's own unattached upload (rule [H-HR-RPT-075](/kb/rules/h-hr-rpt-1/#h-hr-rpt-075)), which is then attached to the Employee. The caption is cut to 140 characters.

**Evidence** [employee_profile.py L647–653](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L647-L653) `clean_photo`; [employee_profile.py L44–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L44-L44) `<module>`

---

<a id="h-hr-rpt-075"></a>

### H-HR-RPT-075 · Only your own unused uploads can be used

`permission` · trigger `called-by:clean_photo;called-by:request_bank_details_change;called-by:upload_document` · applies to File · confidence high

A file address is accepted only if it names a File that is not a folder, was created by the session user and is not yet attached to any document type.

**Refused when**

- No such unattached file of the user exists.

**Evidence** [employee_profile.py L656–671](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L656-L671) `get_own_upload`

---

<a id="h-hr-rpt-076"></a>

### H-HR-RPT-076 · Attaching a used upload

`state` · trigger `called-by:clean_photo;called-by:request_bank_details_change;called-by:upload_document` · applies to File · confidence high

An accepted upload is attached by writing the target document type, name and optional field name directly on the File record.

**Evidence** [employee_profile.py L674–679](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L674-L679) `attach_file`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-077"></a>

### H-HR-RPT-077 · Only your own open requests can change

`permission` · trigger `called-by:request_bank_details_change;called-by:request_asset;called-by:withdraw_request` · applies to Bank Details Change Request, Asset Request · confidence high

The request is changeable only when its employee is the user's employee, it is still a draft and its status is Open.

**Refused when**

- The request belongs to someone else, is no longer a draft or is not Open.

**Evidence** [employee_profile.py L757–762](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L757-L762) `get_own_open_request`

---

<a id="h-hr-rpt-078"></a>

### H-HR-RPT-078 · Finding a document row

`data-model` · trigger `called-by:upload_document;called-by:review_document;called-by:remove_document` · applies to Employee · confidence high

The row for a document type is the first row of the employee's documents with that type, or none.

**Evidence** [employee_profile.py L902–903](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L902-L903) `get_document_row`

---

<a id="h-hr-rpt-079"></a>

### H-HR-RPT-079 · Uploading an employee document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.upload_document;client` · applies to Employee, Employee Document Type · confidence high

A document is uploaded for the user or, with write permission, for another employee. The row for the document type is reused or added. The file must be the uploader's own unused upload. The number is stored (cut to 140 characters) only when the type has numbers, the expiry date only when the type expires; remarks are cleared. The status is Verified with today as `verified_on` when a user with write permission uploads for someone else, otherwise Submitted. The target is the given employee, else the user's Active employee. The row's due date is left unchanged, and the file is then attached to the Employee field `documents`. The private part of the profile is returned. Before the record is touched, the server checks that the user may change the target employee, loads the Employee Document Type and checks that `file_url` is the user's own unused upload; the file is attached only after the save.

**Refused when**

- No employee is given and the user has no Active employee record.
- The user has no write permission on the Employee and the record is not their own.
- The file is not an unattached file uploaded by the user.
- The named Employee Document Type does not exist.

**Edge cases**

- A Submitted row keeps any earlier verification date. A user without write permission saves with permission checks bypassed.
- The document number has surrounding blanks trimmed, and a blank number is stored as empty. A re-upload for a document type that already has a row overwrites that row, so its number and expiry date are cleared when they are not sent again.

**Evidence** [employee_profile.py L787–821](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L787-L821) `upload_document`; [employee_profile.py L44–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L44-L44) `<module>`; [employee_profile.py L520–527](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L520-L527) `can_manage_employee`; [employee_profile.py L656–671](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L656-L671) `get_own_upload`; [employee_profile.py L799–799](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L799-L799) `upload_document`; [employee_profile.py L788–821](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L788-L821) `upload_document`

**Tests cited** `TestEmployeeProfile.test_document_upload_waits_for_hr`

---

<a id="h-hr-rpt-080"></a>

### H-HR-RPT-080 · Companies a user may see in the chart

`permission` · trigger `called-by:check_access;called-by:get_chart_context` · applies to Company, HR Settings · confidence high

The candidate companies are those the user may list, ordered by name. A user who can read all employees (rule [H-HR-RPT-081](/kb/rules/h-hr-rpt-1/#h-hr-rpt-081)) gets all of them. Otherwise, if HR Settings `show_org_chart_to_all_employees` is off, none. If it is on, only the company of the user's Active employee record, provided it is also a candidate.

**Settings**

- HR Settings `show_org_chart_to_all_employees` opens the user's own company chart to ordinary employees.

**Evidence** [organizational_chart.py L59–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L59-L71) `get_allowed_companies`; [organizational_chart.py L98–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L98-L99) `is_shown_to_all_employees`

**Tests cited** `TestOrganizationalChart.test_chart_hidden_from_employees`, `TestOrganizationalChart.test_employee_sees_whole_company`

---

<a id="h-hr-rpt-081"></a>

### H-HR-RPT-081 · Test for reading every employee

`permission` · trigger `called-by:get_allowed_companies` · applies to Employee · confidence high

A user counts as able to read all employees when there is at least one candidate company, the user has read permission on Employee and has no user permission restricting Employee records. If the framework adds no record condition for Employee this suffices; otherwise the number of Active employees of the candidate companies the user can see must equal the total number of Active employees there.

**Edge cases**

- When the candidate companies have no Active employee, both counts are zero and the user counts as able to read all.

**Evidence** [organizational_chart.py L74–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L74-L95) `can_read_all_employees`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-082"></a>

### H-HR-RPT-082 · Children and roots of the chart

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_children;client` · applies to Employee · confidence high

With a parent, the chart returns the Active employees of the company who report to it. Without one, it returns every Active employee whose manager is not itself an Active employee of the same company (no manager, a manager elsewhere or inactive). If there is no such root, the result is empty. The chart access check for the company runs first, and employees are read in order of `employee_name`. For the top level the server reads the name and `reports_to` of every Active employee of the company and takes as roots those whose manager is not in that set, so a reporting loop has no member among the roots.

**Refused when**

- The user may not see the chart of the company (chart access rule).

**Evidence** [organizational_chart.py L123–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L123-L139) `get_children`; [organizational_chart.py L39–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L39-L56) `check_access`; [organizational_chart.py L233–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L233-L246) `get_employees`; [organizational_chart.py L124–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L124-L139) `get_children`

**Tests cited** `TestOrganizationalChart.test_get_children`, `TestOrganizationalChart.test_employee_with_manager_outside_chart_is_a_root`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-083"></a>

### H-HR-RPT-083 · Expanding the whole chart

`validation` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_all_nodes;client` · applies to Employee · confidence high

All cards of a company are returned at once only when it has at most 1000 Active employees. The count of Active employees is refused only when greater than `EXPAND_ALL_LIMIT`; a count equal to the limit passes. The count is not narrowed by record permissions.

**Refused when**

- The company has more than `EXPAND_ALL_LIMIT` (1000) Active employees.
- The user may not see the chart of the company (chart access rule).

**Evidence** [organizational_chart.py L142–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L142-L153) `get_all_nodes`; [organizational_chart.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L20-L20) `<module>`; [organizational_chart.py L39–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L39-L56) `check_access`; [organizational_chart.py L143–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L143-L153) `get_all_nodes`

**Tests cited** `TestOrganizationalChart.test_expand_all_limit`

---

<a id="h-hr-rpt-084"></a>

### H-HR-RPT-084 · Verifying or rejecting a document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.review_document;client` · applies to Employee · confidence high

A user with write permission on the Employee marks an uploaded document Verified or Rejected, never their own. Verification stamps `verified_on` with today. Remarks are trimmed, cut to 5000 characters, and replace any previous remarks. The private part of the profile is returned. The checks run in this order: the `status` value, write permission, not the user's own record, then a document row with an `attachment`. The row's current status is not checked, so it can be reviewed again.

**Refused when**

- The status is neither Verified nor Rejected.
- The user has no write permission on the Employee.
- The user is reviewing their own document.
- No row with an attachment exists for that type.

**Edge cases**

- Rejecting a previously verified document leaves its verification date in place.

**Evidence** [employee_profile.py L824–843](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L824-L843) `review_document`; [employee_profile.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L43-L43) `<module>`; [employee_profile.py L825–843](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L825-L843) `review_document`

**Tests cited** `TestEmployeeProfile.test_hr_checks_and_asks_for_documents`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-085"></a>

### H-HR-RPT-085 · What a manager's hover card shows

`permission` · trigger `called-by:get_nodes` · applies to Employee · confidence high

A manager who is Active and in a company the user may see gets the full card plus company; any other manager shows only id, name, image and company. With no manager there is no card.

**Evidence** [organizational_chart.py L285–294](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L285-L294) `get_manager_card`; [organizational_chart.py L297–298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L297-L298) `is_visible`

**Tests cited** `TestOrganizationalChart.test_manager_in_unseen_company_shows_only_who`

---

<a id="h-hr-rpt-086"></a>

### H-HR-RPT-086 · Manager records

`report` · trigger `called-by:get_nodes` · applies to Employee · confidence high

Manager records are read by id without permission filtering, with directory fields, company and status, without a row limit.

**Evidence** [organizational_chart.py L324–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L324-L337) `get_managers`

---

<a id="h-hr-rpt-087"></a>

### H-HR-RPT-087 · Directory card fields

`report` · trigger `called-by:get_directory;called-by:get_nodes;called-by:get_manager_card` · applies to Employee · confidence high

A person card holds id, name, image, designation, department, branch, company email, leave status and whether the user may email the person.

**Evidence** [organizational_chart.py L309–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L309-L321) `get_person`

---

<a id="h-hr-rpt-088"></a>

### H-HR-RPT-088 · Who may be emailed from the chart

`permission` · trigger `called-by:get_directory;called-by:get_nodes` · applies to Employee · confidence high

If the user has no email permission on Employee, nobody can be emailed. Otherwise the set is those listed ids that the user's permitted list of Employee records returns.

**Evidence** [organizational_chart.py L301–306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L301-L306) `get_email_access`

---

<a id="h-hr-rpt-089"></a>

### H-HR-RPT-089 · Opening context of the chart

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_chart_context;client` · applies to Employee, Company · confidence high

The opening context lists allowed companies, the company to open and the user's Active employee. The company is that employee's company, else the user's default company; if it is not allowed, the first allowed company, or none. `hidden_from_employees` is true when no company is allowed and the chart is not shown to all employees. This method runs no chart access check; the company list comes from the allowed-company rule of this package.

**Evidence** [organizational_chart.py L102–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L102-L120) `get_chart_context`; [organizational_chart.py L103–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L103-L120) `get_chart_context`

**Tests cited** `TestOrganizationalChart.test_get_chart_context`

---

<a id="h-hr-rpt-090"></a>

### H-HR-RPT-090 · Date the person is back

`calculation` · trigger `called-by:get_leave_status` · applies to Leave Application, Holiday · confidence high

For a full day of leave, the return date starts at tomorrow and moves forward while the date is a holiday of the employee's holiday lists or is covered by another full day of approved leave. A half day does not count as full leave. If no such date is found within 60 days of today, the return date is empty.

**Conditions**

- Holidays, weekly offs included, are read from tomorrow to 60 days ahead for the holiday lists in effect for each employee on leave.

**Evidence** [organizational_chart.py L371–394](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L371-L394) `get_leave_status`; [organizational_chart.py L405–407](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L405-L407) `is_on_full_leave`; [organizational_chart.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L22-L22) `<module>`; [holiday_list.py L84–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L84-L117) `get_holidays_in_ranges_map`

---

<a id="h-hr-rpt-091"></a>

### H-HR-RPT-091 · Appraisal Overview run

`report` · trigger `report:Appraisal Overview` · applies to Appraisal · confidence high

The Appraisal Overview report returns one row per matching appraisal with employee, name, designation, cycle, appraisal, feedback count, average feedback score, goal score, self score, final score and department, plus a bar chart (rule [H-HR-RPT-109](/kb/rules/h-hr-rpt-1/#h-hr-rpt-109)).

**Conditions**

- The browser requires a company and defaults it to the user's company; the employee picker is limited to it.

**Evidence** [appraisal_overview.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L9-L15) `execute`; [appraisal_overview.py L18–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L18-L66) `get_columns`; [appraisal_overview.js L1–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.js#L1-L48) `<module>`

---

<a id="h-hr-rpt-092"></a>

### H-HR-RPT-092 · Appraisal selection and feedback counts

`report` · trigger `called-by:execute` · applies to Appraisal, Employee Performance Feedback · confidence high

Appraisals that are not cancelled (drafts and submitted) and that the user is permitted to see are filtered by `appraisal_cycle`, employee, department, designation and company when given, each by equality. They are ordered by cycle and then final score, highest first. Goal score is the appraisal's `total_score`. The feedback count of an appraisal is the number of submitted Employee Performance Feedback records for it, 0 when none.

**Evidence** [appraisal_overview.py L69–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L69-L124) `get_data`

**Tests cited** `TestAppraisalOverview.test_appraisal_filters`, `TestAppraisalOverview.test_feedback_counts`, `TestAppraisalOverview.test_report_shows_only_permitted_appraisals`

---

<a id="h-hr-rpt-096"></a>

### H-HR-RPT-096 · Removing a document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.remove_document;client` · applies to Employee · confidence high

For another employee, a user with write permission deletes the row. For their own record the person may act only while the row is Submitted or Rejected and has never been verified: a row with a due date goes back to Pending with attachment, number, expiry and remarks cleared; a row without one is deleted. The person's change is saved with permission checks bypassed. The target is the given employee, else the user's own Active employee. For another employee the row is removed whatever its status. The private part of the profile is returned. The record is loaded first, write permission is required only when the target is not the user's own employee, and then the row is looked up. The Submitted or Rejected and no `verified_on` condition applies to the user's own record even when the user has write permission on it.

**Refused when**

- No employee is given and the user has no Active employee record.
- The record is another employee's and the user has no write permission on it.
- No row of that type is on the record.
- The user's own row is not Submitted or Rejected, or HR has verified it before (`verified_on`).

**Evidence** [employee_profile.py L860–899](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L860-L899) `remove_document`; [employee_profile.py L512–517](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L512-L517) `get_own_employee`; [employee_profile.py L861–899](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L861-L899) `remove_document`

**Tests cited** `TestEmployeeProfile.test_own_upload_is_removed_until_hr_verifies_it`

---

<a id="h-hr-rpt-099"></a>

### H-HR-RPT-099 · Asking an employee for a document

`state` · trigger `api:hrms.hr.page.employee_profile.employee_profile.request_document;client` · applies to Employee, Employee Document Type · confidence high

A user with write permission on the Employee sets the row for a document type (adding it if needed) to Pending, with an optional due date, and clears remarks. Any attachment and verification date already on the row are left unchanged. Without a due date the row's due date is cleared. The private part of the profile is returned. The row is set to Pending whatever status it had before, no check stops a user with write permission from asking themselves, and `due_date` is converted to a date when given.

**Refused when**

- The user has no write permission on the Employee.
- The named Employee Document Type does not exist.

**Evidence** [employee_profile.py L846–857](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L846-L857) `request_document`; [employee_profile.py L847–857](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L847-L857) `request_document`

---

<a id="h-hr-rpt-109"></a>

### H-HR-RPT-109 · Appraisal chart

`report` · trigger `called-by:execute` · applies to Appraisal · confidence high

The chart shows goal, self, average feedback and final scores for the first 10 rows of the report, labelled by employee name. Because rows are ordered by cycle first, these are not necessarily the ten best scores overall. There is no special case for an empty result: the chart is then built with no labels and empty data sets. It is a bar chart.

**Evidence** [appraisal_overview.py L127–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L127-L155) `get_chart_data`; [appraisal_overview.py L104–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/appraisal_overview/appraisal_overview.py#L104-L105) `get_data`

---

<a id="h-hr-rpt-110"></a>

### H-HR-RPT-110 · Employee Advance Summary without grouping

`report` · trigger `report:Employee Advance Summary` · applies to Employee Advance · confidence high

When no advance matches, a message says no record was found and only columns and an empty list are returned. Without `group_by`, each row's title is the advance name, the outstanding amount is paid minus the sum of claimed and returned amounts, a blank department is taken from the Employee record, and the employee cell reads id, colon and name when a name exists. Amounts are not rounded or converted between currencies.

**Refused when**

- A message (not a refusal) reports that no record was found.

**Formula**

outstanding_amount = paid_amount - (claimed_amount + return_amount)

**Evidence** [employee_advance_summary.py L11–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L11-L21) `execute`; [employee_advance_summary.py L58–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L58-L65) `execute`; [employee_advance_summary.js L1–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.js#L1-L99) `<module>`

**Tests cited** `TestEmployeeAdvanceSummary.test_employee_advance_summary`

---

<a id="h-hr-rpt-111"></a>

### H-HR-RPT-111 · Employee Advance Summary columns

`report` · trigger `report:Employee Advance Summary` · applies to Employee Advance · confidence high

The columns are title (linking to the advance), employee, advance account, department, branch, company, posting date, advance, paid, claimed, returned and outstanding amounts, status and a hidden currency that formats the money columns.

**Evidence** [employee_advance_summary.py L137–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L137-L225) `get_columns`

---

<a id="h-hr-rpt-112"></a>

### H-HR-RPT-112 · Employee Advance Summary grouping and totals

`calculation` · trigger `report:Employee Advance Summary` · applies to Employee Advance · confidence high

With `group_by` (Employee, Department or Branch) each advance falls under the value of the field of that name, after the department fallback. Each group gets a bold header row with the sums of advance, paid, claimed, returned and outstanding amounts and the currency of its first advance, followed by its advances indented one level. The header label is id and name for an Employee group, otherwise the group value, or Not Set when empty. A final bold Total row adds the group sums and shows the first non-empty group currency; amounts of different currencies are added without conversion. The grouped result also tells the report screen not to add its own total row (the last returned value is 1). Groups appear in the order in which their first advance comes back from the query. Grouping by Department uses the department after the fallback to the Employee record, while the query sorts by the advance's own department.

**Conditions**

- `group_by` is set.

**Evidence** [employee_advance_summary.py L23–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L23-L56) `execute`; [employee_advance_summary.py L67–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L67-L134) `execute`; [employee_advance_summary.py L293–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L293-L300) `get_advances`

**Tests cited** `TestEmployeeAdvanceSummary.test_employee_advance_summary_grouped_by_employee`

---

<a id="h-hr-rpt-113"></a>

### H-HR-RPT-113 · Which advances are read

`report` · trigger `called-by:execute` · applies to Employee Advance, Employee · confidence high

Advances with docstatus below 2 that the user is permitted to see are read, joined to the Employee record for name, branch and department. Filters are employee, company, status, posting date from `from_date` and up to `to_date` (inclusive), lists of departments, branches and advance accounts. The department filter matches the advance department, or the employee department when the advance has none. Rows are ordered by department, branch or (by default) employee according to `group_by`, then posting date, latest first.

**Evidence** [employee_advance_summary.py L228–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_advance_summary/employee_advance_summary.py#L228-L302) `get_advances`

**Tests cited** `TestEmployeeAdvanceSummary.test_report_shows_only_permitted_advances`

---

<a id="h-hr-rpt-114"></a>

### H-HR-RPT-114 · Employee Analytics run

`validation` · trigger `report:Employee Analytics` · applies to Employee · confidence high

The report requires a company and then returns Active employees for the chosen `parameter` (Branch, Grade, Department, Designation or Employment Type) with a donut chart. Columns are employee, name, birth date, branch, department, designation, gender and company.

**Refused when**

- The company filter is empty.

**Edge cases**

- The company and `parameter` values are read directly from the filters, so a call that omits the key altogether fails with a program error instead of the mandatory message.

**Evidence** [employee_analytics.py L10–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L10-L22) `execute`; [employee_analytics.py L25–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L25-L35) `get_columns`; [employee_analytics.js L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.js#L1-L24) `<module>`

---

<a id="h-hr-rpt-115"></a>

### H-HR-RPT-115 · Employees listed by Employee Analytics

`report` · trigger `called-by:execute` · applies to Employee · confidence high

The list holds the employees the user is permitted to see whose status is Active and whose parameter field (the parameter name in lower case with spaces replaced by underscores) is set, further limited by the other filters such as company.

**Evidence** [employee_analytics.py L38–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L38-L57) `get_employees`

---

<a id="h-hr-rpt-116"></a>

### H-HR-RPT-116 · Parameter values

`report` · trigger `called-by:execute` · applies to Branch, Employee Grade, Department, Designation, Employment Type · confidence high

The candidate values for the chart are all record names of the document type named by the `parameter` filter; the value Grade maps to Employee Grade. This read applies no permission or company filter. These candidates are not all shown: the chart labels are derived from them as described in rule [H-HR-RPT-117](/kb/rules/h-hr-rpt-1/#h-hr-rpt-117).

**Evidence** [employee_analytics.py L60–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L60-L65) `get_parameters`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="h-hr-rpt-117"></a>

### H-HR-RPT-117 · Employee Analytics chart

`calculation` · trigger `called-by:execute` · applies to Employee · confidence high

For each non-empty parameter value the chart counts permitted Active employees of the company having that value; only values with a non-zero count are labelled. A final slice labelled Not Set holds the number of permitted Active employees of the company minus the sum of the labelled counts, and is added even when it is 0.

**Formula**

Not Set slice = permitted active total - sum of labelled counts

**Evidence** [employee_analytics.py L68–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_analytics/employee_analytics.py#L68-L106) `get_chart_data`

**Tests cited** `TestEmployeeAnalytics.test_branches`, `TestEmployeeAnalytics.test_employee_grade`

---

<a id="h-hr-rpt-118"></a>

### H-HR-RPT-118 · Employee Birthday report

`report` · trigger `report:Employee Birthday` · applies to Employee · confidence high

The report requires a company and a month given as a three letter abbreviation, converted to its calendar month number. It lists Active employees of the company whose date of birth falls in that month and whom the user is permitted to see, with id, name, birth date, branch, department, designation, gender and company. No sort order is applied.

**Conditions**

- The browser defaults the month to the current month and the company to the user's company.

**Refused when**

- The company filter is empty.

**Evidence** [employee_birthday.py L10–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L10-L18) `execute`; [employee_birthday.py L21–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L21-L31) `get_columns`; [employee_birthday.py L34–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L34-L65) `get_employees`; [employee_birthday.py L68–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.py#L68-L82) `get_filtered_month`; [employee_birthday.js L1–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_birthday/employee_birthday.js#L1-L35) `<module>`

**Tests cited** `TestEmployeeBirthday.test_employee_birth_day_report`, `TestEmployeeBirthday.test_user_permissions_on_employees`

---

<a id="h-hr-rpt-119"></a>

### H-HR-RPT-119 · Employee Exits run and columns

`report` · trigger `report:Employee Exits` · applies to Employee, Exit Interview, Full and Final Statement · confidence high

The Employee Exits report lists employees with a relieving date together with their exit interview and full and final statement. Columns are employee, name, joining and relieving dates, exit interview, interview status, final decision, full and final statement, department, designation and reporting manager. It adds a chart and summary figures.

**Conditions**

- The browser defaults the dates to the last 12 months up to today.

**Evidence** [employee_exits.py L12–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L12-L18) `execute`; [employee_exits.py L21–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L21-L85) `get_columns`; [employee_exits.js L1–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.js#L1-L99) `<module>`

---

<a id="h-hr-rpt-120"></a>

### H-HR-RPT-120 · Exit rows

`report` · trigger `called-by:execute` · applies to Employee, Exit Interview, Full and Final Statement · confidence high

Only employees with a non-empty relieving date whom the user may see are read. Exit Interview and Full and Final Statement are left-joined by employee; a joined record that is cancelled removes that joined row, so an employee whose only interview or statement is cancelled does not appear at all. Rows are distinct and ordered by relieving date, oldest first; several interviews or statements multiply the rows.

**Evidence** [employee_exits.py L88–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L88-L133) `get_data`

---

<a id="h-hr-rpt-121"></a>

### H-HR-RPT-121 · Exit filters on dates and employee

`report` · trigger `called-by:get_data` · applies to Employee · confidence high

With both dates the relieving date must lie between them inclusive; with only one it is bounded on that side. Company, department, designation, employee and `reports_to` filter by equality.

**Evidence** [employee_exits.py L136–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L136-L161) `get_conditions`

---

<a id="h-hr-rpt-122"></a>

### H-HR-RPT-122 · Exit filters on interview and settlement

`report` · trigger `called-by:get_data` · applies to Exit Interview, Full and Final Statement · confidence high

`interview_status` and `final_decision` match the interview's status and employee status. The pending flags keep rows with no exit interview, with no questionnaire reference (`reference_document_name`) or with no full and final statement. Because the interview is left-joined, a row with no exit interview also counts as having no questionnaire reference.

**Evidence** [employee_exits.py L163–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L163-L180) `get_conditions`

**Tests cited** `TestEmployeeExits.test_pending_exit_interviews_summary`, `TestEmployeeExits.test_pending_exit_questionnaire_summary`, `TestEmployeeExits.test_pending_fnf_summary`

---

<a id="h-hr-rpt-123"></a>

### H-HR-RPT-123 · Exit decision chart

`calculation` · trigger `called-by:execute` · applies to Exit Interview · confidence high

With rows, a donut counts decisions: Employee Retained, Exit Confirmed, and everything else (including no interview) as Decision Pending. Without rows there is no chart.

**Evidence** [employee_exits.py L183–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L183-L208) `get_chart_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-124"></a>

### H-HR-RPT-124 · Exit summary figures

`calculation` · trigger `called-by:execute` · applies to Employee · confidence high

With rows the summary shows the number of rows as total resignations, and the numbers of rows without an exit interview, without a full and final statement and without a questionnaire. The total is red when above 0, the pending figures blue when above 0, otherwise green. Counts are per row, not per distinct employee.

**Evidence** [employee_exits.py L211–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_exits/employee_exits.py#L211-L245) `get_report_summary`

**Tests cited** `TestEmployeeExits.test_employee_exits_summary`

---

<a id="h-hr-rpt-125"></a>

### H-HR-RPT-125 · Hours utilisation run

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

<a id="h-hr-rpt-126"></a>

### H-HR-RPT-126 · Utilisation columns

`report` · trigger `report:Employee Hours Utilization Based On Timesheet` · applies to Timesheet · confidence high

Columns are employee, department, total hours, billed, non-billed and untracked hours, utilisation including all tracked hours and utilisation of billed hours only.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L50–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L50-L97) `EmployeeHoursReport.generate_columns`

---

<a id="h-hr-rpt-127"></a>

### H-HR-RPT-127 · Utilisation row assembly

`report` · trigger `called-by:EmployeeHoursReport.run` · applies to Timesheet · confidence high

Time logs are aggregated per employee, names and departments are attached, the department filter is applied if given, figures are calculated, and rows are sorted by utilisation including non-billed hours, highest first. Only employees with time logs appear.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L99–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L99-L118) `EmployeeHoursReport.generate_data`

**Tests cited** `TestEmployeeUtilization.test_utilization_report_with_required_filters_only`

---

<a id="h-hr-rpt-128"></a>

### H-HR-RPT-128 · Department filter

`report` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Employee · confidence high

When a department is filtered, only employees whose Employee record department equals it are kept; there is no handling of sub-departments.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L120–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L120-L127) `EmployeeHoursReport.filter_stats_by_department`

**Tests cited** `TestEmployeeUtilization.test_utilization_report_for_department`

---

<a id="h-hr-rpt-129"></a>

### H-HR-RPT-129 · Time logs counted

`report` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Timesheet · confidence high

Time log rows are read from submitted Timesheets with an employee, which the user is permitted to see, whose `start_date` and `end_date` both lie within the period inclusive. Timesheets straddling a boundary are excluded entirely. Employee, company and project filters narrow the rows, project at row level.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L129–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L129-L166) `EmployeeHoursReport.generate_filtered_time_logs`

**Tests cited** `TestEmployeeUtilization.test_cancelled_timesheets_are_excluded`, `TestEmployeeUtilization.test_utilization_report_for_project`

---

<a id="h-hr-rpt-130"></a>

### H-HR-RPT-130 · Billed and non-billed hours

`calculation` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Timesheet · confidence high

Each row's hours are rounded to 2 decimals and added to billed hours when `is_billable` is set, otherwise to non-billed hours, per employee.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L168–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L168-L179) `EmployeeHoursReport.generate_stats_by_employee`

---

<a id="h-hr-rpt-131"></a>

### H-HR-RPT-131 · Employee names and departments

`report` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Employee · confidence high

Names and departments of all employees in the result are read in one query without permission filtering; an id with no Employee record gets neither. With no rows nothing is read.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L181–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L181-L197) `EmployeeHoursReport.set_employee_department_and_name`

**Tests cited** `TestEmployeeUtilization.test_employee_metadata_is_fetched_in_one_query`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-132"></a>

### H-HR-RPT-132 · Utilisation percentages

`calculation` · trigger `called-by:EmployeeHoursReport.generate_data` · applies to Timesheet, HR Settings · confidence high

Total capacity is standard working hours times the day span, rounded to 2 decimals, and is the same for every employee; holidays, weekends and leave are not removed. Untracked hours are capacity minus billed and non-billed, rounded to 2 decimals and set to 0 when negative. Utilisation is tracked hours (or billed hours alone) over capacity times 100, rounded to 2 decimals.

**Edge cases**

- Because the day span excludes one end of the range while logs include both, capacity is one day short of the days counted.

**Formula**

total = standard_working_hours * day_span; per_util = (billed + non_billed) / total * 100; per_util_billed_only = billed / total * 100

**Evidence** [employee_hours_utilization_based_on_timesheet.py L199–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L199-L210) `EmployeeHoursReport.calculate_utilizations`; [employee_hours_utilization_based_on_timesheet.py L27–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L27-L27) `EmployeeHoursReport.validate_dates`

**Tests cited** `TestEmployeeUtilization.test_utilization_report_for_single_employee`

---

<a id="h-hr-rpt-133"></a>

### H-HR-RPT-133 · Utilisation summary

`calculation` · trigger `called-by:EmployeeHoursReport.run` · applies to Timesheet · confidence high

With rows, the summary shows the unweighted average of both utilisation figures over employees, rounded to 2 decimals, red below 70 and green otherwise, plus total billed and total non-billed hours. Total untracked hours are accumulated but not shown. With no rows the summary is empty.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L212–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L212-L252) `EmployeeHoursReport.generate_report_summary`

**Tests cited** `TestEmployeeUtilization.test_report_summary_data`

---

<a id="h-hr-rpt-134"></a>

### H-HR-RPT-134 · Utilisation chart

`report` · trigger `called-by:EmployeeHoursReport.run` · applies to Timesheet · confidence high

A stacked bar chart shows billed, non-billed and untracked hours by employee name for the first 30 rows.

**Evidence** [employee_hours_utilization_based_on_timesheet.py L254–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_hours_utilization_based_on_timesheet/employee_hours_utilization_based_on_timesheet.py#L254-L279) `EmployeeHoursReport.generate_chart_data`

---

<a id="h-hr-rpt-135"></a>

### H-HR-RPT-135 · Employee Leave Balance run

`validation` · trigger `report:Employee Leave Balance` · applies to Leave Ledger Entry · confidence high

The report refuses a To Date on or before the From Date, then returns per leave type and employee the opening balance, allocated, taken, expired and closing figures with a chart. Columns are leave type, employee, name and those five figures.

**Refused when**

- The From Date is greater than or equal to the To Date.

**Evidence** [employee_leave_balance.py L21–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L21-L28) `execute`; [employee_leave_balance.py L31–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L31-L84) `get_columns`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_leave_balance`

---

<a id="h-hr-rpt-136"></a>

### H-HR-RPT-136 · Which employee and leave type rows appear

`report` · trigger `called-by:execute` · applies to Leave Ledger Entry · confidence high

Leave types are taken in name order and, within each, the selected employees. A pair without ledger entries is skipped, as is a pair whose five figures are all zero. When more than one employee is selected and `consolidate_leave_types` is on, a heading row with the leave type precedes its employee rows (only when there are any) and the rows omit the leave type; otherwise every row carries it. Rounding precision is System Settings `float_precision` as an integer, which is 0 when unset. Every employee row is indented one level, with or without consolidation.

**Settings**

- System Settings `float_precision` sets the rounding of all figures.

**Evidence** [employee_leave_balance.py L87–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L87-L116) `get_data`; [employee_leave_balance.py L168–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L168-L170) `get_leave_types`

**Tests cited** `TestEmployeeLeaveBalance.test_zero_balance_rows_are_excluded`, `TestEmployeeLeaveBalance.test_zero_rows_and_empty_headings_hidden_when_consolidated`

---

<a id="h-hr-rpt-137"></a>

### H-HR-RPT-137 · Employees in the leave balance report

`permission` · trigger `called-by:get_data` · applies to Employee · confidence high

Employees are those the user is permitted to list, filtered by company, department, employee id and `employee_status` when given.

**Evidence** [employee_leave_balance.py L173–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L173-L190) `get_employees`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_permission_filter`, `TestEmployeeLeaveBalance.test_employee_status_filter`

---

<a id="h-hr-rpt-139"></a>

### H-HR-RPT-139 · Leave balance figures

`calculation` · trigger `called-by:get_data` · applies to Leave Ledger Entry · confidence high

Leaves taken is the negated result of the period leave computation between the two dates (rule [H-HR-RPT-140](/kb/rules/h-hr-rpt-1/#h-hr-rpt-140)). Allocated is new allocation plus carried forward, except that carried forward leaves are left out of it when the opening balance date is an allocation boundary, since they are then the opening balance. Closing is allocated plus opening minus the sum of expired and taken. Expired, taken, allocated, opening and closing are rounded to the report precision; closing is computed before allocated, opening and taken are rounded.

**Formula**

closing = allocated + opening - (expired + taken)

**Evidence** [employee_leave_balance.py L119–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L119-L142) `get_balance_details`; [employee_leave_balance.py L227–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L227-L238) `get_allocated_and_expired_leaves`

**Tests cited** `TestEmployeeLeaveBalance.test_carry_forwarded_leaves_are_included_when_they_expire`, `TestEmployeeLeaveBalance.test_manually_expired_leaves`

---

<a id="h-hr-rpt-140"></a>

### H-HR-RPT-140 · Leave taken within a period

`calculation` · trigger `called-by:get_balance_details;called-by:get_leave_balance_on` · applies to Leave Ledger Entry, Leave Application · confidence high

The leave taken figure is built from submitted Leave Ledger Entry records of the employee and leave type that either have negative `leaves` or are expiry entries (`is_expired` = 1), and whose dates fall in, or span, the asked period. A Leave Encashment counts its ledger value only when it lies wholly inside the period. An expiry entry of a Leave Allocation counts only when it lies wholly inside and expired entries are not skipped, and they are skipped by default. Every other allocation entry contributes nothing. A Leave Application wholly inside the period counts its recorded ledger value. One that straddles a boundary is clipped to the period and its days are recomputed, using the holiday list stored on the ledger entry and, when the recorded value is not a whole number, the `half_day_date` of the Leave Application; the recomputed days are negated. The report multiplies the signed sum by -1.

**Evidence** [leave_application.py L1290–1349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1290-L1349) `get_leaves_for_period`; [employee_leave_balance.py L120–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L120-L120) `get_balance_details`; [leave_application.py L1352–1381](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1352-L1381) `get_leave_entries`

---

<a id="h-hr-rpt-141"></a>

### H-HR-RPT-141 · Opening balance

`calculation` · trigger `called-by:get_balance_details` · applies to Leave Ledger Entry · confidence high

Normally the opening balance is the leave balance on the day before the From Date (computed by the leave application balance function). When that day is exactly the end of the previous allocation, the opening balance is instead the carried forward leaves of the period. The balance function checks that the user may access the employee's leave, and because the report gives it no end date it uses today for the carried forward expiry check.

**Evidence** [employee_leave_balance.py L193–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L193-L212) `get_opening_balance`; [leave_application.py L1080–1090](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1080-L1090) `get_leave_balance_on`

**Tests cited** `TestEmployeeLeaveBalance.test_opening_balance_considers_carry_forwarded_leaves`

---

<a id="h-hr-rpt-142"></a>

### H-HR-RPT-142 · Allocation boundary test

`calculation` · trigger `called-by:get_balance_details` · applies to Leave Allocation · confidence high

The boundary applies when the latest submitted allocation of the employee and leave type that ended before the From Date has a to date equal to the day before the From Date.

**Evidence** [employee_leave_balance.py L215–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L215-L224) `is_opening_balance_on_allocation_boundary`; [leave_allocation.py L459–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L459-L481) `get_previous_allocation`

**Tests cited** `TestEmployeeLeaveBalance.test_opening_balance_on_alloc_boundary_dates`

---

<a id="h-hr-rpt-143"></a>

### H-HR-RPT-143 · New allocation in the period

`calculation` · trigger `called-by:get_allocated_and_expired_leaves` · applies to Leave Ledger Entry · confidence high

New allocation is the sum of submitted ledger leaves of type Leave Allocation or Leave Adjustment whose from date is in the period, excluding expiry and carry forward entries; 0 when none.

**Evidence** [employee_leave_balance.py L241–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L241-L255) `get_allocated_leaves`

---

<a id="h-hr-rpt-144"></a>

### H-HR-RPT-144 · Expired leaves in the period

`calculation` · trigger `called-by:get_allocated_and_expired_leaves` · applies to Leave Ledger Entry · confidence high

For one employee and one leave type, both passed by the caller, the expired leaves are the absolute value of the sum of `leaves` over the submitted Leave Ledger Entry rows of transaction type Leave Allocation that are marked expired (`is_expired`) and whose `from_date` or `to_date` lies between the period's two dates. The result is 0 when no row matches.

**Evidence** [employee_leave_balance.py L258–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L258-L272) `get_expired_leaves`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="h-hr-rpt-145"></a>

### H-HR-RPT-145 · Carried forward leaves in the period

`calculation` · trigger `called-by:get_allocated_and_expired_leaves` · applies to Leave Ledger Entry · confidence high

Carried forward leaves are the sum of submitted, not expired, carry forward Leave Allocation entries whose from date is in the period; 0 when none.

**Evidence** [employee_leave_balance.py L275–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L275-L289) `get_cf_leaves`

---

<a id="h-hr-rpt-147"></a>

### H-HR-RPT-147 · Leave balance chart data

`report` · trigger `called-by:get_chart_data` · applies to Leave Type · confidence high

Rows are sorted and grouped by employee name; each row with a non-zero closing balance gives one data set named after its leave type, and the employee name is a label when any exists.

**Evidence** [employee_leave_balance.py L312–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L312-L327) `get_dataset_for_chart`

---

<a id="h-hr-rpt-148"></a>

### H-HR-RPT-148 · Leave Balance Summary run

`report` · trigger `report:Employee Leave Balance Summary` · applies to Leave Type, Employee · confidence high

The summary returns one row per employee with id, name, department and one column per Leave Type (all types, ordered by name).

**Conditions**

- The browser requires a date (default today) and company, and defaults `employee_status` to Active.

**Evidence** [employee_leave_balance_summary.py L11–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L11-L20) `execute`; [employee_leave_balance_summary.py L23–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L23-L33) `get_columns`; [employee_leave_balance_summary.js L1–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.js#L1-L55) `<module>`

---

<a id="h-hr-rpt-149"></a>

### H-HR-RPT-149 · Summary employee filters

`report` · trigger `called-by:get_data` · applies to Employee · confidence high

Employees are filtered by company, and by status (from `employee_status`) and department when given. The employee filter is applied to a field called `employee` of the Employee record. The Employee definition of ERPNext has a hidden field with that name.

**Evidence** [employee_leave_balance_summary.py L36–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L36-L47) `get_conditions`; [employee.json L131–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L131-L134) `<module>`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_status_filter`

---

<a id="h-hr-rpt-150"></a>

### H-HR-RPT-150 · Summary balances

`calculation` · trigger `called-by:execute` · applies to Leave Allocation, Leave Ledger Entry · confidence high

For each employee the user is permitted to list, the leave details as of the chosen date are fetched; each leave type shows the remaining leaves of its allocation, or 0 when there is no allocation. A row holds the employee id, name and department, then the figures in Leave Type name order.

**Evidence** [employee_leave_balance_summary.py L50–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L50-L73) `get_data`

**Tests cited** `TestEmployeeLeaveBalance.test_employee_leave_balance_summary`, `TestEmployeeLeaveBalance.test_get_leave_balance_near_alloc_expiry`

---

<a id="h-hr-rpt-151"></a>

### H-HR-RPT-151 · Remaining leaves used by the summary

`calculation` · trigger `called-by:get_data;called-by:get_leave_details` · applies to Leave Allocation, Leave Application · confidence high

Access to the employee's leave is validated first. For every allocation in force on the date, the remaining balance is computed by the leave balance function up to the allocation end, considering all leave of the allocation period, and rounded to System Settings `float_precision`, 2 when unset.

**Conditions**

- The summary does not pass the salary slip flag, so the allocation end date is used.

**Evidence** [leave_application.py L1009–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1043) `get_leave_details`; [employee_leave_balance_summary.py L62–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance_summary/employee_leave_balance_summary.py#L62-L62) `get_data`

---

<a id="h-hr-rpt-152"></a>

### H-HR-RPT-152 · Employees working on a holiday

`report` · trigger `report:Employees working on a holiday` · applies to Attendance, Holiday · confidence high

The "Employees working on a holiday" report returns one row per attendance that falls on a holiday of the employee, with employee id, employee name (a hidden column), attendance date, attendance status and the holiday description. The selection of employees, holidays and attendance records is described by rule [H-HR-RPT-153](/kb/rules/h-hr-rpt-1/#h-hr-rpt-153).

**Conditions**

- The browser requires both dates (default current year) and company.

**Evidence** [employees_working_on_a_holiday.py L12–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L12-L18) `execute`; [employees_working_on_a_holiday.py L21–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L21-L51) `get_columns`; [employees_working_on_a_holiday.js L1–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.js#L1-L39) `<module>`

**Tests cited** `TestEmployeesWorkingOnAHoliday.test_report`

---

<a id="h-hr-rpt-153"></a>

### H-HR-RPT-153 · Employees working on a holiday: row selection

`calculation` · trigger `report:Employees working on a holiday; called-by:execute` · applies to Attendance, Employee, Holiday List · confidence high

The report lists attendance marked on a holiday. It reads the Employees of the chosen `company` (and `department` when filtered) through a permission-checked list, resolves each one's holiday lists from `from_date` to `to_date` (rule [H-HR-RPT-155](/kb/rules/h-hr-rpt-1/#h-hr-rpt-155)) and collects the holidays in those ranges (rule [H-HR-RPT-176](/kb/rules/h-hr-rpt-2/#h-hr-rpt-176)). It then reads submitted Attendance of the employees who have at least one such holiday, dated within the two dates inclusive, with a status other than Absent or On Leave, ordered by employee and then date. A record is returned only when its employee has a holiday on its date; the row holds employee, employee name, attendance date, status and the holiday's description.

**Conditions**

- `holiday_list`, when filtered, keeps only holidays belonging to that list; the resolution of lists is not changed, so a list that is not in effect for anyone gives an empty report.
- Attendance must have docstatus 1.

**Steps**

1. List the employees of the company and department.
2. Resolve holiday list ranges per employee and collect holidays, optionally restricted to the chosen list.
3. Key the holidays by employee and date; when the map is empty return no rows without reading Attendance.
4. Read the attendance and keep the records that match a key.

**Edge cases**

- Weekly offs are holiday entries like any other, so work on a weekly off is listed.
- Present, Half Day and Work From Home records all qualify.
- An employee with no holiday list assignment is silently left out.
- Employee status is not filtered.
- The attendance query has no company condition and no record permission condition of its own; access is limited only by which employees the list returned.
- When several holiday entries exist for one employee and date, the last one collected supplies the description.

**Evidence** [employees_working_on_a_holiday.py L54–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L54-L70) `get_data`; [employees_working_on_a_holiday.py L72–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L72-L88) `get_data`

**Tests cited** `TestEmployeesWorkingOnAHoliday.test_report`

---

<a id="h-hr-rpt-154"></a>

### H-HR-RPT-154 · Employees working on a holiday: filters, columns and access

`report` · trigger `report:Employees working on a holiday; client` · applies to Attendance · confidence high

The browser asks for `from_date` and `to_date` (both required, defaulting to the start and end of the year), an optional `holiday_list` and `department`, and a required `company` defaulting to the user's default Company. The columns are Employee, a hidden Employee Name of width 0, Date, Status and Holiday. The report is defined on Attendance for the roles System Manager, HR User and HR Manager. The server itself checks none of the filters and replaces missing filters with an empty set.

**Edge cases**

- The rows are plain lists matched to the columns by position.

**Porting notes**

- The server reads filters as attributes, so the framework must pass an attribute-style map; a plain empty dictionary would fail.

**Evidence** [employees_working_on_a_holiday.js L4–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.js#L4-L40) `<module>`; [employees_working_on_a_holiday.py L12–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L12-L18) `execute`; [employees_working_on_a_holiday.py L21–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L21-L51) `get_columns`; [employees_working_on_a_holiday.json L16–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.json#L16-L29) `<module>`; [employees_working_on_a_holiday.js L1–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.js#L1-L42) `<module>`

---

<a id="h-hr-rpt-155"></a>

### H-HR-RPT-155 · Holiday list in effect per date

`calculation` · trigger `called-by:get_holiday_list_ranges_for_employees; reports Employees working on a holiday and Monthly Attendance Sheet` · applies to Holiday List Assignment, Employee, Company · confidence high

To find which Holiday List applies on each date of a period, the submitted Holiday List Assignments of the employees and of their companies are read, ordered by `from_date`. Each assignment is in effect from its `from_date` until the day before the next assignment of the same assignee (the last one until the period end), cut to the period. An employee's own ranges take priority and the company's ranges fill the dates they do not cover. Dates still uncovered take one assignment resolved at the first date of the gap: the latest one starting on or before it (employee before company), otherwise the earliest one (employee before company). Adjacent ranges with the same list are merged.

**Conditions**

- Only assignments with docstatus 1 are used.
- A company is considered only when the employee record has one.

**Steps**

1. Read all assignments of the employees and companies in one query.
2. Build clipped effective ranges per assignee.
3. Fill the employee's gaps from the company ranges; with no employee ranges use the company ranges.
4. Fill the remaining gaps by the fallback order, then merge adjacent equal lists.

**Edge cases**

- An employee with no assignment and no company assignment gets no range; these two reports do not ask for an error in that case, so the employee just has no holidays.
- An assignment that starts after the period can still be applied to the whole period through the earliest-assignment fallback when nothing else covers it.

**Evidence** [holiday_list.py L152–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L152-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L318–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L318-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L355–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L355-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`; [holiday_list.py L190–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L190-L215) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L225–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L225-L234) `resolve_holiday_list_assignment`; [holiday_list.py L243–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L243-L257) `get_holiday_list_assignments`; [employees_working_on_a_holiday.py L60–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employees_working_on_a_holiday/employees_working_on_a_holiday.py#L60-L62) `get_data`

---

<a id="h-hr-rpt-156"></a>

### H-HR-RPT-156 · Leave Ledger report: columns and access

`report` · trigger `report:Leave Ledger; called-by:add_view_ledger_button` · applies to Leave Ledger Entry · confidence high

The Leave Ledger report returns the columns ledger entry (hidden), employee, employee name (hidden), creation date (`date`), from date, to date, leaves, leave type, transaction type, transaction name (a link whose target is the transaction type), carry forward, expired, leave without pay, company and holiday list, and then the rows of rule [H-HR-RPT-158](/kb/rules/h-hr-rpt-1/#h-hr-rpt-158). It is defined on Leave Ledger Entry for the roles System Manager, HR Manager, HR User and Employee. The server applies no check of its own beyond this definition.

**Edge cases**

- The query has no record permission condition (rule [H-HR-RPT-158](/kb/rules/h-hr-rpt-1/#h-hr-rpt-158)), so a user with only the Employee role can see entries of other employees.

**Evidence** [leave_ledger.py L11–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L11-L15) `execute`; [leave_ledger.py L18–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L18-L116) `get_columns`; [leave_ledger.json L20–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.json#L20-L36) `<module>`

---

<a id="h-hr-rpt-157"></a>

### H-HR-RPT-157 · Leave Ledger browser filters, default dates and View Ledger entry point

`defaulting` · trigger `client; api:hrms.hr.utils.get_leave_period` · applies to Leave Ledger Entry, Leave Allocation, Leave Application, Leave Encashment, Leave Adjustment · confidence high

The browser requires `from_date` and `to_date`, defaulting them from the `year_start_date` and `year_end_date` defaults. When either is empty on load, it asks `hrms.hr.utils.get_leave_period` for today and the user's default Company and uses the dates of the first period returned. It defaults the employee status filter to Active and the company to the user's default, limits the employee choice to that company and clears the employee when the company changes. The transaction type choices are Leave Allocation, Leave Application, Leave Encashment and Leave Adjustment. A leaves value below 0 is shown red, any other green. A submitted Leave Allocation, Leave Application, Leave Encashment or Leave Adjustment form also has a View Ledger button (`add_view_ledger_button`) that opens this report with the document's `from_date`, `to_date`, `company`, its type as `transaction_type` and its name as `transaction_name`. The period lookup refuses a user who may read neither Leave Period nor Leave Application, or who lacks select permission on the company, and returns the active Leave Periods of the company that overlap the two dates. Further optional filters are `leave_type`, `department`, `transaction_name` and employee status (blank, Active, Inactive, Suspended or Left). The preset runs on opening only when a date filter is empty, and in the `leaves` column zero is shown green with the other non-negative values.

**Conditions**

- The View Ledger button appears only on a saved document with docstatus 1.
- The period lookup considers only Leave Periods with `is_active` equal to 1.

**Refused when**

- The user can read neither Leave Period nor Leave Application: not permitted.
- The user lacks select permission on the Company: permission error.
- The server refuses the period lookup when the user can read neither Leave Period nor Leave Application, or may not select the Company.

**Edge cases**

- If no leave period matches, the server returns nothing and the browser code, which reads the first element without checking, fails.
- The first returned period is used without checking that one exists.

**Open questions**

- The button does not set the employee status filter; whether its Active default still applies (hiding entries of non-active employees) depends on the framework's report page.

**Evidence** [leave_ledger.js L5–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L5-L62) `<module>`; [leave_ledger.js L69–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L69-L94) `<module>`; [leave_ledger.js L95–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L95-L118) `<module>`; [leave_utils.js L2–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L2-L14) `<module>`; [leave_allocation.js L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L32-L32) `<module>`; [leave_application.js L93–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L93-L93) `<module>`; [leave_encashment.js L67–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L67-L67) `<module>`; [leave_adjustment.js L6–6](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.js#L6-L6) `<module>`; [utils.py L329–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L352) `get_leave_period`; [leave_ledger.js L1–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L1-L120) `<module>`; [utils.py L329–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L352) `get_leave_period`

---

<a id="h-hr-rpt-158"></a>

### H-HR-RPT-158 · Leave Ledger selection

`report` · trigger `called-by:execute` · applies to Leave Ledger Entry, Employee · confidence high

Ledger entries with docstatus 1 whose `from_date` and `to_date` both lie within the chosen dates, inclusive, are joined to the Employee record. Each of `employee`, `leave_type`, `company`, `transaction_type` and `transaction_name` that is filled must equal the ledger field, and each of `department` and `status` that is filled must equal the Employee field. Rows are ordered by employee, leave type and from date, carry the date part of the entry's creation time as `date`, and are then passed to the total row step (rule [H-HR-RPT-159](/kb/rules/h-hr-rpt-1/#h-hr-rpt-159)). The query applies no record permission condition.

**Conditions**

- Docstatus is 1.
- Both entry dates lie between the two filter dates.

**Edge cases**

- An entry that starts before the period or ends after it is left out entirely, even when it overlaps the period.
- Expired and carry-forward entries are included.
- A department value of All Departments is not treated specially.
- The server does not check that the dates are filled.

**Evidence** [leave_ledger.py L119–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L119-L166) `get_data`

**Tests cited** `TestLeaveLedger.test_report_with_filters`

---

<a id="h-hr-rpt-159"></a>

### H-HR-RPT-159 · Leave Ledger total row

`calculation` · trigger `called-by:get_data` · applies to Leave Ledger Entry · confidence high

A total row is appended to the Leave Ledger rows when both the employee and the leave type are filtered. Otherwise, when no employee is filtered all rows must belong to exactly one employee, and then in either case all rows must share exactly one leave type; if not, the rows are returned unchanged. The total row's employee cell holds a Total Leaves label naming the leave type, and its `leaves` is the plain sum of the signed `leaves` of the rows, a missing value counting as 0. No rounding is applied and other cells are empty.

**Edge cases**

- With both filters set and no rows, a total of 0 is still added.
- With only one of the filters, or neither, an empty result gets no total.
- When the leave type is filtered but not the employee, the label takes the type found in the rows.

**Formula**

total leaves = sum over rows of (leaves or 0)

**Evidence** [leave_ledger.py L169–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L169-L196) `add_total_row`

**Tests cited** `TestLeaveLedger.test_totals`

---

<a id="h-hr-rpt-160"></a>

### H-HR-RPT-160 · Monthly Attendance Sheet filter checks

`validation` · trigger `report:Monthly Attendance Sheet` · applies to Attendance · confidence high

The Monthly Attendance Sheet refuses to run unless `filter_based_on` is filled. With Month it needs both `month` and `year`. With Date Range it needs `start_date` and `end_date`, the start not after the end, and a difference of at most 90 days, so a difference of exactly 90 days is accepted. A `company` is always required. The checks run in this order and the first failure stops the report.

**Refused when**

- No filter basis is chosen.
- Basis Month and the month or the year is missing.
- Basis Date Range and either date is missing.
- Basis Date Range and the start date is after the end date.
- Basis Date Range and the end date is more than 90 days after the start date.
- No company is chosen.

**Edge cases**

- A filter basis other than Month or Date Range passes these checks, and the period is then undefined (rule [H-HR-RPT-170](/kb/rules/h-hr-rpt-2/#h-hr-rpt-170)).

**Evidence** [monthly_attendance_sheet.py L40–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L40-L58) `execute`

**Tests cited** `TestMonthlyAttendanceSheet.test_validations`

---

<a id="h-hr-rpt-161"></a>

### H-HR-RPT-161 · Attendance sheet browser filters and dashboard caller

`defaulting` · trigger `client; report:Monthly Attendance Sheet` · applies to Attendance · confidence high

The report page offers the basis Month (default) or Date Range, the current month, employee, employment type, status (blank, Active, Inactive, Suspended, Left; default Active), a required company defaulting to the user's, department, branch, `group_by` (Branch, Grade, Department or Designation), `include_company_descendants` (on by default) and `summarized_view` (off). Employee and department choices are limited to the company. Changing the basis changes which period fields are mandatory. When both range dates are filled and changed, a whole-day difference above 90 is refused in the browser. The Attendance Count dashboard chart runs the same report with basis Month, `summarized_view` 0 and the current month, year and default company. `filter_based_on` is itself mandatory and decides whether the month and year or the start and end date filters are shown. The month choices carry the numbers 1 to 12, and the choices of `year` are loaded from the server (rule [H-HR-RPT-187](/kb/rules/h-hr-rpt-2/#h-hr-rpt-187)).

**Refused when**

- In the browser: the chosen date range is more than 90 days.

**Edge cases**

- The dashboard chart passes neither the status filter nor `include_company_descendants`, so employees of every status of the one company are counted.

**Evidence** [monthly_attendance_sheet.js L5–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L5-L30) `<module>`; [monthly_attendance_sheet.js L31–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L31-L85) `<module>`; [monthly_attendance_sheet.js L92–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L92-L145) `<module>`; [monthly_attendance_sheet.js L146–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L146-L157) `<module>`; [monthly_attendance_sheet.js L188–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L188-L204) `<module>`; [attendance_count.json L1–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/dashboard_chart/attendance_count/attendance_count.json#L1-L30) `<module>`; [monthly_attendance_sheet.js L5–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L5-L145) `<module>`

---

<a id="h-hr-rpt-162"></a>

### H-HR-RPT-162 · Attendance sheet cell colouring and report roles

`report` · trigger `client` · applies to Attendance · confidence high

In the detailed view the browser colours the day cells: HD/P purple, HD/A orange, P and WFH green, A red, L blue and every other value grey. With `group_by` set, the second column (index 1) is shown in bold and colouring starts after column index 3 instead of 2. The report is defined on Attendance for the roles System Manager, HR User and HR Manager. The colouring applies only when `summarized_view` is off; the summarized view has no day colouring. Holidays and weekly offs fall in the grey group.

**Evidence** [monthly_attendance_sheet.js L158–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L158-L181) `<module>`; [monthly_attendance_sheet.json L16–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.json#L16-L29) `<module>`; [monthly_attendance_sheet.js L158–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.js#L158-L181) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-163"></a>

### H-HR-RPT-163 · Monthly Attendance Sheet run

`report` · trigger `report:Monthly Attendance Sheet` · applies to Attendance, Company · confidence high

After the filter checks, the companies searched are the chosen `company` plus, when `include_company_descendants` is on, the descendants of that company that the user may list. The attendance map (rule [H-HR-RPT-174](/kb/rules/h-hr-rpt-2/#h-hr-rpt-174)) is built first: when it is empty a non-blocking orange alert is shown and no columns, rows or chart are returned. Otherwise columns and rows are built; when there is no row, a second orange alert is shown and only the columns are returned. The status legend is returned only in the detailed view (blank text in the summarised view) and the chart is built from the attendance map in both views.

**Refused when**

- Not a refusal: an alert says no attendance records were found.
- Not a refusal: an alert says no records match the criteria.

**Edge cases**

- An employee with no attendance at all is never enough to produce a report: if nobody has attendance in the period, the sheet is empty even though holidays exist.

**Evidence** [monthly_attendance_sheet.py L60–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L60-L80) `execute`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`

**Tests cited** `TestMonthlyAttendanceSheet.test_monthly_attendance_sheet_report`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-hr-rpt-164"></a>

### H-HR-RPT-164 · Company directory

`report` · trigger `api:hrms.hr.page.organizational_chart.organizational_chart.get_directory;client` · applies to Employee · confidence high

The directory returns all Active employees of the company in tree order (`lft`), each with the card (rule [H-HR-RPT-087](/kb/rules/h-hr-rpt-1/#h-hr-rpt-087)), the manager id, a `new_joiner` flag and a celebration (rule [H-HR-RPT-246](/kb/rules/h-hr-rpt-2/#h-hr-rpt-246)). `new_joiner` is true when the joining date is later than today minus 30 days; the date itself is not sent. Email permission and leave status are computed for all of them at once. The chart access check runs first. Because the comparison only requires a date after the cut-off, a joining date in the future also counts as new. The manager id is the stored `reports_to`, whether or not that manager is Active.

**Settings**

- HR Settings `send_birthday_reminders` and `send_work_anniversary_reminders` enable the celebrations.

**Refused when**

- The user may not see the chart of the company (chart access rule).

**Evidence** [organizational_chart.py L156–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L156-L183) `get_directory`; [organizational_chart.py L24–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L24-L36) `<module>`; [organizational_chart.py L39–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/organizational_chart/organizational_chart.py#L39-L56) `check_access`

**Tests cited** `TestOrganizationalChart.test_get_directory`

---

<a id="h-hr-rpt-165"></a>

### H-HR-RPT-165 · Attendance sheet columns

`report` · trigger `called-by:execute; called-by:set_defaults_for_summarized_view` · applies to Attendance · confidence high

With `group_by` set, the first column is the grouping field (a link to Branch, Employee Grade for Grade, Department or Designation); then come employee and employee name. The summarised view adds Total Present, Total Leaves, Total Absent, Total Holidays and Unmarked Days, one column per Leave Type (rule [H-HR-RPT-166](/kb/rules/h-hr-rpt-2/#h-hr-rpt-166)), and Total Late Entries and Total Early Exits, all of type Float. The detailed view instead adds a Shift column and one column per date of the period (rule [H-HR-RPT-252](/kb/rules/h-hr-rpt-2/#h-hr-rpt-252)).

**Evidence** [monthly_attendance_sheet.py L108–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/monthly_attendance_sheet/monthly_attendance_sheet.py#L108-L188) `get_columns`

**Tests cited** `TestMonthlyAttendanceSheet.test_summarized_view`

**Audit** round 3 (after the re-read): faithful

---
