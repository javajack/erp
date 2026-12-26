---
title: "H-CLAIMS-LIFECYCLE: rules 241 to 360"
description: "Rule catalogue for Expense claims, advances, full and final settlement and employee lifecycle, part 3 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 6 for [Expense claims, advances, full and final settlement and employee lifecycle](/kb/hr/h-claims-lifecycle/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-claims-lifecycle-241"></a>

### H-CLAIMS-LIFECYCLE-241 · Attempt loan accrual

`integration` · trigger `on_submit` · applies to Full and Final Statement · confidence medium

On submission of a statement, and only when the lending application is installed, the reference of every receivable row with component Loan is collected, blank references included. For each, the loan and its submitted Loan Repayment Schedule are loaded; a missing schedule stops the submission. For every schedule line the normal repayment amounts on the statement's transaction date and the pending principal are recalculated. For each line not yet accrued, the code passes one bundle of values to the lending accrual function and, after it returns, marks the line accrued. The accrual function in the pinned lending code requires several separate arguments, so this call fails on the first unaccrued line.

**Conditions**

- Only with lending installed collect every Loan receivable reference including blanks.
- For each load the loan and one submitted schedule and recalculate normal repayment amounts on transaction date and pending principal for every schedule line.
- For each unaccrued line attempt a Regular accrual with applicant, loan and interest accounts, calculated pending principal and penalty, schedule principal, interest and name, pending principal as total pending interest and transaction date for posting and due date.
- Mark accrued only after the call returns.

**Steps**

1. Collect Loan rows.
2. Load loan and submitted schedule.
3. Per schedule line recalculate amounts and pending principal.
4. For an unaccrued line call the accrual function with loan, applicant type and applicant, interest income and loan accounts, calculated pending principal and penalty, line principal, interest and name, pending principal as total pending interest, the transaction date as posting and due date and accrual type Regular.
5. Mark the line accrued.

**Refused when**

- The user lacks read permission on the loan when amounts are calculated.
- No submitted repayment schedule exists for a collected loan.
- The accrual call cannot bind its arguments for an unaccrued line, which aborts the submission.

**Open questions**

- Which Lending version supports this single-object call?

