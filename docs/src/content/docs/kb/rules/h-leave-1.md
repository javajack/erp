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

`calculation` · trigger `before_validate (draft save and submit)` · applies to Leave Adjustment · confidence high

Before validation, on both draft save and submission, a Leave Adjustment rounds `leaves_to_adjust` to the precision of that field; when the field precision is falsy the integer System Settings `float_precision` is used, and 3 when that is also zero or unset. The conversion helper `flt` used for this (and for leave quantities generally) strips commas from text, returns 0 for null or unconvertible input, and rounds only when a precision is given. Rounding uses the method passed by the caller, else the System Settings `rounding_method`, else the legacy bankers method.

**Steps**

1. Legacy bankers method: multiply by ten to the precision (not at precision 0), round that to 8 places, then an exact half goes to the even integer at precision 0 and upwards (toward positive infinity) at other precisions; anything else goes to the nearest integer; divide back.
2. Modern bankers method: zero stays zero; round the scaled magnitude to 12 places; a fraction closer to one half than a binary epsilon (when that epsilon is below one half) goes to the even neighbour, otherwise round to nearest; restore scale and sign.
3. Commercial method: zero stays zero; add one floating-point spacing away from zero and then round to the precision; for a finite number whose spacing is at least a quarter of the rounding step, round the exact decimal value half away from zero instead.
4. Integer coercion by `cint`: try integer conversion, then truncate the float value, else return the default (normally 0).

**Settings**

- System Settings `float_precision` supplies the precision when the field has none (fallback 3).
- System Settings `rounding_method` selects the rounding method (fallback legacy bankers).

**Refused when**

- An unknown rounding method name stops the operation and names the method.

**Formula**

epsilon = two raised to (binary logarithm of scaled magnitude minus 52)

**Evidence** [leave_adjustment.py L15–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L15-L18) `LeaveAdjustment.before_validate`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [document.py L1745–1747](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1747) `Document.run_before_save_methods`

**Tests cited** `TestLeaveAdjustment.test_precision`

---

<a id="h-leave-002"></a>

### H-LEAVE-002 · Compensatory request: check order and half-day date

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

