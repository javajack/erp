---
title: "H-ATTEND: rules 241 to 362"
description: "Rule catalogue for Attendance, shifts, check-ins and overtime, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Attendance, shifts, check-ins and overtime](/kb/hr/h-attend/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-attend-241"></a>

### H-ATTEND-241 · Employee Attendance Tool fields from Unmarked Employees HTML through Status for Other Half

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Unmarked Employees HTML (`unmarked_employees_html`) is an HTML control (read-only). Horizontal Break (`horizontal_break`) is an HTML control. Half Day Marked Employee Header (`half_day_marked_employee_header`) is an HTML control. Status for Other Half (`half_day_status`) is a selection from Present, Absent.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L128–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L128-L133) `<module>`; [employee_attendance_tool.json L173–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L173-L178) `<module>`; [employee_attendance_tool.json L167–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L167-L172) `<module>`; [employee_attendance_tool.json L139–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L139-L144) `<module>`

---

<a id="h-attend-242"></a>

### H-ATTEND-242 · Employee Attendance Tool Employees on Half Day HTML field

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Employees on Half Day HTML (`half_marked_employees_html`) is an HTML control.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L134–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L134-L138) `<module>`

---

<a id="h-attend-243"></a>

### H-ATTEND-243 · Employee Attendance Tool Marked Attendance field

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Marked Attendance (`marked_attendance_section`) is a section. The form shows `marked_attendance_section` when `date` is truthy.

**Conditions**

- The form shows `marked_attendance_section` when `date` is truthy.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L60-L66) `<module>`

---

<a id="h-attend-244"></a>

### H-ATTEND-244 · Employee Attendance Tool Marked Attendance HTML field

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Marked Attendance HTML (`marked_attendance_html`) is an HTML control.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L67–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L67-L71) `<module>`

---

<a id="h-attend-245"></a>

### H-ATTEND-245 · Employee Attendance Tool role grants

`permission` · trigger `permission check` · applies to Employee Attendance Tool · confidence high

At permission level 0, Employee Attendance Tool grants create, read, write rights to HR Manager. No other role is listed, so HR User and System Manager get no access from this definition.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L197–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L197-L209) `<module>`; [employee_attendance_tool.json L194–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L194-L197) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-246"></a>

### H-ATTEND-246 · Employee Checkin identity and lifecycle

`naming` · trigger `before_insert` · applies to Employee Checkin · confidence high

Employee Checkin is a document without submission. Use the series expression `EMP-CKIN-.MM.-.YYYY.-.######`. The definition enables import, change tracking. Default ordering uses `creation` ascending.

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L1–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L1-L34) `<module>`; [employee_checkin.json L184–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L184-L291) `<module>`

---

<a id="h-attend-247"></a>

### H-ATTEND-247 · Employee Checkin fields from Employee through Shift

`data-model` · trigger `document metadata` · applies to Employee Checkin · confidence high

On Employee Checkin, Employee (`employee`) is a link to Employee (required). Employee Name (`employee_name`) is a Data field (read-only, fetched from `employee.employee_name`). Log Type (`log_type`) is a selection from blank, IN, OUT. Shift (`shift`) is a link to Shift Type (read-only).

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L36–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L36-L44) `<module>`; [employee_checkin.json L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L45-L52) `<module>`; [employee_checkin.json L53–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L53-L59) `<module>`; [employee_checkin.json L60–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L60-L67) `<module>`

---

<a id="h-attend-248"></a>

### H-ATTEND-248 · Employee Checkin Overtime Type field

`data-model` · trigger `document metadata` · applies to Employee Checkin · confidence high

On Employee Checkin, Overtime Type (`overtime_type`) is a link to Overtime Type (hidden).

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L180–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L180-L186) `<module>`

---

<a id="h-attend-249"></a>

### H-ATTEND-249 · Employee Checkin Time field

`data-model` · trigger `document metadata` · applies to Employee Checkin · confidence high

On Employee Checkin, Time (`time`) is a Datetime field (required, permission level 1, default `Now`). The form makes `time` read-only when `attendance` is truthy.

**Conditions**

- The form makes `time` read-only when `attendance` is truthy.

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L72–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L72-L81) `<module>`

---

<a id="h-attend-250"></a>

### H-ATTEND-250 · Employee Checkin fields from Location / Device ID through Latitude

`data-model` · trigger `document metadata` · applies to Employee Checkin · confidence high

On Employee Checkin, Location / Device ID (`device_id`) is a Data field. Skip Auto Attendance (`skip_auto_attendance`) is a checkbox (default `0`). Attendance Marked (`attendance`) is a link to Attendance (read-only). Latitude (`latitude`) is a Float field (read-only, precision 7).

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L82–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L82-L86) `<module>`; [employee_checkin.json L87–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L87-L92) `<module>`; [employee_checkin.json L93–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L93-L99) `<module>`; [employee_checkin.json L144–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L144-L150) `<module>`

---

<a id="h-attend-251"></a>

### H-ATTEND-251 · Employee Checkin fields from Longitude through Shift Start

`data-model` · trigger `document metadata` · applies to Employee Checkin · confidence high

On Employee Checkin, Longitude (`longitude`) is a Float field (read-only, precision 7). Fetch Geolocation (`fetch_geolocation`) is a Button field. Geolocation (`geolocation`) is a Geolocation field (read-only). Shift Start (`shift_start`) is a Datetime field (hidden).

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L151–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L151-L157) `<module>`; [employee_checkin.json L167–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L167-L171) `<module>`; [employee_checkin.json L129–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L129-L134) `<module>`; [employee_checkin.json L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L100-L105) `<module>`

---

<a id="h-attend-252"></a>

### H-ATTEND-252 · Employee Checkin fields from Shift End through Shift Actual End

`data-model` · trigger `document metadata` · applies to Employee Checkin · confidence high

On Employee Checkin, Shift End (`shift_end`) is a Datetime field (hidden). Off-shift (`offshift`) is a checkbox (read-only, hidden, default `0`). Shift Actual Start (`shift_actual_start`) is a Datetime field (hidden). Shift Actual End (`shift_actual_end`) is a Datetime field (hidden).

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L106–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L106-L111) `<module>`; [employee_checkin.json L172–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L172-L179) `<module>`; [employee_checkin.json L112–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L112-L117) `<module>`; [employee_checkin.json L118–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L118-L123) `<module>`

---

<a id="h-attend-253"></a>

### H-ATTEND-253 · Employee Checkin role grants

`permission` · trigger `permission check` · applies to Employee Checkin · confidence high

At permission level 0, Employee Checkin grants create, delete, email, export, import, print, read, report, share, write rights to System Manager and HR Manager and HR User. At permission level 0, Employee Checkin grants create, delete, read, write rights to Employee. At permission level 1, Employee Checkin grants delete, email, export, print, read, report, share, write rights to System Manager and HR Manager and HR User. At permission level 1, Employee Checkin grants read rights to Employee.

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L196–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L196-L291) `<module>`; [employee_checkin.json L192–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L192-L196) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-254"></a>

### H-ATTEND-254 · Overtime Details identity and lifecycle

`data-model` · trigger `document metadata` · applies to Overtime Details · confidence high

Overtime Details is an editable child table.  The definition enables renaming. Default ordering uses `creation` descending.