**Evidence** [full_and_final_statement.py L31–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L31-L32) `FullandFinalStatement.on_submit`; [full_and_final_statement_loan_utils.py L15–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement_loan_utils.py#L15-L61) `process_loan_accrual`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `<module>`; [loan_repayment.py L3232–3244](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3232-L3244) `calculate_amounts`; [loan_interest_accrual.py L545–562](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L545-L562) `make_loan_interest_accrual_entry`; [document.py L539–550](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L539-L550) `Document.load_from_db`

---

<a id="h-claims-lifecycle-242"></a>

### H-CLAIMS-LIFECYCLE-242 · Calculate pending principal for accrual

`calculation` · trigger `called-by:process_loan_accrual` · applies to Full and Final Statement · confidence high

Without a disbursement argument return zero if cancelled. For Disbursed, Closed, Active, Written Off or Settled loans other than Line of Credit start from total payment less total interest payable, otherwise disbursed amount. Add debit adjustments, subtract credit adjustments and principal paid and round at configured currency digits or two.

**Conditions**

- Without a disbursement argument return zero if cancelled.
- For Disbursed, Closed, Active, Written Off or Settled loans other than Line of Credit start from total payment less total interest payable, otherwise disbursed amount.

**Steps**

1. Without a disbursement argument return zero if cancelled.
2. For Disbursed, Closed, Active, Written Off or Settled loans other than Line of Credit start from total payment less total interest payable, otherwise disbursed amount.
3. Add debit adjustments, subtract credit adjustments and principal paid and round at configured currency digits or two.

**Settings**

- Database `currency_precision` defaults here to two when false.

**Edge cases**

- Without a disbursement argument return zero if cancelled.
- For Disbursed, Closed, Active, Written Off or Settled loans other than Line of Credit start from total payment less total interest payable, otherwise disbursed amount.

**Formula**

Pending = round(start + debit adjustments − credit adjustments − principal paid, currency precision).

**Evidence** [full_and_final_statement_loan_utils.py L39–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement_loan_utils.py#L39-L55) `process_loan_accrual`; [loan_repayment.py L2907–2942](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2942) `get_pending_principal_amount`

---

<a id="h-claims-lifecycle-243"></a>

### H-CLAIMS-LIFECYCLE-243 · Attempt normal loan repayment

`integration` · trigger `on_submit` · applies to Full and Final Statement · confidence medium

With lending and a nonempty submitted schedule after processing its rows insert a Normal Repayment per loan with employee, company, statement transaction date, loan product and final calculated interest and pending principal. The payment value comes from the last receivable visited during collection, even if unrelated to that loan. Value date defaults to today. Save then submit. Empty schedules skip repayment.

**Conditions**

- With lending and a nonempty submitted schedule after processing its rows insert a Normal Repayment per loan with employee, company, statement transaction date, loan product and final calculated interest and pending principal.
- The payment value comes from the last receivable visited during collection, even if unrelated to that loan.
- Empty schedules skip repayment.

**Steps**

1. With lending and a nonempty submitted schedule after processing its rows insert a Normal Repayment per loan with employee, company, statement transaction date, loan product and final calculated interest and pending principal.
2. The payment value comes from the last receivable visited during collection, even if unrelated to that loan.
3. Value date defaults to today.
4. Save then submit.
5. Empty schedules skip repayment.

**Edge cases**

- Empty schedules skip repayment.

**Open questions**

- Which loan demand and journal rules apply in a compatible Lending release?

**Evidence** [full_and_final_statement_loan_utils.py L26–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement_loan_utils.py#L26-L40) `process_loan_accrual`; [full_and_final_statement_loan_utils.py L63–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement_loan_utils.py#L63-L76) `process_loan_accrual`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `<module>`; [loan_repayment.py L2750–2785](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2750-L2785) `create_repayment_entry`

---

<a id="h-claims-lifecycle-244"></a>

### H-CLAIMS-LIFECYCLE-244 · Cancel same-day lending records

`state` · trigger `on_cancel` · applies to Full and Final Statement · confidence high

Cancelling a statement excludes GL Entry from the linked-document check. Then, only when lending is installed, for each Loan receivable reference the code loads one submitted Loan Repayment of that loan dated on the statement's transaction date and cancels it, and cancels all submitted Loan Interest Accruals of the loan on that date. Because the repayment is loaded by filter, not tested for existence, cancellation of the statement fails when no such repayment exists. The records are matched by loan and date only, and the accrued flag on schedule lines is not reset.

**Conditions**

- The lending application is installed for the loan records.

**Refused when**

- No submitted Loan Repayment matches the loan and transaction date: the lookup reports the record as not found and the cancellation is aborted.

**Edge cases**

- A repayment or accrual made outside the statement on the same date can be the one cancelled.
- A blank Loan placeholder row is also processed.

**Evidence** [full_and_final_statement.py L34–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L34-L36) `FullandFinalStatement.on_cancel`; [full_and_final_statement_loan_utils.py L79–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement_loan_utils.py#L79-L101) `cancel_loan_repayment`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `<module>`; [document.py L539–550](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L539-L550) `Document.load_from_db`

---

<a id="h-claims-lifecycle-245"></a>

### H-CLAIMS-LIFECYCLE-245 · Filter settlement documents

`integration` · trigger `client` · applies to Full and Final Statement · confidence high

Both tables offer nonsingle nonchild types in HR, Payroll or Loan Management. Restrict trees to leaves, submittables to noncancelled and types with company or employee fields to matching values. Leave Encashment additionally requires Unpaid and payment via Payment Entry. Selecting a named typed reference fills account and amount on a result. Selecting an employee reloads outstanding items. Offer journal creation only for submitted Unpaid statements, opening the returned draft. List indicators filter on status.

**Conditions**

- Leave Encashment additionally requires Unpaid and payment via Payment Entry.
- Offer journal creation only for submitted Unpaid statements, opening the returned draft.

**Steps**

1. Both tables offer nonsingle nonchild types in HR, Payroll or Loan Management.
2. Restrict trees to leaves, submittables to noncancelled and types with company or employee fields to matching values.
3. Leave Encashment additionally requires Unpaid and payment via Payment Entry.
4. Selecting a named typed reference fills account and amount on a result.
5. Selecting an employee reloads outstanding items.
6. Offer journal creation only for submitted Unpaid statements, opening the returned draft.
7. List indicators filter on status.

**Porting notes**

- Filter objects are reused across rows of each table and can retain prior constraints.

**Evidence** [full_and_final_statement.js L4–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.js#L4-L79) `<module>`; [full_and_final_statement.js L121–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.js#L121-L152) `<module>`; [full_and_final_statement_list.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement_list.js#L1-L11) `<module>`

---

<a id="h-claims-lifecycle-246"></a>

### H-CLAIMS-LIFECYCLE-246 · Round settlement edits

`calculation` · trigger `client` · applies to Full and Final Statement · confidence high

Payable amount changes sum each amount rounded at row precision and round the sum at payable total precision. Other amount changes, asset cost edits and recovery total changes recompute receivables. Sum rounded Recover Cost costs and rounded receivable amounts separately. Write rounded recovery and use the two sums before header rounding for receivable total.

**Conditions**

- Write rounded recovery and use the two sums before header rounding for receivable total.

**Steps**

1. Payable amount changes sum each amount rounded at row precision and round the sum at payable total precision.
2. Other amount changes, asset cost edits and recovery total changes recompute receivables.
3. Sum rounded Recover Cost costs and rounded receivable amounts separately.
4. Write rounded recovery and use the two sums before header rounding for receivable total.

**Edge cases**

- Changing an asset row `action` has no handler of its own here, and neither does removing a row, so these totals are not recomputed by those edits alone.

**Formula**

Receivable = round(sum of rounded receivables + sum of rounded recovery costs, receivable digits).

**Evidence** [full_and_final_statement.js L66–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.js#L66-L68) `<module>`; [full_and_final_statement.js L82–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.js#L82-L119) `<module>`; [full_and_final_statement.js L154–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.js#L154-L170) `<module>`

---

<a id="h-claims-lifecycle-247"></a>

### H-CLAIMS-LIFECYCLE-247 · Check traveler

`validation` · trigger `validate` · applies to Travel Request · confidence high

When an employee is supplied check stored status. Only Inactive fails this check.

**Conditions**

- When an employee is supplied check stored status.
- Only Inactive fails this check.

**Refused when**

- For an Inactive employee deny the travel transaction.

**Evidence** [travel_request.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L11-L12) `TravelRequest.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-claims-lifecycle-248"></a>

### H-CLAIMS-LIFECYCLE-248 · Odometer cannot decrease

`validation` · trigger `validate` · applies to Vehicle Log · confidence high

Compare numeric odometer and prior reading. Equality passes and absent values coerce to zero.

**Conditions**

- The numeric reading must equal or exceed the prior reading.

**Refused when**

- If below the prior value require a higher reading and show the previous value.

**Edge cases**

- Equality passes and absent values coerce to zero.

**Evidence** [vehicle_log.py L12–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L12-L18) `VehicleLog.validate`

**Tests cited** `TestVehicleLog.test_make_vehicle_log_and_syncing_of_odometer_value`

---

<a id="h-claims-lifecycle-249"></a>

### H-CLAIMS-LIFECYCLE-249 · Adjust vehicle reading

`state` · trigger `on_submit` · applies to Vehicle Log · confidence high

Submitting a Vehicle Log writes its odometer reading to `last_odometer` of the Vehicle identified by the license plate, without comparing it with the vehicle's current value. Cancelling computes the distance as the log's odometer minus its own `last_odometer`; only when that is above zero, the vehicle's current reading, converted to an integer, is reduced by the distance and saved. Otherwise the vehicle is left unchanged.

**Edge cases**

- Submitting a stale draft can move the vehicle reading backwards.
- Cancelling an older log after later logs subtracts only that log's distance from the latest reading.
- Both writes go directly to the database and run no Vehicle validation.

**Formula**

Distance = odometer − `last_odometer`.

**Evidence** [vehicle_log.py L20–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L20-L21) `VehicleLog.on_submit`; [vehicle_log.py L37–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L37-L43) `VehicleLog.on_cancel`

**Tests cited** `TestVehicleLog.test_make_vehicle_log_and_syncing_of_odometer_value`

---

<a id="h-claims-lifecycle-250"></a>

### H-CLAIMS-LIFECYCLE-250 · Draft vehicle expenses

`calculation` · trigger `api:hrms.hr.doctype.vehicle_log.vehicle_log.make_expense_claim` · applies to Vehicle Log · confidence high

Drafting a claim from a Vehicle Log requires read permission on the log and refuses when any Expense Claim in any state is already linked to it. The amount is the sum of the service `expense_amount` values plus `price` times `fuel_qty`, without explicit rounding; a total of zero is refused, a negative total is allowed here. The unsaved claim returned carries the employee, the `vehicle_log` link, a remark naming the log and one expense row with the log date, a fixed description and the amount. The method does not test whether the log is draft, submitted or cancelled and does not check the right to create an Expense Claim. It sets no expense type on the row and no company or currency on the claim, so the user has to complete them.

**Conditions**

- The caller can read the Vehicle Log.

**Steps**

1. Check read permission and that no claim is linked.
2. Compute the total and refuse zero.
3. Return the unsaved claim.

**Refused when**

- Refused without read permission on the log.
- A claim already linked to the log in any state is refused as already existing.
- A total of zero is refused because no expense was added.

**Edge cases**

- A negative total is accepted.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Formula**

Claim = sum of service `expense_amount` + price × `fuel_qty`.

**Evidence** [vehicle_log.py L46–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L46-L69) `make_expense_claim`; [vehicle_log.py L47–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L47-L69) `make_expense_claim`

**Tests cited** `TestVehicleLog.test_vehicle_log_fuel_expense`, `TestVehicleLog.test_vehicle_log_with_service_expenses`

---

<a id="h-claims-lifecycle-251"></a>

### H-CLAIMS-LIFECYCLE-251 · List draft vehicle claims

`permission` · trigger `api:hrms.hr.doctype.vehicle_log.vehicle_log.get_draft_expense_claims` · applies to Vehicle Log · confidence high

Require permission on the vehicle log then return all linked draft claim names ordered by ascending creation time.

**Conditions**

- The caller has permission on the vehicle log.

**Refused when**

- Without log permission deny the lookup.

**Evidence** [vehicle_log.py L72–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L72-L76) `get_draft_expense_claims`; [vehicle_log.py L92–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L92-L98) `_get_draft_expense_claims`

**Tests cited** `TestVehicleLog.test_cancel_vehicle_log_unlinks_draft_expense_claim`

---

<a id="h-claims-lifecycle-252"></a>

### H-CLAIMS-LIFECYCLE-252 · Predict cancellation actions

`defaulting` · trigger `api:hrms.hr.doctype.vehicle_log.vehicle_log.get_draft_expense_claim_cancellation_actions` · applies to Vehicle Log · confidence high

Require log access and load each linked draft in creation order. Return name and unlink if any expense description differs from the translated vehicle expense description. Otherwise return delete including for an empty table.

**Conditions**

- Return name and unlink if any expense description differs from the translated vehicle expense description.
- Otherwise return delete including for an empty table.

**Steps**

1. Require log access and load each linked draft in creation order.
2. Return name and unlink if any expense description differs from the translated vehicle expense description.
3. Otherwise return delete including for an empty table.

**Refused when**

- Without log permission deny the preview.

**Edge cases**

- Otherwise return delete including for an empty table.

**Evidence** [vehicle_log.py L79–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L79-L89) `get_draft_expense_claim_cancellation_actions`; [vehicle_log.py L92–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L92-L98) `_get_draft_expense_claims`; [vehicle_log.py L101–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L101-L105) `_get_draft_expense_claim_docs`; [vehicle_log.py L108–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L108-L110) `_has_non_vehicle_log_expenses`

**Tests cited** `TestVehicleLog.test_cancel_vehicle_log_deletes_claim_with_only_vehicle_log_expenses`, `TestVehicleLog.test_cancel_vehicle_log_removes_only_vehicle_log_rows_from_mixed_claim`

---

<a id="h-claims-lifecycle-253"></a>

### H-CLAIMS-LIFECYCLE-253 · Clean draft vehicle claims

`state` · trigger `before_cancel` · applies to Vehicle Log · confidence high

Before a Vehicle Log is cancelled, each draft Expense Claim linked to it is processed, oldest first. If the claim has any expense row whose description differs from the translated vehicle expense description, every matching vehicle row is removed, the log link is cleared and the claim is saved; otherwise the claim is deleted. Save and delete use the cancelling user's own permissions and the claim's normal validations, so a refusal there aborts the cancellation. Submitted claims are not cleaned up; after the cancel handlers run, the framework refuses to cancel a log that a submitted document still links to.

**Conditions**

- Before cancellation process every linked draft oldest first.
- If any expense has a different description remove every matching translated vehicle row, clear the log link and save the remainder.
- Otherwise delete the entire claim.

**Refused when**

- The user may not save or delete a linked draft claim, or the reduced claim fails its validation.
- A submitted document still links to the log: cancellation is refused and the linking document is named.

**Edge cases**

- Otherwise delete the entire claim.

**Porting notes**

- Changing language or editing descriptions can change the decision.

**Evidence** [vehicle_log.py L23–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L23-L35) `VehicleLog.before_cancel`; [vehicle_log.py L92–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L92-L98) `_get_draft_expense_claims`; [vehicle_log.py L108–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L108-L110) `_has_non_vehicle_log_expenses`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [delete_doc.py L414–421](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L414-L421) `check_if_doc_is_linked`

**Tests cited** `TestVehicleLog.test_cancel_vehicle_log_unlinks_draft_expense_claim`, `TestVehicleLog.test_cancel_vehicle_log_deletes_claim_with_only_vehicle_log_expenses`, `TestVehicleLog.test_cancel_vehicle_log_removes_only_vehicle_log_rows_from_mixed_claim`, `TestVehicleLog.test_cancel_vehicle_log_with_submitted_expense_claim_uses_linked_doc_cancellation`

---

<a id="h-claims-lifecycle-254"></a>

### H-CLAIMS-LIFECYCLE-254 · Confirm vehicle cleanup

`integration` · trigger `client` · applies to Vehicle Log · confidence high

Offer Active employees and enable claim creation only for submitted logs, opening the synchronized claim. Before cancellation request a preview. With no drafts continue immediately, otherwise confirm deletion or selective row removal using the first draft only.

**Conditions**

- Offer Active employees and enable claim creation only for submitted logs, opening the synchronized claim.
- Before cancellation request a preview.
- With no drafts continue immediately, otherwise confirm deletion or selective row removal using the first draft only.

**Steps**

1. Offer Active employees and enable claim creation only for submitted logs, opening the synchronized claim.
2. Before cancellation request a preview.
3. With no drafts continue immediately, otherwise confirm deletion or selective row removal using the first draft only.

**Refused when**

- Declining confirmation or failure to retrieve actions stops browser cancellation.

**Edge cases**

- With no drafts continue immediately, otherwise confirm deletion or selective row removal using the first draft only.

**Evidence** [vehicle_log.js L4–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.js#L4-L89) `<module>`

---

<a id="h-claims-lifecycle-255"></a>

### H-CLAIMS-LIFECYCLE-255 · Run country initialization

`automation` · trigger `on_update of Company when the request flag country_change is set; also the post-install patch for each distinct company country` · applies to Company · confidence high

When a Company is updated with the request flag `country_change` set, the regional setup for its country and then the salary components are created. ERPNext sets the flag when an existing company's country changes, or when a company that has no accounts yet is updated while chart creation is not suppressed. The regional setup is located by the normalized country name; a country with no regional module (import failure) is skipped silently. Any other setup error is logged and stops the save.

**Conditions**

- The `country_change` flag is set (not required for the post-install patch).

**Refused when**

- On other exceptions identify country and underlying setup failure.

**Edge cases**

- Salary components are still created for a country with no regional module.

**Evidence** [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [company.py L41–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L41-L51) `run_regional_setup`; [hooks.py L182–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L182-L189) `<module>`; [company.py L699–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L699-L703) `Company.check_country_change`; [company.py L441–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L441-L443) `Company.on_update`; [create_country_fixtures.py L6–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/post_install/create_country_fixtures.py#L6-L9) `execute`

---

<a id="h-claims-lifecycle-256"></a>

### H-CLAIMS-LIFECYCLE-256 · Remove regional defaults

`automation` · trigger `called-by:before_uninstall` · applies to Company · confidence high

Before uninstall invoke regional uninstall once per distinct company country. Ignore import and attribute errors. For other exceptions log and stop.

**Conditions**

- Before uninstall invoke regional uninstall once per distinct company country.

**Steps**

1. Before uninstall invoke regional uninstall once per distinct company country.
2. Ignore import and attribute errors.
3. For other exceptions log and stop.

**Refused when**

- If removal fails otherwise report country and cause.

**Evidence** [company.py L20–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L20-L38) `delete_company_fixtures`; [setup.py L37–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L37-L44) `before_uninstall`

---

<a id="h-claims-lifecycle-257"></a>

### H-CLAIMS-LIFECYCLE-257 · Extract regional failure

`integration` · trigger `called-by:run_regional_setup and delete_company_fixtures` · applies to Company · confidence high

To describe a regional setup or removal failure, the last message queued by the framework is removed from the queue and used; if the queue is empty the exception text is used. A string is parsed as JSON and its message entry is taken; a mapping has its message entry read directly. If extraction raises an error, for example plain exception text that is not JSON, the raw item is returned. Parsed data without a message entry yields an empty value.

**Conditions**

- Pop the last framework message if present, otherwise use exception text.

**Edge cases**

- Pop the last framework message if present, otherwise use exception text.

**Evidence** [company.py L54–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L54-L64) `get_error_message`

---

<a id="h-claims-lifecycle-258"></a>

### H-CLAIMS-LIFECYCLE-258 · Seed compensation components

`automation` · trigger `called-by:make_company_fixtures (Company update with country_change) and by the post-install country fixtures patch` · applies to Company · confidence high

If no Salary Component named Basic exists, the common list is read first: Income Tax (a deduction marked as the income tax component) and the earnings Basic, Arrear and Leave Encashment. The list for the normalized country is then appended. A data file that cannot be opened counts as an empty object and adds nothing. Each component is inserted ignoring permissions, mandatory fields and duplicates; a failure on one record is logged and the others continue, and queued messages are cleared after each attempt.

**Conditions**

- The common list is used only when Basic is missing.

**Refused when**

- Malformed data fails JSON parsing before the record handler.

**Edge cases**

- A country without a data file gets only the common list, and none if Basic already exists.
- Malformed JSON fails before the per-record error handling.

**Evidence** [company.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L16-L17) `make_company_fixtures`; [company.py L67–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L67-L89) `make_salary_components`; [company.py L92–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L92-L97) `read_data_file`; [salary_components.json L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/data/salary_components.json#L1-L26) `<module>`; [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [create_country_fixtures.py L6–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/post_install/create_country_fixtures.py#L6-L9) `execute`; [salary_components.json L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/data/salary_components.json#L1-L26) `<module>`

---

<a id="h-claims-lifecycle-259"></a>

### H-CLAIMS-LIFECYCLE-259 · India employee and IFSC metadata

`automation` · trigger `called-by:make_company_fixtures` · applies to Company · India-specific · confidence high

The India setup creates or updates custom fields. Salary Component gets `component_type` (blank, Provident Fund, Additional Provident Fund, Provident Fund Loan or Professional Tax), shown for deductions. Employee gets `ifsc_code` and `micr_code` (shown when salary mode is Bank), `pan_number` and `provident_fund_account`; the first three are hidden in print. Company gets `basic_component`, `hra_component` and `arrear_component`. The exemption declaration gets `monthly_house_rent`, `rented_in_metro_city` and the read-only `salary_structure_hra`, `annual_hra_exemption` and `monthly_hra_exemption`. The proof submission gets `house_rent_payment_amount`, `rented_in_metro_city`, `rented_from_date`, `rented_to_date` and the read-only `monthly_house_rent`, `monthly_hra_exemption` and `total_eligible_hra_exemption`. Income Tax Slab gets `marginal_relief_limit`, shown when `tax_relief_limit` is above 0 and the currency is INR. Uninstalling the region removes these fields.

**Conditions**

- The company country selects the India setup ([H-CLAIMS-LIFECYCLE-255](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-255)).

**Evidence** [company.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L16-L17) `make_company_fixtures`; [setup.py L11–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L11-L14) `setup`; [setup.py L17–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L17-L19) `uninstall`; [setup.py L22–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L22-L24) `make_custom_fields`; [setup.py L27–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L27-L115) `get_custom_fields`; [setup.py L117–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L117-L243) `get_custom_fields`; [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [company.py L41–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L41-L44) `run_regional_setup`

---

<a id="h-claims-lifecycle-260"></a>

### H-CLAIMS-LIFECYCLE-260 · India gratuity and reporting

`automation` · trigger `called-by:make_company_fixtures` · applies to Company · India-specific · confidence high

If no Custom Role exists for Income Tax Deductions, create one for HR User, HR Manager and Employee ignoring permissions. If Gratuity Rule exists as a type and the Indian standard rule is absent insert it ignoring permissions and mandatory checks. Use rounded work experience, minimum five years, current slab and one slab with both boundaries zero and applicable earnings fraction 15 divided by 26.

**Conditions**

- The regional setup runs as described in [H-CLAIMS-LIFECYCLE-255](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-255) (country change flag, or the post-install patch).
- If no Custom Role exists for Income Tax Deductions, create one for HR User, HR Manager and Employee ignoring permissions.
- If Gratuity Rule exists as a type and the Indian standard rule is absent insert it ignoring permissions and mandatory checks.
- The company country selects the India setup.

**Edge cases**

- An existing custom role for the report or an existing rule of the same name is left unchanged.

**Evidence** [company.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L16-L17) `make_company_fixtures`; [setup.py L11–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L11-L14) `setup`; [setup.py L246–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L246-L255) `add_custom_roles_for_reports`; [setup.py L258–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L258-L281) `create_gratuity_rule_for_india`; [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [company.py L41–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L41-L44) `run_regional_setup`

---

<a id="h-claims-lifecycle-261"></a>

### H-CLAIMS-LIFECYCLE-261 · India component defaults

`defaulting` · trigger `called-by:make_salary_components` · applies to Company · India-specific · confidence high

Attempt Professional Tax as income-tax-exempt deduction, Provident Fund as taxable deduction and taxable House Rent Allowance, Basic, Arrear and Leave Encashment earnings. Duplicate inserts are ignored so earlier common data can prevail.

**Conditions**

- The regional setup runs as described in [H-CLAIMS-LIFECYCLE-255](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-255) (country change flag, or the post-install patch).
- The salary data comes from the India regional file.

**Evidence** [company.py L77–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L77-L85) `make_salary_components`; [salary_components.json L1–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/data/salary_components.json#L1-L44) `<module>`; [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [company.py L41–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L41-L44) `run_regional_setup`

---

<a id="h-claims-lifecycle-262"></a>

### H-CLAIMS-LIFECYCLE-262 · Emirati gratuity presets

`defaulting` · trigger `called-by:make_company_fixtures` · applies to Company · confidence high

Insert three rules ignoring permissions, mandatory fields and duplicates. All use exact completed years, minimum one and zero fraction for years zero to one. Limited contracts sum slabs and unlimited terminations use current slab, both using 21/30 for one to five and one from five with upper boundary zero. Unlimited resignation uses current slab at one third of 21/30 for one to three, two thirds for three to five and 21/30 from five with upper boundary zero.

**Conditions**

- The regional setup runs as described in [H-CLAIMS-LIFECYCLE-255](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-255) (country change flag, or the post-install patch).
- The company country selects the United Arab Emirates setup.

**Steps**

1. Insert three rules ignoring permissions, mandatory fields and duplicates.
2. All use exact completed years, minimum one and zero fraction for years zero to one.
3. Limited contracts sum slabs and unlimited terminations use current slab, both using 21/30 for one to five and one from five with upper boundary zero.
4. Unlimited resignation uses current slab at one third of 21/30 for one to three, two thirds for three to five and 21/30 from five with upper boundary zero.

**Edge cases**

- All use exact completed years, minimum one and zero fraction for years zero to one.
- Limited contracts sum slabs and unlimited terminations use current slab, both using 21/30 for one to five and one from five with upper boundary zero.
- Unlimited resignation uses current slab at one third of 21/30 for one to three, two thirds for three to five and 21/30 from five with upper boundary zero.

**Evidence** [company.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L16-L17) `make_company_fixtures`; [setup.py L7–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/united_arab_emirates/setup.py#L7-L8) `setup`; [setup.py L11–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/united_arab_emirates/setup.py#L11-L15) `create_gratuity_rules_for_uae`; [setup.py L18–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/united_arab_emirates/setup.py#L18-L57) `get_gratuity_rules`; [company.py L12–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L12-L17) `make_company_fixtures`; [company.py L41–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L41-L44) `run_regional_setup`

---

<a id="h-claims-lifecycle-263"></a>

### H-CLAIMS-LIFECYCLE-263 · Initialize payroll and advance accounts

`defaulting` · trigger `on_update` · applies to Company · confidence high

Unless `ignore_chart_of_accounts` is set, independently fill missing `default_payroll_payable_account` and `default_employee_advance_account` with one non-group company account named by the translated payroll payable or employee advances label respectively. Persist even an empty lookup.

**Conditions**

- Unless `ignore_chart_of_accounts` is set, independently fill missing `default_payroll_payable_account` and `default_employee_advance_account` with one non-group company account named by the translated payroll payable or employee advances label respectively.

**Edge cases**

- Unless `ignore_chart_of_accounts` is set, independently fill missing `default_payroll_payable_account` and `default_employee_advance_account` with one non-group company account named by the translated payroll payable or employee advances label respectively.
- Persist even an empty lookup.

**Evidence** [company.py L100–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L100-L116) `set_default_hr_accounts`; [hooks.py L183–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L183-L189) `<module>`

---

<a id="h-claims-lifecycle-264"></a>

### H-CLAIMS-LIFECYCLE-264 · Backfill missing claim mappings

`automation` · trigger `on_update` · applies to Company · confidence high

Unless `ignore_chart_of_accounts` is set, every Company update goes through all Expense Claim Types. A type that already has an account row for the company is skipped. For the first type that needs one, a single claim expense account is found or created ([H-CLAIMS-LIFECYCLE-265](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-265)); if none can be obtained the whole process stops. The company and account are appended to each affected type, which is saved ignoring permissions.

**Conditions**

- Unless `ignore_chart_of_accounts` is set scan all expense types.
- Skip existing company mappings, obtain one reusable claim expense account lazily and stop entirely if unavailable.

**Edge cases**

- Each save runs the type validations of [H-CLAIMS-LIFECYCLE-201](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-201) and [H-CLAIMS-LIFECYCLE-202](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-202), so an invalid existing row on a type makes the company save fail.

**Evidence** [company.py L119–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L119-L135) `set_expense_claim_type_accounts`; [hooks.py L183–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L183-L189) `<module>`

---

<a id="h-claims-lifecycle-265"></a>

### H-CLAIMS-LIFECYCLE-265 · Resolve or create claim expense account

`defaulting` · trigger `called-by:set_expense_claim_type_accounts` · applies to Company · confidence high

The company's non-group account named with the translated text for Expense Claims is reused if it exists. Otherwise a parent is chosen: the company's group account with the translated name for Indirect Expenses, else the first group account with root type Expense ordered by the left tree boundary. With no parent nothing is returned. Otherwise a new account of that name is inserted under the parent with account type Expense Account and root type Expense, ignoring permissions, and its name is returned.

**Conditions**

- Otherwise choose the company’s translated Indirect Expenses group then the first Expense group ordered by left tree boundary.
- Without a parent return null.
- Otherwise insert the named Expense Account under it with Expense root ignoring permissions and return its name.

**Edge cases**

- Otherwise choose the company’s translated Indirect Expenses group then the first Expense group ordered by left tree boundary.
- Otherwise insert the named Expense Account under it with Expense root ignoring permissions and return its name.

**Evidence** [company.py L138–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L138-L168) `get_or_create_expense_claim_account`

---

<a id="h-claims-lifecycle-266"></a>

### H-CLAIMS-LIFECYCLE-266 · Validate payroll payable

`validation` · trigger `validate` · applies to Company · confidence high

When supplied require the default payroll payable account to belong to the company and its locally cached currency, falling back to the account company default, to equal company default currency. Skip absent accounts.

**Conditions**

- When supplied require the default payroll payable account to belong to the company and its locally cached currency, falling back to the account company default, to equal company default currency.
- Skip absent accounts.

**Refused when**

- For wrong company identify account and company.
- For wrong currency request a matching payroll payable account.

**Edge cases**

- Skip absent accounts.

**Evidence** [company.py L171–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L171-L186) `validate_default_accounts`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `<module>`; [hooks.py L182–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L182-L184) `<module>`

---

<a id="h-claims-lifecycle-267"></a>

### H-CLAIMS-LIFECYCLE-267 · Delete configured company records

`state` · trigger `on_trash` · applies to Company · confidence high

When a Company is deleted, for each document type listed in the `company_data_to_be_ignored` hook all records with that company are removed by a direct database delete, without document events, permission checks or a test of document status. HR lists Salary Component Account, Expense Claim Account, Salary Structure, Salary Structure Assignment, Payroll Period, Income Tax Slab, Leave Period, Leave Policy Assignment and the onboarding and separation templates.

**Conditions**

- For each `company_data_to_be_ignored` hook type fetch all names matching company and directly delete those records if any.

**Edge cases**

- Submitted records are deleted too.
- Child rows of the deleted parents are not named by this delete.

**Porting notes**

- ERPNext's transaction deletion record reads the same hook to leave these types alone, so the one list has two opposite uses.

**Evidence** [company.py L189–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L189-L191) `handle_linked_docs`; [company.py L194–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L194-L202) `delete_docs_with_company_field`; [hooks.py L189–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L189-L189) `<module>`; [hooks.py L401–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L401-L412) `<module>`; [transaction_deletion_record.py L1239–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1239-L1239) `<module>`

---

<a id="h-claims-lifecycle-268"></a>

### H-CLAIMS-LIFECYCLE-268 · Clear singleton company values

`state` · trigger `on_trash` · applies to Company · confidence high

Find HR and Payroll singleton types containing any Company Link field. For those types blank Singles entries only where field is company and value equals deleted company.

**Conditions**

- For those types blank Singles entries only where field is company and value equals deleted company.

**Evidence** [company.py L191–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L191-L191) `handle_linked_docs`; [company.py L205–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L205-L217) `clear_company_field_for_single_doctypes`; [company.py L220–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/company.py#L220-L238) `get_single_doctypes_with_company_field`; [hooks.py L189–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L189-L189) `<module>`

---

<a id="h-claims-lifecycle-269"></a>

### H-CLAIMS-LIFECYCLE-269 · Extend employee dashboard

`integration` · trigger `called-by:get_dashboard_for_employee` · applies to Employee · confidence high

The Employee dashboard gains these groups: Attendance, Attendance Request, Employee Checkin; Leave Application, Leave Allocation, Leave Policy Assignment, Holiday List Assignment; Employee Onboarding, Transfer, Promotion, Grievance; Employee Separation, Exit Interview, Full and Final Statement, Salary Withholding; Shift Request and Assignment; Expense Claim, Travel Request, Employee Advance; Employee Benefit Application and Claim; Salary Structure Assignment, Salary Slip, Additional Salary, Timesheet, Employee Incentive, Retention Bonus, Bank Account, Overtime Slip, Arrear, Payroll Correction; Training Event, Result, Feedback, Employee Skill Map; Appraisal; Contract. Records link through field `employee`, except Bank Account (`party`), Contract (`party_name`), Employee Grievance (`raised_by`) and Holiday List Assignment (`assigned_to`). The `party_name` link is restricted to Employee by `party_type`, and the `assigned_to` link by `applicable_for`. An attendance heat map is enabled, fed by `get_timeline_data`.

**Evidence** [dashboard_overrides.py L7–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/dashboard_overrides.py#L7-L86) `get_dashboard_for_employee`; [hooks.py L348–348](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L348-L348) `<module>`

---

<a id="h-claims-lifecycle-270"></a>

### H-CLAIMS-LIFECYCLE-270 · Extend related dashboards

`integration` · trigger `called-by:get_dashboard_for_holiday_list` · applies to Holiday List, Timesheet, Task, Project, Bank Account · confidence high

Holiday List adds Leave Period through `optional_holiday_list` plus Shift Type and Holiday List Assignment. Timesheet adds Salary Slip and both Project and Task add Expense Claim. Bank Account appends Payroll Entry only to the first section labelled Transactions if present.

**Conditions**

- Bank Account appends Payroll Entry only to the first section labelled Transactions if present.

**Steps**

1. Holiday List adds Leave Period through `optional_holiday_list` plus Shift Type and Holiday List Assignment.
2. Timesheet adds Salary Slip and both Project and Task add Expense Claim.
3. Bank Account appends Payroll Entry only to the first section labelled Transactions if present.

**Evidence** [dashboard_overrides.py L89–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/dashboard_overrides.py#L89-L94) `get_dashboard_for_holiday_list`; [dashboard_overrides.py L97–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/dashboard_overrides.py#L97-L100) `get_dashboard_for_timesheet`; [dashboard_overrides.py L103–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/dashboard_overrides.py#L103-L108) `get_dashboard_for_project`; [dashboard_overrides.py L111–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/dashboard_overrides.py#L111-L117) `get_dashboard_for_bank_account`; [hooks.py L349–353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L349-L353) `<module>`

---

<a id="h-claims-lifecycle-271"></a>

### H-CLAIMS-LIFECYCLE-271 · Choose employee identifier

`naming` · trigger `autoname` · applies to Employee · confidence high

A new Employee is named according to HR Settings `emp_created_by`. Naming Series uses the record's series, or the type's default, with five counter positions. Employee Number uses `employee_number` as the name. Full Name uses the non-empty first, middle and last names joined with spaces. The resulting name is copied to the `employee` field.

**Conditions**

- The naming method must be configured.

**Settings**

- HR Settings `emp_created_by` defaults to Naming Series.

**Refused when**

- No naming method is configured in HR Settings: the user is asked to set up employee naming.
- Series mode finds no series on the record or in the type options.

**Edge cases**

- If Employee Number mode is used with a blank number, naming continues with the type's configured naming option, which is the naming series ([H-CLAIMS-LIFECYCLE-601](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-601)).
- A matching Document Naming Rule names the record before this method runs.

**Evidence** [employee_master.py L25–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L25-L38) `EmployeeMaster.autoname`; [hooks.py L168–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L168-L168) `<module>`; [hr_settings.json L73–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L73-L80) `<module>`; [naming.py L261–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L261-L269) `set_name_by_naming_series`; [employee.py L156–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L156-L159) `Employee.set_employee_name`; [naming.py L189–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L189-L193) `set_new_name`; [employee.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.json#L6-L6) `<module>`

---

<a id="h-claims-lifecycle-272"></a>

### H-CLAIMS-LIFECYCLE-272 · Protect self-service fields

`permission` · trigger `validate` · applies to Employee · confidence high

After inherited validation check only existing records previously linked to the session user when permissions are enforced. Exempt users with base-level write rights through a role other than Employee or Employee Self Service. Block changes to `user_id`, `create_user_permission`, company, `leave_approver`, `expense_approver` or `shift_request_approver`. Other changes pass this check.

**Conditions**

- After inherited validation check only existing records previously linked to the session user when permissions are enforced.

**Refused when**

- If protected fields changed deny the edit and list their translated labels.

**Evidence** [employee_master.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L13-L21) `<module>`; [employee_master.py L40–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L40-L42) `EmployeeMaster.validate`; [employee_master.py L44–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L44-L60) `EmployeeMaster.validate_hr_managed_fields`; [employee_master.py L62–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L62-L68) `EmployeeMaster.can_manage_employees`; [hooks.py L168–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L168-L168) `<module>`

**Tests cited** `TestEmployeeMaster.test_employee_cannot_set_own_approvers`, `TestEmployeeMaster.test_employee_cannot_remove_own_user_permissions`, `TestEmployeeMaster.test_employee_can_update_own_details`, `TestEmployeeMaster.test_hr_can_set_approvers`

---

<a id="h-claims-lifecycle-273"></a>

### H-CLAIMS-LIFECYCLE-273 · Link an unfinished onboarding

`validation` · trigger `validate of Employee (every insert and save)` · applies to Employee · confidence high

When an Employee is validated, its `job_offer`, or failing that its `job_applicant`, selects submitted Employee Onboarding records whose boarding status is not Completed; without either value nothing happens. The first record returned is loaded. Every activity flagged `required_for_employee_creation` must have a task with status Completed or Cancelled; then the onboarding's `employee` field is set to this employee. Because this runs on every save, later edits of the employee are also refused while such a task is unfinished and the onboarding is not Completed.

**Conditions**

- Use job offer if present otherwise applicant and skip without either.
- Select submitted onboardings not Completed and take the first without explicit ordering.

**Refused when**

- A required onboarding task is not Completed or Cancelled: the save is refused because mandatory tasks are unfinished.
- The onboarding validator also refuses an unsubmitted record, asking to submit it; the search here returns only submitted records.

**Edge cases**

- Use job offer if present otherwise applicant and skip without either.

**Evidence** [employee_master.py L71–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L71-L88) `validate_onboarding_process`; [hooks.py L221–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L221-L221) `<module>`; [employee_onboarding.py L38–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L38-L51) `EmployeeOnboarding.validate_employee_creation`; [employee_onboarding.py L38–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L38-L51) `EmployeeOnboarding.validate_employee_creation`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-274"></a>

### H-CLAIMS-LIFECYCLE-274 · Refresh employee resource

`automation` · trigger `on_update` · applies to Employee · confidence high

Employee updates and completed deletions trigger employee resource refetch after commit for the linked user or session user when absent.

**Conditions**

- Employee updates and completed deletions trigger employee resource refetch after commit for the linked user or session user when absent.

**Evidence** [employee_master.py L91–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L91-L94) `publish_update`; [hooks.py L221–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L221-L232) `<module>`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`

---

<a id="h-claims-lifecycle-275"></a>

### H-CLAIMS-LIFECYCLE-275 · Resolve offer on hire

`defaulting` · trigger `after_insert` · applies to Employee · confidence high

Use an explicit offer before searching the applicant’s newest noncancelled offer by descending creation time. Without a name return null. Disregard a loaded cancelled document without retrying by applicant.

**Conditions**

- Use an explicit offer before searching the applicant’s newest noncancelled offer by descending creation time.
- Without a name return null.
- Disregard a loaded cancelled document without retrying by applicant.

**Steps**

1. Use an explicit offer before searching the applicant’s newest noncancelled offer by descending creation time.
2. Without a name return null.
3. Disregard a loaded cancelled document without retrying by applicant.

**Evidence** [employee_master.py L97–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L97-L101) `update_job_applicant_and_offer`; [employee_master.py L141–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L141-L154) `get_linked_job_offer`; [hooks.py L226–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L226-L228) `<module>`

---

<a id="h-claims-lifecycle-276"></a>

### H-CLAIMS-LIFECYCLE-276 · Accept recruitment documents

`state` · trigger `after_insert` · applies to Employee · confidence high

A resolved offer with Rejected or Cancelled status causes a warning and skips even applicant changes. Otherwise directly mark a linked applicant Accepted unless already accepted and announce the change. If an offer exists and is not Accepted set it Accepted and save ignoring mandatory fields and permissions. Announce and prompt for later submission for a draft without submitting it here.

**Conditions**

- Otherwise directly mark a linked applicant Accepted unless already accepted and announce the change.
- If an offer exists and is not Accepted set it Accepted and save ignoring mandatory fields and permissions.
- Announce and prompt for later submission for a draft without submitting it here.

**Steps**

1. A resolved offer with Rejected or Cancelled status causes a warning and skips even applicant changes.
2. Otherwise directly mark a linked applicant Accepted unless already accepted and announce the change.
3. If an offer exists and is not Accepted set it Accepted and save ignoring mandatory fields and permissions.
4. Announce and prompt for later submission for a draft without submitting it here.

**Edge cases**

- Otherwise directly mark a linked applicant Accepted unless already accepted and announce the change.

**Evidence** [employee_master.py L102–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L102-L138) `update_job_applicant_and_offer`; [hooks.py L226–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L226-L228) `<module>`

---

<a id="h-claims-lifecycle-277"></a>

### H-CLAIMS-LIFECYCLE-277 · Grant reviewer roles

`automation` · trigger `on_update` · applies to Employee · confidence high

For each populated leave or expense approver load its User and add the respective Leave Approver or Expense Approver role ignoring permission. No shift role grant or removal occurs here.

**Conditions**

- For each populated leave or expense approver load its User and add the respective Leave Approver or Expense Approver role ignoring permission.

**Edge cases**

- No shift role grant or removal occurs here.

**Evidence** [employee_master.py L157–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L157-L167) `update_approver_role`; [hooks.py L222–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L222-L225) `<module>`

**Tests cited** `TestEmployeeMaster.test_hr_can_set_approvers`

---

<a id="h-claims-lifecycle-278"></a>

### H-CLAIMS-LIFECYCLE-278 · Retain roles during user edits

`automation` · trigger `validate of User` · applies to User · confidence high

During User validation check separately for any Employee naming this user for leave or expense approvals. Append the corresponding set of approver roles only if nonempty without status filtering.

**Conditions**

- During User validation check separately for any Employee naming this user for leave or expense approvals.
- Append the corresponding set of approver roles only if nonempty without status filtering.

**Evidence** [employee_master.py L170–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L170-L179) `update_approver_user_roles`; [hooks.py L179–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L179-L181) `<module>`

---

<a id="h-claims-lifecycle-279"></a>

### H-CLAIMS-LIFECYCLE-279 · Release transfer reference

`state` · trigger `on_trash` · applies to Employee · confidence high

When deleting an Employee referenced as `new_employee_id` by a submitted transfer clear the link on one matching transfer. Draft and cancelled transfers are ignored.

**Conditions**

- When deleting an Employee referenced as `new_employee_id` by a submitted transfer clear the link on one matching transfer.

**Evidence** [employee_master.py L182–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L182-L186) `update_employee_transfer`; [hooks.py L231–231](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L231-L231) `<module>`

**Tests cited** `TestEmployeeTransfer.test_new_employee_creation`

---

<a id="h-claims-lifecycle-280"></a>

### H-CLAIMS-LIFECYCLE-280 · Attendance timeline

`permission` · trigger `api:hrms.overrides.employee_master.get_timeline_data` · applies to Employee · confidence high

The timeline method accepts only the Employee type and requires read permission on that employee and on Attendance. It returns the dashboard's linked counts (empty during migration or installation, or on a statement timeout under a one-second query limit) and a map from the Unix timestamp of each attendance date to the number of submitted Attendance records with status Present or Half Day. Only dates strictly after the database's current date minus one year are included, with no upper bound. The counts come from a direct database query that applies no user permissions and no company filter, and a Half Day counts as one record whatever its half-day status.

**Conditions**

- The type is Employee and both read checks pass.

**Steps**

1. Refuse other types and check both permissions.
2. Read the linked counts.
3. Count the matching attendance rows per date.

**Refused when**

- A `doctype` other than `Employee` is refused.
- A user without read access to that employee is refused.
- A user without read access to `Attendance` is refused.

**Edge cases**

- There is no half weighting and no upper date cutoff.

**Evidence** [employee_master.py L189–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L189-L225) `get_timeline_data`; [notifications.py L243–260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/notifications.py#L243-L260) `get_open_count`; [test_api.py L37–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/tests/test_api.py#L37-L40) `TestAPI.test_get_timeline_data_only_for_employee`

**Tests cited** `TestAPI.test_get_timeline_data_only_for_employee`

---

<a id="h-claims-lifecycle-281"></a>

### H-CLAIMS-LIFECYCLE-281 · Gate assignment shortcuts

`permission` · trigger `api:hrms.overrides.employee_master.get_assignable_masters` · applies to Employee · confidence high

Return a boolean each for Leave Policy, Salary Structure and Shift Schedule. Require type selection permission and at least one visible submitted match using limit one. Only salary structures must also be active Yes and match the supplied company.

**Conditions**

- Only salary structures must also be active Yes and match the supplied company.

**Evidence** [employee_master.py L228–241](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L228-L241) `get_assignable_masters`

---

<a id="h-claims-lifecycle-282"></a>

### H-CLAIMS-LIFECYCLE-282 · Suggest retirement date

`calculation` · trigger `api:hrms.overrides.employee_master.get_retirement_date` · applies to Employee · confidence high

For a supplied birth date add configured integer years and return year-month-day with padded month and day. Missing input or a value error yields no result. When HR Settings `retirement_age` is empty or zero, 60 years is used.

**Conditions**

- The caller supplies a birth date.

**Settings**

- HR Settings `retirement_age` is nonnegative and falls back to 60 when false.
- HR Settings `retirement_age`, falling back to 60.

**Edge cases**

- Missing input or a value error yields no result.

**Formula**

Retirement date = birth date + `retirement_age` years.

**Evidence** [employee_master.py L244–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L244-L253) `get_retirement_date`; [hr_settings.json L67–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L67-L72) `<module>`

---

<a id="h-claims-lifecycle-283"></a>

### H-CLAIMS-LIFECYCLE-283 · Control overview access

`permission` · trigger `called-by:check_access` · applies to Employee · confidence high

The overview payload, the transaction list and the activity check each first require read permission on the individual `employee`; refusal stops the request before any company or employee data is returned. On success the permission check returns the employee's `company`. Payroll visibility is decided separately by general read permission on `Salary Slip`, not per slip or per employee.

**Conditions**

- The caller has read permission on that `Employee` record.

**Refused when**

- If employee read is denied refuse access.

**Evidence** [employee_overview.py L58–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L58-L61) `check_access`; [employee_overview.py L64–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L64-L65) `payroll_access`; [employee_overview.py L22–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L22-L23) `get_employee_overview`; [employee_overview.py L292–293](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L292-L293) `get_employee_transactions`; [employee_overview.py L379–380](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L379-L380) `has_activity`

**Tests cited** `TestEmployeeOverview.test_user_without_employee_access_is_refused`

---

<a id="h-claims-lifecycle-284"></a>

### H-CLAIMS-LIFECYCLE-284 · Resolve overview period

`defaulting` · trigger `api:hrms.overrides.employee_overview.get_employee_overview` · applies to Employee · confidence high

After employee authorization use today as reference. Last 12 Months begins on the first day eleven months earlier and This Quarter on the first day of the calendar quarter. Both end today. Last Fiscal Year uses the full company year covering the day before current year start if found. Otherwise use current fiscal start through earlier of today and fiscal end. Invalid choices become Current Fiscal Year. Without a current fiscal year use today minus twelve months through today. Return employee, company, cached company currency, period, string dates, payroll access and section results.

**Conditions**

- After employee authorization use today as reference.
- Last Fiscal Year uses the full company year covering the day before current year start if found.
- Otherwise use current fiscal start through earlier of today and fiscal end.
- Without a current fiscal year use today minus twelve months through today.

**Steps**

1. After employee authorization use today as reference.
2. Last 12 Months begins on the first day eleven months earlier and This Quarter on the first day of the calendar quarter.
3. Both end today.
4. Last Fiscal Year uses the full company year covering the day before current year start if found.
5. Otherwise use current fiscal start through earlier of today and fiscal end.
6. Invalid choices become Current Fiscal Year.
7. Without a current fiscal year use today minus twelve months through today.
8. Return employee, company, cached company currency, period, string dates, payroll access and section results.

**Edge cases**

- Otherwise use current fiscal start through earlier of today and fiscal end.

**Evidence** [employee_overview.py L21–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L21-L55) `get_employee_overview`; [customer_overview.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L11-L11) `<module>`; [customer_overview.py L132–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L132-L151) `resolve_period`

---

<a id="h-claims-lifecycle-285"></a>

### H-CLAIMS-LIFECYCLE-285 · Isolate dashboard failures

`automation` · trigger `api:hrms.overrides.employee_overview.get_employee_overview` · applies to Employee · confidence high

The overview computes four sections independently: `pay` for the chosen period, `attendance` from the period start to the earlier of the period end and today, `leave` as of today, and `pipeline`, which takes no period. If a section raises any exception it is returned as null, `errors` holds 1 under that section's key, the error is logged and the remaining sections are still computed, so the request itself does not fail.

**Conditions**

- The employee permission check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) has passed; that check is outside the per-section isolation.

**Evidence** [employee_overview.py L22–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L22-L55) `get_employee_overview`

---

<a id="h-claims-lifecycle-286"></a>

### H-CLAIMS-LIFECYCLE-286 · Compare employee pay

`calculation` · trigger `called-by:pay` · applies to Employee · confidence high

Without Salary Slip read permission return null. Count accessible submitted slips by employee and company with start date inside the inclusive period and sum base gross and net separately, using zero for null sums. Repeat with both endpoints shifted back 12 months. Return current value, count and change for each, with null change for zero prior value.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- Without Salary Slip read permission return null.
- Return current value, count and change for each, with null change for zero prior value.

**Steps**

1. Without Salary Slip read permission return null.
2. Count accessible submitted slips by employee and company with start date inside the inclusive period and sum base gross and net separately, using zero for null sums.
3. Repeat with both endpoints shifted back 12 months.
4. Return current value, count and change for each, with null change for zero prior value.

**Edge cases**

- The gross and net values are the database sums of `base_gross_pay` and `base_net_pay` with no rounding applied; only the percentage change is rounded, to 1 decimal.
- The single current-period slip `count` is reported under both `gross` and `net`; the previous-period count is discarded.
- The percentage change is null when the previous-period value is zero.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Change = round((current − previous) / absolute previous × 100, 1).

**Evidence** [employee_overview.py L64–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L64-L65) `payroll_access`; [employee_overview.py L68–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L68-L79) `slip_totals`; [employee_overview.py L82–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L82-L89) `slip_filters`; [employee_overview.py L92–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L92-L99) `pay`; [employee_overview.py L132–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L132-L136) `pay`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [customer_overview.py L500–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L500-L503) `pct_change`

**Tests cited** `TestEmployeeOverview.test_pay_matches_submitted_slips`, `TestEmployeeOverview.test_pay_leaves_out_slips_from_other_companies`

---

<a id="h-claims-lifecycle-287"></a>

### H-CLAIMS-LIFECYCLE-287 · Build pay series

`calculation` · trigger `called-by:pay` · applies to Employee · confidence high

With payroll access group permitted submitted employee and company slips in the inclusive start date interval by exact start date then accumulate gross and net base sums by month. Emit one point per month from start month through end month in order, zero filling gaps, with abbreviated month and month-year title.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- Payroll access is granted and the salary slip is submitted for the requested employee and company.

**Edge cases**

- Emit one point per month from start month through end month in order, zero filling gaps, with abbreviated month and month-year title.

**Formula**

Monthly gross and net each equal the sum of their corresponding start-date totals for that month.

**Evidence** [employee_overview.py L82–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L82-L89) `slip_filters`; [employee_overview.py L92–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L92-L96) `pay`; [employee_overview.py L101–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L101-L136) `pay`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="h-claims-lifecycle-288"></a>

### H-CLAIMS-LIFECYCLE-288 · Measure attendance

`calculation` · trigger `called-by:get_employee_overview` · applies to Employee · confidence high

Without Attendance read access return null. Group visible submitted employee rows in the inclusive window by status and half-day status. Count Present, Work From Home, Half Day, On Leave and Absent only and sum for marked. Worked counts full present and home days and half of Half Day except those marked Absent. Working days include all tracked statuses except On Leave. Return null rate without working days. No company filter is applied, so attendance from every company counts. The result returns the per-status `counts`, `marked`, the unrounded `days_worked` and the `rate`.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- Without Attendance read access return null.
- Count Present, Work From Home, Half Day, On Leave and Absent only and sum for marked.
- Worked counts full present and home days and half of Half Day except those marked Absent.
- Working days include all tracked statuses except On Leave.
- Return null rate without working days.

**Steps**

1. Without Attendance read access return null.
2. Group visible submitted employee rows in the inclusive window by status and half-day status.
3. Count Present, Work From Home, Half Day, On Leave and Absent only and sum for marked.
4. Worked counts full present and home days and half of Half Day except those marked Absent.
5. Working days include all tracked statuses except On Leave.
6. Return null rate without working days.

**Edge cases**

- A Half Day whose `half_day_status` is Absent adds nothing to worked days but still counts as one working day.
- Attendance rows are not filtered by company.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Rate = round(worked / working days × 100, 1).

**Evidence** [employee_overview.py L139–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L139-L169) `attendance`; [employee_overview.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L15-L15) `<module>`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

**Tests cited** `TestEmployeeOverview.test_attendance_rate_counts_half_days`

---

<a id="h-claims-lifecycle-289"></a>

### H-CLAIMS-LIFECYCLE-289 · Summarize available leave

`calculation` · trigger `called-by:get_employee_overview` · applies to Employee · confidence high

Without Leave Allocation read access return null. For current allocations count usage and pending through full allocation period, reversing signed usage for taken. Remaining includes allocated leave plus signed usage and manual expiry, excluding unused carry-forward after its expiry when applicable. Use uncapped balance, round each type’s remaining, total, taken and pending, sort by decreasing remaining and sum rounded remaining and pending separately.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- Without Leave Allocation read access return null.
- Remaining includes allocated leave plus signed usage and manual expiry, excluding unused carry-forward after its expiry when applicable.

**Steps**

1. Without Leave Allocation read access return null.
2. For current allocations count usage and pending through full allocation period, reversing signed usage for taken.
3. Remaining includes allocated leave plus signed usage and manual expiry, excluding unused carry-forward after its expiry when applicable.
4. Use uncapped balance, round each type’s remaining, total, taken and pending, sort by decreasing remaining and sum rounded remaining and pending separately.

**Settings**

- System Settings `float_precision` defaults here to two when false.

**Formula**

Total remaining and pending each equal the sum of the corresponding rounded balances by type.

**Evidence** [employee_overview.py L172–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L172-L194) `leave_balances`; [leave_application.py L1009–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1043) `get_leave_details`; [leave_application.py L1080–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1080-L1104) `get_leave_balance_on`; [leave_application.py L1202–1248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1202-L1248) `<module>`

---

<a id="h-claims-lifecycle-290"></a>

### H-CLAIMS-LIFECYCLE-290 · Limit pipeline tiles

`permission` · trigger `called-by:get_employee_overview` · applies to Employee · confidence high

Check read rights separately on Leave Application, Expense Claim and Employee Advance. Include only permitted categories and return an empty mapping if none.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- Include only permitted categories and return an empty mapping if none.

**Edge cases**

- Include only permitted categories and return an empty mapping if none.

**Evidence** [employee_overview.py L197–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L197-L205) `pipeline`

---

<a id="h-claims-lifecycle-291"></a>

### H-CLAIMS-LIFECYCLE-291 · Count outstanding leave requests

`calculation` · trigger `called-by:pipeline` · applies to Employee · confidence high

For visible Open drafts of this employee sum total leave days and count records and those starting on or before today. Missing sums become zero. No period or company filter applies.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- For visible Open drafts of this employee sum total leave days and count records and those starting on or before today.

**Steps**

1. For visible Open drafts of this employee sum total leave days and count records and those starting on or before today.
2. Missing sums become zero.
3. No period or company filter applies.

**Edge cases**

- Missing sums become zero.
- No period or company filter applies.

**Formula**

Started = count of qualifying applications with start date on or before today.

**Evidence** [employee_overview.py L217–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L217-L228) `open_leave_requests`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="h-claims-lifecycle-292"></a>

### H-CLAIMS-LIFECYCLE-292 · Value claims in pipeline

`calculation` · trigger `called-by:pipeline` · applies to Employee · confidence high

For visible employee and company claims count and value drafts with Draft approval separately from submitted Approved claims with Unpaid or Partially Paid status. Multiply each amount by its stored exchange rate and round each aggregate to two places with absent sums zero.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- The employee and company match and the claim is visible to the caller.

**Edge cases**

- Multiply each amount by its stored exchange rate and round each aggregate to two places with absent sums zero.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Awaiting = sum of total claimed × rate. Unpaid = sum of (grand total − reimbursement) × rate.

**Evidence** [employee_overview.py L231–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L231-L258) `claim_tiles`; [employee_overview.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L16-L16) `<module>`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="h-claims-lifecycle-293"></a>

### H-CLAIMS-LIFECYCLE-293 · Choose advance display rate

`calculation` · trigger `called-by:advance_tile` · applies to Employee · confidence high

The display rate of an advance is 1 when its currency equals the overview currency. Otherwise it is `base_paid_amount` divided by `paid_amount` when both are nonzero, and failing that the exchange rate from the advance currency to the overview currency on `posting_date`. The rate lookup uses the latest stored Currency Exchange record dated on or before that date, then the inverse of an opposite-direction record; with no usable record and the external service disabled or failing it yields zero, so the advance is valued at zero without an error.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- Otherwise divide base paid by paid if both numeric amounts are nonzero.

**Steps**

1. Use one in company currency.
2. Otherwise divide base paid by paid if both numeric amounts are nonzero.
3. Failing that obtain numeric exchange rate from advance currency to company currency on posting date.

**Settings**

- Accounts Settings `allow_stale`; when off, stored records older than `stale_days` before the date are ignored.
- Currency Exchange Settings `disabled` makes the lookup return zero when no stored record applies.
- Accounts Settings `allow_pegged_currencies_exchange_rates` applies pegged currency rates.

**Refused when**

- An unknown currency is refused.
- An unusable transaction date is refused.
- Fetching a rate from the external provider is refused for a user who is not a system user; inside the overview this empties the whole pipeline section ([H-CLAIMS-LIFECYCLE-285](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-285)).

**Edge cases**

- Otherwise divide base paid by paid if both numeric amounts are nonzero.

**Formula**

Effective rate = `base_paid_amount` / `paid_amount` when available for foreign advances.

**Evidence** [employee_overview.py L208–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L208-L214) `advance_rate`; [utils.py L101–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L134) `get_exchange_rate`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [utils.py L136–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L157) `get_exchange_rate`; [utils.py L201–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L201-L210) `get_exchange_rate`; [employee_overview.py L279–280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L279-L280) `advance_tile`

---

<a id="h-claims-lifecycle-294"></a>

### H-CLAIMS-LIFECYCLE-294 · Value open advances

`calculation` · trigger `called-by:pipeline` · applies to Employee · confidence high

For every visible submitted advance of employee and company add positive paid less claimed and returned to settlement value after conversion. Independently for Unpaid or Partially Paid status add converted requested less paid to payment value without flooring. Count distinct names contributing to either measure. Round both totals to two places.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- For every visible submitted advance of employee and company add positive paid less claimed and returned to settlement value after conversion.
- Independently for Unpaid or Partially Paid status add converted requested less paid to payment value without flooring.

**Steps**

1. For every visible submitted advance of employee and company add positive paid less claimed and returned to settlement value after conversion.
2. Independently for Unpaid or Partially Paid status add converted requested less paid to payment value without flooring.
3. Count distinct names contributing to either measure.
4. Round both totals to two places.

**Edge cases**

- The display rate is resolved for every submitted advance, including those that contribute to neither total, so a rate failure on any one of them fails the whole pipeline section.
- The amount still to pay is not floored at zero, while the amount to settle counts only positive balances.
- Rows are not rounded individually; only the two totals are rounded to 2 decimals.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Settlement = sum of positive unsettled balances × respective rates. Payment = sum of eligible unpaid portions × respective rates.

**Evidence** [employee_overview.py L261–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L261-L288) `advance_tile`; [employee_overview.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L17-L17) `<module>`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

**Tests cited** `TestEmployeeOverview.test_unpaid_advance_is_yet_to_be_paid`

---

<a id="h-claims-lifecycle-295"></a>

### H-CLAIMS-LIFECYCLE-295 · Merge recent transactions

`integration` · trigger `api:hrms.overrides.employee_overview.get_employee_transactions` · applies to Employee · confidence high

After the employee access check, the recent-transaction request uses the single requested type when `doc_type` is Salary Slip, Leave Application, Expense Claim or Employee Advance; any other value returns all four. The limit is the integer value of `limit`, 20 when that is zero or not a number, capped at 100 with no lower bound. For each type the caller may read, up to that many rows are fetched; all rows are sorted by date and then name, both descending, and cut to the limit. A negative `limit` is passed to each type's query and, because the merged list is sliced, removes that many rows from its end.

**Conditions**

- The employee permission check has passed.

**Steps**

1. Check employee access.
2. Derive the limit and the list of types.
3. Fetch rows for each readable type, merge, sort and slice.

**Edge cases**

- Values above 100 become 100.
- A `limit` of 0 or a non-numeric value becomes 20.

**Porting notes**

- Clamp the limit to a positive range in a new system.

**Open questions**

- How the list query treats a negative limit was not established.

**Evidence** [employee_overview.py L291–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L291-L304) `get_employee_transactions`; [employee_overview.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L18-L18) `<module>`; [employee_overview.py L292–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L292-L304) `get_employee_transactions`

---

<a id="h-claims-lifecycle-296"></a>

### H-CLAIMS-LIFECYCLE-296 · Select transaction rows

`integration` · trigger `called-by:get_employee_transactions` · applies to Employee · confidence high

For this employee without company filter use permission-aware lists of submitted salary slips and advances and noncancelled leave applications and claims. Use start date for slips, leave start for applications and posting date otherwise. Order each by date then creation descending with supplied limit. Include name, type, translated type label, string date, status, amount, outstanding, currency and numeric days only for leave.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- For this employee without company filter use permission-aware lists of submitted salary slips and advances and noncancelled leave applications and claims.
- Use start date for slips, leave start for applications and posting date otherwise.
- Include name, type, translated type label, string date, status, amount, outstanding, currency and numeric days only for leave.

**Steps**

1. For this employee without company filter use permission-aware lists of submitted salary slips and advances and noncancelled leave applications and claims.
2. Use start date for slips, leave start for applications and posting date otherwise.
3. Order each by date then creation descending with supplied limit.
4. Include name, type, translated type label, string date, status, amount, outstanding, currency and numeric days only for leave.

**Edge cases**

- Use start date for slips, leave start for applications and posting date otherwise.

**Evidence** [employee_overview.py L307–351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L307-L351) `transaction_rows`

---

<a id="h-claims-lifecycle-297"></a>

### H-CLAIMS-LIFECYCLE-297 · Present transaction values

`calculation` · trigger `called-by:transaction_rows` · applies to Employee · confidence high

Use company default currency except advance currency for advances. Slips show numeric base net, leave shows no amount, claims show total claimed times rate and advances show requested amount. Outstanding is null except submitted claims and all returned advance records. For claims use rate one when false. Apply no explicit rounding or floor.

**Conditions**

- The employee read check in [H-CLAIMS-LIFECYCLE-283](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-283) must succeed.
- Use company default currency except advance currency for advances.
- Outstanding is null except submitted claims and all returned advance records.
- For claims use rate one when false.

**Steps**

1. Use company default currency except advance currency for advances.
2. Slips show numeric base net, leave shows no amount, claims show total claimed times rate and advances show requested amount.
3. Outstanding is null except submitted claims and all returned advance records.
4. For claims use rate one when false.
5. Apply no explicit rounding or floor.

**Edge cases**

- Slips show numeric base net, leave shows no amount, claims show total claimed times rate and advances show requested amount.
- Apply no explicit rounding or floor.

**Formula**

Claim outstanding = (grand total − reimbursement) × rate. Advance outstanding = paid − claimed − returned.

**Evidence** [employee_overview.py L309–326](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L309-L326) `transaction_rows`; [employee_overview.py L354–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L354-L357) `row_currency`; [employee_overview.py L360–367](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L360-L367) `row_amount`; [employee_overview.py L370–375](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L370-L375) `row_outstanding`

---

<a id="h-claims-lifecycle-298"></a>

### H-CLAIMS-LIFECYCLE-298 · Detect employee activity

`permission` · trigger `api:hrms.overrides.employee_overview.has_activity` · applies to Employee · confidence high

After employee authorization return true at first readable type with a visible noncancelled row for this employee among salary slips, leave applications, claims, advances, attendance and leave allocations. Limit each query to one and include drafts, otherwise return false.

**Conditions**

- After employee authorization return true at first readable type with a visible noncancelled row for this employee among salary slips, leave applications, claims, advances, attendance and leave allocations.
- Limit each query to one and include drafts, otherwise return false.

**Edge cases**

- Limit each query to one and include drafts, otherwise return false.

**Evidence** [employee_overview.py L378–385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L378-L385) `has_activity`; [employee_overview.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L18-L18) `<module>`

---

<a id="h-claims-lifecycle-299"></a>

### H-CLAIMS-LIFECYCLE-299 · Allow references by party

`permission` · trigger `called-by:validate_reference_documents` · applies to Payment Entry · confidence high

Customers allow Sales Order, Sales Invoice, Journal Entry, Dunning and Payment Entry. Suppliers allow Purchase Order, Purchase Invoice, Journal Entry and Payment Entry. Shareholders allow only Journal Entry. Employees allow Expense Claim, Journal Entry, Employee Advance, Leave Encashment and Gratuity. Other party types receive no list. An absent list bypasses reference validation. Unallocated rows are skipped.

**Conditions**

- Payment validation uses these lists for rows with nonzero allocations.
- An unsupported party type supplies no list and bypasses the reference restriction.

**Edge cases**

- Other party types receive no list.

**Evidence** [employee_payment_entry.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L22-L30) `EmployeePaymentEntry.get_valid_reference_doctypes`; [hooks.py L170–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L170-L170) `<module>`; [payment_entry.py L791–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L800) `PaymentEntry.validate_reference_documents`

---

<a id="h-claims-lifecycle-300"></a>

### H-CLAIMS-LIFECYCLE-300 · Select references to refresh

`defaulting` · trigger `called-by:set_missing_ref_details` · applies to Payment Entry · confidence high

The employee-aware refresh replaces the standard one for every Payment Entry, whatever the party type. It processes only rows with a nonzero allocation and, when a non-empty list of type and name pairs is supplied, only those rows. Details are resolved through the HRMS dispatcher from the party account currency, party type and party; the party account itself is not passed on. When supplied exchange details match the row's type and name their rate replaces the returned `exchange_rate`, without checking that the reference is a journal. Payment validation requests a forced refresh.

**Conditions**

- Only process truthy allocations and, when a nonempty update list is supplied, pairs of reference type and name present in that list.
- Override the returned exchange rate if supplied exchange details match both type and name without restricting to journals.

**Steps**

1. Only process truthy allocations and, when a nonempty update list is supplied, pairs of reference type and name present in that list.
2. Resolve details using party account currency, party type and party.
3. Override the returned exchange rate if supplied exchange details match both type and name without restricting to journals.
4. Payment validation requests a forced refresh.

**Refused when**

- The lookup refuses a user who cannot read the referenced document, which therefore stops the refresh and the save.

**Porting notes**

- The standard method also passes `party_account` to the reference lookup; the override drops it, so journal exchange rates are not restricted to the party account.

**Evidence** [employee_payment_entry.py L32–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L32-L59) `EmployeePaymentEntry.set_missing_ref_details`; [payment_entry.py L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L178-L184) `PaymentEntry.validate`; [employee_payment_entry.py L256–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L256-L258) `get_payment_reference_details`; [payment_entry.py L691–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L691-L698) `PaymentEntry.set_missing_ref_details`; [hooks.py L170–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L170-L170) `<module>`

---

<a id="h-claims-lifecycle-301"></a>

### H-CLAIMS-LIFECYCLE-301 · Persist reference details selectively

`state` · trigger `called-by:set_missing_ref_details` · applies to Payment Entry · confidence high

While applying looked-up details to a row, a nonzero `exchange_gain_loss` on the row suppresses every field update. Otherwise `exchange_rate` is always replaced and each other field is replaced only when the row value is blank or zero, or the refresh is forced. During submit and cancel each value is written straight to the database; otherwise it is changed in memory.

**Conditions**

- Otherwise always replace exchange rate and replace other fields only when blank or forced.
- During submission and cancellation write directly to storage, otherwise update in memory.

**Steps**

1. A truthy row exchange gain or loss suppresses every field update.
2. Otherwise always replace exchange rate and replace other fields only when blank or forced.
3. During submission and cancellation write directly to storage, otherwise update in memory.

**Edge cases**

- The gain or loss suppression applies in draft and during submit as well, so even a forced validation refresh leaves such a row untouched.

**Porting notes**

- The standard method suppresses updates for a gain or loss row only when the document is not a draft and is not being submitted; the employee override suppresses them always.

**Evidence** [employee_payment_entry.py L61–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L61-L73) `EmployeePaymentEntry.set_missing_ref_details`; [payment_entry.py L710–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L710-L716) `PaymentEntry.set_missing_ref_details`

**Tests cited** `TestEmployeeAdvance.test_no_exchange_gain_loss_for_same_currency_advance_payment`

---

<a id="h-claims-lifecycle-302"></a>

### H-CLAIMS-LIFECYCLE-302 · Resolve employee payment source

`defaulting` · trigger `api:hrms.overrides.employee_payment_entry.get_payment_entry_for_employee` · applies to Payment Entry · confidence high

Require read rights on the source and load it. Start a Pay transaction using advance account for Employee Advance or payable account for Expense Claim, Gratuity and Leave Encashment. Other types yield no party account here. Resolve currency from the account with company currency fallback, returning none without an account.

**Conditions**

- Resolve currency from the account with company currency fallback, returning none without an account.

**Steps**

1. Require read rights on the source and load it.
2. Start a Pay transaction using advance account for Employee Advance or payable account for Expense Claim, Gratuity and Leave Encashment.
3. Other types yield no party account here.
4. Resolve currency from the account with company currency fallback, returning none without an account.

**Refused when**

- Refuse unreadable source documents.

**Edge cases**

- Source types other than the four yield no party account.
- The factory checks only read permission; it does not check the source document's submission status, approval or status before building the draft.

**Evidence** [employee_payment_entry.py L76–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L76-L93) `get_payment_entry_for_employee`; [employee_payment_entry.py L172–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L172-L180) `get_party_account`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `<module>`

**Tests cited** `TestEmployeeAdvance.test_payment_entry_against_advance`, `TestExpenseClaim.test_expense_claim_status_as_payment_from_payment_entry`

---

<a id="h-claims-lifecycle-303"></a>

### H-CLAIMS-LIFECYCLE-303 · Determine payment principal

`calculation` · trigger `called-by:get_payment_entry_for_employee` · applies to Payment Entry · confidence high

A truthy party amount overrides both total and outstanding. Otherwise claims use numeric sanction plus taxes and rounded claim outstanding after reimbursements and allocations. Advances use request less paid for outstanding and request for total, multiplying both by stored advance rate if account currency differs from advance currency. Gratuity and Leave Encashment use amount or encashment amount respectively, less numeric paid for outstanding. Other types choose rounded total or grand total in base when party and company currencies agree and transaction currency otherwise, subtracting advance paid.

**Conditions**

- Otherwise claims use numeric sanction plus taxes and rounded claim outstanding after reimbursements and allocations.
- Advances use request less paid for outstanding and request for total, multiplying both by stored advance rate if account currency differs from advance currency.
- Other types choose rounded total or grand total in base when party and company currencies agree and transaction currency otherwise, subtracting advance paid.

**Steps**

1. A truthy party amount overrides both total and outstanding.
2. Otherwise claims use numeric sanction plus taxes and rounded claim outstanding after reimbursements and allocations.
3. Advances use request less paid for outstanding and request for total, multiplying both by stored advance rate if account currency differs from advance currency.
4. Gratuity and Leave Encashment use amount or encashment amount respectively, less numeric paid for outstanding.
5. Other types choose rounded total or grand total in base when party and company currencies agree and transaction currency otherwise, subtracting advance paid.

**Edge cases**

- Otherwise claims use numeric sanction plus taxes and rounded claim outstanding after reimbursements and allocations.
- Other types choose rounded total or grand total in base when party and company currencies agree and transaction currency otherwise, subtracting advance paid.

**Formula**

Outstanding claim = round(sanctions + taxes − reimbursed − advances, grand total digits).

**Evidence** [employee_payment_entry.py L183–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L183-L215) `get_grand_total_and_outstanding_amount`; [expense_claim.py L667–690](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L667-L690) `get_outstanding_amount_for_claim`

**Tests cited** `TestEmployeeAdvance.test_payment_entry_against_advance`, `TestEmployeeAdvance.test_multicurrency_advance`, `TestExpenseClaim.test_multiple_payment_entries_against_expense`

---

<a id="h-claims-lifecycle-304"></a>

### H-CLAIMS-LIFECYCLE-304 · Select funding account

`defaulting` · trigger `called-by:get_payment_entry_for_employee` · applies to Payment Entry · confidence high

Try Bank then Cash without fetching balances. Require company selection and prefer a permitted payment mode’s mapping over caller account. Otherwise use supplied account, company default for that type or the sole matching non-group company account. Require account read rights. Stop after the first result.

**Conditions**

- Try Bank then Cash without fetching balances.
- Otherwise use supplied account, company default for that type or the sole matching non-group company account.
- Stop after the first result.

**Steps**

1. Try Bank then Cash without fetching balances.
2. Require company selection and prefer a permitted payment mode’s mapping over caller account.
3. Otherwise use supplied account, company default for that type or the sole matching non-group company account.
4. Require account read rights.
5. Stop after the first result.

**Settings**

- Company `default_bank_account` and `default_cash_account` supply fallbacks.

**Refused when**

- Deny unavailable company selection.
- Deny unauthorized mode or account access.
- For unmapped payment mode require company mapping.
- If no account and the source supports mode selection, request mode or company default.
- Otherwise if no account require company default.

**Edge cases**

- A caller-supplied `bank_account` is accepted without checking that it is a Bank or Cash account, and is ignored when the source has a mode of payment.

**Evidence** [employee_payment_entry.py L95–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L95-L112) `get_payment_entry_for_employee`; [payment_entry.py L3538–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3538-L3556) `get_bank_cash_account`; [journal_entry.py L1387–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1387-L1444) `get_default_bank_cash_account`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`; [sales_invoice.py L3055–3062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3055-L3062) `check_mode_of_payment_permission`

---

<a id="h-claims-lifecycle-305"></a>

### H-CLAIMS-LIFECYCLE-305 · Initialize employee payment draft

`defaulting` · trigger `called-by:get_payment_entry_for_employee` · applies to Payment Entry · confidence high

The factory builds an unsaved outgoing Payment Entry dated today for the employee and company, copying cost center, mode of payment, contact and letterhead, with the funding account as `paid_from` and the party account as `paid_to`. It appends one reference carrying the source name, bill number, due date, total and outstanding, allocating the whole outstanding. It then sets the destination as the party side, fills the party name, clears the contact person, replaces the contact details with those of the employee (email taken from preferred, company, personal, then user email), resolves missing account currencies and types, and refreshes the reference details without forcing.

**Conditions**

- The factory has resolved a funding account for the payment.

**Steps**

1. Create an unsaved outgoing payment dated today for employee and company, copying cost center, mode, contact, email and letterhead.
2. Set bank as source and party account as destination with currencies.
3. Append one reference with source identity, bill number, due date, total and outstanding as both outstanding and allocation.
4. Use destination as party side, fill party name, clear employee contact person, resolve missing party account and account types and currencies then fill reference details.

**Refused when**

- Missing party type blocks defaulting.
- Missing employee party blocks defaulting.
- A party with no matching Employee record is refused while filling contact details.

**Edge cases**

- Because the refresh is not forced, the totals computed by the factory, including a `party_amount` override, are kept unless blank or zero; only `exchange_rate` is always replaced. Saving the draft runs a forced refresh that restores the document balances.
- The contact email copied from the source document is overwritten by the employee contact lookup.

**Evidence** [employee_payment_entry.py L114–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L114-L145) `get_payment_entry_for_employee`; [payment_entry.py L163–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L163-L176) `PaymentEntry.setup_party_account_field`; [payment_entry.py L632–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L632-L673) `PaymentEntry.set_missing_values`; [party.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L360-L364) `complete_contact_details`; [employee.py L652–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L652-L669) `_get_contact_details`; [employee_payment_entry.py L61–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L61-L73) `EmployeePaymentEntry.set_missing_ref_details`; [payment_entry.py L183–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L183-L183) `PaymentEntry.validate`; [employee_payment_entry.py L91–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L91-L93) `get_payment_entry_for_employee`

**Tests cited** `TestEmployeeAdvance.test_payment_entry_against_advance`, `TestExpenseClaim.test_expense_claim_status_as_payment_from_payment_entry`

---

<a id="h-claims-lifecycle-306"></a>

### H-CLAIMS-LIFECYCLE-306 · Compute paid and received

`calculation` · trigger `called-by:get_payment_entry_for_employee` · applies to Payment Entry · confidence high

Use absolute outstanding for both when currencies match, ignoring bank override. Otherwise Pay sets received to absolute outstanding and paid to a truthy bank amount or received times conversion rate default one, substituting current destination-to-source posting date rate for advances. Receive sets paid to absolute outstanding and received to a truthy bank amount or paid times conversion rate default one, using document exchange rate default one for advances. The employee factory always uses Pay.

**Conditions**

- Use absolute outstanding for both when currencies match, ignoring bank override.
- Otherwise Pay sets received to absolute outstanding and paid to a truthy bank amount or received times conversion rate default one, substituting current destination-to-source posting date rate for advances.

**Steps**

1. Use absolute outstanding for both when currencies match, ignoring bank override.
2. Otherwise Pay sets received to absolute outstanding and paid to a truthy bank amount or received times conversion rate default one, substituting current destination-to-source posting date rate for advances.
3. Receive sets paid to absolute outstanding and received to a truthy bank amount or paid times conversion rate default one, using document exchange rate default one for advances.
4. The employee factory always uses Pay.

**Edge cases**

- The destination-to-source rate on the posting date is looked up on every call, even when the currencies match and the value is unused.
- The fallback factor for non-advance sources is the field `conversion_rate`, defaulting to 1. An Expense Claim stores its rate as `exchange_rate`, so a claim payable in a currency other than the funding account proposes a paid amount equal to the received amount, without conversion.
- No rounding is applied to either amount here.

**Formula**

Bank amount without override = absolute outstanding × applicable rate.

**Evidence** [employee_payment_entry.py L147–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L147-L161) `get_payment_entry_for_employee`; [employee_payment_entry.py L218–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L218-L245) `get_paid_amount_and_received_amount`; [expense_claim.json L422–427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L422-L427) `<module>`

**Tests cited** `TestEmployeeAdvance.test_employee_advance_when_different_company_currency`, `TestEmployeeAdvance.test_employee_advance_when_different_account_currency`, `TestEmployeeAdvance.test_multicurrency_advance`, `TestEmployeeAdvance.test_no_exchange_gain_loss_for_same_currency_advance_payment`

---

<a id="h-claims-lifecycle-307"></a>

### H-CLAIMS-LIFECYCLE-307 · Finalize employee payment rates

`calculation` · trigger `called-by:get_payment_entry_for_employee` · applies to Payment Entry · confidence high

Only with original party account and bank, set domestic source rate one or fill missing source rate to company currency on payment date. Matching currencies copy source rate to target, otherwise fill missing target rate to company currency. For advances with differing payment currencies override target with the current destination-to-source rate. Equal currencies copy paid to received. Reset base amounts and difference then round each nonzero amount times corresponding rate at its base field precision.

**Conditions**

- Only with original party account and bank, set domestic source rate one or fill missing source rate to company currency on payment date.
- Matching currencies copy source rate to target, otherwise fill missing target rate to company currency.

**Steps**

1. Only with original party account and bank, set domestic source rate one or fill missing source rate to company currency on payment date.
2. Matching currencies copy source rate to target, otherwise fill missing target rate to company currency.
3. For advances with differing payment currencies override target with the current destination-to-source rate.
4. Equal currencies copy paid to received.
5. Reset base amounts and difference then round each nonzero amount times corresponding rate at its base field precision.

**Edge cases**

- Only with original party account and bank, set domestic source rate one or fill missing source rate to company currency on payment date.
- Matching currencies copy source rate to target, otherwise fill missing target rate to company currency.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Base paid = round(paid × source rate). Base received = round(received × target rate).

**Evidence** [employee_payment_entry.py L163–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L163-L169) `get_payment_entry_for_employee`; [payment_entry.py L755–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L755-L757) `PaymentEntry.set_exchange_rate`; [payment_entry.py L759–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L759-L769) `PaymentEntry.set_source_exchange_rate`; [payment_entry.py L771–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L771-L781) `PaymentEntry.set_target_exchange_rate`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [payment_entry.py L1194–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1194-L1200) `PaymentEntry.set_received_amount`; [payment_entry.py L1224–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1224-L1235) `PaymentEntry.set_amounts_in_company_currency`

**Tests cited** `TestEmployeeAdvance.test_multicurrency_advance`, `TestEmployeeAdvance.test_no_exchange_gain_loss_for_same_currency_advance_payment`

---

<a id="h-claims-lifecycle-308"></a>

### H-CLAIMS-LIFECYCLE-308 · Allocate employee payments in base currency

`calculation` · trigger `called-by:get_payment_entry_for_employee` · applies to Payment Entry · confidence high

For Pay convert each nonzero allocation at target rate rounded to base paid precision. Except for registered advance types including Leave Encashment, Gratuity and Employee Advance record its difference from allocation converted at reference rate rounded likewise, replacing null rate with one. Sum transaction and converted allocations separately then take absolute values and round to each total field precision. Subtract nonexchange deductions, base allocation and included base taxes from base received, treating Add taxes positive and other included taxes negative. Floor remainder at zero before dividing by target rate and rounding at unallocated field precision in party currency.

**Conditions**

- Except for registered advance types including Leave Encashment, Gratuity and Employee Advance record its difference from allocation converted at reference rate rounded likewise, replacing null rate with one.
- Floor remainder at zero before dividing by target rate and rounding at unallocated field precision in party currency.

**Steps**

1. For Pay convert each nonzero allocation at target rate rounded to base paid precision.
2. Except for registered advance types including Leave Encashment, Gratuity and Employee Advance record its difference from allocation converted at reference rate rounded likewise, replacing null rate with one.
3. Sum transaction and converted allocations separately then take absolute values and round to each total field precision.
4. Subtract nonexchange deductions, base allocation and included base taxes from base received, treating Add taxes positive and other included taxes negative.
5. Floor remainder at zero before dividing by target rate and rounding at unallocated field precision in party currency.

**Edge cases**

- Subtract nonexchange deductions, base allocation and included base taxes from base received, treating Add taxes positive and other included taxes negative.
- Floor remainder at zero before dividing by target rate and rounding at unallocated field precision in party currency.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Unallocated = round(max(base remainder, zero) / target rate).

**Evidence** [employee_payment_entry.py L163–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L163-L167) `get_payment_entry_for_employee`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1278–1293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1278-L1293) `PaymentEntry.set_total_allocated_amount`; [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [payment_entry.py L1303–1313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1303-L1313) `PaymentEntry.get_base_unallocated_amount`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Tests cited** `TestEmployeeAdvance.test_payment_entry_against_advance`, `TestEmployeeAdvance.test_no_exchange_gain_loss_for_same_currency_advance_payment`, `TestExpenseClaim.test_invalid_gain_loss_for_expense_claim`

---

<a id="h-claims-lifecycle-309"></a>

### H-CLAIMS-LIFECYCLE-309 · Balance outgoing payment

`calculation` · trigger `called-by:get_payment_entry_for_employee` · applies to Payment Entry · confidence high

Round base paid less base received at deduction amount precision. Remove extra exchange deductions and remove the first too for zero difference. Otherwise update the first or add one with company exchange account and cost center. Calculate rounding correction as unallocated times target rate less raw base remainder rounded at difference precision, suppressing it if positive before rounding and total allocation exceeds rounded available payment in party currency. Round final difference at its own precision.

**Conditions**

- Otherwise update the first or add one with company exchange account and cost center.
- Calculate rounding correction as unallocated times target rate less raw base remainder rounded at difference precision, suppressing it if positive before rounding and total allocation exceeds rounded available payment in party currency.

**Steps**

1. Round base paid less base received at deduction amount precision.
2. Remove extra exchange deductions and remove the first too for zero difference.
3. Otherwise update the first or add one with company exchange account and cost center.
4. Calculate rounding correction as unallocated times target rate less raw base remainder rounded at difference precision, suppressing it if positive before rounding and total allocation exceeds rounded available payment in party currency.
5. Round final difference at its own precision.

**Settings**

- Company `exchange_gain_loss_account` and `cost_center` supply new exchange deductions.

**Refused when**

- If a required company default is absent when creating the deduction warn on draft and refuse on submitted payments.

**Edge cases**

- Remove extra exchange deductions and remove the first too for zero difference.
- Otherwise update the first or add one with company exchange account and cost center.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Formula**

Difference = base paid − base allocation − unallocated × target rate − included taxes − all deductions + correction.

**Evidence** [employee_payment_entry.py L163–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L163-L167) `get_payment_entry_for_employee`; [payment_entry.py L1315–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1315-L1328) `PaymentEntry.get_unallocated_amount_rounding`; [payment_entry.py L1330–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1330-L1376) `PaymentEntry.set_exchange_gain_loss`; [payment_entry.py L1378–1400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1378-L1400) `PaymentEntry.set_difference_amount`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`

**Tests cited** `TestEmployeeAdvance.test_no_exchange_gain_loss_for_same_currency_advance_payment`

---

<a id="h-claims-lifecycle-310"></a>

### H-CLAIMS-LIFECYCLE-310 · Dispatch reference lookup

`integration` · trigger `api:hrms.overrides.employee_payment_entry.get_payment_reference_details` · applies to Payment Entry · confidence high

Require document read rights. Route claims, advances, gratuity and leave encashment to employee-specific details. For other types check read permission again and use the party type and party with the standard payment lookup. Dunning uses its amount and unit rate, submitted journals use party balances, reverse payments take party-side rate or one and invoice and order results include relevant party accounts. Return due date, numeric totals, outstanding and rate with standard bill and party metadata on the generic path. Journal and other reference calculations are detailed in [H-CLAIMS-LIFECYCLE-612](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-612) and [H-CLAIMS-LIFECYCLE-613](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-613).

**Conditions**

- Read permission on the referenced document is required.

**Steps**

1. Require document read rights.
2. Route claims, advances, gratuity and leave encashment to employee-specific details.
3. For other types check read permission again and use the party type and party with the standard payment lookup.
4. Dunning uses its amount and unit rate, submitted journals use party balances, reverse payments take party-side rate or one and invoice and order results include relevant party accounts.
5. Return due date, numeric totals, outstanding and rate with standard bill and party metadata on the generic path.
6. Journal and other reference calculations are detailed in [H-CLAIMS-LIFECYCLE-612](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-612) and [H-CLAIMS-LIFECYCLE-613](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-613).

**Refused when**

- Deny an unreadable reference.

**Evidence** [employee_payment_entry.py L248–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L248-L262) `get_payment_reference_details`; [payment_entry.py L3076–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3170) `get_reference_details`

---

<a id="h-claims-lifecycle-311"></a>

### H-CLAIMS-LIFECYCLE-311 · Return employee reference balances

`calculation` · trigger `api:hrms.overrides.employee_payment_entry.get_reference_details_for_employee` · applies to Payment Entry · confidence high

The employee payment reference lookup requires read permission on the referenced document and takes the document's company currency, or else the company's default. It returns only `due_date`, `total_amount`, `outstanding_amount` and `exchange_rate`, with no bill number or account. For an Expense Claim the outstanding amount is sanctioned plus taxes minus reimbursed minus advances, rounded to the precision of `grand_total`. For an Employee Advance it is `advance_amount` minus `paid_amount`, multiplied by the resolved rate only when the party account currency differs from the advance currency. For Gratuity it is `amount` minus `paid_amount`, for Leave Encashment `encashment_amount` minus `paid_amount`, and for any other type the total minus `advance_paid`. Only the Employee Advance balance is converted; claim, gratuity and encashment balances are returned as stored whatever the party account currency.

**Conditions**

- The caller can read the referenced document.

**Steps**

1. Check read permission and load the document.
2. Resolve total and rate.
3. Compute the outstanding amount for the type.

**Refused when**

- A user without read permission on the referenced document is refused.

**Formula**

Advance balance = (requested − paid) × rate when currencies differ, otherwise requested − paid.

**Evidence** [employee_payment_entry.py L265–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L265-L303) `get_reference_details_for_employee`; [expense_claim.py L667–690](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L667-L690) `get_outstanding_amount_for_claim`; [employee_payment_entry.py L266–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L266-L303) `get_reference_details_for_employee`

**Tests cited** `TestEmployeeAdvance.test_multicurrency_advance`, `TestExpenseClaim.test_multiple_payment_entries_against_expense`

---

<a id="h-claims-lifecycle-312"></a>

### H-CLAIMS-LIFECYCLE-312 · Select reference total and rate

`calculation` · trigger `called-by:get_reference_details_for_employee` · applies to Payment Entry · confidence high

Claims use numeric sanction plus taxes, encashment uses encashment amount and gratuity uses amount. Advances use requested amount and document rate, multiplying the total by that rate when party currency differs from advance currency. Force one when all three currencies agree. A false total falls back to base grand total and rate one for domestic party accounts, otherwise grand total. A false rate then uses document conversion rate or posting-date party-to-company quote.

**Conditions**

- Advances use requested amount and document rate, multiplying the total by that rate when party currency differs from advance currency.
- Force one when all three currencies agree.
- A false total falls back to base grand total and rate one for domestic party accounts, otherwise grand total.

**Steps**

1. Claims use numeric sanction plus taxes, encashment uses encashment amount and gratuity uses amount.
2. Advances use requested amount and document rate, multiplying the total by that rate when party currency differs from advance currency.
3. Force one when all three currencies agree.
4. A false total falls back to base grand total and rate one for domestic party accounts, otherwise grand total.
5. A false rate then uses document conversion rate or posting-date party-to-company quote.

**Edge cases**

- A false total falls back to base grand total and rate one for domestic party accounts, otherwise grand total.

**Formula**

Advance total in a different account currency = requested amount × advance exchange rate.

**Evidence** [employee_payment_entry.py L306–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L306-L337) `get_total_amount_and_exchange_rate`

**Tests cited** `TestEmployeeAdvance.test_multicurrency_advance`, `TestEmployeeAdvance.test_no_exchange_gain_loss_for_same_currency_advance_payment`, `TestExpenseClaim.test_invalid_gain_loss_for_expense_claim`

---

<a id="h-claims-lifecycle-313"></a>

### H-CLAIMS-LIFECYCLE-313 · Write rates back to advances

`state` · trigger `api:hrms.overrides.employee_payment_entry.set_exchange_rate_in_advance` · applies to Payment Entry · confidence high

POST iterates supplied references only when present. For Employee Advance and truthy target rate require write permission on that advance then store the target rate as `exchange_rate` without changing modification time. Allocation size and party type are not checked.

**Conditions**

- POST iterates supplied references only when present.
- For Employee Advance and truthy target rate require write permission on that advance then store the target rate as `exchange_rate` without changing modification time.

**Steps**

1. POST iterates supplied references only when present.
2. For Employee Advance and truthy target rate require write permission on that advance then store the target rate as `exchange_rate` without changing modification time.
3. Allocation size and party type are not checked.

**Refused when**

- Deny any advance lacking write permission.

**Evidence** [employee_payment_entry.py L341–353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L341-L353) `set_exchange_rate_in_advance`

---

<a id="h-claims-lifecycle-314"></a>

### H-CLAIMS-LIFECYCLE-314 · Attribute sanctions by expense line

`calculation` · trigger `called-by:update_costing` · applies to Project · confidence high

The project's `total_expense_claim` is rebuilt as the sum of `sanctioned_amount` over rows of submitted Expense Claims, taking the row's `project` when non-empty and the claim header's project otherwise. There is no approval or payment status filter, and the field is left empty (not zero) when nothing matches.

**Conditions**

- Use nonempty line project before header project, summing sanctioned amounts only for the current project without conversion, approval filter or explicit null fallback.

**Edge cases**

- The sum uses `sanctioned_amount`, which is in the claim currency, not `base_sanctioned_amount`; claims in a foreign currency enter project cost and margin unconverted.

**Porting notes**

- Decide explicitly whether to convert to company currency; the source does not.

**Formula**

Project claim cost = sum of matching `sanctioned_amount`.

**Evidence** [employee_project.py L25–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_project.py#L25-L37) `EmployeeProject.update_costing`; [hooks.py L171–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L171-L171) `<module>`; [expense_claim_detail.json L145–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_detail/expense_claim_detail.json#L145-L151) `<module>`

**Tests cited** `TestExpenseClaim.test_total_expense_claim_for_project`, `TestExpenseClaim.test_total_expense_claim_for_project_set_on_expense_line`, `TestExpenseClaim.test_total_expense_claim_for_project_at_document_and_line_level`

---

<a id="h-claims-lifecycle-315"></a>

### H-CLAIMS-LIFECYCLE-315 · Rebuild project effort

`calculation` · trigger `called-by:update_costing` · applies to Project · confidence high

From submitted time details for this project assign earliest start and latest end, sum costing and billing amounts and hours into total cost, billable and actual time without null fallback. Refresh purchase cost, sales total, billed amount and margin in order. External project refresh also recalculates completion first and writes the project directly. The override sums the transaction-currency fields `costing_amount` and `billing_amount`, whereas the standard method sums `base_costing_amount` and `base_billing_amount`.

**Conditions**

- From submitted time details for this project assign earliest start and latest end, sum costing and billing amounts and hours into total cost, billable and actual time without null fallback.

**Steps**

1. From submitted time details for this project assign earliest start and latest end, sum costing and billing amounts and hours into total cost, billable and actual time without null fallback.
2. Refresh purchase cost, sales total, billed amount and margin in order.
3. External project refresh also recalculates completion first and writes the project directly.

**Edge cases**

- With timesheets in a foreign currency the project's costing and billable totals mix currencies, while billed and purchase amounts are taken in company currency.
- The override does not recompute consumed material cost; margin uses the stored value.

**Porting notes**

- Use the company-currency amounts unless reproducing this behaviour deliberately.

**Formula**

Actual time = sum of submitted detail hours. Total costing and billable amounts are separate sums of their respective detail amounts.

**Evidence** [employee_project.py L39–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_project.py#L39-L62) `EmployeeProject.update_costing`; [project.py L266–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L266-L270) `Project.update_project`; [project.py L417–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L417-L418) `Project.update_purchase_costing`; [project.py L420–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L420-L421) `Project.update_sales_amount`; [project.py L423–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L423-L424) `Project.update_billed_amount`; [project.py L384–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L384-L385) `Project.update_costing`; [employee_project.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_project.py#L18-L18) `EmployeeProject.calculate_gross_margin`

**Tests cited** `TestExpenseClaim.test_total_expense_claim_for_project`

---

<a id="h-claims-lifecycle-316"></a>

### H-CLAIMS-LIFECYCLE-316 · Refresh external project amounts

`calculation` · trigger `called-by:update_costing` · applies to Project · confidence high

For project-tagged submitted purchase invoice items sum base net where item stock flag is absent or false or supplier delivers directly and purchase order subcontract flag is absent or false. Subtract capitalized landed cost amounts from submitted project rows on purchase receipts, purchase invoices, subcontracting receipts and stock entries. Sum base net separately for orders and sales invoices including returns, using submitted item with matching project or empty item project and matching submitted header.

**Conditions**

- For project-tagged submitted purchase invoice items sum base net where item stock flag is absent or false or supplier delivers directly and purchase order subcontract flag is absent or false.

**Steps**

1. For project-tagged submitted purchase invoice items sum base net where item stock flag is absent or false or supplier delivers directly and purchase order subcontract flag is absent or false.
2. Subtract capitalized landed cost amounts from submitted project rows on purchase receipts, purchase invoices, subcontracting receipts and stock entries.
3. Sum base net separately for orders and sales invoices including returns, using submitted item with matching project or empty item project and matching submitted header.

**Edge cases**

- Sum base net separately for orders and sales invoices including returns, using submitted item with matching project or empty item project and matching submitted header.

**Formula**

Purchase cost = eligible purchase base net − capitalized landed cost.

**Evidence** [employee_project.py L59–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_project.py#L59-L61) `EmployeeProject.update_costing`; [project.py L417–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L417-L418) `Project.update_purchase_costing`; [project.py L420–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L420-L421) `Project.update_sales_amount`; [project.py L423–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L423-L424) `Project.update_billed_amount`; [queries.py L15–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L15-L20) `<module>`; [queries.py L50–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L50-L57) `ProjectCostQueries.purchase_cost`; [queries.py L63–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L63-L71) `ProjectCostQueries.billed_amount`; [queries.py L80–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L80-L84) `ProjectCostQueries.sales_order_amount`; [queries.py L86–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L86-L99) `ProjectCostQueries.ordered_items`; [queries.py L106–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L106-L110) `ProjectCostQueries.non_stock_purchase_cost`; [queries.py L112–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L112-L136) `ProjectCostQueries.non_stock_purchase_items`; [queries.py L138–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L138-L152) `ProjectCostQueries.capitalised_landed_cost`; [queries.py L192–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L192-L204) `ProjectCostQueries.billed_items`

---

<a id="h-claims-lifecycle-317"></a>

### H-CLAIMS-LIFECYCLE-317 · Include claim costs in margin

`calculation` · trigger `called-by:update_costing` · applies to Project · confidence high

Subtract numeric time costing, claim expense, purchase cost and consumed material cost from numeric total billed. Compute percentage only for truthy billed amount, leaving prior percentage untouched otherwise.

**Conditions**

- Compute percentage only for truthy billed amount, leaving prior percentage untouched otherwise.

**Edge cases**

- The same margin calculation runs when a sales invoice refreshes a project's billed amount, using the stored claim total.

**Porting notes**

- The standard method sets `per_gross_margin` to 0 when nothing is billed and excludes expense claims; the override keeps the old percentage and subtracts `total_expense_claim`.

**Formula**

Margin percentage = gross margin / billed × 100.

**Evidence** [employee_project.py L12–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_project.py#L12-L23) `EmployeeProject.calculate_gross_margin`; [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`; [sales_invoice.py L2656–2660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2656-L2660) `SalesInvoice.update_project`

**Tests cited** `TestExpenseClaim.test_total_expense_claim_for_project`

---

<a id="h-claims-lifecycle-318"></a>

### H-CLAIMS-LIFECYCLE-318 · Override billing status

`state` · trigger `validate` · applies to Timesheet · confidence high

The HRMS Timesheet status starts as Draft, Submitted or Cancelled from the document status. With `per_billed` rounded at its field precision it becomes Billed at 100 or more, or Partially Billed strictly between 0 and 100. A linked `salary_slip` then changes it to Payslip, and Completed requires both `sales_invoice` and `salary_slip`, whatever the document status. A sales invoice alone no longer makes it Completed, unlike the standard method. The status is also recomputed before cancellation, after unlinking an invoice, when a sales invoice updates its timesheets and when a salary slip links or releases them.

**Conditions**

- Billing classification uses the rounded percentage. A linked salary slip overrides billing status.

**Steps**

1. Set Draft, Submitted or Cancelled from the document status.
2. Apply Billed or Partially Billed from the rounded billed percentage.
3. Apply Payslip when a salary slip is linked.
4. Apply Completed when both a sales invoice and a salary slip are linked.

**Edge cases**

- A Timesheet with only `sales_invoice` set keeps its billing-percentage status or document status.
- Salary slip handling stores its name (or clears it), recomputes the status and saves each linked Timesheet even though it is submitted.

**Porting notes**

- Use the server number and precision conventions in [H-CLAIMS-LIFECYCLE-030](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-030) and [H-CLAIMS-LIFECYCLE-031](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-031) for field rounding.

**Evidence** [employee_timesheet.py L10–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_timesheet.py#L10-L23) `EmployeeTimesheet.set_status`; [hooks.py L169–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L169-L169) `<module>`; [timesheet.py L71–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L71-L73) `Timesheet.validate`; [timesheet.py L208–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L208-L209) `Timesheet.before_cancel`; [timesheet.py L426–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L426-L434) `Timesheet.unlink_sales_invoice`; [timesheet.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L193-L194) `Timesheet.set_status`; [sales_invoice.py L973–982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L973-L982) `SalesInvoice.update_time_sheet`; [salary_slip.py L2355–2362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2355-L2362) `SalarySlip.update_status`

---

<a id="h-claims-lifecycle-319"></a>

### H-CLAIMS-LIFECYCLE-319 · Trigger payment reconciliation

`automation` · trigger `on_update` · applies to Employee Advance · confidence high

Employee Advance is a registered payable advance type alongside Leave Encashment and Gratuity. When an Advance Payment Ledger Entry references such a type, outstanding updates equal Yes and the reverse depreciation flag is absent, refresh the referenced voucher. Missing voucher type or number returns immediately. For an advance load the referenced document lazily and rebuild payment totals.

**Conditions**

- When an Advance Payment Ledger Entry references such a type, outstanding updates equal Yes and the reverse depreciation flag is absent, refresh the referenced voucher.

**Steps**

1. Employee Advance is a registered payable advance type alongside Leave Encashment and Gratuity.
2. When an Advance Payment Ledger Entry references such a type, outstanding updates equal Yes and the reverse depreciation flag is absent, refresh the referenced voucher.
3. Missing voucher type or number returns immediately.
4. For an advance load the referenced document lazily and rebuild payment totals.

**Edge cases**

- Missing voucher type or number returns immediately.

**Evidence** [employee_advance.py L151–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L151-L156) `EmployeeAdvance.set_total_advance_paid`; [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [utils.py L2319–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2330) `update_voucher_outstanding`; [utils.py L2808–2817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2817) `get_advance_payment_doctypes`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_and_status`, `TestEmployeeAdvance.test_paid_amount_on_pe_cancellation`, `TestEmployeeAdvance.test_advance_return_on_payroll_submission`, `TestEmployeeAdvance.test_advance_return_posts_to_advance_account_when_component_account_differs`, `TestEmployeeAdvance.test_payment_entry_against_advance`

---

<a id="h-claims-lifecycle-320"></a>

### H-CLAIMS-LIFECYCLE-320 · Derive payment ledger entries

`posting` · trigger `called-by:make_gl_entries` · applies to Expense Claim · confidence high

For general ledger rows with company Receivable or Payable accounts compute signed amounts in company and account currencies. Use debit minus credit for Receivable and credit minus debit for Payable. Carry party, project, cost center, finance book, posting and due dates, currency, dimensions, remarks and voucher detail. Missing against type or number falls back independently to voucher type or number. Submit each ledger row ignoring permissions with outstanding and repost flags. On cancellation negate amounts, delink originals for mutable ledgers or leave new entries linked on cancellation date for immutable ledgers.

**Conditions**

- The row account is Receivable or Payable for this company.

**Steps**

1. For general ledger rows with company Receivable or Payable accounts compute signed amounts in company and account currencies.
2. Use debit minus credit for Receivable and credit minus debit for Payable.
3. Carry party, project, cost center, finance book, posting and due dates, currency, dimensions, remarks and voucher detail.
4. Missing against type or number falls back independently to voucher type or number.
5. Submit each ledger row ignoring permissions with outstanding and repost flags.
6. On cancellation negate amounts, delink originals for mutable ledgers or leave new entries linked on cancellation date for immutable ledgers.

**Edge cases**

- Missing against type or number falls back independently to voucher type or number.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Receivable positive movement | Payable positive movement | Signed company and account amounts | Negate both amounts on cancellation. |

**Evidence** [expense_claim.py L258–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L258-L261) `ExpenseClaim.make_gl_entries`; [general_ledger.py L51–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L51-L61) `make_gl_entries`; [utils.py L2163–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2258) `<module>`; [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`

**Tests cited** `TestExpenseClaim.test_expense_claim_gl_entry`

---

<a id="h-claims-lifecycle-321"></a>

### H-CLAIMS-LIFECYCLE-321 · Record advance adjustments before payment rows

`posting` · trigger `called-by:get_gl_entries` · applies to Expense Claim · confidence high

When a qualifying ledger row has an advance voucher number append an advance ledger entry before the ordinary payment row. Carry source voucher and detail, company and account currency, pointing against the advance voucher pair. Classify as Submit only when both resolved against fields match the original voucher, otherwise Adjustment. Include signed base amount and transaction rate only for Employee Advance as advance voucher type. Claim allocations supply the payment reference as advance voucher instead.

**Conditions**

- When a qualifying ledger row has an advance voucher number append an advance ledger entry before the ordinary payment row.
- Classify as Submit only when both resolved against fields match the original voucher, otherwise Adjustment.
- Include signed base amount and transaction rate only for Employee Advance as advance voucher type.

**Steps**

1. When a qualifying ledger row has an advance voucher number append an advance ledger entry before the ordinary payment row.
2. Carry source voucher and detail, company and account currency, pointing against the advance voucher pair.
3. Classify as Submit only when both resolved against fields match the original voucher, otherwise Adjustment.
4. Include signed base amount and transaction rate only for Employee Advance as advance voucher type.
5. Claim allocations supply the payment reference as advance voucher instead.

**Edge cases**

- Classify as Submit only when both resolved against fields match the original voucher, otherwise Adjustment.
- Claim allocations supply the payment reference as advance voucher instead.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Original debit movement | Original credit movement | Signed account amount with optional signed base amount | Initialize delinked from the cancellation flag. |

**Evidence** [expense_claim.py L310–332](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L310-L332) `ExpenseClaim.get_gl_entries`; [utils.py L2237–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2237-L2258) `get_payment_ledger_entries`; [utils.py L2261–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2261-L2287) `get_advance_ledger_entry`

**Tests cited** `TestExpenseClaim.test_expense_claim_advance_payment_via_journal_entry`

---

<a id="h-claims-lifecycle-322"></a>

### H-CLAIMS-LIFECYCLE-322 · Choose allocation periods

`calculation` · trigger `called-by:leave_balances` · applies to Employee · confidence high

For the overview use submitted employee Leave Ledger Entry allocations and adjustments starting by today excluding expired and unpaid leave. New allocations must end on or after today. Carry-forward end must fall inside a joined allocation or adjustment whose period covers today. Group by employee and type, taking minimum start and maximum end and summing new and carried amounts separately. Pending is the sum or zero of total days on Open employee applications of that type having either endpoint within the interval, with no document status condition.

**Conditions**

- New allocations must end on or after today.
- Carry-forward end must fall inside a joined allocation or adjustment whose period covers today.

**Steps**

1. For the overview use submitted employee Leave Ledger Entry allocations and adjustments starting by today excluding expired and unpaid leave.
2. New allocations must end on or after today.
3. Carry-forward end must fall inside a joined allocation or adjustment whose period covers today.
4. Group by employee and type, taking minimum start and maximum end and summing new and carried amounts separately.
5. Pending is the sum or zero of total days on Open employee applications of that type having either endpoint within the interval, with no document status condition.

**Edge cases**

- Pending is the sum or zero of total days on Open employee applications of that type having either endpoint within the interval, with no document status condition.

**Formula**

Allocated days = sum of new and carried days.

**Evidence** [employee_overview.py L172–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L172-L194) `leave_balances`; [leave_application.py L1107–1183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1107-L1183) `get_leave_allocation_records`; [leave_application.py L1186–1199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1186-L1199) `get_leaves_pending_approval_for_period`

---

<a id="h-claims-lifecycle-323"></a>

### H-CLAIMS-LIFECYCLE-323 · Split leave consumption

`calculation` · trigger `called-by:leave_balances` · applies to Employee · confidence high

Use the first submitted employee and type carry-forward allocation expiry within the interval without ordering. With expiry and unused leave, charge usage through expiry against carried days first, shifting excess to new leave and discarding remaining carry after expiry. Add the first submitted expired noncarry allocation amount starting within the period and ending strictly before period end or zero. For usage find overlapping submitted negative or expired ledger entries and count signed contained encashments and applications. Clip crossing applications and subtract inclusive days, reducing by half when fractional and either single-day or containing the application half-day date. Subtract employee holidays from those days unless included.

**Conditions**

- Use the first submitted employee and type carry-forward allocation expiry within the interval without ordering.
- With expiry and unused leave, charge usage through expiry against carried days first, shifting excess to new leave and discarding remaining carry after expiry.
- Add the first submitted expired noncarry allocation amount starting within the period and ending strictly before period end or zero.
- Clip crossing applications and subtract inclusive days, reducing by half when fractional and either single-day or containing the application half-day date.
- Subtract employee holidays from those days unless included.

**Steps**

1. Use the first submitted employee and type carry-forward allocation expiry within the interval without ordering.
2. With expiry and unused leave, charge usage through expiry against carried days first, shifting excess to new leave and discarding remaining carry after expiry.
3. Add the first submitted expired noncarry allocation amount starting within the period and ending strictly before period end or zero.
4. For usage find overlapping submitted negative or expired ledger entries and count signed contained encashments and applications.
5. Clip crossing applications and subtract inclusive days, reducing by half when fractional and either single-day or containing the application half-day date.
6. Subtract employee holidays from those days unless included.

**Settings**

- Leave Type `include_holiday` keeps holidays in usage.

**Refused when**

- When holidays must be subtracted from a clipped application and no holiday list is assigned to the employee or company for the range, the lookup is refused, which empties the overview's leave section ([H-CLAIMS-LIFECYCLE-285](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-285)).

**Edge cases**

- Add the first submitted expired noncarry allocation amount starting within the period and ending strictly before period end or zero.
- For usage find overlapping submitted negative or expired ledger entries and count signed contained encashments and applications.
- The holiday list stored on the ledger entry is passed to the day calculation but not used there; holidays are looked up for the employee.

**Formula**

Clipped days = inclusive overlapping days − applicable half-day reduction − excluded holidays.

**Evidence** [employee_overview.py L172–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L172-L194) `leave_balances`; [leave_application.py L954–975](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L954-L975) `get_allocation_expiry_for_cf_leaves`; [leave_application.py L1218–1248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1218-L1248) `get_remaining_leaves`; [leave_application.py L1251–1269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1251-L1269) `get_manually_expired_leaves`; [leave_application.py L1272–1287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1272-L1287) `get_new_and_cf_leaves_taken`; [leave_application.py L1290–1349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1290-L1349) `get_leaves_for_period`; [leave_application.py L1352–1380](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1352-L1380) `get_leave_entries`; [leave_application.py L977–1005](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L977-L1005) `get_number_of_leave_days`; [leave_application.py L1384–1393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1384-L1393) `get_holidays`; [leave_application.py L1336–1345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1336-L1345) `get_leaves_for_period`; [leave_application.py L1392–1393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1392-L1393) `get_holidays`; [holiday_list.py L49–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L49-L51) `get_holiday_dates_between_range`; [holiday_list.py L171–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L171-L174) `get_holiday_list_ranges_for_employees`

---

<a id="h-claims-lifecycle-324"></a>

### H-CLAIMS-LIFECYCLE-324 · Refresh completion alongside project costs

`calculation` · trigger `called-by:update_project and validate` · applies to Project · confidence high

When a project's completion is recalculated, on Project validation or through `update_project`, a project with status Completed and no tasks is switched to the Manual method. With the Manual method a Completed project gets 100; any other project keeps its entered value after a range check, and nothing else is recalculated. With an automatic method a project with no tasks gets 0. The default method and Task Completion use the count of tasks with status Cancelled or Completed divided by all tasks, times 100. Task Progress averages task progress and Task Weight weights it by `task_weight` (equal weights when the weights sum to zero); Cancelled and Completed tasks count as 100 progress. When nothing is unfinished the result is exactly 100, otherwise it is rounded to 2 decimals and capped at 99.99. A project set to Cancelled or On hold keeps its status; otherwise `status` becomes Completed only at 100 and Open in every other case. For a project linked to an Employee Onboarding or Employee Separation this percentage is what drives `boarding_status` ([H-CLAIMS-LIFECYCLE-009](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-009)).

**Conditions**

- The project percentage is being recalculated.

**Steps**

1. Switch a Completed project without tasks to the Manual method.
2. For the Manual method set 100 when Completed, otherwise check the range, and stop.
3. For an automatic method compute the percentage from the tasks and round it.
4. Stop when the status is Cancelled or On hold.
5. Refuse a manual change to Completed below 100, then derive the status.

**Refused when**

- With the Manual method and a status other than Completed, a percentage below 0 or above 100 is refused.
- A saved project that was not Completed before and is now set to Completed while the percentage is below 100 is refused; the user is told how far it is and to complete or cancel its tasks.

**Edge cases**

- Cancelled tasks count as done.
- In the weighted methods a task counts as unfinished only when its weight is nonzero and its effective progress is below 100.
- A project with no tasks and an automatic method shows 0.

**Formula**

count method: percent = finished / total * 100; weighted: percent = sum(progress * weight) / sum(weight); rounded = 100 if nothing unfinished else min(round(percent, 2), 99.99)

**Evidence** [employee_project.py L39–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_project.py#L39-L62) `EmployeeProject.update_costing`; [project.py L266–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L266-L270) `Project.update_project`; [project.py L283–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L283-L324) `Project.update_percent_complete`; [project.py L326–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L326-L338) `Project.validate_completed_status`; [project.py L340–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L340-L361) `Project.get_task_progress`; [project.py L481–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L481-L486) `round_percent_complete`; [project.py L283–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L283-L317) `Project.update_percent_complete`; [employee_boarding_controller.py L185–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L185-L194) `update_employee_boarding_status`; [project.py L112–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L112-L118) `Project.validate`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-325"></a>

### H-CLAIMS-LIFECYCLE-325 · Asset Request · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Asset Request · confidence high

Asset Request is defined as a submittable document. Generate identifiers with the pattern `HR-ASR-.YY.-.MM.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables renaming, change tracking. Default ordering is by `creation` descending. List search uses `employee`, `employee_name` and `request_type`, and bulk editing is allowed (`allow_bulk_edit`).

**Conditions**

- Generate identifiers with the pattern `HR-ASR-.YY.-.MM.-.#####`, where the hash positions form the counter.

**Steps**

1. Asset Request is defined as a submittable document.
2. Generate identifiers with the pattern `HR-ASR-.YY.-.MM.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables renaming, change tracking.
5. Default ordering is by `creation` descending.
6. List search uses `employee`, `employee_name` and `request_type`, and bulk editing is allowed (`allow_bulk_edit`).

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L155–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L155-L155) `<module>`; [asset_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L5-L5) `<module>`; [asset_request.json L203–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L203-L203) `<module>`; [asset_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L4-L4) `<module>`; [asset_request.json L204–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L204-L205) `<module>`; [asset_request.json L149–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L149-L149) `<module>`; [asset_request.json L200–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L200-L200) `<module>`; [asset_request.json L201–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L201-L201) `<module>`; [asset_request.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L3-L3) `<module>`; [asset_request.json L199–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L199-L199) `<module>`

---

<a id="h-claims-lifecycle-326"></a>

### H-CLAIMS-LIFECYCLE-326 · Asset Request · role grants

`permission` · trigger `called-by:DocType` · applies to Asset Request · confidence high

At permission level 0 the Employee role receives the following rights on Asset Request — create, email, export, print, read, report, share, write. At permission level 0 the HR User role receives the following rights on Asset Request — create, email, export, print, read, report, share, submit, write. At permission level 0 the HR Manager role receives the following rights on Asset Request — amend, cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L157–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L157-L196) `<module>`

---

<a id="h-claims-lifecycle-327"></a>

### H-CLAIMS-LIFECYCLE-327 · Asset Request · Request Type and Employee

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Select field `request_type` offers Issue, Return and is required. Its default is Issue. The Link field `employee` links to Employee and is required.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L29–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L29-L47) `<module>`

---

<a id="h-claims-lifecycle-328"></a>

### H-CLAIMS-LIFECYCLE-328 · Asset Request · Employee Name and Department

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`. The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.
- The Link field `department` links to Department and is read-only.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L48–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L48-L62) `<module>`

---

<a id="h-claims-lifecycle-329"></a>

### H-CLAIMS-LIFECYCLE-329 · Asset Request · Company and Status

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Link field `company` links to Company and is required, read-only. Fetch its value from `employee.company`. The Select field `status` offers Open, Approved, Rejected, Cancelled and is required. Its default is Open.

**Conditions**

- The Link field `company` links to Company and is required, read-only.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L67–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L67-L85) `<module>`

---

<a id="h-claims-lifecycle-330"></a>

### H-CLAIMS-LIFECYCLE-330 · Asset Request · Asset Category

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Link field `asset_category` links to Asset Category. Show it when the `request_type` is Issue. Require it when the `request_type` is Issue.

**Conditions**

- Show it when the `request_type` is Issue.
- Require it when the `request_type` is Issue.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L91–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L91-L99) `<module>`

---

<a id="h-claims-lifecycle-331"></a>

### H-CLAIMS-LIFECYCLE-331 · Asset Request · Required By

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Date field `required_by` holds a calendar date. Show it when the `request_type` is Issue.

**Conditions**

- Show it when the `request_type` is Issue.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L100-L105) `<module>`

---

<a id="h-claims-lifecycle-332"></a>

### H-CLAIMS-LIFECYCLE-332 · Asset Request · Asset

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Link field `asset` links to Asset. Show it when the `request_type` is Return. Require it when the `request_type` is Return.

**Conditions**

- Show it when the `request_type` is Return.
- Require it when the `request_type` is Return.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L106–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L106-L113) `<module>`

---

<a id="h-claims-lifecycle-333"></a>

### H-CLAIMS-LIFECYCLE-333 · Asset Request · Asset Name

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Data field `asset_name` holds text or display content and is read-only. Fetch its value from `asset.asset_name`. Show it when the `request_type` is Return.

**Conditions**

- Show it when the `request_type` is Return.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L114–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L114-L121) `<module>`

---

<a id="h-claims-lifecycle-334"></a>

### H-CLAIMS-LIFECYCLE-334 · Asset Request · Reason and Amended From

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Small Text field `reason` holds text or display content. The Link field `amended_from` links to Asset Request and is read-only, excluded on copy.

**Conditions**

- The Link field `amended_from` links to Asset Request and is read-only, excluded on copy.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L126–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L126-L139) `<module>`

---

<a id="h-claims-lifecycle-335"></a>

### H-CLAIMS-LIFECYCLE-335 · Asset Request · Rejection Reason

`data-model` · trigger `called-by:DocType` · applies to Asset Request · confidence high

The Small Text field `rejection_reason` holds text or display content. Show it when the status is Rejected. Require it when the status is Rejected.

**Conditions**

- Show it when the status is Rejected.
- Require it when the status is Rejected.

**Evidence** [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L140–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L140-L146) `<module>`

---

<a id="h-claims-lifecycle-336"></a>

### H-CLAIMS-LIFECYCLE-336 · Bank Details Change Request · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

Bank Details Change Request is defined as a submittable document. Generate identifiers with the pattern `HR-BDCR-.YY.-.MM.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables renaming, change tracking. Default ordering is by `creation` descending. List search uses `employee` and `employee_name`, and bulk editing is allowed (`allow_bulk_edit`).

**Conditions**

- Generate identifiers with the pattern `HR-BDCR-.YY.-.MM.-.#####`, where the hash positions form the counter.

**Steps**

1. Bank Details Change Request is defined as a submittable document.
2. Generate identifiers with the pattern `HR-BDCR-.YY.-.MM.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables renaming, change tracking.
5. Default ordering is by `creation` descending.
6. List search uses `employee` and `employee_name`, and bulk editing is allowed (`allow_bulk_edit`).

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L150–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L150-L150) `<module>`; [bank_details_change_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L5-L5) `<module>`; [bank_details_change_request.json L198–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L198-L198) `<module>`; [bank_details_change_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L4-L4) `<module>`; [bank_details_change_request.json L199–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L199-L200) `<module>`; [bank_details_change_request.json L144–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L144-L144) `<module>`; [bank_details_change_request.json L195–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L195-L195) `<module>`; [bank_details_change_request.json L196–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L196-L196) `<module>`; [bank_details_change_request.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L3-L3) `<module>`; [bank_details_change_request.json L194–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L194-L194) `<module>`

---

<a id="h-claims-lifecycle-337"></a>

### H-CLAIMS-LIFECYCLE-337 · Bank Details Change Request · role grants

`permission` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

At permission level 0 the Employee role receives the following rights on Bank Details Change Request — create, email, export, print, read, report, share, write. At permission level 0 the HR User role receives the following rights on Bank Details Change Request — create, email, export, print, read, report, share, submit, write. At permission level 0 the HR Manager role receives the following rights on Bank Details Change Request — amend, cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L152–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L152-L191) `<module>`

---

<a id="h-claims-lifecycle-338"></a>

### H-CLAIMS-LIFECYCLE-338 · Bank Details Change Request · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

The Link field `employee` links to Employee and is required. The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L30–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L30-L46) `<module>`

---

<a id="h-claims-lifecycle-339"></a>

### H-CLAIMS-LIFECYCLE-339 · Bank Details Change Request · Department and Company

`data-model` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`. The Link field `company` links to Company and is required, read-only. Fetch its value from `employee.company`.

**Conditions**

- The Link field `department` links to Department and is read-only.
- The Link field `company` links to Company and is required, read-only.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L47–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L47-L67) `<module>`

---

<a id="h-claims-lifecycle-340"></a>

### H-CLAIMS-LIFECYCLE-340 · Bank Details Change Request · Status and Bank Name

`data-model` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

The Select field `status` offers Open, Approved, Rejected, Cancelled and is required. Its default is Open. The Data field `bank_name` holds text or display content and is required.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L68–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L68-L88) `<module>`

---

<a id="h-claims-lifecycle-341"></a>

### H-CLAIMS-LIFECYCLE-341 · Bank Details Change Request · Bank A/C No. and IFSC Code

`data-model` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

The Data field `bank_ac_no` holds text or display content and is required. The Data field `ifsc_code` holds text or display content.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L89–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L89-L103) `<module>`

---

<a id="h-claims-lifecycle-342"></a>

### H-CLAIMS-LIFECYCLE-342 · Bank Details Change Request · IBAN and Proof

`data-model` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

The Data field `iban` holds text or display content. The Attach field `proof` holds an attachment and is required.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L104–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L104-L120) `<module>`

---

<a id="h-claims-lifecycle-343"></a>

### H-CLAIMS-LIFECYCLE-343 · Bank Details Change Request · Reason and Amended From

`data-model` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

The Small Text field `reason` holds text or display content. The Link field `amended_from` links to Bank Details Change Request and is read-only, excluded on copy.

**Conditions**

- The Link field `amended_from` links to Bank Details Change Request and is read-only, excluded on copy.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L121–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L121-L134) `<module>`

---

<a id="h-claims-lifecycle-344"></a>

### H-CLAIMS-LIFECYCLE-344 · Bank Details Change Request · Rejection Reason

`data-model` · trigger `called-by:DocType` · applies to Bank Details Change Request · confidence high

The Small Text field `rejection_reason` holds text or display content. Show it when the status is Rejected. Require it when the status is Rejected.

**Conditions**

- Show it when the status is Rejected.
- Require it when the status is Rejected.

**Evidence** [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L135–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L135-L141) `<module>`

---

<a id="h-claims-lifecycle-345"></a>

### H-CLAIMS-LIFECYCLE-345 · Employee Advance · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

Employee Advance is defined as a submittable document. Use the selected naming series. Use `employee_name` for display. The definition enables import, change tracking. Default ordering is by `creation` descending. The naming rule is by naming series and list search uses `employee` and `employee_name`. State colours are declared for Draft (Red), Paid (Green), Partially Paid (Blue), Unpaid (Orange), Claimed (Blue) and Returned (Gray).

**Steps**

1. Employee Advance is defined as a submittable document.
2. Use the selected naming series.
3. Use `employee_name` for display.
4. The definition enables import, change tracking.
5. Default ordering is by `creation` descending.
6. The naming rule is by naming series and list search uses `employee` and `employee_name`. State colours are declared for Draft (Red), Paid (Green), Partially Paid (Blue), Unpaid (Orange), Claimed (Blue) and Returned (Gray).

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L254–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L254-L254) `<module>`; [employee_advance.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L4-L4) `<module>`; [employee_advance.json L323–323](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L323-L323) `<module>`; [employee_advance.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L3-L3) `<module>`; [employee_advance.json L324–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L324-L325) `<module>`; [employee_advance.json L249–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L249-L249) `<module>`; [employee_advance.json L287–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L287-L287) `<module>`; [employee_advance.json L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L288-L288) `<module>`; [employee_advance.json L255–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L255-L255) `<module>`; [employee_advance.json L286–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L286-L313) `<module>`

