---
title: "H-LEAVE: rules 001 to 120"
description: "Rule catalogue for Leave management and holidays, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Leave management and holidays](/kb/hr/h-leave/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-leave-001"></a>

### H-LEAVE-001 · Numeric conventions for leave quantities

`calculation` · trigger `before_validate` · applies to Leave Adjustment · confidence high

Before validation, round `leaves_to_adjust` to its field precision or, if falsy, integer System Settings `float_precision` or 3. Across leave calculations, `flt` strips string commas and converts to floating point, returning zero for null or conversion failures and rounding only with explicit precision. Integer coercion by `cint` tries integer conversion then truncates a float, returning the default (normally zero) on failure or null. Use integer precision and the supplied rounding method, then system `rounding_method`, then legacy bankers rounding. Legacy scales by ten to the precision and rounds to eight places, then to nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then rescales. Modern bankers rounding scales magnitude and rounds to twelve places, returns zero for zero, treats a fractional distance from half strictly below epsilon as a tie if epsilon is below half, rounds ties to even and otherwise rounds to nearest even on ties, then restores scale and sign. Commercial returns zero for zero, otherwise adds one floating point spacing away from zero before native nearest-even rounding to precision, except for finite numbers with spacing at least a quarter rounding step where exact decimal quantization rounds halves away from zero. Reject an unknown method and identify the unsupported rounding choice.

**Conditions**

- Before validation, round `leaves_to_adjust` to its field precision or, if falsy, integer System Settings `float_precision` or 3.
- Across leave calculations, `flt` strips string commas and converts to floating point, returning zero for null or conversion failures and rounding only with explicit precision.
- Integer coercion by `cint` tries integer conversion then truncates a float, returning the default (normally zero) on failure or null.
- Legacy scales by ten to the precision and rounds to eight places, then to nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then rescales.
- Modern bankers rounding scales magnitude and rounds to twelve places, returns zero for zero, treats a fractional distance from half strictly below epsilon as a tie if epsilon is below half, rounds ties to even and otherwise rounds to nearest even on ties, then restores scale and sign.
- Commercial returns zero for zero, otherwise adds one floating point spacing away from zero before native nearest-even rounding to precision, except for finite numbers with spacing at least a quarter rounding step where exact decimal quantization rounds halves away from zero.
- Reject an unknown method and identify the unsupported rounding choice.

**Steps**

1. Before validation, round `leaves_to_adjust` to its field precision or, if falsy, integer System Settings `float_precision` or 3.
2. Across leave calculations, `flt` strips string commas and converts to floating point, returning zero for null or conversion failures and rounding only with explicit precision.
3. Integer coercion by `cint` tries integer conversion then truncates a float, returning the default (normally zero) on failure or null.
4. Use integer precision and the supplied rounding method, then system `rounding_method`, then legacy bankers rounding.
5. Legacy scales by ten to the precision and rounds to eight places, then to nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then rescales.
6. Modern bankers rounding scales magnitude and rounds to twelve places, returns zero for zero, treats a fractional distance from half strictly below epsilon as a tie if epsilon is below half, rounds ties to even and otherwise rounds to nearest even on ties, then restores scale and sign.
7. Commercial returns zero for zero, otherwise adds one floating point spacing away from zero before native nearest-even rounding to precision, except for finite numbers with spacing at least a quarter rounding step where exact decimal quantization rounds halves away from zero.
8. Reject an unknown method and identify the unsupported rounding choice.

**Settings**

- Before validation, round `leaves_to_adjust` to its field precision or, if falsy, integer System Settings `float_precision` or 3.
- A supplied rounding method takes priority over System Settings `rounding_method`. Without either selection use legacy bankers rounding.

**Refused when**

- Reject an unknown method and identify the unsupported rounding choice.

**Edge cases**

- Across leave calculations, `flt` strips string commas and converts to floating point, returning zero for null or conversion failures and rounding only with explicit precision.
- Integer coercion by `cint` tries integer conversion then truncates a float, returning the default (normally zero) on failure or null.
- Legacy scales by ten to the precision and rounds to eight places, then to nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then rescales.
- Modern bankers rounding scales magnitude and rounds to twelve places, returns zero for zero, treats a fractional distance from half strictly below epsilon as a tie if epsilon is below half, rounds ties to even and otherwise rounds to nearest even on ties, then restores scale and sign.
- Commercial returns zero for zero, otherwise adds one floating point spacing away from zero before native nearest-even rounding to precision, except for finite numbers with spacing at least a quarter rounding step where exact decimal quantization rounds halves away from zero.

**Formula**

epsilon = two raised to (binary logarithm of scaled magnitude minus 52)

**Evidence** [leave_adjustment.py L15–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L15-L18) `LeaveAdjustment.before_validate`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

**Tests cited** `TestLeaveAdjustment.test_precision`

---

<a id="h-leave-002"></a>

### H-LEAVE-002 · Compensatory work interval

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

Check employee activity and work date order first. If `half_day` is set without a date, require the missing half day date. If selected, reject a half day date outside the inclusive work interval and explain the bounds. Then check overlap, holidays and attendance in order.

**Conditions**

- If `half_day` is set without a date, require the missing half day date.
- If selected, reject a half day date outside the inclusive work interval and explain the bounds.

**Refused when**

- If `half_day` is set without a date, require the missing half day date.
- If selected, reject a half day date outside the inclusive work interval and explain the bounds.

**Edge cases**

- If `half_day` is set without a date, require the missing half day date.

**Porting notes**