**Evidence** [overtime_details.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.py#L8-L8) `OvertimeDetails`; [overtime_details.json L1–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L1-L16) `<module>`; [overtime_details.json L66–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L66-L82) `<module>`

---

<a id="h-attend-255"></a>

### H-ATTEND-255 · Overtime Details fields from Reference Document through Overtime Duration

`data-model` · trigger `document metadata` · applies to Overtime Details · confidence high

On Overtime Details, Reference Document (`reference_document`) is a link to Attendance (read-only). Date (`date`) is a Date field (required). Overtime Type (`overtime_type`) is a link to Overtime Type (required). Overtime Duration (`overtime_duration`) is a Float field (required, nonnegative, precision 2).

**Evidence** [overtime_details.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.py#L8-L8) `OvertimeDetails`; [overtime_details.json L18–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L18-L25) `<module>`; [overtime_details.json L26–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L26-L32) `<module>`; [overtime_details.json L37–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L37-L44) `<module>`; [overtime_details.json L45–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L45-L53) `<module>`

---

<a id="h-attend-256"></a>

### H-ATTEND-256 · Overtime Details fields from Standard Working Hours through Maximum Overtime Hours Allowed

`data-model` · trigger `document metadata` · applies to Overtime Details · confidence high

On Overtime Details, Standard Working Hours (`standard_working_hours`) is a Float field (required, nonnegative). Maximum Overtime Hours Allowed (`maximum_overtime_hours_allowed`) is a Float field (read-only, fetched from `overtime_type.maximum_overtime_hours_allowed`).

**Evidence** [overtime_details.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.py#L8-L8) `OvertimeDetails`; [overtime_details.json L61–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L61-L67) `<module>`; [overtime_details.json L54–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L54-L60) `<module>`

---

<a id="h-attend-257"></a>

### H-ATTEND-257 · Overtime Details role grants

`permission` · trigger `permission check` · applies to Overtime Details · confidence high

Overtime Details declares no independent role permissions for its child rows.

**Evidence** [overtime_details.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.py#L8-L8) `OvertimeDetails`; [overtime_details.json L77–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L77-L82) `<module>`; [overtime_details.json L74–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_details/overtime_details.json#L74-L77) `<module>`

---

<a id="h-attend-258"></a>

### H-ATTEND-258 · Overtime Salary Component identity and lifecycle

`data-model` · trigger `document metadata` · applies to Overtime Salary Component · confidence high

Overtime Salary Component is an editable child table.  The definition enables renaming. Default ordering uses `creation` descending.

**Evidence** [overtime_salary_component.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.py#L8-L8) `OvertimeSalaryComponent`; [overtime_salary_component.json L1–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.json#L1-L10) `<module>`; [overtime_salary_component.json L18–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.json#L18-L33) `<module>`

---

<a id="h-attend-259"></a>

### H-ATTEND-259 · Overtime Salary Component Salary Component field

`data-model` · trigger `document metadata` · applies to Overtime Salary Component · confidence high

On Overtime Salary Component, Salary Component (`salary_component`) is a link to Salary Component (required).

**Evidence** [overtime_salary_component.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.py#L8-L8) `OvertimeSalaryComponent`; [overtime_salary_component.json L12–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.json#L12-L19) `<module>`

---

<a id="h-attend-260"></a>

### H-ATTEND-260 · Overtime Salary Component role grants

`permission` · trigger `permission check` · applies to Overtime Salary Component · confidence high

Overtime Salary Component declares no independent role permissions for its child rows.

**Evidence** [overtime_salary_component.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.py#L8-L8) `OvertimeSalaryComponent`; [overtime_salary_component.json L29–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.json#L29-L33) `<module>`; [overtime_salary_component.json L26–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_salary_component/overtime_salary_component.json#L26-L29) `<module>`

---

<a id="h-attend-261"></a>

### H-ATTEND-261 · Overtime Slip identity and lifecycle

`naming` · trigger `before_insert` · applies to Overtime Slip · confidence high

Overtime Slip is a submittable document. Use the series expression `HR-OT-SLIP-.#####`. The definition enables import, renaming. Default ordering uses `creation` descending. The related Additional Salary list uses `ref_docname` as the link.

**Evidence** [overtime_slip.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L21-L21) `OvertimeSlip`; [overtime_slip.json L1–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L1-L29) `<module>`; [overtime_slip.json L151–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L151-L222) `<module>`

---

<a id="h-attend-262"></a>

### H-ATTEND-262 · Overtime Slip fields from Posting Date through Company

`data-model` · trigger `document metadata` · applies to Overtime Slip · confidence high

On Overtime Slip, Posting Date (`posting_date`) is a Date field (required, default `Today`). Employee (`employee`) is a link to Employee (required). Employee Name (`employee_name`) is a Data field (fetched from `employee.employee_name`). Company (`company`) is a link to Company (required, fetched from `employee.company`).

**Evidence** [overtime_slip.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L21-L21) `OvertimeSlip`; [overtime_slip.json L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L45-L52) `<module>`; [overtime_slip.json L53–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L53-L60) `<module>`; [overtime_slip.json L61–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L61-L66) `<module>`; [overtime_slip.json L78–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L78-L85) `<module>`

---

<a id="h-attend-263"></a>

### H-ATTEND-263 · Overtime Slip fields from Department through End Date

`data-model` · trigger `document metadata` · applies to Overtime Slip · confidence high

On Overtime Slip, Department (`department`) is a link to Department (fetched from `employee.department`). Amended From (`amended_from`) is a link to Overtime Slip (read-only, excluded from copying, hidden in print). Start Date (`start_date`) is a Date field (required). End Date (`end_date`) is a Date field (required).

**Evidence** [overtime_slip.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L21-L21) `OvertimeSlip`; [overtime_slip.json L71–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L71-L77) `<module>`; [overtime_slip.json L35–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L35-L44) `<module>`; [overtime_slip.json L120–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L120-L125) `<module>`; [overtime_slip.json L126–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L126-L131) `<module>`

---

<a id="h-attend-264"></a>

### H-ATTEND-264 · Overtime Slip fields from Salary Slip through Total Overtime Duration

`data-model` · trigger `document metadata` · applies to Overtime Slip · confidence high

On Overtime Slip, Salary Slip (`salary_slip`) is a link to Salary Slip (read-only, editable after submission at the schema level, exempt from user permission filters). Total Overtime Duration (`total_overtime_duration`) is a Float field (read-only).

**Evidence** [overtime_slip.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L21-L21) `OvertimeSlip`; [overtime_slip.json L111–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L111-L119) `<module>`; [overtime_slip.json L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L105-L110) `<module>`

---

<a id="h-attend-265"></a>

### H-ATTEND-265 · Overtime Slip Payroll Entry field

`data-model` · trigger `document metadata` · applies to Overtime Slip · confidence high

On Overtime Slip, Payroll Entry (`payroll_entry`) is a link to Payroll Entry (read-only). The form shows `payroll_entry` when `payroll_entry` is truthy.

**Conditions**

- The form shows `payroll_entry` when `payroll_entry` is truthy.

**Evidence** [overtime_slip.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L21-L21) `OvertimeSlip`; [overtime_slip.json L132–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L132-L139) `<module>`

---

<a id="h-attend-266"></a>

### H-ATTEND-266 · Overtime Slip fields from Submitted via Payroll Entry through Overtime Details

`data-model` · trigger `document metadata` · applies to Overtime Slip · confidence high

On Overtime Slip, Submitted via Payroll Entry (`submitted_via_payroll_entry`) is a checkbox (hidden, default `0`). Overtime Details (`overtime_details`) is a table of Overtime Details (required).

**Evidence** [overtime_slip.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L21-L21) `OvertimeSlip`; [overtime_slip.json L140–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L140-L146) `<module>`; [overtime_slip.json L98–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L98-L104) `<module>`

---

<a id="h-attend-267"></a>

### H-ATTEND-267 · Overtime Slip role grants

`permission` · trigger `permission check` · applies to Overtime Slip · confidence high

At permission level 0, Overtime Slip grants create, delete, email, export, print, read, report, share, submit, write rights to System Manager. At permission level 0, Overtime Slip grants create, email, export, print, read, report, share, write rights to Employee. At permission level 0, Overtime Slip grants cancel, create, delete, email, export, print, read, report, share, submit, write rights to HR User and Leave Approver. No role row grants amend, and the System Manager row grants submit but not cancel.

**Evidence** [overtime_slip.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L21-L21) `OvertimeSlip`; [overtime_slip.json L163–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L163-L222) `<module>`; [overtime_slip.json L159–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L159-L163) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-268"></a>

### H-ATTEND-268 · Overtime Type identity and lifecycle

`naming` · trigger `before_insert` · applies to Overtime Type · confidence high

Overtime Type is a document without submission. Prompt for a name. The definition enables import, renaming. Default ordering uses `creation` descending.

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L1–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L1-L27) `<module>`; [overtime_type.json L132–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L132-L173) `<module>`

---

<a id="h-attend-269"></a>

### H-ATTEND-269 · Overtime Type fields from Maximum Overtime Hours Allowed Per Day through Overtime Amount Calculation

`data-model` · trigger `document metadata` · applies to Overtime Type · confidence high

On Overtime Type, Maximum Overtime Hours Allowed Per Day (`maximum_overtime_hours_allowed`) is a Float field (nonnegative). Overtime Salary Component (`overtime_salary_component`) is a link to Salary Component (required). Overtime Amount Calculation (`overtime_calculation_method`) is a selection from Salary Component Based, Fixed Hourly Rate (default `Salary Component Based`).

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L52–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L52-L57) `<module>`; [overtime_type.json L34–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L34-L42) `<module>`; [overtime_type.json L122–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L122-L129) `<module>`

---

<a id="h-attend-270"></a>

### H-ATTEND-270 · Overtime Type Applicable Salary Components field

`data-model` · trigger `document metadata` · applies to Overtime Type · confidence high

On Overtime Type, Applicable Salary Components (`applicable_salary_component`) is a multi-select table of Overtime Salary Component. The form shows and requires `applicable_salary_component` when `overtime_calculation_method` equals "Salary Component Based".

**Conditions**

- The form shows and requires `applicable_salary_component` when `overtime_calculation_method` equals "Salary Component Based".

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L43–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L43-L51) `<module>`

---

<a id="h-attend-271"></a>

### H-ATTEND-271 · Overtime Type Hourly Rate field

`data-model` · trigger `document metadata` · applies to Overtime Type · confidence high

On Overtime Type, Hourly Rate (`hourly_rate`) is a Currency field (nonnegative). The form shows and requires `hourly_rate` when `overtime_calculation_method` equals "Fixed Hourly Rate".

**Conditions**

- The form shows and requires `hourly_rate` when `overtime_calculation_method` equals "Fixed Hourly Rate".

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L106–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L106-L113) `<module>`

---

<a id="h-attend-272"></a>

### H-ATTEND-272 · Overtime Type fields from Standard Multiplier through Apply for Public Holiday

`data-model` · trigger `document metadata` · applies to Overtime Type · confidence high

On Overtime Type, Standard Multiplier (`standard_multiplier`) is a Float field (required, nonnegative). Apply for Public Holiday (`applicable_for_public_holiday`) is a checkbox (default `0`).

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L64–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L64-L70) `<module>`; [overtime_type.json L87–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L87-L93) `<module>`

---

<a id="h-attend-273"></a>

### H-ATTEND-273 · Overtime Type Public Holiday Multiplier field

`data-model` · trigger `document metadata` · applies to Overtime Type · confidence high

On Overtime Type, Public Holiday Multiplier (`public_holiday_multiplier`) is a Float field (nonnegative). The form shows and requires `public_holiday_multiplier` when `applicable_for_public_holiday` equals 1.

**Conditions**

- The form shows and requires `public_holiday_multiplier` when `applicable_for_public_holiday` equals 1.

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L94–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L94-L101) `<module>`

---

<a id="h-attend-274"></a>

### H-ATTEND-274 · Overtime Type Apply for Weekend field

`data-model` · trigger `document metadata` · applies to Overtime Type · confidence high

On Overtime Type, Apply for Weekend (`applicable_for_weekend`) is a checkbox (required, default `0`).

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L71–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L71-L78) `<module>`

---

<a id="h-attend-275"></a>

### H-ATTEND-275 · Overtime Type Weekend Multiplier field

`data-model` · trigger `document metadata` · applies to Overtime Type · confidence high

On Overtime Type, Weekend Multiplier (`weekend_multiplier`) is a Float field (nonnegative). The form shows and requires `weekend_multiplier` when `applicable_for_weekend` equals 1.

**Conditions**

- The form shows and requires `weekend_multiplier` when `applicable_for_weekend` equals 1.

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L79–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L79-L86) `<module>`

---

<a id="h-attend-276"></a>

### H-ATTEND-276 · Overtime Type role grants

`permission` · trigger `permission check` · applies to Overtime Type · confidence high

At permission level 0, Overtime Type grants create, delete, email, export, print, read, report, share, write rights to System Manager. At permission level 0, Overtime Type grants create, delete, read, write rights to HR Manager. At permission level 0, Overtime Type grants select rights to HR User.

**Evidence** [overtime_type.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L9-L9) `OvertimeType`; [overtime_type.json L144–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L144-L173) `<module>`; [overtime_type.json L140–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.json#L140-L144) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-277"></a>

### H-ATTEND-277 · Shift Assignment identity and lifecycle

`naming` · trigger `before_insert` · applies to Shift Assignment · confidence high

Shift Assignment is a submittable document. Use the series expression `HR-SHA-.YY.-.MM.-.#####`. The definition enables import, change tracking. Default ordering uses `creation` descending.

**Evidence** [shift_assignment.py L25–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L25-L25) `ShiftAssignment`; [shift_assignment.json L1–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L1-L28) `<module>`; [shift_assignment.json L146–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L146-L202) `<module>`

---

<a id="h-attend-278"></a>

### H-ATTEND-278 · Shift Assignment fields from Employee through Department

`data-model` · trigger `document metadata` · applies to Shift Assignment · confidence high

On Shift Assignment, Employee (`employee`) is a link to Employee (required). Employee Name (`employee_name`) is a Data field (read-only, fetched from `employee.employee_name`). Company (`company`) is a link to Company (required, fetched from `employee.company`). Department (`department`) is a link to Department (read-only, fetched from `employee.department`).

**Evidence** [shift_assignment.py L25–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L25-L25) `ShiftAssignment`; [shift_assignment.json L30–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L30-L38) `<module>`; [shift_assignment.json L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L39-L45) `<module>`; [shift_assignment.json L68–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L68-L75) `<module>`; [shift_assignment.json L46–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L46-L53) `<module>`

---

<a id="h-attend-279"></a>

### H-ATTEND-279 · Shift Assignment fields from Shift Type through Overtime Type

`data-model` · trigger `document metadata` · applies to Shift Assignment · confidence high

On Shift Assignment, Shift Type (`shift_type`) is a link to Shift Type (required). Shift Location (`shift_location`) is a link to Shift Location. Status (`status`) is a selection from Active, Inactive (editable after submission at the schema level, default `Active`). Overtime Type (`overtime_type`) is a link to Overtime Type (fetched from `shift_type.overtime_type` only when empty).

**Evidence** [shift_assignment.py L25–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L25-L25) `ShiftAssignment`; [shift_assignment.json L54–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L54-L63) `<module>`; [shift_assignment.json L123–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L123-L128) `<module>`; [shift_assignment.json L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L105-L112) `<module>`; [shift_assignment.json L140–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L140-L147) `<module>`

---

<a id="h-attend-280"></a>

### H-ATTEND-280 · Shift Assignment fields from Start Date through Shift Schedule Assignment

`data-model` · trigger `document metadata` · applies to Shift Assignment · confidence high

On Shift Assignment, Start Date (`start_date`) is a Date field (required). End Date (`end_date`) is a Date field (editable after submission at the schema level). Shift Request (`shift_request`) is a link to Shift Request (read-only). Shift Schedule Assignment (`shift_schedule_assignment`) is a link to Shift Schedule Assignment (read-only).

**Evidence** [shift_assignment.py L25–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L25-L25) `ShiftAssignment`; [shift_assignment.json L92–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L92-L98) `<module>`; [shift_assignment.json L99–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L99-L104) `<module>`; [shift_assignment.json L76–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L76-L82) `<module>`; [shift_assignment.json L133–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L133-L139) `<module>`

---

<a id="h-attend-281"></a>

### H-ATTEND-281 · Shift Assignment Amended From field

`data-model` · trigger `document metadata` · applies to Shift Assignment · confidence high

On Shift Assignment, Amended From (`amended_from`) is a link to Shift Assignment (read-only, excluded from copying, hidden in print).

**Evidence** [shift_assignment.py L25–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L25-L25) `ShiftAssignment`; [shift_assignment.json L83–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L83-L91) `<module>`

---

<a id="h-attend-282"></a>

### H-ATTEND-282 · Shift Assignment role grants

`permission` · trigger `permission check` · applies to Shift Assignment · confidence high

At permission level 0, Shift Assignment grants email, export, print, read, report, share rights to Employee. At permission level 0, Shift Assignment grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write rights to HR Manager. At permission level 0, Shift Assignment grants create, email, export, print, read, report, share, submit, write rights to HR User. There is no System Manager row, and the HR User row has no cancel, amend or delete right.

**Evidence** [shift_assignment.py L25–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L25-L25) `ShiftAssignment`; [shift_assignment.json L158–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L158-L202) `<module>`; [shift_assignment.json L154–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L154-L158) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-283"></a>

### H-ATTEND-283 · Shift Assignment Tool identity and lifecycle

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

Shift Assignment Tool is a singleton.  The definition enables copying, renaming. Default ordering uses `modified` descending.

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L1–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L1-L38) `<module>`; [shift_assignment_tool.json L208–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L208-L233) `<module>`