---

<a id="h-claims-lifecycle-346"></a>

### H-CLAIMS-LIFECYCLE-346 · Employee Advance · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

At permission level 0 the Employee role receives the following rights on Employee Advance — create, email, export, print, read, report, share, write. At permission level 0 the Expense Approver role receives the following rights on Employee Advance — amend, cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L257–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L257-L284) `<module>`

---

<a id="h-claims-lifecycle-347"></a>

### H-CLAIMS-LIFECYCLE-347 · Employee Advance · Series and Employee

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Select field `naming_series` offers HR-EAD-.YYYY.-. The Link field `employee` links to Employee and is required.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L42–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L42-L55) `<module>`

---

<a id="h-claims-lifecycle-348"></a>

### H-CLAIMS-LIFECYCLE-348 · Employee Advance · Employee Name and Posting Date

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Read Only field `employee_name` holds text or display content. Fetch its value from `employee.employee_name`. The Date field `posting_date` holds a calendar date and is required. Its default is Today.

**Conditions**

- The Read Only field `employee_name` holds text or display content.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L56–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L56-L73) `<module>`

---

<a id="h-claims-lifecycle-349"></a>

### H-CLAIMS-LIFECYCLE-349 · Employee Advance · Department and Purpose

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`. The Small Text field `purpose` holds text or display content and is required.

**Conditions**

- The Link field `department` links to Department and is read-only.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L74–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L74-L93) `<module>`

---

<a id="h-claims-lifecycle-350"></a>

### H-CLAIMS-LIFECYCLE-350 · Employee Advance · Advance Amount and Claimed Amount

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Currency field `advance_amount` uses the currency specified by `currency` and is required, restricted to nonnegative values. The Currency field `claimed_amount` uses the currency specified by `currency` and is read-only, excluded on copy.

**Conditions**

- The Currency field `claimed_amount` uses the currency specified by `currency` and is read-only, excluded on copy.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L98–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L98-L116) `<module>`

---

<a id="h-claims-lifecycle-351"></a>

### H-CLAIMS-LIFECYCLE-351 · Employee Advance · Status and Company

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Select field `status` offers Draft, Paid, Partially Paid, Unpaid, Claimed, Returned, Partly Claimed and Returned, Cancelled and is read-only, excluded on copy. The Link field `company` links to Company and is required, read-only. Fetch its value from `employee.company`.

**Conditions**

- The Select field `status` offers Draft, Paid, Partially Paid, Unpaid, Claimed, Returned, Partly Claimed and Returned, Cancelled and is read-only, excluded on copy.
- The Link field `company` links to Company and is required, read-only.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L122–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L122-L138) `<module>`

---

<a id="h-claims-lifecycle-352"></a>

### H-CLAIMS-LIFECYCLE-352 · Employee Advance · Amended From

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Link field `amended_from` links to Employee Advance and is read-only, excluded on copy.

**Conditions**

- The Link field `amended_from` links to Employee Advance and is read-only, excluded on copy.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L139–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L139-L147) `<module>`

---

<a id="h-claims-lifecycle-353"></a>

### H-CLAIMS-LIFECYCLE-353 · Employee Advance · Advance Account

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Link field `advance_account` links to Account and is exempt from user permission filtering. Fetch its value from `employee.employee_advance_account` only when empty. Make it read-only when `employee` is empty.

**Conditions**

- Fetch its value from `employee.employee_advance_account` only when empty.
- Make it read-only when `employee` is empty.

**Edge cases**

- Fetch its value from `employee.employee_advance_account` only when empty.
- Make it read-only when `employee` is empty.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L152–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L152-L161) `<module>`

---

<a id="h-claims-lifecycle-354"></a>

### H-CLAIMS-LIFECYCLE-354 · Employee Advance · Mode of Payment and Returned Amount

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Link field `mode_of_payment` links to Mode of Payment. The Currency field `return_amount` uses the currency specified by `currency` and is read-only, excluded on copy, allowed to change after submission.

**Conditions**

- The Currency field `return_amount` uses the currency specified by `currency` and is read-only, excluded on copy, allowed to change after submission.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L162–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L162-L177) `<module>`

---

<a id="h-claims-lifecycle-355"></a>

### H-CLAIMS-LIFECYCLE-355 · Employee Advance · Repay Unclaimed Amount from Salary

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Check field `repay_unclaimed_amount_from_salary` holds a boolean choice. Its default is 0.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L178–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L178-L183) `<module>`

---

<a id="h-claims-lifecycle-356"></a>

### H-CLAIMS-LIFECYCLE-356 · Employee Advance · Pending Amount

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Currency field `pending_amount` uses the currency specified by `currency` and is read-only, excluded on copy. Show it when `employee` is set.

**Conditions**

- Show it when `employee` is set.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L184–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L184-L193) `<module>`

---

<a id="h-claims-lifecycle-357"></a>

### H-CLAIMS-LIFECYCLE-357 · Employee Advance · Currency

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Link field `currency` links to Currency and is required. Fetch its value from `employee.salary_currency` only when empty. Show it when the document is submitted or an employee is selected.

**Conditions**

- Fetch its value from `employee.salary_currency` only when empty.
- Show it when the document is submitted or an employee is selected.

**Edge cases**

- Fetch its value from `employee.salary_currency` only when empty.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L194–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L194-L203) `<module>`

---

<a id="h-claims-lifecycle-358"></a>

### H-CLAIMS-LIFECYCLE-358 · Employee Advance · Paid Amount (Company Currency) and Paid Amount

`data-model` · trigger `called-by:DocType` · applies to Employee Advance · confidence high

The Currency field `base_paid_amount` uses company default currency and is read-only, excluded on copy. The Currency field `paid_amount` uses the currency specified by `currency` and is read-only, excluded on copy.

**Conditions**

- The Currency field `base_paid_amount` uses company default currency and is read-only, excluded on copy.
- The Currency field `paid_amount` uses the currency specified by `currency` and is read-only, excluded on copy.

**Evidence** [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L228–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L228-L245) `<module>`

---

<a id="h-claims-lifecycle-359"></a>

### H-CLAIMS-LIFECYCLE-359 · Employee Boarding Activity · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

Employee Boarding Activity is defined as a child table. The definition enables change tracking. Default ordering is by `creation` descending.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L103–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L103-L103) `<module>`; [employee_boarding_activity.json L110–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L110-L111) `<module>`; [employee_boarding_activity.json L98–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L98-L98) `<module>`; [employee_boarding_activity.json L107–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L107-L107) `<module>`; [employee_boarding_activity.json L108–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L108-L108) `<module>`

---

<a id="h-claims-lifecycle-360"></a>

### H-CLAIMS-LIFECYCLE-360 · Employee Boarding Activity · Activity Name

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

The Data field `activity_name` holds text or display content and is required.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L21–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L21-L28) `<module>`

---