- Related rules are [H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275), [H-LEAVE-260](/kb/rules/h-leave-3/#h-leave-260), [H-LEAVE-261](/kb/rules/h-leave-3/#h-leave-261), [H-LEAVE-262](/kb/rules/h-leave-3/#h-leave-262), [H-LEAVE-264](/kb/rules/h-leave-3/#h-leave-264).

**Evidence** [compensatory_leave_request.py L22–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L22-L32) `CompensatoryLeaveRequest.validate`

---

<a id="h-leave-003"></a>

### H-LEAVE-003 · Compensatory type presence

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

After holiday and attendance checks, reject a missing `leave_type` and ask for a type.

**Conditions**

- After holiday and attendance checks, reject a missing `leave_type` and ask for a type.

**Refused when**

- After holiday and attendance checks, reject a missing `leave_type` and ask for a type.

**Edge cases**

- After holiday and attendance checks, reject a missing `leave_type` and ask for a type.

**Evidence** [compensatory_leave_request.py L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L31-L34) `CompensatoryLeaveRequest.validate`

---

<a id="h-leave-004"></a>

### H-LEAVE-004 · Half day attendance match

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

Collect submitted employee Attendance rows in the inclusive work range with status Present, Work From Home or Half Day. If any are half days, reject unless `half_day` is selected and its date matches at least one such row, identifying the partial dates. Other partial dates need no independent match.

**Conditions**

- Collect submitted employee Attendance rows in the inclusive work range with status Present, Work From Home or Half Day.
- If any are half days, reject unless `half_day` is selected and its date matches at least one such row, identifying the partial dates.
- Other partial dates need no independent match.

**Refused when**

- If any are half days, reject unless `half_day` is selected and its date matches at least one such row, identifying the partial dates.

**Edge cases**

- Other partial dates need no independent match.

**Evidence** [compensatory_leave_request.py L36–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L36-L55) `CompensatoryLeaveRequest.validate_attendance`

**Tests cited** `TestCompensatoryLeaveRequest.test_half_day_compensatory_leave`

---

<a id="h-leave-005"></a>

### H-LEAVE-005 · Attendance coverage

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

Reject insufficient attendance if submitted Present, Work From Home and Half Day records for this employee in the interval number fewer than inclusive work days. Count rows without deduplicating dates.

**Conditions**

- Reject insufficient attendance if submitted Present, Work From Home and Half Day records for this employee in the interval number fewer than inclusive work days.
- Count rows without deduplicating dates.

**Refused when**

- The request fails when qualifying attendance rows are fewer than inclusive days. The employee is told attendance is incomplete for the work interval.

**Edge cases**

- Count rows without deduplicating dates.

**Formula**

required = end minus start in days plus one

**Evidence** [compensatory_leave_request.py L36–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L36-L48) `CompensatoryLeaveRequest.validate_attendance`; [compensatory_leave_request.py L57–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L57-L58) `CompensatoryLeaveRequest.validate_attendance`

---

<a id="h-leave-006"></a>

### H-LEAVE-006 · Holiday coverage

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

Reject when the employee holiday date count falls short of the inclusive work duration, identifying the nonholiday date for one day or the invalid range otherwise.

**Conditions**

- Reject when the employee holiday date count falls short of the inclusive work duration, identifying the nonholiday date for one day or the invalid range otherwise.

**Refused when**

- Reject when the employee holiday date count falls short of the inclusive work duration, identifying the nonholiday date for one day or the invalid range otherwise.

**Edge cases**

- Reject when the employee holiday date count falls short of the inclusive work duration, identifying the nonholiday date for one day or the invalid range otherwise.

**Porting notes**

- Related rules are [H-LEAVE-252](/kb/rules/h-leave-3/#h-leave-252).

**Formula**

required = `work_end_date` − `work_from_date` + 1

**Evidence** [compensatory_leave_request.py L60–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L60-L71) `CompensatoryLeaveRequest.validate_holidays`

---

<a id="h-leave-007"></a>

### H-LEAVE-007 · Compensatory entitlement date

`calculation` · trigger `on_submit` · applies to Compensatory Leave Request · confidence high

Compute inclusive work days less half a day if `half_day` is selected. Look up the employee company period covering the day immediately following work. If none exists, stop and ask for an active period covering that effective date.

**Conditions**

- Compute inclusive work days less half a day if `half_day` is selected.
- If none exists, stop and ask for an active period covering that effective date.

**Steps**

1. Compute inclusive work days less half a day if `half_day` is selected.
2. Look up the employee company period covering the day immediately following work.
3. If none exists, stop and ask for an active period covering that effective date.

**Refused when**

- If the day after work has no covering company period, the request fails and the user must arrange an active period covering that day.

**Porting notes**

- Related rules are [H-LEAVE-268](/kb/rules/h-leave-3/#h-leave-268), [H-LEAVE-269](/kb/rules/h-leave-3/#h-leave-269).

**Formula**

days = `work_end_date` − `work_from_date` + 1 − half day deduction

**Evidence** [compensatory_leave_request.py L73–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L73-L81) `CompensatoryLeaveRequest.on_submit`; [compensatory_leave_request.py L95–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L95-L105) `CompensatoryLeaveRequest.on_submit`

**Tests cited** `TestCompensatoryLeaveRequest.test_half_day_compensatory_leave`, `TestCompensatoryLeaveRequest.test_request_on_leave_period_boundary`

---

<a id="h-leave-008"></a>

### H-LEAVE-008 · Increase an existing compensatory grant

`posting` · trigger `on_submit` · applies to Compensatory Leave Request · confidence high

With a period, take at most one submitted allocation for employee and type covering the effective day inclusively, without explicit order. If found, add the earned days to `new_leaves_allocated` and validate, then persist the resulting total into both new and total quantities. Post the increment from the day after work and store the allocation link on the request. Otherwise create and link a new allocation.

**Conditions**

- With a period, take at most one submitted allocation for employee and type covering the effective day inclusively, without explicit order.
- If found, add the earned days to `new_leaves_allocated` and validate, then persist the resulting total into both new and total quantities.
- Post the increment from the day after work and store the allocation link on the request.
- Otherwise create and link a new allocation.

**Steps**

1. With a period, take at most one submitted allocation for employee and type covering the effective day inclusively, without explicit order.
2. If found, add the earned days to `new_leaves_allocated` and validate, then persist the resulting total into both new and total quantities.
3. Post the increment from the day after work and store the allocation link on the request.
4. Otherwise create and link a new allocation.

**Edge cases**

- With a period, take at most one submitted allocation for employee and type covering the effective day inclusively, without explicit order.
- Otherwise create and link a new allocation.

**Porting notes**

- The read and increment are separate operations.
- Related rules are [H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Positive earned days | Post opposite days on cancellation. |

**Evidence** [compensatory_leave_request.py L79–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L79-L94) `CompensatoryLeaveRequest.on_submit`; [compensatory_leave_request.py L126–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L126-L140) `CompensatoryLeaveRequest.get_existing_allocation`

**Tests cited** `TestCompensatoryLeaveRequest.test_allocation_update_on_submit`, `TestCompensatoryLeaveRequest.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-009"></a>

### H-LEAVE-009 · Start a compensatory grant

`state` · trigger `on_submit` · applies to Compensatory Leave Request · confidence high

When no allocation is found, insert an allocation ignoring insert permissions and submit it. Copy employee, employee name, type and reason as description, use integer carry eligibility from Leave Type, set both quantities to earned days and run from the day after work through the first period end. Save its name on the request.

**Conditions**

- When no allocation is found, insert an allocation ignoring insert permissions and submit it.
- Copy employee, employee name, type and reason as description, use integer carry eligibility from Leave Type, set both quantities to earned days and run from the day after work through the first period end.
- Save its name on the request.

**Steps**

1. When no allocation is found, insert an allocation ignoring insert permissions and submit it.
2. Copy employee, employee name, type and reason as description, use integer carry eligibility from Leave Type, set both quantities to earned days and run from the day after work through the first period end.
3. Save its name on the request.

**Settings**

- Copy employee, employee name, type and reason as description, use integer carry eligibility from Leave Type, set both quantities to earned days and run from the day after work through the first period end.

**Edge cases**

- When no allocation is found, insert an allocation ignoring insert permissions and submit it.

**Porting notes**

- Related rules are [H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-070](/kb/rules/h-leave-1/#h-leave-070).

**Evidence** [compensatory_leave_request.py L142–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L142-L160) `CompensatoryLeaveRequest.create_leave_allocation`; [compensatory_leave_request.py L91–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L91-L94) `CompensatoryLeaveRequest.on_submit`

**Tests cited** `TestCompensatoryLeaveRequest.test_leave_balance_on_submit`, `TestCompensatoryLeaveRequest.test_request_on_leave_period_boundary`

---

<a id="h-leave-010"></a>

### H-LEAVE-010 · Undo compensatory work

`posting` · trigger `on_cancel` · applies to Compensatory Leave Request · confidence high

Only for a linked allocation, subtract inclusive work days less half a day if selected from new days and clamp to zero. Validate and write the resulting total into both new and total fields. Post the full negative work quantity effective the next day even if clamping reduced the subtraction.

**Conditions**

- Only for a linked allocation, subtract inclusive work days less half a day if selected from new days and clamp to zero.
- Post the full negative work quantity effective the next day even if clamping reduced the subtraction.

**Steps**

1. Only for a linked allocation, subtract inclusive work days less half a day if selected from new days and clamp to zero.
2. Validate and write the resulting total into both new and total fields.
3. Post the full negative work quantity effective the next day even if clamping reduced the subtraction.

**Edge cases**

- Only for a linked allocation, subtract inclusive work days less half a day if selected from new days and clamp to zero.
- Post the full negative work quantity effective the next day even if clamping reduced the subtraction.

**Porting notes**

- Related rules are [H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207).

**Formula**

reversal = −(end − start + 1 − half day deduction)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Negative earned days | The allocation remains in place. |

**Evidence** [compensatory_leave_request.py L107–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L107-L124) `CompensatoryLeaveRequest.on_cancel`

**Tests cited** `TestCompensatoryLeaveRequest.test_leave_balance_on_cancel`, `TestCompensatoryLeaveRequest.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-011"></a>

### H-LEAVE-011 · Select compensatory leave

`defaulting` · trigger `client` · applies to Compensatory Leave Request · confidence high

Refresh limits leave types to compensatory ones. Changing `half_day` makes its date required exactly when the flag equals one.

**Conditions**

- Changing `half_day` makes its date required exactly when the flag equals one.

**Steps**

1. Refresh limits leave types to compensatory ones.
2. Changing `half_day` makes its date required exactly when the flag equals one.

**Settings**

- Refresh limits leave types to compensatory ones.

**Evidence** [compensatory_leave_request.js L1–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.js#L1-L21) `<module>`

---

<a id="h-leave-012"></a>

### H-LEAVE-012 · Holiday assignment boundaries

`validation` · trigger `validate` · applies to Holiday List Assignment · confidence high

The start and end properties return the linked list bounds or null without a list. Before duplicate checking, reject an assignment start outside the inclusive list dates and explain the range constraint.

**Conditions**

- The start and end properties return the linked list bounds or null without a list.
- Before duplicate checking, reject an assignment start outside the inclusive list dates and explain the range constraint.

**Refused when**

- Before duplicate checking, reject an assignment start outside the inclusive list dates and explain the range constraint.

**Edge cases**

- The start and end properties return the linked list bounds or null without a list.

**Evidence** [holiday_list_assignment.py L42–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L42-L48) `HolidayListAssignment.validate_assignment_start_date`; [holiday_list_assignment.py L21–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L21-L23) `HolidayListAssignment.validate`; [holiday_list_assignment.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L14-L15) `HolidayListAssignment.holiday_list_start`; [holiday_list_assignment.py L18–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L18-L19) `HolidayListAssignment.holiday_list_end`

---

<a id="h-leave-013"></a>

### H-LEAVE-013 · Duplicate calendar assignment

`validation` · trigger `validate` · applies to Holiday List Assignment · confidence high

Reject any submitted assignment for the same `assigned_to` and start date, linking the duplicate. Neither target category nor list nor current name narrows the search.

**Conditions**

- Reject any submitted assignment for the same `assigned_to` and start date, linking the duplicate.

**Refused when**

- Reject any submitted assignment for the same `assigned_to` and start date, linking the duplicate.

**Evidence** [holiday_list_assignment.py L25–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L25-L40) `HolidayListAssignment.validate_existing_assignment`

**Tests cited** `IntegrationTestHolidayListAssignment.test_exisitng_assignment`

---

<a id="h-leave-014"></a>

### H-LEAVE-014 · Holiday assignment target

`defaulting` · trigger `client` · applies to Holiday List Assignment · confidence high

Refresh labels the target using `applicable_for`. Changing category relabels it, shows employee details only for Employee and clears target, name and company. Selecting a nonempty employee fetches and fills name and company.

**Conditions**

- Changing category relabels it, shows employee details only for Employee and clears target, name and company.

**Steps**

1. Refresh labels the target using `applicable_for`.
2. Changing category relabels it, shows employee details only for Employee and clears target, name and company.
3. Selecting a nonempty employee fetches and fills name and company.

**Edge cases**

- Selecting a nonempty employee fetches and fills name and company.

**Evidence** [holiday_list_assignment.js L4–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.js#L4-L37) `<module>`; [holiday_list_assignment.js L54–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.js#L54-L56) `<module>`

---

<a id="h-leave-015"></a>

### H-LEAVE-015 · Calendar start default

`defaulting` · trigger `client` · applies to Holiday List Assignment · confidence high

Selecting a holiday list copies its start to the assignment date and displays both list bounds. Clearing the list leaves them unchanged.

**Steps**

1. Selecting a holiday list copies its start to the assignment date and displays both list bounds.
2. Clearing the list leaves them unchanged.

**Edge cases**

- Clearing the list leaves them unchanged.

**Evidence** [holiday_list_assignment.js L38–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.js#L38-L53) `<module>`

---

<a id="h-leave-016"></a>

### H-LEAVE-016 · Preview adjusted allocation

`calculation` · trigger `before_save` · applies to Leave Adjustment · confidence high

Before saving, set `leaves_after_adjustment` from floating allocated and adjustment days, adding for Allocate and subtracting for Reduce. Other choices leave the result unchanged.

**Conditions**

- Before saving, set `leaves_after_adjustment` from floating allocated and adjustment days, adding for Allocate and subtracting for Reduce.

**Steps**

1. Before saving, set `leaves_after_adjustment` from floating allocated and adjustment days, adding for Allocate and subtracting for Reduce.
2. Other choices leave the result unchanged.

**Edge cases**

- Other choices leave the result unchanged.

**Formula**

result = `allocated_leaves` ± `leaves_to_adjust`

**Evidence** [leave_adjustment.py L23–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L23-L27) `LeaveAdjustment.set_leaves_after_adjustment`; [leave_adjustment.py L20–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L20-L21) `LeaveAdjustment.before_save`

**Tests cited** `TestLeaveAdjustment.test_increase_balance_with_adjustment`, `TestLeaveAdjustment.test_decrease_balance_with_adjustment`

---

<a id="h-leave-017"></a>

### H-LEAVE-017 · One adjustment per grant

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

First reject a submitted adjustment already matching employee and allocation and direct the user to amend it. Then check nonzero quantity, allocation ceiling and available balance.

**Conditions**

- First reject a submitted adjustment already matching employee and allocation and direct the user to amend it.
- Then check nonzero quantity, allocation ceiling and available balance.

**Refused when**

- First reject a submitted adjustment already matching employee and allocation and direct the user to amend it.

**Edge cases**

- Then check nonzero quantity, allocation ceiling and available balance.

**Evidence** [leave_adjustment.py L35–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L35-L46) `LeaveAdjustment.validate_duplicate_leave_adjustment`; [leave_adjustment.py L29–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L29-L33) `LeaveAdjustment.validate`

**Tests cited** `TestLeaveAdjustment.test_duplicate_leave_adjustment`

---

<a id="h-leave-018"></a>

### H-LEAVE-018 · Zero adjustment

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

Reject a quantity equal to zero and request a nonzero change. This test alone permits negative quantities.

**Conditions**

- Reject a quantity equal to zero and request a nonzero change.

**Refused when**

- Reject a quantity equal to zero and request a nonzero change.

**Edge cases**

- Reject a quantity equal to zero and request a nonzero change.
- This test alone permits negative quantities.

**Porting notes**

- Preserve the separate nonnegative field constraint in [H-LEAVE-314](/kb/rules/h-leave-3/#h-leave-314).

**Evidence** [leave_adjustment.py L48–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L48-L50) `LeaveAdjustment.validate_non_zero_adjustment`

---

<a id="h-leave-019"></a>

### H-LEAVE-019 · Adjustment ceiling

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

Skip Reduce. Otherwise reject the sum of floating allocated and adjustment days above a truthy Leave Type maximum, reporting type and limit. Equality passes.

**Conditions**

- Skip Reduce.
- Otherwise reject the sum of floating allocated and adjustment days above a truthy Leave Type maximum, reporting type and limit.

**Settings**

- Otherwise reject the sum of floating allocated and adjustment days above a truthy Leave Type maximum, reporting type and limit.

**Refused when**

- For a change other than Reduce, refuse an adjusted total above the configured nonzero maximum and identify the type and its limit.

**Edge cases**

- Otherwise reject the sum of floating allocated and adjustment days above a truthy Leave Type maximum, reporting type and limit.

**Formula**

proposed = `allocated_leaves` + `leaves_to_adjust`

**Evidence** [leave_adjustment.py L52–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L52-L65) `LeaveAdjustment.validate_over_allocation`

**Tests cited** `TestLeaveAdjustment.test_adjustment_for_over_allocation`

---

<a id="h-leave-020"></a>

### H-LEAVE-020 · Adjustment balance floor

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

Skip Allocate. Otherwise reject if the employee and type balance on `posting_date` is below the adjustment, identifying the employee, type and available balance.

**Conditions**

- Skip Allocate.
- Otherwise reject if the employee and type balance on `posting_date` is below the adjustment, identifying the employee, type and available balance.

**Refused when**

- For a change other than Allocate, refuse a reduction larger than the balance at the posting date and show the employee, type and available days.

**Edge cases**

- Otherwise reject if the employee and type balance on `posting_date` is below the adjustment, identifying the employee, type and available balance.

**Porting notes**

- Related rules are [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141).

**Evidence** [leave_adjustment.py L67–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L67-L80) `LeaveAdjustment.validate_leave_balance`

**Tests cited** `TestLeaveAdjustment.test_adjustment_for_negative_leave_balance`, `TestLeaveAdjustment.test_decrease_balance_after_leave_is_applied`, `TestLeaveAdjustment.test_back_dated_leave_adjustment`

---

<a id="h-leave-021"></a>

### H-LEAVE-021 · Adjustment movement

`posting` · trigger `on_submit / on_cancel` · applies to Leave Adjustment · confidence high

Use the adjustment interval and the unpaid flag from Leave Type. On submission send positive input for Allocate and negated input otherwise to ledger creation. On cancellation pass the same arguments in cancellation mode.

**Conditions**

- On submission send positive input for Allocate and negated input otherwise to ledger creation.
- On cancellation pass the same arguments in cancellation mode.

**Steps**

1. Use the adjustment interval and the unpaid flag from Leave Type.
2. On submission send positive input for Allocate and negated input otherwise to ledger creation.
3. On cancellation pass the same arguments in cancellation mode.

**Settings**

- Use the adjustment interval and the unpaid flag from Leave Type.

**Edge cases**

- On submission send positive input for Allocate and negated input otherwise to ledger creation.

**Porting notes**

- Related rules are [H-LEAVE-045](/kb/rules/h-leave-1/#h-leave-045), [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047).

**Formula**

movement = `leaves_to_adjust` for Allocate, else its negative

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Signed adjustment days | Cancel the linked posting. |

**Evidence** [leave_adjustment.py L88–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L88-L99) `LeaveAdjustment.create_leave_ledger_entry`; [leave_adjustment.py L82–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L82-L83) `LeaveAdjustment.on_submit`; [leave_adjustment.py L85–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L85-L86) `LeaveAdjustment.on_cancel`

**Tests cited** `TestLeaveAdjustment.test_increase_balance_with_adjustment`, `TestLeaveAdjustment.test_decrease_balance_with_adjustment`, `TestLeaveAdjustment.test_back_dated_leave_adjustment`, `TestLeaveAdjustment.test_reduction_type_adjustment_while_carry_forwarding_leaves`, `TestLeaveAdjustment.test_allocate_type_adjustment_while_carry_forwarding_leaves`

---

<a id="h-leave-022"></a>

### H-LEAVE-022 · Find a covering grant

`integration` · trigger `api:hrms.hr.doctype.leave_adjustment.leave_adjustment.get_leave_allocation_for_posting_date` · applies to Leave Adjustment · confidence high

Return visible submitted allocation names for the employee and type whose inclusive date interval contains the posting date. Apply the default descending creation order without a page cap under [H-LEAVE-398](/kb/rules/h-leave-4/#h-leave-398).

**Steps**

1. Return visible submitted allocation names for the employee and type whose inclusive date interval contains the posting date.
2. Apply the default descending creation order without a page cap under [H-LEAVE-398](/kb/rules/h-leave-4/#h-leave-398).

**Evidence** [leave_adjustment.py L103–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L103-L119) `get_leave_allocation_for_posting_date`

---

<a id="h-leave-023"></a>

### H-LEAVE-023 · Adjustment type search

`integration` · trigger `api:hrms.hr.doctype.leave_adjustment.leave_adjustment.get_allocated_leave_types` · applies to Leave Adjustment · confidence high

Sanitize the search inputs and list visible submitted allocations for the filter employee as type and allocation name pairs. Ignore search text, explicit paging inputs and dates. Apply [H-LEAVE-398](/kb/rules/h-leave-4/#h-leave-398) for default ordering.

**Steps**

1. Sanitize the search inputs and list visible submitted allocations for the filter employee as type and allocation name pairs.
2. Ignore search text, explicit paging inputs and dates. Apply [H-LEAVE-398](/kb/rules/h-leave-4/#h-leave-398) for default ordering.

**Evidence** [leave_adjustment.py L122–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L122-L141) `get_allocated_leave_types`

---

<a id="h-leave-024"></a>

### H-LEAVE-024 · Adjustment allocation selection

`defaulting` · trigger `client` · applies to Leave Adjustment · confidence high

On refresh offer ledger access and use employee allocation search for types. On a nonempty change to employee, type or posting date with all three present, take the first covering allocation. If none exists, notify the user and clear the allocation. Incomplete inputs skip the lookup. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Conditions**

- On refresh offer ledger access and use employee allocation search for types.
- On a nonempty change to employee, type or posting date with all three present, take the first covering allocation.
- If none exists, notify the user and clear the allocation.
- Incomplete inputs skip the lookup.

**Steps**

1. On refresh offer ledger access and use employee allocation search for types.
2. On a nonempty change to employee, type or posting date with all three present, take the first covering allocation.
3. If none exists, notify the user and clear the allocation.
4. Incomplete inputs skip the lookup.
5. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Edge cases**

- On a nonempty change to employee, type or posting date with all three present, take the first covering allocation.

**Evidence** [leave_adjustment.js L1–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.js#L1-L57) `<module>`

---

<a id="h-leave-025"></a>

### H-LEAVE-025 · Unique block dates

`validation` · trigger `validate` · applies to Leave Block List · confidence high

Reject a repeated `block_date` in child order and identify the duplicated date.

**Conditions**

- Reject a repeated `block_date` in child order and identify the duplicated date.

**Refused when**

- Reject a repeated `block_date` in child order and identify the duplicated date.

**Evidence** [leave_block_list.py L14–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L14-L20) `LeaveBlockList.validate`

---

<a id="h-leave-026"></a>

### H-LEAVE-026 · Append weekly blocks

`state` · trigger `api:hrms.hr.doctype.leave_block_list.leave_block_list.LeaveBlockList.set_weekly_off_dates` · applies to Leave Block List · confidence high

Walk dates from parsed start through end inclusive in ascending order. Append date and supplied reason only for requested weekday names missing from existing parsed dates. A reversed range adds nothing.

**Conditions**

- Append date and supplied reason only for requested weekday names missing from existing parsed dates.

**Steps**

1. Walk dates from parsed start through end inclusive in ascending order.
2. Append date and supplied reason only for requested weekday names missing from existing parsed dates.
3. A reversed range adds nothing.

**Edge cases**

- Append date and supplied reason only for requested weekday names missing from existing parsed dates.

**Evidence** [leave_block_list.py L23–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L23-L26) `LeaveBlockList.set_weekly_off_dates`; [leave_block_list.py L28–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L28-L42) `LeaveBlockList.get_block_dates_from_date`

---

<a id="h-leave-027"></a>

### H-LEAVE-027 · Weekly block inputs

`defaulting` · trigger `client` · applies to Leave Block List · confidence high

The add action requires both dates, weekday choices and reason. All weekdays start unchecked with a select-all option. Send these inputs to the weekly append method, mark the form dirty and close the dialog.

**Conditions**

- The add action requires both dates, weekday choices and reason.
- All weekdays start unchecked with a select-all option.

**Steps**

1. The add action requires both dates, weekday choices and reason.
2. All weekdays start unchecked with a select-all option.
3. Send these inputs to the weekly append method, mark the form dirty and close the dialog.

**Evidence** [leave_block_list.js L1–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.js#L1-L99) `<module>`

---

<a id="h-leave-028"></a>

### H-LEAVE-028 · Company blocks and exemptions

`permission` · trigger `called-by:get_applicable_block_dates` · applies to Leave Block List · confidence high

Default the employee from the session user and missing company from that employee. With company, collect all company lists applying to every department, restricting type when supplied to that type, blank or null via membership. For each candidate including departmental lists, omit a list with an allow row for this session user unless `all_lists` is true.

**Conditions**

- Default the employee from the session user and missing company from that employee.
- With company, collect all company lists applying to every department, restricting type when supplied to that type, blank or null via membership.
- For each candidate including departmental lists, omit a list with an allow row for this session user unless `all_lists` is true.

**Steps**

1. Default the employee from the session user and missing company from that employee.
2. With company, collect all company lists applying to every department, restricting type when supplied to that type, blank or null via membership.
3. For each candidate including departmental lists, omit a list with an allow row for this session user unless `all_lists` is true.

**Edge cases**

- Default the employee from the session user and missing company from that employee.

**Porting notes**

- Related rules are [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029).

**Evidence** [leave_block_list.py L58–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L58-L78) `get_applicable_block_lists`; [leave_block_list.py L61–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L61-L64) `get_applicable_block_lists.add_block_list`; [leave_block_list.py L92–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L92-L97) `is_user_in_allow_list`

**Tests cited** `TestLeaveBlockList.test_get_applicable_block_dates_for_allowed_user`, `TestLeaveBlockList.test_get_applicable_block_dates_all_lists`, `TestLeaveBlockList.test_get_applicable_block_dates_all_lists_for_leave_type`, `TestLeaveBlockList.test_get_applicable_block_dates_for_allowed_user_for_leave_type`

---

<a id="h-leave-029"></a>

### H-LEAVE-029 · Department blocks and date retrieval

`integration` · trigger `called-by:validate_block_days / show_block_day_warning / add_block_dates` · applies to Leave Block List · confidence high

With an employee and department, include its linked block list through the same exemption check if either type is missing or both agree. Deduplicate list names as a set. Return all child dates and reasons for applicable parents between parsed endpoints inclusive without explicit ordering.

**Conditions**

- With an employee and department, include its linked block list through the same exemption check if either type is missing or both agree.
- Return all child dates and reasons for applicable parents between parsed endpoints inclusive without explicit ordering.

**Steps**

1. With an employee and department, include its linked block list through the same exemption check if either type is missing or both agree.
2. Deduplicate list names as a set.
3. Return all child dates and reasons for applicable parents between parsed endpoints inclusive without explicit ordering.

**Edge cases**

- With an employee and department, include its linked block list through the same exemption check if either type is missing or both agree.
- Return all child dates and reasons for applicable parents between parsed endpoints inclusive without explicit ordering.

**Evidence** [leave_block_list.py L80–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L80-L89) `get_applicable_block_lists`; [leave_block_list.py L45–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L45-L55) `get_applicable_block_dates`

**Tests cited** `TestLeaveBlockList.test_get_applicable_block_dates`, `TestLeaveBlockList.test_get_applicable_block_dates_all_lists_for_leave_type`

---

<a id="h-leave-030"></a>

### H-LEAVE-030 · Period length

`validation` · trigger `validate` · applies to Leave Period · confidence high

Reject an end on or before the start and request a later end. Then check for overlapping periods using company and both dates.

**Conditions**

- Reject an end on or before the start and request a later end.

**Refused when**

- Reject an end on or before the start and request a later end.

**Porting notes**

- Related rules are [H-LEAVE-264](/kb/rules/h-leave-3/#h-leave-264).

**Evidence** [leave_period.py L14–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L14-L16) `LeavePeriod.validate`; [leave_period.py L18–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L18-L20) `LeavePeriod.validate_dates`

---

<a id="h-leave-031"></a>

### H-LEAVE-031 · Annual period default

`defaulting` · trigger `client` · applies to Leave Period · confidence high

On start change with a start and no end, set the end twelve months later less one day. On load constrain departments by company.

**Conditions**

- On start change with a start and no end, set the end twelve months later less one day.
- On load constrain departments by company.

**Steps**

1. On start change with a start and no end, set the end twelve months later less one day.
2. On load constrain departments by company.

**Edge cases**

- On start change with a start and no end, set the end twelve months later less one day.

**Formula**

end = start + 12 months − one day

**Evidence** [leave_period.js L1–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.js#L1-L20) `<module>`

---

<a id="h-leave-032"></a>

### H-LEAVE-032 · Annual policy limit

`validation` · trigger `validate` · applies to Leave Policy · confidence high

For each present policy detail read its Leave Type maximum. Reject `annual_allocation` above a strictly positive maximum and report the type and limit. Zero or negative maxima impose no check.

**Conditions**

- For each present policy detail read its Leave Type maximum.
- Reject `annual_allocation` above a strictly positive maximum and report the type and limit.
- Zero or negative maxima impose no check.

**Settings**

- For each present policy detail read its Leave Type maximum.

**Refused when**

- Reject `annual_allocation` above a strictly positive maximum and report the type and limit.

**Edge cases**

- Zero or negative maxima impose no check.

**Evidence** [leave_policy.py L11–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.py#L11-L22) `LeavePolicy.validate`

**Tests cited** `TestLeavePolicy.test_max_leave_allowed`

---

<a id="h-leave-033"></a>

### H-LEAVE-033 · Assign a submitted policy

`defaulting` · trigger `client` · applies to Leave Policy · confidence high

Only for submitted policies, offer creation of an individual assignment or open a fresh bulk control panel. Prefill the policy in either route.

**Conditions**

- Only for submitted policies, offer creation of an individual assignment or open a fresh bulk control panel.

**Steps**

1. Only for submitted policies, offer creation of an individual assignment or open a fresh bulk control panel.
2. Prefill the policy in either route.

**Evidence** [leave_policy.js L4–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.js#L4-L32) `<module>`

---

<a id="h-leave-034"></a>

### H-LEAVE-034 · Policy detail default

`defaulting` · trigger `client` · applies to Leave Policy · confidence high

Selecting a child leave type fetches its maximum and on response sets `annual_allocation` to that value. Clearing the type blanks the quantity. Refresh the detail table after either write.

**Conditions**

- Selecting a child leave type fetches its maximum and on response sets `annual_allocation` to that value.
- Refresh the detail table after either write.

**Steps**

1. Selecting a child leave type fetches its maximum and on response sets `annual_allocation` to that value.
2. Clearing the type blanks the quantity.
3. Refresh the detail table after either write.

**Settings**

- Selecting a child leave type fetches its maximum and on response sets `annual_allocation` to that value.

**Evidence** [leave_policy.js L34–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.js#L34-L57) `<module>`

---

<a id="h-leave-035"></a>

### H-LEAVE-035 · Unpaid classification

`validation` · trigger `validate` · applies to Leave Type · confidence high

When `is_lwp` is set, search every allocation of this type covering today inclusively regardless of status. Reject any match and list the allocations preventing unpaid classification. Next check type combinations and earned ceiling changes.

**Conditions**

- When `is_lwp` is set, search every allocation of this type covering today inclusively regardless of status.
- Reject any match and list the allocations preventing unpaid classification.

**Refused when**

- When unpaid classification is requested and a grant spans today, refuse the change and list the conflicting allocations.

**Evidence** [leave_type.py L12–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L12-L15) `LeaveType.validate`; [leave_type.py L17–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L17-L30) `LeaveType.validate_lwp`

---

<a id="h-leave-036"></a>

### H-LEAVE-036 · Compensatory versus earned

`validation` · trigger `validate` · applies to Leave Type · confidence high

Reject simultaneous compensatory and earned flags and ask to remove one because their allocation triggers differ.

**Conditions**

- Reject simultaneous compensatory and earned flags and ask to remove one because their allocation triggers differ.

**Refused when**

- Reject simultaneous compensatory and earned flags and ask to remove one because their allocation triggers differ.

**Evidence** [leave_type.py L32–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L32-L43) `LeaveType.validate_leave_types`

---

<a id="h-leave-037"></a>

### H-LEAVE-037 · Pay categories

`validation` · trigger `validate` · applies to Leave Type · confidence high

Reject simultaneous unpaid and partial pay flags and require a single pay category.

**Conditions**

- Reject simultaneous unpaid and partial pay flags and require a single pay category.

**Refused when**

- Reject simultaneous unpaid and partial pay flags and require a single pay category.

**Evidence** [leave_type.py L45–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L45-L46) `LeaveType.validate_leave_types`

---

<a id="h-leave-038"></a>

### H-LEAVE-038 · Partial pay fraction

`validation` · trigger `validate` · applies to Leave Type · confidence high

When `is_ppl` is enabled, reject a daily salary fraction below zero or above one and explain the inclusive limits.

**Conditions**

- When `is_ppl` is enabled, reject a daily salary fraction below zero or above one and explain the inclusive limits.

**Settings**

- When `is_ppl` is enabled, reject a daily salary fraction below zero or above one and explain the inclusive limits.

**Refused when**

- When `is_ppl` is enabled, reject a daily salary fraction below zero or above one and explain the inclusive limits.

**Edge cases**

- When `is_ppl` is enabled, reject a daily salary fraction below zero or above one and explain the inclusive limits.

**Evidence** [leave_type.py L48–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L48-L51) `LeaveType.validate_leave_types`

---

<a id="h-leave-039"></a>

### H-LEAVE-039 · Earned ceiling warning

`validation` · trigger `validate` · applies to Leave Type · confidence high

If the previous saved version was earned and its maximum exceeds the new maximum, check cached existence of any allocation for this type spanning today, irrespective of status. Warn about possible scheduler errors only on a match and allow saving.

**Conditions**

- If the previous saved version was earned and its maximum exceeds the new maximum, check cached existence of any allocation for this type spanning today, irrespective of status.
- Warn about possible scheduler errors only on a match and allow saving.

**Evidence** [leave_type.py L53–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L53-L72) `LeaveType.validate_allocated_earned_leave`

---

<a id="h-leave-040"></a>

### H-LEAVE-040 · Salary cache invalidation

`integration` · trigger `clear_cache` · applies to Leave Type · confidence high

Clearing a leave type first deletes the salary slip leave type map cache and then returns the parent cache clearing result.

**Evidence** [leave_type.py L74–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L74-L78) `LeaveType.clear_cache`

---

<a id="h-leave-041"></a>

### H-LEAVE-041 · Earned day choices

`defaulting` · trigger `client` · applies to Leave Type · confidence high

On frequency change offer first and last day. Insert the joining date choice between them only for Monthly.

**Conditions**

- On frequency change offer first and last day.
- Insert the joining date choice between them only for Monthly.

**Steps**

1. On frequency change offer first and last day.
2. Insert the joining date choice between them only for Monthly.

**Evidence** [leave_type.js L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.js#L1-L15) `<module>`

---

<a id="h-leave-042"></a>

### H-LEAVE-042 · Ledger interval

`validation` · trigger `validate` · applies to Leave Ledger Entry · confidence high

Reject a parsed start later than the end and identify both dates. Same-day postings pass.

**Conditions**

- Reject a parsed start later than the end and identify both dates.

**Refused when**

- Reject a parsed start later than the end and identify both dates.

**Evidence** [leave_ledger_entry.py L18–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L18-L29) `LeaveLedgerEntry.validate`

---

<a id="h-leave-043"></a>

### H-LEAVE-043 · Direct ledger cancellation

`state` · trigger `on_cancel` · applies to Leave Ledger Entry · confidence high

When cancelling an expiry, clear expired on the allocation named by the transaction. Reject other direct cancellations as restricted to expiries unless the transaction is a Leave Adjustment, which passes without this write.

**Conditions**

- When cancelling an expiry, clear expired on the allocation named by the transaction.
- Reject other direct cancellations as restricted to expiries unless the transaction is a Leave Adjustment, which passes without this write.

**Steps**

1. When cancelling an expiry, clear expired on the allocation named by the transaction.
2. Reject other direct cancellations as restricted to expiries unless the transaction is a Leave Adjustment, which passes without this write.

**Refused when**

- Reject other direct cancellations as restricted to expiries unless the transaction is a Leave Adjustment, which passes without this write.

**Edge cases**

- Reject other direct cancellations as restricted to expiries unless the transaction is a Leave Adjustment, which passes without this write.

**Evidence** [leave_ledger_entry.py L31–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L31-L36) `LeaveLedgerEntry.on_cancel`

---

<a id="h-leave-044"></a>

### H-LEAVE-044 · Protect allocations with applications

`validation` · trigger `on_cancel` · applies to Leave Ledger Entry · confidence high

Before deleting allocation movements, find all application ledger rows for the same employee and type fully contained in the proposed ledger interval, including equal bounds and without status restriction. Reject any match with references to the allocation and linked applications.

**Conditions**

- Before deleting allocation movements, find all application ledger rows for the same employee and type fully contained in the proposed ledger interval, including equal bounds and without status restriction.
- Reject any match with references to the allocation and linked applications.

**Refused when**

- When deleting allocation movements, refuse any fully contained application movement for the employee and type. Identify the allocation and the applications preventing deletion.

**Edge cases**

- Before deleting allocation movements, find all application ledger rows for the same employee and type fully contained in the proposed ledger interval, including equal bounds and without status restriction.

**Evidence** [leave_ledger_entry.py L39–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L39-L63) `validate_leave_allocation_against_leave_application`; [leave_ledger_entry.py L88–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L88-L91) `delete_ledger_entry`

---

<a id="h-leave-045"></a>

### H-LEAVE-045 · Ledger creation contract

`posting` · trigger `called-by:LeaveAllocation.create_leave_ledger_entry / LeaveApplication.create_leave_ledger_entry / LeaveAdjustment.create_leave_ledger_entry / LeaveEncashment.create_leave_ledger_entry / LeaveAllocation.on_update_after_submit / LeaveApplication.on_submit / LeaveApplication.create_separate_ledger_entries / LeaveApplication.create_ledger_entry_for_intermediate_allocation_expiry / expire_allocation / expire_carried_forward_allocation` · applies to Leave Ledger Entry · confidence high

Start with employee, employee name, leave type and transaction type and name from the reference, defaulting carry, expired and unpaid flags to zero. Overlay all supplied arguments. Unless submit is false, submit the resulting entry ignoring permissions. Otherwise invoke ledger deletion.

**Conditions**

- Start with employee, employee name, leave type and transaction type and name from the reference, defaulting carry, expired and unpaid flags to zero.
- Unless submit is false, submit the resulting entry ignoring permissions.
- Otherwise invoke ledger deletion.

**Steps**

1. Start with employee, employee name, leave type and transaction type and name from the reference, defaulting carry, expired and unpaid flags to zero.
2. Overlay all supplied arguments.
3. Unless submit is false, submit the resulting entry ignoring permissions.
4. Otherwise invoke ledger deletion.

**Edge cases**

- Start with employee, employee name, leave type and transaction type and name from the reference, defaulting carry, expired and unpaid flags to zero.
- Otherwise invoke ledger deletion.

**Porting notes**

- Related rules are [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Caller supplies signed days | Delete by transaction name plus matched expiry. |

**Evidence** [leave_ledger_entry.py L66–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L66-L85) `create_leave_ledger_entry`

**Tests cited** `TestLeaveAllocation.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveApplication.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveEncashment.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-046"></a>

### H-LEAVE-046 · Identify related expiry

`integration` · trigger `on_cancel` · applies to Leave Ledger Entry · confidence high

Find one nonexpired allocation ledger creation timestamp by transaction name and format its calendar date. Find one submitted expired noncarry row for employee and type whose creation starts with that date. Neither lookup specifies ordering. A missing timestamp yields an empty prefix that can match any creation day.

**Conditions**

- Find one submitted expired noncarry row for employee and type whose creation starts with that date.
- A missing timestamp yields an empty prefix that can match any creation day.

**Steps**

1. Find one nonexpired allocation ledger creation timestamp by transaction name and format its calendar date.
2. Find one submitted expired noncarry row for employee and type whose creation starts with that date.
3. Neither lookup specifies ordering.
4. A missing timestamp yields an empty prefix that can match any creation day.

**Edge cases**

- A missing timestamp yields an empty prefix that can match any creation day.

**Porting notes**

- The second lookup does not require the same transaction.

**Evidence** [leave_ledger_entry.py L102–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L102-L127) `get_previous_expiry_ledger_entry`

---

<a id="h-leave-047"></a>

### H-LEAVE-047 · Remove transaction history

`posting` · trigger `on_cancel` · applies to Leave Ledger Entry · confidence high

On ledger deletion check linked applications only for allocation transactions. Delete every row matching the transaction name regardless of type or matching the separately selected expiry name, bypassing individual cancellation hooks.

**Conditions**

- On ledger deletion check linked applications only for allocation transactions.

**Steps**

1. On ledger deletion check linked applications only for allocation transactions.
2. Delete every row matching the transaction name regardless of type or matching the separately selected expiry name, bypassing individual cancellation hooks.

**Porting notes**

- Related rules are [H-LEAVE-044](/kb/rules/h-leave-1/#h-leave-044), [H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046).
- An absent creation timestamp can widen the expiry match. The deletion key also assumes transaction names are unique across types.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | All matched days removed | Physical deletion does not reset allocation expiry through a document event. |

**Evidence** [leave_ledger_entry.py L88–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L88-L99) `delete_ledger_entry`

**Tests cited** `TestLeaveAllocation.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveApplication.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveEncashment.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-048"></a>

### H-LEAVE-048 · Nightly expiry selection

`automation` · trigger `scheduler:daily_long` · applies to Leave Ledger Entry · confidence high

Collect Leave Type names with positive carry expiry days, substituting a list containing an empty string if none. Scan allocation ledger entries ending strictly before today without an outer status or expiry filter. Exclude any with a different submitted allocation row sharing transaction name and either matching carry flag or being noncarry with type outside that list. For each survivor use transaction name as allocation name and dispatch carried rows to carry expiry and others to ordinary expiry.

**Conditions**

- Collect Leave Type names with positive carry expiry days, substituting a list containing an empty string if none.
- Scan allocation ledger entries ending strictly before today without an outer status or expiry filter.
- Exclude any with a different submitted allocation row sharing transaction name and either matching carry flag or being noncarry with type outside that list.
- For each survivor use transaction name as allocation name and dispatch carried rows to carry expiry and others to ordinary expiry.

**Steps**

1. Collect Leave Type names with positive carry expiry days, substituting a list containing an empty string if none.
2. Scan allocation ledger entries ending strictly before today without an outer status or expiry filter.
3. Exclude any with a different submitted allocation row sharing transaction name and either matching carry flag or being noncarry with type outside that list.
4. For each survivor use transaction name as allocation name and dispatch carried rows to carry expiry and others to ordinary expiry.

**Settings**

- Collect Leave Type names with positive carry expiry days, substituting a list containing an empty string if none.

**Edge cases**

- Collect Leave Type names with positive carry expiry days, substituting a list containing an empty string if none.
- Scan allocation ledger entries ending strictly before today without an outer status or expiry filter.

**Porting notes**

- Multiple credits with the same carry flag can suppress each other.
- Related rules are [H-LEAVE-049](/kb/rules/h-leave-1/#h-leave-049), [H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050), [H-LEAVE-051](/kb/rules/h-leave-1/#h-leave-051).

**Evidence** [leave_ledger_entry.py L130–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L130-L184) `process_expired_allocation`; [leave_ledger_entry.py L187–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L187-L193) `create_expiry_ledger_entry`; [hooks.py L279–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L279-L282) `<module>`

**Tests cited** `TestLeaveAllocation.test_carry_forward_leaves_expiry`, `TestLeaveAllocation.test_carry_forward_leaves_expiry_after_partially_used_leaves`, `TestLeaveAllocation.test_carry_forward_leaves_expiry_after_completely_used_leaves`

---

<a id="h-leave-049"></a>

### H-LEAVE-049 · Ordinary expiry access

`permission` · trigger `api:hrms.hr.doctype.leave_ledger_entry.leave_ledger_entry.expire_allocation` · applies to Leave Ledger Entry · confidence high

For a POST string decode JSON and reload the allocation by name. Accept an object directly. Skip cancelled allocations, treating missing status as draft. Refuse expiry for a caller lacking write permission on the allocation with an access error.

**Conditions**

- Skip cancelled allocations, treating missing status as draft.
- Refuse expiry for a caller lacking write permission on the allocation with an access error.

**Steps**

1. For a POST string decode JSON and reload the allocation by name.
2. Accept an object directly.
3. Skip cancelled allocations, treating missing status as draft.
4. Refuse expiry for a caller lacking write permission on the allocation with an access error.

**Refused when**

- Refuse expiry for a caller lacking write permission on the allocation with an access error.

**Edge cases**

- Skip cancelled allocations, treating missing status as draft.

**Evidence** [leave_ledger_entry.py L210–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L210-L224) `expire_allocation`

**Tests cited** `TestLeaveLedgerEntry.test_expire_allocation`

---

<a id="h-leave-050"></a>

### H-LEAVE-050 · Expire ordinary balance

`posting` · trigger `api:hrms.hr.doctype.leave_ledger_entry.leave_ledger_entry.expire_allocation` · applies to Leave Ledger Entry · confidence high

Sum all submitted ledger days of the employee and type ending on or before allocation end without a lower bound or transaction filter. For a nonzero sum post its floating negative as expired noncarry allocation days on the supplied expiry date or allocation end. Mark the allocation expired even for zero or missing sum. A negative balance generates a positive movement.

**Conditions**

- The allocation is not cancelled and the write check in [H-LEAVE-049](/kb/rules/h-leave-1/#h-leave-049) has succeeded.
- Sum all submitted ledger days of the employee and type ending on or before allocation end without a lower bound or transaction filter.
- For a nonzero sum post its floating negative as expired noncarry allocation days on the supplied expiry date or allocation end.
- Mark the allocation expired even for zero or missing sum.

**Steps**

1. Sum all submitted ledger days of the employee and type ending on or before allocation end without a lower bound or transaction filter.
2. For a nonzero sum post its floating negative as expired noncarry allocation days on the supplied expiry date or allocation end.
3. Mark the allocation expired even for zero or missing sum.
4. A negative balance generates a positive movement.

**Edge cases**

- Sum all submitted ledger days of the employee and type ending on or before allocation end without a lower bound or transaction filter.
- For a nonzero sum post its floating negative as expired noncarry allocation days on the supplied expiry date or allocation end.
- Mark the allocation expired even for zero or missing sum.
- A negative balance generates a positive movement.

**Formula**

expiry = −sum of qualifying days

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Opposite of cumulative signed days | Direct expiry cancellation clears the expired flag. |

**Evidence** [leave_ledger_entry.py L224–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L224-L240) `expire_allocation`; [leave_ledger_entry.py L196–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L196-L207) `get_remaining_leaves`; [leave_ledger_entry.py L210–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L210-L221) `expire_allocation`

**Tests cited** `TestLeaveLedgerEntry.test_expire_allocation`, `TestLeaveApplication.test_leave_balance_when_allocation_is_expired_manually`

---

<a id="h-leave-051"></a>

### H-LEAVE-051 · Expire the carried remainder

`posting` · trigger `called-by:create_expiry_ledger_entry` · applies to Leave Ledger Entry · confidence high

Add floating carried days to signed period usage for this employee and type across the allocation interval with `skip_expired_leaves` false. Only if positive, post its negative on the end date with allocation reference, carry flag and expiry flag. Do not change allocation status here.

**Conditions**

- Add floating carried days to signed period usage for this employee and type across the allocation interval with `skip_expired_leaves` false.
- Only if positive, post its negative on the end date with allocation reference, carry flag and expiry flag.

**Steps**

1. Add floating carried days to signed period usage for this employee and type across the allocation interval with `skip_expired_leaves` false.
2. Only if positive, post its negative on the end date with allocation reference, carry flag and expiry flag.
3. Do not change allocation status here.

**Edge cases**

- Only if positive, post its negative on the end date with allocation reference, carry flag and expiry flag.

**Porting notes**

- Related rules are [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145).

**Formula**

movement = −(carried days + signed usage) if sum positive

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Negative unused carry days | Direct cancellation clears the linked expiry flag. |

**Evidence** [leave_ledger_entry.py L243–267](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L243-L267) `expire_carried_forward_allocation`

**Tests cited** `TestLeaveAllocation.test_carry_forward_leaves_expiry`, `TestLeaveAllocation.test_carry_forward_leaves_expiry_after_partially_used_leaves`, `TestLeaveAllocation.test_carry_forward_leaves_expiry_after_completely_used_leaves`

---

<a id="h-leave-052"></a>

### H-LEAVE-052 · Ledger reference index

`data-model` · trigger `on_doctype_update` · applies to Leave Ledger Entry · confidence high

On schema update add a composite ledger index in transaction type then transaction name order.

**Conditions**

- On schema update add a composite ledger index in transaction type then transaction name order.

**Evidence** [leave_ledger_entry.py L270–271](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L270-L271) `on_doctype_update`

---

<a id="h-leave-053"></a>

### H-LEAVE-053 · Ledger filter choices

`defaulting` · trigger `client` · applies to Leave Ledger Entry · confidence high

If the transaction type filter exists at list load, restrict choices to Leave Allocation, Leave Application and Leave Encashment. Leave Adjustment is omitted.

**Conditions**

- If the transaction type filter exists at list load, restrict choices to Leave Allocation, Leave Application and Leave Encashment.

**Steps**

1. If the transaction type filter exists at list load, restrict choices to Leave Allocation, Leave Application and Leave Encashment.
2. Leave Adjustment is omitted.

**Evidence** [leave_ledger_entry_list.js L1–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry_list.js#L1-L16) `<module>`

---

<a id="h-leave-054"></a>

### H-LEAVE-054 · Allocation checks in order

`validation` · trigger `validate` · applies to Leave Allocation · confidence high

Check period, overlap and unpaid classification, fill employee name and compute total. Only with `carry_forward` write carried days back to the predecessor. Finish with backdating, duration and aggregate allowance checks in that order.

**Conditions**

- Only with `carry_forward` write carried days back to the predecessor.
- Finish with backdating, duration and aggregate allowance checks in that order.

**Porting notes**

- Related rules are [H-LEAVE-254](/kb/rules/h-leave-3/#h-leave-254), [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065).

**Evidence** [leave_allocation.py L41–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L41-L49) `LeaveAllocation.validate`; [leave_allocation.py L51–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L51-L55) `LeaveAllocation.validate_leave_days_and_dates`

---

<a id="h-leave-055"></a>

### H-LEAVE-055 · Allocation dates

`validation` · trigger `validate` · applies to Leave Allocation · confidence high

Reject an allocation ending before its start and request ordered dates. A single date passes.

**Conditions**

- Reject an allocation ending before its start and request ordered dates.

**Refused when**

- Reject an allocation ending before its start and request ordered dates.

**Evidence** [leave_allocation.py L179–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L179-L181) `LeaveAllocation.validate_period`

**Tests cited** `TestLeaveAllocation.test_invalid_period`, `TestLeaveAllocation.test_single_day_allocation`

---

<a id="h-leave-056"></a>

### H-LEAVE-056 · Allocation collision

`validation` · trigger `validate` · applies to Leave Allocation · confidence high

Reject another submitted allocation for this employee and type whose end reaches the proposed start and whose start is no later than the proposed end. Report the period and link the first match without explicit ordering.

**Conditions**

- Reject another submitted allocation for this employee and type whose end reaches the proposed start and whose start is no later than the proposed end.
- Report the period and link the first match without explicit ordering.

**Refused when**

- Refuse an inclusive overlap with another submitted grant for the employee and type. Show the period and link the conflicting grant.

**Edge cases**

- Reject another submitted allocation for this employee and type whose end reaches the proposed start and whose start is no later than the proposed end.
- Report the period and link the first match without explicit ordering.

**Evidence** [leave_allocation.py L189–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L189-L215) `LeaveAllocation.validate_allocation_overlap`

**Tests cited** `TestLeaveAllocation.test_overlapping_allocation`

---

<a id="h-leave-057"></a>

### H-LEAVE-057 · No unpaid grant

`validation` · trigger `validate` · applies to Leave Allocation · confidence high

Reject an allocation when Leave Type has `is_lwp` enabled and identify the unpaid type.

**Conditions**

- Reject an allocation when Leave Type has `is_lwp` enabled and identify the unpaid type.

**Settings**

- Reject an allocation when Leave Type has `is_lwp` enabled and identify the unpaid type.

**Refused when**

- Reject an allocation when Leave Type has `is_lwp` enabled and identify the unpaid type.

**Evidence** [leave_allocation.py L183–187](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L183-L187) `LeaveAllocation.validate_lwp`

---

<a id="h-leave-058"></a>

### H-LEAVE-058 · Future carry protection

`validation` · trigger `validate / on_update_after_submit` · applies to Leave Allocation · confidence high

Reject if any submitted allocation for the same employee and type carries forward and starts strictly after this end. Identify the first returned future start and record without explicit ordering.

**Conditions**

- Reject if any submitted allocation for the same employee and type carries forward and starts strictly after this end.
- Identify the first returned future start and record without explicit ordering.

**Refused when**

- Refuse a grant preceding a submitted carry-forward grant for the same employee and type. Identify the later grant and its start date.

**Edge cases**

- Identify the first returned future start and record without explicit ordering.

**Evidence** [leave_allocation.py L217–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L217-L237) `LeaveAllocation.validate_back_dated_allocation`

**Tests cited** `TestLeaveAllocation.test_validate_back_dated_allocation_update`

---

<a id="h-leave-059"></a>

### H-LEAVE-059 · Allocation versus calendar length

`validation` · trigger `validate / on_update_after_submit` · applies to Leave Allocation · confidence high

If total days exceed inclusive duration and Leave Type permits `allow_over_allocation`, issue an orange warning. Otherwise reject excess days with an explanation of the period limit. Equality passes.

**Conditions**

- If total days exceed inclusive duration and Leave Type permits `allow_over_allocation`, issue an orange warning.
- Otherwise reject excess days with an explanation of the period limit.

**Settings**

- If total days exceed inclusive duration and Leave Type permits `allow_over_allocation`, issue an orange warning.

**Refused when**

- When over-allocation is disabled, refuse a total above the inclusive duration and explain the period limit.

**Edge cases**

- Otherwise reject excess days with an explanation of the period limit.

**Formula**

duration = `to_date` − `from_date` + 1

**Evidence** [leave_allocation.py L284–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L284-L303) `LeaveAllocation.validate_total_leaves_allocated`

**Tests cited** `TestLeaveAllocation.test_validation_for_over_allocation`, `TestLeaveAllocation.test_validation_for_over_allocation_post_submission`

---

<a id="h-leave-060"></a>

### H-LEAVE-060 · Cumulative allowance

`validation` · trigger `validate / on_update_after_submit` · applies to Leave Allocation · confidence high

Only for a positive Leave Type maximum, get periods for the employee company over these dates. Use the last fully containing period or retain the allocation bounds if none contains it. Sum total days of other submitted allocations for employee and type overlapping inclusively, including enclosing rows, defaulting to zero. Reject when this sum plus floating new days exceeds the maximum, identifying employee and type.

**Conditions**

- Only for a positive Leave Type maximum, get periods for the employee company over these dates.
- Use the last fully containing period or retain the allocation bounds if none contains it.
- Reject when this sum plus floating new days exceeds the maximum, identifying employee and type.

**Settings**

- Only for a positive Leave Type maximum, get periods for the employee company over these dates.

**Refused when**

- When a positive maximum applies, refuse other qualifying grant totals plus new days above that maximum and identify the employee and type.

**Edge cases**

- Sum total days of other submitted allocations for employee and type overlapping inclusively, including enclosing rows, defaulting to zero.

**Porting notes**

- Related rules are [H-LEAVE-268](/kb/rules/h-leave-3/#h-leave-268), [H-LEAVE-269](/kb/rules/h-leave-3/#h-leave-269).

**Formula**

tested days = sum of other totals + `new_leaves_allocated`

**Evidence** [leave_allocation.py L57–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L57-L78) `LeaveAllocation.validate_leave_allocation_days`; [leave_allocation.py L484–502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L484-L502) `get_leave_allocation_for_period`

**Tests cited** `TestLeaveAllocation.test_validation_for_over_allocation_based_on_leave_setup`, `TestLeaveAllocation.test_validation_for_over_allocation_based_on_leave_setup_post_submission`, `TestLeaveAllocation.test_max_leaves_allowed_for_allocation_spanning_two_leave_periods`, `TestLeavePolicyAssignment.test_max_leaves_allowed_ignores_previous_allocation_in_overlapping_leave_period`

---

<a id="h-leave-061"></a>

### H-LEAVE-061 · Preceding grant

`integration` · trigger `called-by:on_submit / get_carry_forwarded_leaves / set_carry_forwarded_leaves_in_previous_allocation` · applies to Leave Allocation · confidence high

Take at most one submitted allocation for this employee and type ending strictly before the supplied start, latest end first. Return name, dates, employee and type or null.

**Conditions**

- Take at most one submitted allocation for this employee and type ending strictly before the supplied start, latest end first.

**Steps**

1. Take at most one submitted allocation for this employee and type ending strictly before the supplied start, latest end first.
2. Return name, dates, employee and type or null.

**Evidence** [leave_allocation.py L459–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L459-L481) `get_previous_allocation`

---

<a id="h-leave-062"></a>

### H-LEAVE-062 · Recover unused days

`calculation` · trigger `called-by:get_carry_forwarded_leaves` · applies to Leave Allocation · confidence high

Sum ledger days for this employee and type wholly within the interval including endpoints where the entry is unexpired or carried. Include expired carry and apply no status filter. Convert a missing sum to floating zero.

**Conditions**

- Sum ledger days for this employee and type wholly within the interval including endpoints where the entry is unexpired or carried.
- Include expired carry and apply no status filter.
- Convert a missing sum to floating zero.

**Steps**

1. Sum ledger days for this employee and type wholly within the interval including endpoints where the entry is unexpired or carried.
2. Include expired carry and apply no status filter.
3. Convert a missing sum to floating zero.

**Edge cases**

- Include expired carry and apply no status filter.
- Convert a missing sum to floating zero.

**Formula**

unused = sum of included leaves

**Evidence** [leave_allocation.py L524–537](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L524-L537) `get_unused_leaves`

**Tests cited** `TestLeaveAllocation.test_carry_forward_calculation`, `TestLeaveAllocation.test_precision`, `TestLeaveEncashment.test_unused_leaves_after_leave_encashment_for_carry_forwarding_leave_type`

---

<a id="h-leave-063"></a>

### H-LEAVE-063 · Carry eligibility

`validation` · trigger `validate` · applies to Leave Allocation · confidence high

Only when carry is requested and a predecessor exists, reject a Leave Type without `is_carry_forward` and identify the ineligible type.

**Conditions**

- Only when carry is requested and a predecessor exists, reject a Leave Type without `is_carry_forward` and identify the ineligible type.

**Settings**

- Only when carry is requested and a predecessor exists, reject a Leave Type without `is_carry_forward` and identify the ineligible type.

**Refused when**

- Only when carry is requested and a predecessor exists, reject a Leave Type without `is_carry_forward` and identify the ineligible type.

**Edge cases**

- Only when carry is requested and a predecessor exists, reject a Leave Type without `is_carry_forward` and identify the ineligible type.

**Evidence** [leave_allocation.py L540–542](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L540-L542) `validate_carry_forward`; [leave_allocation.py L505–510](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L505-L510) `get_carry_forwarded_leaves`

---

<a id="h-leave-064"></a>

### H-LEAVE-064 · Transfer limit

`calculation` · trigger `called-by:calculate_total_leaves_allocated` · applies to Leave Allocation · confidence high

Start with zero and look up the predecessor even without carry. Only with carry and a predecessor, check eligibility and use its unused days. For a nonzero result, cap at the floating Leave Type `maximum_carry_forwarded_leaves` only if configured truthy and exceeded. Negative balances have no floor.

**Conditions**

- Start with zero and look up the predecessor even without carry.
- Only with carry and a predecessor, check eligibility and use its unused days.
- For a nonzero result, cap at the floating Leave Type `maximum_carry_forwarded_leaves` only if configured truthy and exceeded.
- Negative balances have no floor.

**Steps**

1. Start with zero and look up the predecessor even without carry.
2. Only with carry and a predecessor, check eligibility and use its unused days.
3. For a nonzero result, cap at the floating Leave Type `maximum_carry_forwarded_leaves` only if configured truthy and exceeded.
4. Negative balances have no floor.

**Settings**

- For a nonzero result, cap at the floating Leave Type `maximum_carry_forwarded_leaves` only if configured truthy and exceeded.

**Edge cases**

- Start with zero and look up the predecessor even without carry.
- For a nonzero result, cap at the floating Leave Type `maximum_carry_forwarded_leaves` only if configured truthy and exceeded.
- Negative balances have no floor.

**Porting notes**

- Related rules are [H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061), [H-LEAVE-062](/kb/rules/h-leave-1/#h-leave-062), [H-LEAVE-063](/kb/rules/h-leave-1/#h-leave-063).

**Formula**

transfer = unused subject to nonzero carry ceiling

**Evidence** [leave_allocation.py L505–521](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L505-L521) `get_carry_forwarded_leaves`

**Tests cited** `TestLeaveAllocation.test_carry_forward_calculation`, `TestLeaveAllocation.test_carry_forward_leaves_expiry`

---

<a id="h-leave-065"></a>

### H-LEAVE-065 · Total and carry restriction

`calculation` · trigger `called-by:validate / set_total_leaves_allocated` · applies to Leave Allocation · confidence high

Round the carry result to `unused_leaves` precision, add floating new days and round to `total_leaves_allocated` precision using [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001). If a truthy Leave Type maximum is exceeded, replace total with that maximum and unused days with maximum minus floating new days without rerounding.

**Conditions**

- If a truthy Leave Type maximum is exceeded, replace total with that maximum and unused days with maximum minus floating new days without rerounding.

**Steps**

1. Round the carry result to `unused_leaves` precision, add floating new days and round to `total_leaves_allocated` precision using [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001).
2. If a truthy Leave Type maximum is exceeded, replace total with that maximum and unused days with maximum minus floating new days without rerounding.

**Settings**

- If a truthy Leave Type maximum is exceeded, replace total with that maximum and unused days with maximum minus floating new days without rerounding.

**Edge cases**

- If a truthy Leave Type maximum is exceeded, replace total with that maximum and unused days with maximum minus floating new days without rerounding.

**Porting notes**

- Related rules are [H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064), [H-LEAVE-383](/kb/rules/h-leave-4/#h-leave-383).

**Formula**

total = round(round(transfer, unused precision) + new days, total precision) before ceiling

**Evidence** [leave_allocation.py L245–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L245-L256) `LeaveAllocation.calculate_total_leaves_allocated`; [leave_allocation.py L265–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L265-L269) `LeaveAllocation.limit_carry_forward_based_on_max_allowed_leaves`

**Tests cited** `TestLeaveAllocation.test_carry_forward_calculation`, `TestLeaveAllocation.test_precision`

---

<a id="h-leave-066"></a>

### H-LEAVE-066 · Empty allocation

`validation` · trigger `validate` · applies to Leave Allocation · confidence high

After limiting carry, reject a falsy total as missing unless Leave Type is earned or compensatory. This guard does not reject negative totals.

**Conditions**

- After limiting carry, reject a falsy total as missing unless Leave Type is earned or compensatory.
- This guard does not reject negative totals.

**Settings**

- After limiting carry, reject a falsy total as missing unless Leave Type is earned or compensatory.

**Refused when**

- After limiting carry, reject a falsy total as missing unless Leave Type is earned or compensatory.

**Edge cases**

- After limiting carry, reject a falsy total as missing unless Leave Type is earned or compensatory.
- This guard does not reject negative totals.

**Evidence** [leave_allocation.py L256–263](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L256-L263) `LeaveAllocation.calculate_total_leaves_allocated`

---

<a id="h-leave-067"></a>

### H-LEAVE-067 · Recompute allocation by POST

`permission` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.set_total_leaves_allocated` · applies to Leave Allocation · confidence high

Require create permission for a new allocation or write for an existing one, refusing unauthorized changes. Also refuse access without read permission for the employee. Then recompute unused and total days and limit carry.

**Conditions**

- Require create permission for a new allocation or write for an existing one, refusing unauthorized changes.
- Also refuse access without read permission for the employee.

**Steps**

1. Require create permission for a new allocation or write for an existing one, refusing unauthorized changes.
2. Also refuse access without read permission for the employee.
3. Then recompute unused and total days and limit carry.

**Refused when**

- Require create permission for a new allocation or write for an existing one, refusing unauthorized changes.
- Also refuse access without read permission for the employee.

**Edge cases**

- Also refuse access without read permission for the employee.

**Porting notes**

- Related rules are [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065), [H-LEAVE-066](/kb/rules/h-leave-1/#h-leave-066).

**Evidence** [leave_allocation.py L239–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L239-L243) `LeaveAllocation.set_total_leaves_allocated`; [leave_allocation.py L245–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L245-L256) `LeaveAllocation.calculate_total_leaves_allocated`

---

<a id="h-leave-068"></a>

### H-LEAVE-068 · Record outbound carry

`state` · trigger `validate / on_cancel` · applies to Leave Allocation · confidence high

Only when carry is enabled, write unused days to the previous allocation `carry_forwarded_leaves_count` if it exists. During cancellation first zero unused days even without a predecessor.

**Conditions**

- Only when carry is enabled, write unused days to the previous allocation `carry_forwarded_leaves_count` if it exists.
- During cancellation first zero unused days even without a predecessor.

**Steps**

1. Only when carry is enabled, write unused days to the previous allocation `carry_forwarded_leaves_count` if it exists.
2. During cancellation first zero unused days even without a predecessor.

**Edge cases**

- During cancellation first zero unused days even without a predecessor.

**Evidence** [leave_allocation.py L271–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L271-L282) `LeaveAllocation.set_carry_forwarded_leaves_in_previous_allocation`; [leave_allocation.py L47–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L47-L48) `LeaveAllocation.validate`; [leave_allocation.py L92–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L92-L93) `LeaveAllocation.on_cancel`

**Tests cited** `TestLeaveAllocation.test_carry_forward_calculation`

---

<a id="h-leave-069"></a>

### H-LEAVE-069 · Carry credit and immediate expiry offer

`posting` · trigger `on_submit / on_cancel` · applies to Leave Allocation · confidence high

Only for nonzero unused days post a carry row from allocation start. Use start plus configured Leave Type carry expiry days less one when truthy or allocation end otherwise, truncating to allocation end. On submission only, if the untruncated date precedes today, warn about deferred expiry with quantity and type and offer immediate processing through [H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082), hiding the dialog on success. Cancellation sends deletion instead.

**Conditions**

- Only for nonzero unused days post a carry row from allocation start.
- Use start plus configured Leave Type carry expiry days less one when truthy or allocation end otherwise, truncating to allocation end.
- On submission only, if the untruncated date precedes today, warn about deferred expiry with quantity and type and offer immediate processing through [H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082), hiding the dialog on success.

**Steps**

1. Only for nonzero unused days post a carry row from allocation start.
2. Use start plus configured Leave Type carry expiry days less one when truthy or allocation end otherwise, truncating to allocation end.
3. On submission only, if the untruncated date precedes today, warn about deferred expiry with quantity and type and offer immediate processing through [H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082), hiding the dialog on success.
4. Cancellation sends deletion instead.

**Settings**

- Use start plus configured Leave Type carry expiry days less one when truthy or allocation end otherwise, truncating to allocation end.

**Edge cases**

- Only for nonzero unused days post a carry row from allocation start.
- Use start plus configured Leave Type carry expiry days less one when truthy or allocation end otherwise, truncating to allocation end.
- Cancellation sends deletion instead.

**Formula**

end = earlier of allocation end and computed expiry

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Unused signed days | Cancel the linked posting. |

**Evidence** [leave_allocation.py L305–319](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L305-L319) `LeaveAllocation.create_leave_ledger_entry`; [leave_allocation.py L545–557](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L545-L557) `show_expire_leave_dialog`

**Tests cited** `TestLeaveAllocation.test_carry_forward_leaves_expiry`, `TestLeaveAllocation.test_leave_addition_after_submit_with_carry_forward`

---

<a id="h-leave-070"></a>

### H-LEAVE-070 · Base allocation movement

`posting` · trigger `on_submit / on_cancel` · applies to Leave Allocation · confidence high

After any carry row post new days over the entire grant with carry off, including zero. On submit then look up the predecessor and expire it only if carrying and it exists. Cancellation sends deletion instead.

**Conditions**

- After any carry row post new days over the entire grant with carry off, including zero.
- On submit then look up the predecessor and expire it only if carrying and it exists.

**Steps**

1. After any carry row post new days over the entire grant with carry off, including zero.
2. On submit then look up the predecessor and expire it only if carrying and it exists.
3. Cancellation sends deletion instead.

**Edge cases**

- After any carry row post new days over the entire grant with carry off, including zero.
- Cancellation sends deletion instead.

**Porting notes**

- Related rules are [H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061), [H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | New allocation days | Cancel the linked posting. |

**Evidence** [leave_allocation.py L321–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L321-L327) `LeaveAllocation.create_leave_ledger_entry`; [leave_allocation.py L80–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L80-L86) `LeaveAllocation.on_submit`; [leave_allocation.py L88–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L88-L89) `LeaveAllocation.on_cancel`

**Tests cited** `TestLeaveAllocation.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveAllocation.test_leave_addition_after_submit_with_carry_forward`

---

<a id="h-leave-071"></a>

### H-LEAVE-071 · Release a policy assignment

`state` · trigger `on_cancel` · applies to Leave Allocation · confidence high

After requesting ledger deletion on cancellation, if linked to an assignment list its visible submitted allocations. Clear `leaves_allocated` on the assignment only if none remain. Then undo predecessor carry only when enabled.

**Conditions**

- After requesting ledger deletion on cancellation, if linked to an assignment list its visible submitted allocations.
- Clear `leaves_allocated` on the assignment only if none remain.
- Then undo predecessor carry only when enabled.

**Steps**

1. After requesting ledger deletion on cancellation, if linked to an assignment list its visible submitted allocations.
2. Clear `leaves_allocated` on the assignment only if none remain.
3. Then undo predecessor carry only when enabled.

**Evidence** [leave_allocation.py L88–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L88-L93) `LeaveAllocation.on_cancel`; [leave_allocation.py L169–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L169-L177) `LeaveAllocation.update_leave_policy_assignments_when_no_allocations_left`

**Tests cited** `TestLeavePolicyAssignment.test_allow_to_grant_all_leave_after_cancellation_of_every_leave_allocation`

---

<a id="h-leave-072"></a>

### H-LEAVE-072 · Protect scheduled grants

`validation` · trigger `on_update_after_submit` · applies to Leave Allocation · confidence high

On a submitted new-day change, reject a policy-assigned earned type and explain automatic allocation with a policy link. Without either condition proceed to the application comparison.

**Conditions**

- On a submitted new-day change, reject a policy-assigned earned type and explain automatic allocation with a policy link.
- Without either condition proceed to the application comparison.

**Refused when**

- On a submitted new-day change, reject a policy-assigned earned type and explain automatic allocation with a policy link.

**Edge cases**

- Without either condition proceed to the application comparison.

**Evidence** [leave_allocation.py L137–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L137-L148) `LeaveAllocation.validate_earned_leave_update`; [leave_allocation.py L96–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L96-L99) `LeaveAllocation.on_update_after_submit`

**Tests cited** `TestLeaveAllocation.test_earned_leave_update_after_submission`

---

<a id="h-leave-073"></a>

### H-LEAVE-073 · Approved usage floor

`validation` · trigger `on_update_after_submit` · applies to Leave Allocation · confidence high

For changed new days compare approved employee and type days for this period against the existing total as floats before recalculating it. Warn on excess if Leave Type allows negative days. Otherwise reject excess and report both quantities.

**Conditions**

- For changed new days compare approved employee and type days for this period against the existing total as floats before recalculating it.
- Warn on excess if Leave Type allows negative days.
- Otherwise reject excess and report both quantities.

**Settings**

- Warn on excess if Leave Type allows negative days.

**Refused when**

- If negative days are disallowed, refuse a change when approved use exceeds the existing total. Show the approved and allocated quantities.

**Edge cases**

- Warn on excess if Leave Type allows negative days.
- Otherwise reject excess and report both quantities.

**Porting notes**

- Related rules are [H-LEAVE-150](/kb/rules/h-leave-2/#h-leave-150).

**Evidence** [leave_allocation.py L150–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L150-L167) `LeaveAllocation.validate_against_leave_applications`; [leave_allocation.py L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L96-L102) `LeaveAllocation.on_update_after_submit`

**Tests cited** `TestLeaveAllocation.test_validation_against_leave_application_after_submit`

---

<a id="h-leave-074"></a>

### H-LEAVE-074 · Reconcile a submitted edit

`posting` · trigger `on_update_after_submit` · applies to Leave Allocation · confidence high

Only on changed new days check earned restrictions and prior approvals, replace total with floating unused plus new days and rerun date and quantity checks. Sum submitted noncarry allocation ledger days matching allocation name, employee, company and type including expiries, using zero for an empty row list. Round new days minus this sum at new-day field precision. Submit that noncarry delta across the entire interval, even if zero, then directly update the document. An aggregate row with a null sum is returned as null by the count helper, distinct from an absent result row.

**Conditions**

- Only on changed new days check earned restrictions and prior approvals, replace total with floating unused plus new days and rerun date and quantity checks.
- Submit that noncarry delta across the entire interval, even if zero, then directly update the document.

**Steps**

1. Only on changed new days check earned restrictions and prior approvals, replace total with floating unused plus new days and rerun date and quantity checks.
2. Sum submitted noncarry allocation ledger days matching allocation name, employee, company and type including expiries, using zero for an empty row list.
3. Round new days minus this sum at new-day field precision.
4. Submit that noncarry delta across the entire interval, even if zero, then directly update the document.
5. An aggregate row with a null sum is returned as null by the count helper, distinct from an absent result row.

**Edge cases**

- Sum submitted noncarry allocation ledger days matching allocation name, employee, company and type including expiries, using zero for an empty row list.
- Submit that noncarry delta across the entire interval, even if zero, then directly update the document.
- An aggregate row with a null sum is returned as null by the count helper, distinct from an absent result row.

**Porting notes**

- Related rules are [H-LEAVE-058](/kb/rules/h-leave-1/#h-leave-058), [H-LEAVE-059](/kb/rules/h-leave-1/#h-leave-059), [H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060), [H-LEAVE-383](/kb/rules/h-leave-4/#h-leave-383).

**Formula**

delta = round(`new_leaves_allocated` − ledger sum, new day precision)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Signed delta days | Cancel the linked posting. |

**Evidence** [leave_allocation.py L96–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L96-L118) `LeaveAllocation.on_update_after_submit`; [leave_allocation.py L120–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L120-L135) `LeaveAllocation.get_existing_leave_count`

**Tests cited** `TestLeaveAllocation.test_leave_addition_after_submit`, `TestLeaveAllocation.test_leave_addition_after_submit_with_carry_forward`, `TestLeaveAllocation.test_leave_subtraction_after_submit`, `TestLeaveAllocation.test_leave_subtraction_after_submit_with_carry_forward`

---

<a id="h-leave-075"></a>

### H-LEAVE-075 · Manual effective day

`validation` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.allocate_leaves_manually` · applies to Leave Allocation · confidence high

For a manual POST with an explicit effective date, reject dates outside the inclusive grant and display both boundaries. Omitted dates bypass this check.

**Conditions**

- For a manual POST with an explicit effective date, reject dates outside the inclusive grant and display both boundaries.

**Refused when**

- For a manual POST with an explicit effective date, reject dates outside the inclusive grant and display both boundaries.

**Evidence** [leave_allocation.py L329–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L329-L337) `LeaveAllocation.allocate_leaves_manually`

---

<a id="h-leave-076"></a>

### H-LEAVE-076 · Manual quota arithmetic

`calculation` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.allocate_leaves_manually` · applies to Leave Allocation · confidence high

Add floating requested days to the total and cap at a positive Leave Type maximum. Independently add requested days to floating existing noncarry ledger days, rounding to total field precision. Read `annual_allocation` by parent policy and type and round it at the same precision.

**Steps**

1. Add floating requested days to the total and cap at a positive Leave Type maximum.
2. Independently add requested days to floating existing noncarry ledger days, rounding to total field precision.
3. Read `annual_allocation` by parent policy and type and round it at the same precision.

**Settings**

- Add floating requested days to the total and cap at a positive Leave Type maximum.

**Porting notes**

- Related rules are [H-LEAVE-074](/kb/rules/h-leave-1/#h-leave-074), [H-LEAVE-383](/kb/rules/h-leave-4/#h-leave-383).

**Formula**

tested new days = round(existing noncarry days + request, total precision)

**Evidence** [leave_allocation.py L339–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L339-L359) `LeaveAllocation.allocate_leaves_manually`

**Tests cited** `TestLeaveAllocation.test_allocate_leaves_manually`

---

<a id="h-leave-077"></a>

### H-LEAVE-077 · Manual credit

`posting` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.allocate_leaves_manually` · applies to Leave Allocation · confidence high

When the capped total changes and proposed noncarry days do not exceed annual allowance, persist only the new total without changing modification time. Post the requested amount using supplied date, `current_date` flag or today in that order. Add an information comment with quantity, user and date and show success. If either test fails, report the annual limit and link the policy even for an unchanged total. The ledger receives the original request even if the stored total was capped.

**Conditions**

- When the capped total changes and proposed noncarry days do not exceed annual allowance, persist only the new total without changing modification time.
- Add an information comment with quantity, user and date and show success.
- If either test fails, report the annual limit and link the policy even for an unchanged total.

**Steps**

1. When the capped total changes and proposed noncarry days do not exceed annual allowance, persist only the new total without changing modification time.
2. Post the requested amount using supplied date, `current_date` flag or today in that order.
3. Add an information comment with quantity, user and date and show success.
4. If either test fails, report the annual limit and link the policy even for an unchanged total.
5. The ledger receives the original request even if the stored total was capped.

**Refused when**

- Refuse a manual award if the capped total is unchanged or the proposed noncarry days exceed the annual allowance. In both cases show the annual limit and link the policy.

**Edge cases**

- When the capped total changes and proposed noncarry days do not exceed annual allowance, persist only the new total without changing modification time.
- If either test fails, report the annual limit and link the policy even for an unchanged total.
- The ledger receives the original request even if the stored total was capped.

**Porting notes**

- Related rules are [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Requested days before cap | Cancel the linked posting. |

**Evidence** [leave_allocation.py L356–382](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L356-L382) `LeaveAllocation.allocate_leaves_manually`

**Tests cited** `TestLeaveAllocation.test_allocate_leaves_manually`

---

<a id="h-leave-078"></a>

### H-LEAVE-078 · Preview earned instalment

`calculation` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.get_monthly_earned_leave` · applies to Leave Allocation · confidence high

Read joining date for the employee, annual entitlement from the policy detail matching parent and type, and frequency and rounding from Leave Type. Return the shared monthly earned calculation with these inputs.

**Conditions**

- Return the shared monthly earned calculation with these inputs.

**Steps**

1. Read joining date for the employee, annual entitlement from the policy detail matching parent and type, and frequency and rounding from Leave Type.
2. Return the shared monthly earned calculation with these inputs.

**Settings**

- Read joining date for the employee, annual entitlement from the policy detail matching parent and type, and frequency and rounding from Leave Type.

**Porting notes**

- Related rules are [H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197), [H-LEAVE-198](/kb/rules/h-leave-2/#h-leave-198).

**Formula**

result = earned instalment for annual entitlement, frequency, joining date and rounding

**Evidence** [leave_allocation.py L385–406](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L385-L406) `LeaveAllocation.get_monthly_earned_leave`

**Tests cited** `TestLeaveAllocation.test_monthly_credit_not_rounded`

---

<a id="h-leave-079"></a>

### H-LEAVE-079 · Submit an adjustment from a grant

`state` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.create_leave_adjustment` · applies to Leave Allocation · confidence high

On POST create a linked adjustment with employee and leave type from the grant plus requested direction, quantity, posting date and optional reason. Save then submit and show success.

**Conditions**

- On POST create a linked adjustment with employee and leave type from the grant plus requested direction, quantity, posting date and optional reason.

**Steps**

1. On POST create a linked adjustment with employee and leave type from the grant plus requested direction, quantity, posting date and optional reason.
2. Save then submit and show success.

**Evidence** [leave_allocation.py L408–428](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L408-L428) `LeaveAllocation.create_leave_adjustment`

---

<a id="h-leave-080"></a>

### H-LEAVE-080 · Retry authority

`permission` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.retry_failed_allocations` · applies to Leave Allocation · confidence high

For POST retry refuse a session user lacking Leave Allocation write permission with an access error. This is a type-level check.

**Conditions**

- For POST retry refuse a session user lacking Leave Allocation write permission with an access error.

**Steps**

1. For POST retry refuse a session user lacking Leave Allocation write permission with an access error.
2. This is a type-level check.

**Refused when**

- For POST retry refuse a session user lacking Leave Allocation write permission with an access error.

**Evidence** [leave_allocation.py L430–434](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L430-L434) `LeaveAllocation.retry_failed_allocations`

**Tests cited** `TestLeaveAllocation.test_permission_check_for_retrying_failed_allocation`

---

<a id="h-leave-081"></a>

### H-LEAVE-081 · Replay failed dates

`state` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.retry_failed_allocations` · applies to Leave Allocation · confidence high

Read cached Leave Type and annual quota by policy and type. Deduplicate supplied allocation dates as dates and reload. For each persisted attempted and failed schedule row on a requested date, run the earned update using stored days and date with manual attribution. Skip other rows and reload again. Rows already retried successfully no longer qualify. The retry loop does not catch failures locally.

**Conditions**

- For each persisted attempted and failed schedule row on a requested date, run the earned update using stored days and date with manual attribution.
- Skip other rows and reload again.

**Steps**

1. Read cached Leave Type and annual quota by policy and type.
2. Deduplicate supplied allocation dates as dates and reload.
3. For each persisted attempted and failed schedule row on a requested date, run the earned update using stored days and date with manual attribution.
4. Skip other rows and reload again.
5. Rows already retried successfully no longer qualify. The retry loop does not catch failures locally.

**Edge cases**

- Rows already retried successfully no longer qualify. The retry loop does not catch failures locally.

**Porting notes**

- Related rules are [H-LEAVE-205](/kb/rules/h-leave-2/#h-leave-205), [H-LEAVE-206](/kb/rules/h-leave-2/#h-leave-206), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207), [H-LEAVE-208](/kb/rules/h-leave-2/#h-leave-208).

**Evidence** [leave_allocation.py L435–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L435-L456) `LeaveAllocation.retry_failed_allocations`

**Tests cited** `TestLeaveAllocation.test_retry_failed_allocations`, `TestLeaveAllocation.test_retry_failed_allocation_credits_remaining_annual_quota`

---

<a id="h-leave-082"></a>

### H-LEAVE-082 · Run expiry immediately

`automation` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.expire_carried_forward_allocation` · applies to Leave Allocation · confidence high

On POST run the full expired allocation scan if the session user has allocation submit permission. Otherwise reject the request for insufficient permission.

**Conditions**

- On POST run the full expired allocation scan if the session user has allocation submit permission.
- Otherwise reject the request for insufficient permission.

**Steps**

1. On POST run the full expired allocation scan if the session user has allocation submit permission.
2. Otherwise reject the request for insufficient permission.

**Refused when**

- Refuse an immediate expiry scan without allocation submit permission and report the access restriction.

**Edge cases**

- Otherwise reject the request for insufficient permission.

**Evidence** [leave_allocation.py L560–565](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L560-L565) `expire_carried_forward_allocation`

---

<a id="h-leave-083"></a>

### H-LEAVE-083 · Grant form initialization

`defaulting` · trigger `client` · applies to Leave Allocation · confidence high

Fetch employee name, use the employee query, exclude unpaid types and default a missing start to today on load. Exempt ledger entries from cascade cancellation. Refresh offers ledger and balance navigation. List status Expired uses a gray indicator filtering the expired flag. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Conditions**

- Fetch employee name, use the employee query, exclude unpaid types and default a missing start to today on load.

**Steps**

1. Fetch employee name, use the employee query, exclude unpaid types and default a missing start to today on load.
2. Exempt ledger entries from cascade cancellation.
3. Refresh offers ledger and balance navigation.
4. List status Expired uses a gray indicator filtering the expired flag.
5. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Edge cases**

- Fetch employee name, use the employee query, exclude unpaid types and default a missing start to today on load.

**Evidence** [leave_allocation.js L5–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L5-L34) `<module>`; [leave_allocation_list.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation_list.js#L1-L11) `<module>`

---

<a id="h-leave-084"></a>

### H-LEAVE-084 · Live grant actions

`state` · trigger `client` · applies to Leave Allocation · confidence high

Only for a submitted unexpired grant with today strictly between its dates, offer expiry after confirmation or adjustment. Expiry sends the document and today, announces success absent exception and refreshes. Adjustment requires Allocate or Reduce, float days and posting date defaulted to today, accepts optional reason, sends the values and reloads on success, always closing.

**Conditions**

- Only for a submitted unexpired grant with today strictly between its dates, offer expiry after confirmation or adjustment.
- Adjustment requires Allocate or Reduce, float days and posting date defaulted to today, accepts optional reason, sends the values and reloads on success, always closing.

**Steps**

1. Only for a submitted unexpired grant with today strictly between its dates, offer expiry after confirmation or adjustment.
2. Expiry sends the document and today, announces success absent exception and refreshes.
3. Adjustment requires Allocate or Reduce, float days and posting date defaulted to today, accepts optional reason, sends the values and reloads on success, always closing.

**Edge cases**

- Expiry sends the document and today, announces success absent exception and refreshes.

**Evidence** [leave_allocation.js L35–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L35-L128) `<module>`

---

<a id="h-leave-085"></a>

### H-LEAVE-085 · Form quantity changes

`calculation` · trigger `client` · applies to Leave Allocation · confidence high

On policy or type change with both links, copy the matching policy detail annual days as floating new days on successful response. Employee, type or carry changes request server totals and refresh fields when integer carry is one and employee and type exist. For zero carry clear unused and set total to new days. Changing either quantity sets total to their floating sum.

**Conditions**

- On policy or type change with both links, copy the matching policy detail annual days as floating new days on successful response.
- Employee, type or carry changes request server totals and refresh fields when integer carry is one and employee and type exist.

**Steps**

1. On policy or type change with both links, copy the matching policy detail annual days as floating new days on successful response.
2. Employee, type or carry changes request server totals and refresh fields when integer carry is one and employee and type exist.
3. For zero carry clear unused and set total to new days.
4. Changing either quantity sets total to their floating sum.

**Edge cases**

- For zero carry clear unused and set total to new days.

**Formula**

total = `unused_leaves` + `new_leaves_allocated`

**Evidence** [leave_allocation.js L130–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L130-L173) `<module>`; [leave_allocation.js L223–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L223-L237) `<module>`

---

<a id="h-leave-086"></a>

### H-LEAVE-086 · Schedule retry controls

`state` · trigger `client` · applies to Leave Allocation · confidence high

Show retry only with first permission row write access and an attempted failed row. Send all attempted failed rows, freeze during the call and on callback signal success, reload and refresh retry. Mark attempted failures red before checking attempted allocated rows for green, otherwise leave dates plain.

**Conditions**

- Show retry only with first permission row write access and an attempted failed row.
- Send all attempted failed rows, freeze during the call and on callback signal success, reload and refresh retry.
- Mark attempted failures red before checking attempted allocated rows for green, otherwise leave dates plain.

**Steps**

1. Show retry only with first permission row write access and an attempted failed row.
2. Send all attempted failed rows, freeze during the call and on callback signal success, reload and refresh retry.
3. Mark attempted failures red before checking attempted allocated rows for green, otherwise leave dates plain.

**Edge cases**

- Mark attempted failures red before checking attempted allocated rows for green, otherwise leave dates plain.

**Evidence** [leave_allocation.js L175–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L175-L221) `<module>`

---

<a id="h-leave-087"></a>

### H-LEAVE-087 · Application validation sequence

`validation` · trigger `validate` · applies to Leave Application · confidence high

Check employee activity, fill employee name and check dates, balance, overlap and consecutive days. Warn on blocked dates before enforcing them, check payroll and attendance, then normalize the half day date. Only for optional Leave Type check optional holidays. Finish with service length, self approval, mandatory approver and approver name.

**Conditions**

- Warn on blocked dates before enforcing them, check payroll and attendance, then normalize the half day date.
- Only for optional Leave Type check optional holidays.
- Finish with service length, self approval, mandatory approver and approver name.

**Settings**

- Only for optional Leave Type check optional holidays.

**Porting notes**

- Related rules are [H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275), [H-LEAVE-254](/kb/rules/h-leave-3/#h-leave-254).

**Evidence** [leave_application.py L77–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L77-L94) `LeaveApplication.validate`

---

<a id="h-leave-088"></a>

### H-LEAVE-088 · Backdated creation

`permission` · trigger `validate` · applies to Leave Application · confidence high

Only when HR Settings `restrict_backdated_leave_application` is enabled (default off) and a start is present before today, read `role_allowed_to_create_backdated_leave_application` and session User role rows. If missing, refuse and direct configuration of the exception role. If the role is absent from the user, refuse and identify the required role.

**Conditions**

- Only when HR Settings `restrict_backdated_leave_application` is enabled (default off) and a start is present before today, read `role_allowed_to_create_backdated_leave_application` and session User role rows.
- If missing, refuse and direct configuration of the exception role.
- If the role is absent from the user, refuse and identify the required role.

**Steps**

1. Only when HR Settings `restrict_backdated_leave_application` is enabled (default off) and a start is present before today, read `role_allowed_to_create_backdated_leave_application` and session User role rows.
2. If missing, refuse and direct configuration of the exception role.
3. If the role is absent from the user, refuse and identify the required role.

**Settings**

- Only when HR Settings `restrict_backdated_leave_application` is enabled (default off) and a start is present before today, read `role_allowed_to_create_backdated_leave_application` and session User role rows.

**Refused when**

- With the backdating restriction enabled and a past start, refuse a missing exception role and ask for its configuration.
- With that restriction and a past start, refuse a user without the configured role and identify the required role.

**Edge cases**

- If missing, refuse and direct configuration of the exception role.
- If the role is absent from the user, refuse and identify the required role.

**Evidence** [leave_application.py L170–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L170-L191) `LeaveApplication.validate_dates`; [hr_settings.json L110–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L110-L116) `<module>`; [hr_settings.json L220–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L220-L225) `<module>`

---

<a id="h-leave-089"></a>

### H-LEAVE-089 · Application chronology

`validation` · trigger `validate` · applies to Leave Application · confidence high

When both endpoints exist, reject an end earlier than the start and require chronological order.

**Conditions**

- When both endpoints exist, reject an end earlier than the start and require chronological order.

**Refused when**

- When both endpoints exist, reject an end earlier than the start and require chronological order.

**Evidence** [leave_application.py L193–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L193-L194) `LeaveApplication.validate_dates`

---

<a id="h-leave-090"></a>

### H-LEAVE-090 · Half day bounds and paid checks

`validation` · trigger `validate` · applies to Leave Application · confidence high

With `half_day` and its date set, reject a date outside the inclusive application and explain the allowed range. Only for paid types then check allocation boundaries and future carry.

**Conditions**

- With `half_day` and its date set, reject a date outside the inclusive application and explain the allowed range.
- Only for paid types then check allocation boundaries and future carry.

**Refused when**

- With `half_day` and its date set, reject a date outside the inclusive application and explain the allowed range.

**Evidence** [leave_application.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L196-L208) `LeaveApplication.validate_dates`

---

<a id="h-leave-091"></a>

### H-LEAVE-091 · Unpaid test

`integration` · trigger `called-by:validate_dates / validate_balance_leaves` · applies to Leave Application · confidence high

Look up the named type and return the first unpaid flag as an integer, falling back to zero for a missing row or falsy result.

**Conditions**

- Look up the named type and return the first unpaid flag as an integer, falling back to zero for a missing row or falsy result.

**Edge cases**

- Look up the named type and return the first unpaid flag as an integer, falling back to zero for a missing row or falsy result.

**Evidence** [leave_application.py L1396–1399](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1396-L1399) `is_lwp`

---

<a id="h-leave-092"></a>

### H-LEAVE-092 · Resolve both application endpoints

`integration` · trigger `called-by:validate_dates_across_allocation / show_insufficient_balance_message / create_leave_ledger_entry` · applies to Leave Application · confidence high

Independently fetch submitted employee and type allocations containing each endpoint inclusively. Return the first name and bounds per endpoint without explicit order or an empty result. Require a split if exactly one exists or both exist with different names. Two missing results require no split.

**Conditions**

- Return the first name and bounds per endpoint without explicit order or an empty result.
- Require a split if exactly one exists or both exist with different names.
- Two missing results require no split.

**Steps**

1. Independently fetch submitted employee and type allocations containing each endpoint inclusively.
2. Return the first name and bounds per endpoint without explicit order or an empty result.
3. Require a split if exactly one exists or both exist with different names.
4. Two missing results require no split.

**Edge cases**

- Return the first name and bounds per endpoint without explicit order or an empty result.
- Two missing results require no split.

**Evidence** [leave_application.py L224–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L224-L245) `LeaveApplication.get_allocation_based_on_application_dates`; [leave_application.py L227–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L227-L240) `LeaveApplication.get_allocation_based_on_application_dates._get_leave_allocation_record`; [leave_application.py L794–804](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L794-L804) `LeaveApplication.is_separate_ledger_entry_required`

**Tests cited** `TestLeaveApplication.test_separate_leave_ledger_entry_for_boundary_applications`

---

<a id="h-leave-093"></a>

### H-LEAVE-093 · Allocation containment

`validation` · trigger `validate` · applies to Leave Application · confidence high

Skip for unpaid leave or if Leave Type permits `allow_negative`. Reject when neither endpoint has an allocation and explain the missing coverage. Reject when the endpoint test requires a split and explain that one application must fit one allocation.

**Conditions**

- Skip for unpaid leave or if Leave Type permits `allow_negative`.
- Reject when neither endpoint has an allocation and explain the missing coverage.
- Reject when the endpoint test requires a split and explain that one application must fit one allocation.

**Settings**

- Skip for unpaid leave or if Leave Type permits `allow_negative`.

**Refused when**

- Reject when neither endpoint has an allocation and explain the missing coverage.
- Reject when the endpoint test requires a split and explain that one application must fit one allocation.

**Edge cases**

- Skip for unpaid leave or if Leave Type permits `allow_negative`.
- Reject when neither endpoint has an allocation and explain the missing coverage.

**Porting notes**

- Related rules are [H-LEAVE-092](/kb/rules/h-leave-1/#h-leave-092).

**Evidence** [leave_application.py L210–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L210-L222) `LeaveApplication.validate_dates_across_allocation`; [leave_application.py L206–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L206-L208) `LeaveApplication.validate_dates`

**Tests cited** `TestLeaveApplication.test_validate_application_across_allocations`

---

<a id="h-leave-094"></a>

### H-LEAVE-094 · Carried balance freezes the past

`validation` · trigger `validate / on_submit` · applies to Leave Application · confidence high

During paid validation and again at submission regardless of pay, search submitted employee and type allocations with carry enabled starting strictly after the requested end. If found, refuse the earlier application and report the first returned future start and grant without specified order.

**Conditions**

- During paid validation and again at submission regardless of pay, search submitted employee and type allocations with carry enabled starting strictly after the requested end.
- If found, refuse the earlier application and report the first returned future start and grant without specified order.

**Refused when**

- Refuse an application ending before a submitted carry-forward grant for this employee and type. Show the later grant and its start date.

**Edge cases**

- If found, refuse the earlier application and report the first returned future start and grant without specified order.

**Evidence** [leave_application.py L247–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L247-L266) `LeaveApplication.validate_back_dated_application`; [leave_application.py L206–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L206-L208) `LeaveApplication.validate_dates`; [leave_application.py L110–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L110-L111) `LeaveApplication.on_submit`

---

<a id="h-leave-095"></a>

### H-LEAVE-095 · Service waiting period

`validation` · trigger `validate` · applies to Leave Application · confidence high

For a supplied type with positive `applicable_after` compute calendar days from joining to start. If nonnegative but below that threshold, reject and identify the type and required service. A prejoining start bypasses this check.

**Conditions**

- For a supplied type with positive `applicable_after` compute calendar days from joining to start.
- If nonnegative but below that threshold, reject and identify the type and required service.

**Refused when**

- When service at the start is nonnegative but shorter than the positive waiting period, refuse the request and report the type and required days.

**Edge cases**

- If nonnegative but below that threshold, reject and identify the type and required service.

**Formula**

service = `from_date` − `date_of_joining`

**Evidence** [leave_application.py L156–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L156-L168) `LeaveApplication.validate_applicable_after`

**Tests cited** `TestLeaveApplication.test_applicable_after`

---

<a id="h-leave-096"></a>

### H-LEAVE-096 · Chargeable day requirement

`validation` · trigger `validate` · applies to Leave Application · confidence high

Only with both dates, recalculate `total_leave_days` from employee, type, endpoints and half day inputs, passing no application for a new record and its name otherwise. Reject zero or negative days as holiday-only leave.

**Conditions**

- Only with both dates, recalculate `total_leave_days` from employee, type, endpoints and half day inputs, passing no application for a new record and its name otherwise.
- Reject zero or negative days as holiday-only leave.

**Refused when**

- Reject zero or negative days as holiday-only leave.

**Edge cases**

- Only with both dates, recalculate `total_leave_days` from employee, type, endpoints and half day inputs, passing no application for a new record and its name otherwise.
- Reject zero or negative days as holiday-only leave.

**Porting notes**

- Related rules are [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097).

**Evidence** [leave_application.py L418–438](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L418-L438) `LeaveApplication.validate_balance_leaves`

**Tests cited** `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-097"></a>

### H-LEAVE-097 · Day count

`calculation` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_number_of_leave_days` · applies to Leave Application · confidence high

Check leave access. Count both endpoints and subtract half a day only when integer `half_day` equals one and either dates coincide or a supplied half date lies within them inclusively. For Leave Type excluding holidays subtract the full employee holiday count as floats, even on a half holiday. Ignore the `holiday_list` argument and do not floor the result.

**Conditions**

- Count both endpoints and subtract half a day only when integer `half_day` equals one and either dates coincide or a supplied half date lies within them inclusively.
- For Leave Type excluding holidays subtract the full employee holiday count as floats, even on a half holiday.

**Steps**

1. Check leave access.
2. Count both endpoints and subtract half a day only when integer `half_day` equals one and either dates coincide or a supplied half date lies within them inclusively.
3. For Leave Type excluding holidays subtract the full employee holiday count as floats, even on a half holiday.
4. Ignore the `holiday_list` argument and do not floor the result.

**Settings**

- For Leave Type excluding holidays subtract the full employee holiday count as floats, even on a half holiday.

**Porting notes**

- Related rules are [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115), [H-LEAVE-098](/kb/rules/h-leave-1/#h-leave-098).

**Formula**

days = end − start + 1 − applicable half day − excluded holidays

**Evidence** [leave_application.py L977–1005](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L977-L1005) `get_number_of_leave_days`

**Tests cited** `TestLeaveApplication.test_leave_days_across_two_holiday_lists`, `TestLeaveApplication.test_separate_leave_ledger_entry_for_boundary_applications`

---

<a id="h-leave-098"></a>

### H-LEAVE-098 · Count holidays

`calculation` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_holidays` · applies to Leave Application · confidence high

After leave access checking, return the length of the employee holiday dates result for the requested range.

**Conditions**

- After leave access checking, return the length of the employee holiday dates result for the requested range.

**Porting notes**

- Related rules are [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115), [H-LEAVE-251](/kb/rules/h-leave-3/#h-leave-251).

**Formula**

holidays = number of returned dates

**Evidence** [leave_application.py L1384–1393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1384-L1393) `get_holidays`

**Tests cited** `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-099"></a>

### H-LEAVE-099 · Consumption threshold

`validation` · trigger `validate` · applies to Leave Application · confidence high

With both dates and paid leave, query consumption at start through end with full allocation usage, supplying the existing application name only on edits. Round consumption at integer System Settings `float_precision` or 2. Only for status other than Rejected invoke the shortage response when rounded consumption is zero or below requested days.

**Conditions**

- With both dates and paid leave, query consumption at start through end with full allocation usage, supplying the existing application name only on edits.
- Only for status other than Rejected invoke the shortage response when rounded consumption is zero or below requested days.

**Settings**

- Round consumption at integer System Settings `float_precision` or 2.

**Edge cases**

- Only for status other than Rejected invoke the shortage response when rounded consumption is zero or below requested days.

**Porting notes**

- Related rules are [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141), [H-LEAVE-100](/kb/rules/h-leave-1/#h-leave-100).

**Evidence** [leave_application.py L418–422](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L418-L422) `LeaveApplication.validate_balance_leaves`; [leave_application.py L440–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L440-L456) `LeaveApplication.validate_balance_leaves`

**Tests cited** `TestLeaveApplication.test_insufficient_leave_balance_validation`, `TestLeaveApplication.test_leave_balance_near_allocaton_expiry`

---

<a id="h-leave-100"></a>

### H-LEAVE-100 · Shortage response

`validation` · trigger `validate` · applies to Leave Application · confidence high

When a paid request other than Rejected has zero or insufficient rounded consumption, compare this figure with the displayed balance. Look up endpoint allocations but use the balance comparison for messaging. If Leave Type allows negative days, warn in orange and allow continuation, explaining cross-allocation compensation only if consumption differs from displayed `leave_balance`. Otherwise reject for insufficient balance of that type.

**Conditions**

- Both dates are present, the leave is paid and the application is not Rejected.
- Rounded consumption is zero or less than the requested days.

**Settings**

- If Leave Type allows negative days, warn in orange and allow continuation, explaining cross-allocation compensation only if consumption differs from displayed `leave_balance`.

**Refused when**

- For a shortage on a type that disallows negative days, refuse the request and identify the type with insufficient balance.

**Edge cases**

- If Leave Type allows negative days, warn in orange and allow continuation, explaining cross-allocation compensation only if consumption differs from displayed `leave_balance`.
- Otherwise reject for insufficient balance of that type.

**Evidence** [leave_application.py L458–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L458-L481) `LeaveApplication.show_insufficient_balance_message`; [leave_application.py L418–422](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L418-L422) `LeaveApplication.validate_balance_leaves`; [leave_application.py L440–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L440-L456) `LeaveApplication.validate_balance_leaves`

**Tests cited** `TestLeaveApplication.test_insufficient_leave_balance_validation`, `TestLeaveApplication.test_separate_leave_ledger_entry_for_boundary_applications`

---

<a id="h-leave-101"></a>

### H-LEAVE-101 · Find conflicts

`validation` · trigger `validate` · applies to Leave Application · confidence high

If unnamed, use the placeholder New Leave Application for self exclusion. Retrieve all other Open or Approved applications for the employee with document status below two and inclusive overlap, across all types. Check each for the half day exception.

**Conditions**

- If unnamed, use the placeholder New Leave Application for self exclusion.
- Retrieve all other Open or Approved applications for the employee with document status below two and inclusive overlap, across all types.

**Evidence** [leave_application.py L483–509](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L483-L509) `LeaveApplication.validate_leave_overlap`

**Tests cited** `TestLeaveApplication.test_overlap`

---

<a id="h-leave-102"></a>

### H-LEAVE-102 · Shared half day exception

`validation` · trigger `validate` · applies to Leave Application · confidence high

An overlap can pass only if both integer half flags equal one, parsed half dates match and either requested total is half a day or one application starts on the other’s end date. Count all other Open or Approved employee half days on that date with document status below two and multiply by half. Reject when the exception fails or counted days reach one, linking the conflicting application with employee, type and bounds.

**Conditions**

- An overlap can pass only if both integer half flags equal one, parsed half dates match and either requested total is half a day or one application starts on the other’s end date.
- Count all other Open or Approved employee half days on that date with document status below two and multiply by half.
- Reject when the exception fails or counted days reach one, linking the conflicting application with employee, type and bounds.

**Refused when**

- Refuse overlapping leave unless the matching half-day exception applies and other partial requests total less than a day. Link the conflict and show employee, type and interval.

**Formula**

existing days = count × 0.5

**Evidence** [leave_application.py L511–526](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L511-L526) `LeaveApplication.validate_leave_overlap`; [leave_application.py L528–533](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L528-L533) `LeaveApplication.throw_overlap_error`; [leave_application.py L535–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L535-L550) `LeaveApplication.get_total_leaves_on_half_day`

**Tests cited** `TestLeaveApplication.test_overlap_with_half_day_1`, `TestLeaveApplication.test_overlap_with_half_day_2`, `TestLeaveApplication.test_overlap_with_half_day_3`, `TestLeaveApplication.test_overlap_with_half_day_on_today`

---

<a id="h-leave-103"></a>

### H-LEAVE-103 · Consecutive span

`calculation` · trigger `called-by:validate_max_days` · applies to Leave Application · confidence high

Starting from application bounds recursively find one noncancelled Open or Approved application for this employee and type ending the previous calendar day, and similarly one starting the next day. No order resolves ties. Extend to each found outer bound until no match, collecting unique names. Recount chargeable days over the entire span without half day inputs and return count and names.

**Conditions**

- No order resolves ties.
- Extend to each found outer bound until no match, collecting unique names.
- Recount chargeable days over the entire span without half day inputs and return count and names.

**Steps**

1. Starting from application bounds recursively find one noncancelled Open or Approved application for this employee and type ending the previous calendar day, and similarly one starting the next day.
2. No order resolves ties.
3. Extend to each found outer bound until no match, collecting unique names.
4. Recount chargeable days over the entire span without half day inputs and return count and names.

**Edge cases**

- No order resolves ties.
- Extend to each found outer bound until no match, collecting unique names.
- Recount chargeable days over the entire span without half day inputs and return count and names.

**Porting notes**

- Related rules are [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097).

**Formula**

consecutive days = chargeable days from earliest start through latest end

**Evidence** [leave_application.py L572–627](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L572-L627) `LeaveApplication.get_consecutive_leave_details`; [leave_application.py L575–593](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L575-L593) `LeaveApplication.get_consecutive_leave_details._get_first_from_date`; [leave_application.py L595–613](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L595-L613) `LeaveApplication.get_consecutive_leave_details._get_last_to_date`

**Tests cited** `TestLeaveApplication.test_max_consecutive_leaves_across_leave_applications`

---

<a id="h-leave-104"></a>

### H-LEAVE-104 · Consecutive limit

`validation` · trigger `validate` · applies to Leave Application · confidence high

Skip a falsy Leave Type `max_continuous_days_allowed`. Reject a consecutive count above its integer value, linking the type and any neighboring applications and reporting the limit.

**Conditions**

- Skip a falsy Leave Type `max_continuous_days_allowed`.
- Reject a consecutive count above its integer value, linking the type and any neighboring applications and reporting the limit.

**Settings**

- Skip a falsy Leave Type `max_continuous_days_allowed`.

**Refused when**

- Reject a consecutive count above its integer value, linking the type and any neighboring applications and reporting the limit.

**Porting notes**

- Related rules are [H-LEAVE-103](/kb/rules/h-leave-1/#h-leave-103).

**Evidence** [leave_application.py L552–570](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L552-L570) `LeaveApplication.validate_max_days`

**Tests cited** `TestLeaveApplication.test_max_continuous_leaves`, `TestLeaveApplication.test_max_consecutive_leaves_across_leave_applications`

---

<a id="h-leave-105"></a>

### H-LEAVE-105 · Block advisories

`validation` · trigger `validate` · applies to Leave Application · confidence high

Check all applicable lists for dates, employee, company and type with exemptions ignored. If any match, display a warning and each date and reason regardless of approval status.

**Conditions**

- Check all applicable lists for dates, employee, company and type with exemptions ignored.
- If any match, display a warning and each date and reason regardless of approval status.

**Porting notes**

- Related rules are [H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028), [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029).

**Evidence** [leave_application.py L395–408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L395-L408) `LeaveApplication.show_block_day_warning`

**Tests cited** `TestLeaveApplication.test_block_list`

---

<a id="h-leave-106"></a>

### H-LEAVE-106 · Block enforcement

`validation` · trigger `validate` · applies to Leave Application · confidence high

Check the same interval, employee, company and type with ordinary user exemptions. Only for Approved status reject any remaining block and explain the lack of approval authority.

**Conditions**

- Check the same interval, employee, company and type with ordinary user exemptions.
- Only for Approved status reject any remaining block and explain the lack of approval authority.

**Refused when**

- Only for Approved status reject any remaining block and explain the lack of approval authority.

**Porting notes**

- Related rules are [H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028), [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029).

**Evidence** [leave_application.py L410–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L410-L416) `LeaveApplication.validate_block_days`

**Tests cited** `TestLeaveApplication.test_block_list`

---

<a id="h-leave-107"></a>

### H-LEAVE-107 · Unpaid payroll lock

`validation` · trigger `validate` · applies to Leave Application · confidence high

Only for unpaid Leave Type find the newest by creation submitted employee Salary Slip covering either endpoint inclusively, limited to one. Reject a match and report the processed interval. A slip strictly inside the request escapes this test.

**Conditions**

- Only for unpaid Leave Type find the newest by creation submitted employee Salary Slip covering either endpoint inclusively, limited to one.
- Reject a match and report the processed interval.

**Settings**

- Only for unpaid Leave Type find the newest by creation submitted employee Salary Slip covering either endpoint inclusively, limited to one.

**Refused when**

- For unpaid leave refuse a submitted employee salary slip covering either endpoint and report the processed interval.

**Evidence** [leave_application.py L368–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L368-L393) `LeaveApplication.validate_salary_processed_days`

---

<a id="h-leave-108"></a>

### H-LEAVE-108 · Attendance conflict

`validation` · trigger `validate` · applies to Leave Application · confidence high

Reject submitted employee Attendance in the inclusive interval marked Present or Work From Home with `half_day_status` filtered unequal to Absent. Show links for all matching dates ordered by attendance date.

**Conditions**

- Reject submitted employee Attendance in the inclusive interval marked Present or Work From Home with `half_day_status` filtered unequal to Absent.

**Refused when**

- Refuse conflicting submitted Present or Work From Home attendance with `half_day_status` filtered unequal to Absent. Link the records by date.

**Edge cases**

- Reject submitted employee Attendance in the inclusive interval marked Present or Work From Home with `half_day_status` filtered unequal to Absent.

**Evidence** [leave_application.py L629–656](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L629-L656) `LeaveApplication.validate_attendance`

---

<a id="h-leave-109"></a>

### H-LEAVE-109 · Normalize half date

`defaulting` · trigger `validate` · applies to Leave Application · confidence high

With equal raw endpoints and `half_day` equal to one, force the start as `half_day_date`. With zero clear it to null. Otherwise leave it unchanged.

**Conditions**

- With equal raw endpoints and `half_day` equal to one, force the start as `half_day_date`.
- With zero clear it to null.
- Otherwise leave it unchanged.

**Steps**

1. With equal raw endpoints and `half_day` equal to one, force the start as `half_day_date`.
2. With zero clear it to null.
3. Otherwise leave it unchanged.

**Edge cases**

- With zero clear it to null.
- Otherwise leave it unchanged.

**Evidence** [leave_application.py L679–684](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L679-L684) `LeaveApplication.set_half_day_date`

---

<a id="h-leave-110"></a>

### H-LEAVE-110 · Optional calendar source

`validation` · trigger `validate` · applies to Leave Application · confidence high

For optional leave get the company period for both endpoints. Reject if no active period is found. Reject if the first period lacks `optional_holiday_list` and identify that period.

**Conditions**

- Reject if no active period is found.
- Reject if the first period lacks `optional_holiday_list` and identify that period.

**Refused when**

- Refuse optional leave without an active company period for the requested dates and report the missing period.
- Reject if the first period lacks `optional_holiday_list` and identify that period.

**Edge cases**

- Reject if no active period is found.

**Porting notes**

- Related rules are [H-LEAVE-269](/kb/rules/h-leave-3/#h-leave-269).

**Evidence** [leave_application.py L658–668](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L658-L668) `LeaveApplication.validate_optional_leave`; [leave_application.py L89–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L89-L90) `LeaveApplication.validate`

**Tests cited** `TestLeaveApplication.test_optional_leave`

---

<a id="h-leave-111"></a>

### H-LEAVE-111 · Optional calendar membership

`validation` · trigger `validate` · applies to Leave Application · confidence high

For optional leave walk every day from start to end inclusive. Reject the first date without a Holiday child of the selected optional list and identify that date.

**Conditions**

- Reject the first date without a Holiday child of the selected optional list and identify that date.

**Refused when**

- Reject the first date without a Holiday child of the selected optional list and identify that date.

**Edge cases**

- Reject the first date without a Holiday child of the selected optional list and identify that date.

**Evidence** [leave_application.py L669–677](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L669-L677) `LeaveApplication.validate_optional_leave`; [leave_application.py L89–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L89-L90) `LeaveApplication.validate`

**Tests cited** `TestLeaveApplication.test_optional_leave`

---

<a id="h-leave-112"></a>

### H-LEAVE-112 · Self approval

`permission` · trigger `onload / validate` · applies to Leave Application · confidence high

Expose HR Settings `prevent_self_leave_approval` on load, default off. When enabled, refuse Approved status as self approval if the employee user equals the session user and there is no Leave Application workflow. A workflow bypasses this check.

**Conditions**

- Expose HR Settings `prevent_self_leave_approval` on load, default off.
- When enabled, refuse Approved status as self approval if the employee user equals the session user and there is no Leave Application workflow.

**Steps**

1. Expose HR Settings `prevent_self_leave_approval` on load, default off.
2. When enabled, refuse Approved status as self approval if the employee user equals the session user and there is no Leave Application workflow.
3. A workflow bypasses this check.

**Settings**

- Expose HR Settings `prevent_self_leave_approval` on load, default off.
- When enabled, refuse Approved status as self approval if the employee user equals the session user and there is no Leave Application workflow.

**Refused when**

- When enabled, refuse Approved status as self approval if the employee user equals the session user and there is no Leave Application workflow.

**Edge cases**

- When enabled, refuse Approved status as self approval if the employee user equals the session user and there is no Leave Application workflow.

**Evidence** [leave_application.py L934–945](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L934-L945) `LeaveApplication.validate_for_self_approval`; [leave_application.py L947–951](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L947-L951) `LeaveApplication.onload`; [hr_settings.json L319–324](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L319-L324) `<module>`

**Tests cited** `TestLeaveApplication.test_self_leave_approval_allowed`, `TestLeaveApplication.test_self_leave_approval_not_allowed`

---

<a id="h-leave-113"></a>

### H-LEAVE-113 · Approver required

`validation` · trigger `validate` · applies to Leave Application · confidence high

For any noncancelled document lacking `leave_approver`, require an approver if HR Settings `leave_approver_mandatory_in_leave_application` is enabled. It defaults off.

**Conditions**

- For any noncancelled document lacking `leave_approver`, require an approver if HR Settings `leave_approver_mandatory_in_leave_application` is enabled.

**Settings**

- For any noncancelled document lacking `leave_approver`, require an approver if HR Settings `leave_approver_mandatory_in_leave_application` is enabled.

**Refused when**

- For any noncancelled document lacking `leave_approver`, require an approver if HR Settings `leave_approver_mandatory_in_leave_application` is enabled.

**Evidence** [leave_application.py L920–926](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L920-L926) `LeaveApplication.validate_leave_approver`; [hr_settings.json L91–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L91-L96) `<module>`

**Tests cited** `TestLeaveApplication.test_leave_approver_mandatory`

---

<a id="h-leave-114"></a>

### H-LEAVE-114 · Approver display name

`defaulting` · trigger `validate` · applies to Leave Application · confidence high

Clear the name without an approver. Otherwise resolve full name only when missing or when the approver changed.

**Conditions**

- Clear the name without an approver.
- Otherwise resolve full name only when missing or when the approver changed.

**Steps**

1. Clear the name without an approver.
2. Otherwise resolve full name only when missing or when the approver changed.

**Edge cases**

- Clear the name without an approver.
- Otherwise resolve full name only when missing or when the approver changed.

**Evidence** [leave_application.py L928–932](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L928-L932) `LeaveApplication.set_leave_approver_name`

**Tests cited** `TestLeaveApplication.test_leave_approver_mandatory`

---

<a id="h-leave-115"></a>

### H-LEAVE-115 · Employee leave visibility

`permission` · trigger `called-by:get_number_of_leave_days / get_holidays / get_leave_approver / get_leave_details / get_leave_balance_on` · applies to Leave Application · confidence high

Allow the employee user, resolved leave approver or anyone with Employee read permission. Also allow a caller supplying a readable application whose stored employee matches. Deny access with a permission error if none applies.

**Conditions**

- Allow the employee user, resolved leave approver or anyone with Employee read permission.
- Deny access with a permission error if none applies.

**Steps**

1. Allow the employee user, resolved leave approver or anyone with Employee read permission.
2. Also allow a caller supplying a readable application whose stored employee matches.
3. Deny access with a permission error if none applies.

**Refused when**

- Deny leave access if the caller is neither the employee user nor the resolved approver and has neither employee read access nor a readable application matching this employee.

**Porting notes**

- Related rules are [H-LEAVE-116](/kb/rules/h-leave-1/#h-leave-116).

**Evidence** [leave_application.py L1601–1614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1601-L1614) `validate_leave_access`

**Tests cited** `TestLeaveApplication.test_leave_access_control_flow`, `TestLeaveApplication.test_leave_approver_with_restricted_employee_access`, `TestLeaveApplication.test_leave_access_for_workflow_reviewer_without_employee_permission`, `TestLeaveApplication.test_leave_approver_perms`

---

<a id="h-leave-116"></a>

### H-LEAVE-116 · Resolve approver

`integration` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_leave_approver` · applies to Leave Application · confidence high

After leave access checking, use the employee leave approver. If missing with a department, look up the Department Approver for that parent, `leave_approvers` field and index one. Return the result even if empty.

**Conditions**

- After leave access checking, use the employee leave approver.
- If missing with a department, look up the Department Approver for that parent, `leave_approvers` field and index one.
- Return the result even if empty.

**Steps**

1. After leave access checking, use the employee leave approver.
2. If missing with a department, look up the Department Approver for that parent, `leave_approvers` field and index one.
3. Return the result even if empty.

**Edge cases**

- If missing with a department, look up the Department Approver for that parent, `leave_approvers` field and index one.
- Return the result even if empty.

**Porting notes**

- Related rules are [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115).

**Evidence** [leave_application.py L1568–1570](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1568-L1570) `get_leave_approver`; [leave_application.py L1573–1583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1573-L1583) `get_employee_leave_approver`

**Tests cited** `TestLeaveApplication.test_leave_approver_perms`, `TestLeaveApplication.test_leave_approver_with_restricted_employee_access`

---

<a id="h-leave-117"></a>

### H-LEAVE-117 · Approver and obligation

`permission` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_leave_approver_and_mandatory` · applies to Leave Application · confidence high

Require Employee read permission and refuse unauthorized users. Return the resolved approver and numeric one or zero for HR Settings `leave_approver_mandatory_in_leave_application`.

**Conditions**

- Require Employee read permission and refuse unauthorized users.

**Steps**

1. Require Employee read permission and refuse unauthorized users.
2. Return the resolved approver and numeric one or zero for HR Settings `leave_approver_mandatory_in_leave_application`.

**Settings**

- Return the resolved approver and numeric one or zero for HR Settings `leave_approver_mandatory_in_leave_application`.

**Refused when**

- Require Employee read permission and refuse unauthorized users.

**Edge cases**

- Return the resolved approver and numeric one or zero for HR Settings `leave_approver_mandatory_in_leave_application`.

**Porting notes**

- Related rules are [H-LEAVE-116](/kb/rules/h-leave-1/#h-leave-116).

**Evidence** [leave_application.py L1591–1598](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1591-L1598) `get_leave_approver_and_mandatory`

---

<a id="h-leave-118"></a>

### H-LEAVE-118 · Mandatory approval lookup

`integration` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_mandatory_approval` · applies to Leave Application · confidence high

Return the HR Settings `leave_approver_mandatory_in_leave_application` value for Leave Application. Every other document type returns `expense_approver_mandatory_in_expense_claim`.

**Steps**

1. Return the HR Settings `leave_approver_mandatory_in_leave_application` value for Leave Application.
2. Every other document type returns `expense_approver_mandatory_in_expense_claim`.

**Settings**

- Return the HR Settings `leave_approver_mandatory_in_leave_application` value for Leave Application.
- For other document types the method returns `expense_approver_mandatory_in_expense_claim`.

**Evidence** [leave_application.py L1512–1519](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1512-L1519) `get_mandatory_approval`

---

<a id="h-leave-119"></a>

### H-LEAVE-119 · Mobile approval request

`automation` · trigger `after_insert` · applies to Leave Application · confidence high

After insertion use cached employee user as sender and `leave_approver` as recipient. Skip if recipient is missing or equals sender. Otherwise insert a linked PWA Notification ignoring permissions identifying employee and request.

**Conditions**

- After insertion use cached employee user as sender and `leave_approver` as recipient.
- Skip if recipient is missing or equals sender.
- Otherwise insert a linked PWA Notification ignoring permissions identifying employee and request.

**Steps**

1. After insertion use cached employee user as sender and `leave_approver` as recipient.
2. Skip if recipient is missing or equals sender.
3. Otherwise insert a linked PWA Notification ignoring permissions identifying employee and request.

**Edge cases**

- Skip if recipient is missing or equals sender.
- Otherwise insert a linked PWA Notification ignoring permissions identifying employee and request.

**Evidence** [leave_application.py L74–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L74-L75) `LeaveApplication.after_insert`; [pwa_notifications.py L33–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L33-L50) `PWANotificationsMixin.notify_approver`; [pwa_notifications.py L60–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L60-L70) `<module>`

---

<a id="h-leave-120"></a>

### H-LEAVE-120 · Application update sequence

`automation` · trigger `on_update` · applies to Leave Application · confidence high

Only for Open applications with document status below one and HR Settings `send_leave_notification` enabled (default on), attempt approver email. Regardless of that guard, request sharing with the approver, publish refreshes and process the approval status notification in order.

**Conditions**

- Only for Open applications with document status below one and HR Settings `send_leave_notification` enabled (default on), attempt approver email.
- Regardless of that guard, request sharing with the approver, publish refreshes and process the approval status notification in order.

**Steps**

1. Only for Open applications with document status below one and HR Settings `send_leave_notification` enabled (default on), attempt approver email.
2. Regardless of that guard, request sharing with the approver, publish refreshes and process the approval status notification in order.

**Settings**

- Only for Open applications with document status below one and HR Settings `send_leave_notification` enabled (default on), attempt approver email.

**Porting notes**

- Related rules are [H-LEAVE-128](/kb/rules/h-leave-2/#h-leave-128), [H-LEAVE-273](/kb/rules/h-leave-3/#h-leave-273), [H-LEAVE-126](/kb/rules/h-leave-2/#h-leave-126), [H-LEAVE-121](/kb/rules/h-leave-2/#h-leave-121).

**Evidence** [leave_application.py L96–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L96-L104) `LeaveApplication.on_update`; [hr_settings.json L117–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L117-L123) `<module>`

---