---

<a id="h-attend-284"></a>

### H-ATTEND-284 · Shift Assignment Tool fields from Action through Company

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Action (`action`) is a selection from Assign Shift, Assign Shift Schedule, Process Shift Requests (required, default `Assign Shift`). Company (`company`) is a link to Company (required).

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L40–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L40-L48) `<module>`; [shift_assignment_tool.json L53–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L53-L60) `<module>`

---

<a id="h-attend-285"></a>

### H-ATTEND-285 · Shift Assignment Tool Shift Assignment Details field

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Shift Assignment Details (`shift_assignment_details_section`) is a section. The form shows `shift_assignment_details_section` when `action` equals "Assign Shift" or `action` equals "Assign Shift Schedule".

**Conditions**

- The form shows `shift_assignment_details_section` when `action` equals "Assign Shift" or `action` equals "Assign Shift Schedule".

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L178–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L178-L183) `<module>`

---

<a id="h-attend-286"></a>

### H-ATTEND-286 · Shift Assignment Tool Shift Type field

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Shift Type (`shift_type`) is a link to Shift Type. The form shows and requires `shift_type` when `action` equals "Assign Shift".

**Conditions**

- The form shows and requires `shift_type` when `action` equals "Assign Shift".

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L61–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L61-L69) `<module>`

---

<a id="h-attend-287"></a>

### H-ATTEND-287 · Shift Assignment Tool Shift Schedule field

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Shift Schedule (`shift_schedule`) is a link to Shift Schedule. The form shows and requires `shift_schedule` when `action` equals "Assign Shift Schedule".

**Conditions**

- The form shows and requires `shift_schedule` when `action` equals "Assign Shift Schedule".

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L201–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L201-L208) `<module>`

---

<a id="h-attend-288"></a>

### H-ATTEND-288 · Shift Assignment Tool fields from Shift Location through Status

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Shift Location (`shift_location`) is a link to Shift Location. Status (`status`) is a selection from Active, Inactive (default `Active`).

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L195–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L195-L200) `<module>`; [shift_assignment_tool.json L70–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L70-L77) `<module>`

---

<a id="h-attend-289"></a>

### H-ATTEND-289 · Shift Assignment Tool Start Date field

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Start Date (`start_date`) is a Date field. The form makes `start_date` required when `action` equals "Assign Shift" or `action` equals "Assign Shift Schedule".

**Conditions**

- The form makes `start_date` required when `action` equals "Assign Shift" or `action` equals "Assign Shift Schedule".

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L82–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L82-L88) `<module>`

---

<a id="h-attend-290"></a>

### H-ATTEND-290 · Shift Assignment Tool End Date field

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, End Date (`end_date`) is a Date field.

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L89–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L89-L93) `<module>`

---

<a id="h-attend-291"></a>

### H-ATTEND-291 · Shift Assignment Tool Shift Request Filters field

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Shift Request Filters (`shift_request_filters_section`) is a section. The form shows `shift_request_filters_section` when `action` equals "Process Shift Requests".

**Conditions**

- The form shows `shift_request_filters_section` when `action` equals "Process Shift Requests".

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L172–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L172-L177) `<module>`

---

<a id="h-attend-292"></a>

### H-ATTEND-292 · Shift Assignment Tool fields from Shift Type through To Date

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Shift Type (`shift_type_filter`) is a link to Shift Type. Approver (`approver`) is a link to User. From Date (`from_date`) is a Date field. To Date (`to_date`) is a Date field.

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L144–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L144-L149) `<module>`; [shift_assignment_tool.json L150–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L150-L155) `<module>`; [shift_assignment_tool.json L160–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L160-L165) `<module>`; [shift_assignment_tool.json L166–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L166-L171) `<module>`

---

<a id="h-attend-293"></a>

### H-ATTEND-293 · Shift Assignment Tool fields from Branch through Employee Grade

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Branch (`branch`) is a link to Branch. Department (`department`) is a link to Department. Designation (`designation`) is a link to Designation. Employee Grade (`grade`) is a link to Employee Grade.

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L100-L105) `<module>`; [shift_assignment_tool.json L106–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L106-L111) `<module>`; [shift_assignment_tool.json L112–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L112-L117) `<module>`; [shift_assignment_tool.json L184–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L184-L189) `<module>`

---

<a id="h-attend-294"></a>

### H-ATTEND-294 · Shift Assignment Tool fields from Employment Type through Employees HTML

`data-model` · trigger `document metadata` · applies to Shift Assignment Tool · confidence high

On Shift Assignment Tool, Employment Type (`employment_type`) is a link to Employment Type. Filter List (`filter_list`) is an HTML control. Employees HTML (`employees_html`) is an HTML control.

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L122–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L122-L127) `<module>`; [shift_assignment_tool.json L134–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L134-L138) `<module>`; [shift_assignment_tool.json L139–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L139-L143) `<module>`

---

<a id="h-attend-295"></a>

### H-ATTEND-295 · Shift Assignment Tool role grants

`permission` · trigger `permission check` · applies to Shift Assignment Tool · confidence high

At permission level 0, Shift Assignment Tool grants create, email, print, read, share, write rights to HR User. No other role is listed, so HR Manager and System Manager get no access from this definition.

**Evidence** [shift_assignment_tool.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L18-L18) `ShiftAssignmentTool`; [shift_assignment_tool.json L219–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L219-L233) `<module>`; [shift_assignment_tool.json L216–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L216-L219) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-296"></a>

### H-ATTEND-296 · Shift Location identity and lifecycle

`naming` · trigger `before_insert` · applies to Shift Location · confidence high

Shift Location is a document without submission. Use the unique location name (`location_name`) as the identifier. The definition enables import, renaming, quick entry. Default ordering uses `creation` descending. The related Shift Assignment list uses `shift_location` as the link.

**Evidence** [shift_location.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L10-L10) `ShiftLocation`; [shift_location.json L1–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L1-L19) `<module>`; [shift_location.json L68–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L68-L131) `<module>`; [shift_location.json L20–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L20-L42) `<module>`

---

<a id="h-attend-297"></a>

### H-ATTEND-297 · Shift Location fields from Location Name through Longitude

`data-model` · trigger `document metadata` · applies to Shift Location · confidence high

On Shift Location, Location Name (`location_name`) is a Data field (required, unique). Checkin Radius (`checkin_radius`) is an Int field (nonnegative). Latitude (`latitude`) is a Float field (precision 7). Longitude (`longitude`) is a Float field (precision 7).

**Evidence** [shift_location.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L10-L10) `ShiftLocation`; [shift_location.json L21–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L21-L28) `<module>`; [shift_location.json L29–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L29-L35) `<module>`; [shift_location.json L55–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L55-L60) `<module>`; [shift_location.json L40–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L40-L45) `<module>`

---

<a id="h-attend-298"></a>

### H-ATTEND-298 · Shift Location fields from Fetch Geolocation through Geolocation

`data-model` · trigger `document metadata` · applies to Shift Location · confidence high

On Shift Location, Fetch Geolocation (`fetch_geolocation`) is a Button field. Geolocation (`geolocation`) is a Geolocation field.

**Evidence** [shift_location.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L10-L10) `ShiftLocation`; [shift_location.json L61–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L61-L65) `<module>`; [shift_location.json L50–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L50-L54) `<module>`

---

<a id="h-attend-299"></a>

### H-ATTEND-299 · Shift Location role grants

`permission` · trigger `permission check` · applies to Shift Location · confidence high

At permission level 0, Shift Location grants create, delete, email, export, print, read, report, share, write rights to System Manager and HR Manager and HR User. At permission level 0, Shift Location grants email, export, print, read, report, share rights to Employee.

