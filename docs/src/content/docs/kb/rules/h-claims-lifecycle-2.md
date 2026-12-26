---
title: "H-CLAIMS-LIFECYCLE: rules 121 to 240"
description: "Rule catalogue for Expense claims, advances, full and final settlement and employee lifecycle, part 2 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 6 for [Expense claims, advances, full and final settlement and employee lifecycle](/kb/hr/h-claims-lifecycle/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-claims-lifecycle-121"></a>

### H-CLAIMS-LIFECYCLE-121 · Draft revised assignment

`defaulting` · trigger `api:hrms.hr.doctype.employee_promotion.employee_promotion.make_salary_structure_assignment` · applies to Employee Promotion · confidence high

Require assignment creation and promotion read rights then check eligibility. Return an unsaved assignment linked to promotion and employee with employee name, department, designation and grade from the master. Set proposed structure, company, cached structure currency, promotion start and revised base. Carry payable account, tax slab and variable amount from current assignment if linked, otherwise leave empty.

**Conditions**

- Carry payable account, tax slab and variable amount from current assignment if linked, otherwise leave empty.

**Steps**

1. Require assignment creation and promotion read rights then check eligibility.
2. Return an unsaved assignment linked to promotion and employee with employee name, department, designation and grade from the master.
3. Set proposed structure, company, cached structure currency, promotion start and revised base.
4. Carry payable account, tax slab and variable amount from current assignment if linked, otherwise leave empty.

**Refused when**

- Deny missing assignment creation rights.
- Deny unreadable promotion.

**Edge cases**

- Carry payable account, tax slab and variable amount from current assignment if linked, otherwise leave empty.

**Evidence** [employee_promotion.py L196–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L196-L233) `make_salary_structure_assignment`

**Tests cited** `TestEmployeePromotion.test_button_opens_unsaved_assignment_and_cancel_cancels_it`, `TestEmployeePromotion.test_button_needs_permission_to_create_assignment`

---

<a id="h-claims-lifecycle-122"></a>

### H-CLAIMS-LIFECYCLE-122 · Reverse promotion and assignments

`state` · trigger `on_cancel` · applies to Employee Promotion · confidence high

Reverse employee history without passing a date, restoring current cost only if revised cost was truthy. Save employee then cancel every linked submitted assignment and delete each linked draft. Already cancelled assignments are excluded.

**Conditions**

- Reverse employee history without passing a date, restoring current cost only if revised cost was truthy.

**Steps**

1. Reverse employee history without passing a date, restoring current cost only if revised cost was truthy.
2. Save employee then cancel every linked submitted assignment and delete each linked draft.
3. Already cancelled assignments are excluded.

**Evidence** [employee_promotion.py L178–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L178-L186) `EmployeePromotion.on_cancel`; [employee_promotion.py L188–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L188-L193) `EmployeePromotion.cancel_salary_structure_assignments`; [salary_structure_assignment.py L574–587](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L574-L587) `get_promotion_assignments`

**Tests cited** `TestEmployeePromotion.test_button_opens_unsaved_assignment_and_cancel_cancels_it`, `TestEmployeePromotion.test_cancel_deletes_draft_assignment`

---

<a id="h-claims-lifecycle-123"></a>

### H-CLAIMS-LIFECYCLE-123 · Write employee history

`state` · trigger `called-by:update_employee_work_history` · applies to Employee Promotion, Employee Transfer · confidence high

With no detail return unchanged. Otherwise on application seed empty history with branch, designation and department from joining date. Skip unknown fields and set recognized fields to new values on application or current values on reversal. False values become null, dates and datetimes are parsed, Currency and Float use numeric coercion after swapping separators for dot grouping with decimal comma, others pass through. On application append just the changed branch, designation and department raw values with effective date if any. End each preceding open row one day before a dated successor and on reversal clear the last end date.

**Conditions**

- Otherwise on application seed empty history with branch, designation and department from joining date.
- Skip unknown fields and set recognized fields to new values on application or current values on reversal.
- False values become null, dates and datetimes are parsed, Currency and Float use numeric coercion after swapping separators for dot grouping with decimal comma, others pass through.
- On application append just the changed branch, designation and department raw values with effective date if any.
- End each preceding open row one day before a dated successor and on reversal clear the last end date.

**Steps**

1. With no detail return unchanged.
2. Otherwise on application seed empty history with branch, designation and department from joining date.
3. Skip unknown fields and set recognized fields to new values on application or current values on reversal.
4. False values become null, dates and datetimes are parsed, Currency and Float use numeric coercion after swapping separators for dot grouping with decimal comma, others pass through.
5. On application append just the changed branch, designation and department raw values with effective date if any.
6. End each preceding open row one day before a dated successor and on reversal clear the last end date.

**Settings**

- Database `number_format` controls separator interpretation with comma grouping and decimal point fallback.

**Edge cases**

- With no detail return unchanged.
- Otherwise on application seed empty history with branch, designation and department from joining date.
- Skip unknown fields and set recognized fields to new values on application or current values on reversal.

**Evidence** [employee_promotion.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L145-L152) `EmployeePromotion.on_submit`; [employee_promotion.py L178–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L178-L186) `EmployeePromotion.on_cancel`; [employee_transfer.py L21–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L21-L30) `EmployeeTransfer.on_submit`; [employee_transfer.py L43–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L43-L48) `EmployeeTransfer.on_submit`; [employee_transfer.py L62–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L62-L68) `EmployeeTransfer.on_cancel`; [utils.py L60–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L60-L97) `update_employee_work_history`; [utils.py L100–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L100-L125) `get_formatted_value`; [utils.py L148–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L148-L161) `update_to_date_in_work_history`

**Tests cited** `TestEmployeePromotion.test_employee_history`, `TestEmployeeTransfer.test_employee_history`, `TestEmployeeTransfer.test_data_formatting_in_history`

---

<a id="h-claims-lifecycle-124"></a>

### H-CLAIMS-LIFECYCLE-124 · Delete matching history

`state` · trigger `on_cancel` · applies to Employee Promotion, Employee Transfer · confidence high

On reversal with details, accumulate filters for Department, Designation and Branch property labels whose new value matches any corresponding history row. Include supplied date only if it matches a start date. If any filters exist delete matching internal history and save the employee before fixing end dates.

**Conditions**

- Include supplied date only if it matches a start date.
- If any filters exist delete matching internal history and save the employee before fixing end dates.

**Steps**

1. On reversal with details, accumulate filters for Department, Designation and Branch property labels whose new value matches any corresponding history row.
2. Include supplied date only if it matches a start date.
3. If any filters exist delete matching internal history and save the employee before fixing end dates.

**Porting notes**

- The database deletion lacks a parent filter and can match other employees. Promotion supplies no date.

**Evidence** [employee_promotion.py L178–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L178-L185) `EmployeePromotion.on_cancel`; [employee_transfer.py L62–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L62-L68) `EmployeeTransfer.on_cancel`; [utils.py L92–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L92-L97) `update_employee_work_history`; [utils.py L128–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L128-L146) `delete_employee_work_history`

**Tests cited** `TestEmployeeTransfer.test_employee_history`

---

<a id="h-claims-lifecycle-125"></a>

### H-CLAIMS-LIFECYCLE-125 · Choose employee properties

`defaulting` · trigger `client` · applies to Employee Promotion, Employee Transfer · confidence high

Offer Active employees. Clear rows on employee change or new local load without amendment. Hide normal addition and require employee selection for custom addition. Exclude hidden and read-only fields, HTML, layout breaks, buttons, read-only types, tables, naming series, employee identifier and names, marital status, cost, status, image, gender, birth and joining dates and tree boundaries and old parent. For promotion further limit to grade, designation, department, branch, supervisor, employment type, payroll cost center, leave, expense and shift request approvers and notice days.

**Conditions**

- Clear rows on employee change or new local load without amendment.
- Exclude hidden and read-only fields, HTML, layout breaks, buttons, read-only types, tables, naming series, employee identifier and names, marital status, cost, status, image, gender, birth and joining dates and tree boundaries and old parent.

**Steps**

1. Offer Active employees.
2. Clear rows on employee change or new local load without amendment.
3. Hide normal addition and require employee selection for custom addition.
4. Exclude hidden and read-only fields, HTML, layout breaks, buttons, read-only types, tables, naming series, employee identifier and names, marital status, cost, status, image, gender, birth and joining dates and tree boundaries and old parent.
5. For promotion further limit to grade, designation, department, branch, supervisor, employment type, payroll cost center, leave, expense and shift request approvers and notice days.

**Refused when**

- Without employee ask for selection first.