On validation of a Compensatory Leave Request the system checks, in this order: the employee is not inactive ([H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275)); the work dates against order, future start, joining date and relieving date ([H-LEAVE-260](/kb/rules/h-leave-3/#h-leave-260) to [H-LEAVE-262](/kb/rules/h-leave-3/#h-leave-262), future start dates being refused because the caller does not relax that default); if `half_day` is set, that `half_day_date` is present and lies within `work_from_date` to `work_end_date` inclusive; overlap with another request of the employee ([H-LEAVE-264](/kb/rules/h-leave-3/#h-leave-264)); holiday coverage ([H-LEAVE-006](/kb/rules/h-leave-1/#h-leave-006)); attendance coverage ([H-LEAVE-004](/kb/rules/h-leave-1/#h-leave-004), [H-LEAVE-005](/kb/rules/h-leave-1/#h-leave-005)); and finally that a leave type is chosen ([H-LEAVE-003](/kb/rules/h-leave-1/#h-leave-003)). The first failure stops the save.

**Refused when**

- A half-day request without a half day date is refused as that date being mandatory.
- A half day date before the work start or after the work end is refused as outside the work interval.

**Edge cases**

- If `half_day` is set without a date, require the missing half day date.

**Porting notes**

- Related rules are [H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275), [H-LEAVE-260](/kb/rules/h-leave-3/#h-leave-260), [H-LEAVE-261](/kb/rules/h-leave-3/#h-leave-261), [H-LEAVE-262](/kb/rules/h-leave-3/#h-leave-262), [H-LEAVE-264](/kb/rules/h-leave-3/#h-leave-264).

**Evidence** [compensatory_leave_request.py L22–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L22-L34) `CompensatoryLeaveRequest.validate`; [utils.py L191–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L191-L202) `validate_dates`

---

<a id="h-leave-003"></a>

### H-LEAVE-003 · Compensatory type presence

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

After all other checks, validation refuses a Compensatory Leave Request without `leave_type`. The server does not check that the chosen type is a compensatory type; only the form filters the choice ([H-LEAVE-011](/kb/rules/h-leave-1/#h-leave-011)), so a request entered through the programming interface may name any leave type.

**Refused when**

- A request with no leave type is refused as the type being mandatory.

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

Validation counts the submitted Attendance rows of the employee dated within `work_from_date` to `work_end_date` inclusive whose status is Present, Work From Home or Half Day, and refuses the request when that count is below the number of calendar days in the interval. A Half Day row counts as one whole row, and rows are not de-duplicated by date, so two rows on one date can mask a missing date.

**Conditions**

- This runs after the half-day attendance check ([H-LEAVE-004](/kb/rules/h-leave-1/#h-leave-004)).

**Refused when**

- Fewer qualifying attendance rows than calendar days: the request is refused because the employee was not present on all the days.

**Formula**

required = end minus start in days plus one

**Evidence** [compensatory_leave_request.py L36–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L36-L48) `CompensatoryLeaveRequest.validate_attendance`; [compensatory_leave_request.py L57–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L57-L58) `CompensatoryLeaveRequest.validate_attendance`

---

<a id="h-leave-006"></a>

### H-LEAVE-006 · Holiday coverage

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

Validation reads the holiday dates of the employee between `work_from_date` and `work_end_date` (weekly offs included, resolved through the holiday list assignments, [H-LEAVE-252](/kb/rules/h-leave-3/#h-leave-252)) and refuses the request when there are fewer holidays than calendar days in the interval, so every worked day must be a holiday. For a single day the message says that date is not a holiday; for several days it says the days in the range are not all valid holidays.

**Refused when**

- Single-day request on a non-holiday: refused, naming the date.
- Multi-day request containing any non-holiday: refused, naming the range.

**Edge cases**

- An employee with no resolvable holiday list is refused by the holiday lookup itself ([H-LEAVE-241](/kb/rules/h-leave-3/#h-leave-241)).

**Porting notes**

- Related rules are [H-LEAVE-252](/kb/rules/h-leave-3/#h-leave-252).

**Formula**

required = `work_end_date` − `work_from_date` + 1

**Evidence** [compensatory_leave_request.py L60–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L60-L71) `CompensatoryLeaveRequest.validate_holidays`; [utils.py L740–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L740-L764) `get_holiday_dates_for_employee`

---

<a id="h-leave-007"></a>

### H-LEAVE-007 · Compensatory entitlement date

`calculation` · trigger `on_submit` · applies to Compensatory Leave Request · confidence high

On submission the granted quantity is the number of calendar days from `work_from_date` to `work_end_date` inclusive, minus 0.5 when `half_day` is set. The day after `work_end_date` is the effective date. The system looks for an active Leave Period of the employee company covering the effective date; when there is none, submission is refused and the user is told the effective date and asked to create a Leave Period for it. No rounding is applied to the quantity.

**Refused when**

- No active leave period of the company covers the day after the work end: submission is refused.
- The leave period lookup itself refuses a user without read access to Leave Period or Leave Application, or without select access to the company ([H-LEAVE-268](/kb/rules/h-leave-3/#h-leave-268)).

**Porting notes**

- Related rules are [H-LEAVE-268](/kb/rules/h-leave-3/#h-leave-268), [H-LEAVE-269](/kb/rules/h-leave-3/#h-leave-269).

**Formula**

days = `work_end_date` − `work_from_date` + 1 − half day deduction

**Evidence** [compensatory_leave_request.py L73–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L73-L81) `CompensatoryLeaveRequest.on_submit`; [compensatory_leave_request.py L95–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L95-L105) `CompensatoryLeaveRequest.on_submit`; [utils.py L329–353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L353) `get_leave_period`

**Tests cited** `TestCompensatoryLeaveRequest.test_half_day_compensatory_leave`, `TestCompensatoryLeaveRequest.test_request_on_leave_period_boundary`

---

<a id="h-leave-008"></a>

### H-LEAVE-008 · Top up an existing allocation with compensatory days

`posting` · trigger `on_submit` · applies to Compensatory Leave Request · confidence high

On submission, when a leave period exists, the system takes one submitted Leave Allocation of the same employee and leave type whose `from_date` is on or before the day after the work end and whose `to_date` is on or after it (limit one, no explicit ordering). It adds the earned days to `new_leaves_allocated`, runs the full allocation validation ([H-LEAVE-400](/kb/rules/h-leave-4/#h-leave-400)), writes the recomputed `total_leaves_allocated` into both `new_leaves_allocated` and `total_leaves_allocated` without a normal save, and posts a non-carry-forward ledger row of exactly the earned days from the effective date to the allocation end ([H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207)). It then stores the allocation name in `leave_allocation` on the request. When no such allocation exists, a new one is created instead ([H-LEAVE-009](/kb/rules/h-leave-1/#h-leave-009)).

**Conditions**

- A leave period covers the day after `work_end_date`.

**Edge cases**

- Because the recomputed total includes carried-forward days, those days are folded into `new_leaves_allocated` on the stored allocation.

**Porting notes**

- The read and increment are separate operations.
- Related rules are [H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Positive earned days | Post opposite days on cancellation. |

**Evidence** [compensatory_leave_request.py L79–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L79-L94) `CompensatoryLeaveRequest.on_submit`; [compensatory_leave_request.py L126–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L126-L140) `CompensatoryLeaveRequest.get_existing_allocation`; [utils.py L634–639](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L634-L639) `create_additional_leave_ledger_entry`

**Tests cited** `TestCompensatoryLeaveRequest.test_allocation_update_on_submit`, `TestCompensatoryLeaveRequest.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-009"></a>

### H-LEAVE-009 · Create an allocation for compensatory days

`state` · trigger `on_submit` · applies to Compensatory Leave Request · confidence high

When no submitted allocation covers the effective date, submission creates a Leave Allocation with the employee, employee name and leave type of the request, `from_date` the day after `work_end_date`, `to_date` the end of the first leave period returned, `carry_forward` equal to the integer `is_carry_forward` flag of the Leave Type, both `new_leaves_allocated` and `total_leaves_allocated` equal to the earned days, and the request reason as `description`. It is inserted with insert permission checks bypassed and then submitted, and its name is stored in `leave_allocation` on the request.

**Conditions**

- A leave period covers the effective date and no submitted allocation of the employee and type does.

**Settings**

- Leave Type `is_carry_forward` decides whether the new allocation also carries forward the previous balance.

**Edge cases**

- The insert and submit run the normal allocation rules: validation recomputes the total (adding carried days, [H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064), [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065)) and submission posts the ledger rows and expires the previous allocation when carrying ([H-LEAVE-070](/kb/rules/h-leave-1/#h-leave-070)). Any of those refusals fails the request submission.

**Porting notes**

- Related rules are [H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-070](/kb/rules/h-leave-1/#h-leave-070).

**Open questions**

- Whether the later submit call also skips permission checks depends on the framework keeping the flag set by the insert.

**Evidence** [compensatory_leave_request.py L142–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L142-L160) `CompensatoryLeaveRequest.create_leave_allocation`; [compensatory_leave_request.py L91–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L91-L94) `CompensatoryLeaveRequest.on_submit`

**Tests cited** `TestCompensatoryLeaveRequest.test_leave_balance_on_submit`, `TestCompensatoryLeaveRequest.test_request_on_leave_period_boundary`

---

<a id="h-leave-010"></a>

### H-LEAVE-010 · Cancel compensatory days

`posting` · trigger `on_cancel` · applies to Compensatory Leave Request · confidence high

On cancellation, only when the request has `leave_allocation` set, the system computes the same day count as on submission (inclusive calendar days, less 0.5 for `half_day`), subtracts it from `new_leaves_allocated` of that allocation and floors the result at zero. It runs the full allocation validation ([H-LEAVE-400](/kb/rules/h-leave-4/#h-leave-400)), writes the recomputed total into both `new_leaves_allocated` and `total_leaves_allocated`, and posts a ledger row of minus the full day count from the day after `work_end_date` to the allocation end, even when the floor made the field reduction smaller.

**Conditions**

- `leave_allocation` is set on the request.

**Edge cases**

- Nothing checks whether the days were already used, so the ledger balance can become negative.
- The method does not check the document status of the linked allocation and does not clear the link on the request.

**Open questions**

- Whether the framework blocks cancelling an allocation still linked from a submitted request was not established here.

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

On every refresh of a Compensatory Leave Request the browser limits the `leave_type` choices to leave types marked `is_compensatory`. When `half_day` is changed, the half day date (`half_day_date`) is made mandatory if the value equals 1 and optional otherwise.

**Conditions**

- The mandatory flag is changed only by the change event of `half_day`, not on refresh.

**Edge cases**

- A saved record reopened with `half_day` ticked does not have the browser mandatory flag set by this script.
- The leave type limit is a picker filter only.

**Evidence** [compensatory_leave_request.js L1–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.js#L1-L21) `<module>`

---

<a id="h-leave-012"></a>

### H-LEAVE-012 · Holiday list assignment start must lie inside the list

`validation` · trigger `validate` · applies to Holiday List Assignment · confidence high

On validation of a Holiday List Assignment, the first check reads `from_date` and `to_date` of the chosen Holiday List and refuses the assignment when its `from_date` is before the list start or after the list end; both ends are allowed. The read-only values `holiday_list_start` and `holiday_list_end` are computed on demand from the list, and are empty when no list is chosen. The duplicate check ([H-LEAVE-013](/kb/rules/h-leave-1/#h-leave-013)) runs only after this one.

**Refused when**

- Assignment start date outside the holiday list date range: refused.

**Evidence** [holiday_list_assignment.py L42–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L42-L48) `HolidayListAssignment.validate_assignment_start_date`; [holiday_list_assignment.py L21–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L21-L23) `HolidayListAssignment.validate`; [holiday_list_assignment.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L14-L15) `HolidayListAssignment.holiday_list_start`; [holiday_list_assignment.py L18–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L18-L19) `HolidayListAssignment.holiday_list_end`

---

<a id="h-leave-013"></a>

### H-LEAVE-013 · Duplicate calendar assignment

`validation` · trigger `validate` · applies to Holiday List Assignment · confidence high

Validation refuses a Holiday List Assignment when a submitted assignment already exists with the same `assigned_to` and the same `from_date`, and links the existing record. Drafts and cancelled records do not count, and the search is not narrowed by the kind of target or by the holiday list.

**Refused when**

- A submitted assignment with the same target and start date exists: refused as a duplicate assignment with a link to it.

**Evidence** [holiday_list_assignment.py L25–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L25-L40) `HolidayListAssignment.validate_existing_assignment`

**Tests cited** `IntegrationTestHolidayListAssignment.test_exisitng_assignment`

---

<a id="h-leave-014"></a>

### H-LEAVE-014 · Holiday assignment target

`defaulting` · trigger `client` · applies to Holiday List Assignment · confidence high

On refresh a Holiday List Assignment labels the target field `assigned_to` with the value of `applicable_for`. Changing `applicable_for` shows `employee_name` and `employee_company` only when it is Employee, clears `assigned_to`, `employee_name` and `employee_company`, and relabels the target. Choosing a non-empty target while the category is Employee reads that Employee's `employee_name` and `company` and writes them into `employee_name` and `employee_company`.

**Conditions**

- Employee details are fetched only when `applicable_for` is Employee and `assigned_to` is filled.

**Edge cases**

- Refresh only relabels; it does not show the two employee fields again on an already saved record.
- For a Company target nothing is fetched.

**Evidence** [holiday_list_assignment.js L4–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.js#L4-L37) `<module>`; [holiday_list_assignment.js L54–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.js#L54-L56) `<module>`

---

<a id="h-leave-015"></a>

### H-LEAVE-015 · Calendar start default

`defaulting` · trigger `client` · applies to Holiday List Assignment · confidence high

When a holiday list is chosen on a Holiday List Assignment, the browser reads the list's `from_date` and `to_date`. It writes the start into the assignment's `from_date` and into `holiday_list_start`, and the end into `holiday_list_end`. Clearing `holiday_list` changes nothing.

**Conditions**

- `holiday_list` is filled.

**Edge cases**

- A start date typed by the user is overwritten when a holiday list is chosen afterwards.
- The previously copied dates stay after the list is cleared.

**Evidence** [holiday_list_assignment.js L38–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.js#L38-L53) `<module>`

---

<a id="h-leave-016"></a>

### H-LEAVE-016 · Preview adjusted allocation

`calculation` · trigger `before_save (draft save only)` · applies to Leave Adjustment · confidence high

When a Leave Adjustment is saved as a draft, `leaves_after_adjustment` is set to `allocated_leaves` plus `leaves_to_adjust` for type Allocate, or minus it for type Reduce (both read as numbers, missing treated as zero). Any other type leaves the field unchanged. The framework does not run this step in the submit action, so submitting does not recompute the figure.

**Edge cases**

- `allocated_leaves` is fetched from `total_leaves_allocated` of the linked allocation, so the result ignores days already taken and other ledger movements.

**Formula**

result = `allocated_leaves` ± `leaves_to_adjust`

**Evidence** [leave_adjustment.py L23–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L23-L27) `LeaveAdjustment.set_leaves_after_adjustment`; [leave_adjustment.py L20–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L20-L21) `LeaveAdjustment.before_save`; [document.py L1752–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1757) `Document.run_before_save_methods`; [leave_adjustment.json L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L100-L105) `<module>`

**Tests cited** `TestLeaveAdjustment.test_increase_balance_with_adjustment`, `TestLeaveAdjustment.test_decrease_balance_with_adjustment`

---

<a id="h-leave-017"></a>

### H-LEAVE-017 · One adjustment per grant

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

Validation of a Leave Adjustment first refuses it when a submitted adjustment already exists for the same employee and the same `leave_allocation`, and asks the user to amend that one. The check then continues with the non-zero test ([H-LEAVE-018](/kb/rules/h-leave-1/#h-leave-018)), the maximum allocation test ([H-LEAVE-019](/kb/rules/h-leave-1/#h-leave-019)) and the balance test ([H-LEAVE-020](/kb/rules/h-leave-1/#h-leave-020)), in that order. Draft and cancelled adjustments do not block, so only one submitted adjustment per employee and allocation can exist.

**Refused when**

- A submitted adjustment already exists for this employee and allocation: refused with a link to it.

**Edge cases**

- Then check nonzero quantity, allocation ceiling and available balance.

**Evidence** [leave_adjustment.py L35–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L35-L46) `LeaveAdjustment.validate_duplicate_leave_adjustment`; [leave_adjustment.py L29–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L29-L33) `LeaveAdjustment.validate`

**Tests cited** `TestLeaveAdjustment.test_duplicate_leave_adjustment`

---

<a id="h-leave-018"></a>

### H-LEAVE-018 · Zero adjustment

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

Validation refuses a Leave Adjustment whose `leaves_to_adjust`, after the rounding of [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001), equals zero. A negative quantity passes this test; the field definition separately marks it as non-negative ([H-LEAVE-314](/kb/rules/h-leave-3/#h-leave-314)).

**Refused when**

- Quantity equal to zero: the user is asked to enter a non-zero value.

**Porting notes**

- Preserve the separate nonnegative field constraint in [H-LEAVE-314](/kb/rules/h-leave-3/#h-leave-314).

**Evidence** [leave_adjustment.py L48–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L48-L50) `LeaveAdjustment.validate_non_zero_adjustment`

---

<a id="h-leave-019"></a>

### H-LEAVE-019 · Adjustment ceiling

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

For any adjustment type other than Reduce, validation reads `max_leaves_allowed` of the Leave Type and refuses the adjustment when that limit is non-zero and `allocated_leaves` plus `leaves_to_adjust` is strictly greater than it. Equality passes. Only the total of the linked allocation and this one quantity are compared; other allocations in the period and days already used are not considered.

**Conditions**

- Adjustment type is not Reduce.
- Leave Type `max_leaves_allowed` is non-zero.

**Settings**

- Leave Type `max_leaves_allowed`: the ceiling; zero or empty disables the check.

**Refused when**

- New allocation above the maximum: refused, naming the limit and the leave type.

**Formula**

proposed = `allocated_leaves` + `leaves_to_adjust`

**Evidence** [leave_adjustment.py L52–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L52-L65) `LeaveAdjustment.validate_over_allocation`

**Tests cited** `TestLeaveAdjustment.test_adjustment_for_over_allocation`

---

<a id="h-leave-020"></a>

### H-LEAVE-020 · Adjustment balance floor

`validation` · trigger `validate` · applies to Leave Adjustment · confidence high

For any adjustment type other than Allocate, validation reads the leave balance of the employee and leave type on `posting_date` (the balance calculation of [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141) without consumption mode) and refuses the adjustment when that balance is strictly less than `leaves_to_adjust`. Equality passes. The comparison uses the unrounded balance.

**Conditions**

- Adjustment type is not Allocate.

**Refused when**

- Reduction larger than the available balance: refused, naming the employee, the balance and the leave type.

**Edge cases**

- The Leave Type setting that allows negative balances is not consulted here.

**Porting notes**

- Related rules are [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141).

**Evidence** [leave_adjustment.py L67–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L67-L80) `LeaveAdjustment.validate_leave_balance`; [leave_application.py L1056–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1056-L1104) `get_leave_balance_on`

**Tests cited** `TestLeaveAdjustment.test_adjustment_for_negative_leave_balance`, `TestLeaveAdjustment.test_decrease_balance_after_leave_is_applied`, `TestLeaveAdjustment.test_back_dated_leave_adjustment`

---

<a id="h-leave-021"></a>

### H-LEAVE-021 · Adjustment movement

`posting` · trigger `on_submit / on_cancel` · applies to Leave Adjustment · confidence high

Submitting a Leave Adjustment posts one leave ledger row with transaction type Leave Adjustment from the adjustment `from_date` to `to_date` (fetched from the allocation), with `leaves_to_adjust` positive for type Allocate and negated otherwise, and `is_lwp` copied from the Leave Type. The employee, employee name and leave type come from the adjustment, and the carry-forward and expired flags are 0. Cancelling calls the same routine in deletion mode, which physically removes every ledger row carrying the adjustment name.

**Conditions**

- Runs on submission and on cancellation, with no further guard.

**Edge cases**

- Cancellation performs no balance or leave-application check, so removing an Allocate adjustment can leave the balance negative.
- Deletion also removes one submitted expired non-carry ledger row of the same employee and leave type chosen with an empty creation-date prefix, because an adjustment has no allocation ledger row to date it ([H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046), [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047)). Such a row may belong to an unrelated allocation.

**Porting notes**

- Related rules are [H-LEAVE-045](/kb/rules/h-leave-1/#h-leave-045), [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047).

**Formula**

movement = `leaves_to_adjust` for Allocate, else its negative

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Signed adjustment days, not money | Physical deletion of the rows of this transaction, plus possibly one expiry row |

**Evidence** [leave_adjustment.py L88–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L88-L99) `LeaveAdjustment.create_leave_ledger_entry`; [leave_adjustment.py L82–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L82-L83) `LeaveAdjustment.on_submit`; [leave_adjustment.py L85–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L85-L86) `LeaveAdjustment.on_cancel`; [leave_ledger_entry.py L66–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L66-L99) `create_leave_ledger_entry`; [leave_ledger_entry.py L102–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L102-L127) `get_previous_expiry_ledger_entry`

**Tests cited** `TestLeaveAdjustment.test_increase_balance_with_adjustment`, `TestLeaveAdjustment.test_decrease_balance_with_adjustment`, `TestLeaveAdjustment.test_back_dated_leave_adjustment`, `TestLeaveAdjustment.test_reduction_type_adjustment_while_carry_forwarding_leaves`, `TestLeaveAdjustment.test_allocate_type_adjustment_while_carry_forwarding_leaves`

---

<a id="h-leave-022"></a>

### H-LEAVE-022 · Find a covering grant

`integration` · trigger `api:hrms.hr.doctype.leave_adjustment.leave_adjustment.get_leave_allocation_for_posting_date` · applies to Leave Adjustment · confidence high

The callable method returns the names of the submitted Leave Allocations of the given employee and leave type whose `from_date` is on or before and `to_date` on or after the given posting date. It uses the permission-checked list query, so only allocations visible to the caller are returned, newest first, with no page limit ([H-LEAVE-398](/kb/rules/h-leave-4/#h-leave-398)). The method writes nothing; the form takes the first name ([H-LEAVE-024](/kb/rules/h-leave-1/#h-leave-024)).

**Evidence** [leave_adjustment.py L103–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L103-L119) `get_leave_allocation_for_posting_date`

---

<a id="h-leave-023"></a>

### H-LEAVE-023 · Adjustment type search

`integration` · trigger `api:hrms.hr.doctype.leave_adjustment.leave_adjustment.get_allocated_leave_types` · applies to Leave Adjustment · confidence high

The `leave_type` search of Leave Adjustment returns the `leave_type` and name of every submitted Leave Allocation of the employee in the filter, using the permission-checked list call. The search text, the paging inputs and any date are not applied to the query. Default ordering is described in [H-LEAVE-398](/kb/rules/h-leave-4/#h-leave-398).

**Conditions**

- Only submitted allocations (`docstatus` 1) of the given employee are returned.

**Edge cases**

- An employee with several allocations of one leave type gets that type listed once per allocation.
- Expired or future allocations are offered too, because no date is filtered.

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

The method behind the weekly-off button walks every date from `start_date` through `end_date` inclusive in ascending order and, for each date whose English weekday name is in `days` and that is not already among the listed block dates, appends a child row with that date and the given reason. A reversed range adds nothing. The method only changes the document in memory; it is stored when the user saves, and the duplicate check then applies ([H-LEAVE-025](/kb/rules/h-leave-1/#h-leave-025)).

**Evidence** [leave_block_list.py L23–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L23-L26) `LeaveBlockList.set_weekly_off_dates`; [leave_block_list.py L28–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L28-L42) `LeaveBlockList.get_block_dates_from_date`

---

<a id="h-leave-027"></a>

### H-LEAVE-027 · Weekly block inputs

`defaulting` · trigger `client` · applies to Leave Block List · confidence high

The day-wise dates button on a Leave Block List opens a dialogue with a start date, an end date, a set of weekdays and a reason, all mandatory. All seven weekdays start unticked and can be selected together. On confirmation the browser calls `set_weekly_off_dates` with these four values, marks the form as changed and closes the dialogue at once.

**Conditions**

- All four dialogue fields are filled.

**Edge cases**

- The dialogue does not check that the end date is on or after the start date.
- The form is marked changed without waiting for the result of the call, and the added rows are stored only when the list is saved.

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

When an employee with a department is known, the block list linked on the Department is also a candidate if that list has no leave type, or no leave type was requested, or both are equal; it passes the same exemption test as company lists. The department list is not filtered by company or by `applies_to_all_departments`. Names are de-duplicated, and the block dates of those lists falling between the two dates inclusive are returned with their reasons, in no explicit order.

**Open questions**

- A department without a block list still passes an empty name to these lookups; what the single-value lookup returns for an empty name was not established.

**Evidence** [leave_block_list.py L80–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L80-L89) `get_applicable_block_lists`; [leave_block_list.py L45–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L45-L55) `get_applicable_block_dates`; [leave_block_list.py L73–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L73-L78) `get_applicable_block_lists`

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

When `from_date` of a Leave Period is changed to a non-empty value while `to_date` is empty, the browser sets `to_date` to twelve months after the start, less one day. On load the script also registers a company filter for a field called `department`; the Leave Period definition has no such field, so that filter has no effect on the form.

**Conditions**

- `from_date` is filled and `to_date` is empty.

**Edge cases**

- A filled `to_date` is never recalculated.

**Formula**

to_date = add_months(from_date, 12) - 1 day

**Evidence** [leave_period.js L4–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.js#L4-L20) `<module>`; [leave_period.json L9–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L9-L17) `<module>`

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

When a Leave Type is saved with `is_lwp` set, the system searches all Leave Allocation records of this type whose `from_date` is on or before today and whose `to_date` is on or after today, whatever their document status. If any exists, the save is refused and the message lists the allocation names. If none exists, or `is_lwp` is not set, this check does nothing.

**Conditions**

- `is_lwp` is set on the Leave Type.
- An allocation of this type spans today, both ends inclusive; draft and cancelled allocations count because no status filter is applied.

**Refused when**

- Unpaid classification is refused while any allocation of the type spans today; the user is told which allocations are linked.

**Edge cases**

- Allocations that ended before today or start after today do not block the change.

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

On saving an existing Leave Type, if the previously saved version was an earned leave type (`is_earned_leave`) and its `max_leaves_allowed` was greater than the new value, the system checks whether any Leave Allocation of this type spans today. If one does, it shows a warning that the scheduler may then allocate a wrong number of earned leaves; the save still succeeds.

**Conditions**

- A previous saved version exists (not on first insert).
- The previous version had `is_earned_leave` set; the current value of that flag is not looked at.
- The old `max_leaves_allowed` is strictly greater than the new one.
- An allocation of the type has `from_date` on or before today and `to_date` on or after today, of any document status; the existence check is requested with caching.

**Edge cases**

- The comparison is purely numeric, so lowering the ceiling to zero also raises the warning, and raising it from zero to a positive value does not.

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

When `earned_leave_frequency` of a Leave Type is changed, the browser replaces the choices of `allocate_on_day`. For Monthly they are First Day, Date of Joining and Last Day; for any other value they are First Day and Last Day.

**Conditions**

- `earned_leave_frequency` has just been changed.

**Edge cases**

- The narrowing happens only on change: a saved non-monthly leave type that is reopened shows the choices of the definition.
- The script does not clear an already selected Date of Joining when it removes that choice.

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

- The application rows must lie wholly inside the interval of the entry being deleted; an application that only partly overlaps that interval is not detected and does not block deletion.
- The interval is that of the single entry requested: a carried forward entry can end earlier than the allocation itself.
- No document status filter is applied to the application rows.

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

Before deleting a transaction's ledger rows, the system picks at most one expiry row to delete with them. It first reads the creation timestamp of the newest nonexpired Leave Ledger Entry whose transaction type is Leave Allocation and whose transaction name equals the name being deleted, and reduces it to a calendar date. It then takes the newest submitted expired, non carried forward row of the same employee and leave type whose creation timestamp starts with that date. When the transaction being removed is not an allocation (application, encashment, adjustment), the first lookup normally finds nothing, the date prefix is empty, and the second lookup therefore matches the newest such expiry row created on any day.

**Conditions**

- The expiry candidate must have `is_expired` 1, `is_carry_forward` 0, `docstatus` 1 and the same employee and leave type.

**Steps**

1. Read the creation time of the newest matching nonexpired allocation row; keep only its date, or an empty string if there is none.
2. Return the name of the newest expiry row whose creation time begins with that string, or nothing.

**Edge cases**

- Cancelling a leave application, encashment or adjustment of an employee who has any non carried forward expiry row for that leave type selects that unrelated row for deletion; the allocation it expired keeps its `expired` flag because no document event runs.
- Carried forward expiry rows are never selected.

**Porting notes**

- Neither lookup states an order; the framework default applies, which sorts by creation time descending. The second lookup does not require the expiry to belong to the same transaction. A re-implementation should decide whether to link each expiry to its allocation explicitly.

**Open questions**

- Whether removing an expiry row when a non-allocation transaction is cancelled is intended cannot be established from the code.

**Evidence** [leave_ledger_entry.py L102–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L102-L127) `get_previous_expiry_ledger_entry`; [database.py L686–694](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L686-L694) `Database.get_values`; [query.py L1485–1488](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1485-L1488) `Engine._validate_order_by`

---

<a id="h-leave-047"></a>

### H-LEAVE-047 · Remove transaction history

`posting` · trigger `on_cancel` · applies to Leave Ledger Entry · confidence high

To remove a transaction from the leave ledger, the system first runs the linked application check ([H-LEAVE-044](/kb/rules/h-leave-1/#h-leave-044)) when the transaction type is Leave Allocation. It then physically deletes every Leave Ledger Entry whose `transaction_name` equals the transaction's name, whatever the row's type, carry flag or expiry flag, together with the one expiry row chosen under [H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046). The rows are deleted by a direct query, so no ledger entry cancellation logic runs and no flag on any allocation is reset.

**Conditions**

- The application check runs only for the Leave Allocation transaction type.

**Steps**

1. Check for linked applications when an allocation is being removed.
2. Choose the related expiry row.
3. Delete all rows matching the transaction name or the chosen expiry row name.

**Edge cases**

- A document that requests deletion twice (an allocation with carried forward days, or an encashment that also wrote an offsetting row) removes all its rows on the first request; the second request can still remove a further expiry row chosen under [H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046).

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

`automation` · trigger `scheduler:daily_long; api:hrms.hr.doctype.leave_allocation.leave_allocation.expire_carried_forward_allocation (H-LEAVE-082)` · applies to Leave Ledger Entry · confidence high

The expiry scan first collects the names of Leave Types whose `expire_carry_forwarded_leaves_after_days` is greater than zero. It then selects every Leave Ledger Entry of transaction type Leave Allocation whose `to_date` is strictly before today and for which no other submitted allocation row with the same transaction name exists that either has the same `is_carry_forward` value, or is not carried forward and has a leave type outside that list. Each selected row is processed in turn, with its transaction name taken as the allocation name: a carried forward row goes to carried forward expiry ([H-LEAVE-051](/kb/rules/h-leave-1/#h-leave-051)), any other row to ordinary expiry ([H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050)). If nothing is selected, nothing happens.

**Conditions**

- `to_date` of the ledger row is earlier than today; a row ending today is not selected.
- No qualifying sibling row exists, as defined in the statement.

**Steps**

1. Collect the leave types with a carried forward expiry period; use a list with one empty string when there are none.
2. Select the qualifying allocation rows; the outer selection filters neither document status nor the expiry flag.
3. For each row call carried forward expiry or ordinary expiry according to `is_carry_forward`.

**Settings**

- Collect Leave Type names with positive carry expiry days, substituting a list containing an empty string if none.

**Refused when**

- The on-demand expiry call is refused with a permission error when the session user lacks submit permission on Leave Allocation; the user is told they may not complete the action ([H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082)). The nightly job itself makes no such check.

**Edge cases**

- For a type without a carried forward expiry period, the carried row of an allocation is skipped (its noncarried sibling blocks it) and only the noncarried row is expired.
- For a type with such a period, the carried and noncarried rows are selected independently.
- A row that already has an expiry row with the same carry flag is not selected again.
- The loop has no per-row error handling, so an error on one row stops the remaining rows of that run.

**Porting notes**

- The scheduled job and the on-demand call run the same scan. Related rules are [H-LEAVE-049](/kb/rules/h-leave-1/#h-leave-049), [H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050), [H-LEAVE-051](/kb/rules/h-leave-1/#h-leave-051) and [H-LEAVE-403](/kb/rules/h-leave-4/#h-leave-403).

**Evidence** [leave_ledger_entry.py L130–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L130-L184) `process_expired_allocation`; [leave_ledger_entry.py L187–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L187-L193) `create_expiry_ledger_entry`; [hooks.py L279–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L279-L282) `<module>`; [leave_allocation.py L560–565](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L560-L565) `expire_carried_forward_allocation`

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

`posting` · trigger `api:hrms.hr.doctype.leave_ledger_entry.leave_ledger_entry.expire_allocation; client (Expire Allocation action, H-LEAVE-084); called-by:process_expired_allocation; called-by:LeaveAllocation.on_submit` · applies to Leave Ledger Entry, Leave Allocation · confidence high

To expire an allocation, the system sums the signed days of all submitted Leave Ledger Entries of the same employee and leave type whose `to_date` is on or before the allocation end (`to_date`), with no lower date bound and no transaction type filter. When the sum is not zero or missing, it posts one noncarried row marked expired, of transaction type Leave Allocation under the allocation name, with days equal to the negated sum and both dates equal to the supplied `expiry_date`, or the allocation end when none is supplied. It then sets `expired` to 1 on the Leave Allocation, even when nothing was posted.

**Conditions**

- The allocation is not cancelled and the caller has write permission on it ([H-LEAVE-049](/kb/rules/h-leave-1/#h-leave-049)).

**Steps**

1. Sum the qualifying ledger days.
2. Choose the expiry date.
3. Post the opposite of the sum when it is truthy.
4. Set the expired flag.

**Edge cases**

- A negative sum produces a positive expiry row.
- The interactive action passes today as the expiry date, so the row is dated today and not at the allocation end.
- The routine does not look at the existing `expired` flag. A repeated call posts nothing new if the earlier expiry row ends on or before the allocation end, but a row dated after the allocation end is outside the sum and the same balance would be expired again.
- When the nightly scan calls it, the end date used is that of the selected ledger row.
- When a new allocation with carry forward is submitted, it is run on the latest earlier submitted allocation of the employee and type, with no supplied expiry date.

**Formula**

expiry days = -(sum of submitted days with to_date &lt;= allocation to_date)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Opposite of cumulative signed days | Direct expiry cancellation clears the expired flag. |

**Evidence** [leave_ledger_entry.py L224–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L224-L240) `expire_allocation`; [leave_ledger_entry.py L196–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L196-L207) `get_remaining_leaves`; [leave_ledger_entry.py L210–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L210-L221) `expire_allocation`; [leave_ledger_entry.py L183–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L183-L184) `process_expired_allocation`; [leave_ledger_entry.py L192–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L192-L193) `create_expiry_ledger_entry`; [leave_allocation.py L83–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L83-L86) `LeaveAllocation.on_submit`; [leave_allocation.js L113–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L113-L120) `<module>`

**Tests cited** `TestLeaveLedgerEntry.test_expire_allocation`, `TestLeaveApplication.test_leave_balance_when_allocation_is_expired_manually`

---

<a id="h-leave-051"></a>

### H-LEAVE-051 · Expire the carried remainder

`posting` · trigger `called-by:create_expiry_ledger_entry` · applies to Leave Ledger Entry · confidence high

For an expired carried forward ledger row, the system computes the signed usage of the employee and leave type between that row's own `from_date` and `to_date`, this time including expired rows (`skip_expired_leaves` false). It adds this usage, normally negative, to the row's `leaves`. Only when the result is greater than zero does it post a row with the negated result, dated on the row's `to_date`, under the same allocation name, marked expired and carried forward. It does not set the allocation's `expired` flag.

**Conditions**

- The remainder (carried days plus signed usage) is strictly positive.

**Steps**

1. Compute usage over the carried row's interval ([H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143) to [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145)).
2. Add the floating carried days and floating usage.
3. Post the negated remainder when positive.

**Edge cases**

- The window is the carried row's interval, which ends at the carried forward expiry date ([H-LEAVE-069](/kb/rules/h-leave-1/#h-leave-069)), not necessarily at the allocation end.
- All usage recorded in the window is set against the carried days first.
- Because expired rows are included, any other expiry row wholly inside the window also reduces the remainder.
- Nothing is posted when usage is equal to or larger than the carried days.

**Porting notes**

- Related rules are [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145).

**Formula**

remainder = flt(carried days) + flt(signed usage); posted days = -remainder when remainder &gt; 0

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

Validation of a Leave Allocation (draft save and submission) runs in this order and stops at the first refusal: date order ([H-LEAVE-055](/kb/rules/h-leave-1/#h-leave-055)), overlap ([H-LEAVE-056](/kb/rules/h-leave-1/#h-leave-056)), unpaid type ([H-LEAVE-057](/kb/rules/h-leave-1/#h-leave-057)), filling a missing employee name ([H-LEAVE-254](/kb/rules/h-leave-3/#h-leave-254)), computing carried and total days ([H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064) to [H-LEAVE-067](/kb/rules/h-leave-1/#h-leave-067)), and, only when `carry_forward` is set, writing the carried days onto the previous allocation ([H-LEAVE-068](/kb/rules/h-leave-1/#h-leave-068)). It then runs the three checks shared with edits after submission: later carry-forward allocation ([H-LEAVE-058](/kb/rules/h-leave-1/#h-leave-058)), total against calendar days ([H-LEAVE-059](/kb/rules/h-leave-1/#h-leave-059)) and the leave type maximum ([H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060)).

**Porting notes**

- Related rules are [H-LEAVE-254](/kb/rules/h-leave-3/#h-leave-254), [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065).

**Evidence** [leave_allocation.py L41–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L41-L49) `LeaveAllocation.validate`; [leave_allocation.py L51–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L51-L55) `LeaveAllocation.validate_leave_days_and_dates`; [utils.py L55–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L55-L57) `set_employee_name`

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

Validation refuses an allocation when another submitted Leave Allocation of the same employee and leave type has `to_date` on or after this `from_date` and `from_date` on or before this `to_date`. The record itself is excluded. A message first states that the type is already allocated for the employee and period, then the error links the first matching record (no explicit ordering).

**Refused when**

- Refuse an inclusive overlap with another submitted grant for the employee and type. Show the period and link the conflicting grant.

**Edge cases**

- Touching by one day counts as overlap; drafts and cancelled allocations are ignored.

**Evidence** [leave_allocation.py L189–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L189-L215) `LeaveAllocation.validate_allocation_overlap`

**Tests cited** `TestLeaveAllocation.test_overlapping_allocation`

---

<a id="h-leave-057"></a>

### H-LEAVE-057 · No unpaid grant

`validation` · trigger `validate` · applies to Leave Allocation · confidence high

Validation refuses any allocation of a leave type flagged as leave without pay (`is_lwp` on the Leave Type).

**Settings**

- Leave Type `is_lwp`: unpaid types cannot be allocated.

**Refused when**

- Leave type is leave without pay: refused, naming the type.

**Evidence** [leave_allocation.py L183–187](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L183-L187) `LeaveAllocation.validate_lwp`

---

<a id="h-leave-058"></a>

### H-LEAVE-058 · Future carry protection

`validation` · trigger `validate / on_update_after_submit (when new days changed)` · applies to Leave Allocation · confidence high

Reject if any submitted allocation for the same employee and type carries forward and starts strictly after this end. Identify the first returned future start and record without explicit ordering.

**Refused when**

- Refuse a grant preceding a submitted carry-forward grant for the same employee and type. Identify the later grant and its start date.

**Evidence** [leave_allocation.py L217–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L217-L237) `LeaveAllocation.validate_back_dated_allocation`

**Tests cited** `TestLeaveAllocation.test_validate_back_dated_allocation_update`

---

<a id="h-leave-059"></a>

### H-LEAVE-059 · Allocation versus calendar length

`validation` · trigger `validate / on_update_after_submit (when new days changed)` · applies to Leave Allocation · confidence high

The inclusive number of calendar days from `from_date` to `to_date` is compared with `total_leaves_allocated`. When the total is strictly greater, an orange warning is shown if the Leave Type has `allow_over_allocation`, and the operation continues; otherwise it is refused. Equality passes.

**Settings**

- Leave Type `allow_over_allocation`: turns the refusal into a warning.

**Refused when**

- Total above the calendar length and over-allocation not allowed: refused as over allocation.

**Edge cases**

- The check also runs on edits of a submitted allocation.

**Formula**

duration = `to_date` − `from_date` + 1

**Evidence** [leave_allocation.py L284–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L284-L303) `LeaveAllocation.validate_total_leaves_allocated`

**Tests cited** `TestLeaveAllocation.test_validation_for_over_allocation`, `TestLeaveAllocation.test_validation_for_over_allocation_post_submission`

---

<a id="h-leave-060"></a>

### H-LEAVE-060 · Cumulative allowance

`validation` · trigger `validate / on_update_after_submit` · applies to Leave Allocation · confidence high

When the Leave Type `max_leaves_allowed` is greater than zero, the system looks up the active leave periods of the employee company that intersect the allocation dates. The window is the last returned period that fully contains the allocation, or the allocation dates when none does. It sums `total_leaves_allocated` (carried days included) of the other submitted allocations of the employee and type whose start or end falls in the window or which enclose it, zero if none, and refuses when that sum plus this `new_leaves_allocated` (carried days of this record excluded) is strictly greater than the maximum.

**Conditions**

- Leave Type `max_leaves_allowed` is greater than 0.

**Settings**

- Leave Type `max_leaves_allowed`: zero or less disables the check.

**Refused when**

- Sum above the maximum: refused as over allocation, naming leave type and employee.
- The leave period lookup refuses a user who can read neither Leave Period nor Leave Application, or cannot select the company.

**Porting notes**

- Related rules are [H-LEAVE-268](/kb/rules/h-leave-3/#h-leave-268), [H-LEAVE-269](/kb/rules/h-leave-3/#h-leave-269).

**Formula**

tested days = sum of other totals + `new_leaves_allocated`

**Evidence** [leave_allocation.py L57–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L57-L78) `LeaveAllocation.validate_leave_allocation_days`; [leave_allocation.py L484–502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L484-L502) `get_leave_allocation_for_period`; [utils.py L329–353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L353) `get_leave_period`

**Tests cited** `TestLeaveAllocation.test_validation_for_over_allocation_based_on_leave_setup`, `TestLeaveAllocation.test_validation_for_over_allocation_based_on_leave_setup_post_submission`, `TestLeaveAllocation.test_max_leaves_allowed_for_allocation_spanning_two_leave_periods`, `TestLeavePolicyAssignment.test_max_leaves_allowed_ignores_previous_allocation_in_overlapping_leave_period`

---

<a id="h-leave-061"></a>

### H-LEAVE-061 · Preceding grant

`integration` · trigger `called-by:on_submit / get_carry_forwarded_leaves / set_carry_forwarded_leaves_in_previous_allocation` · applies to Leave Allocation · confidence high

The previous allocation of an employee and leave type, relative to a date, is the single submitted allocation whose `to_date` is strictly before that date, taking the latest `to_date`. It returns name, `from_date`, `to_date`, employee and leave type, or nothing. No adjacency is required: an allocation that ended long before the date still counts.

**Evidence** [leave_allocation.py L459–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L459-L481) `get_previous_allocation`

---

<a id="h-leave-062"></a>

### H-LEAVE-062 · Recover unused days

`calculation` · trigger `called-by:get_carry_forwarded_leaves` · applies to Leave Allocation · confidence high

Unused days of a previous period are the sum of `leaves` over all leave ledger rows of the employee and leave type whose `from_date` is on or after the period start and whose `to_date` is on or before the period end, restricted to rows that are either not expiry rows or are carry-forward rows. All transaction types (allocations, applications, adjustments, encashments) are included, no document status filter is applied, and a missing sum is zero.

**Edge cases**

- Rows that start before the period or end after it are not counted.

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

- Carry forward is requested.
- A previous allocation exists ([H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061)).

**Settings**

- Leave Type `is_carry_forward`: must be set to carry days.

**Refused when**

- Carry requested for a type that cannot be carried forward: refused, naming the type.

**Edge cases**

- Without a previous allocation the flag on the Leave Type is not checked.

**Evidence** [leave_allocation.py L540–542](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L540-L542) `validate_carry_forward`; [leave_allocation.py L505–510](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L505-L510) `get_carry_forwarded_leaves`

---

<a id="h-leave-064"></a>

### H-LEAVE-064 · Days carried into an allocation

`calculation` · trigger `called-by:calculate_total_leaves_allocated` · applies to Leave Allocation · confidence high

The carried quantity starts at zero. The previous allocation is looked up ([H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061)); only when `carry_forward` is set and one exists is the leave type eligibility checked ([H-LEAVE-063](/kb/rules/h-leave-1/#h-leave-063)) and the unused days of the previous period computed ([H-LEAVE-062](/kb/rules/h-leave-1/#h-leave-062)). When that figure is non-zero and the Leave Type `maximum_carry_forwarded_leaves` is non-zero and smaller than it, the figure is replaced by that maximum.

**Settings**

- Leave Type `maximum_carry_forwarded_leaves`: ceiling on carried days; zero or empty means no ceiling.

**Edge cases**

- A negative unused balance is carried as a negative number.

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

The carried days are rounded to the precision of `unused_leaves`; `total_leaves_allocated` is carried days plus `new_leaves_allocated`, rounded to its own precision. If the Leave Type `max_leaves_allowed` is non-zero and the total exceeds it, the total is set to the maximum and `unused_leaves` to the maximum minus `new_leaves_allocated`, without further rounding.

**Settings**

- Leave Type `max_leaves_allowed`: caps the total; zero or empty disables the cap.

**Edge cases**

- When `new_leaves_allocated` alone exceeds the maximum, `unused_leaves` becomes negative at this step; validation later refuses such a record ([H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060)).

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

After the total is computed and capped, a zero total is refused unless the Leave Type is flagged `is_earned_leave` or `is_compensatory`. A negative total is not refused here.

**Settings**

- Leave Type `is_earned_leave` or `is_compensatory`: permits a zero total.

**Refused when**

- Zero total for any other leave type: refused as the total being mandatory for that type.

**Evidence** [leave_allocation.py L256–263](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L256-L263) `LeaveAllocation.calculate_total_leaves_allocated`

---

<a id="h-leave-067"></a>

### H-LEAVE-067 · Recompute allocation by POST

`permission` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.set_total_leaves_allocated (client)` · applies to Leave Allocation · confidence high

The callable method, POST only, used by the form, requires create permission for an unsaved allocation or write permission for a saved one, and read permission on the employee. It then recomputes `unused_leaves` and `total_leaves_allocated` in memory ([H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064), [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065)) and returns the document; it saves nothing itself.

**Refused when**

- No create or write permission on the allocation: permission error.
- No read permission on the employee: permission error.
- A zero total for a type that is neither earned nor compensatory is refused here too ([H-LEAVE-066](/kb/rules/h-leave-1/#h-leave-066)).

**Porting notes**

- Related rules are [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065), [H-LEAVE-066](/kb/rules/h-leave-1/#h-leave-066).

**Evidence** [leave_allocation.py L239–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L239-L243) `LeaveAllocation.set_total_leaves_allocated`; [leave_allocation.py L245–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L245-L256) `LeaveAllocation.calculate_total_leaves_allocated`; [leave_allocation.js L223–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L223-L236) `<module>`

---

<a id="h-leave-068"></a>

### H-LEAVE-068 · Record carried days on the previous allocation

`state` · trigger `validate / on_cancel` · applies to Leave Allocation · confidence high

When `carry_forward` is set, both validation (every draft save and submission) and cancellation write `unused_leaves` of this allocation into `carry_forwarded_leaves_count` of the previous allocation ([H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061)) directly in the database, if one exists. On cancellation `unused_leaves` is first set to 0, so zero is written.

**Conditions**

- `carry_forward` is set.

**Edge cases**

- A draft already changes the previous allocation; nothing in these lines resets the counter when the draft is deleted or the flag is later cleared.
- The write replaces the value and does not add to it.

**Evidence** [leave_allocation.py L271–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L271-L282) `LeaveAllocation.set_carry_forwarded_leaves_in_previous_allocation`; [leave_allocation.py L47–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L47-L48) `LeaveAllocation.validate`; [leave_allocation.py L92–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L92-L93) `LeaveAllocation.on_cancel`; [leave_allocation.py L92–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L92-L93) `LeaveAllocation.on_cancel`

**Tests cited** `TestLeaveAllocation.test_carry_forward_calculation`

---

<a id="h-leave-069"></a>

### H-LEAVE-069 · Carry credit and immediate expiry offer

`posting` · trigger `on_submit / on_cancel` · applies to Leave Allocation · confidence high

When `unused_leaves` is non-zero, submission posts a carry-forward ledger row (`is_carry_forward` 1) of that quantity from `from_date`. Its expiry date is `from_date` plus `expire_carry_forwarded_leaves_after_days` minus 1 when the Leave Type sets that number, otherwise `to_date`; the row ends on the earlier of expiry date and `to_date`. If, on submission, the uncapped expiry date is before today, an orange message says the carried days have expired, will be processed by the scheduled job, and offers a button that runs expiry immediately ([H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082)). Cancellation passes the same data to ledger deletion. The immediate-expiry method behind that button runs only for a user with Leave Allocation submit permission.

**Conditions**

- `unused_leaves` is non-zero.

**Settings**

- Leave Type `expire_carry_forwarded_leaves_after_days`: lifetime of carried days; zero or empty means they last until the allocation end.

**Refused when**

- The immediate expiry is requested without submit permission: refused ([H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082)).

**Edge cases**

- A negative carried quantity also produces a row.

**Formula**

end = earlier of allocation end and computed expiry

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Unused signed days | Cancel the linked posting. |

**Evidence** [leave_allocation.py L305–319](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L305-L319) `LeaveAllocation.create_leave_ledger_entry`; [leave_allocation.py L545–557](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L545-L557) `show_expire_leave_dialog`; [leave_allocation.py L560–565](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L560-L565) `expire_carried_forward_allocation`

**Tests cited** `TestLeaveAllocation.test_carry_forward_leaves_expiry`, `TestLeaveAllocation.test_leave_addition_after_submit_with_carry_forward`

---

<a id="h-leave-070"></a>

### H-LEAVE-070 · Base allocation movement

`posting` · trigger `on_submit / on_cancel` · applies to Leave Allocation · confidence high

After any carry-forward row, submission posts a non-carry row of `new_leaves_allocated` over the whole allocation period, even when it is zero. Submission then looks up the previous allocation and, only when `carry_forward` is set and one exists, expires it ([H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050)): its remaining ledger balance is written off with an expiry row dated its `to_date` and it is marked `expired`. That step requires the user to hold write permission on the previous allocation. Cancellation runs ledger deletion ([H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047)) instead, which refuses when leave applications exist in the period ([H-LEAVE-044](/kb/rules/h-leave-1/#h-leave-044)).

**Edge cases**

- Cancellation does not reset `expired` on the previous allocation, although the expiry row created the same day may be removed by ledger deletion ([H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046)).

**Porting notes**

- Related rules are [H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061), [H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | New allocation days | Cancel the linked posting. |

**Evidence** [leave_allocation.py L321–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L321-L327) `LeaveAllocation.create_leave_ledger_entry`; [leave_allocation.py L80–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L80-L86) `LeaveAllocation.on_submit`; [leave_allocation.py L88–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L88-L89) `LeaveAllocation.on_cancel`; [leave_ledger_entry.py L210–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L210-L240) `expire_allocation`

**Tests cited** `TestLeaveAllocation.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveAllocation.test_leave_addition_after_submit_with_carry_forward`

---

<a id="h-leave-071"></a>

### H-LEAVE-071 · Release a policy assignment

`state` · trigger `on_cancel` · applies to Leave Allocation · confidence high

On cancellation, after the ledger deletion, an allocation linked to a Leave Policy Assignment lists the submitted allocations of that assignment and, when none is visible, sets `leaves_allocated` of the assignment to 0. The list is permission-filtered. After this, the carried-day counter of the previous allocation is reset ([H-LEAVE-068](/kb/rules/h-leave-1/#h-leave-068)) when `carry_forward` is set.

**Conditions**

- `leave_policy_assignment` is set.

**Evidence** [leave_allocation.py L88–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L88-L93) `LeaveAllocation.on_cancel`; [leave_allocation.py L169–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L169-L177) `LeaveAllocation.update_leave_policy_assignments_when_no_allocations_left`

**Tests cited** `TestLeavePolicyAssignment.test_allow_to_grant_all_leave_after_cancellation_of_every_leave_allocation`

---

<a id="h-leave-072"></a>

### H-LEAVE-072 · Protect scheduled grants

`validation` · trigger `on_update_after_submit` · applies to Leave Allocation · confidence high

When `new_leaves_allocated` of a submitted allocation is changed, the change is refused if the allocation has a `leave_policy_assignment` and its Leave Type is flagged `is_earned_leave`; the message says earned leave is allocated automatically by the scheduler and links the Leave Policy. An earned-leave allocation without a policy assignment can still be edited.

**Conditions**

- The allocation is submitted and `new_leaves_allocated` has changed.

**Settings**

- Leave Type `is_earned_leave`.

**Refused when**

- Editing a policy-assigned earned-leave allocation: refused as not allowed.

**Evidence** [leave_allocation.py L137–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L137-L148) `LeaveAllocation.validate_earned_leave_update`; [leave_allocation.py L96–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L96-L99) `LeaveAllocation.on_update_after_submit`; [leave_allocation.py L96–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L96-L99) `LeaveAllocation.on_update_after_submit`

**Tests cited** `TestLeaveAllocation.test_earned_leave_update_after_submission`

---

<a id="h-leave-073"></a>

### H-LEAVE-073 · Edited allocation may not fall below approved leave

`validation` · trigger `on_update_after_submit` · applies to Leave Allocation · confidence high

When `new_leaves_allocated` of a submitted allocation changes, approved leave days of the employee and type within the allocation period ([H-LEAVE-150](/kb/rules/h-leave-2/#h-leave-150)) are compared, as numbers, with `total_leaves_allocated` as it stands on the document being saved, before the server recalculates it. If approved days are greater, a note is shown when the Leave Type has `allow_negative`, otherwise the edit is refused. Because the desk form already sets the total to carried plus new days when new days are edited, the figure compared is normally the new total when the edit comes from the form, but may be the old total for a caller that changes only `new_leaves_allocated`.

**Conditions**

- The allocation is submitted and `new_leaves_allocated` has changed.

**Settings**

- Leave Type `allow_negative`: warn instead of refuse.

**Refused when**

- Approved days above the allocated total and negative balance not allowed: refused, stating both numbers.

**Edge cases**

- No rounding is applied before the comparison.

**Porting notes**

- Related rules are [H-LEAVE-150](/kb/rules/h-leave-2/#h-leave-150).

**Evidence** [leave_allocation.py L150–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L150-L167) `LeaveAllocation.validate_against_leave_applications`; [leave_allocation.py L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L96-L102) `LeaveAllocation.on_update_after_submit`; [leave_allocation.js L150–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L150-L155) `<module>`

**Tests cited** `TestLeaveAllocation.test_validation_against_leave_application_after_submit`

---

<a id="h-leave-074"></a>

### H-LEAVE-074 · Post the difference for an edited allocation

`posting` · trigger `on_update_after_submit` · applies to Leave Allocation · confidence high

When `new_leaves_allocated` of a submitted allocation changes and the checks of [H-LEAVE-072](/kb/rules/h-leave-1/#h-leave-072) and [H-LEAVE-073](/kb/rules/h-leave-1/#h-leave-073) pass, `total_leaves_allocated` is set to `unused_leaves` plus `new_leaves_allocated` (no rounding, no maximum cap), and the checks of [H-LEAVE-058](/kb/rules/h-leave-1/#h-leave-058) to [H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060) run again. A non-carry ledger row over the whole allocation period is then submitted for `new_leaves_allocated` minus the sum of this allocation ledger rows that are non-carry, submitted and match its name, employee, company and type, rounded to the precision of `new_leaves_allocated`. The row is posted even when the difference is zero, and the document is written again.

**Conditions**

- The allocation is submitted and `new_leaves_allocated` has changed.

**Edge cases**

- Expiry rows of the allocation are non-carry rows and are included in the sum, so editing an already expired allocation adds the expired days back.
- When the query returns its single row with no matching entries the sum is null and the subtraction would fail; zero is used only when the query returns no row at all.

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

### H-LEAVE-076 · Manual allocation limits

`calculation` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.allocate_leaves_manually` · applies to Leave Allocation · confidence high

For a manual allocation the candidate total is `total_leaves_allocated` plus the requested days, lowered to the Leave Type `max_leaves_allowed` when that is greater than 0 and exceeded. Separately, the non-carry days already in the ledger for this allocation plus the requested days are rounded to the precision of `total_leaves_allocated`, and the `annual_allocation` of the Leave Policy Detail for this policy and type is read and rounded the same way (0 when there is no such row).

**Settings**

- Leave Type `max_leaves_allowed`: caps the new total.
- Leave Policy Detail `annual_allocation`: limits manual plus earlier non-carry days.

**Porting notes**

- Related rules are [H-LEAVE-074](/kb/rules/h-leave-1/#h-leave-074), [H-LEAVE-383](/kb/rules/h-leave-4/#h-leave-383).

**Formula**

candidate = min(total + requested, maximum) when maximum &gt; 0; tested = round(ledger non-carry + requested); accepted only if candidate differs from total and tested &lt;= annual allocation

**Evidence** [leave_allocation.py L339–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L339-L359) `LeaveAllocation.allocate_leaves_manually`; [leave_allocation.py L120–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L120-L135) `LeaveAllocation.get_existing_leave_count`

**Tests cited** `TestLeaveAllocation.test_allocate_leaves_manually`

---

<a id="h-leave-077"></a>

### H-LEAVE-077 · Manual credit

`posting` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.allocate_leaves_manually` · applies to Leave Allocation · confidence high

The manual allocation is applied only when the candidate total differs from the stored `total_leaves_allocated` and the tested non-carry days do not exceed the annual allocation ([H-LEAVE-076](/kb/rules/h-leave-1/#h-leave-076)). The system then writes only the new total (without changing the modification time), posts a non-carry ledger row of the requested days from the effective date to the allocation `to_date`, where the effective date is the supplied `from_date`, else the framework `current_date` override, else today, adds an information comment with quantity, user and date, and shows a success message. Otherwise it is refused.

**Refused when**

- A supplied effective date outside the allocation period is refused first, naming the period ([H-LEAVE-075](/kb/rules/h-leave-1/#h-leave-075)).
- Total unchanged (for example already at the maximum, or zero days requested) or annual allocation exceeded: refused, stating the annual allocation and linking the policy.

**Edge cases**

- The ledger receives the requested quantity even when the stored total was capped at the maximum.
- `new_leaves_allocated` is not persisted, so the stored new days stay unchanged while the total grows.
- A negative request passes the tests and reduces the total.
- No check of document status is made, and the default date is not checked against the allocation period.

**Porting notes**

- Related rules are [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Requested days before cap | Cancel the linked posting. |

**Evidence** [leave_allocation.py L356–382](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L356-L382) `LeaveAllocation.allocate_leaves_manually`; [utils.py L634–639](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L634-L639) `create_additional_leave_ledger_entry`; [leave_allocation.py L329–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L329-L337) `LeaveAllocation.allocate_leaves_manually`; [leave_allocation.py L361–364](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L361-L364) `LeaveAllocation.allocate_leaves_manually`

**Tests cited** `TestLeaveAllocation.test_allocate_leaves_manually`

---

<a id="h-leave-078"></a>

### H-LEAVE-078 · Preview earned instalment

`calculation` · trigger `api:hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.get_monthly_earned_leave` · applies to Leave Allocation · confidence high

The callable method returns one earned-leave instalment for the allocation without writing anything: it reads the employee `date_of_joining`, the `annual_allocation` of the Leave Policy Detail for the policy and leave type, and `earned_leave_frequency` and `rounding` of the Leave Type, and passes them to the shared calculation ([H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197)) with its default proration on and no period dates.

**Settings**

- Leave Type `earned_leave_frequency` and `rounding`.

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

The retry method (POST, after the permission check of [H-LEAVE-080](/kb/rules/h-leave-1/#h-leave-080)) reads the Leave Type and the policy `annual_allocation`, turns the `allocation_date` values of the rows passed by the caller into a set of dates, reloads the allocation, and for every `earned_leave_schedule` row that is both `failed` and `attempted` and whose date is in the set, runs the earned-leave update with the row `number_of_leaves` and date, marked as allocated manually ([H-LEAVE-205](/kb/rules/h-leave-2/#h-leave-205) to [H-LEAVE-208](/kb/rules/h-leave-2/#h-leave-208)). It reloads again at the end.

**Conditions**

- Caller has Leave Allocation write permission.

**Refused when**

- The session user lacks Leave Allocation write permission: permission error before anything is read ([H-LEAVE-080](/kb/rules/h-leave-1/#h-leave-080)).

**Edge cases**

- Rows not failed and attempted, or whose date was not passed, are skipped, so a repeated call does not credit twice.
- The loop has no error handling of its own: a quota refusal propagates to the caller.

**Porting notes**

- Related rules are [H-LEAVE-205](/kb/rules/h-leave-2/#h-leave-205), [H-LEAVE-206](/kb/rules/h-leave-2/#h-leave-206), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207), [H-LEAVE-208](/kb/rules/h-leave-2/#h-leave-208).

**Evidence** [leave_allocation.py L435–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L435-L456) `LeaveAllocation.retry_failed_allocations`; [leave_allocation.py L430–434](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L430-L434) `LeaveAllocation.retry_failed_allocations`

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

When a Leave Allocation form is set up, the browser fetches `employee_name` from the chosen employee, searches employees through the employee query, offers only leave types with `is_lwp` 0, fills an empty `from_date` with today and keeps Leave Ledger Entry out of cancel-all. Refresh offers ledger and leave balance navigation ([H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390)). The list view script shows a gray Expired indicator, filtering on `expired` 1, for a row whose `status` is Expired.

**Conditions**

- The start date default applies only when `from_date` is empty.

**Open questions**

- The Leave Allocation definition has no `status` field, so it could not be established that the Expired list indicator ever appears.

**Evidence** [leave_allocation.js L5–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L5-L34) `<module>`; [leave_allocation_list.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation_list.js#L1-L11) `<module>`; [leave_allocation.json L9–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L9-L38) `<module>`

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

Validation of a Leave Application runs in this order and stops at the first refusal: inactive employee ([H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275)), employee name default, dates ([H-LEAVE-088](/kb/rules/h-leave-1/#h-leave-088) to [H-LEAVE-094](/kb/rules/h-leave-1/#h-leave-094)), balance ([H-LEAVE-096](/kb/rules/h-leave-1/#h-leave-096) to [H-LEAVE-100](/kb/rules/h-leave-1/#h-leave-100)), overlap ([H-LEAVE-101](/kb/rules/h-leave-1/#h-leave-101)), consecutive days ([H-LEAVE-104](/kb/rules/h-leave-1/#h-leave-104)), block date warning and block enforcement, processed salary ([H-LEAVE-107](/kb/rules/h-leave-1/#h-leave-107)), attendance ([H-LEAVE-108](/kb/rules/h-leave-1/#h-leave-108)), half day date normalisation ([H-LEAVE-109](/kb/rules/h-leave-1/#h-leave-109)), optional holidays only for a type flagged `is_optional_leave` ([H-LEAVE-110](/kb/rules/h-leave-1/#h-leave-110), [H-LEAVE-111](/kb/rules/h-leave-1/#h-leave-111)), waiting period, self approval ([H-LEAVE-112](/kb/rules/h-leave-1/#h-leave-112)), mandatory approver ([H-LEAVE-113](/kb/rules/h-leave-1/#h-leave-113)) and approver name ([H-LEAVE-114](/kb/rules/h-leave-1/#h-leave-114)). It runs on draft save and again on submission.

**Settings**

- Only for optional Leave Type check optional holidays.

**Edge cases**

- The half day date is normalised after the balance and overlap checks, so those checks see the value as entered.

**Porting notes**

- Related rules are [H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275), [H-LEAVE-254](/kb/rules/h-leave-3/#h-leave-254).

**Evidence** [leave_application.py L77–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L77-L94) `LeaveApplication.validate`; [document.py L1752–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1757) `Document.run_before_save_methods`

---

<a id="h-leave-088"></a>

### H-LEAVE-088 · Backdated creation

`permission` · trigger `validate` · applies to Leave Application · confidence high

When HR Settings `restrict_backdated_leave_application` is enabled (off by default) and `from_date` is before today, the system reads `role_allowed_to_create_backdated_leave_application` and the roles of the session user. If no role is configured, the application is refused and the user is asked to set it; if a role is configured that the user lacks, it is refused naming the role. This runs on every validation, including approval and submission by the approver.

**Conditions**

- HR Settings `restrict_backdated_leave_application` is enabled.
- `from_date` is set and before today.

**Steps**

1. Only when HR Settings `restrict_backdated_leave_application` is enabled (default off) and a start is present before today, read `role_allowed_to_create_backdated_leave_application` and session User role rows.
2. If missing, refuse and direct configuration of the exception role.
3. If the role is absent from the user, refuse and identify the required role.

**Settings**

- HR Settings `restrict_backdated_leave_application` (default off).
- HR Settings `role_allowed_to_create_backdated_leave_application`: the only role exempt.

**Refused when**

- Restriction on and no exempt role configured: refused.
- Restriction on and the session user lacks the exempt role: refused.

**Evidence** [leave_application.py L170–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L170-L191) `LeaveApplication.validate_dates`; [hr_settings.json L110–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L110-L116) `<module>`; [hr_settings.json L220–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L220-L225) `<module>`; [document.py L1752–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1757) `Document.run_before_save_methods`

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

When `half_day` and `half_day_date` are both set, validation refuses a half day date before `from_date` or after `to_date`. After that, and only for leave types that are not without pay, it checks allocation coverage ([H-LEAVE-093](/kb/rules/h-leave-1/#h-leave-093)) and later carry-forward allocations ([H-LEAVE-094](/kb/rules/h-leave-1/#h-leave-094)).

**Refused when**

- Half day date outside the leave dates: refused.

**Edge cases**

- A half day without a date is not refused here.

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

For each of `from_date` and `to_date` separately, the system takes the first submitted allocation of the employee and leave type that contains the date (inclusive, no explicit order), returning its name and dates, or nothing. A split is considered needed when exactly one of the two exists, or both exist with different names; when neither exists no split is needed.

**Edge cases**

- Two allocations between the endpoints are not detected if both endpoints resolve to the same record.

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

`validation` · trigger `validate (paid types) / on_submit (all types)` · applies to Leave Application · confidence high

A Leave Application is refused when a submitted allocation of the employee and leave type with `carry_forward` set starts strictly after the application `to_date`, because the balance has already been carried past it; the message names that start date and allocation. The check runs in validation for types that are not without pay and again at submission for every type. The cancellation handler does not call it, although the message text also mentions cancellation.

**Refused when**

- A later carry-forward allocation exists: refused.

**Evidence** [leave_application.py L247–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L247-L266) `LeaveApplication.validate_back_dated_application`; [leave_application.py L206–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L206-L208) `LeaveApplication.validate_dates`; [leave_application.py L110–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L110-L111) `LeaveApplication.on_submit`; [leave_application.py L139–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L139-L146) `LeaveApplication.on_cancel`

---

<a id="h-leave-095"></a>

### H-LEAVE-095 · Service waiting period

`validation` · trigger `validate` · applies to Leave Application · confidence high

When the Leave Type `applicable_after` is greater than 0, the calendar days from the employee `date_of_joining` to `from_date` are computed; when that number is zero or more and strictly less than `applicable_after`, the application is refused. A start before the joining date is not refused by this check.

**Conditions**

- `leave_type` is set.
- Leave Type `applicable_after` &gt; 0.

**Settings**

- Leave Type `applicable_after`: minimum calendar days of service.

**Refused when**

- Too little service: refused, naming the type and required days.

**Formula**

service = `from_date` − `date_of_joining`

**Evidence** [leave_application.py L156–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L156-L168) `LeaveApplication.validate_applicable_after`

**Tests cited** `TestLeaveApplication.test_applicable_after`

---

<a id="h-leave-096"></a>

### H-LEAVE-096 · Chargeable day requirement

`validation` · trigger `validate` · applies to Leave Application · confidence high

When both dates are present, validation overwrites `total_leave_days` with the day count of [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097) for the employee, type, dates, `half_day` and `half_day_date`, passing the application name (nothing for an unsaved one) for the access check. A result of zero or less is refused, telling the user the days are holidays.

**Conditions**

- `from_date` and `to_date` are set.

**Refused when**

- Count zero or negative: refused as applying only for holidays.
- The day count refuses a user without leave access to the employee ([H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097)).

**Edge cases**

- This applies to unpaid types and to rejected applications as well.

**Porting notes**

- Related rules are [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097).

**Evidence** [leave_application.py L418–438](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L418-L438) `LeaveApplication.validate_balance_leaves`; [leave_application.py L989–1005](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L989-L1005) `get_number_of_leave_days`

**Tests cited** `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-097"></a>

### H-LEAVE-097 · Day count

`calculation` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_number_of_leave_days` · applies to Leave Application · confidence high

The day count first checks leave access ([H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115)). With integer `half_day` equal to 1 it is 0.5 when `from_date` equals `to_date` (whatever `half_day_date` says); otherwise, when `half_day_date` lies within the range inclusively, the difference in days plus 0.5; otherwise, and without `half_day`, the difference plus 1. When the Leave Type does not have `include_holiday`, the number of employee holiday dates in the range is subtracted. The result is neither floored nor rounded, and the `holiday_list` argument is ignored.

**Settings**

- Leave Type `include_holiday`: when set, holidays count as leave days.

**Refused when**

- The caller has no leave access to the employee ([H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115)).

**Edge cases**

- A full holiday is subtracted even if it is the half day, so the result can be -0.5.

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

The holiday count checks leave access and returns how many holiday dates the employee has between the two dates, following holiday list assignment changes inside the range, weekly offs included.

**Refused when**

- No holiday list can be resolved for the employee: the lookup refuses, because exceptions are requested by default ([H-LEAVE-241](/kb/rules/h-leave-3/#h-leave-241)).

**Porting notes**

- Related rules are [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115), [H-LEAVE-251](/kb/rules/h-leave-3/#h-leave-251).

**Formula**

holidays = number of returned dates

**Evidence** [leave_application.py L1384–1393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1384-L1393) `get_holidays`; [holiday_list.py L39–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L39-L57) `get_holiday_dates_between_range`

**Tests cited** `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-099"></a>

### H-LEAVE-099 · Consumption threshold

`validation` · trigger `validate` · applies to Leave Application · confidence high

For a leave type that is not without pay, validation reads the balance in consumption mode for `from_date` with `to_date`, counting usage over the whole allocation period, and rounds `leave_balance_for_consumption` to the System Settings `float_precision` (2 when unset or zero). When the status is not Rejected and that figure is zero, or strictly less than the unrounded `total_leave_days`, the shortage response ([H-LEAVE-100](/kb/rules/h-leave-1/#h-leave-100)) runs. When editing a saved application its name is passed to the balance lookup.

**Conditions**

- Both dates are set.
- The leave type is not without pay.

**Settings**

- System Settings `float_precision` (default 2 here).

**Edge cases**

- Open and Approved applications are both tested; only Rejected skips the response.

**Porting notes**

- Related rules are [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141), [H-LEAVE-100](/kb/rules/h-leave-1/#h-leave-100).

**Evidence** [leave_application.py L418–422](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L418-L422) `LeaveApplication.validate_balance_leaves`; [leave_application.py L440–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L440-L456) `LeaveApplication.validate_balance_leaves`

**Tests cited** `TestLeaveApplication.test_insufficient_leave_balance_validation`, `TestLeaveApplication.test_leave_balance_near_allocaton_expiry`

---

<a id="h-leave-100"></a>

### H-LEAVE-100 · Shortage response

`validation` · trigger `validate` · applies to Leave Application · confidence high

The shortage response looks up the allocations of both endpoint dates and reads the Leave Type `allow_negative`. When negative balances are allowed it only warns in orange: if the rounded consumption balance differs from the `leave_balance` value held on the application, the warning says the application spans allocations and the shortfall will be compensated in the next one, otherwise it states an insufficient balance. When not allowed, the application is refused for insufficient balance.

**Conditions**

- Called only as described in [H-LEAVE-099](/kb/rules/h-leave-1/#h-leave-099).

**Settings**

- Leave Type `allow_negative`: warn instead of refuse.

**Refused when**

- Insufficient balance for a type that does not allow negative balance: refused, naming the type.

**Edge cases**

- The `leave_balance` compared is not recomputed by this method; it is whatever the client put on the record.

**Evidence** [leave_application.py L458–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L458-L481) `LeaveApplication.show_insufficient_balance_message`; [leave_application.py L418–422](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L418-L422) `LeaveApplication.validate_balance_leaves`; [leave_application.py L440–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L440-L456) `LeaveApplication.validate_balance_leaves`

**Tests cited** `TestLeaveApplication.test_insufficient_leave_balance_validation`, `TestLeaveApplication.test_separate_leave_ledger_entry_for_boundary_applications`

---

<a id="h-leave-101"></a>

### H-LEAVE-101 · Find conflicts

`validation` · trigger `validate` · applies to Leave Application · confidence high

Validation gives an unnamed application a placeholder name, then selects every other Leave Application of the employee, of any leave type, with document status below 2, status Open or Approved, `to_date` on or after this `from_date` and `from_date` on or before this `to_date`. Each match is tested against the half-day exception ([H-LEAVE-102](/kb/rules/h-leave-1/#h-leave-102)). The test runs whatever the status of the application being validated, including Rejected.

**Evidence** [leave_application.py L483–509](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L483-L509) `LeaveApplication.validate_leave_overlap`

**Tests cited** `TestLeaveApplication.test_overlap`

---

<a id="h-leave-102"></a>

### H-LEAVE-102 · Half-day exception to leave overlap

`validation` · trigger `validate` · applies to Leave Application · confidence high

An overlapping application is tolerated only when both have `half_day` equal to 1, their `half_day_date` values parse to the same day, and either this `total_leave_days` equals 0.5, or this `from_date` equals the other `to_date`, or this `to_date` equals the other `from_date`. In that case the other Open or Approved half-day applications of the employee on this `half_day_date` (status below 2, excluding this one) are counted at 0.5 each, and the application is refused if that sum is 1 or more. Otherwise any overlap is refused.

**Refused when**

- Overlap outside the exception, or two other half days already on the date: refused with employee, type, dates and a link to the other application.

**Edge cases**

- The date parser returns today for an empty value, so two empty half day dates compare as equal, and an empty date compares equal to today.

**Formula**

existing days = count × 0.5

**Evidence** [leave_application.py L511–526](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L511-L526) `LeaveApplication.validate_leave_overlap`; [leave_application.py L528–533](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L528-L533) `LeaveApplication.throw_overlap_error`; [leave_application.py L535–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L535-L550) `LeaveApplication.get_total_leaves_on_half_day`; [data.py L119–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L128) `getdate`

**Tests cited** `TestLeaveApplication.test_overlap_with_half_day_1`, `TestLeaveApplication.test_overlap_with_half_day_2`, `TestLeaveApplication.test_overlap_with_half_day_3`, `TestLeaveApplication.test_overlap_with_half_day_on_today`

---

<a id="h-leave-103"></a>

### H-LEAVE-103 · Consecutive span

`calculation` · trigger `called-by:validate_max_days` · applies to Leave Application · confidence high

The consecutive span starts at the application dates. Backwards, an application of the same employee and leave type with status Open or Approved, not cancelled, ending exactly the day before is looked for; if found its start becomes the new start and the search repeats. Forwards the same is done for applications starting exactly the next day. The day count of [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097) is then taken over the whole span, without half-day arguments, and returned with the names of the neighbours found.

**Edge cases**

- Adjacency is by calendar day: a holiday or weekend gap between two applications breaks the chain.
- Half days in the chain are counted as whole days.
- Only one neighbour per step is followed, with no explicit ordering.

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

When the Leave Type `max_continuous_days_allowed` is non-zero, the application is refused if the consecutive span count ([H-LEAVE-103](/kb/rules/h-leave-1/#h-leave-103)) is strictly greater than its integer value. The message links the leave type and, if any, the neighbouring applications.

**Conditions**

- Leave Type `max_continuous_days_allowed` is non-zero.

**Settings**

- Leave Type `max_continuous_days_allowed`.

**Refused when**

- Span longer than the limit: refused.

**Porting notes**

- Related rules are [H-LEAVE-103](/kb/rules/h-leave-1/#h-leave-103).

**Evidence** [leave_application.py L552–570](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L552-L570) `LeaveApplication.validate_max_days`

**Tests cited** `TestLeaveApplication.test_max_continuous_leaves`, `TestLeaveApplication.test_max_consecutive_leaves_across_leave_applications`

---

<a id="h-leave-105"></a>

### H-LEAVE-105 · Block advisories

`validation` · trigger `validate` · applies to Leave Application · confidence high

During validation the system asks for the block dates between `from_date` and `to_date` for the employee, company and leave type from all applicable block lists, without exempting privileged users ([H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028), [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029)). If there are any, it shows a warning followed by each date and reason. This warning does not stop the save, whatever the status.

**Porting notes**

- Related rules are [H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028), [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029).

**Evidence** [leave_application.py L395–408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L395-L408) `LeaveApplication.show_block_day_warning`

**Tests cited** `TestLeaveApplication.test_block_list`

---

<a id="h-leave-106"></a>

### H-LEAVE-106 · Block enforcement

`validation` · trigger `validate` · applies to Leave Application · confidence high

Validation then asks for the block dates of the same range, employee, company and leave type with the normal user exemptions applied. When any remain and the application status is Approved, it is refused; Open and Rejected applications pass.

**Conditions**

- Status is Approved.

**Refused when**

- Approving or submitting as approved over block dates without exemption: refused as not authorised.

**Porting notes**

- Related rules are [H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028), [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029).

**Evidence** [leave_application.py L410–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L410-L416) `LeaveApplication.validate_block_days`

**Tests cited** `TestLeaveApplication.test_block_list`

---

<a id="h-leave-107"></a>

### H-LEAVE-107 · Unpaid payroll lock

`validation` · trigger `validate` · applies to Leave Application · confidence high

For a leave type without pay, validation looks for a submitted Salary Slip of the employee whose pay period contains the application `to_date` or `from_date` (inclusive), taking the most recently created one. If found, the application is refused and the message states that pay period. A pay period lying strictly inside the leave dates is not detected.

**Conditions**

- Leave Type `is_lwp` is set.

**Settings**

- Leave Type `is_lwp`.

**Refused when**

- Salary already processed for a period covering either end date: refused.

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

`integration` · trigger `api:get_leave_approver; called-by:validate_leave_access / get_leave_details / get_leave_approver_and_mandatory` · applies to Leave Application · confidence high

The leave approver of an employee is the `leave_approver` on the Employee record; when that is empty and the employee has a department, it is the `approver` of the first row (`idx` 1) of the department `leave_approvers` table. The callable form checks leave access first ([H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115)).

**Edge cases**

- The result can be empty when neither source names an approver.

**Porting notes**

- Related rules are [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115).

**Evidence** [leave_application.py L1568–1570](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1568-L1570) `get_leave_approver`; [leave_application.py L1573–1583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1573-L1583) `get_employee_leave_approver`; [leave_application.py L1050–1050](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1050-L1050) `get_leave_details`; [leave_application.py L1597–1597](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1597-L1597) `get_leave_approver_and_mandatory`; [leave_application.py L1603–1603](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1603-L1603) `validate_leave_access`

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

After a Leave Application is inserted, a PWA Notification (mobile app notice) is created from the employee user to the `leave_approver`, saying that the employee raised an application for approval and linking it. Nothing is created when there is no approver or when the approver is the employee user. It is inserted with permission checks bypassed, regardless of the email notification setting.

**Edge cases**

- Skip if recipient is missing or equals sender.
- Otherwise insert a linked PWA Notification ignoring permissions identifying employee and request.

**Evidence** [leave_application.py L74–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L74-L75) `LeaveApplication.after_insert`; [pwa_notifications.py L33–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L33-L50) `PWANotificationsMixin.notify_approver`; [pwa_notifications.py L60–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L60-L70) `<module>`

---

<a id="h-leave-120"></a>

### H-LEAVE-120 · Application update sequence

`automation` · trigger `on_update` · applies to Leave Application · confidence high

On every save of a draft with status Open, the approver is emailed when HR Settings `send_leave_notification` is enabled ([H-LEAVE-128](/kb/rules/h-leave-2/#h-leave-128)). Then, for every status, the document is shared with the approver ([H-LEAVE-273](/kb/rules/h-leave-3/#h-leave-273)), the mobile lists are refreshed ([H-LEAVE-126](/kb/rules/h-leave-2/#h-leave-126)) and the decision notice is evaluated ([H-LEAVE-121](/kb/rules/h-leave-2/#h-leave-121)). The framework also runs this handler during submission, before the submit handler.

**Settings**

- HR Settings `send_leave_notification` (on by default).

**Porting notes**

- Related rules are [H-LEAVE-128](/kb/rules/h-leave-2/#h-leave-128), [H-LEAVE-273](/kb/rules/h-leave-3/#h-leave-273), [H-LEAVE-126](/kb/rules/h-leave-2/#h-leave-126), [H-LEAVE-121](/kb/rules/h-leave-2/#h-leave-121).

**Evidence** [leave_application.py L96–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L96-L104) `LeaveApplication.on_update`; [hr_settings.json L117–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L117-L123) `<module>`; [document.py L1795–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1799) `Document.run_post_save_methods`

---