**Evidence** [shift_location.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L10-L10) `ShiftLocation`; [shift_location.json L80–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L80-L131) `<module>`; [shift_location.json L76–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.json#L76-L80) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-300"></a>

### H-ATTEND-300 · Shift Request identity and lifecycle

`naming` · trigger `before_insert` · applies to Shift Request · confidence high

Shift Request is a submittable document. Use the series expression `HR-SHR-.YY.-.MM.-.#####`. The definition enables import, change tracking. Default ordering uses `creation` descending.

**Evidence** [shift_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L20-L20) `ShiftRequest`; [shift_request.json L1–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L1-L22) `<module>`; [shift_request.json L102–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L102-L158) `<module>`

---

<a id="h-attend-301"></a>

### H-ATTEND-301 · Shift Request fields from Shift Type through Department

`data-model` · trigger `document metadata` · applies to Shift Request · confidence high

On Shift Request, Shift Type (`shift_type`) is a link to Shift Type (required). Employee (`employee`) is a link to Employee (required). Employee Name (`employee_name`) is a Data field (read-only, fetched from `employee.employee_name`). Department (`department`) is a link to Department (read-only, fetched from `employee.department`).

**Evidence** [shift_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L20-L20) `ShiftRequest`; [shift_request.json L24–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L24-L31) `<module>`; [shift_request.json L32–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L32-L39) `<module>`; [shift_request.json L40–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L40-L46) `<module>`; [shift_request.json L47–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L47-L54) `<module>`

---

<a id="h-attend-302"></a>

### H-ATTEND-302 · Shift Request fields from Status through From Date

`data-model` · trigger `document metadata` · applies to Shift Request · confidence high

On Shift Request, Status (`status`) is a selection from Draft, Approved, Rejected (required, default `Draft`). Company (`company`) is a link to Company (required). Approver (`approver`) is a link to User (required, fetched from `employee.shift_request_approver` only when empty). From Date (`from_date`) is a Date field (required).

**Evidence** [shift_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L20-L20) `ShiftRequest`; [shift_request.json L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L87-L94) `<module>`; [shift_request.json L59–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L59-L66) `<module>`; [shift_request.json L95–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L95-L103) `<module>`; [shift_request.json L67–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L67-L72) `<module>`

---

<a id="h-attend-303"></a>

### H-ATTEND-303 · Shift Request fields from To Date through Amended From

`data-model` · trigger `document metadata` · applies to Shift Request · confidence high

On Shift Request, To Date (`to_date`) is a Date field. Amended From (`amended_from`) is a link to Shift Request (read-only, excluded from copying, hidden in print).

**Evidence** [shift_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L20-L20) `ShiftRequest`; [shift_request.json L73–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L73-L77) `<module>`; [shift_request.json L78–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L78-L86) `<module>`

---

<a id="h-attend-304"></a>

### H-ATTEND-304 · Shift Request role grants

`permission` · trigger `permission check` · applies to Shift Request · confidence high

At permission level 0, Shift Request grants create, email, export, print, read, report, share, write rights to Employee. At permission level 0, Shift Request grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write rights to HR Manager. At permission level 0, Shift Request grants create, email, export, print, read, report, share, submit, write rights to HR User.

**Evidence** [shift_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L20-L20) `ShiftRequest`; [shift_request.json L113–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L113-L158) `<module>`; [shift_request.json L110–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L110-L113) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-305"></a>

### H-ATTEND-305 · Shift Schedule identity and lifecycle

`naming` · trigger `before_insert` · applies to Shift Schedule · confidence high

Shift Schedule is a submittable document. Prompt for a name. The definition enables import, renaming. Default ordering uses `creation` descending. The related Shift Schedule Assignment list uses `shift_schedule` as the link.

**Evidence** [shift_schedule.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L9-L9) `ShiftSchedule`; [shift_schedule.json L1–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L1-L17) `<module>`; [shift_schedule.json L65–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L65-L117) `<module>`

---

<a id="h-attend-306"></a>

### H-ATTEND-306 · Shift Schedule fields from Shift Type through Amended From

`data-model` · trigger `document metadata` · applies to Shift Schedule · confidence high

On Shift Schedule, Shift Type (`shift_type`) is a link to Shift Type (required). Frequency (`frequency`) is a selection from Every Week, Every 2 Weeks, Every 3 Weeks, Every 4 Weeks (required). Repeat On Days (`repeat_on_days`) is a table of Assignment Rule Day (required). Amended From (`amended_from`) is a link to Shift Schedule (read-only, excluded from copying, hidden in print).

**Evidence** [shift_schedule.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L9-L9) `ShiftSchedule`; [shift_schedule.json L42–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L42-L50) `<module>`; [shift_schedule.json L23–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L23-L30) `<module>`; [shift_schedule.json L31–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L31-L37) `<module>`; [shift_schedule.json L51–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L51-L60) `<module>`

---

<a id="h-attend-307"></a>

### H-ATTEND-307 · Shift Schedule role grants

`permission` · trigger `permission check` · applies to Shift Schedule · confidence high

At permission level 0, Shift Schedule grants email, export, print, read, report, share rights to Employee. At permission level 0, Shift Schedule grants create, email, export, print, read, report, share, write rights to HR User. At permission level 0, Shift Schedule grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write rights to HR Manager.

**Evidence** [shift_schedule.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L9-L9) `ShiftSchedule`; [shift_schedule.json L77–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L77-L117) `<module>`; [shift_schedule.json L73–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L73-L77) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-308"></a>

### H-ATTEND-308 · Shift Schedule Assignment identity and lifecycle

`naming` · trigger `before_insert` · applies to Shift Schedule Assignment · confidence high

Shift Schedule Assignment is a document without submission. Use the series expression `HR-SHSA-.YY.-.MM.-.#####`. The definition enables import, change tracking. Default ordering uses `creation` descending. The related Shift Assignment list uses `shift_schedule_assignment` as the link.

**Evidence** [shift_schedule_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L12-L12) `ShiftScheduleAssignment`; [shift_schedule_assignment.json L1–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L1-L22) `<module>`; [shift_schedule_assignment.json L107–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L107-L159) `<module>`

---

<a id="h-attend-309"></a>

### H-ATTEND-309 · Shift Schedule Assignment fields from Employee through Shift Schedule

`data-model` · trigger `document metadata` · applies to Shift Schedule Assignment · confidence high

On Shift Schedule Assignment, Employee (`employee`) is a link to Employee (required). Employee Name (`employee_name`) is a Data field (read-only, fetched from `employee.employee_name`). Company (`company`) is a link to Company (required, read-only, fetched from `employee.company`). Shift Schedule (`shift_schedule`) is a link to Shift Schedule (required).

**Evidence** [shift_schedule_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L12-L12) `ShiftScheduleAssignment`; [shift_schedule_assignment.json L54–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L54-L62) `<module>`; [shift_schedule_assignment.json L63–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L63-L69) `<module>`; [shift_schedule_assignment.json L74–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L74-L83) `<module>`; [shift_schedule_assignment.json L91–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L91-L97) `<module>`

---

<a id="h-attend-310"></a>

### H-ATTEND-310 · Shift Schedule Assignment fields from Shift Location through Enabled

`data-model` · trigger `document metadata` · applies to Shift Schedule Assignment · confidence high

On Shift Schedule Assignment, Shift Location (`shift_location`) is a link to Shift Location. Shift Status (`shift_status`) is a selection from Active, Inactive (default `Active`). Enabled (`enabled`) is a checkbox (default `1`).

**Evidence** [shift_schedule_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L12-L12) `ShiftScheduleAssignment`; [shift_schedule_assignment.json L98–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L98-L103) `<module>`; [shift_schedule_assignment.json L84–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L84-L90) `<module>`; [shift_schedule_assignment.json L33–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L33-L39) `<module>`

---

<a id="h-attend-311"></a>

### H-ATTEND-311 · Shift Schedule Assignment Create Shifts After field

`data-model` · trigger `document metadata` · applies to Shift Schedule Assignment · confidence high

On Shift Schedule Assignment, Create Shifts After (`create_shifts_after`) is a Date field (default `Today`). The form shows and requires `create_shifts_after` when `enabled` is truthy.

**Conditions**

- The form shows and requires `create_shifts_after` when `enabled` is truthy.

**Evidence** [shift_schedule_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L12-L12) `ShiftScheduleAssignment`; [shift_schedule_assignment.json L40–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L40-L48) `<module>`

---

<a id="h-attend-312"></a>

### H-ATTEND-312 · Shift Schedule Assignment role grants

`permission` · trigger `permission check` · applies to Shift Schedule Assignment · confidence high

At permission level 0, Shift Schedule Assignment grants email, export, print, read, report, share rights to Employee. At permission level 0, Shift Schedule Assignment grants create, email, export, print, read, report, share, write rights to HR User. At permission level 0, Shift Schedule Assignment grants create, delete, email, export, print, read, report, share, write rights to HR Manager.

**Evidence** [shift_schedule_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L12-L12) `ShiftScheduleAssignment`; [shift_schedule_assignment.json L119–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L119-L159) `<module>`; [shift_schedule_assignment.json L115–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L115-L119) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-313"></a>

### H-ATTEND-313 · Shift Type identity and lifecycle

`naming` · trigger `before_insert` · applies to Shift Type · confidence high

Shift Type is a document without submission. Prompt for a name. The definition enables import, quick entry, change tracking. Default ordering uses `creation` descending.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L1–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L1-L38) `<module>`; [shift_type.json L215–267](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L215-L267) `<module>`

---

<a id="h-attend-314"></a>

### H-ATTEND-314 · Shift Type fields from Start Time through Roster Color

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Start Time (`start_time`) is a Time field (required). End Time (`end_time`) is a Time field (required). Holiday List (`holiday_list`) is a link to Holiday List. Roster Color (`color`) is a selection from Blue, Cyan, Fuchsia, Green, Lime, Orange, Pink, Red, Violet, Yellow (default `Blue`).

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L40–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L40-L46) `<module>`; [shift_type.json L47–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L47-L53) `<module>`; [shift_type.json L54–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L54-L59) `<module>`; [shift_type.json L185–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L185-L191) `<module>`

---

<a id="h-attend-315"></a>

### H-ATTEND-315 · Shift Type Enable Auto Attendance field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Enable Auto Attendance (`enable_auto_attendance`) is a checkbox (default `0`).

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L144–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L144-L150) `<module>`

---

<a id="h-attend-316"></a>

### H-ATTEND-316 · Shift Type Auto Attendance Settings field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Auto Attendance Settings (`auto_attendance_settings_section`) is a section. The form shows `auto_attendance_settings_section` when `enable_auto_attendance` is truthy.

**Conditions**

- The form shows `auto_attendance_settings_section` when `enable_auto_attendance` is truthy.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L132–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L132-L137) `<module>`

---

<a id="h-attend-317"></a>

### H-ATTEND-317 · Shift Type fields from Determine Check-in and Check-out through Allow check-out after shift end time (in minutes)

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, `determine_check_in_and_check_out` is a selection with the values `Alternating entries as IN and OUT during the same shift` and `Strictly based on Log Type in Employee Checkin`. `working_hours_calculation_based_on` is a selection with the values `First Check-in and Last Check-out` and `Every Valid Check-in and Check-out`. Neither lists a blank option or a default, so new records take the first value ([H-ATTEND-349](/kb/rules/h-attend-3/#h-attend-349)). `begin_check_in_before_shift_start_time` is a non-negative Int in minutes with default `60`, and `allow_check_out_after_shift_end_time` is a non-negative Int in minutes with default `60`.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L68–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L68-L73) `<module>`; [shift_type.json L74–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L74-L79) `<module>`; [shift_type.json L96–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L96-L103) `<module>`; [shift_type.json L124–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L124-L131) `<module>`

---

<a id="h-attend-318"></a>

### H-ATTEND-318 · Shift Type fields from Mark Auto Attendance on Holidays through Working Hours Threshold for Absent

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Mark Auto Attendance on Holidays (`mark_auto_attendance_on_holidays`) is a checkbox (default `0`). Working Hours Threshold for Half Day (`working_hours_threshold_for_half_day`) is a Float field (nonnegative, precision 2). Working Hours Threshold for Absent (`working_hours_threshold_for_absent`) is a Float field (nonnegative, precision 2).

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L166–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L166-L172) `<module>`; [shift_type.json L80–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L80-L87) `<module>`; [shift_type.json L88–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L88-L95) `<module>`

---

<a id="h-attend-319"></a>

### H-ATTEND-319 · Shift Type Process Attendance After field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Process Attendance After (`process_attendance_after`) is a Date field (default `Today`). The form makes `process_attendance_after` required when `enable_auto_attendance` is truthy.

**Conditions**

- The form makes `process_attendance_after` required when `enable_auto_attendance` is truthy.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L151–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L151-L158) `<module>`

---

<a id="h-attend-320"></a>

### H-ATTEND-320 · Shift Type Last Sync of Checkin field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Last Sync of Checkin (`last_sync_of_checkin`) is a Datetime field. The form makes `last_sync_of_checkin` read-only when `auto_update_last_sync` is truthy.

**Conditions**

- The form makes `last_sync_of_checkin` read-only when `auto_update_last_sync` is truthy.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L159–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L159-L165) `<module>`

---

<a id="h-attend-321"></a>

### H-ATTEND-321 · Shift Type Automatically update Last Sync of Checkin field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Automatically update Last Sync of Checkin (`auto_update_last_sync`) is a checkbox (default `0`).

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L192–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L192-L198) `<module>`

---

<a id="h-attend-322"></a>