**Evidence** [employee_promotion.js L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L4-L4) `<module>`; [employee_transfer.js L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.js#L4-L4) `<module>`; [employee_property_update.js L1–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L1-L117) `<module>`

---

<a id="h-claims-lifecycle-126"></a>

### H-CLAIMS-LIFECYCLE-126 · Add property changes

`validation` · trigger `client` · applies to Employee Promotion, Employee Transfer · confidence high

For a selected recognized property load the authorized Employee, enforce field visibility and format unmasked dates and datetimes. Use returned label, value, type and options to render the editor and enable addition. Append identifier, label, current and new value only if identifier exists, was not added and values differ by loose comparison. Refresh, trigger `employee_property_added` and clear editor.

**Conditions**

- Append identifier, label, current and new value only if identifier exists, was not added and values differ by loose comparison.

**Steps**

1. For a selected recognized property load the authorized Employee, enforce field visibility and format unmasked dates and datetimes.
2. Use returned label, value, type and options to render the editor and enable addition.
3. Append identifier, label, current and new value only if identifier exists, was not added and values differ by loose comparison.
4. Refresh, trigger `employee_property_added` and clear editor.

**Refused when**

- An unreadable employee blocks value lookup.
- For an absent field identifier report missing input.
- For a repeated identifier report duplication.
- For unchanged input report no difference and re-enable addition.

**Evidence** [employee_promotion.js L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L4-L4) `<module>`; [employee_transfer.js L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.js#L4-L4) `<module>`; [employee_property_update.js L119–226](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L119-L226) `<module>`; [utils.py L164–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L164-L188) `get_employee_field_property`

---

<a id="h-claims-lifecycle-127"></a>

### H-CLAIMS-LIFECYCLE-127 · Filter letter and payroll choices

`defaulting` · trigger `client` · applies to Employee Promotion · confidence high

Set `employee_email` as recipient field. Offer only company-matching submitted active structures, enabled promotion print formats and HR terms. Populate terms from the selected template on successful retrieval.

**Conditions**

- Offer only company-matching submitted active structures, enabled promotion print formats and HR terms.

**Steps**

1. Set `employee_email` as recipient field.
2. Offer only company-matching submitted active structures, enabled promotion print formats and HR terms.
3. Populate terms from the selected template on successful retrieval.

**Evidence** [employee_promotion.js L6–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L6-L35) `<module>`

---

<a id="h-claims-lifecycle-128"></a>

### H-CLAIMS-LIFECYCLE-128 · Reload pay after date or employee change

`defaulting` · trigger `client` · applies to Employee Promotion · confidence high

If either input is missing reset current assignment and both structures to blank and base and cost to zero. Otherwise fetch current salary, ignore stale employee or date responses and populate these fields with the same empty fallbacks. Trigger revised calculation afterward.

**Conditions**

- If either input is missing reset current assignment and both structures to blank and base and cost to zero.
- Otherwise fetch current salary, ignore stale employee or date responses and populate these fields with the same empty fallbacks.

**Steps**

1. If either input is missing reset current assignment and both structures to blank and base and cost to zero.
2. Otherwise fetch current salary, ignore stale employee or date responses and populate these fields with the same empty fallbacks.
3. Trigger revised calculation afterward.

**Edge cases**

- If either input is missing reset current assignment and both structures to blank and base and cost to zero.
- Otherwise fetch current salary, ignore stale employee or date responses and populate these fields with the same empty fallbacks.

**Evidence** [employee_promotion.js L91–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L91-L118) `<module>`; [employee_promotion.js L363–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L363-L371) `<module>`

---

<a id="h-claims-lifecycle-129"></a>

### H-CLAIMS-LIFECYCLE-129 · Seed revised values from grade

`defaulting` · trigger `client` · applies to Employee Promotion · confidence high

Removing or adding a promotion detail recalculates salary. If the last added property is a nonempty grade, fetch its defaults, replace a differing structure with a supplied default and fill missing revised base only for nonzero default pay.

**Conditions**

- If the last added property is a nonempty grade, fetch its defaults, replace a differing structure with a supplied default and fill missing revised base only for nonzero default pay.

**Edge cases**

- If the last added property is a nonempty grade, fetch its defaults, replace a differing structure with a supplied default and fill missing revised base only for nonzero default pay.

**Evidence** [employee_promotion.js L120–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L120-L144) `<module>`

---

<a id="h-claims-lifecycle-130"></a>

### H-CLAIMS-LIFECYCLE-130 · Coordinate browser salary calculations

`automation` · trigger `client` · applies to Employee Promotion · confidence high

Refresh marks cost calculated when structure and base exist. Draft structure or user base changes recalculate cost and hints. Missing structure or base clears breakdown and previously calculated cost, otherwise retains typed cost and attempts inverse solving. For a draft with structure and typed nonzero cost solve base and cost together, flag calculated and alert on adjustment. Ignore absent responses or changed employee, date, structure, driving amount or ordered property and value pairs. Suppress recursive handlers during writes, default forward cost to zero and replace components with returned rows or empty, refreshing dependencies unless both sets are empty.

**Conditions**

- Refresh marks cost calculated when structure and base exist.
- Missing structure or base clears breakdown and previously calculated cost, otherwise retains typed cost and attempts inverse solving.
- Suppress recursive handlers during writes, default forward cost to zero and replace components with returned rows or empty, refreshing dependencies unless both sets are empty.

**Steps**

1. Refresh marks cost calculated when structure and base exist.
2. Draft structure or user base changes recalculate cost and hints.
3. Missing structure or base clears breakdown and previously calculated cost, otherwise retains typed cost and attempts inverse solving.
4. For a draft with structure and typed nonzero cost solve base and cost together, flag calculated and alert on adjustment.
5. Ignore absent responses or changed employee, date, structure, driving amount or ordered property and value pairs.
6. Suppress recursive handlers during writes, default forward cost to zero and replace components with returned rows or empty, refreshing dependencies unless both sets are empty.

**Edge cases**

- Missing structure or base clears breakdown and previously calculated cost, otherwise retains typed cost and attempts inverse solving.
- Suppress recursive handlers during writes, default forward cost to zero and replace components with returned rows or empty, refreshing dependencies unless both sets are empty.

**Evidence** [employee_promotion.js L37–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L37-L44) `<module>`; [employee_promotion.js L146–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L146-L222) `<module>`; [employee_promotion.js L332–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L332-L371) `<module>`

**Tests cited** `TestEmployeePromotion.test_last_edited_revised_field_wins`

---

<a id="h-claims-lifecycle-131"></a>

### H-CLAIMS-LIFECYCLE-131 · Guide assignment creation

`integration` · trigger `client` · applies to Employee Promotion · confidence high

Display the linked assignment if present. Prompt on new promotions with structure, base and assignment create rights. Warn on a submitted promotion linked to a draft. Only submitted promotions with both inputs, creation rights and no assignment offer mapped creation.

**Conditions**

- Display the linked assignment if present.
- Only submitted promotions with both inputs, creation rights and no assignment offer mapped creation.

**Steps**

1. Display the linked assignment if present.
2. Prompt on new promotions with structure, base and assignment create rights.
3. Warn on a submitted promotion linked to a draft.
4. Only submitted promotions with both inputs, creation rights and no assignment offer mapped creation.

**Edge cases**

- Only submitted promotions with both inputs, creation rights and no assignment offer mapped creation.

**Evidence** [employee_promotion.js L68–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L68-L89) `<module>`; [employee_promotion.js L225–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L225-L272) `<module>`

---

<a id="h-claims-lifecycle-132"></a>

### H-CLAIMS-LIFECYCLE-132 · Preview and email the letter

`integration` · trigger `client` · applies to Employee Promotion · confidence high

Refresh preview on form refresh, letter format, head, signature, revised cost and letter tab selection, debouncing terms edits by 800 milliseconds. Clear hidden or cancelled previews. Offer email only after submission with email rights. Use employee email or blank and selected format or salary breakdown format. Personalize subject and message with first new designation if present, effective date and escaped employee, designation and company text, requesting signed acceptance.

**Conditions**

- Offer email only after submission with email rights.
- Personalize subject and message with first new designation if present, effective date and escaped employee, designation and company text, requesting signed acceptance.

**Steps**

1. Refresh preview on form refresh, letter format, head, signature, revised cost and letter tab selection, debouncing terms edits by 800 milliseconds.
2. Clear hidden or cancelled previews.
3. Offer email only after submission with email rights.
4. Use employee email or blank and selected format or salary breakdown format.
5. Personalize subject and message with first new designation if present, effective date and escaped employee, designation and company text, requesting signed acceptance.

**Evidence** [employee_promotion.js L37–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L37-L66) `<module>`; [employee_promotion.js L157–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L157-L160) `<module>`; [employee_promotion.js L274–329](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.js#L274-L329) `<module>`

---

<a id="h-claims-lifecycle-133"></a>

### H-CLAIMS-LIFECYCLE-133 · Transfer effective date

`validation` · trigger `before_submit` · applies to Employee Transfer · confidence high

Compare transfer date to today and permit submission on the effective date or later.

**Conditions**

- Submission requires a transfer date no later than today.

**Refused when**

- For a future transfer block early submission.

**Evidence** [employee_transfer.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L14-L19) `EmployeeTransfer.before_submit`

**Tests cited** `TestEmployeeTransfer.test_submit_before_transfer_date`

---

<a id="h-claims-lifecycle-134"></a>

### H-CLAIMS-LIFECYCLE-134 · Create a replacement employee

`state` · trigger `on_submit` · applies to Employee Transfer · confidence high

When `create_new_employee_id` is enabled copy the employee, clear name and employee number and apply history changes. For a supplied different company clear copied history and set new company and joining date to transfer date. If original has a user and no detail changes `user_id` move it and blank the original link before insertion. Insert, persist `new_employee_id` then mark the original Left with transfer date as relieving date.

**Conditions**

- When `create_new_employee_id` is enabled copy the employee, clear name and employee number and apply history changes.
- If original has a user and no detail changes `user_id` move it and blank the original link before insertion.

**Steps**

1. When `create_new_employee_id` is enabled copy the employee, clear name and employee number and apply history changes.
2. For a supplied different company clear copied history and set new company and joining date to transfer date.
3. If original has a user and no detail changes `user_id` move it and blank the original link before insertion.
4. Insert, persist `new_employee_id` then mark the original Left with transfer date as relieving date.

**Settings**

- `create_new_employee_id` selects replacement.

**Edge cases**

- If original has a user and no detail changes `user_id` move it and blank the original link before insertion.

**Evidence** [employee_transfer.py L21–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L21-L42) `EmployeeTransfer.on_submit`; [employee_transfer.py L70–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L70-L74) `EmployeeTransfer.validate_user_in_details`

**Tests cited** `TestEmployeeTransfer.test_new_employee_creation`

---

<a id="h-claims-lifecycle-135"></a>

### H-CLAIMS-LIFECYCLE-135 · Transfer in place

`state` · trigger `on_submit` · applies to Employee Transfer · confidence high

Without replacement apply dated history to the employee. Only for a supplied different company also replace company and reset joining date to transfer date. Save that employee.

**Conditions**

- Without replacement apply dated history to the employee.
- Only for a supplied different company also replace company and reset joining date to transfer date.

**Steps**

1. Without replacement apply dated history to the employee.
2. Only for a supplied different company also replace company and reset joining date to transfer date.
3. Save that employee.

**Evidence** [employee_transfer.py L43–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L43-L48) `EmployeeTransfer.on_submit`

**Tests cited** `TestEmployeeTransfer.test_employee_history`, `TestEmployeeTransfer.test_data_formatting_in_history`

---

<a id="h-claims-lifecycle-136"></a>

### H-CLAIMS-LIFECYCLE-136 · Undo a transfer

`state` · trigger `on_cancel` · applies to Employee Transfer · confidence high

In replacement mode require the new employee link cleared, then restore Active and blank relieving date without moving the user back here. Otherwise reverse history with transfer date and restore original company when company fields differ. Save the original employee. No explicit joining date restoration occurs.

**Conditions**

- In replacement mode require the new employee link cleared, then restore Active and blank relieving date without moving the user back here.
- Otherwise reverse history with transfer date and restore original company when company fields differ.

**Steps**

1. In replacement mode require the new employee link cleared, then restore Active and blank relieving date without moving the user back here.
2. Otherwise reverse history with transfer date and restore original company when company fields differ.
3. Save the original employee.
4. No explicit joining date restoration occurs.

**Refused when**

- While a replacement link remains request deletion of that employee before cancellation.

**Edge cases**

- Otherwise reverse history with transfer date and restore original company when company fields differ.
- No explicit joining date restoration occurs.

**Evidence** [employee_transfer.py L50–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L50-L68) `EmployeeTransfer.on_cancel`

**Tests cited** `TestEmployeeTransfer.test_new_employee_creation`, `TestEmployeeTransfer.test_employee_history`

---

<a id="h-claims-lifecycle-137"></a>

### H-CLAIMS-LIFECYCLE-137 · Require recorded departure

`validation` · trigger `validate` · applies to Exit Interview · confidence high

First check that Employee has a relieving date. There is no comparison to the interview date here.

**Conditions**

- The employee must have a recorded relieving date.

**Refused when**

- If missing request a relieving date and link the employee.

**Edge cases**

- There is no comparison to the interview date here.

**Evidence** [exit_interview.py L13–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L13-L16) `ExitInterview.validate`; [exit_interview.py L18–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L18-L25) `ExitInterview.validate_relieving_date`

**Tests cited** `TestExitInterview.test_relieving_date_validation`

---

<a id="h-claims-lifecycle-138"></a>

### H-CLAIMS-LIFECYCLE-138 · One live exit interview

`validation` · trigger `validate` · applies to Exit Interview · confidence high

Find another interview for this employee with a different name and status other than cancelled. Cancelled records permit another interview.

**Conditions**

- A different noncancelled interview for this employee must not exist.

**Refused when**

- For a match reject duplication and identify employee and existing interview.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [exit_interview.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L15-L16) `ExitInterview.validate`; [exit_interview.py L27–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L27-L37) `ExitInterview.validate_duplicate_interview`

**Tests cited** `TestExitInterview.test_duplicate_interview`

---

<a id="h-claims-lifecycle-139"></a>

### H-CLAIMS-LIFECYCLE-139 · Refresh exit contact

`defaulting` · trigger `validate` · applies to Exit Interview · confidence high

Load Employee and replace interview email with user identifier, then personal email then company email in fallback order.

**Evidence** [exit_interview.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L16-L16) `ExitInterview.validate`; [exit_interview.py L39–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L39-L41) `ExitInterview.set_employee_email`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`

---

<a id="h-claims-lifecycle-140"></a>

### H-CLAIMS-LIFECYCLE-140 · Synchronize interview date

`state` · trigger `on_submit` · applies to Exit Interview · confidence high

Only Completed interviews may submit. Submission writes interview date to Employee `held_on`. Cancellation clears that field then marks the interview Cancelled. Discard only writes Cancelled.

**Conditions**

- Only Completed interviews may submit.
- Discard only writes Cancelled.

**Steps**

1. Only Completed interviews may submit.
2. Submission writes interview date to Employee `held_on`.
3. Cancellation clears that field then marks the interview Cancelled.
4. Discard only writes Cancelled.

**Refused when**

- When status differs require completion before submission.

**Evidence** [exit_interview.py L43–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L43-L47) `ExitInterview.on_submit`; [exit_interview.py L49–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L49-L51) `ExitInterview.on_cancel`; [exit_interview.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L53-L54) `ExitInterview.on_discard`; [exit_interview.py L56–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L56-L60) `ExitInterview.update_interview_date_in_employee`

**Tests cited** `TestExitInterview.test_interview_date_updated_in_employee_master`, `TestExitInterview.test_status_on_discard`

---

<a id="h-claims-lifecycle-141"></a>

### H-CLAIMS-LIFECYCLE-141 · Authorize questionnaire batch

`permission` · trigger `api:hrms.hr.doctype.exit_interview.exit_interview.send_exit_questionnaire` · applies to Exit Interview · confidence high

Parse serialized interview selection and require at least one record. Check write rights for every named interview before checking both settings, even for previously sent interviews. No document status filter is applied.

**Conditions**

- Check write rights for every named interview before checking both settings, even for previously sent interviews.

**Settings**

- HR Settings requires `exit_questionnaire_web_form` and `exit_questionnaire_notification_template`.

**Refused when**

- When selection is empty require an interview.
- Deny the batch if any selected interview lacks write access.
- If either setting is missing request both form and notification template.

**Edge cases**

- No document status filter is applied.

**Evidence** [exit_interview.py L63–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L63-L69) `send_exit_questionnaire`; [exit_interview.py L104–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L104-L113) `get_interviews`; [exit_interview.py L116–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L116-L132) `validate_questionnaire_settings`

**Tests cited** `TestExitInterview.test_send_exit_questionnaire_permission`

---

<a id="h-claims-lifecycle-142"></a>

### H-CLAIMS-LIFECYCLE-142 · Send unsent questionnaires

`automation` · trigger `called-by:send_exit_questionnaire` · applies to Exit Interview · confidence high

Reload each selected interview and skip already sent rows. Resolve current employee user then personal then company email, overlay employee fields onto interview context and load configured Email Template. With an address send its subject and rendered response referencing the interview, persist `questionnaire_email_sent`, notify and collect the address. Otherwise collect an Employee link without marking sent. Display summary afterward.

**Conditions**

- Reload each selected interview and skip already sent rows.
- Otherwise collect an Employee link without marking sent.

**Steps**

1. Reload each selected interview and skip already sent rows.
2. Resolve current employee user then personal then company email, overlay employee fields onto interview context and load configured Email Template.
3. With an address send its subject and rendered response referencing the interview, persist `questionnaire_email_sent`, notify and collect the address.
4. Otherwise collect an Employee link without marking sent.
5. Display summary afterward.

**Settings**

- HR Settings `exit_questionnaire_notification_template` chooses content.

**Edge cases**

- Reload each selected interview and skip already sent rows.
- Otherwise collect an Employee link without marking sent.

**Evidence** [exit_interview.py L71–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L71-L101) `send_exit_questionnaire`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`

**Tests cited** `TestExitInterview.test_send_exit_questionnaire`

---

<a id="h-claims-lifecycle-143"></a>

### H-CLAIMS-LIFECYCLE-143 · Summarize exit email

`integration` · trigger `called-by:send_exit_questionnaire` · applies to Exit Interview · confidence high

Join successful addresses with commas and attempt to append missing-address employee links after a blank line when both groups exist. Even an empty summary goes to the notification dialog.

**Conditions**

- Join successful addresses with commas and attempt to append missing-address employee links after a blank line when both groups exist.

**Edge cases**

- Join successful addresses with commas and attempt to append missing-address employee links after a blank line when both groups exist.
- Even an empty summary goes to the notification dialog.

**Porting notes**

- The failure branch uses the second positional placeholder with only one argument and can raise before display.

**Evidence** [exit_interview.py L135–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L135-L146) `show_email_summary`

---

<a id="h-claims-lifecycle-144"></a>

### H-CLAIMS-LIFECYCLE-144 · Select questionnaire recipients

`integration` · trigger `client` · applies to Exit Interview · confidence high

Employee changes require a relieving date. Only writers see the list batch action for checked rows and the individual action for saved unsent interviews. Submit the form as a singleton list and refresh the sent field on success. List indicators filter by status even for drafts.

**Conditions**

- Only writers see the list batch action for checked rows and the individual action for saved unsent interviews.

**Steps**

1. Employee changes require a relieving date.
2. Only writers see the list batch action for checked rows and the individual action for saved unsent interviews.
3. Submit the form as a singleton list and refresh the sent field on success.
4. List indicators filter by status even for drafts.

**Refused when**

- When the selected employee has no relieving date, prompt to set it.

**Evidence** [exit_interview.js L4–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.js#L4-L47) `<module>`; [exit_interview_list.js L1–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview_list.js#L1-L27) `<module>`

---

<a id="h-claims-lifecycle-145"></a>

### H-CLAIMS-LIFECYCLE-145 · Order claim validation

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Reject an Inactive employee, enforce employee scope and fill missing employee name from Employee when selected. Resolve currency, check sanctions, total expenses, validate advances, resolve expense accounts, default dimensions, calculate taxes and derive status in that order. Then check department and approver. Fill absent project from selected task and finally clear `is_paid` only when numeric grand total is positive and total advance truthy, without repeating status calculation here.

**Conditions**

- Reject an Inactive employee, enforce employee scope and fill missing employee name from Employee when selected.
- Fill absent project from selected task and finally clear `is_paid` only when numeric grand total is positive and total advance truthy, without repeating status calculation here.

**Steps**

1. Reject an Inactive employee, enforce employee scope and fill missing employee name from Employee when selected.
2. Resolve currency, check sanctions, total expenses, validate advances, resolve expense accounts, default dimensions, calculate taxes and derive status in that order.
3. Then check department and approver.
4. Fill absent project from selected task and finally clear `is_paid` only when numeric grand total is positive and total advance truthy, without repeating status calculation here.

**Refused when**

- For an Inactive employee reject the transaction.

**Edge cases**

- Reject an Inactive employee, enforce employee scope and fill missing employee name from Employee when selected.

**Evidence** [expense_claim.py L55–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L55-L73) `ExpenseClaim.validate`; [utils.py L55–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L55-L57) `set_employee_name`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

**Tests cited** `TestExpenseClaim.test_expense_claim_partially_paid_via_advance`

---

<a id="h-claims-lifecycle-146"></a>

### H-CLAIMS-LIFECYCLE-146 · Enforce employee company

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Without an employee skip scope validation. Otherwise fill missing company from Employee and reject a different supplied company even before any permission bypass.

**Conditions**

- Without an employee skip scope validation.
- Otherwise fill missing company from Employee and reject a different supplied company even before any permission bypass.

**Refused when**

- When companies differ report employee and incompatible company.

**Edge cases**

- Without an employee skip scope validation.
- Otherwise fill missing company from Employee and reject a different supplied company even before any permission bypass.

**Evidence** [expense_claim.py L111–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L111-L124) `ExpenseClaim.validate_employee_scope`

**Tests cited** `TestExpenseClaim.test_company_must_match_employee_company`

---

<a id="h-claims-lifecycle-147"></a>

### H-CLAIMS-LIFECYCLE-147 · Restrict claims for colleagues

`permission` · trigger `validate` · applies to Expense Claim · confidence high

Skip the identity restriction without an employee or with `ignore_permissions`. Otherwise permit the employee’s linked user or anyone holding a metadata role with base-level write permission other than Employee and Employee Self Service. An unlinked employee does not grant self access.

**Conditions**

- Skip the identity restriction without an employee or with `ignore_permissions`.
- Otherwise permit the employee’s linked user or anyone holding a metadata role with base-level write permission other than Employee and Employee Self Service.

**Refused when**

- If another user lacks a qualifying role deny creating or changing this employee’s claim.

**Edge cases**

- Skip the identity restriction without an employee or with `ignore_permissions`.
- Otherwise permit the employee’s linked user or anyone holding a metadata role with base-level write permission other than Employee and Employee Self Service.

**Evidence** [expense_claim.py L126–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L126-L135) `ExpenseClaim.validate_employee_scope`; [expense_claim.py L137–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L137-L144) `ExpenseClaim.can_claim_for_others`; [expense_claim.py L38–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L38-L38) `<module>`; [expense_claim.py L111–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L111-L117) `ExpenseClaim.validate_employee_scope`

**Tests cited** `TestExpenseClaim.test_employee_can_only_claim_for_self`, `TestExpenseClaim.test_role_permission_allows_claim_for_others`, `TestExpenseClaim.test_self_service_user_cannot_claim_for_others`

---

<a id="h-claims-lifecycle-148"></a>

### H-CLAIMS-LIFECYCLE-148 · Check department company

`validation` · trigger `validate` · applies to Expense Claim · confidence high

For a supplied department compare its stored company only if nonempty. An unassigned department does not block validation.

**Conditions**

- For a supplied department compare its stored company only if nonempty.

**Refused when**

- When different report the department and incompatible company.

**Evidence** [expense_claim.py L146–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L146-L153) `ExpenseClaim.validate_company_and_department`

**Tests cited** `TestExpenseClaim.test_company_department_validation`

---

<a id="h-claims-lifecycle-149"></a>

### H-CLAIMS-LIFECYCLE-149 · Require designated approver

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Only for noncancelled claims with mandatory approval enabled require `expense_approver`. Otherwise allow it to remain blank.

**Conditions**

- Only for noncancelled claims with mandatory approval enabled require `expense_approver`.
- Otherwise allow it to remain blank.

**Settings**

- HR Settings `expense_approver_mandatory_in_expense_claim` defaults off.

**Refused when**

- When required but absent request an expense approver.

**Edge cases**

- Otherwise allow it to remain blank.

**Evidence** [expense_claim.py L155–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L155-L161) `ExpenseClaim.validate_expense_approver`; [hr_settings.json L85–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L85-L90) `<module>`

**Tests cited** `TestExpenseClaim.test_expense_approver_mandatory`

---

<a id="h-claims-lifecycle-150"></a>

### H-CLAIMS-LIFECYCLE-150 · Prevent self submission

`permission` · trigger `before_submit` · applies to Expense Claim · confidence high

Expose the prevention flag on load. When enabled and no claim workflow is named, block submission by the employee’s own linked user regardless of decision. Other submitters and workflow-managed claims pass this test.

**Conditions**

- When enabled and no claim workflow is named, block submission by the employee’s own linked user regardless of decision.

**Settings**

- HR Settings `prevent_self_expense_approval` defaults off.

**Refused when**

- When this identity restriction applies explain that self approval is forbidden.

**Edge cases**

- When enabled and no claim workflow is named, block submission by the employee’s own linked user regardless of decision.

**Evidence** [expense_claim.py L46–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L46-L50) `ExpenseClaim.onload`; [expense_claim.py L163–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L163-L173) `ExpenseClaim.validate_for_self_approval`; [expense_claim.py L187–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L187-L188) `ExpenseClaim.before_submit`; [hr_settings.json L325–330](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L325-L330) `<module>`

**Tests cited** `TestExpenseClaim.test_self_expense_approval`, `TestExpenseClaim.test_self_expense_approval_not_allowed`

---

<a id="h-claims-lifecycle-151"></a>

### H-CLAIMS-LIFECYCLE-151 · Notify the claim reviewer

`automation` · trigger `after_insert` · applies to Expense Claim · confidence high

If the approver exists and differs from the cached employee user, insert a linked PWA Notification from that user to the approver ignoring permissions. Identify claimant and claim.

**Conditions**

- If the approver exists and differs from the cached employee user, insert a linked PWA Notification from that user to the approver ignoring permissions.

**Evidence** [expense_claim.py L52–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L52-L53) `ExpenseClaim.after_insert`; [pwa_notifications.py L33–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L33-L50) `PWANotificationsMixin.notify_approver`; [pwa_notifications.py L60–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L60-L67) `PWANotificationsMixin._get_doc_approver`; [pwa_notifications.py L69–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L69-L70) `PWANotificationsMixin._get_employee_user`

---

<a id="h-claims-lifecycle-152"></a>

### H-CLAIMS-LIFECYCLE-152 · Share with approver

`permission` · trigger `on_update` · applies to Expense Claim · confidence high

If there is an approver without submit access add a submit share bypassing share permission and alert the user. With a previous version and changed approver remove the prior share afterward. An empty new approver skips even removal.

**Conditions**

- If there is an approver without submit access add a submit share bypassing share permission and alert the user.

**Edge cases**

- An empty new approver skips even removal.

**Evidence** [expense_claim.py L175–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L175-L178) `ExpenseClaim.on_update`; [utils.py L811–836](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L811-L836) `share_doc_with_approver`

**Tests cited** `TestExpenseClaim.test_expense_approver_perms`

---

<a id="h-claims-lifecycle-153"></a>

### H-CLAIMS-LIFECYCLE-153 · Publish claim changes

`automation` · trigger `on_update` · applies to Expense Claim · confidence high

On update or after deletion queue personal claims refresh for cached employee user or session fallback and team claims refresh for session user after commit. On update only, when approval changes to Approved or Rejected and session user differs from employee user, insert a linked notification ignoring permissions from session user to employee user naming decision and actor.

**Conditions**

- On update or after deletion queue personal claims refresh for cached employee user or session fallback and team claims refresh for session user after commit.
- On update only, when approval changes to Approved or Rejected and session user differs from employee user, insert a linked notification ignoring permissions from session user to employee user naming decision and actor.

**Evidence** [expense_claim.py L175–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L175-L178) `ExpenseClaim.on_update`; [expense_claim.py L180–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L180-L181) `ExpenseClaim.after_delete`; [expense_claim.py L190–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L190-L193) `ExpenseClaim.publish_update`; [pwa_notifications.py L10–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L10-L31) `PWANotificationsMixin.notify_approval_status`; [pwa_notifications.py L52–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L52-L58) `PWANotificationsMixin._get_doc_status_field`; [pwa_notifications.py L69–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L69-L70) `PWANotificationsMixin._get_employee_user`; [pwa_notifications.py L72–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L72-L73) `PWANotificationsMixin._get_user_name`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`

---

<a id="h-claims-lifecycle-154"></a>

### H-CLAIMS-LIFECYCLE-154 · Discard claim

`state` · trigger `on_discard` · applies to Expense Claim · confidence high

Discard writes Cancelled to both status and approval status directly, independently of reimbursement.

**Evidence** [expense_claim.py L183–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L183-L185) `ExpenseClaim.on_discard`

**Tests cited** `TestExpenseClaim.test_status_on_discard`

---

<a id="h-claims-lifecycle-155"></a>

### H-CLAIMS-LIFECYCLE-155 · Force domestic currency

`defaulting` · trigger `validate` · applies to Expense Claim · confidence high

Unless multi-currency claims are enabled overwrite currency with cached company default currency and both header and every advance exchange rate with one. Enabled mode preserves supplied values.

**Conditions**

- Unless multi-currency claims are enabled overwrite currency with cached company default currency and both header and every advance exchange rate with one.

**Settings**

- HR Settings `enable_multi_currency_expense_claim` defaults off.

**Evidence** [expense_claim.py L493–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L493-L500) `ExpenseClaim.set_company_currency_if_multi_currency_disabled`; [hr_settings.json L313–318](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L313-L318) `<module>`; [__init__.py L48–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L55) `get_company_currency`

**Tests cited** `TestExpenseClaim.test_multicurrency_claim`

---

<a id="h-claims-lifecycle-156"></a>

### H-CLAIMS-LIFECYCLE-156 · Cap each sanction

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Compare numeric sanctioned and claimed amounts per expense before rounding or clearing rejected sanctions. Equality passes. There is no separate positivity check here.

**Conditions**

- Compare numeric sanctioned and claimed amounts per expense before rounding or clearing rejected sanctions.

**Steps**

1. Compare numeric sanctioned and claimed amounts per expense before rounding or clearing rejected sanctions.
2. Equality passes.
3. There is no separate positivity check here.

**Refused when**

- When sanction exceeds claim report the offending row.

**Edge cases**

- There is no separate positivity check here.

**Evidence** [expense_claim.py L60–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L60-L61) `ExpenseClaim.validate`; [expense_claim.py L616–621](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L616-L621) `ExpenseClaim.validate_sanctioned_amount`

---

<a id="h-claims-lifecycle-157"></a>

### H-CLAIMS-LIFECYCLE-157 · Accumulate expenses

`calculation` · trigger `validate` · applies to Expense Claim · confidence high

Reset both totals. Round every Currency, Float and Percent value in each expense to its child field precision using system rounding. For Rejected approval set row sanctioned amount to zero afterward. Sum numeric claim and sanction separately and compute base fields for both row amounts and then both totals independently.

**Conditions**

- Rejected approval clears each sanction after rounding.

**Steps**

1. Reset both totals.
2. Round every Currency, Float and Percent value in each expense to its child field precision using system rounding.
3. For Rejected approval set row sanctioned amount to zero afterward.
4. Sum numeric claim and sanction separately and compute base fields for both row amounts and then both totals independently.

**Edge cases**

- For Rejected approval set row sanctioned amount to zero afterward.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Total claimed = sum of rounded row amounts. Total sanctioned = sum of resulting sanctions.

**Evidence** [expense_claim.py L502–516](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L502-L516) `ExpenseClaim.calculate_total_amount`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`

**Tests cited** `TestExpenseClaim.test_rejected_expense_claim`, `TestExpenseClaim.test_rounding`, `TestExpenseClaim.test_multicurrency_claim`

---

<a id="h-claims-lifecycle-158"></a>

### H-CLAIMS-LIFECYCLE-158 · Convert to company currency

`calculation` · trigger `called-by:set_base_fields_amount` · applies to Expense Claim · confidence high

For each selected field round its numeric value at that document’s field precision first. Multiply by numeric supplied rate when truthy, otherwise the claim rate, then round at the corresponding base field precision and write that base field. Missing numeric values become zero.

**Conditions**

- For each selected field round its numeric value at that document’s field precision first.
- Multiply by numeric supplied rate when truthy, otherwise the claim rate, then round at the corresponding base field precision and write that base field.

**Steps**

1. For each selected field round its numeric value at that document’s field precision first.
2. Multiply by numeric supplied rate when truthy, otherwise the claim rate, then round at the corresponding base field precision and write that base field.
3. Missing numeric values become zero.

**Edge cases**

- Multiply by numeric supplied rate when truthy, otherwise the claim rate, then round at the corresponding base field precision and write that base field.
- Missing numeric values become zero.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Base value = round(round(value, source precision) × effective rate, base precision).

**Evidence** [expense_claim.py L518–526](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L518-L526) `ExpenseClaim.set_base_fields_amount`

**Tests cited** `TestExpenseClaim.test_multicurrency_claim`

---

<a id="h-claims-lifecycle-159"></a>

### H-CLAIMS-LIFECYCLE-159 · Convert advances at distinct rates

`calculation` · trigger `validate` · applies to Expense Claim · confidence high

Reset total advance and validate each row at total advance precision. Add its numeric allocation and convert paid and unclaimed using row rate with claim fallback, but allocation at claim rate. Only a nonzero total triggers aggregate validation and base total calculation. A zero sum leaves any previous base total untouched.

**Conditions**

- Only a nonzero total triggers aggregate validation and base total calculation.

**Steps**

1. Reset total advance and validate each row at total advance precision.
2. Add its numeric allocation and convert paid and unclaimed using row rate with claim fallback, but allocation at claim rate.
3. Only a nonzero total triggers aggregate validation and base total calculation.
4. A zero sum leaves any previous base total untouched.

**Edge cases**

- A zero sum leaves any previous base total untouched.

**Formula**

Total advance = sum of rounded allocations.

**Evidence** [expense_claim.py L554–566](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L554-L566) `ExpenseClaim.validate_advances`

**Tests cited** `TestExpenseClaim.test_advance_amount_allocation_against_claim_with_taxes`, `TestExpenseClaim.test_multicurrency_claim`

---

<a id="h-claims-lifecycle-160"></a>

### H-CLAIMS-LIFECYCLE-160 · Verify advance ownership

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Fetch employee, currency, account and paid amount by advance name for each row, including unallocated rows. Require the same employee before currency, account and payment linkage checks.

**Conditions**

- Fetch employee, currency, account and paid amount by advance name for each row, including unallocated rows.
- Require the same employee before currency, account and payment linkage checks.

**Refused when**

- When missing or for someone else reject the advance as outside this employee’s claim.

**Evidence** [expense_claim.py L568–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L568-L579) `ExpenseClaim.validate_advance_row`

**Tests cited** `TestExpenseClaim.test_other_employee_advances_link_with_claim`

---

<a id="h-claims-lifecycle-161"></a>

### H-CLAIMS-LIFECYCLE-161 · Match advance currency

`validation` · trigger `called-by:validate_employee_advance_currency_and_account` · applies to Expense Claim · confidence high

When details were not passed look up by employee and advance name and silently return if absent. When claim currency exists require the advance currency to equal it. Blank claim currency bypasses comparison.

**Conditions**

- When details were not passed look up by employee and advance name and silently return if absent.
- When claim currency exists require the advance currency to equal it.

**Steps**

1. When details were not passed look up by employee and advance name and silently return if absent.
2. When claim currency exists require the advance currency to equal it.
3. Blank claim currency bypasses comparison.

**Refused when**

- On mismatch report both currencies and require a same-currency claim.

**Evidence** [expense_claim.py L718–740](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L718-L740) `validate_employee_advance_currency_and_account`

**Tests cited** `TestExpenseClaim.test_advance_in_different_currency_excluded_from_claim`

---

<a id="h-claims-lifecycle-162"></a>

### H-CLAIMS-LIFECYCLE-162 · Verify receivable classification

`validation` · trigger `called-by:validate_employee_advance_currency_and_account` · applies to Expense Claim · confidence high

Look up account type using the stored advance account. If not Receivable distinguish numeric nonzero payment from no payment to determine corrective action.

**Conditions**

- If not Receivable distinguish numeric nonzero payment from no payment to determine corrective action.

**Refused when**

- For a paid nonreceivable advance require cancelling payment, correcting classification and paying again.
- For an unpaid nonreceivable advance require correcting the type before payment.

**Edge cases**

- If not Receivable distinguish numeric nonzero payment from no payment to determine corrective action.

**Evidence** [expense_claim.py L742–763](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L742-L763) `validate_employee_advance_currency_and_account`

**Tests cited** `TestExpenseClaim.test_advance_with_non_receivable_account`, `TestExpenseClaim.test_validate_advances_blocks_non_receivable_advance`

---

<a id="h-claims-lifecycle-163"></a>

### H-CLAIMS-LIFECYCLE-163 · Verify historic payment sign

`validation` · trigger `called-by:validate_employee_advance_currency_and_account` · applies to Expense Claim · confidence high

When numeric paid amount is nonzero require at least one positive, still linked Submit event in Advance Payment Ledger Entry against this Employee Advance. There is no company restriction in this existence check. Skip unpaid advances.

**Conditions**

- When numeric paid amount is nonzero require at least one positive, still linked Submit event in Advance Payment Ledger Entry against this Employee Advance.
- Skip unpaid advances.

**Steps**

1. When numeric paid amount is nonzero require at least one positive, still linked Submit event in Advance Payment Ledger Entry against this Employee Advance.
2. There is no company restriction in this existence check.
3. Skip unpaid advances.

**Refused when**

- When absent report an inconsistent payment and require cancelling it, correcting the account and repaying.

**Edge cases**

- There is no company restriction in this existence check.
- Skip unpaid advances.

**Evidence** [expense_claim.py L742–746](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L742-L746) `validate_employee_advance_currency_and_account`; [expense_claim.py L765–781](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L765-L781) `validate_employee_advance_currency_and_account`

**Tests cited** `TestExpenseClaim.test_advance_blocked_after_account_reverted_to_receivable`

---

<a id="h-claims-lifecycle-164"></a>

### H-CLAIMS-LIFECYCLE-164 · Require allocation references

`validation` · trigger `called-by:validate_advance_row` · applies to Expense Claim · confidence high

Both advance validation and ledger preparation check each nonzero allocation for advance account, reference type and reference name. Zero allocations need none of these.

**Conditions**

- The allocation is truthy and needs an account and both reference values.

**Refused when**

- For incomplete linkage identify row and advance and require all three values.

**Edge cases**

- Zero allocations need none of these.

**Evidence** [expense_claim.py L579–579](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L579-L579) `ExpenseClaim.validate_advance_row`; [expense_claim.py L591–603](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L591-L603) `ExpenseClaim.validate_advance_linkage`; [expense_claim.py L486–487](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L486-L487) `ExpenseClaim.validate_account_details`

**Tests cited** `TestExpenseClaim.test_validate_advances_blocks_incompletely_linked_advance`

---

<a id="h-claims-lifecycle-165"></a>

### H-CLAIMS-LIFECYCLE-165 · Cap individual allocations

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Round every numeric Currency, Float and Percent child field to field precision. Only for a truthy allocation compare numeric allocation with numeric unclaimed less returned rounded at total advance precision. No lower bound is enforced.

**Conditions**

- Only for a truthy allocation compare numeric allocation with numeric unclaimed less returned rounded at total advance precision.

**Steps**

1. Round every numeric Currency, Float and Percent child field to field precision.
2. Only for a truthy allocation compare numeric allocation with numeric unclaimed less returned rounded at total advance precision.
3. No lower bound is enforced.

**Refused when**

- When allocation exceeds the adjusted limit report the row, allocation and unclaimed amount.

**Edge cases**

- No lower bound is enforced.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Evidence** [expense_claim.py L581–589](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L581-L589) `ExpenseClaim.validate_advance_row`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`

**Tests cited** `TestExpenseClaim.test_expense_claim_with_deducted_returned_advance`

---

<a id="h-claims-lifecycle-166"></a>

### H-CLAIMS-LIFECYCLE-166 · Cap aggregate recovery

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Only when total advance is nonzero round that field at its precision. Round sanctioned total and existing tax total individually at that precision, add and round again there. Compute base total advance before comparison. This uses taxes before the later recalculation.

**Conditions**

- Only when total advance is nonzero round that field at its precision.
- Compute base total advance before comparison.
- This uses taxes before the later recalculation.

**Steps**

1. Only when total advance is nonzero round that field at its precision.
2. Round sanctioned total and existing tax total individually at that precision, add and round again there.
3. Compute base total advance before comparison.
4. This uses taxes before the later recalculation.

**Refused when**

- When rounded advances exceed this inclusive tax-adjusted limit reject excessive advances.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Evidence** [expense_claim.py L60–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L60-L65) `ExpenseClaim.validate`; [expense_claim.py L565–566](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L565-L566) `ExpenseClaim.validate_advances`; [expense_claim.py L605–614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L605-L614) `ExpenseClaim.validate_total_advance_amount`

**Tests cited** `TestExpenseClaim.test_advance_amount_allocation_against_claim_with_taxes`

---

<a id="h-claims-lifecycle-167"></a>

### H-CLAIMS-LIFECYCLE-167 · Resolve expense account

`defaulting` · trigger `validate` · applies to Expense Claim · confidence high

With validation mode enabled retain an existing row account. Otherwise replace it with the first default account matching Expense Claim Account parent expense type and company. No explicit order is imposed.

**Conditions**

- Otherwise replace it with the first default account matching Expense Claim Account parent expense type and company.

**Steps**

1. With validation mode enabled retain an existing row account.
2. Otherwise replace it with the first default account matching Expense Claim Account parent expense type and company.
3. No explicit order is imposed.

**Refused when**

- If a needed mapping is missing or empty direct the user to set the claim type default.

**Edge cases**

- Otherwise replace it with the first default account matching Expense Claim Account parent expense type and company.
- No explicit order is imposed.

**Evidence** [expense_claim.py L63–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L63-L63) `ExpenseClaim.validate`; [expense_claim.py L623–628](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L623-L628) `ExpenseClaim.set_expense_account`; [expense_claim.py L703–715](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L703-L715) `get_expense_claim_account`

---

<a id="h-claims-lifecycle-168"></a>

### H-CLAIMS-LIFECYCLE-168 · Supply row defaults

`defaulting` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.get_expense_claim_account_and_cost_center` · applies to Expense Claim · confidence high

Require claim type read rights and selection access to this company. Return the mapped expense account and company `cost_center` cached per company, with null cost center for absent company.

**Conditions**

- The caller can read claim types and select the company.

**Refused when**

- Deny unreadable claim types.
- Deny an unselectable company.

**Evidence** [expense_claim.py L693–700](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L693-L700) `get_expense_claim_account_and_cost_center`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`

---

<a id="h-claims-lifecycle-169"></a>

### H-CLAIMS-LIFECYCLE-169 · Fill mandatory dimensions

`defaulting` · trigger `validate` · applies to Expense Claim · confidence high

Use cached enabled Accounting Dimension records joined to details by parent for the claim company. Normalize the field name and fill only existing blank fields from `default_dimension`. Apply `mandatory_for_bs` to header and `mandatory_for_pl` independently to expense rows, leaving taxes unchanged.

**Conditions**

- Normalize the field name and fill only existing blank fields from `default_dimension`.

**Steps**

1. Use cached enabled Accounting Dimension records joined to details by parent for the claim company.
2. Normalize the field name and fill only existing blank fields from `default_dimension`.
3. Apply `mandatory_for_bs` to header and `mandatory_for_pl` independently to expense rows, leaving taxes unchanged.

**Settings**

- Accounting Dimension Detail supplies company defaults and `mandatory_for_bs` and `mandatory_for_pl` switches.

**Edge cases**

- Apply `mandatory_for_bs` to header and `mandatory_for_pl` independently to expense rows, leaving taxes unchanged.

**Evidence** [expense_claim.py L401–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L401-L419) `ExpenseClaim.set_default_accounting_dimension`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`

**Tests cited** `TestExpenseClaim.test_accounting_dimension_mapping`

---

<a id="h-claims-lifecycle-170"></a>

### H-CLAIMS-LIFECYCLE-170 · Calculate noncompounding taxes

`calculation` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.ExpenseClaim.calculate_taxes` · applies to Expense Claim · confidence high

During validation or direct calls reset tax total and round every Currency, Float and Percent tax field at its precision. For a truthy rate replace tax amount with sanctioned total times rate divided by 100 rounded at tax amount precision, otherwise retain the rounded manual amount. Write each row total as sanction plus that row tax, accumulate tax and convert row tax and total to base. Round summed tax at its field precision.

**Conditions**

- During validation or direct calls reset tax total and round every Currency, Float and Percent tax field at its precision.
- For a truthy rate replace tax amount with sanctioned total times rate divided by 100 rounded at tax amount precision, otherwise retain the rounded manual amount.

**Steps**

1. During validation or direct calls reset tax total and round every Currency, Float and Percent tax field at its precision.
2. For a truthy rate replace tax amount with sanctioned total times rate divided by 100 rounded at tax amount precision, otherwise retain the rounded manual amount.
3. Write each row total as sanction plus that row tax, accumulate tax and convert row tax and total to base.
4. Round summed tax at its field precision.

**Edge cases**

- For a truthy rate replace tax amount with sanctioned total times rate divided by 100 rounded at tax amount precision, otherwise retain the rounded manual amount.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Tax total = round(sum of row tax amounts, total tax precision).

**Evidence** [expense_claim.py L528–544](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L528-L544) `ExpenseClaim.calculate_taxes`; [document.py L2056–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2056-L2080) `Document.round_floats_in`

**Tests cited** `TestExpenseClaim.test_advance_amount_allocation_against_claim_with_taxes`, `TestExpenseClaim.test_rounding`

---

<a id="h-claims-lifecycle-171"></a>

### H-CLAIMS-LIFECYCLE-171 · Compute payable residual

`calculation` · trigger `called-by:calculate_taxes` · applies to Expense Claim · confidence high

Use numeric sanction, taxes and advances. Round the difference at grand total precision then convert to company currency. No floor applies.

**Conditions**

- The tax calculation has accumulated and rounded the tax total.

**Steps**

1. Use numeric sanction, taxes and advances.
2. Round the difference at grand total precision then convert to company currency.
3. No floor applies.

**Edge cases**

- No floor applies.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Grand total = round(sanctioned total + tax total − total advance, grand total precision).

**Evidence** [expense_claim.py L546–552](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L546-L552) `ExpenseClaim.calculate_taxes`; [expense_claim.py L528–545](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L528-L545) `ExpenseClaim.calculate_taxes`

**Tests cited** `TestExpenseClaim.test_expense_claim_partially_paid_via_advance`, `TestExpenseClaim.test_rounding`, `TestExpenseClaim.test_multicurrency_claim`

---

<a id="h-claims-lifecycle-172"></a>

### H-CLAIMS-LIFECYCLE-172 · Derive claim status

`state` · trigger `called-by:set_status` · applies to Expense Claim · confidence high

Start with Draft for false document status, Submitted for submitted and Cancelled for cancelled. Submitted Rejected decisions yield Rejected. For submitted Approved claims use Paid if immediate payment is marked or if positive sanction accompanies a grand total rounded to zero or equal to rounded reimbursement. Otherwise positive sanction yields Partially Paid for positive rounded reimbursement and Unpaid for the rest, while nonpositive sanction leaves Submitted. Use grand total precision throughout comparisons except numeric sanction positivity. When update is requested persist, publish and notify, otherwise change only memory.

**Conditions**

- For submitted Approved claims use Paid if immediate payment is marked or if positive sanction accompanies a grand total rounded to zero or equal to rounded reimbursement.
- Otherwise positive sanction yields Partially Paid for positive rounded reimbursement and Unpaid for the rest, while nonpositive sanction leaves Submitted.
- Use grand total precision throughout comparisons except numeric sanction positivity.
- When update is requested persist, publish and notify, otherwise change only memory.

**Steps**

1. Start with Draft for false document status, Submitted for submitted and Cancelled for cancelled.
2. Submitted Rejected decisions yield Rejected.
3. For submitted Approved claims use Paid if immediate payment is marked or if positive sanction accompanies a grand total rounded to zero or equal to rounded reimbursement.
4. Otherwise positive sanction yields Partially Paid for positive rounded reimbursement and Unpaid for the rest, while nonpositive sanction leaves Submitted.
5. Use grand total precision throughout comparisons except numeric sanction positivity.
6. When update is requested persist, publish and notify, otherwise change only memory.

**Edge cases**

- For submitted Approved claims use Paid if immediate payment is marked or if positive sanction accompanies a grand total rounded to zero or equal to rounded reimbursement.
- Otherwise positive sanction yields Partially Paid for positive rounded reimbursement and Unpaid for the rest, while nonpositive sanction leaves Submitted.
- When update is requested persist, publish and notify, otherwise change only memory.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Evidence** [expense_claim.py L75–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L75-L109) `ExpenseClaim.set_status`

**Tests cited** `TestExpenseClaim.test_expense_claim_status_as_payment_from_journal_entry`, `TestExpenseClaim.test_expense_claim_status_as_payment_from_payment_entry`, `TestExpenseClaim.test_expense_claim_status_as_payment_allocation_using_pr`, `TestExpenseClaim.test_expense_claim_partially_paid_via_advance`, `TestExpenseClaim.test_rejected_expense_claim`, `TestExpenseClaim.test_multiple_payment_entries_against_expense`

---

<a id="h-claims-lifecycle-173"></a>

### H-CLAIMS-LIFECYCLE-173 · Submit in accounting order

`state` · trigger `on_submit` · applies to Expense Claim · confidence high

Only Draft approval is explicitly refused here. Update task and projects, generate ledger entries, refresh reimbursement, recalculate linked advances and then create any exchange journal in that order.

**Conditions**

- Only Draft approval is explicitly refused here.

**Refused when**

- For Draft approval require approval or rejection before submission.

**Evidence** [expense_claim.py L195–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L195-L203) `ExpenseClaim.on_submit`

**Tests cited** `TestExpenseClaim.test_expense_claim_gl_entry`, `TestExpenseClaim.test_rejected_expense_claim`, `TestExpenseClaim.test_advance_claim_multicurrency_gain_loss`

---

<a id="h-claims-lifecycle-174"></a>

### H-CLAIMS-LIFECYCLE-174 · Repost modified dimensions

`automation` · trigger `on_update_after_submit` · applies to Expense Claim · confidence high

Compare prior and current header dimensions, cost center and project, then prior tax and expense rows by position for the same fields plus tax account head on taxes. Only on a difference require Expense Claim among distinct configured repost types. Insert and submit a permission-bypassed Repost Accounting Ledger for this company and claim.

**Conditions**

- Only on a difference require Expense Claim among distinct configured repost types.

**Steps**

1. Compare prior and current header dimensions, cost center and project, then prior tax and expense rows by position for the same fields plus tax account head on taxes.
2. Only on a difference require Expense Claim among distinct configured repost types.
3. Insert and submit a permission-bypassed Repost Accounting Ledger for this company and claim.

**Settings**

- Accounts Settings allowed types govern reposting despite claim registration.

**Refused when**

- If absent from the allowed types require enabling claim reposting.

**Porting notes**

- Extra trailing rows are not compared and removing earlier rows can break positional access.

**Evidence** [expense_claim.py L205–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L205-L208) `ExpenseClaim.on_update_after_submit`; [accounts_controller.py L3596–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3614) `AccountsController.check_if_fields_updated`; [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`; [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L500–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L500-L515) `validate_docs_for_voucher_types`; [hooks.py L419–419](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L419-L419) `<module>`

**Tests cited** `TestExpenseClaim.test_repost`

---

<a id="h-claims-lifecycle-175"></a>

### H-CLAIMS-LIFECYCLE-175 · Refresh balances on cancellation

`state` · trigger `on_cancel` · applies to Expense Claim · confidence high

Refresh task and projects first and ignore general, stock, payment and advance payment ledger links. Request ledger reversal only with a payable account. Recompute reimbursement then reload every listed advance and rebuild its claimed total from positive allocations on approved submitted claims as also done on submission. Publish changes and finally unlink payments.

**Conditions**

- Request ledger reversal only with a payable account.

**Steps**

1. Refresh task and projects first and ignore general, stock, payment and advance payment ledger links.
2. Request ledger reversal only with a payable account.
3. Recompute reimbursement then reload every listed advance and rebuild its claimed total from positive allocations on approved submitted claims as also done on submission.
4. Publish changes and finally unlink payments.

**Evidence** [expense_claim.py L210–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L210-L225) `ExpenseClaim.on_cancel`; [expense_claim.py L227–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L227-L229) `ExpenseClaim.update_claimed_amount_in_employee_advance`; [expense_claim.py L202–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L202-L202) `ExpenseClaim.on_submit`; [employee_advance.py L220–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L220-L238) `EmployeeAdvance.update_claimed_amount`

**Tests cited** `TestEmployeeAdvance.test_claimed_status`, `TestExpenseClaim.test_expense_claim_advance_payment_via_journal_entry`

---

<a id="h-claims-lifecycle-176"></a>

### H-CLAIMS-LIFECYCLE-176 · Remove cancelled claim references

`state` · trigger `on_cancel` · applies to Expense Claim · confidence high

If any noncancelled journal rows reference the claim, blank reference and advance voucher fields on matching journal rows, stamp them and announce affected journals. Release payment allocations as for advance cancellation without a setting guard. Clear general ledger against references, reset linked payment ledger references to their own voucher and delink active advance ledger matches on either side. The invoice-only advance child cleanup skips claims.

**Conditions**

- If any noncancelled journal rows reference the claim, blank reference and advance voucher fields on matching journal rows, stamp them and announce affected journals.
- Release payment allocations as for advance cancellation without a setting guard.
- The invoice-only advance child cleanup skips claims.

**Steps**

1. If any noncancelled journal rows reference the claim, blank reference and advance voucher fields on matching journal rows, stamp them and announce affected journals.
2. Release payment allocations as for advance cancellation without a setting guard.
3. Clear general ledger against references, reset linked payment ledger references to their own voucher and delink active advance ledger matches on either side.
4. The invoice-only advance child cleanup skips claims.

**Refused when**

- If recalculation, advance reversal, cleanup or payment direction validation fails request manual payment cancellation.

**Evidence** [expense_claim.py L225–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L225-L225) `ExpenseClaim.on_cancel`; [utils.py L989–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1040) `update_accounting_ledgers_after_reference_removal`; [utils.py L1043–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1043-L1057) `remove_ref_from_advance_section`; [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1067–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1067-L1100) `remove_ref_doc_link_from_jv`; [utils.py L1109–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1207–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1272) `remove_ref_doc_link_from_pe`

---

<a id="h-claims-lifecycle-177"></a>

### H-CLAIMS-LIFECYCLE-177 · Refresh project and task costs

`calculation` · trigger `on_submit` · applies to Expense Claim · confidence high

On submit and cancel with header task, save its total as the sum of sanctioned totals of all submitted claims matching both header project and task, with no approval filter or null fallback. Independently refresh each distinct nonempty project from header and expense lines once.

**Conditions**

- A task is updated only when linked. Each nonempty project is updated once.

**Edge cases**

- On submit and cancel with header task, save its total as the sum of sanctioned totals of all submitted claims matching both header project and task, with no approval filter or null fallback.

**Formula**

Task total = sum of matching `total_sanctioned_amount`.

**Evidence** [expense_claim.py L199–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L199-L199) `ExpenseClaim.on_submit`; [expense_claim.py L211–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L211-L211) `ExpenseClaim.on_cancel`; [expense_claim.py L231–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L231-L249) `ExpenseClaim.update_task_and_project`; [expense_claim.py L251–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L251-L256) `ExpenseClaim.get_linked_projects`

**Tests cited** `TestExpenseClaim.test_total_expense_claim_for_project`, `TestExpenseClaim.test_total_expense_claim_for_project_set_on_expense_line`, `TestExpenseClaim.test_total_expense_claim_for_project_at_document_and_line_level`

---

<a id="h-claims-lifecycle-178"></a>

### H-CLAIMS-LIFECYCLE-178 · Gate ledger generation

`validation` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

Build entries only for positive numeric total sanction including when reversal is requested. Require a cost center on every expense even with a header default, recheck advance linkage then require a payment mode if marked paid even when residual is zero.

**Conditions**

- Build entries only for positive numeric total sanction including when reversal is requested.
- Require a cost center on every expense even with a header default, recheck advance linkage then require a payment mode if marked paid even when residual is zero.

**Refused when**

- When a row lacks a cost center identify it and require one.
- For immediate payment without a mode require a payment mode.

**Edge cases**

- Require a cost center on every expense even with a header default, recheck advance linkage then require a payment mode if marked paid even when residual is zero.

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [expense_claim.py L263–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L263-L265) `ExpenseClaim.get_gl_entries`; [expense_claim.py L477–491](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L477-L491) `ExpenseClaim.validate_account_details`

**Tests cited** `TestExpenseClaim.test_expense_claim_gl_entry`, `TestExpenseClaim.test_rejected_expense_claim`

---

<a id="h-claims-lifecycle-179"></a>

### H-CLAIMS-LIFECYCLE-179 · Populate claim ledger context

`defaulting` · trigger `called-by:get_gl_entries` · applies to Expense Claim · confidence high

Populate company, posting date, fiscal year, voucher identity, remarks, opening flag default No and header dimensions with truthy item overrides, skipping structured dimension values. Explicit arguments override defaults. Use claim currency as passed account currency or resolve account currency when absent. For missing numeric account amounts with nonzero base use base directly in domestic currency or divide by transaction rate falling back to conversion rate and round to two decimals. Transaction amounts use account amounts when account and claim currencies agree, else divide base by conversion rate default one.

**Conditions**

- Use claim currency as passed account currency or resolve account currency when absent.
- Transaction amounts use account amounts when account and claim currencies agree, else divide base by conversion rate default one.

**Steps**

1. Populate company, posting date, fiscal year, voucher identity, remarks, opening flag default No and header dimensions with truthy item overrides, skipping structured dimension values.
2. Explicit arguments override defaults.
3. Use claim currency as passed account currency or resolve account currency when absent.
4. For missing numeric account amounts with nonzero base use base directly in domestic currency or divide by transaction rate falling back to conversion rate and round to two decimals.
5. Transaction amounts use account amounts when account and claim currencies agree, else divide base by conversion rate default one.

**Refused when**

- For multiple fiscal years require company-specific years.
- Reject a currency outside company and transaction currencies.
- For foreign account currency without conversion rate reject that account.

**Edge cases**

- Populate company, posting date, fiscal year, voucher identity, remarks, opening flag default No and header dimensions with truthy item overrides, skipping structured dimension values.
- For missing numeric account amounts with nonzero base use base directly in domestic currency or divide by transaction rate falling back to conversion rate and round to two decimals.

**Evidence** [expense_claim.py L270–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L270-L287) `ExpenseClaim.get_gl_entries`; [accounts_controller.py L1688–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1790) `AccountsController.get_gl_dict`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `AccountsController.get_value_in_transaction_currency`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`

**Tests cited** `TestExpenseClaim.test_accounting_dimension_mapping`, `TestExpenseClaim.test_multicurrency_claim`

---

<a id="h-claims-lifecycle-180"></a>

### H-CLAIMS-LIFECYCLE-180 · Credit employee payable

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For positive sanction and nonzero grand total credit the payable account against comma-joined expense accounts. Set Employee party, claim reference, header project and cost center and claim exchange rate. Zero residual omits this leg.

**Conditions**

- Submission requires a positive sanctioned total for this batch. Cancellation also requires a payable account.
- The grand total is nonzero.

**Steps**

1. For positive sanction and nonzero grand total credit the payable account against comma-joined expense accounts.
2. Set Employee party, claim reference, header project and cost center and claim exchange rate.
3. Zero residual omits this leg.

**Edge cases**

- Zero residual omits this leg.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense and tax accounts | Employee payable | `base_grand_total` in company currency and `grand_total` in claim account and transaction currency | Swap sides in reversal batch. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [expense_claim.py L267–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L267-L288) `ExpenseClaim.get_gl_entries`; [expense_claim.py L199–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L199-L200) `ExpenseClaim.on_submit`; [expense_claim.py L218–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L218-L219) `ExpenseClaim.on_cancel`

**Tests cited** `TestExpenseClaim.test_expense_claim_gl_entry`

---

<a id="h-claims-lifecycle-181"></a>

### H-CLAIMS-LIFECYCLE-181 · Debit expense accounts

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For positive aggregate sanction create a debit for every expense against the employee. Use the row account, project and cost center with header fallback for the latter two, row dimensions and claim rate. No individual zero test applies here.

**Conditions**

- Submission requires a positive sanctioned total for this batch. Cancellation also requires a payable account.
- Each expense contributes even when its individual amount is zero.

**Steps**

1. For positive aggregate sanction create a debit for every expense against the employee.
2. Use the row account, project and cost center with header fallback for the latter two, row dimensions and claim rate.
3. No individual zero test applies here.

**Edge cases**

- No individual zero test applies here.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense default account | Payable or allocated advances | `base_sanctioned_amount` in company currency and `sanctioned_amount` in claim account and transaction currency | Reverse by crediting the expense. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [expense_claim.py L290–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L290-L307) `ExpenseClaim.get_gl_entries`; [expense_claim.py L199–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L199-L200) `ExpenseClaim.on_submit`; [expense_claim.py L218–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L218-L219) `ExpenseClaim.on_cancel`

**Tests cited** `TestExpenseClaim.test_expense_claim_gl_entry`, `TestExpenseClaim.test_accounting_dimension_mapping`, `TestExpenseClaim.test_multicurrency_claim`

---

<a id="h-claims-lifecycle-182"></a>

### H-CLAIMS-LIFECYCLE-182 · Credit advance allocations

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For positive sanction credit each nonzero allocation against the comma-joined expense accounts with Employee party. Use the row payment reference for both against and advance voucher pairs, header project and cost center and claim exchange rate. Skip zero allocations.

**Conditions**

- Submission requires a positive sanctioned total for this batch. Cancellation also requires a payable account.
- Skip zero allocations.

**Steps**

1. For positive sanction credit each nonzero allocation against the comma-joined expense accounts with Employee party.
2. Use the row payment reference for both against and advance voucher pairs, header project and cost center and claim exchange rate.
3. Skip zero allocations.

**Edge cases**

- Skip zero allocations.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense and tax accounts | Row advance account | `base_allocated_amount` in company currency and `allocated_amount` in claim account and transaction currency | Reverse by debiting advance. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [expense_claim.py L309–332](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L309-L332) `ExpenseClaim.get_gl_entries`; [expense_claim.py L199–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L199-L200) `ExpenseClaim.on_submit`; [expense_claim.py L218–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L218-L219) `ExpenseClaim.on_cancel`

**Tests cited** `TestExpenseClaim.test_expense_claim_against_fully_paid_advances`, `TestExpenseClaim.test_expense_claim_advance_payment_via_journal_entry`

---

<a id="h-claims-lifecycle-183"></a>

### H-CLAIMS-LIFECYCLE-183 · Debit claim taxes

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For positive sanction include every tax account head against the employee and referencing the claim. Use row dimensions and row cost center and project with header fallback, at claim rate.

**Conditions**

- Submission requires a positive sanctioned total for this batch. Cancellation also requires a payable account.
- Every tax row contributes to the batch.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Tax account head | Payable or advances | `base_tax_amount` in company currency and `tax_amount` in claim account and transaction currency | Reverse by crediting tax. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [expense_claim.py L334–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L334-L334) `ExpenseClaim.get_gl_entries`; [expense_claim.py L379–399](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L379-L399) `ExpenseClaim.add_tax_gl_entries`; [expense_claim.py L199–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L199-L200) `ExpenseClaim.on_submit`; [expense_claim.py L218–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L218-L219) `ExpenseClaim.on_cancel`

**Tests cited** `TestExpenseClaim.test_advance_amount_allocation_against_claim_with_taxes`, `TestExpenseClaim.test_expense_claim_gl_entry`

---

<a id="h-claims-lifecycle-184"></a>

### H-CLAIMS-LIFECYCLE-184 · Book immediate reimbursement

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

Only with positive sanction, immediate payment and nonzero grand total, credit the payment mode’s company account against the employee then debit the employee payable against that account with Employee party and claim reference. Use header project, cost center, dimensions and exchange rate on both legs.

**Conditions**

- Submission requires a positive sanctioned total for this batch. Cancellation also requires a payable account.
- Only with positive sanction, immediate payment and nonzero grand total, credit the payment mode’s company account against the employee then debit the employee payable against that account with Employee party and claim reference.

**Refused when**

- When no default account matches company and payment mode require a mode account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Employee payable | Payment mode bank or cash | `base_grand_total` in company currency and `grand_total` in claim currency on each side | Swap both sides on reversal. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [expense_claim.py L336–377](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L336-L377) `ExpenseClaim.get_gl_entries`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`; [expense_claim.py L199–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L199-L200) `ExpenseClaim.on_submit`; [expense_claim.py L218–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L218-L219) `ExpenseClaim.on_cancel`

**Tests cited** `TestExpenseClaim.test_expense_claim_gl_entry`

---

<a id="h-claims-lifecycle-185"></a>

### H-CLAIMS-LIFECYCLE-185 · Dispatch posting batch

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence medium

For a nonempty forward batch apply the nonlegacy budget check when enabled, add dimension offsets, check accounting period and disabled accounts, distribute cost center allocations, merge similar rows and move negative amounts to opposite sides. For multiple resulting rows create payment ledger effects before saving general ledger entries with outstanding updates enabled. Empty results do nothing. Cancellation instead forwards the batch for reversal.

**Conditions**

- For a nonempty forward batch apply the nonlegacy budget check when enabled, add dimension offsets, check accounting period and disabled accounts, distribute cost center allocations, merge similar rows and move negative amounts to opposite sides.
- For multiple resulting rows create payment ledger effects before saving general ledger entries with outstanding updates enabled.

**Steps**

1. For a nonempty forward batch apply the nonlegacy budget check when enabled, add dimension offsets, check accounting period and disabled accounts, distribute cost center allocations, merge similar rows and move negative amounts to opposite sides.
2. For multiple resulting rows create payment ledger effects before saving general ledger entries with outstanding updates enabled.
3. Empty results do nothing.
4. Cancellation instead forwards the batch for reversal.

**Settings**

- Accounts Settings `use_legacy_budget_controller` defaults off and skips the initial budget check when enabled.

**Refused when**

- A single remaining ledger row fails with a request to check account selection.

**Edge cases**

- For a nonempty forward batch apply the nonlegacy budget check when enabled, add dimension offsets, check accounting period and disabled accounts, distribute cost center allocations, merge similar rows and move negative amounts to opposite sides.
- Empty results do nothing.
- Cancellation instead forwards the batch for reversal.

**Open questions**

- How should the separate budget controller and its policies be implemented for the chosen company?

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L30–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L70) `make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [accounts_settings.json L626–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L626-L632) `<module>`

**Tests cited** `TestExpenseClaim.test_expense_claim_gl_entry`, `TestExpenseClaim.test_rejected_expense_claim`

---

<a id="h-claims-lifecycle-186"></a>

### H-CLAIMS-LIFECYCLE-186 · Reverse claim batch

`posting` · trigger `on_cancel` · applies to Expense Claim · confidence high

With payable account and positive sanction reverse the supplied rows, processing payment ledger cancellation before accounting period, freeze and closing checks. Mutable ledgers mark original voucher entries cancelled when row names are unavailable and mark reversals cancelled. Immutable ledgers retain active rows and post active reversals today. Exchange debit and credit in base, account and transaction currency and insert only where base or account amounts are nonzero.

**Conditions**

- With payable account and positive sanction reverse the supplied rows, processing payment ledger cancellation before accounting period, freeze and closing checks.
- Mutable ledgers mark original voucher entries cancelled when row names are unavailable and mark reversals cancelled.
- Exchange debit and credit in base, account and transaction currency and insert only where base or account amounts are nonzero.

**Steps**

1. With payable account and positive sanction reverse the supplied rows, processing payment ledger cancellation before accounting period, freeze and closing checks.
2. Mutable ledgers mark original voucher entries cancelled when row names are unavailable and mark reversals cancelled.
3. Immutable ledgers retain active rows and post active reversals today.
4. Exchange debit and credit in base, account and transaction currency and insert only where base or account amounts are nonzero.

**Settings**

- Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries` restrict reversal.
- Accounts Settings `enable_immutable_ledger` defaults off and moves reversals to the cancellation date when enabled.

**Refused when**

- On or before the company freeze date reject Administrator and users without the allowed role.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Previous credit accounts | Previous debit accounts | Original amounts in all three currencies | This batch is the reversal. |

**Evidence** [expense_claim.py L218–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L218-L219) `ExpenseClaim.on_cancel`; [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [general_ledger.py L902–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L902-L911) `set_as_cancel`

---

<a id="h-claims-lifecycle-187"></a>

### H-CLAIMS-LIFECYCLE-187 · Accumulate exchange differences

`calculation` · trigger `on_submit` · applies to Expense Claim · confidence high

Without advances return. Start running difference and total at zero. For each advance with truthy rate, base allocation and header base advance total, subtract numeric allocation times numeric advance rate from base allocation and round at `total_exchange_gain_loss` precision before adding to the running difference. Whenever that running value is nonzero persist it on the row and add it to the total. Skipped and zero-result rows are not cleared.

**Conditions**

- Without advances return.
- For each advance with truthy rate, base allocation and header base advance total, subtract numeric allocation times numeric advance rate from base allocation and round at `total_exchange_gain_loss` precision before adding to the running difference.
- Whenever that running value is nonzero persist it on the row and add it to the total.

**Steps**

1. Without advances return.
2. Start running difference and total at zero.
3. For each advance with truthy rate, base allocation and header base advance total, subtract numeric allocation times numeric advance rate from base allocation and round at `total_exchange_gain_loss` precision before adding to the running difference.
4. Whenever that running value is nonzero persist it on the row and add it to the total.
5. Skipped and zero-result rows are not cleared.

**Edge cases**

- Start running difference and total at zero.
- Skipped and zero-result rows are not cleared.

**Porting notes**

- The accumulator is not reset between rows. Earlier differences can be included repeatedly.
- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Total exchange adjustment = sum of successive cumulative rounded differences.

**Evidence** [expense_claim.py L421–439](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L421-L439) `ExpenseClaim.create_exchange_gain_loss_je`

**Tests cited** `TestExpenseClaim.test_advance_claim_multicurrency_gain_loss`, `TestExpenseClaim.test_no_exchange_gain_loss_when_advance_exchange_rate_missing`

---

<a id="h-claims-lifecycle-188"></a>

### H-CLAIMS-LIFECYCLE-188 · Post the exchange journal

`posting` · trigger `on_submit` · applies to Expense Claim · confidence medium

Only for nonzero total persist that total and cached company gain or loss account. Save and submit a system-generated multi-currency Exchange Gain Or Loss journal dated today referencing the claim and first detail on both rows. Use Employee party on payable, rate zero there and one on the exchange account, zero account amounts on both, claim or default cost center, no project or additional dimensions. Show a link afterward.

**Conditions**

- Only for nonzero total persist that total and cached company gain or loss account.

**Steps**

1. Only for nonzero total persist that total and cached company gain or loss account.
2. Save and submit a system-generated multi-currency Exchange Gain Or Loss journal dated today referencing the claim and first detail on both rows.
3. Use Employee party on payable, rate zero there and one on the exchange account, zero account amounts on both, claim or default cost center, no project or additional dimensions.
4. Show a link afterward.

**Settings**

- Company `exchange_gain_loss_account` must be denominated in company currency.

**Refused when**

- When account is absent require a company exchange account.
- For wrong currency require company currency.

**Edge cases**

- Use Employee party on payable, rate zero there and one on the exchange account, zero account amounts on both, claim or default cost center, no project or additional dimensions.

**Open questions**

- Can an external cancellation workflow cancel the journal separately before the claim handler runs?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Exchange account for positive difference, payable for negative | Employee payable for positive difference, exchange account for negative | Absolute difference in company currency | The claim handler detaches references without cancelling the journal. See H-CLAIMS-LIFECYCLE-593. |

**Evidence** [expense_claim.py L440–475](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L440-L475) `ExpenseClaim.create_exchange_gain_loss_je`; [utils.py L2724–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2801) `create_gain_loss_journal`; [expense_claim.py L210–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L210-L225) `ExpenseClaim.on_cancel`; [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1067-L1099) `remove_ref_doc_link_from_jv`

**Tests cited** `TestExpenseClaim.test_advance_claim_multicurrency_gain_loss`, `TestExpenseClaim.test_no_exchange_gain_loss_when_advance_exchange_rate_missing`

---

<a id="h-claims-lifecycle-189"></a>

### H-CLAIMS-LIFECYCLE-189 · Recompute reimbursement

`calculation` · trigger `called-by:update_reimbursed_amount` · applies to Expense Claim · confidence high

If marked paid take grand total directly even on cancellation. Otherwise sum submitted journal account debits minus credits in account currency by reference name and add submitted payment reference allocations with that name and null advance voucher type. Neither query checks reference type. Coerce absent sums to zero, store in memory and database and persist refreshed status.

**Conditions**

- If marked paid take grand total directly even on cancellation.
- Otherwise sum submitted journal account debits minus credits in account currency by reference name and add submitted payment reference allocations with that name and null advance voucher type.

**Steps**

1. If marked paid take grand total directly even on cancellation.
2. Otherwise sum submitted journal account debits minus credits in account currency by reference name and add submitted payment reference allocations with that name and null advance voucher type.
3. Neither query checks reference type.
4. Coerce absent sums to zero, store in memory and database and persist refreshed status.

**Edge cases**

- Otherwise sum submitted journal account debits minus credits in account currency by reference name and add submitted payment reference allocations with that name and null advance voucher type.
- Coerce absent sums to zero, store in memory and database and persist refreshed status.

**Formula**

Reimbursed = immediate grand total or journal net debit + payment allocations.

**Evidence** [expense_claim.py L631–637](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L631-L637) `update_reimbursed_amount`; [expense_claim.py L640–664](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L640-L664) `get_total_reimbursed_amount`

**Tests cited** `TestExpenseClaim.test_expense_claim_status_as_payment_from_journal_entry`, `TestExpenseClaim.test_expense_claim_status_as_payment_from_payment_entry`, `TestExpenseClaim.test_expense_claim_status_as_payment_allocation_using_pr`, `TestExpenseClaim.test_multiple_payment_entries_against_expense`, `TestExpenseClaim.test_expense_claim_status_as_payment_after_unreconciliation`

---

<a id="h-claims-lifecycle-190"></a>

### H-CLAIMS-LIFECYCLE-190 · Claim outstanding balance

`calculation` · trigger `called-by:get_outstanding_amount_for_claim` · applies to Expense Claim · confidence high

Accept a document or look up the four totals by claim name. Numerically coerce each and round only the resulting balance at claim grand total precision without clamping negatives.

**Conditions**

- Numerically coerce each and round only the resulting balance at claim grand total precision without clamping negatives.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Outstanding = sanctioned + taxes − reimbursed − advance total.

**Evidence** [expense_claim.py L667–690](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L667-L690) `get_outstanding_amount_for_claim`

**Tests cited** `TestExpenseClaim.test_multiple_payment_entries_against_expense`

---

<a id="h-claims-lifecycle-191"></a>

### H-CLAIMS-LIFECYCLE-191 · Refresh payment references

`automation` · trigger `on_submit` · applies to Expense Claim · confidence high

Run on submission, cancellation and post-submit update of Journal Entry and Payment Entry and submission of Unreconcile Payment. Skip Payment Entry unless Pay with a party. Inspect journal accounts by `reference_type` or payment references and unreconciliation allocations by `reference_doctype`. For each named Expense Claim reference reload and recompute reimbursement. Only for Payment Entry write resulting claim outstanding to that reference by row name.

**Conditions**

- Skip Payment Entry unless Pay with a party.
- For each named Expense Claim reference reload and recompute reimbursement.
- Only for Payment Entry write resulting claim outstanding to that reference by row name.

**Steps**

1. Run on submission, cancellation and post-submit update of Journal Entry and Payment Entry and submission of Unreconcile Payment.
2. Skip Payment Entry unless Pay with a party.
3. Inspect journal accounts by `reference_type` or payment references and unreconciliation allocations by `reference_doctype`.
4. For each named Expense Claim reference reload and recompute reimbursement.
5. Only for Payment Entry write resulting claim outstanding to that reference by row name.

**Edge cases**

- Skip Payment Entry unless Pay with a party.

**Evidence** [expense_claim.py L930–952](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L930-L952) `update_payment_for_expense_claim`; [expense_claim.py L955–959](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L955-L959) `update_outstanding_amount_in_payment_entry`; [hooks.py L196–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L196-L215) `<module>`

**Tests cited** `TestExpenseClaim.test_expense_claim_status_as_payment_from_journal_entry`, `TestExpenseClaim.test_expense_claim_status_as_payment_from_payment_entry`, `TestExpenseClaim.test_expense_claim_status_as_payment_allocation_using_pr`, `TestExpenseClaim.test_multiple_payment_entries_against_expense`, `TestExpenseClaim.test_expense_claim_status_as_payment_after_unreconciliation`

---

<a id="h-claims-lifecycle-192"></a>

### H-CLAIMS-LIFECYCLE-192 · Limit journal reimbursement

`validation` · trigger `validate` · applies to Expense Claim · confidence high

Skip Exchange Gain Or Loss journals. For each other journal row referencing Expense Claim calculate current outstanding and compare the individual debit only when nonzero. Credits and cumulative debits are not checked here.

**Conditions**

- Skip Exchange Gain Or Loss journals.
- For each other journal row referencing Expense Claim calculate current outstanding and compare the individual debit only when nonzero.

**Steps**

1. Skip Exchange Gain Or Loss journals.
2. For each other journal row referencing Expense Claim calculate current outstanding and compare the individual debit only when nonzero.
3. Credits and cumulative debits are not checked here.

**Refused when**

- If debit exceeds outstanding report row, claim and remaining amount.

**Edge cases**

- Skip Exchange Gain Or Loss journals.

**Evidence** [expense_claim.py L962–975](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L962-L975) `validate_expense_claim_in_jv`; [hooks.py L205–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L205-L205) `<module>`

**Tests cited** `TestExpenseClaim.test_journal_entry_against_expense_claim`

---

<a id="h-claims-lifecycle-193"></a>

### H-CLAIMS-LIFECYCLE-193 · Find candidate advances

`defaulting` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.get_advances` · applies to Expense Claim · confidence high

Parse serialized claims if needed, construct a document, require employee read rights and clear its advance list. Without an identifier select submitted advances for that employee with positive paid excluding Claimed, Returned and Partly Claimed and Returned, matching claim currency if present. With an identifier match only name and employee and separately check currency and account. No explicit order or limit applies. Expand each result into payment rows and return the list.

**Conditions**

- Parse serialized claims if needed, construct a document, require employee read rights and clear its advance list.
- Without an identifier select submitted advances for that employee with positive paid excluding Claimed, Returned and Partly Claimed and Returned, matching claim currency if present.
- With an identifier match only name and employee and separately check currency and account.

**Steps**

1. Parse serialized claims if needed, construct a document, require employee read rights and clear its advance list.
2. Without an identifier select submitted advances for that employee with positive paid excluding Claimed, Returned and Partly Claimed and Returned, matching claim currency if present.
3. With an identifier match only name and employee and separately check currency and account.
4. No explicit order or limit applies.
5. Expand each result into payment rows and return the list.

**Refused when**

- If employee access fails deny the search.

**Edge cases**

- No explicit order or limit applies.

**Evidence** [expense_claim.py L784–824](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L784-L824) `get_advances`

**Tests cited** `TestEmployeeAdvance.test_expense_claim_against_partially_paid_advance`, `TestExpenseClaim.test_other_employee_advances_link_with_claim`, `TestExpenseClaim.test_advance_with_non_receivable_account`, `TestExpenseClaim.test_advance_blocked_after_account_reverted_to_receivable`, `TestExpenseClaim.test_advance_in_different_currency_excluded_from_claim`

---

<a id="h-claims-lifecycle-194"></a>

### H-CLAIMS-LIFECYCLE-194 · Create claim from advance

`defaulting` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.get_expense_claim` · applies to Expense Claim · confidence high

Require advance read access and load by name for string input. Initialize an unsaved claim with advance company, currency and employee and cached company cost center. Use default payable only for company currency, otherwise null. Set `is_paid` from numeric paid truthiness then expand advance payments.

**Conditions**

- Use default payable only for company currency, otherwise null.

**Steps**

1. Require advance read access and load by name for string input.
2. Initialize an unsaved claim with advance company, currency and employee and cached company cost center.
3. Use default payable only for company currency, otherwise null.
4. Set `is_paid` from numeric paid truthiness then expand advance payments.

**Refused when**

- Deny an unreadable advance.

**Edge cases**

- Use default payable only for company currency, otherwise null.

**Evidence** [expense_claim.py L827–848](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L827-L848) `get_expense_claim`

**Tests cited** `TestExpenseClaim.test_expense_claim_against_fully_paid_advances`, `TestExpenseClaim.test_multicurrency_claim`, `TestExpenseClaim.test_expense_claim_advance_payment_via_journal_entry`

---

<a id="h-claims-lifecycle-195"></a>

### H-CLAIMS-LIFECYCLE-195 · Resolve company payable

`defaulting` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.get_default_payable_account` · applies to Expense Claim · confidence high

Require company read permission. Return the cached expense payable or fall back to cached payroll payable, possibly empty.

**Conditions**

- The caller has read access to the company.

**Settings**

- Company `default_expense_claim_payable_account` precedes `default_payroll_payable_account`.

**Refused when**

- Without company read rights deny the lookup.

**Edge cases**

- Return the cached expense payable or fall back to cached payroll payable, possibly empty.

**Evidence** [expense_claim.py L851–856](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L851-L856) `get_default_payable_account`

---

<a id="h-claims-lifecycle-196"></a>

### H-CLAIMS-LIFECYCLE-196 · Match payments to old claims

`calculation` · trigger `called-by:get_advances` · applies to Expense Claim · confidence high

Find all positive Submit advance ledger events for the claim company against the given Employee Advance. Exclude delinked rows. Return without rows if none, otherwise sort by creation ascending. Join submitted Approved claims to allocations for this advance with matching payment numbers or blank or null references. Sum allocations by reference type and name and separately pool all unnamed totals.

**Conditions**

- Return without rows if none, otherwise sort by creation ascending.

**Steps**

1. Find all positive Submit advance ledger events for the claim company against the given Employee Advance.
2. Exclude delinked rows.
3. Return without rows if none, otherwise sort by creation ascending.
4. Join submitted Approved claims to allocations for this advance with matching payment numbers or blank or null references.
5. Sum allocations by reference type and name and separately pool all unnamed totals.

**Edge cases**

- Return without rows if none, otherwise sort by creation ascending.

**Formula**

Legacy pool = sum of grouped amounts with no reference name.

**Evidence** [expense_claim.py L859–898](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L859-L898) `get_expense_claim_advances`

**Tests cited** `TestExpenseClaim.test_expense_claim_advance_payment_via_journal_entry`, `TestExpenseClaim.test_unclaimed_amount_of_advances_paid_in_one_journal_entry`, `TestExpenseClaim.test_unreferenced_advance_claim`, `TestExpenseClaim.test_unreferenced_claims_across_payments`

---

<a id="h-claims-lifecycle-197"></a>

### H-CLAIMS-LIFECYCLE-197 · Consume legacy claims oldest first

`calculation` · trigger `called-by:get_advances` · applies to Expense Claim · confidence high

For each payment get numeric paid and claims for its voucher pair or zero. Consume the smaller of paid less referenced claims and remaining unnamed pool. Reduce the pool and compute unclaimed before returns. Append even exhausted payments with advance account, identifier, posting date, paid and base paid, unclaimed, allocation, full advance return amount, payment rate, type and number. The same return is deducted on each payment without a floor.

**Conditions**

- For each payment get numeric paid and claims for its voucher pair or zero.
- Reduce the pool and compute unclaimed before returns.
- The same return is deducted on each payment without a floor.

**Steps**

1. For each payment get numeric paid and claims for its voucher pair or zero.
2. Consume the smaller of paid less referenced claims and remaining unnamed pool.
3. Reduce the pool and compute unclaimed before returns.
4. Append even exhausted payments with advance account, identifier, posting date, paid and base paid, unclaimed, allocation, full advance return amount, payment rate, type and number.
5. The same return is deducted on each payment without a floor.

**Edge cases**

- For each payment get numeric paid and claims for its voucher pair or zero.

**Formula**

Unclaimed = paid − referenced claims − consumed legacy share. Allocation = unclaimed − returned.

**Evidence** [expense_claim.py L900–927](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L900-L927) `get_expense_claim_advances`

**Tests cited** `TestExpenseClaim.test_expense_claim_with_deducted_returned_advance`, `TestExpenseClaim.test_unclaimed_amount_of_advances_paid_in_one_journal_entry`, `TestExpenseClaim.test_unreferenced_advance_claim`, `TestExpenseClaim.test_unreferenced_claims_across_payments`

---

<a id="h-claims-lifecycle-198"></a>

### H-CLAIMS-LIFECYCLE-198 · Calculate available allocation

`calculation` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.get_allocation_amount` · applies to Expense Claim · confidence high

Prefer non-null unclaimed and returned inputs even when paid and claimed are also supplied. Otherwise require non-null paid, claimed and returned. Coerce numerically with no precision or positivity limit.

**Conditions**

- Prefer non-null unclaimed and returned inputs even when paid and claimed are also supplied.
- Otherwise require non-null paid, claimed and returned.

**Steps**

1. Prefer non-null unclaimed and returned inputs even when paid and claimed are also supplied.
2. Otherwise require non-null paid, claimed and returned.
3. Coerce numerically with no precision or positivity limit.

**Refused when**

- For neither complete combination reject insufficient parameters.

**Edge cases**

- Otherwise require non-null paid, claimed and returned.
- Coerce numerically with no precision or positivity limit.

**Formula**

Allocation = unclaimed − returned or paid − (claimed + returned).

**Evidence** [expense_claim.py L992–1004](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L992-L1004) `get_allocation_amount`

**Tests cited** `TestExpenseClaim.test_expense_claim_with_deducted_returned_advance`

---

<a id="h-claims-lifecycle-199"></a>

### H-CLAIMS-LIFECYCLE-199 · Map delivery trip

`integration` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.make_expense_claim_for_delivery_trip` · applies to Expense Claim · confidence high

Map a Delivery Trip into a new or supplied Expense Claim with source name as `delivery_trip` and return it without explicit source status conditions. Apply the shared mapping and permission rules in [H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576) through [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578).

**Conditions**

- Map a Delivery Trip into a new or supplied Expense Claim with source name as `delivery_trip` and return it without explicit source status conditions.
- The user must be able to read the source and create the target.

**Refused when**

- Deny mapping when source read permission is missing.
- Deny mapping when target creation permission is missing.

**Evidence** [expense_claim.py L978–989](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L978-L989) `make_expense_claim_for_delivery_trip`; [mapper.py L92–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L105) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`

**Tests cited** `TestExpenseClaim.test_expense_claim_against_delivery_trip`

---

<a id="h-claims-lifecycle-200"></a>

### H-CLAIMS-LIFECYCLE-200 · Claim navigation

`integration` · trigger `called-by:get_data` · applies to Expense Claim · confidence high

Use `reference_name` for payment and journal links and resolve Employee Advance internally from `employee_advance` on advances.

**Evidence** [expense_claim_dashboard.py L4–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim_dashboard.py#L4-L12) `get_data`

---

<a id="h-claims-lifecycle-201"></a>

### H-CLAIMS-LIFECYCLE-201 · Match expense mapping company

`validation` · trigger `validate` · applies to Expense Claim Type · confidence high

First check each mapped account’s stored company against the company on its row. Require exact equality.

**Conditions**

- The company on each account must match its row.

**Refused when**

- On mismatch identify the incompatible account and company.

**Evidence** [expense_claim_type.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L11-L12) `ExpenseClaimType.validate`; [expense_claim_type.py L24–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L24-L32) `ExpenseClaimType.validate_accounts`

---

<a id="h-claims-lifecycle-202"></a>

### H-CLAIMS-LIFECYCLE-202 · Unique company mapping

`validation` · trigger `validate` · applies to Expense Claim Type · confidence high

After account checks compare company count with distinct company count across the mapping table.

**Conditions**

- After account checks compare company count with distinct company count across the mapping table.

**Refused when**

- When counts differ reject repeated companies.

**Evidence** [expense_claim_type.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L13-L13) `ExpenseClaimType.validate`; [expense_claim_type.py L15–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L15-L22) `ExpenseClaimType.validate_repeating_companies`

---

<a id="h-claims-lifecycle-203"></a>

### H-CLAIMS-LIFECYCLE-203 · Filter claim links

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

Offer submitted positive-paid advances of the employee and currency excluding Claimed, Returned and Partly Claimed and Returned. Restrict taxes to company accounts of type Tax, Chargeable, Income Account or Expenses Included In Valuation. Restrict payable to non-group company Balance Sheet Payable accounts in claim currency, task to project and department to company. A selected mode restricts bank or cash to non-group company accounts in claim currency matching that mode type.

**Conditions**

- Advance eligibility requires submission, positive payment, matching employee and currency and a status outside the excluded set.
- The selected payment mode determines the bank or cash filter.

**Steps**

1. Offer submitted positive-paid advances of the employee and currency excluding Claimed, Returned and Partly Claimed and Returned.
2. Restrict taxes to company accounts of type Tax, Chargeable, Income Account or Expenses Included In Valuation.
3. Restrict payable to non-group company Balance Sheet Payable accounts in claim currency, task to project and department to company.
4. A selected mode restricts bank or cash to non-group company accounts in claim currency matching that mode type.

**Evidence** [expense_claim.js L8–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L8-L19) `<module>`; [expense_claim.js L31–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L31-L76) `<module>`; [expense_claim.js L488–504](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L488-L504) `<module>`

---

<a id="h-claims-lifecycle-204"></a>

### H-CLAIMS-LIFECYCLE-204 · Search claim employees

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

Search noncancelled Active or Suspended employees by substring in search key or returned fields with request filters and permission matches. Omit permission matches only for the Employee bypass flag with selection rights for select-only users or read rights otherwise. Order by match position in identifier then name using 99999 for misses, descending index then identifier and employee name, with requested offset and page size.

**Conditions**

- Omit permission matches only for the Employee bypass flag with selection rights for select-only users or read rights otherwise.

**Steps**

1. Search noncancelled Active or Suspended employees by substring in search key or returned fields with request filters and permission matches.
2. Omit permission matches only for the Employee bypass flag with selection rights for select-only users or read rights otherwise.
3. Order by match position in identifier then name using 99999 for misses, descending index then identifier and employee name, with requested offset and page size.

**Edge cases**

- Omit permission matches only for the Employee bypass flag with selection rights for select-only users or read rights otherwise.

**Evidence** [expense_claim.js L64–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L64-L68) `<module>`; [queries.py L30–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L30-L74) `employee_query`

---

<a id="h-claims-lifecycle-205"></a>

### H-CLAIMS-LIFECYCLE-205 · Offer authorized approvers

`permission` · trigger `client` · applies to Expense Claim · confidence high

Require a valid employee. Include the employee’s enabled direct expense approver irrespective of search, then enabled expense approvers matching user identifier substring from enabled enclosing departments including self ordered by descending left boundary. Return a distinct unordered set of user, first and last names without pagination. Permit the employee user, Employee readers, any directly named leave, expense or shift approver or any returned approver.

**Conditions**

- Return a distinct unordered set of user, first and last names without pagination.

**Refused when**

- Without employee require selection.
- For missing employee report unknown employee.
- Deny callers outside the authorized groups.
- If none found require configuring employee or applicable department approvers.

**Evidence** [expense_claim.js L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L21-L29) `<module>`; [department_approver.py L18–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L18-L41) `get_approvers`; [department_approver.py L45–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L45-L60) `get_approvers`; [department_approver.py L69–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L69-L74) `get_approvers`; [department_approver.py L88–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L88-L125) `get_approvers`; [department_approver.py L128–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L128-L137) `validate_approver_access`

---

<a id="h-claims-lifecycle-206"></a>

### H-CLAIMS-LIFECYCLE-206 · Initialize form and restrict self approval

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

Set up dimension filters on load. Drafts request mandatory approval and require an approver on a positive response. Refresh caches the integer currency switch once, requires mode exactly when immediate payment is selected and fills only new blank employee and payable fields from session-linked Employee and company default respectively. Payable requires company and a still empty field on response. On clean drafts without workflow, if prevention is exposed and current employee matches, make status read-only, replace primary action with Save and hide form message.

**Conditions**

- Refresh caches the integer currency switch once, requires mode exactly when immediate payment is selected and fills only new blank employee and payable fields from session-linked Employee and company default respectively.
- Payable requires company and a still empty field on response.
- On clean drafts without workflow, if prevention is exposed and current employee matches, make status read-only, replace primary action with Save and hide form message.

**Steps**

1. Set up dimension filters on load.
2. Drafts request mandatory approval and require an approver on a positive response.
3. Refresh caches the integer currency switch once, requires mode exactly when immediate payment is selected and fills only new blank employee and payable fields from session-linked Employee and company default respectively.
4. Payable requires company and a still empty field on response.
5. On clean drafts without workflow, if prevention is exposed and current employee matches, make status read-only, replace primary action with Save and hide form message.

**Settings**

- HR Settings `expense_approver_mandatory_in_expense_claim` controls required approval and `enable_multi_currency_expense_claim` controls currency fields.

**Edge cases**

- Payable requires company and a still empty field on response.

**Evidence** [expense_claim.js L83–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L83-L115) `<module>`; [expense_claim.js L448–478](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L448-L478) `<module>`; [expense_claim.js L560–581](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L560-L581) `<module>`; [index.js L21–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L21-L27) `<module>`; [leave_application.py L1512–1519](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1512-L1519) `get_mandatory_approval`

---

<a id="h-claims-lifecycle-207"></a>

### H-CLAIMS-LIFECYCLE-207 · Expose payment and ledger actions

`integration` · trigger `client` · applies to Expense Claim · confidence high

Offer mapped payment by type and name only on submitted claims with status other than Paid and approval other than Rejected and with payment create rights. Show exchange journal list by voucher type and claim reference for truthy advance table and nonzero exchange total. Non-drafts without rejection get ungrouped General Ledger by claim and company from posting through modification day including cancelled entries only for cancellation. Saved submitted claims with integer reimbursement above zero and payment read permission link all employee payments for that company.

**Conditions**

- Offer mapped payment by type and name only on submitted claims with status other than Paid and approval other than Rejected and with payment create rights.
- Non-drafts without rejection get ungrouped General Ledger by claim and company from posting through modification day including cancelled entries only for cancellation.

**Steps**

1. Offer mapped payment by type and name only on submitted claims with status other than Paid and approval other than Rejected and with payment create rights.
2. Show exchange journal list by voucher type and claim reference for truthy advance table and nonzero exchange total.
3. Non-drafts without rejection get ungrouped General Ledger by claim and company from posting through modification day including cancelled entries only for cancellation.
4. Saved submitted claims with integer reimbursement above zero and payment read permission link all employee payments for that company.

**Edge cases**

- Saved submitted claims with integer reimbursement above zero and payment read permission link all employee payments for that company.

**Evidence** [expense_claim.js L117–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L117-L149) `<module>`; [expense_claim.js L300–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L300-L341) `<module>`; [expense_claim.js L406–418](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L406-L418) `<module>`

---

<a id="h-claims-lifecycle-208"></a>

### H-CLAIMS-LIFECYCLE-208 · Display currency controls

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

When multi-currency is disabled hide currency controls, child base fields and advance rate. On drafts set known company or default-company currency and force rate one. Refresh and currency changes label transaction fields in claim currency and base fields in company currency. Show base header totals only when currencies differ.

**Conditions**

- When multi-currency is disabled hide currency controls, child base fields and advance rate.
- Show base header totals only when currencies differ.

**Steps**

1. When multi-currency is disabled hide currency controls, child base fields and advance rate.
2. On drafts set known company or default-company currency and force rate one.
3. Refresh and currency changes label transaction fields in claim currency and base fields in company currency.
4. Show base header totals only when currencies differ.

**Evidence** [expense_claim.js L131–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L131-L136) `<module>`; [expense_claim.js L157–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L157-L197) `<module>`; [expense_claim.js L235–298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L235-L298) `<module>`

---

<a id="h-claims-lifecycle-209"></a>

### H-CLAIMS-LIFECYCLE-209 · Select conversion rate

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

On new form refresh or currency change skip absent currency. For matching company or default-company currency set one and hide rate and description. Otherwise show and store the numeric result for claim to company currency without passing a date or buying side. Select the latest direct stored rate through lookup day then descending name, limited to one, otherwise reciprocal of truthy reverse rate. If still missing and Currency Exchange Settings disables retrieval return zero.

**Conditions**

- On new form refresh or currency change skip absent currency.
- Otherwise show and store the numeric result for claim to company currency without passing a date or buying side.
- Select the latest direct stored rate through lookup day then descending name, limited to one, otherwise reciprocal of truthy reverse rate.
- If still missing and Currency Exchange Settings disables retrieval return zero.

**Steps**

1. On new form refresh or currency change skip absent currency.
2. For matching company or default-company currency set one and hide rate and description.
3. Otherwise show and store the numeric result for claim to company currency without passing a date or buying side.
4. Select the latest direct stored rate through lookup day then descending name, limited to one, otherwise reciprocal of truthy reverse rate.
5. If still missing and Currency Exchange Settings disables retrieval return zero.

**Settings**

- Unless Accounts Settings `allow_stale` is enabled require dates strictly later than lookup day minus `stale_days`.

**Refused when**

- Reject nonexistent or non-string currency codes.
- Reject invalid lookup dates.

**Edge cases**

- On new form refresh or currency change skip absent currency.
- Otherwise show and store the numeric result for claim to company currency without passing a date or buying side.
- Select the latest direct stored rate through lookup day then descending name, limited to one, otherwise reciprocal of truthy reverse rate.
- If still missing and Currency Exchange Settings disables retrieval return zero.

**Evidence** [expense_claim.js L134–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L134-L136) `<module>`; [expense_claim.js L157–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L157-L161) `<module>`; [expense_claim.js L200–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L200-L233) `<module>`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [utils.py L101–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L137) `get_exchange_rate`

---

<a id="h-claims-lifecycle-210"></a>

### H-CLAIMS-LIFECYCLE-210 · Fallback currency quotation

`calculation` · trigger `client` · applies to Expense Claim · confidence high

When pegging is enabled and both currencies pegged use destination ratio divided by source ratio times the recursively obtained base rate or one for equal bases. For direct source peg use its ratio and direct destination peg its reciprocal. Otherwise use cache by date and pair or fetch configured endpoint using underlying currencies, parameters and result path, timeout default 10 seconds. Require nonboolean positive finite fetched rate and cache for 21600 seconds. Recheck positivity and finiteness then multiply by applicable destination ratio and divide by applicable source ratio. Log other failures, request manual entry and return zero.

**Conditions**

- When pegging is enabled and both currencies pegged use destination ratio divided by source ratio times the recursively obtained base rate or one for equal bases.
- Otherwise use cache by date and pair or fetch configured endpoint using underlying currencies, parameters and result path, timeout default 10 seconds.

**Steps**

1. When pegging is enabled and both currencies pegged use destination ratio divided by source ratio times the recursively obtained base rate or one for equal bases.
2. For direct source peg use its ratio and direct destination peg its reciprocal.
3. Otherwise use cache by date and pair or fetch configured endpoint using underlying currencies, parameters and result path, timeout default 10 seconds.
4. Require nonboolean positive finite fetched rate and cache for 21600 seconds.
5. Recheck positivity and finiteness then multiply by applicable destination ratio and divide by applicable source ratio.
6. Log other failures, request manual entry and return zero.

**Settings**

- Accounts Settings `allow_pegged_currencies_exchange_rates` enables pegging.

**Refused when**

- On cache miss deny external lookup to non-system users.

**Edge cases**

- Otherwise use cache by date and pair or fetch configured endpoint using underlying currencies, parameters and result path, timeout default 10 seconds.
- Log other failures, request manual entry and return zero.

**Formula**

Cross rate = destination peg ratio × base quote / source peg ratio.

**Evidence** [expense_claim.js L209–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L209-L225) `<module>`; [utils.py L21–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L21-L32) `get_pegged_currencies`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [utils.py L139–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L139-L210) `get_exchange_rate`

---

<a id="h-claims-lifecycle-211"></a>

### H-CLAIMS-LIFECYCLE-211 · Recalculate browser totals

`calculation` · trigger `client` · applies to Expense Claim · confidence high

On validation sum row amounts and sanctions directly then round each total at its field precision. Convert row amounts, sanctions and allocations at claim rate and unclaimed at advance rate. The separate grand total calculation writes numeric sanctioned plus taxes less advances then converts all five header totals. Browser conversion rounds source at field precision before multiplication and result at base precision, defaulting an undefined rate to header rate.

**Conditions**

- Browser conversion rounds source at field precision before multiplication and result at base precision, defaulting an undefined rate to header rate.

**Steps**

1. On validation sum row amounts and sanctions directly then round each total at its field precision.
2. Convert row amounts, sanctions and allocations at claim rate and unclaimed at advance rate.
3. The separate grand total calculation writes numeric sanctioned plus taxes less advances then converts all five header totals.
4. Browser conversion rounds source at field precision before multiplication and result at base precision, defaulting an undefined rate to header rate.

**Formula**

Base = round(round(source, source digits) × rate, base digits).

**Evidence** [expense_claim.js L152–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L152-L155) `<module>`; [expense_claim.js L343–384](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L343-L384) `<module>`; [expense_claim.js L731–738](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L731-L738) `<module>`

---

<a id="h-claims-lifecycle-212"></a>

### H-CLAIMS-LIFECYCLE-212 · Round browser monetary values

`calculation` · trigger `client` · applies to Expense Claim · confidence high

Null or empty becomes zero. For text strip a nonnumeric space prefix by keeping the last part, normalize grouping and decimal separators, parse floating prefix or zero. With field precision scale magnitude by ten to that precision. Legacy fixes eight decimals before nearest rounding with half to even at zero precision and up otherwise. Modern banker uses nearest even for ties within epsilon strictly when epsilon below half, otherwise exact halves. Commercial adds epsilon before nearest magnitude rounding unless epsilon reaches a quarter. Restore sign and scale.

**Conditions**

- Legacy fixes eight decimals before nearest rounding with half to even at zero precision and up otherwise.
- Modern banker uses nearest even for ties within epsilon strictly when epsilon below half, otherwise exact halves.
- Commercial adds epsilon before nearest magnitude rounding unless epsilon reaches a quarter.

**Steps**

1. Null or empty becomes zero.
2. For text strip a nonnumeric space prefix by keeping the last part, normalize grouping and decimal separators, parse floating prefix or zero.
3. With field precision scale magnitude by ten to that precision.
4. Legacy fixes eight decimals before nearest rounding with half to even at zero precision and up otherwise.
5. Modern banker uses nearest even for ties within epsilon strictly when epsilon below half, otherwise exact halves.
6. Commercial adds epsilon before nearest magnitude rounding unless epsilon reaches a quarter.
7. Restore sign and scale.

**Settings**

- Boot `rounding_method` defaults to legacy banker rounding.

**Refused when**

- An unsupported method raises a rounding error.

**Edge cases**

- Null or empty becomes zero.
- For text strip a nonnumeric space prefix by keeping the last part, normalize grouping and decimal separators, parse floating prefix or zero.
- Legacy fixes eight decimals before nearest rounding with half to even at zero precision and up otherwise.
- Modern banker uses nearest even for ties within epsilon strictly when epsilon below half, otherwise exact halves.

**Formula**

Epsilon = 2 ^ (binary logarithm of scaled magnitude − 52).

**Evidence** [expense_claim.js L731–738](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L731-L738) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L208–264](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L264) `<module>`; [number_format.js L272–280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L280) `<module>`

---

<a id="h-claims-lifecycle-213"></a>

### H-CLAIMS-LIFECYCLE-213 · Allocate in display order

`calculation` · trigger `client` · applies to Expense Claim · confidence high

When grand total changes or the server tax call for nonempty taxes returns, start with numeric sanction plus taxes. In table order take each unclaimed less returned if it fits, otherwise use the remainder and set remainder to zero. Write allocations and base equivalents and refresh rows without flooring negative capacity.

**Conditions**

- When grand total changes or the server tax call for nonempty taxes returns, start with numeric sanction plus taxes.
- In table order take each unclaimed less returned if it fits, otherwise use the remainder and set remainder to zero.
- Write allocations and base equivalents and refresh rows without flooring negative capacity.

**Steps**

1. When grand total changes or the server tax call for nonempty taxes returns, start with numeric sanction plus taxes.
2. In table order take each unclaimed less returned if it fits, otherwise use the remainder and set remainder to zero.
3. Write allocations and base equivalents and refresh rows without flooring negative capacity.

**Edge cases**

- In table order take each unclaimed less returned if it fits, otherwise use the remainder and set remainder to zero.
- Write allocations and base equivalents and refresh rows without flooring negative capacity.

**Formula**

Allocation = minimum(remaining, unclaimed − returned).

**Evidence** [expense_claim.js L386–405](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L386-L405) `<module>`; [expense_claim.js L514–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L514-L525) `<module>`

---

<a id="h-claims-lifecycle-214"></a>

### H-CLAIMS-LIFECYCLE-214 · Reset company dependent accounts

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

On company change update dimensions, attempt new-form payable default and reset domestic currency only with the currency switch equal to zero. Fetch mapped account and company cost center per typed expense and overwrite both on a result.

**Conditions**

- On company change update dimensions, attempt new-form payable default and reset domestic currency only with the currency switch equal to zero.

**Edge cases**

- On company change update dimensions, attempt new-form payable default and reset domestic currency only with the currency switch equal to zero.

**Porting notes**

- The loop uses one shared variable for asynchronous callbacks, so replies can overwrite the last row.

**Evidence** [expense_claim.js L420–446](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L420-L446) `<module>`; [expense_claim.js L456–469](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L456-L469) `<module>`

---

<a id="h-claims-lifecycle-215"></a>

### H-CLAIMS-LIFECYCLE-215 · Reload advances for employee

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

When employee changes to a nonempty value call the candidate search and clear advances on response. Copy every returned advance identifier, date, account, paid, unclaimed, numeric return, allocation, rate and reference pair. Clearing employee alone does not clear rows here.

**Conditions**

- When employee changes to a nonempty value call the candidate search and clear advances on response.

**Steps**

1. When employee changes to a nonempty value call the candidate search and clear advances on response.
2. Copy every returned advance identifier, date, account, paid, unclaimed, numeric return, allocation, rate and reference pair.
3. Clearing employee alone does not clear rows here.

**Evidence** [expense_claim.js L480–485](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L480-L485) `<module>`; [expense_claim.js L527–559](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L527-L559) `<module>`

---

<a id="h-claims-lifecycle-216"></a>

### H-CLAIMS-LIFECYCLE-216 · Initialize expense type

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

Without company clear the expense type and stop. Skip empty types. Fetch a type description only for a blank description and apply a nonempty result. Independently replace account and cost center from company mapping.

**Conditions**

- Without company clear the expense type and stop.
- Skip empty types.
- Fetch a type description only for a blank description and apply a nonempty result.

**Steps**

1. Without company clear the expense type and stop.
2. Skip empty types.
3. Fetch a type description only for a blank description and apply a nonempty result.
4. Independently replace account and cost center from company mapping.

**Refused when**

- For a missing company prompt the user to select it first.

**Edge cases**

- Skip empty types.

**Evidence** [expense_claim.js L584–620](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L584-L620) `<module>`

---

<a id="h-claims-lifecycle-217"></a>

### H-CLAIMS-LIFECYCLE-217 · React to expense edits

`automation` · trigger `client` · applies to Expense Claim · confidence high

An amount edit sets sanction equal to amount and converts both. Sanction changes trigger totals, tax request, grand total and base sanction conversion. A nonempty row cost center fills other blank row centers. Header center changes and form validation fill only missing row centers from header.

**Conditions**

- Header center changes and form validation fill only missing row centers from header.

**Steps**

1. An amount edit sets sanction equal to amount and converts both.
2. Sanction changes trigger totals, tax request, grand total and base sanction conversion.
3. A nonempty row cost center fills other blank row centers.
4. Header center changes and form validation fill only missing row centers from header.

**Edge cases**

- Header center changes and form validation fill only missing row centers from header.

**Evidence** [expense_claim.js L152–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L152-L155) `<module>`; [expense_claim.js L484–486](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L484-L486) `<module>`; [expense_claim.js L506–512](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L506-L512) `<module>`; [expense_claim.js L622–638](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L622-L638) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`

---

<a id="h-claims-lifecycle-218"></a>

### H-CLAIMS-LIFECYCLE-218 · Select one advance manually

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

Without employee clear all rows and trigger grand total. Otherwise fetch that advance and use only the first payment result for identifier, date, account, paid, unclaimed, numeric return and allocation, rate and references. Convert paid and unclaimed at returned rate and allocation at claim rate. On failure remove the grid row or clear its link and refresh if not found. The request path returns before the final total trigger.

**Conditions**

- Without employee clear all rows and trigger grand total.
- Otherwise fetch that advance and use only the first payment result for identifier, date, account, paid, unclaimed, numeric return and allocation, rate and references.
- On failure remove the grid row or clear its link and refresh if not found.
- The request path returns before the final total trigger.

**Steps**

1. Without employee clear all rows and trigger grand total.
2. Otherwise fetch that advance and use only the first payment result for identifier, date, account, paid, unclaimed, numeric return and allocation, rate and references.
3. Convert paid and unclaimed at returned rate and allocation at claim rate.
4. On failure remove the grid row or clear its link and refresh if not found.
5. The request path returns before the final total trigger.

**Refused when**

- Without employee ask for selection.
- An empty result removes the row, invalidates the form and reports wrong ownership.

**Edge cases**

- Otherwise fetch that advance and use only the first payment result for identifier, date, account, paid, unclaimed, numeric return and allocation, rate and references.

**Evidence** [expense_claim.js L640–691](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L640-L691) `<module>`; [expense_claim.js L740–749](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L740-L749) `<module>`

---

<a id="h-claims-lifecycle-219"></a>

### H-CLAIMS-LIFECYCLE-219 · React to tax edits

`calculation` · trigger `client` · applies to Expense Claim · confidence high

When account is present and description blank remove the last spaced-hyphen segment from the account for description. Rate changes overwrite tax only when the child amount field is false. Rate and tax edits compute row total as numeric sanction plus tax, sum raw taxes from zero, convert each tax and total and refresh grand total.

**Conditions**

- When account is present and description blank remove the last spaced-hyphen segment from the account for description.
- Rate changes overwrite tax only when the child amount field is false.

**Steps**

1. When account is present and description blank remove the last spaced-hyphen segment from the account for description.
2. Rate changes overwrite tax only when the child amount field is false.
3. Rate and tax edits compute row total as numeric sanction plus tax, sum raw taxes from zero, convert each tax and total and refresh grand total.

**Edge cases**

- Rate and tax edits compute row total as numeric sanction plus tax, sum raw taxes from zero, convert each tax and total and refresh grand total.

**Formula**

Tax = numeric sanctioned total × numeric rate / 100.

**Evidence** [expense_claim.js L693–729](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L693-L729) `<module>`

---

<a id="h-claims-lifecycle-220"></a>

### H-CLAIMS-LIFECYCLE-220 · Filter mapping accounts

`defaulting` · trigger `client` · applies to Expense Claim Type · confidence high

Offer only non-group accounts of the row company, with Asset root for a deferred expense account and Expense otherwise.

**Conditions**

- Offer only non-group accounts of the row company, with Asset root for a deferred expense account and Expense otherwise.

**Edge cases**

- Offer only non-group accounts of the row company, with Asset root for a deferred expense account and Expense otherwise.

**Evidence** [expense_claim_type.js L4–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.js#L4-L21) `<module>`

---

<a id="h-claims-lifecycle-221"></a>

### H-CLAIMS-LIFECYCLE-221 · Start final settlement

`validation` · trigger `validate` · applies to Full and Final Statement · confidence high

Before insert initialize Unpaid and load outstanding items. Validation first requires the statement relieving date, then fills empty assets, computes recovery cost and updates both totals.

**Conditions**

- Before insert initialize Unpaid and load outstanding items.
- Validation first requires the statement relieving date, then fills empty assets, computes recovery cost and updates both totals.

**Refused when**

- When the date is missing request a relieving date for the linked employee.

**Edge cases**

- Validation first requires the statement relieving date, then fills empty assets, computes recovery cost and updates both totals.

**Evidence** [full_and_final_statement.py L16–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L16-L18) `FullandFinalStatement.before_insert`; [full_and_final_statement.py L20–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L20-L24) `FullandFinalStatement.validate`; [full_and_final_statement.py L41–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L41-L49) `FullandFinalStatement.validate_relieving_date`

**Tests cited** `TestFullandFinalStatement.test_check_bootstraped_data_asset_movement_and_jv_creation`

---

<a id="h-claims-lifecycle-222"></a>

### H-CLAIMS-LIFECYCLE-222 · Load outstanding components

`defaulting` · trigger `api:hrms.hr.doctype.full_and_final_statement.full_and_final_statement.FullandFinalStatement.get_outstanding_statements` · applies to Full and Final Statement · confidence high

Require a relieving date. Only when payables are empty append withheld salary slips then missing payable components. Always reconcile employee advances then create missing receivable components and populate assets if empty. Existing payable rows suppress all payable preparation.

**Conditions**

- Only when payables are empty append withheld salary slips then missing payable components.
- Always reconcile employee advances then create missing receivable components and populate assets if empty.

**Steps**

1. Require a relieving date.
2. Only when payables are empty append withheld salary slips then missing payable components.
3. Always reconcile employee advances then create missing receivable components and populate assets if empty.
4. Existing payable rows suppress all payable preparation.

**Refused when**

- Without relieving date stop and direct the user to Employee.

**Edge cases**

- Only when payables are empty append withheld salary slips then missing payable components.
- Always reconcile employee advances then create missing receivable components and populate assets if empty.

**Evidence** [full_and_final_statement.py L75–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L75-L88) `FullandFinalStatement.get_outstanding_statements`

**Tests cited** `TestFullandFinalStatement.test_check_bootstraped_data_asset_movement_and_jv_creation`, `TestFullandFinalStatement.test_employee_advance_added_after_bootstrap`

---

<a id="h-claims-lifecycle-223"></a>

### H-CLAIMS-LIFECYCLE-223 · Bring in withheld pay

`defaulting` · trigger `called-by:get_outstanding_statements` · applies to Full and Final Statement · confidence high

When initializing empty payables take every noncancelled Withheld Salary Slip for the employee without date or company restriction. Append one Unsettled Salary Slip payable per match referencing its name with net pay and `paid_via_salary_slip` enabled.

**Conditions**

- When initializing empty payables take every noncancelled Withheld Salary Slip for the employee without date or company restriction.

**Edge cases**

- When initializing empty payables take every noncancelled Withheld Salary Slip for the employee without date or company restriction.

**Evidence** [full_and_final_statement.py L82–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L82-L85) `FullandFinalStatement.get_outstanding_statements`; [full_and_final_statement.py L117–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L117-L139) `FullandFinalStatement.add_withheld_salary_slips`

---

<a id="h-claims-lifecycle-224"></a>

### H-CLAIMS-LIFECYCLE-224 · Create missing placeholders

`defaulting` · trigger `called-by:get_outstanding_statements` · applies to Full and Final Statement · confidence high

Skip components already represented in the target table. Append Unsettled rows for Gratuity, Expense Claim, Bonus then Leave Encashment on payable initialization and Employee Advance then Loan on the receivable side. Use the component as reference type except Bonus uses Additional Salary. Loan requires installed lending.

**Conditions**

- Skip components already represented in the target table.
- Use the component as reference type except Bonus uses Additional Salary.
- Loan requires installed lending.

**Steps**

1. Skip components already represented in the target table.
2. Append Unsettled rows for Gratuity, Expense Claim, Bonus then Leave Encashment on payable initialization and Employee Advance then Loan on the receivable side.
3. Use the component as reference type except Bonus uses Additional Salary.
4. Loan requires installed lending.

**Settings**

- Installed lending adds Loan.

**Edge cases**

- Skip components already represented in the target table.

**Evidence** [full_and_final_statement.py L84–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L84-L87) `FullandFinalStatement.get_outstanding_statements`; [full_and_final_statement.py L195–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L195-L209) `FullandFinalStatement.create_component_row`; [full_and_final_statement.py L211–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L211-L217) `FullandFinalStatement.get_payable_component`; [full_and_final_statement.py L219–223](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L219-L223) `FullandFinalStatement.get_receivable_component`

**Tests cited** `TestFullandFinalStatement.test_check_bootstraped_data_asset_movement_and_jv_creation`, `TestFullandFinalStatement.test_employee_advance_rows_follow_employee_change`

---

<a id="h-claims-lifecycle-225"></a>

### H-CLAIMS-LIFECYCLE-225 · Select recoverable advances

`calculation` · trigger `called-by:get_outstanding_statements` · applies to Full and Final Statement · confidence high

For all submitted advances of the employee compute numeric paid less claimed less returned with no currency or date filter. Keep only positive balances keyed by name. Preserve non-advance receivables and those referencing these balances. Retain blank advance placeholders only when no positive balance exists.

**Conditions**

- Keep only positive balances keyed by name.
- Retain blank advance placeholders only when no positive balance exists.

**Steps**

1. For all submitted advances of the employee compute numeric paid less claimed less returned with no currency or date filter.
2. Keep only positive balances keyed by name.
3. Preserve non-advance receivables and those referencing these balances.
4. Retain blank advance placeholders only when no positive balance exists.

**Edge cases**

- For all submitted advances of the employee compute numeric paid less claimed less returned with no currency or date filter.
- Retain blank advance placeholders only when no positive balance exists.

**Formula**

Outstanding = `paid_amount` − `claimed_amount` − `return_amount`.

**Evidence** [full_and_final_statement.py L141–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L141-L166) `FullandFinalStatement.add_outstanding_employee_advances`

**Tests cited** `TestFullandFinalStatement.test_employee_advance_settlement`, `TestFullandFinalStatement.test_employee_advance_row_refreshed_to_current_balance`, `TestFullandFinalStatement.test_employee_advance_rows_follow_employee_change`

---

<a id="h-claims-lifecycle-226"></a>

### H-CLAIMS-LIFECYCLE-226 · Refresh unsettled advance rows

`state` · trigger `called-by:get_outstanding_statements` · applies to Full and Final Statement · confidence high

For every remaining receivable matching a positive advance by reference mark the advance represented, regardless of component. Unless Settled overwrite account and amount with current advance account and balance. Append each unrepresented advance as Unsettled with component, type, reference, account and amount.

**Conditions**

- Unless Settled overwrite account and amount with current advance account and balance.

**Steps**

1. For every remaining receivable matching a positive advance by reference mark the advance represented, regardless of component.
2. Unless Settled overwrite account and amount with current advance account and balance.
3. Append each unrepresented advance as Unsettled with component, type, reference, account and amount.

**Evidence** [full_and_final_statement.py L168–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L168-L193) `FullandFinalStatement.add_outstanding_employee_advances`

**Tests cited** `TestFullandFinalStatement.test_employee_advance_added_after_bootstrap`, `TestFullandFinalStatement.test_employee_advance_row_refreshed_to_current_balance`, `TestFullandFinalStatement.test_employee_advance_rows_follow_employee_change`

---

<a id="h-claims-lifecycle-227"></a>

### H-CLAIMS-LIFECYCLE-227 · Reconstruct asset custody

`calculation` · trigger `called-by:get_assets_statements` · applies to Full and Final Statement · confidence high

Only for an empty asset table read all submitted Asset Movement Item rows to or from this employee. Count each direction by asset including both for self transfers. Whenever inward count exceeds outward count append every inward row for that asset with parent movement, asset name, movement transaction date, actual and recoverable cost both from total asset cost, action Return and status Owned.

**Conditions**

- Only for an empty asset table read all submitted Asset Movement Item rows to or from this employee.
- Whenever inward count exceeds outward count append every inward row for that asset with parent movement, asset name, movement transaction date, actual and recoverable cost both from total asset cost, action Return and status Owned.

**Steps**

1. Only for an empty asset table read all submitted Asset Movement Item rows to or from this employee.
2. Count each direction by asset including both for self transfers.
3. Whenever inward count exceeds outward count append every inward row for that asset with parent movement, asset name, movement transaction date, actual and recoverable cost both from total asset cost, action Return and status Owned.

**Edge cases**

- Only for an empty asset table read all submitted Asset Movement Item rows to or from this employee.

**Porting notes**

- Repeated counting is quadratic and can duplicate assets after a return and reissue.

**Formula**

Include each inward row if inward count &gt; outward count.

**Evidence** [full_and_final_statement.py L90–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L90-L93) `FullandFinalStatement.get_assets_statements`; [full_and_final_statement.py L225–260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L225-L260) `FullandFinalStatement.get_assets_movement`

**Tests cited** `TestFullandFinalStatement.test_check_bootstraped_data_asset_movement_and_jv_creation`, `TestFullandFinalStatement.test_asset_cost`

---

<a id="h-claims-lifecycle-228"></a>

### H-CLAIMS-LIFECYCLE-228 · Total recoverable assets

`calculation` · trigger `validate` · applies to Full and Final Statement · confidence high

Only for Recover Cost rows fill missing descriptions with movement reference and asset name and sum numeric costs. Round the sum at `total_asset_recovery_cost` precision, starting at zero.

**Conditions**

- Only for Recover Cost rows fill missing descriptions with movement reference and asset name and sum numeric costs.

**Edge cases**

- Only for Recover Cost rows fill missing descriptions with movement reference and asset name and sum numeric costs.
- Round the sum at `total_asset_recovery_cost` precision, starting at zero.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Asset recovery = round(sum of recovery costs, recovery precision).

**Evidence** [full_and_final_statement.py L95–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L95-L105) `FullandFinalStatement.set_total_asset_recovery_cost`

**Tests cited** `TestFullandFinalStatement.test_asset_cost`

---

<a id="h-claims-lifecycle-229"></a>

### H-CLAIMS-LIFECYCLE-229 · Compute gross settlement totals

`calculation` · trigger `validate` · applies to Full and Final Statement · confidence high

Sum numeric amounts across each table without filtering by status or payroll flag. Round payable total at its own precision. Add numeric asset recovery to receivables before rounding at receivable total precision.

**Conditions**

- Sum numeric amounts across each table without filtering by status or payroll flag.
- Add numeric asset recovery to receivables before rounding at receivable total precision.

**Steps**

1. Sum numeric amounts across each table without filtering by status or payroll flag.
2. Round payable total at its own precision.
3. Add numeric asset recovery to receivables before rounding at receivable total precision.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Payable = rounded sum of payables. Receivable = rounded sum of receivables plus recovery within rounding.

**Evidence** [full_and_final_statement.py L107–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L107-L115) `FullandFinalStatement.set_totals`

**Tests cited** `TestFullandFinalStatement.test_asset_cost`, `TestFullandFinalStatement.test_journal_entry`

---

<a id="h-claims-lifecycle-230"></a>

### H-CLAIMS-LIFECYCLE-230 · Require settlement decisions

`validation` · trigger `before_submit` · applies to Full and Final Statement · confidence high

Before submission check payables in order then receivables. Only the exact Unsettled status blocks this check.

**Conditions**

- Before submission check payables in order then receivables.
- Only the exact Unsettled status blocks this check.

**Refused when**

- On the first Unsettled row require resolution of both sides.

**Evidence** [full_and_final_statement.py L26–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L26-L29) `FullandFinalStatement.before_submit`; [full_and_final_statement.py L51–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L51-L57) `FullandFinalStatement.validate_settlement`

---

<a id="h-claims-lifecycle-231"></a>

### H-CLAIMS-LIFECYCLE-231 · Require asset disposition

`validation` · trigger `before_submit` · applies to Full and Final Statement · confidence high

Collect indices and names only for Return rows still Owned. Set every Recover Cost row to Owned regardless of previous status. Other combinations do not block submission.

**Conditions**

- Collect indices and names only for Return rows still Owned.

**Steps**

1. Collect indices and names only for Return rows still Owned.
2. Set every Recover Cost row to Owned regardless of previous status.
3. Other combinations do not block submission.

**Refused when**

- If any pending returns remain list those rows and require return before submission.

**Evidence** [full_and_final_statement.py L29–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L29-L29) `FullandFinalStatement.before_submit`; [full_and_final_statement.py L59–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L59-L73) `FullandFinalStatement.validate_assets`

---

<a id="h-claims-lifecycle-232"></a>

### H-CLAIMS-LIFECYCLE-232 · Draft settlement payable debits

`posting` · trigger `api:hrms.hr.doctype.full_and_final_statement.full_and_final_statement.FullandFinalStatement.create_journal_entry` · applies to Full and Final Statement · confidence high

Start an unsaved Bank Entry journal for the statement company dated today. Debit positive numeric payables unless paid via salary slip, using each account and remark. Assign Employee party for Expense Claim, Gratuity or Leave Encashment reference type or cached Receivable or Payable account type. No submission guard appears in the method.

**Conditions**

- Debit positive numeric payables unless paid via salary slip, using each account and remark.

**Steps**

1. Start an unsaved Bank Entry journal for the statement company dated today.
2. Debit positive numeric payables unless paid via salary slip, using each account and remark.
3. Assign Employee party for Expense Claim, Gratuity or Leave Encashment reference type or cached Receivable or Payable account type.
4. No submission guard appears in the method.

**Edge cases**

- No submission guard appears in the method.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payable row account | Settlement balancing and recovery legs | Row amount rounded at journal debit account-currency precision | An unsaved journal has no ledger effect. |

**Evidence** [full_and_final_statement.py L262–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L262-L287) `FullandFinalStatement.create_journal_entry`; [full_and_final_statement.py L411–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L411-L412) `is_party_account`

**Tests cited** `TestFullandFinalStatement.test_journal_entry`, `TestFullandFinalStatement.test_journal_entry_party_for_receivable_and_payable_accounts`

---

<a id="h-claims-lifecycle-233"></a>

### H-CLAIMS-LIFECYCLE-233 · Draft receivable credits

`posting` · trigger `called-by:create_journal_entry` · applies to Full and Final Statement · confidence high

For each positive numeric receivable credit its account with row remark. Employee Advance references carry Employee party, advance reference type and name and affirmative advance marker. Other references receive Employee party only on Receivable or Payable accounts.

**Conditions**

- For each positive numeric receivable credit its account with row remark.
- Other references receive Employee party only on Receivable or Payable accounts.

**Steps**

1. For each positive numeric receivable credit its account with row remark.
2. Employee Advance references carry Employee party, advance reference type and name and affirmative advance marker.
3. Other references receive Employee party only on Receivable or Payable accounts.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Settlement balancing and payable legs | Receivable row account | Amount rounded at journal debit account-currency precision | Cancel the resulting journal to reverse posted credit. |

**Evidence** [full_and_final_statement.py L264–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L264-L264) `FullandFinalStatement.create_journal_entry`; [full_and_final_statement.py L289–310](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L289-L310) `FullandFinalStatement.create_journal_entry`; [full_and_final_statement.py L411–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L411-L412) `is_party_account`

**Tests cited** `TestFullandFinalStatement.test_journal_entry_party_for_receivable_and_payable_accounts`, `TestFullandFinalStatement.test_employee_advance_settlement`

---

<a id="h-claims-lifecycle-234"></a>

### H-CLAIMS-LIFECYCLE-234 · Draft recovery credits

`posting` · trigger `called-by:create_journal_entry` · applies to Full and Final Statement · confidence high

Append a credit for every Recover Cost asset including zero or negative costs, using row account, Employee party and description as remark. Skip other actions.

**Conditions**

- Skip other actions.

**Edge cases**

- Append a credit for every Recover Cost asset including zero or negative costs, using row account, Employee party and description as remark.
- Skip other actions.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Settlement balancing and payable legs | Recovery account | Cost rounded at journal debit account-currency precision | No posting until journal submission. |

**Evidence** [full_and_final_statement.py L264–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L264-L264) `FullandFinalStatement.create_journal_entry`; [full_and_final_statement.py L312–323](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L312-L323) `FullandFinalStatement.create_journal_entry`

**Tests cited** `TestFullandFinalStatement.test_journal_entry`

---

<a id="h-claims-lifecycle-235"></a>

### H-CLAIMS-LIFECYCLE-235 · Leave net account for completion

`posting` · trigger `called-by:create_journal_entry` · applies to Full and Final Statement · confidence high

Always append an accountless balancing line referencing the statement by type and name. Credit positive difference, debit magnitude of negative difference and leave both zero at equality. Return the unsaved journal without recalculating from its included rows.

**Conditions**

- Return the unsaved journal without recalculating from its included rows.

**Steps**

1. Always append an accountless balancing line referencing the statement by type and name.
2. Credit positive difference, debit magnitude of negative difference and leave both zero at equality.
3. Return the unsaved journal without recalculating from its included rows.

**Edge cases**

- Credit positive difference, debit magnitude of negative difference and leave both zero at equality.

**Porting notes**

- Salary-paid rows enter totals but are omitted from journal debits.

**Formula**

Difference = `total_payable_amount` − `total_receivable_amount`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Unspecified balancing account for net receivable | Unspecified balancing account for net payable | Absolute difference in account currency without further rounding | Cancelling the referenced journal changes statement status. |

**Evidence** [full_and_final_statement.py L270–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L270-L270) `FullandFinalStatement.create_journal_entry`; [full_and_final_statement.py L325–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L325-L334) `FullandFinalStatement.create_journal_entry`

**Tests cited** `TestFullandFinalStatement.test_journal_entry`

---

<a id="h-claims-lifecycle-236"></a>

### H-CLAIMS-LIFECYCLE-236 · Resolve payroll references

`defaulting` · trigger `api:hrms.hr.doctype.full_and_final_statement.full_and_final_statement.get_account_and_amount` · applies to Full and Final Statement · confidence high

Return null for missing type or document and require read rights otherwise. Salary Slip returns linked Payroll Entry payable account or null and slip net pay. Gratuity returns its payable account and amount. Leave Encashment uses supplied company’s cached payroll default and encashment amount. Unsupported types fall through without a result.

**Conditions**

- Return null for missing type or document and require read rights otherwise.
- Unsupported types fall through without a result.

**Steps**

1. Return null for missing type or document and require read rights otherwise.
2. Salary Slip returns linked Payroll Entry payable account or null and slip net pay.
3. Gratuity returns its payable account and amount.
4. Leave Encashment uses supplied company’s cached payroll default and encashment amount.
5. Unsupported types fall through without a result.

**Settings**

- Company `default_payroll_payable_account` supplies the encashment account.

**Refused when**

- Deny access to unreadable reference documents.

**Edge cases**

- Return null for missing type or document and require read rights otherwise.

**Evidence** [full_and_final_statement.py L352–374](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L352-L374) `get_account_and_amount`; [full_and_final_statement.py L405–408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L405-L408) `get_account_and_amount`

---

<a id="h-claims-lifecycle-237"></a>

### H-CLAIMS-LIFECYCLE-237 · Resolve claim and debt references

`calculation` · trigger `called-by:get_account_and_amount` · applies to Full and Final Statement · confidence high

For a readable Expense Claim return its payable account and grand total less both reimbursement and advance total. For Loan use payment account and total payment less paid. For Employee Advance use advance account and paid less claimed and returned. No rounding, null fallback or floor is applied here.

**Conditions**

- The caller supplies a reference type and document and can read the referenced record.

**Steps**

1. For a readable Expense Claim return its payable account and grand total less both reimbursement and advance total.
2. For Loan use payment account and total payment less paid.
3. For Employee Advance use advance account and paid less claimed and returned.
4. No rounding, null fallback or floor is applied here.

**Refused when**

- Deny access to unreadable reference documents.

**Edge cases**

- No rounding, null fallback or floor is applied here.

**Porting notes**

- The claim calculation deducts advances again from an already net grand total.

**Formula**

Claim = `grand_total` − (`total_amount_reimbursed` + `total_advance_amount`). Loan = `total_payment` − `total_amount_paid`. Advance = `paid_amount` − (`claimed_amount` + `return_amount`).

**Evidence** [full_and_final_statement.py L357–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L357-L357) `get_account_and_amount`; [full_and_final_statement.py L375–403](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L375-L403) `get_account_and_amount`

**Tests cited** `TestFullandFinalStatement.test_employee_advance_settlement`

---

<a id="h-claims-lifecycle-238"></a>

### H-CLAIMS-LIFECYCLE-238 · Mirror journal status

`state` · trigger `on_submit` · applies to Full and Final Statement · confidence high

For journal submission and cancellation process every account line referencing a Full and Final Statement. Write Paid if journal is submitted, otherwise Unpaid, then notify and refresh linked payables. There is no amount, prior status or other journal check.

**Conditions**

- Write Paid if journal is submitted, otherwise Unpaid, then notify and refresh linked payables.

**Steps**

1. For journal submission and cancellation process every account line referencing a Full and Final Statement.
2. Write Paid if journal is submitted, otherwise Unpaid, then notify and refresh linked payables.
3. There is no amount, prior status or other journal check.

**Edge cases**

- Write Paid if journal is submitted, otherwise Unpaid, then notify and refresh linked payables.
- There is no amount, prior status or other journal check.

**Evidence** [full_and_final_statement.py L415–424](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L415-L424) `update_full_and_final_statement_status`; [hooks.py L205–216](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L205-L216) `<module>`

---

<a id="h-claims-lifecycle-239"></a>

### H-CLAIMS-LIFECYCLE-239 · Propagate payment to benefits

`state` · trigger `called-by:update_linked_payable_documents` · applies to Full and Final Statement · confidence high

Only for named Gratuity and Leave Encashment payables load the cached document and write the row amount when statement is submitted and Paid, otherwise zero. Submitted gratuity becomes Paid only for positive payment matching amount at payment precision. Submitted encashment becomes Paid when payment rounded at payment precision covers numeric encashment. Otherwise submitted benefits become Unpaid, drafts Draft and cancellations Cancelled. Persist changed gratuity status and always persist and notify encashment.

**Conditions**

- Only for named Gratuity and Leave Encashment payables load the cached document and write the row amount when statement is submitted and Paid, otherwise zero.
- Submitted gratuity becomes Paid only for positive payment matching amount at payment precision.
- Submitted encashment becomes Paid when payment rounded at payment precision covers numeric encashment.
- Otherwise submitted benefits become Unpaid, drafts Draft and cancellations Cancelled.

**Steps**

1. Only for named Gratuity and Leave Encashment payables load the cached document and write the row amount when statement is submitted and Paid, otherwise zero.
2. Submitted gratuity becomes Paid only for positive payment matching amount at payment precision.
3. Submitted encashment becomes Paid when payment rounded at payment precision covers numeric encashment.
4. Otherwise submitted benefits become Unpaid, drafts Draft and cancellations Cancelled.
5. Persist changed gratuity status and always persist and notify encashment.

**Edge cases**

- Only for named Gratuity and Leave Encashment payables load the cached document and write the row amount when statement is submitted and Paid, otherwise zero.
- Otherwise submitted benefits become Unpaid, drafts Draft and cancellations Cancelled.

**Evidence** [full_and_final_statement.py L336–340](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L336-L340) `FullandFinalStatement.update_reference_document_payment_status`; [full_and_final_statement.py L342–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L342-L349) `FullandFinalStatement.update_linked_payable_documents`; [gratuity.py L37–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L37-L50) `Gratuity.set_status`; [leave_encashment.py L207–223](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L207-L223) `LeaveEncashment.set_status`

---

<a id="h-claims-lifecycle-240"></a>

### H-CLAIMS-LIFECYCLE-240 · Discard statement

`state` · trigger `on_discard` · applies to Full and Final Statement · confidence high

Discard persists Cancelled directly without recalculating outstanding items.

**Conditions**

- Discard persists Cancelled directly without recalculating outstanding items.

**Evidence** [full_and_final_statement.py L38–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L38-L39) `FullandFinalStatement.on_discard`

**Tests cited** `TestFullandFinalStatement.test_status_on_discard`

---