### H-ATTEND-322 · Shift Type Late Entry &amp; Early Exit Settings for Auto Attendance field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Late Entry &amp; Early Exit Settings for Auto Attendance (`grace_period_settings_auto_attendance_section`) is a section. The form shows `grace_period_settings_auto_attendance_section` when `enable_auto_attendance` is truthy.

**Conditions**

- The form shows `grace_period_settings_auto_attendance_section` when `enable_auto_attendance` is truthy.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L138–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L138-L143) `<module>`

---

<a id="h-attend-323"></a>

### H-ATTEND-323 · Shift Type Enable Late Entry Marking field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Enable Late Entry Marking (`enable_late_entry_marking`) is a checkbox (default `0`).

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L173–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L173-L178) `<module>`

---

<a id="h-attend-324"></a>

### H-ATTEND-324 · Shift Type Late Entry Grace Period field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Late Entry Grace Period (`late_entry_grace_period`) is an Int field (nonnegative). The form shows `late_entry_grace_period` when `enable_late_entry_marking` is truthy.

**Conditions**

- The form shows `late_entry_grace_period` when `enable_late_entry_marking` is truthy.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L104–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L104-L111) `<module>`

---

<a id="h-attend-325"></a>

### H-ATTEND-325 · Shift Type Enable Early Exit Marking field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Enable Early Exit Marking (`enable_early_exit_marking`) is a checkbox (default `0`).

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L179–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L179-L184) `<module>`

---

<a id="h-attend-326"></a>

### H-ATTEND-326 · Shift Type Early Exit Grace Period field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Early Exit Grace Period (`early_exit_grace_period`) is an Int field (nonnegative). The form shows `early_exit_grace_period` when `enable_early_exit_marking` is truthy.

**Conditions**

- The form shows `early_exit_grace_period` when `enable_early_exit_marking` is truthy.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L116–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L116-L123) `<module>`

---

<a id="h-attend-327"></a>

### H-ATTEND-327 · Shift Type Allow Overtime field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Allow Overtime (`allow_overtime`) is a checkbox (default `0`).

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L204–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L204-L209) `<module>`

---

<a id="h-attend-328"></a>

### H-ATTEND-328 · Shift Type Overtime Type field

`data-model` · trigger `document metadata` · applies to Shift Type · confidence high

On Shift Type, Overtime Type (`overtime_type`) is a link to Overtime Type. The form shows and requires `overtime_type` when `allow_overtime` equals 1.

**Conditions**

- The form shows and requires `overtime_type` when `allow_overtime` equals 1.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L210–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L210-L217) `<module>`

---

<a id="h-attend-329"></a>

### H-ATTEND-329 · Shift Type role grants

`permission` · trigger `permission check` · applies to Shift Type · confidence high

At permission level 0, Shift Type grants create, delete, email, export, print, read, report, share, write rights to HR Manager. At permission level 0, Shift Type grants email, export, print, read, report, share rights to Employee. At permission level 0, Shift Type grants create, email, export, print, read, report, share, write rights to HR User.

**Evidence** [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [shift_type.json L227–267](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L227-L267) `<module>`; [shift_type.json L223–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L223-L227) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-330"></a>

### H-ATTEND-330 · Strict direction field omitted by the timing lookup

`validation` · trigger `called-by:EmployeeCheckin.fetch_shift` · applies to Employee Checkin · confidence high

[H-ATTEND-069](/kb/rules/h-attend-1/#h-attend-069) tests `determine_check_in_and_check_out` on the nested shift type. The cached projection used to build those details requests only name, clocks, buffers and overtime fields. It constructs a dictionary of requested fields and missing attributes resolve to null. With that projection the strict-mode comparison fails even for a strict shift. This does not prevent the separate hours calculation from using explicit directions under [H-ATTEND-083](/kb/rules/h-attend-1/#h-attend-083) and [H-ATTEND-084](/kb/rules/h-attend-1/#h-attend-084).

**Conditions**

- The normal timestamp resolver returns the projected type without the direction field.

**Refused when**

- If a populated type instead indicates strict mode, missing direction is refused for a log not skipping automation.

**Evidence** [employee_checkin.py L76–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L76-L86) `EmployeeCheckin.fetch_shift`; [shift_assignment.py L576–591](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L576-L591) `get_actual_start_end_datetime_of_shift`; [shift_assignment.py L607–642](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L607-L642) `get_shift_details`; [shift_assignment.py L645–659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L645-L659) `get_shift_type`; [document.py L4217–4220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4217-L4220) `get_cached_value`; [frappedict.py L14–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L23) `_dict`

---

<a id="h-attend-331"></a>

### H-ATTEND-331 · Swap reads status after splitting

`state` · trigger `api:hrms.api.roster.swap_shift` · applies to Shift Assignment · confidence high

The swap reads each assignment object's status after breaking it. When removing its first day cancels the assignment, cancellation writes Inactive to the object as well as the database. The inserted exchange day then receives that changed status. The separate tail uses the status captured before cancellation. Removing a later day shortens the original without that cancellation write.

**Conditions**

- A source or target break removes the first day and cancellation and deletion succeed.

**Evidence** [roster.py L174–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L174-L206) `swap_shift`; [roster.py L222–239](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L222-L239) `break_shift`; [shift_assignment.py L37–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L37-L40) `ShiftAssignment.on_cancel`; [document.py L1871–1875](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1871-L1875) `Document.db_set`

---

<a id="h-attend-332"></a>

### H-ATTEND-332 · Match location assignments on calendar dates

`validation` · trigger `called-by:EmployeeCheckin.validate_distance_from_shift_location` · applies to Employee Checkin · confidence high

In the assignment location search the query engine reduces a datetime comparison value to its date when the target is a Date field. The start and end comparisons thus include the whole punch date, even late on the final assignment day. An unset end also qualifies.

**Conditions**

- The check-in time is a datetime and both assignment boundaries are Date fields.

**Evidence** [employee_checkin.py L103–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L103-L115) `EmployeeCheckin.validate_distance_from_shift_location`; [query.py L701–705](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L701-L705) `Engine._build_criterion_for_simple_filter`; [query.py L96–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L96-L128) `_apply_date_field_filter_conversion`; [shift_assignment.json L92–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L92-L98) `<module>`; [shift_assignment.json L99–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L99-L104) `<module>`

**Tests cited** `TestEmployeeCheckin.test_geofencing`

---

<a id="h-attend-333"></a>

### H-ATTEND-333 · Expand check-in cancellation dates

`validation` · trigger `on_cancel` · applies to Shift Assignment · confidence medium

For the Datetime field `time`, the query engine expands a date lower bound of a between filter to midnight and a date upper bound to the last microsecond of that day; datetime values are unchanged. A null bound is passed through unchanged and ends up inside the SQL between test, where a comparison with null matches nothing. The assignment cancellation guard of [H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110) therefore finds no check-in when `end_date` is empty.

**Conditions**

- Assignment cancellation checks check-in time with a pair of bounds.

**Evidence** [shift_assignment.py L42–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L42-L51) `ShiftAssignment.validate_employee_checkin`; [query.py L707–710](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L707-L710) `Engine._build_criterion_for_simple_filter`; [query.py L131–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L131-L166) `_apply_datetime_field_filter_conversion`; [data.py L2264–2277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2264-L2277) `convert_type_for_between_filters`; [operator_map.py L98–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L98-L108) `func_between`

---

<a id="h-attend-334"></a>

### H-ATTEND-334 · List visibility, default sorting and limits

`report` · trigger `called-by:get_list` · applies to Attendance, Attendance Request, Employee Checkin, Shift Assignment · confidence high

For regular document lists the permission-aware `get_list` path defaults to permission checks. The `get_all` wrapper bypasses them and supplies zero legacy page length when omitted. Without an explicit limit or truthy page length the regular query passes zero and applies no row limit. The default ordering marker uses document sort metadata, falling back to creation descending. Explicit ordering replaces this default.

**Conditions**

- The caller uses the standard list query for a regular document without a custom override.
- The implicit order requires default ordering and no conflicting database restriction.

**Refused when**

- A negative or noninteger nonzero engine limit is refused as invalid.

**Evidence** [attendance.py L278–293](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L278-L293) `add_attendance`; [attendance_request.py L332–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L332-L349) `AttendanceRequest.get_attendance_doc`; [employee_checkin.py L103–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L103-L115) `EmployeeCheckin.validate_distance_from_shift_location`; [shift_assignment.py L42–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L42-L51) `ShiftAssignment.validate_employee_checkin`; [__init__.py L1402–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1404) `get_list`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [qb_query.py L26–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L46) `DatabaseQuery.execute`; [qb_query.py L162–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L162-L181) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`; [query.py L340–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L340-L345) `Engine.get_query`; [query.py L367–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L367-L371) `Engine.get_query`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `Engine.apply_order_by`; [utils.py L114–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L133) `get_doctype_sort_info`

---

<a id="h-attend-335"></a>

### H-ATTEND-335 · Order controller events around persistence

`state` · trigger `before_insert` · applies to Attendance, Attendance Request, Employee Attendance Tool, Employee Checkin, Overtime Details, Overtime Salary Component, Overtime Slip, Overtime Type, Shift Assignment, Shift Assignment Tool, Shift Location, Shift Request, Shift Schedule, Shift Schedule Assignment, Shift Type · confidence high

On insert apply defaults, set user, time and state, check creation rights, freshness and links, then run the pre-insert hook before naming. Set child parents and check higher permission levels, run pre-save processing and internal validation, persist parent and nonvirtual children and run the post-insert hook. For save and submission run `before_validate` even if `ignore_validate` skips remaining controller prechecks. Otherwise validate before the save or submit pre-hook. Save invokes `on_update` and submission invokes it before `on_submit`. Cancellation and post-submission edits have their own pre- and post-hooks, with backlink checks after `on_cancel`.

**Conditions**

- The document follows ordinary framework persistence.
- Controller validation requires a save or submit without the validation bypass.

**Steps**

1. On insert apply defaults, set user, time and state, check creation rights, freshness and links, then run the pre-insert hook before naming.
2. Set child parents and check higher permission levels, run pre-save processing and internal validation, persist parent and nonvirtual children and run the post-insert hook.
3. For save and submission run `before_validate` even if `ignore_validate` skips remaining controller prechecks.
4. Otherwise validate before the save or submit pre-hook.
5. Save invokes `on_update` and submission invokes it before `on_submit`.
6. Cancellation and post-submission edits have their own pre- and post-hooks, with backlink checks after `on_cancel`.

**Refused when**

- A failed create permission check prevents insertion.

**Evidence** [attendance.py L43–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L43-L45) `Attendance.before_insert`; [attendance.py L47–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L47-L56) `Attendance.validate`; [attendance_request.py L201–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L201-L202) `AttendanceRequest.on_submit`; [employee_checkin.py L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L28-L34) `EmployeeCheckin.validate`; [shift_assignment.py L26–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L26-L30) `ShiftAssignment.validate`; [shift_request.py L21–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L21-L26) `ShiftRequest.validate`; [shift_schedule.py L10–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L10-L21) `ShiftSchedule.before_validate`; [document.py L725–765](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L765) `Document.insert`; [document.py L1733–1763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1733-L1763) `Document.run_before_save_methods`; [document.py L1795–1818](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1818) `Document.run_post_save_methods`

---

<a id="h-attend-336"></a>

### H-ATTEND-336 · Immediate changes to linked documents

`state` · trigger `called-by:Document.db_set` · applies to Attendance, Shift Assignment, Shift Schedule Assignment · confidence high

For document-level direct writes, update the in-memory object and normally its modification time and user unless modification tracking was disabled or the document is already being saved. Load the prior version when missing for a nonchild, run the pre-change hook and stop if unnamed. Otherwise write to the database and invoke the change hook without the normal validation sequence. Notification and commit are opt-in and absent from these calls.

**Conditions**

- A document method uses `db_set` rather than a query update.
- An actual database write requires a name.

**Steps**

1. For document-level direct writes, update the in-memory object and normally its modification time and user unless modification tracking was disabled or the document is already being saved.
2. Load the prior version when missing for a nonchild, run the pre-change hook and stop if unnamed.
3. Otherwise write to the database and invoke the change hook without the normal validation sequence.
4. Notification and commit are opt-in and absent from these calls.

**Evidence** [attendance_request.py L228–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L228-L234) `AttendanceRequest.create_or_update_attendance`; [shift_assignment.py L37–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L37-L40) `ShiftAssignment.on_cancel`; [shift_schedule_assignment.py L108–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L108-L119) `ShiftScheduleAssignment.create_individual_assignment`; [document.py L1859–1918](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1859-L1918) `Document.db_set`

---

<a id="h-attend-337"></a>

### H-ATTEND-337 · Validate amendments and retain file links

`state` · trigger `after_insert` · applies to Attendance, Attendance Request, Overtime Slip, Shift Assignment, Shift Request, Shift Schedule · confidence high

When a new document identifies an earlier one through `amended_from`, after insertion require the predecessor of the same type to have document status 2. Recreate its file links on the new document with the same URL, filename, attachment field and privacy, using the existing folder or the home attachments folder. The new document then continues normal post-save processing.

**Conditions**

- A newly inserted record references an earlier document.

**Steps**

1. When a new document identifies an earlier one through `amended_from`, after insertion require the predecessor of the same type to have document status 2.
2. Recreate its file links on the new document with the same URL, filename, attachment field and privacy, using the existing folder or the home attachments folder.
3. The new document then continues normal post-save processing.

**Refused when**

- The framework refuses amendment unless the prior document was cancelled, directing the user to cancel it.

**Evidence** [attendance.py L43–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L43-L45) `Attendance.before_insert`; [attendance_request.py L201–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L201-L202) `AttendanceRequest.on_submit`; [overtime_slip.py L32–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L32-L33) `OvertimeSlip.on_submit`; [shift_assignment.py L26–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L26-L30) `ShiftAssignment.validate`; [shift_request.py L21–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L21-L26) `ShiftRequest.validate`; [shift_schedule.py L10–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L10-L21) `ShiftSchedule.before_validate`; [document.py L757–765](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L757-L765) `Document.insert`; [document.py L874–900](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L874-L900) `Document.validate_amended_from`

---

<a id="h-attend-338"></a>

### H-ATTEND-338 · Name amended documents

`naming` · trigger `before_insert` · applies to Attendance, Attendance Request, Overtime Slip, Shift Assignment, Shift Request, Shift Schedule · confidence high

For an amendment consult the cached per-type action first and fall back to Document Naming Settings. Default Naming leaves the normal naming path in place. Otherwise append a hyphen and 1 to the original name, or if the predecessor is itself amended replace its last hyphen segment with its integer value plus one. A generated amendment name takes precedence over ordinary naming.

**Conditions**

- An amended source exists and the naming action determines suffix use.

**Steps**

1. For an amendment consult the cached per-type action first and fall back to Document Naming Settings.
2. Default Naming leaves the normal naming path in place.
3. Otherwise append a hyphen and 1 to the original name, or if the predecessor is itself amended replace its last hyphen segment with its integer value plus one.
4. A generated amendment name takes precedence over ordinary naming.

**Settings**

- Document Naming Settings `default_amend_naming` defaults to Amend Counter unless the document type has an override.

**Evidence** [attendance.py L43–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L43-L45) `Attendance.before_insert`; [attendance_request.py L201–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L201-L202) `AttendanceRequest.on_submit`; [overtime_slip.py L32–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L32-L33) `OvertimeSlip.on_submit`; [shift_assignment.py L26–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L26-L30) `ShiftAssignment.validate`; [shift_request.py L21–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L21-L26) `ShiftRequest.validate`; [shift_schedule.py L10–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L10-L21) `ShiftSchedule.before_validate`; [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [naming.py L564–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L581) `_set_amended_name`; [document_naming_settings.json L122–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L122-L128) `<module>`

---

<a id="h-attend-339"></a>

### H-ATTEND-339 · Generate a series identifier

`naming` · trigger `before_insert` · applies to Attendance, Attendance Request, Employee Checkin, Overtime Slip, Shift Assignment, Shift Request, Shift Schedule Assignment · confidence high

When attendance lacks a series take the first nonempty configured option, then append a five-place numeric placeholder. For this and fixed series expressions, split at dots and concatenate literal segments with current year and month substitutions of the specified widths. At the first numeric placeholder allocate the counter keyed by the expanded prefix. Begin at 1 or increment by one, padding with leading zeros to the placeholder width.

**Conditions**

- Normal naming selects the series path and no amendment or overriding name has supplied an identifier.

**Steps**

1. When attendance lacks a series take the first nonempty configured option, then append a five-place numeric placeholder.
2. For this and fixed series expressions, split at dots and concatenate literal segments with current year and month substitutions of the specified widths.
3. At the first numeric placeholder allocate the counter keyed by the expanded prefix.
4. Begin at 1 or increment by one, padding with leading zeros to the placeholder width.

**Refused when**

- An attendance series still missing after option lookup is refused as mandatory.

**Porting notes**

- Use a locked series row or the SQLite atomic insert-or-increment operation.

**Evidence** [attendance.py L43–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L43-L45) `Attendance.before_insert`; [attendance.json L48–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L48-L58) `<module>`; [naming.py L261–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L261-L269) `set_name_by_naming_series`; [naming.py L493–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L493-L501) `get_default_naming_series`; [naming.py L293–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L293-L294) `make_autoname`; [naming.py L81–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L81-L86) `NamingSeries.generate_next_name`; [naming.py L341–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L341-L390) `parse_naming_series`; [naming.py L411–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L411-L435) `getseries`

---

<a id="h-attend-340"></a>

### H-ATTEND-340 · Field and prompted names

`naming` · trigger `before_insert` · applies to Shift Location, Shift Schedule, Shift Type, Overtime Type · confidence high

If no overriding naming rule or method supplied the name, trim the string value of the designated field for a field-based name. For prompt naming preserve a supplied name and require the caller to provide one. This permits roster-generated schedule names under [H-ATTEND-158](/kb/rules/h-attend-2/#h-attend-158).

**Conditions**

- The configured strategy is field-based or prompted and no higher-priority name exists.

**Refused when**

- A blank naming field requires the user to fill the named field.
- An absent prompt name requires a document name.

**Evidence** [shift_location.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L11-L12) `ShiftLocation.validate`; [shift_schedule.py L10–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L10-L21) `ShiftSchedule.before_validate`; [shift_type.py L44–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L44-L49) `ShiftType.validate`; [overtime_type.py L10–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L10-L12) `OvertimeType.validate`; [naming.py L156–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L156-L160) `set_new_name`; [naming.py L186–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L186-L199) `set_new_name`; [naming.py L216–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L216-L230) `set_name_from_naming_options`; [naming.py L584–600](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L584-L600) `_field_autoname`

---

<a id="h-attend-341"></a>

### H-ATTEND-341 · Resolve form defaults

`defaulting` · trigger `before_insert` · applies to Attendance, Attendance Request, Employee Attendance Tool, Employee Checkin, Overtime Details, Overtime Salary Component, Overtime Slip, Overtime Type, Shift Assignment, Shift Assignment Tool, Shift Location, Shift Request, Shift Schedule, Shift Schedule Assignment, Shift Type · confidence high

Outside imports the framework fills missing new parent and new child values from a fresh document. For non-User links prefer a default permitted document unless user permissions are ignored, then an allowed user default, checking that the linked record exists. Otherwise apply eligible static defaults outside the title field. Today means the current date and Now on a datetime means the current timestamp. A Select without an explicit default uses the first option, including a blank first option.

**Conditions**

- The document or child is new and the import flag is off.
- Supplied values take precedence.

**Evidence** [attendance.py L43–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L43-L45) `Attendance.before_insert`; [attendance_request.py L201–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L201-L202) `AttendanceRequest.on_submit`; [employee_checkin.py L25–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L25-L26) `EmployeeCheckin.before_validate`; [shift_type.py L44–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L44-L49) `ShiftType.validate`; [document.py L1365–1380](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1365-L1380) `Document._set_defaults`; [create_new.py L55–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L55-L118) `set_user_and_static_default_values`; [create_new.py L135–150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L135-L150) `set_dynamic_default_values`

---

<a id="h-attend-342"></a>

### H-ATTEND-342 · Obtain payroll earnings at their field precision

`integration` · trigger `called-by:OvertimeSlip._make_salary_slip` · applies to Overtime Slip · confidence high

The generated salary slip derives missing period dates from frequency and start or posting date under [H-ATTEND-089](/kb/rules/h-attend-1/#h-attend-089). It loads cached employee banking and payment details, computes working days outside preview and calculates payroll including structure earnings. Payroll applies each component amount's own field precision with the float rounding in [H-ATTEND-102](/kb/rules/h-attend-1/#h-attend-102) before the overtime rate consumes the returned earnings. Overtime uses those earnings without an extra company-currency translation.

**Conditions**

- The component method needs a salary slip.
- Dates are derived only for a populated frequency and missing end.

**Steps**

1. The generated salary slip derives missing period dates from frequency and start or posting date under [H-ATTEND-089](/kb/rules/h-attend-1/#h-attend-089).
2. It loads cached employee banking and payment details, computes working days outside preview and calculates payroll including structure earnings.
3. Payroll applies each component amount's own field precision with the float rounding in [H-ATTEND-102](/kb/rules/h-attend-1/#h-attend-102) before the overtime rate consumes the returned earnings.
4. Overtime uses those earnings without an extra company-currency translation.

**Edge cases**

- The salary period comes from the structure's payroll frequency around the slip start date, so the payment days and earnings used for the hourly rate can belong to a period that differs from the overtime slip's own dates.

**Evidence** [overtime_slip.py L294–312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L294-L312) `OvertimeSlip._calculate_component_based_hourly_rate`; [overtime_slip.py L314–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L314-L321) `OvertimeSlip._make_salary_slip`; [salary_slip.py L2370–2385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2385) `SalarySlip.process_salary_structure`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [salary_slip.py L939–945](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L939-L945) `<module>`; [salary_slip.py L960–961](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L960-L961) `<module>`; [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [salary_slip.py L2372–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2372-L2376) `SalarySlip.process_salary_structure`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`

---

<a id="h-attend-343"></a>

### H-ATTEND-343 · Starting payment days on the generated slip

`calculation` · trigger `called-by:OvertimeSlip._calculate_component_based_hourly_rate` · applies to Overtime Slip · confidence high

Use zero days when joining is later than payroll end. Otherwise raise the start to a joining date within the period and lower the end to an in-period relieving date. Count both endpoints and, unless holidays are included, subtract the holiday count and add back half the half-holiday count. Dates outside the period do not otherwise clip its bounds.

**Conditions**

- The component rate uses a generated payroll slip.
- Holiday subtraction applies when holiday inclusion is disabled.

**Steps**

1. Use zero days when joining is later than payroll end.
2. Otherwise raise the start to a joining date within the period and lower the end to an in-period relieving date.
3. Count both endpoints and, unless holidays are included, subtract the holiday count and add back half the half-holiday count.
4. Dates outside the period do not otherwise clip its bounds.

**Settings**

- Payroll Settings `include_holidays_in_total_working_days` defaults off.

**Refused when**

- A relieving date before period start requires the employee to be marked Left.

**Formula**

Initial days = actual end − actual start + 1 − excluded holidays + 0.5 × excluded half holidays.

**Evidence** [overtime_slip.py L294–312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L294-L312) `OvertimeSlip._calculate_component_based_hourly_rate`; [salary_slip.py L121–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L121-L127) `SalarySlip.actual_start_date`; [salary_slip.py L128–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L128-L133) `SalarySlip.actual_end_date`; [salary_slip.py L695–719](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L695-L719) `SalarySlip.get_payment_days`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [payroll_settings.json L51–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L51-L57) `<module>`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`

---

<a id="h-attend-344"></a>

### H-ATTEND-344 · Payment-day adjustments for the overtime denominator

`calculation` · trigger `called-by:OvertimeSlip._calculate_component_based_hourly_rate` · applies to Overtime Slip · confidence medium

Use inclusive payroll days, deducting full and half holidays at full and half weight respectively when holidays are excluded. Obtain unpaid leave from the configured attendance or leave calculation. If initial payment days under [H-ATTEND-343](/kb/rules/h-attend-3/#h-attend-343) do not exceed unpaid leave use zero, otherwise deduct unpaid leave. For attendance payroll also deduct absence, unmarked days when treated as absent, and the configured wage fraction per submitted Half Day record with other half Absent in the actual period. Omit holiday dates from the last count unless holiday inclusion and consideration of holiday marks are both enabled. Unmarked days equal total working days less days outside employment, marked days and, when included, qualifying holidays.

**Conditions**

- Payroll is calculated outside preview with no leave correction.
- Attendance-related deductions require the Attendance basis and payment days greater than unpaid leave.

**Steps**

1. Use inclusive payroll days, deducting full and half holidays at full and half weight respectively when holidays are excluded.
2. Obtain unpaid leave from the configured attendance or leave calculation.
3. If initial payment days under [H-ATTEND-343](/kb/rules/h-attend-3/#h-attend-343) do not exceed unpaid leave use zero, otherwise deduct unpaid leave.
4. For attendance payroll also deduct absence, unmarked days when treated as absent, and the configured wage fraction per submitted Half Day record with other half Absent in the actual period.
5. Omit holiday dates from the last count unless holiday inclusion and consideration of holiday marks are both enabled.
6. Unmarked days equal total working days less days outside employment, marked days and, when included, qualifying holidays.

**Settings**

- Payroll Settings `payroll_based_on` defaults to Leave. The `daily_wages_fraction_for_half_day` defaults or falls back to 0.5. The `consider_unmarked_attendance_as` choice falls back to Present and `consider_marked_attendance_on_holidays` defaults off.

**Refused when**

- A negative working-day count is refused as an excess of holidays.
- An unset payroll basis prompts configuration.

**Open questions**

- Which payroll-specific partial-pay leave calculations supply the unpaid leave amount for a given payroll setup?

**Formula**

Adjusted days = initial days less unpaid leave and applicable absence deductions, with a zero result when unpaid leave reaches initial days.

**Evidence** [overtime_slip.py L294–312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L294-L312) `OvertimeSlip._calculate_component_based_hourly_rate`; [salary_slip.py L480–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L579) `SalarySlip.get_working_days_details`; [salary_slip.py L585–621](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L585-L621) `SalarySlip.get_unmarked_days`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [payroll_settings.json L37–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L37-L71) `<module>`; [payroll_settings.json L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L96-L102) `<module>`; [payroll_settings.json L152–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L152-L159) `<module>`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`

---

<a id="h-attend-345"></a>

### H-ATTEND-345 · Payroll acceptance of the overtime date

`validation` · trigger `called-by:OvertimeSlip.create_additional_salary` · applies to Overtime Slip, Additional Salary · confidence high

Generated Additional Salary defaults to nonrecurring and clears recurring boundaries. Require a payroll date within available employment bounds and a submitted salary structure assignment effective by that date, taking the latest start. The overtime payload uses the slip end and only positive totals before rounding.

**Conditions**

- The amount passed [H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101) and the additional salary is nonrecurring.

**Refused when**

- Inactive employees cannot receive the transaction.
- A missing payroll date is refused as required.
- A date before joining is refused as too early.
- A date after relief is refused as too late.
- Missing payroll structure requires an assignment.
- A negative amount is refused.
- For a recurring record the separate branch requires both dates.
- A recurring start before joining is refused.
- A recurring end after relief is refused.

**Evidence** [overtime_slip.py L177–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L177-L192) `OvertimeSlip.create_additional_salary`; [additional_salary.json L136–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L136-L141) `<module>`; [additional_salary.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L14-L19) `AdditionalSalary.before_validate`; [additional_salary.py L27–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L27-L41) `AdditionalSalary.validate`; [additional_salary.py L43–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L43-L60) `AdditionalSalary.validate_salary_structure`; [additional_salary.py L111–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L111-L133) `AdditionalSalary.validate_dates`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

**Tests cited** `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry_mid_month_leaver`

---

<a id="h-attend-346"></a>

### H-ATTEND-346 · Additional Salary component and currency constraints

`integration` · trigger `called-by:OvertimeSlip.create_additional_salary` · applies to Overtime Slip, Additional Salary · confidence medium

Overtime disables replacement of structure pay, bypassing the duplicate check specific to replacements. A taxable-salary-variable component therefore fails its replacement requirement. An accrual component produces a payout warning. The payload omits the required read-only currency link, relying on document defaults such as a permitted default currency. No conversion is supplied by this call.

**Conditions**

- The additional salary comes from a positive overtime total with replacement disabled.

**Refused when**

- Tax-variable components require replacement and are rejected here.
- An unresolved required currency leaves a mandatory link missing.

**Open questions**

- Which permitted or site default supplies currency where the employee and company use different currencies?

**Evidence** [overtime_slip.py L177–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L177-L192) `OvertimeSlip.create_additional_salary`; [additional_salary.py L159–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L159-L161) `AdditionalSalary.validate_duplicate_additional_salary`; [additional_salary.py L198–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L198-L230) `AdditionalSalary.validate_tax_component_overwrite`; [additional_salary.json L171–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L171-L180) `<module>`; [document.py L1365–1372](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1365-L1372) `Document._set_defaults`; [create_new.py L55–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L55-L96) `set_user_and_static_default_values`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-347"></a>

### H-ATTEND-347 · Linked additional pay can block cancellation

`validation` · trigger `on_cancel` · applies to Overtime Slip, Additional Salary · confidence high

Additional Salary dynamically references the overtime slip. After the cancellation hook the framework checks both fixed and dynamic backlinks unless link checking is disabled. A matching submitted dynamic reference blocks ordinary cancellation unless exempted. For deletion the dynamic test includes any noncancelled reference. The slip's salary creation routine provides no inverse account transaction.

**Conditions**

- A matching nonexempt reference remains, link checks are enabled and its state qualifies for the operation.

**Refused when**

- A remaining qualifying reference stops cancellation or deletion with links to the affected documents.

**Porting notes**

- The dynamic checks are in `get_dynamic_linked_docs`, `check_if_doc_is_dynamically_linked` and `raise_link_exists_exception`. The local verifier cannot parse the syntax of this external module, so the references identify the module and the exact ranges.

**Evidence** [overtime_slip.py L177–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L177-L192) `OvertimeSlip.create_additional_salary`; [additional_salary.json L157–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L157-L169) `<module>`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [document.py L1924–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1924-L1930) `Document.check_no_back_links_exist`; [delete_doc.py L429–439](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L439) `<module>`; [delete_doc.py L463–480](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L463-L480) `<module>`; [delete_doc.py L487–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L487-L523) `<module>`; [delete_doc.py L526–539](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L526-L539) `<module>`; [hooks.py L360–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L360-L360) `<module>`

---

<a id="h-attend-348"></a>

### H-ATTEND-348 · Check-in time is protected by permission level

`permission` · trigger `insert and save of Employee Checkin (framework permission-level step before validation)` · applies to Employee Checkin · confidence high

The field `time` on Employee Checkin sits at permission level 1, where System Manager, HR Manager and HR User may write and the Employee role may only read. On insert and on save, the framework takes the permission levels the user may write and resets every higher-level field outside them. For a new check-in by such a user the submitted time is replaced by the default of a fresh document, which is the current server date and time (`Now`). For an existing check-in the stored time is restored. Nothing is refused and no message is shown.

**Conditions**

- The user has no role with write access at permission level 1.
- Permission checks are not being ignored (`ignore_permissions`), the site is not being installed and the user is not Administrator.

**Edge cases**

- A self-service punch or an API call made by a user with only the Employee role records the server time of the insert, not the time the client sent.
- An integration that back-dates punches must run as a user that may write permission level 1.
- The same reset applies to the device integration method of [H-ATTEND-074](/kb/rules/h-attend-1/#h-attend-074) when the calling account lacks the level 1 write grant.

**Porting notes**

- This is framework behaviour that applies before the controller validation runs; a re-implementation must enforce it on the server.
- The order matters: the value is reset first and then truncated to whole seconds by [H-ATTEND-064](/kb/rules/h-attend-1/#h-attend-064).

**Open questions**

- Sites can change role grants; the statement about roles reflects the shipped document definition. No test demonstrating the reset was found or looked for.

**Evidence** [employee_checkin.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L24-L24) `EmployeeCheckin`; [employee_checkin.json L72–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L72-L81) `<module>`; [employee_checkin.json L236–283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L236-L283) `<module>`; [document.py L1315–1327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1315-L1327) `Document.validate_higher_perm_levels`; [document.py L3655–3697](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3655-L3697) `Document.reset_values_if_no_permlevel_access`; [document.py L735–736](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L735-L736) `Document.insert`; [create_new.py L146–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L146-L147) `set_dynamic_default_values`; [employee_checkin.py L25–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L25-L26) `EmployeeCheckin.before_validate`

---

<a id="h-attend-349"></a>

### H-ATTEND-349 · Selections without a default start on their first option

`defaulting` · trigger `before_insert` · applies to Shift Type, Shift Schedule, Attendance Request · confidence high

When a new record is built and no user default applies, a Select field that declares no default is filled with the first line of its option list. So a new Shift Type starts with `determine_check_in_and_check_out` set to `Alternating entries as IN and OUT during the same shift` and `working_hours_calculation_based_on` set to `First Check-in and Last Check-out`. A new Shift Schedule starts with `frequency` `Every Week`, and a new Attendance Request starts with `reason` `Work From Home`.

**Conditions**

- The field has no declared default and no user default value is found for it.

**Edge cases**

- A field whose option list begins with a blank line starts blank.

**Porting notes**

- The general default rules are in [H-ATTEND-341](/kb/rules/h-attend-3/#h-attend-341); a re-implementation that leaves these fields empty changes how check-ins are paired and hours are counted.

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [shift_schedule.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L9-L9) `ShiftSchedule`; [shift_type.py L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L43-L43) `ShiftType`; [create_new.py L117–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L117-L118) `get_static_default_value`; [shift_type.json L68–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L68-L79) `<module>`; [shift_schedule.json L23–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L23-L30) `<module>`; [attendance_request.json L98–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L98-L105) `<module>`

---

<a id="h-attend-350"></a>

### H-ATTEND-350 · Display title and search fields

`data-model` · trigger `document metadata` · applies to Attendance, Attendance Request, Employee Checkin, Overtime Slip, Shift Assignment, Shift Request, Shift Schedule Assignment · confidence high

Attendance, Attendance Request, Employee Checkin, Overtime Slip, Shift Assignment, Shift Request and Shift Schedule Assignment use `employee_name` as their display title (`title_field`). Attendance is additionally searched by `employee`, `employee_name`, `attendance_date` and `status`.

**Evidence** [shift_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L20-L20) `ShiftRequest`; [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L329–329](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L329-L329) `<module>`; [attendance_request.json L211–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L211-L211) `<module>`; [employee_checkin.json L289–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.json#L289-L289) `<module>`; [overtime_slip.json L221–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L221-L221) `<module>`; [shift_assignment.json L200–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L200-L200) `<module>`; [shift_request.json L156–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.json#L156-L156) `<module>`; [shift_schedule_assignment.json L157–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.json#L157-L157) `<module>`; [attendance.json L325–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L325-L325) `<module>`

---

<a id="h-attend-351"></a>

### H-ATTEND-351 · Named refusal categories

`validation` · trigger `validate` · applies to Attendance, Attendance Request, Employee Checkin, Shift Assignment, Shift Request · confidence high

The package declares its own error types so that callers can tell refusals apart: `DuplicateAttendanceError`, `OverlappingShiftAttendanceError`, `OverlappingAttendanceRequestError`, `CheckinRadiusExceededError`, `OverlappingShiftError`, `MultipleShiftError` and `OverlappingShiftRequestError`. Each is a subtype of the framework `ValidationError` and adds no behaviour of its own.

**Porting notes**

- The rules that raise each category describe when it fires.

**Evidence** [attendance.py L34–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L34-L35) `<module>`; [attendance.py L38–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L38-L39) `<module>`; [attendance_request.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L16-L17) `<module>`; [employee_checkin.py L20–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L20-L21) `<module>`; [shift_assignment.py L17–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L17-L18) `<module>`; [shift_assignment.py L21–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L21-L22) `<module>`; [shift_request.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L16-L17) `<module>`

---

<a id="h-attend-352"></a>

### H-ATTEND-352 · Roster page filters sent to the event query

`report` · trigger `client` · applies to Shift Assignment, Employee · confidence high

The roster month view loads its table only after a company has been chosen. It always starts with the employee filter `status` equal to Active, adds company, department, branch and designation only when they have a value, and removes a filter when its value is cleared. Shift type and shift location are kept apart as assignment filters, also only when they have a value. The view offers no control for the assignment status, so both Active and Inactive assignments are requested.

**Evidence** [roster.py L68–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L68-L75) `get_events`; [MonthView.vue L81–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/views/MonthView.vue#L81-L84) `<module>`; [MonthView.vue L101–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/views/MonthView.vue#L101-L119) `<module>`

---

<a id="h-attend-353"></a>

### H-ATTEND-353 · Roster drag and drop restrictions before a swap

`validation` · trigger `client` · applies to Shift Assignment · confidence high

On the roster a user moves or exchanges a shift by dropping it on a day cell, which calls `swap_shift` with the dragged assignment, its date, the target employee and date and, if dropped onto a shift, that assignment. The browser sends nothing when the target cell shows a holiday or a leave, or when the cell already holds a shift with the same shift type, location and status as the one under the drag. These two restrictions exist only in the browser; `swap_shift` itself checks neither.

**Evidence** [roster.py L174–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L174-L195) `swap_shift`; [MonthViewTable.vue L96–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/components/MonthViewTable.vue#L96-L107) `<module>`; [MonthViewTable.vue L378–388](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/components/MonthViewTable.vue#L378-L388) `<module>`; [MonthViewTable.vue L420–430](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/components/MonthViewTable.vue#L420-L430) `<module>`

---

<a id="h-attend-354"></a>

### H-ATTEND-354 · Roster choice between a plain assignment and a recurrence

`automation` · trigger `client` · applies to Shift Assignment, Shift Schedule Assignment · confidence medium

When creating from the roster dialog, the recurrence settings are hidden, and the frequency reset to Every Week, if the start date is empty or the end date is fewer than 7 days after the start date. When the settings are shown and either a weekday is not selected or the frequency is not Every Week, the dialog calls `create_shift_schedule_assignment`. In every other case it calls `insert_shift`, which creates or extends an ordinary assignment. An empty end date does not satisfy the fewer-than-7-days test, so open-ended entries show the settings.

**Open questions**

- The empty end date case relies on how the date library compares an invalid date; this was read from the code, not executed.

**Evidence** [roster.py L99–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L99-L109) `create_shift_schedule_assignment`; [ShiftAssignmentDialog.vue L290–296](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/components/ShiftAssignmentDialog.vue#L290-L296) `<module>`; [ShiftAssignmentDialog.vue L351–358](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/components/ShiftAssignmentDialog.vue#L351-L358) `<module>`; [ShiftAssignmentDialog.vue L191–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/roster/src/components/ShiftAssignmentDialog.vue#L191-L200) `<module>`; [roster.py L243–251](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L243-L251) `insert_shift`

---

<a id="h-attend-355"></a>

### H-ATTEND-355 · Linked records shown on attendance and request forms

`data-model` · trigger `document metadata` · applies to Attendance, Attendance Request · confidence high

The connections panel of an Attendance lists the Employee Checkin records whose `attendance` field points to it. The connections panel of an Attendance Request lists the Attendance records whose `attendance_request` field points to it.

**Evidence** [attendance_dashboard.py L1–2](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_dashboard.py#L1-L2) `get_data`; [attendance_request_dashboard.py L1–2](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request_dashboard.py#L1-L2) `get_data`

---

<a id="h-attend-359"></a>

### H-ATTEND-359 · A failed batch approval can leave the request decided

`state` · trigger `called-by:bulk_process_shift_requests` · applies to Shift Request, Shift Assignment Tool · confidence medium

A batch decision saves each request with the new status and then submits it, trapping any exception without a rollback. Whatever was already written stays when the transaction commits. If submission fails after the request row was written, for example because creating the shift assignment is refused for a clash, the request can remain submitted and Approved with no assignment, while the batch reports it as a failure.

**Conditions**

- The batch processes a request and saving or submitting it raises an exception.

**Steps**

1. Save the request with the chosen status.
2. Submit it, which writes document status 1 before the submit hook creates the assignment.
3. On an exception log it and continue to the next request without undoing anything.

**Edge cases**

- If submission fails before the row is written, the earlier save still stands. The request then has the decision status, is still a draft and no longer appears among the draft-status requests the tool lists.
- This follows from the code and the framework save order and was not executed.

**Porting notes**

- Process each request in its own transaction or savepoint so that a failed approval leaves the request unchanged.

**Open questions**

- Does any deployment hook or database setting roll back the request despite the trapped exception?

**Evidence** [shift_assignment_tool.py L280–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L280-L292) `ShiftAssignmentTool._bulk_process_shift_requests`; [document.py L858–866](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L858-L866) `Document._save`; [document.py L1797–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1797-L1799) `Document.run_post_save_methods`; [shift_request.py L47–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L47-L58) `ShiftRequest.on_submit`; [shift_assignment_tool.py L92–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L92-L92) `ShiftAssignmentTool.get_shift_requests`

---

<a id="h-attend-360"></a>

### H-ATTEND-360 · Link assignments on the shift request dashboard

`integration` · trigger `dashboard:Shift Request` · applies to Shift Request, Shift Assignment · confidence high

The Shift Request dashboard lists the Shift Assignment records that point to the request through their `shift_request` field.

**Conditions**

- A Shift Request form dashboard is shown.

**Evidence** [shift_request_dashboard.py L1–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request_dashboard.py#L1-L7) `get_data`

---

<a id="h-attend-361"></a>

### H-ATTEND-361 · Buffered shift end used to advance the sync time

`calculation` · trigger `called-by:update_last_sync_of_checkin` · applies to Shift Type · confidence high

For the automatic sync job, `get_actual_shift_end` first combines the date of the current time with the shift's `start_time` and asks for the buffered shift details at that moment ([H-ATTEND-120](/kb/rules/h-attend-1/#h-attend-120) to [H-ATTEND-122](/kb/rules/h-attend-2/#h-attend-122)). The candidate is the shift end plus `allow_check_out_after_shift_end_time` minutes. If the current time is strictly before the candidate, exactly one day is subtracted from it; otherwise, including equality, it is kept. The result is not checked again, so it can still lie in the future, and the caller then writes nothing.

**Conditions**

- Called once for each shift type selected by [H-ATTEND-182](/kb/rules/h-attend-2/#h-attend-182).

**Steps**

1. Build today's date with the nominal start time.
2. Resolve the shift instance for that moment and add the check-out allowance to its end.
3. Subtract one day if the current time is earlier than that value.

**Settings**

- Shift Type `allow_check_out_after_shift_end_time` (minutes, default 60) extends the end; `begin_check_in_before_shift_start_time` (minutes, default 60) can change which day an overnight instance is dated.

**Edge cases**

- For a shift that starts and ends on the same day, a valid configuration (start-to-end duration plus both allowances below 1440 minutes) always resolves to today's instance; a check-out allowance running past midnight puts the candidate on tomorrow, and subtracting a day gives the end of yesterday's instance.
- For an overnight shift whose buffered start stays on the start day, the candidate is tomorrow's end and becomes today's end. Between midnight and that end nothing is written, because the function does not step back a second day to the previous instance.
- For an overnight shift whose check-in allowance reaches back before midnight of the start day, the instance resolved is the one that began yesterday, so the candidate is today's end.
- Holidays, assignments and roster changes play no part; only the shift type's own times and allowances are used.
- The `end_time` value read by the caller is not used here; times and allowances come from the cached shift type.

**Porting notes**

- Calculation is on naive local date and time values; no daylight saving adjustment is applied.

**Formula**

end = resolved shift end + allow_check_out_after_shift_end_time minutes; if current time &lt; end then end = end - 1 day

**Evidence** [shift_type.py L479–486](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L479-L486) `get_actual_shift_end`; [shift_assignment.py L624–642](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L624-L642) `get_shift_details`; [shift_assignment.py L645–659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L645-L659) `get_shift_type`; [shift_assignment.py L662–717](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L662-L717) `get_shift_timings`; [shift_type.py L459–476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L459-L476) `update_last_sync_of_checkin`; [shift_type.py L58–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L58-L67) `ShiftType.validate_circular_shift`; [shift_type.py L82–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L82-L86) `ShiftType.get_total_shift_duration_in_minutes`; [shift_type.json L96–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L96-L103) `<module>`; [shift_type.json L124–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L124-L131) `<module>`

**Tests cited** `TestShiftType.test_auto_update_last_sync_of_checkin_for_single_day_shift`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_shifts_spanning_two_days_due_to_buffer`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_two_day_shift`, `TestShiftType.test_auto_update_last_sync_of_checkin_when_when_job_runs_on_the_next_day`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_shift_ending_at_midnight`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_shift_with_check_in_before_midnight`

---

<a id="h-attend-362"></a>

### H-ATTEND-362 · Records connected to a shift type

`data-model` · trigger `client` · applies to Shift Type, Attendance, Employee Checkin, Shift Request, Shift Assignment · confidence high

The connections panel of a Shift Type lists the related Attendance, Employee Checkin, Shift Request and Shift Assignment records. Attendance and Employee Checkin are linked to the shift type through their `shift` field. Shift Request and Shift Assignment are linked through their `shift_type` field instead.

**Porting notes**

- The panel is declared as data; the framework renders it and counts the records.

**Evidence** [shift_type_dashboard.py L1–6](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type_dashboard.py#L1-L6) `get_data`

---
