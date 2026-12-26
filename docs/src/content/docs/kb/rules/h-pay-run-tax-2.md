---
title: "H-PAY-RUN-TAX: rules 121 to 240"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 2 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-run-tax-121"></a>

### H-PAY-RUN-TAX-121 · Select slips pending processing

`defaulting` · trigger `called-by:get_sal_slip_list` · applies to Payroll Entry · confidence high

Return name and salary structure for slips of requested document status in this run wholly inside its dates, with null or empty journal reference and matching timesheet flag treating null as zero. Return dictionaries if requested and take update locks only when requested. By default return tuples without locking, ordering or pagination. A populated journal reference excludes a slip even if its other fields match.

**Conditions**

- All status, containment, reference and timesheet predicates must match.

**Evidence** [payroll_entry.py L313–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L313-L334) `PayrollEntry.get_sal_slip_list`

**Tests cited** `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`, `TestPayrollEntry.test_accrual_for_partially_manually_submitted_salary_slips`

---

<a id="h-pay-run-tax-122"></a>

### H-PAY-RUN-TAX-122 · Dispatch slip submission

`automation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.submit_salary_slips` · applies to Payroll Entry · confidence high

Require POST and write permission. Fetch pending drafts and pass them and the run to submission with progress disabled, even for an empty list. Above 30 drafts or when `enqueue_payroll_entry` is set, persist Queued, alert and enqueue with timeout 3000. Otherwise submit inline.

**Conditions**

- Write access is required. Queue if forced or draft count exceeds 30.

**Refused when**

- Deny submission without write rights.

**Evidence** [payroll_entry.py L336–356](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L336-L356) `PayrollEntry.submit_salary_slips`

**Tests cited** `TestPayrollEntry.test_salary_slip_operation_queueing`, `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`

---

<a id="h-pay-run-tax-123"></a>

### H-PAY-RUN-TAX-123 · Isolate slip failures

`state` · trigger `called-by:submit_salary_slips` · applies to Payroll Entry · confidence high

Lock pending manually submitted slips first and set the payroll execution flag. Load each requested draft by name. Leave negative net slips unsubmitted. For others save a checkpoint before submission, retaining successes and rolling back only that attempt on validation failure. Count both failures and successes for optional progress. The worker defaults to publishing progress. Both endpoint paths disable it and pass tuples, whose first element is the slip name.

**Conditions**

- Only nonnegative net pay reaches submission. Only a validation exception receives local rollback.

**Steps**

1. Lock pending manually submitted slips first and set the payroll execution flag.
2. Load each requested draft by name.
3. Leave negative net slips unsubmitted.
4. For others save a checkpoint before submission, retaining successes and rolling back only that attempt on validation failure.
5. Count both failures and successes for optional progress.

**Refused when**

- Negative pay or failed validation puts the slip on the failure list for reporting.

**Edge cases**

- Leave negative net slips unsubmitted.

**Formula**

Progress = processed × 100 / supplied draft count.

**Evidence** [payroll_entry.py L1810–1838](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1810-L1838) `submit_salary_slips_for_employees`; [payroll_entry.py L336–356](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L336-L356) `PayrollEntry.submit_salary_slips`; [payroll_entry.py L1810–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1810-L1823) `submit_salary_slips_for_employees`

**Tests cited** `TestPayrollEntry.test_salary_slip_that_fails_to_submit_stays_draft`, `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`, `TestPayrollEntry.test_accrual_for_partially_manually_submitted_salary_slips`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-124"></a>

### H-PAY-RUN-TAX-124 · Complete partial submission

`state` · trigger `called-by:submit_salary_slips` · applies to Payroll Entry · confidence high

If any new or manually submitted slips exist, accrue the combined list, then email only new successes when enabled. Persist the submission flag and Submitted status and clear errors even with rejected peers. With neither group skip these writes. The payroll flag suppresses the normal per slip email. Concatenate new documents before locked manual records without deduplication. With neither new nor manual successes, leave any Queued state unchanged. For direct slip submission outside payroll, skip the per-slip email in patch mode as well.

**Conditions**

- There is a new success or a pending manual submission. Email additionally requires the email setting.

**Steps**

1. If any new or manually submitted slips exist, accrue their union, then email only new successes when enabled.
2. Persist the submission flag and Submitted status and clear errors even with rejected peers.
3. With neither group skip these writes.
4. The payroll flag suppresses the normal per slip email.

**Settings**

- Payroll Settings `email_salary_slip_to_employee` enables batch email.

**Evidence** [payroll_entry.py L1840–1845](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1840-L1845) `submit_salary_slips_for_employees`; [payroll_entry.py L358–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L358-L361) `PayrollEntry.email_salary_slip`; [salary_slip.py L202–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L202-L207) `SalarySlip.on_submit`; [payroll_entry.py L341–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L341-L349) `PayrollEntry.submit_salary_slips`; [salary_slip.py L193–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L210) `SalarySlip.on_submit`

**Tests cited** `TestPayrollEntry.test_salary_slip_operation_failure`, `TestPayrollEntry.test_salary_slip_that_fails_to_submit_stays_draft`, `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`, `TestPayrollEntry.test_accrual_for_partially_manually_submitted_salary_slips`

---

<a id="h-pay-run-tax-125"></a>

### H-PAY-RUN-TAX-125 · Report submission outcomes

`state` · trigger `called-by:submit_salary_slips_for_employees` · applies to Payroll Entry · confidence high

With neither successes nor failures tell the user there was nothing left to submit. With successes alone confirm the payroll period. Any failures take precedence and display links to the rejected slips. Success includes manual submissions. Use green for success and red for a failure list in processing order.

**Conditions**

- The presence of rejected slips overrides the success message.

**Evidence** [payroll_entry.py L1767–1789](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1767-L1789) `show_payroll_submission_status`; [payroll_entry.py L1845–1845](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1845-L1845) `submit_salary_slips_for_employees`

**Tests cited** `TestPayrollEntry.test_salary_slip_that_fails_to_submit_stays_draft`

---

<a id="h-pay-run-tax-126"></a>

### H-PAY-RUN-TAX-126 · Worker transaction and error handling

`state` · trigger `called-by:log_payroll_failure` · applies to Payroll Entry · confidence high

On an escaping worker error roll back outside tests. Log the stage and run, pop the last framework message or use exception text, extract the message from parsed text or mapping when possible and otherwise retain raw content. Append an error log link and persist Failed and the message. In either outcome commit outside tests and publish stage completion to the session user. Submission then clears the payroll flag. The fallback to raw content requires an extraction exception. A mapping without message text can instead fail when appending the link. Creation loads the run before entering its handler, and submission resets the payroll flag only after the completion block.

**Conditions**

- Rollback and error persistence require an exception. Tests skip rollback and explicit commit.

**Steps**

1. On an escaping worker error roll back outside tests.
2. Log the stage and run, pop the last framework message or use exception text, extract the message from parsed text or mapping when possible and otherwise retain raw content.
3. Append an error log link and persist Failed and the message.
4. In either outcome commit outside tests and publish stage completion to the session user.
5. Submission then clears the payroll flag.

**Refused when**

- An unhandled creation or submission failure records the diagnostic and error log link.

**Evidence** [payroll_entry.py L1756–1764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1756-L1764) `create_salary_slips_for_employees`; [payroll_entry.py L1847–1857](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1847-L1857) `submit_salary_slips_for_employees`; [payroll_entry.py L1690–1708](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1690-L1708) `log_payroll_failure`; [payroll_entry.py L1711–1715](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1711-L1715) `create_salary_slips_for_employees`; [payroll_entry.py L1852–1857](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1852-L1857) `submit_salary_slips_for_employees`

**Tests cited** `TestPayrollEntry.test_salary_slip_operation_failure`

---

<a id="h-pay-run-tax-127"></a>

### H-PAY-RUN-TAX-127 · Dispatch cancellation

`automation` · trigger `cancel` · applies to Payroll Entry · confidence high

Count all linked slips regardless of status. Above 50, queue cancellation with timeout 3000 and notify the user that failures should add a comment and restore submitted status. Otherwise cancel synchronously.

**Conditions**

- Only more than 50 links use the queue.

**Evidence** [payroll_entry.py L146–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L146-L160) `PayrollEntry.cancel`; [payroll_entry.py L209–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L209-L210) `PayrollEntry.get_linked_salary_slips`

**Tests cited** `TestPayrollEntry.test_payroll_entry_cancellation`, `TestPayrollEntry.test_payroll_entry_cancellation_with_hr_manager`

---

<a id="h-pay-run-tax-128"></a>

### H-PAY-RUN-TAX-128 · Remove linked slips

`state` · trigger `on_cancel` · applies to Payroll Entry · confidence high

Ignore general ledger, salary slip and journal links during run cancellation. For each linked slip cancel it first only when submitted, then delete it regardless of status. Continue to journal and payment ledger cleanup.

**Conditions**

- Only submitted slips need cancellation before deletion.

**Steps**

1. Ignore general ledger, salary slip and journal links during run cancellation.
2. For each linked slip cancel it first only when submitted, then delete it regardless of status.
3. Continue to journal and payment ledger cleanup.

**Evidence** [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L162–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L162-L169) `PayrollEntry.delete_linked_salary_slips`; [payroll_entry.py L209–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L209-L210) `PayrollEntry.get_linked_salary_slips`

**Tests cited** `TestPayrollEntry.test_payroll_entry_cancellation`, `TestPayrollEntry.test_payroll_entry_cancellation_with_hr_manager`

---

<a id="h-pay-run-tax-129"></a>

### H-PAY-RUN-TAX-129 · Cancel referenced accounting documents

`state` · trigger `on_cancel` · applies to Payroll Entry · confidence high

For each distinct journal with a submitted account row referencing this run, cancel distinct submitted payment ledger entries for that journal voucher before cancelling the journal. Then cancel distinct submitted payment ledger entries against this run. Ignore permissions on these cancellations. Draft journals and previously cancelled rows do not qualify.

**Conditions**

- The account reference must match run type and name. Payment records must be submitted.

**Steps**

1. For each distinct journal with a submitted account row referencing this run, cancel distinct submitted payment ledger entries for that journal voucher before cancelling the journal.
2. Then cancel distinct submitted payment ledger entries against this run.
3. Ignore permissions on these cancellations.
4. Draft journals and previously cancelled rows do not qualify.

**Evidence** [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L196–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L196-L207) `PayrollEntry.cancel_linked_payment_ledger_entries`

**Tests cited** `TestPayrollEntry.test_payroll_entry_cancellation`, `TestPayrollEntry.test_payroll_entry_cancellation_with_hr_manager`, `TestPayrollEntry.test_payroll_entry_cancellation_against_cancelled_journal_entry`, `TestPayrollEntry.test_employer_contribution_journal_entry`

---

<a id="h-pay-run-tax-130"></a>

### H-PAY-RUN-TAX-130 · Reset cancelled payroll

`state` · trigger `on_cancel` · applies to Payroll Entry · confidence high

After cancellation clear both salary processing flags and the error text and persist Cancelled. Discard writes only Cancelled.

**Evidence** [payroll_entry.py L137–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L137-L141) `PayrollEntry.on_cancel`; [payroll_entry.py L143–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L143-L144) `PayrollEntry.on_discard`

**Tests cited** `TestPayrollEntry.test_payroll_entry_cancellation`, `TestPayrollEntry.test_payroll_entry_status`, `TestPayrollEntry.test_status_on_discard`

---

<a id="h-pay-run-tax-131"></a>

### H-PAY-RUN-TAX-131 · Journal payroll reference search

`permission` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_payroll_entries_for_jv` · applies to Payroll Entry · confidence high

Sanitize search inputs. Return permitted submitted payroll names containing the text ordered by name with requested offset and page length. Exclude every name already referenced as Payroll Entry by any journal account row regardless of journal status. The body ignores the requested search field and additional filters and returns raw name rows.

**Conditions**

- Names must be submitted, readable, matching and unreferenced.

**Evidence** [payroll_entry.py L1860–1886](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1860-L1886) `get_payroll_entries_for_jv`

**Tests cited** `TestPayrollEntry.test_get_payroll_entries_for_jv_filters_docstatus`

---

<a id="h-pay-run-tax-132"></a>

### H-PAY-RUN-TAX-132 · Resolve salary accounts

`validation` · trigger `called-by:get_salary_component_account` · applies to Payroll Entry · confidence high

Use a cached lookup by salary component parent and run company to obtain the posting account. No fallback account is provided. Read a single account with no explicit ordering or parent type test.

**Conditions**

- A company component account is absent or blank.

**Refused when**

- Block accounting and link the component requiring an account.

**Edge cases**

- No fallback account is provided.

**Evidence** [payroll_entry.py L363–378](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L363-L378) `PayrollEntry.get_salary_component_account`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `Database.get_value`

---

<a id="h-pay-run-tax-133"></a>

### H-PAY-RUN-TAX-133 · Accounting detail eligibility

`defaulting` · trigger `called-by:get_salary_components` · applies to Payroll Entry · confidence high

For eligible unlinked submitted slips join details by parent for the requested child field. Return component, amount, field, supplement, structure and employee. Include rows counted in totals and also total exclusions explicitly allowed in accounts. No eligible slips yields no result. The details query has no explicit ordering, limit, statistical flag or detail status test. An eligible slip population with no matching details yields an empty list.

**Conditions**

- `do_not_include_in_total` equals zero or it equals one and `do_not_include_in_accounts` equals zero.

**Evidence** [payroll_entry.py L380–408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L380-L408) `PayrollEntry.get_salary_components`

**Tests cited** `TestPayrollEntry.test_component_exclusion_from_accounting_entries`

---

<a id="h-pay-run-tax-134"></a>

### H-PAY-RUN-TAX-134 · Allocation hierarchy

`defaulting` · trigger `called-by:get_payroll_cost_centers_for_employee` · applies to Payroll Entry · confidence high

Cache a cost center map by employee alone. Use the latest submitted assignment matching employee and structure effective by run end. Map its child centers to percentages. Without children put 100 percent on the employee payroll center, else the department payroll center if available, else the run center. For duplicate center keys the last returned percentage wins without explicit child ordering. No normalization is applied. A later structure for a cached employee reuses that allocation.

**Conditions**

- Resolve only on a cache miss. Fallbacks require an empty assignment allocation.

**Edge cases**

- Without children put 100 percent on the employee payroll center, else the department payroll center if available, else the run center.

**Porting notes**

- Structure changes within the same run reuse the first employee allocation. Duplicate centers collapse.

**Evidence** [payroll_entry.py L527–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L527-L571) `PayrollEntry.get_payroll_cost_centers_for_employee`

**Tests cited** `TestPayrollEntry.test_payroll_entry_with_employee_cost_center`, `TestPayrollEntry.test_employee_cost_center_breakup`

---

<a id="h-pay-run-tax-135"></a>

### H-PAY-RUN-TAX-135 · Split and consolidate components

`calculation` · trigger `called-by:get_salary_component_total` · applies to Payroll Entry · confidence high

For each selected row allocate its numeric amount by employee cost center percentages without intermediate rounding. Separate recognized advance deductions and accumulate other splits by component and center, then merge by resolved account and center. Include all splits in employee totals when tagging is enabled. No components yields no totals.

**Conditions**

- Only rows with components enter allocation. Advance matches bypass ordinary accounts.
- The employee totals flag controls separate employee accumulation.

**Formula**

Allocation = amount × percentage / 100.

**Evidence** [payroll_entry.py L410–444](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L410-L444) `PayrollEntry.get_salary_component_total`; [payroll_entry.py L573–582](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L573-L582) `PayrollEntry.get_account`

**Tests cited** `TestPayrollEntry.test_payroll_entry_with_employee_cost_center`, `TestPayrollEntry.test_employee_cost_center_breakup`, `TestPayrollEntry.test_advance_deduction_in_accrual_journal_entry`

---

<a id="h-pay-run-tax-136"></a>

### H-PAY-RUN-TAX-136 · Identify advance recoveries

`defaulting` · trigger `called-by:get_advance_deductions` · applies to Payroll Entry · confidence high

Only for deductions with supplement references, join distinct referenced Additional Salary identifiers to Employee Advance by reference name and type. Index by supplement and retain employee, advance account, allocated amount, center and advance reference per matching split. Otherwise return an empty lookup. No additional status, company or employee filter is applied to the join. Each matched allocation remains separate even for repeated references.

**Conditions**

- The component group is deductions and the supplement refers to an existing Employee Advance.

**Evidence** [payroll_entry.py L446–467](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L446-L467) `PayrollEntry.get_advance_deductions`; [payroll_entry.py L469–485](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L469-L485) `PayrollEntry.add_advance_deduction_entry`

**Tests cited** `TestPayrollEntry.test_advance_deduction_in_accrual_journal_entry`

---

<a id="h-pay-run-tax-137"></a>

### H-PAY-RUN-TAX-137 · Employee payable accumulators

`calculation` · trigger `called-by:set_employee_based_payroll_payable_entries` · applies to Payroll Entry · confidence high

Initialize totals by employee and component type at zero and increment by each supplied amount. Retain only the first truthy structure supplied for that employee.

**Conditions**

- Structure is recorded only if provided and absent from the employee map.

**Formula**

New employee type total = previous total + supplied amount.

**Evidence** [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`

**Tests cited** `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`

---

<a id="h-pay-run-tax-138"></a>

### H-PAY-RUN-TAX-138 · Prepare accrual journals

`automation` · trigger `called-by:make_accrual_jv_entry` · applies to Payroll Entry · confidence high

Require run write permission. Reset employee totals and advance rows, gather earnings and deductions and read employer contributions before linking slips. Use Journal Entry Account debit amount precision in account currency. Start ordinary accrual only for nonempty earnings or ordinary deductions. Process employer contributions separately afterward.

**Conditions**

- Ordinary accrual needs earnings or deductions. Contribution processing is independent.

**Steps**

1. Require run write permission.
2. Reset employee totals and advance rows, gather earnings and deductions and read employer contributions before linking slips.
3. Use Journal Entry Account debit amount precision in account currency.
4. Start ordinary accrual only for nonempty earnings or ordinary deductions.
5. Process employer contributions separately afterward.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` enables employee payable detail.

**Refused when**

- No write permission stops accrual.

**Evidence** [payroll_entry.py L584–619](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L584-L619) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L666–666](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L666-L666) `PayrollEntry.make_accrual_jv_entry`

**Tests cited** `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`, `TestPayrollEntry.test_employer_contribution_journal_entry`

---

<a id="h-pay-run-tax-139"></a>

### H-PAY-RUN-TAX-139 · Post salary accrual

`posting` · trigger `called-by:make_accrual_jv_entry` · applies to Payroll Entry · confidence high

With write permission and a nonempty earnings or ordinary deductions map, debit earnings and credit deductions by account and center, falling back to the run center. Credit each advance recovery separately with Employee party, Employee Advance reference and affirmative advance flag. Compute the aggregate residual from originals rounded individually at Journal Entry Account debit precision in account currency. Credit run-referenced payroll payable at the run center for that residual or, with employee accounting, for each employee’s earnings less deductions using zero for missing totals. Convert each row separately under [H-PAY-RUN-TAX-141](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-141) and omit zero conversions before rounding. Request journal submission with period remark and slip links.

**Conditions**

- Require run write permission and either earnings or ordinary deductions. Advance recoveries alone cannot trigger this journal. Individual payable credits require the employee switch.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` defaults off and replaces the combined payable credit when on.

**Refused when**

- No write permission stops accrual.

**Formula**

Residual = rounded earning debits − rounded ordinary credits − rounded advance credits in payroll amounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Earning accounts | Deduction accounts, advance accounts and payroll payable | Allocated payroll amounts converted for each account | For each distinct parent journal of submitted account rows referencing this run, cancel its distinct submitted Payment Ledger Entries by voucher type and number before cancelling the journal. Bypass permissions on both. |

**Evidence** [payroll_entry.py L620–664](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L620-L664) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L829–871](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L829-L871) `PayrollEntry.get_payable_amount_for_earnings_and_deductions`; [payroll_entry.py L487–514](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L487-L514) `PayrollEntry.set_accounting_entries_for_advance_deductions`; [payroll_entry.py L916–928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L916-L928) `PayrollEntry.set_payable_amount_against_payroll_payable_account`; [payroll_entry.py L958–979](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L958-L979) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L584–619](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L584-L619) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L885–915](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L885-L915) `PayrollEntry.set_payable_amount_against_payroll_payable_account`; [payroll_entry.py L981–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L981-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_settings.json L109–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L109-L115) `<module>`; [payroll_entry.py L811–818](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L811-L818) `PayrollEntry.make_journal_entry`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`, `TestPayrollEntry.test_advance_deduction_in_accrual_journal_entry`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-140"></a>

### H-PAY-RUN-TAX-140 · Employee accrual credits

`posting` · trigger `called-by:set_payable_amount_against_payroll_payable_account` · applies to Payroll Entry · confidence high

With employee accounting, replace the aggregate credit with separate payroll payable credits by employee. Use run cost center and reference and Employee party. Treat absent or falsy component totals as zero. The employee totals include advance splits and are accumulated before journal rounding. Convert and round each net independently at debit precision under [H-PAY-RUN-TAX-141](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-141). Skip a zero conversion and retain negative nets with nonzero conversion.

**Conditions**

- The ordinary accrual gate in [H-PAY-RUN-TAX-138](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-138) passed and employee accounting is enabled.

**Formula**

Individual payable = employee earnings − employee deductions.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Salary accrual expenses | Employee payroll payable | Employee residual in account currency | For each distinct parent journal of submitted account rows referencing this run, cancel its distinct submitted Payment Ledger Entries by voucher type and number before cancelling the journal. Bypass permissions on both. |

**Evidence** [payroll_entry.py L873–915](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L873-L915) `PayrollEntry.set_payable_amount_against_payroll_payable_account`; [payroll_entry.py L972–987](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L972-L987) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L424–440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L424-L440) `PayrollEntry.get_salary_component_total`; [payroll_entry.py L585–617](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L585-L617) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L947–979](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L947-L979) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L998–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L998-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`

**Tests cited** `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`

---

<a id="h-pay-run-tax-141"></a>

### H-PAY-RUN-TAX-141 · Build journal rows

`calculation` · trigger `called-by:get_accounting_entries_and_payable_amount` · applies to Payroll Entry · confidence high

Default an omitted entry type to credit. Register each account and company currency once. For a company-currency account multiply the numeric amount by the run exchange rate and use a row rate of one. Otherwise retain the numeric amount and carry the run rate. Carry account, numeric rate, center, project and each supplied run dimension. Debit adds and credit subtracts the rounded original from payable even when the converted amount is zero. Other types credit against the run without changing payable.

**Conditions**

- Currency conversion depends on account currency equality with company currency. Party and explicit reference require truthy inputs. Only nonzero conversions produce rows.

**Steps**

1. Round the converted amount separately at the supplied precision using [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230). Accrual callers supply journal debit precision in account currency.
2. Attach Employee party for a truthy party. A truthy explicit reference type replaces type and name and sets the supplied advance flag, which defaults to null.
3. Copy dimensions, then append only if the unrounded conversion is truthy, even when its rounded value is zero. Return the running payable.

**Edge cases**

- Other types create a run referenced credit without altering the balance.

**Formula**

Balance change = positive rounded original for debit, negative rounded original for credit, zero otherwise.

**Evidence** [payroll_entry.py L930–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L930-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L611–618](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L611-L618) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L678–679](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L678-L679) `PayrollEntry.make_employer_contribution_jv_entry`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_advance_deduction_in_accrual_journal_entry`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-142"></a>

### H-PAY-RUN-TAX-142 · Journal currency conversion

`calculation` · trigger `called-by:get_amount_and_exchange_rate_for_journal_entry` · applies to Payroll Entry · confidence high

Register account and company currencies once each. For company currency accounts multiply numeric payroll amount by run rate and set row rate to one. Otherwise keep the payroll amount and set row rate to the run exchange rate. No third currency rate is queried. Numeric conversion treats absent or malformed amounts and conversion rates as zero. Registration precedes any row omission.

**Conditions**

- Conversion applies when account currency equals company currency.

**Formula**

Account amount = payroll amount × (run `exchange_rate` for company currency, otherwise 1).

**Evidence** [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [payroll_entry.py L947–954](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L947-L954) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1003–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1003-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`

---

<a id="h-pay-run-tax-143"></a>

### H-PAY-RUN-TAX-143 · Contribution account pair

`validation` · trigger `called-by:get_employer_contribution_accounts` · applies to Payroll Entry · confidence high

Bulk read Salary Component account rows by company, parent type and requested names. Require both expense and liability accounts for every requested contribution component. The caller requests distinct component names. Duplicate mappings use the last returned pair without an explicit sort.

**Conditions**

- Any mapping is absent or either account is empty.

**Refused when**

- Stop and link the component needing both accounts.

**Evidence** [payroll_entry.py L757–780](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L757-L780) `PayrollEntry.get_employer_contribution_accounts`; [payroll_entry.py L671–676](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L671-L676) `PayrollEntry.make_employer_contribution_jv_entry`

**Tests cited** `TestPayrollEntry.test_employer_contribution_journal_entry`

---

<a id="h-pay-run-tax-144"></a>

### H-PAY-RUN-TAX-144 · Balance contribution splits

`calculation` · trigger `called-by:make_employer_contribution_jv_entry` · applies to Payroll Entry · confidence high

Skip empty contributions. Round each item first to Journal Entry Account debit precision in account currency. For all but the last employee center round each percentage share at that precision. Give the last center the rounded difference. Accumulate by expense account and center and credit the full rounded item per liability account, subdividing by employee only when enabled. The last percentage itself is unused. The split order follows the employee allocation map in [H-PAY-RUN-TAX-134](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-134). Apply [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) at each stated rounding step.

**Conditions**

- There are contribution rows. Only the final center absorbs the remainder.

**Steps**

1. Skip empty contributions.
2. Round each item first to Journal Entry Account debit precision in account currency.
3. For all but the last employee center round each percentage share at that precision.
4. Give the last center the rounded difference.
5. Accumulate by expense account and center and credit the full rounded item per liability account, subdividing by employee only when enabled.

**Edge cases**

- Skip empty contributions.

**Formula**

Earlier split = rounded(item × percentage / 100). Final split = rounded(item − sum of earlier splits).

**Evidence** [payroll_entry.py L668–708](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L668-L708) `PayrollEntry.make_employer_contribution_jv_entry`

**Tests cited** `TestPayrollEntry.test_employer_contribution_journal_entry`, `TestPayrollEntry.test_employer_contribution_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_employer_contribution_jv_balances_with_cost_center_split_rounding`

---

<a id="h-pay-run-tax-145"></a>

### H-PAY-RUN-TAX-145 · Separate contribution journal

`posting` · trigger `called-by:make_employer_contribution_jv_entry` · applies to Payroll Entry · confidence high

If any expense bucket is nonzero, debit expenses at allocated centers falling back to run center. Credit liabilities at run center with run reference and optional employee party. Submit a separate employer contribution journal with period remark without passing salary slips for linking. Skip if every expense total is zero. Use [H-PAY-RUN-TAX-141](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-141) separately on each bucket with journal debit precision, ignoring its returned running balance. A zero conversion is dropped. The contribution title is supplied explicitly and the journal does not reduce payroll payable.

**Conditions**

- Some expense aggregate is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Contribution expenses | Contribution liabilities | Rounded allocations and liability totals in account currency | For each distinct parent journal of submitted account rows referencing this run, cancel its distinct submitted Payment Ledger Entries by voucher type and number before cancelling the journal. Bypass permissions on both. |

**Evidence** [payroll_entry.py L707–755](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L707-L755) `PayrollEntry.make_employer_contribution_jv_entry`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L678–680](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L678-L680) `PayrollEntry.make_employer_contribution_jv_entry`; [payroll_entry.py L947–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L947-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`

**Tests cited** `TestPayrollEntry.test_employer_contribution_journal_entry`, `TestPayrollEntry.test_employer_contribution_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_employer_contribution_jv_balances_with_cost_center_split_rounding`

---

<a id="h-pay-run-tax-146"></a>

### H-PAY-RUN-TAX-146 · Save journal header

`state` · trigger `called-by:make_journal_entry` · applies to Payroll Entry · confidence high

Create a journal with caller type, remark and accounts, run posting date and company. Set multi currency only for more than one recorded currency and relax party requirements only without employee accounting. For ordinary journals use caller title or payroll payable. Save bypassing permissions before optional submission. By default use an ordinary journal, blank remark, no employee accounting, no slip list and no submission. Save errors propagate before the submission handler is entered.

**Conditions**

- Title assignment requires Journal Entry type and multiple currencies require more than one list entry.

**Steps**

1. Create a journal with caller type, remark and accounts, run posting date and company.
2. Set multi currency only for more than one recorded currency and relax party requirements only without employee accounting.
3. For ordinary journals use caller title or payroll payable.
4. Save bypassing permissions before optional submission.

**Evidence** [payroll_entry.py L782–812](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L812) `PayrollEntry.make_journal_entry`; [payroll_entry.py L813–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L813-L827) `PayrollEntry.make_journal_entry`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-147"></a>

### H-PAY-RUN-TAX-147 · Link accrual slips

`state` · trigger `called-by:make_journal_entry` · applies to Payroll Entry · confidence high

Submit only when requested. If given slips, bulk assign their journal reference by name, then return the journal document. On submission or linking exception log and rethrow, displaying the exception directly only for exact string, list or tuple types. Journal cancellation clears matching references on noncancelled slips. The slip update uses names alone without checking prior links or status. An omitted journal name writes null, whereas the cancellation hook writes an empty string.

**Conditions**

- Submission requires `submit_journal_entry`. Linking requires a nonempty slip list. Cancellation clears only matching references with status below two.

**Steps**

1. Submit only when requested.
2. If given slips, bulk assign their journal reference by name, then return the journal document.
3. On submission or linking exception log and rethrow, displaying the exception directly only for exact string, list or tuple types.
4. Journal cancellation clears matching references on noncancelled slips.

**Refused when**

- Submission or linking failure is logged against the run and propagated to its caller.

**Evidence** [payroll_entry.py L813–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L813-L827) `PayrollEntry.make_journal_entry`; [payroll_entry.py L1262–1268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1262-L1268) `PayrollEntry.set_journal_entry_in_salary_slips`; [hooks.py L211–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L211-L217) `<module>`; [salary_slip.py L2581–2590](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2581-L2590) `<module>`

**Tests cited** `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`, `TestPayrollEntry.test_accrual_for_partially_manually_submitted_salary_slips`, `TestPayrollEntry.test_employer_contribution_journal_entry`

---

<a id="h-pay-run-tax-148"></a>

### H-PAY-RUN-TAX-148 · Check existing payments

`defaulting` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.has_bank_entries` · applies to Payroll Entry · confidence high

Report whether any bank or cash journal has an account row referencing this payroll type and name, regardless of status. The separate withheld payment indicator is true precisely when no employee row remains flagged withheld. It does not count payment vouchers.

**Conditions**

- Any matching journal sets the first flag. Absence of flagged employees sets the second.

**Evidence** [payroll_entry.py L1034–1055](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1034-L1055) `PayrollEntry.has_bank_entries`

---

<a id="h-pay-run-tax-149"></a>

### H-PAY-RUN-TAX-149 · Payment prerequisites

`validation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.make_bank_entry` · applies to Payroll Entry · confidence high

Require POST, write access and a payment account before preparing bank entries. Reset employee totals, retrieve the accounting mode and select details for regular pay unless withheld pay is requested.

**Conditions**

- The run must be writable and contain a payment account.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` controls individual debits.

**Refused when**

- Deny payment without write permission.
- A missing account stops payment with a link to the run needing configuration.

**Evidence** [payroll_entry.py L1057–1074](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1057-L1074) `PayrollEntry.make_bank_entry`

**Tests cited** `TestPayrollEntry.test_bank_entry_without_payment_account`

---

<a id="h-pay-run-tax-150"></a>

### H-PAY-RUN-TAX-150 · Payment population

`defaulting` · trigger `called-by:get_salary_slip_details` · applies to Payroll Entry · confidence high

Join submitted slips linked to this run and contained within its dates to details. Include rows counted in totals or excluded from totals but explicitly allowed in accounting. Select slip, employee, structure, withholding cycle, component, amount and child field, adding loan repayment only with lending installed. Withheld requests require Withheld status and regular requests exclude it. The query does not test timesheet mode, existing accrual links or payment journal existence. It returns dictionaries with no explicit order, limit or deduplication.

**Conditions**

- Slip status must match the requested group and `do_not_include_in_total` must be zero or one with `do_not_include_in_accounts` zero in the latter case.

**Evidence** [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`

**Tests cited** `TestPayrollEntry.test_component_exclusion_from_accounting_entries`

---

<a id="h-pay-run-tax-151"></a>

### H-PAY-RUN-TAX-151 · Net bank payment

`calculation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.make_bank_entry` · applies to Payroll Entry · confidence high

Ignore statistical components and fields outside earnings and deductions. Add earnings and subtract deductions, accumulating the same employee details and structure when tagging is active. Subtract loan repayments or zero. Only a positive balance creates a payment journal with regular or withheld remark. Otherwise return no journal. The statistical check uses a cached component lookup and a falsy result permits inclusion. The loan calculation receives all selected details, including rows skipped by this loop.

**Conditions**

- Only nonstatistical earnings and deductions count. Net must be positive to pay.

**Edge cases**

- Only a positive balance creates a payment journal with regular or withheld remark.

**Formula**

Payment = earnings − deductions − total loan repayments.

**Evidence** [payroll_entry.py L1073–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1073-L1109) `PayrollEntry.make_bank_entry`

**Tests cited** `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`, `TestPayrollEntry.test_skip_bank_entry_for_employees_with_zero_amount`, `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

---

<a id="h-pay-run-tax-152"></a>

### H-PAY-RUN-TAX-152 · Deduplicate loans by employee

`calculation` · trigger `called-by:process_loan_repayments_for_bank_entry` · applies to Payroll Entry · confidence high

With lending installed keep the last returned detail per employee across all selected fields and structures, without explicit query ordering. Sum numeric loan repayments from those rows, substituting zero for missing amounts. If the employee map is nonempty, add each truthy repayment by employee alone, initializing that type total at zero. Store the supplied truthy structure only if that employee has no structure key yet. The last repayment may therefore use a different structure from the one retained for cost allocation. Without lending the wrapper returns no value and the caller subtracts zero.

**Conditions**

- Lending is installed. Individual accumulation additionally needs a nonempty map and a truthy repayment.

**Edge cases**

- Without lending the wrapper supplies no value.

**Formula**

Loan offset = sum of last repayment per employee.

**Evidence** [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L1081–1096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1081-L1096) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1143–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1143-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.py L1211–1213](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1211-L1213) `PayrollEntry.set_accounting_entries_for_bank_entry`

**Tests cited** `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

**Audit** round 1: inaccurate, then corrected

---

<a id="h-pay-run-tax-153"></a>

### H-PAY-RUN-TAX-153 · Draft bank or cash voucher

`posting` · trigger `called-by:set_accounting_entries_for_bank_entry` · applies to Payroll Entry · confidence high

Credit the payment account with bank link at run center. Without employee totals debit payroll payable once at run center with run reference. Convert each side by its own account and use journal account debit precision for both. Apply dimensions. Save as Cash Entry for Cash account type and Bank Entry otherwise with period and payment description, leaving submission off. Register each account and company currency once. For a company-currency account multiply the numeric amount by the run exchange rate and use a row rate of one. Otherwise retain the numeric amount and carry the run rate. Append both rows even when conversion or rounding produces zero. Use [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) for rounding.

**Conditions**

- The total after loan deductions is positive and the employee map is empty.

**Steps**

1. Credit the payment account with bank link at run center.
2. Without employee totals debit payroll payable once at run center with run reference.
3. Convert each side by its own account and use journal account debit precision for both.
4. Apply dimensions.
5. Save as Cash Entry for Cash account type and Bank Entry otherwise with period and payment description, leaving submission off.

**Edge cases**

- Without employee totals debit payroll payable once at run center with run reference.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payroll payable | Payment account | Converted net pay at account precision, pending submission | For each distinct parent journal of submitted account rows referencing this run, cancel its distinct submitted Payment Ledger Entries by voucher type and number before cancelling the journal. Bypass permissions on both. |

**Evidence** [payroll_entry.py L1169–1194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1169-L1194) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1232–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1232-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L782–815](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L815) `PayrollEntry.make_journal_entry`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L1095–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1095-L1104) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_loan_repayment_from_salary`

---

<a id="h-pay-run-tax-154"></a>

### H-PAY-RUN-TAX-154 · Employee payment allocations

`posting` · trigger `called-by:set_accounting_entries_for_bank_entry` · applies to Payroll Entry · confidence high

For a positive run payment credit the payment account at the run center with the bank link. When employee totals exist subtract deductions and loan repayments from earnings per employee, using zero for falsy inputs. Skip zero nets and retain negative ones. Use the payment account for conversion on both sides, multiplying by the run rate and using rate one for company currency, otherwise keeping the amount and carrying the run rate. Round the credit and each converted percentage share independently at journal account debit precision using [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230). Debit payroll payable by Employee and center with run reference.

**Conditions**

- Run payment is positive, employee totals exist and only nonzero employee nets receive allocations.

**Steps**

1. Copy dimensions to both sides and retain rounded zero shares. There is no residual correction.
2. Save without submission as a Cash Entry for a Cash payment account or Bank Entry otherwise, with payment description and period.

**Edge cases**

- Skip exactly zero but retain negative results.

**Formula**

Debit share = rounded(converted earnings less deductions and loans × percentage / 100).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payroll payable by employee | Payment account | Net split using payment account currency | For each distinct parent journal of submitted account rows referencing this run, cancel its distinct submitted Payment Ledger Entries by voucher type and number before cancelling the journal. Bypass permissions on both. |

**Evidence** [payroll_entry.py L1172–1178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1172-L1178) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1196–1231](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1196-L1231) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L1095–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1095-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1180–1194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1180-L1194) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1250–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1250-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L782–816](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L816) `PayrollEntry.make_journal_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`

**Tests cited** `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`, `TestPayrollEntry.test_skip_bank_entry_for_employees_with_zero_amount`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-155"></a>

### H-PAY-RUN-TAX-155 · Release withheld pay

`state` · trigger `called-by:make_bank_entry` · applies to Payroll Entry · confidence high

For positive withheld payment store the journal on the selected cycles. Journal submission or cancellation finds submitted cycles by journal. Set related slips to Submitted on payment or Withheld on reversal. Clear or restore the employee withholding flag across all payroll detail rows for those employees. Mark matching cycles released or unreleased, clear the journal on reversal and refresh parent status. Cycle identifiers for the draft link come from all selected details. The slip status update filters by cycle alone. The submitted parent becomes Released only if all cycles are released, otherwise Withheld. Draft and cancelled parents keep the corresponding status.

**Conditions**

- Creation requires withheld mode and positive total. Journal hooks do nothing without matching submitted cycles.

**Steps**

1. For positive withheld payment store the journal on the selected cycles.
2. Journal submission or cancellation finds submitted cycles by journal.
3. Set related slips to Submitted on payment or Withheld on reversal.
4. Clear or restore the employee withholding flag across all payroll detail rows for those employees.
5. Mark matching cycles released or unreleased, clear the journal on reversal and refresh parent status.

**Porting notes**

- The employee detail update is unrestricted by payroll parent.

**Evidence** [payroll_entry.py L1098–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1098-L1109) `PayrollEntry.make_bank_entry`; [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`; [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L46–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L46-L60) `SalaryWithholding.set_status`

---

<a id="h-pay-run-tax-156"></a>

### H-PAY-RUN-TAX-156 · Derive payroll window

`defaulting` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_start_end_dates` · applies to Payroll Entry · confidence high

The document helper uses start or posting date and company and writes both returned boundaries back to the document. For Monthly or empty-string frequency use the fiscal month bounds. Bimonthly selects month start through day 15 for dates through that day and day 16 through month end otherwise. Weekly and fortnightly preserve start and add 6 and 13 days respectively. Daily ends on its start.

**Conditions**

- Monthly, blank and Bimonthly need fiscal year resolution.

**Edge cases**

- Unknown or mis-cased frequencies fail as described in [H-PAY-RUN-TAX-562](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-562).

**Evidence** [payroll_entry.py L1270–1273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1270-L1273) `PayrollEntry.set_start_end_dates`; [payroll_entry.py L1605–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1634) `get_start_end_dates`; [payroll_entry.py L1671–1675](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1671-L1675) `get_month_details`

---

<a id="h-pay-run-tax-157"></a>

### H-PAY-RUN-TAX-157 · Fiscal month anchors

`calculation` · trigger `called-by:get_start_end_dates` · applies to Payroll Entry · confidence high

Move the fiscal year start forward by the target month difference, adding twelve months if negative. Use that shifted date for month start and its year for calendar month length, last day and midpoint dates. Return the year, length and four dates.

**Conditions**

- A fiscal year start date must exist.

**Refused when**

- If no year start exists, report the missing fiscal year.

**Formula**

Month offset = (target month − fiscal opening month) modulo 12. Midpoints are days 15 and 16.

**Evidence** [payroll_entry.py L1662–1687](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1662-L1687) `get_month_details`

---

<a id="h-pay-run-tax-158"></a>

### H-PAY-RUN-TAX-158 · End from arbitrary start

`calculation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_end_date` · applies to Payroll Entry · confidence high

Require both arguments. Normalize the start as a date, using today for a falsy value. Lowercase a truthy frequency and use monthly only for a supplied falsy frequency. Add one calendar month for monthly and bimonthly, fourteen days for fortnightly, seven for weekly or one for daily, then subtract one day. Return the end as a hyphenated year, two-digit month and two-digit day except for bimonthly, which returns an empty end after computing the date.

**Conditions**

- Both inputs are supplied and the normalized frequency has an interval. Only bimonthly suppresses the result.

**Refused when**

- An omitted argument fails argument binding.
- An unknown nonempty frequency has no interval mapping and raises a type error before formatting.

**Formula**

End = supplied start + selected interval − 1 day.

**Evidence** [payroll_entry.py L1648–1659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1648-L1659) `get_end_date`; [payroll_entry.py L1637–1644](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1637-L1644) `get_frequency_kwargs`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`; [data.py L312–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L322) `add_to_date`; [data.py L67–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L67) `<module>`

**Tests cited** `TestPayrollEntry.test_get_end_date`

**Audit** round 1: inaccurate, then corrected

---

<a id="h-pay-run-tax-159"></a>

### H-PAY-RUN-TAX-159 · Pending overtime identifiers

`defaulting` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.get_unsubmitted_overtime_slips` · applies to Payroll Entry · confidence high

Return names of draft overtime slips linked to this run without date filtering. Apply a supplied truthy limit only. Zero leaves the query unlimited. There is no explicit sort or permission predicate.

**Conditions**

- Only draft records referencing this run qualify.

**Evidence** [payroll_entry.py L1430–1440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1430-L1440) `PayrollEntry.get_unsubmitted_overtime_slips`

---

<a id="h-pay-run-tax-160"></a>

### H-PAY-RUN-TAX-160 · Overtime eligibility

`validation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.get_overtime_slip_details` · applies to Payroll Entry · confidence high

For the supplied employees collect distinct submitted Present attendance within inclusive dates having nonblank nonnull overtime type. Remove employees with any noncancelled overtime slip overlapping the window including shared endpoints. Empty input or no attendance yields no candidates. The probe limits the draft search to one row. Eligibility itself is an unordered set difference and ignores the helper limit. The creation endpoint also invokes this filter independently of the setting.

**Conditions**

- Payroll Settings `create_overtime_slip` enables the eligibility probe. Matching attendance and no overlapping live slip are required.

**Settings**

- Payroll Settings `create_overtime_slip` gates the probe.

**Edge cases**

- Empty input or no attendance yields no candidates.

**Evidence** [payroll_entry.py L1443–1455](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1443-L1455) `PayrollEntry.get_overtime_slip_details`; [overtime_slip.py L391–438](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L391-L438) `filter_employees_for_overtime_slip_creation`; [payroll_entry.py L1373–1376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1373-L1376) `PayrollEntry.create_overtime_slips`

---

<a id="h-pay-run-tax-161"></a>

### H-PAY-RUN-TAX-161 · Dispatch overtime creation

`automation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.create_overtime_slips` · applies to Payroll Entry · confidence high

Require POST and run write permission. Filter listed staff for overtime eligibility and do nothing for an empty result. Pass run dates, posting date, company, currency and identifier to creation. Above 30 eligible employees or when `enqueue_payroll_entry` is set mark Queued, queue with timeout 3000 and alert. Otherwise run inline.

**Conditions**

- Write access and eligible employees are required. Queue if forced or over threshold.

**Refused when**

- Missing write access blocks overtime creation.

**Evidence** [payroll_entry.py L1364–1401](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1364-L1401) `PayrollEntry.create_overtime_slips`

---

<a id="h-pay-run-tax-162"></a>

### H-PAY-RUN-TAX-162 · Dispatch overtime submission

`automation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.submit_overtime_slips` · applies to Payroll Entry · confidence high

Require POST and write access. With linked draft overtime slips pass names and run identifier to submission. Above 30 drafts or with `enqueue_payroll_entry` set mark Queued, enqueue with timeout 3000 and alert. Otherwise run inline. No drafts means no work.

**Conditions**

- Write access and drafts are required. Queue if forced or over threshold.

**Refused when**

- Missing write access blocks overtime submission.

**Evidence** [payroll_entry.py L1403–1427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1403-L1427) `PayrollEntry.submit_overtime_slips`

---

<a id="h-pay-run-tax-163"></a>

### H-PAY-RUN-TAX-163 · Overtime creation result

`state` · trigger `called-by:create_overtime_slips_for_employees` · applies to Payroll Entry · confidence high

Copy arguments for each employee and shorten the end to an earlier relief date. Invoke overtime detail processing, counting successes and logging individual exceptions. Report successes and failures, write Failed for any error or Draft otherwise and signal completion to the session user. Only the detail and save call is inside the per-employee handler. Relief lookup and date parsing errors can escape it. In the shortened case convert the start to a date too. On failure clear the last message before collecting the reason and logging the traceback.

**Conditions**

- Only an earlier relieving date shortens the period.

**Steps**

1. Copy arguments for each employee and shorten the end to an earlier relief date.
2. Invoke overtime detail processing, counting successes and logging individual exceptions.
3. Report successes and failures, write Failed for any error or Draft otherwise and signal completion to the session user.

**Refused when**

- Each processing exception identifies the failed employee and reason without stopping the loop.

**Evidence** [payroll_entry.py L1387–1401](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1387-L1401) `PayrollEntry.create_overtime_slips`; [overtime_slip.py L441–476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L441-L476) `create_overtime_slips_for_employees`

---

<a id="h-pay-run-tax-164"></a>

### H-PAY-RUN-TAX-164 · Overtime submission result

`state` · trigger `called-by:submit_overtime_slips_for_employees` · applies to Payroll Entry · confidence high

Mark each slip as submitted through payroll before submitting. Report success count and individual failures, then write Failed for any error or Draft otherwise and publish completion to the session user. Clear the last framework message on each failure before collecting the reason and logging the traceback. A positive success count and an error list may both be displayed.

**Conditions**

- Only errors switch the result to Failed.

**Steps**

1. Mark each slip as submitted through payroll before submitting.
2. Report success count and individual failures, then write Failed for any error or Draft otherwise and publish completion to the session user.

**Refused when**

- Each exception is logged and reported with the slip and reason while processing continues.

**Evidence** [payroll_entry.py L1411–1427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1411-L1427) `PayrollEntry.submit_overtime_slips`; [overtime_slip.py L479–510](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L479-L510) `submit_overtime_slips_for_employees`

---

<a id="h-pay-run-tax-165"></a>

### H-PAY-RUN-TAX-165 · Run setup

`defaulting` · trigger `client` · applies to Payroll Entry · confidence high

Default missing posting date to today and require frequency outside timesheet mode. Initialize dimensions, restrict departments and liability leaf payable accounts by company, fetch its cost center and offer only company bank or cash leaves for payment. Exclude slips and journals from automatic cancellation. Replace completion listeners to reload on creation or submission of overtime and salary slips.

**Conditions**

- The date default requires a missing value.

**Evidence** [payroll_entry.js L4–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L4-L62) `<module>`; [payroll_entry.js L222–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L222-L240) `<module>`

---

<a id="h-pay-run-tax-166"></a>

### H-PAY-RUN-TAX-166 · Run workflow actions

`state` · trigger `client` · applies to Payroll Entry · confidence high

Hide the secondary action while queued. Saved drafts offer employee retrieval, primary when empty. With employees, no workflow and no slips created, show the indicated overtime action or submit the draft for slip creation when no overtime step exists. Submitted runs rebuild context buttons. Failed runs with errors link to the error and distinguish submission from creation by the created flag. List indicators show submitted blue, queued orange and all other defined states red.

**Conditions**

- Salary creation requires a saved draft, employees, no workflow, no created slips and no pending overtime step.

**Evidence** [payroll_entry.js L64–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L64-L133) `<module>`; [payroll_entry_list.js L5–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry_list.js#L5-L17) `<module>`

---

<a id="h-pay-run-tax-167"></a>

### H-PAY-RUN-TAX-167 · Save selection and show gaps

`automation` · trigger `client` · applies to Payroll Entry · confidence high

Fetch employees with the form frozen, mark dirty and save if the returned document has an employee table. Refresh and scroll to employees, rendering attendance results if enabled. Toggling attendance on with rows requests a fresh gap list. Otherwise blank the attendance panel.

**Conditions**

- Attendance queries require validation enabled and employee rows.

**Evidence** [payroll_entry.js L135–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L135-L155) `<module>`; [payroll_entry.js L427–447](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L427-L447) `<module>`; [payroll_entry.js L517–523](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L517-L523) `<module>`

---

<a id="h-pay-run-tax-168"></a>

### H-PAY-RUN-TAX-168 · Submitted run actions

`state` · trigger `client` · applies to Payroll Entry · confidence high

For submitted runs prioritize payment if slips are marked submitted or the manual completion flag exists. Otherwise offer submission when created and not queued or retry creation on failure before creation. Only on a clean form offer normal payment if none exists, otherwise release when the withheld payment flag is false. Remove both payment actions on edits.

**Conditions**

- Payment requires completion and a clean form. Retry requires Failed with no created slips.

**Edge cases**

- Otherwise offer submission when created and not queued or retry creation on failure before creation.

**Evidence** [payroll_entry.js L112–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L112-L115) `<module>`; [payroll_entry.js L158–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L158-L220) `<module>`; [payroll_entry.js L225–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L225-L229) `<module>`

---

<a id="h-pay-run-tax-169"></a>

### H-PAY-RUN-TAX-169 · Manual employee search

`validation` · trigger `client` · applies to Payroll Entry · confidence high

Require company, frequency and both dates even for timesheet mode. Send the employee query those values and payable, currency, department, branch, designation, timesheet mode and grade when truthy or numeric zero. Include populated employee identifiers for exclusion.

**Conditions**

- All four required values must be populated.

**Refused when**

- Block search with a list of all missing prerequisites.

**Evidence** [payroll_entry.js L242–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L242-L300) `<module>`

---

<a id="h-pay-run-tax-170"></a>

### H-PAY-RUN-TAX-170 · Invalidate employees and dates

`defaulting` · trigger `client` · applies to Payroll Entry · confidence high

Clear employees and refresh on frequency, company, department, grade, designation, branch, start or project change. Company changes update dimensions and fetch default currency and payable. A populated frequency requests both boundaries using posting date and suppresses the next start recalculation. Other populated start edits request the end only. Timesheet changes toggle frequency requiredness inversely. The frequency request omits company. On a returned result set the guard and write both dates. A guarded or empty start change clears the guard. End changes alone have no table reset here.

**Conditions**

- Only request both dates with frequency and only recalculate end for a populated start outside the programmatic update.

**Steps**

1. Clear employees and refresh on frequency, company, department, grade, designation, branch, start or project change.
2. Company changes update dimensions and fetch default currency and payable.
3. A populated frequency requests both boundaries using posting date and suppresses the next start recalculation.
4. Other populated start edits request the end only.
5. Timesheet changes toggle frequency requiredness inversely.

**Evidence** [payroll_entry.js L302–326](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L302-L326) `<module>`; [payroll_entry.js L361–410](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L361-L410) `<module>`; [payroll_entry.js L412–425](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L412-L425) `<module>`; [payroll_entry.js L444–447](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L444-L447) `<module>`

---

<a id="h-pay-run-tax-171"></a>

### H-PAY-RUN-TAX-171 · Run exchange rate

`defaulting` · trigger `client` · applies to Payroll Entry · confidence high

Use selected company currency or the default company’s currency when company is blank. For a different populated run currency fetch the rate into company currency, convert to number and expose the field with direction. Equal currencies hide the field, clear its description and set one. No currency leaves it unchanged. The request supplies neither transaction date nor buying or selling purpose. Use the result of [H-PAY-RUN-TAX-597](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-597) through [H-PAY-RUN-TAX-599](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-599), including a returned zero.

**Conditions**

- Run currency is populated. Only differing currencies require a lookup.

**Edge cases**

- No currency leaves it unchanged.

**Evidence** [payroll_entry.js L328–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L328-L359) `<module>`

---

<a id="h-pay-run-tax-172"></a>

### H-PAY-RUN-TAX-172 · Confirm accrual

`validation` · trigger `client` · applies to Payroll Entry · confidence high

Ask for confirmation before submitting slips and generating the accrual journal. Acceptance freezes the form and invokes submission. Declining unfreezes an already frozen page.

**Conditions**

- The user confirms before the call.

**Evidence** [payroll_entry.js L452–472](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L452-L472) `<module>`

---

<a id="h-pay-run-tax-173"></a>

### H-PAY-RUN-TAX-173 · Persist payment selection

`automation` · trigger `client` · applies to Payroll Entry · confidence high

Use an existing payment account immediately. Otherwise prompt for a required account using the same query and save the update before proceeding. Call the stored run with regular or withheld mode and on callback navigate to journals filtered by account row reference name.

**Conditions**

- A supplied or saved payment account is required before dispatch.

**Steps**

1. Use an existing payment account immediately.
2. Otherwise prompt for a required account using the same query and save the update before proceeding.
3. Call the stored run with regular or withheld mode and on callback navigate to journals filtered by account row reference name.

**Evidence** [payroll_entry.js L474–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L474-L515) `<module>`

---

<a id="h-pay-run-tax-174"></a>

### H-PAY-RUN-TAX-174 · Accrued earnings scope

`report` · trigger `report:Accrued Earnings Report` · applies to Accrued Earnings Report · confidence high

Join ledger rows to employee and salary component. Require an accrual component. Filter populated ledger company, employee, period and component and current employee department and branch. Yes requires flexible flag one, No accepts zero or null and other values leave flexibility unrestricted. Order by employee, component and flexibility. The server expects a filter mapping even though the entry point defaults it to null. It adds no row permission predicate or limit. Return columns even with no rows.

**Conditions**

- Only linked employees and accrual components satisfying selected filters qualify.

**Evidence** [accrued_earnings_report.py L10–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L10-L14) `execute`; [accrued_earnings_report.py L17–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L17-L75) `get_columns`; [accrued_earnings_report.py L78–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L78-L130) `get_data`

---

<a id="h-pay-run-tax-175"></a>

### H-PAY-RUN-TAX-175 · Accrued earnings balances

`calculation` · trigger `report:Accrued Earnings Report` · applies to Accrued Earnings Report · confidence high

Group by employee identifier, stored name, period, component and flexibility treating missing flexibility as zero. Retain the first yearly benefit or zero. Sum accruals and payouts separately with missing amounts zero, ignoring other transaction types. Keep negative balances. The result follows first group appearance. Company is absent from the key and the payroll period remains in the data even though there is no period column. No currency conversion or rounding occurs.

**Formula**

`unpaid_accrual` = `total_accrued` − `total_payout`.

**Evidence** [accrued_earnings_report.py L132–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L132-L165) `get_data`; [accrued_earnings_report.py L17–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L17-L75) `get_columns`; [accrued_earnings_report.py L164–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L164-L181) `get_data`

---

<a id="h-pay-run-tax-176"></a>

### H-PAY-RUN-TAX-176 · Payout shortcut

`defaulting` · trigger `client` · applies to Accrued Earnings Report · confidence high

Only a nonflexible group with positive unpaid accrual offers a shortcut. Open a new nonrecurring Additional Salary earning for the filter company, row employee, component and unpaid amount dated today. Disable overwrite and set reference type to Employee Benefit Ledger without a reference name. Other rows carry an empty action. The shortcut opens the unsaved form without submitting or inserting it.

**Conditions**

- The flexible flag is false and `unpaid_accrual` is positive.

**Evidence** [accrued_earnings_report.py L167–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L167-L181) `get_data`; [accrued_earnings_report.js L98–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.js#L98-L113) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-177"></a>

### H-PAY-RUN-TAX-177 · Accrual selectors

`defaulting` · trigger `client` · applies to Accrued Earnings Report · confidence high

Require user default company and a payroll period from that company. Scope employee choices by populated company, department and branch and departments by company. Offer only accrual components and default the Yes or No flexibility choice to blank.

**Evidence** [accrued_earnings_report.js L4–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.js#L4-L96) `<module>`

---

<a id="h-pay-run-tax-178"></a>

### H-PAY-RUN-TAX-178 · Remittance payroll population

`report` · trigger `report:Bank Remittance` · applies to Bank Remittance · confidence high

Collect all Bank account names. Select permitted runs in the requested company with positive headcount and payment account among those names. Apply strict posting date bounds when supplied. Map payment accounts to Bank Account numbers using the last returned mapping or empty text. No run status predicate is applied. Bank account discovery has no company or leaf filter. The Bank Account lookup uses payment account alone, and the run and account queries specify no sorting or pagination.

**Conditions**

- Posting date must be strictly after `from_date` and strictly before `to_date` when supplied.

**Edge cases**

- No run status predicate is applied.

**Evidence** [bank_remittance.py L61–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L61-L65) `execute`; [bank_remittance.py L93–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L93-L95) `get_bank_accounts`; [bank_remittance.py L98–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L98-L114) `get_payroll_entries`; [bank_remittance.py L160–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L160-L174) `set_company_account`

**Tests cited** `TestBankRemittance.test_report_shows_only_permitted_payroll`

---

<a id="h-pay-run-tax-179"></a>

### H-PAY-RUN-TAX-179 · Remittance lines

`report` · trigger `report:Bank Remittance` · applies to Bank Remittance · confidence high

Read permitted salary slips for selected runs and attach their mapped debit numbers. Emit only Submitted or Paid status with bank name and both account numbers. Show payroll, hidden debit number, formatted slip modification date as payment date, employee identifier with name, bank, account, optional code, company default currency and unconverted net pay. Slip selection by run has no explicit ordering, page size or document status predicate. A slip without a run receives a null debit number and fails the output gate. Both account numbers have integer column types.

**Conditions**

- Employee bank, employee account and company debit account must be truthy and status Submitted or Paid.

**Evidence** [bank_remittance.py L9–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L9-L90) `execute`; [bank_remittance.py L117–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L117-L145) `get_salary_slips`

**Tests cited** `TestBankRemittance.test_report_shows_only_permitted_payroll`

---

<a id="h-pay-run-tax-180"></a>

### H-PAY-RUN-TAX-180 · Remittance routing code

`report` · trigger `report:Bank Remittance` · applies to Bank Remittance · India-specific · confidence high

Only if Employee has the `ifsc_code` column, add a routing column and batch load employee codes by identifier. Assign through direct lookup for each slip, without a fallback for absent employee keys. The row still includes a bank code key when the column is absent. The slip list did not fetch this value, so missing attribute access gives null.

**Conditions**

- The database has the employee routing column.

**Evidence** [bank_remittance.py L47–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L47-L48) `execute`; [bank_remittance.py L67–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L67-L68) `execute`; [bank_remittance.py L148–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L148-L157) `get_emp_bank_ifsc_code`; [bank_remittance.py L77–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L77-L88) `execute`; [bank_remittance.py L117–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.py#L117-L132) `get_salary_slips`; [frappedict.py L14–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L24) `<module>`

---

<a id="h-pay-run-tax-181"></a>

### H-PAY-RUN-TAX-181 · Remittance selectors

`defaulting` · trigger `client` · applies to Bank Remittance · confidence high

Require company and default it from the user. Both date limits are optional.

**Evidence** [bank_remittance.js L5–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.js#L5-L26) `<module>`

---

<a id="h-pay-run-tax-182"></a>

### H-PAY-RUN-TAX-182 · Cost report defaults

`defaulting` · trigger `client` · applies to Employee CTC Break-up · confidence high

Require company, employee and assignment. Default company from the user and fill an empty employee from the current employee when available. Limit employees to company. On employee change clear assignment and request the latest submitted assignment by effective date, filling only if still blank. Offer submitted assignments in descending effective order. Bold marked rows and distinguish fixed from other types by color. The browser uses blue for a formatted type equal to Fixed and orange for other nonempty types. Clearing the employee also clears the assignment.

**Conditions**

- Only query assignments with an employee. Preserve any intervening assignment choice.

**Evidence** [employee_ctc_break_up.js L4–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.js#L4-L84) `<module>`

---

<a id="h-pay-run-tax-183"></a>

### H-PAY-RUN-TAX-183 · Cost report inputs

`validation` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Check for employee first, then salary structure assignment. Stop on the first missing filter before checking permissions.

**Conditions**

- Employee or assignment is missing.

**Refused when**

- Request the first missing report selection.

**Evidence** [employee_ctc_break_up.py L331–345](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L331-L345) `execute`

---

<a id="h-pay-run-tax-184"></a>

### H-PAY-RUN-TAX-184 · Cost report access

`permission` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

System Manager, HR Manager and HR User may request other employees. Other users need the employee login to equal the session user. All users still require read access to both employee and assignment.

**Conditions**

- The employee belongs to the user or an authorized role is present, and both documents are readable.

**Refused when**

- Refuse another employee’s report without a privileged role.
- Deny access without employee read permission.
- Deny access without assignment read permission.

**Evidence** [employee_ctc_break_up.py L347–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L347-L350) `execute`; [employee_ctc_break_up.py L359–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L359-L371) `validate_employee_access`

**Tests cited** `TestEmployeeCTCBreakup.test_report_needs_read_access_to_the_employee`

---

<a id="h-pay-run-tax-185"></a>

### H-PAY-RUN-TAX-185 · Require employee cost

`validation` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Read structure, currency, start, slab and cost from the assignment by employee and name without a submission filter. A falsy cost prevents preview. The query does not check the company filter. A mismatched employee and assignment can fail unpacking before cost validation.

**Conditions**

- The selected assignment must have a truthy cost.

**Refused when**

- Missing or zero cost stops reporting with employee and assignment link.

**Evidence** [employee_ctc_break_up.py L14–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L14-L25) `SalaryBreakupReport.__init__`; [employee_ctc_break_up.py L52–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L52-L64) `SalaryBreakupReport.validate_ctc`; [employee_ctc_break_up.py L331–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L331-L352) `execute`

**Tests cited** `TestEmployeeCTCBreakup.test_ctc_validation`

---

<a id="h-pay-run-tax-186"></a>

### H-PAY-RUN-TAX-186 · Cost preview context

`report` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Preview the selected structure for the employee using an explicit posting date only in tests. Mapping skips children and bypasses mapper permissions but still requires Employee read permission. Obtain net, gross and frequency from the processed preview. Annual multipliers are 12 monthly, 24 fortnightly, 6 bimonthly, 52 weekly and 365 daily, without a fallback. Before processing, map structure total earnings to slip gross, structure name to the salary structure link and source currency to slip currency. Set the employee and apply a supplied truthy posting date. Request a cached mapping and process in preview mode without a correction override. An unknown frequency leaves no multiplier for annualization. With frequency but no end date, processing writes both dates using start or posting date without company. If cached employee banking details exist, copy salary mode, bank and account number to the slip before calculating working days and net pay.

**Conditions**

- The assignment passed cost validation.

**Refused when**

- Preview refuses an unreadable employee.

**Evidence** [employee_ctc_break_up.py L26–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L26-L50) `SalaryBreakupReport.__init__`; [salary_structure.py L371–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L414) `_make_salary_slip`; [employee_ctc_break_up.py L134–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L134-L142) `SalaryBreakupReport.calculate_yearly_amounts_and_percent_of_ctc`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2378–2385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2378-L2385) `SalarySlip.pull_emp_details`

**Tests cited** `TestEmployeeCTCBreakup.test_ctc_summary_cards`, `TestEmployeeCTCBreakup.test_income_tax_net_pay_calculation_at_the_start_of_payroll_period`, `TestEmployeeCTCBreakup.test_income_tax_net_pay_calculation_at_the_end_of_payroll_period`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-187"></a>

### H-PAY-RUN-TAX-187 · Cost detail amounts

`report` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Use each preview earning and deduction’s actual amount, abbreviation, child group and taxable salary variability flag. Enrich with formula and formula flag from the first structure detail matching the component name. Leave unmatched details without that enrichment. Process earnings before deductions. The structure detail lookup uses parent alone, with no child group, parent type or explicit ordering.

**Evidence** [employee_ctc_break_up.py L85–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L85-L112) `SalaryBreakupReport.set_salary_component_details`

**Tests cited** `TestEmployeeCTCBreakup.test_report`

---

<a id="h-pay-run-tax-188"></a>

### H-PAY-RUN-TAX-188 · Cost contribution inclusion

`report` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Use evaluated components from the preview or, only when absent, evaluate the cached assignment. Include employer contributions with a met condition and no statistical flag. Use numeric default amount per cycle with abbreviation and formula metadata. The fallback evaluates earnings, deductions and contributions in one context. Gross available to later formulas excludes statistical and total-excluded earnings. A final regional hook can change the result. No fallback runs for a present but empty evaluation map.

**Conditions**

- Condition is met and component is nonstatistical.

**Evidence** [employee_ctc_break_up.py L114–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L114-L132) `SalaryBreakupReport.set_employer_contribution_details`; [salary_structure_assignment.py L278–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L278-L297) `SalaryStructureAssignment.get_evaluated_components`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`; [salary_structure_assignment.py L385–392](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L385-L392) `SalaryStructureAssignment.apply_regional_ctc_components`

**Tests cited** `TestEmployeeCTCBreakup.test_employer_contributions_section`

---

<a id="h-pay-run-tax-189"></a>

### H-PAY-RUN-TAX-189 · Annual component share

`calculation` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Multiply cycle amount by the frequency multiplier. Round annual display to two places and calculate percentage from the unrounded product, rounding the percentage separately to two places. Use the precision conversion in [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) for both outputs. The cycle amount defaults to zero only if its key is absent.

**Formula**

Annual = `per_cycle` × `cycle_multiplier`. Share = annual × 100 / cost to company.

**Evidence** [employee_ctc_break_up.py L134–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L134-L142) `SalaryBreakupReport.calculate_yearly_amounts_and_percent_of_ctc`; [employee_ctc_break_up.py L226–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L226-L227) `SalaryBreakupReport.calculate_percent_of_ctc`

**Tests cited** `TestEmployeeCTCBreakup.test_income_tax_net_pay_calculation_at_the_start_of_payroll_period`, `TestEmployeeCTCBreakup.test_income_tax_net_pay_calculation_at_the_end_of_payroll_period`, `TestEmployeeCTCBreakup.test_report`, `TestEmployeeCTCBreakup.test_employer_contributions_section`

---

<a id="h-pay-run-tax-190"></a>

### H-PAY-RUN-TAX-190 · Organize cost breakdown

`report` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Display components indented under earnings, nontax deductions, variable tax components and employer contributions in that order, followed by net and gross. For ordinary earnings, nontax deductions and contributions append the abbreviation, mark fixed or formula and display cycle amount or expression respectively, substituting a dash for falsy values. Include cycle currency amount, annual, percentage and hidden assignment currency. A variable earning belongs to both earnings and tax because the groups are selected independently. The same record carries its formatted component name into both sections. The hidden currency link supplies assignment currency and both amount columns refer to that key.

**Conditions**

- Tax grouping uses the variable taxable salary flag. Only nonvariable deductions enter ordinary deductions.

**Evidence** [employee_ctc_break_up.py L66–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L66-L83) `SalaryBreakupReport.get_data`; [employee_ctc_break_up.py L144–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L144-L160) `SalaryBreakupReport.separate_salary_components_by_type`; [employee_ctc_break_up.py L162–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L162-L172) `SalaryBreakupReport.set_abbr_type_and_formula`; [employee_ctc_break_up.py L232–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L232-L234) `SalaryBreakupReport.indent_salary_components`; [employee_ctc_break_up.py L239–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L239-L297) `SalaryBreakupReport.get_columns`

**Tests cited** `TestEmployeeCTCBreakup.test_report`, `TestEmployeeCTCBreakup.test_employer_contributions_section`

---

<a id="h-pay-run-tax-191"></a>

### H-PAY-RUN-TAX-191 · Section totals

`calculation` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Prepend a bold heading to each of the four sections even if empty. Independently sum cycle and displayed annual amounts starting at zero. Compute percentage from summed annual amounts and leave type and formula blank.

**Formula**

Section share = sum of annual amounts × 100 / cost, rounded to 2 places.

**Evidence** [employee_ctc_break_up.py L174–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L174-L200) `SalaryBreakupReport.set_totals_row_for_component_types`; [employee_ctc_break_up.py L175–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L175-L179) `SalaryBreakupReport.set_totals_row_for_component_types.calculate_total`; [employee_ctc_break_up.py L181–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L181-L197) `SalaryBreakupReport.set_totals_row_for_component_types.set_totals_row`; [employee_ctc_break_up.py L226–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L226-L227) `SalaryBreakupReport.calculate_percent_of_ctc`

**Tests cited** `TestEmployeeCTCBreakup.test_report`, `TestEmployeeCTCBreakup.test_employer_contributions_section`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-192"></a>

### H-PAY-RUN-TAX-192 · Net and gross cost rows

`calculation` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Append net before gross from preview pay directly. Annualize each by the frequency multiplier without separate annual rounding and compute each cost share to two places.

**Formula**

Annual pay = cycle pay × `cycle_multiplier`. Share = annual pay × 100 / cost.

**Evidence** [employee_ctc_break_up.py L202–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L202-L224) `SalaryBreakupReport.set_net_and_gross_earning_rows`; [employee_ctc_break_up.py L226–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L226-L227) `SalaryBreakupReport.calculate_percent_of_ctc`

**Tests cited** `TestEmployeeCTCBreakup.test_report`

---

<a id="h-pay-run-tax-193"></a>

### H-PAY-RUN-TAX-193 · Employee profile summary

`report` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Return the rendered profile alongside columns and data. Escape employee name, optional designation, image source or initials, structure and optional slab. Show long assignment date and format annual cost, cycle cost and preview cycle gross and net in assignment currency to two places. The return places columns first, rows second and profile third, followed by two null values.

**Formula**

Cycle cost = annual cost / `cycle_multiplier` rounded to 2 places.

**Evidence** [employee_ctc_break_up.py L299–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L299-L321) `SalaryBreakupReport.get_message`; [employee_ctc_break_up.py L229–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L229-L230) `SalaryBreakupReport.get_per_cycle_ctc`; [employee_ctc_break_up.py L236–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L236-L237) `SalaryBreakupReport.format_currency`; [employee_ctc_break_up.py L351–356](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L351-L356) `execute`; [employee_profile_card.html L90–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_profile_card.html#L90-L111) `<module>`

**Tests cited** `TestEmployeeCTCBreakup.test_ctc_summary_cards`, `TestEmployeeCTCBreakup.test_profile_card_shows_employee_details_as_text`

---

<a id="h-pay-run-tax-194"></a>

### H-PAY-RUN-TAX-194 · Tax projection selectors

`defaulting` · trigger `client` · applies to Income Tax Computation · confidence high

Require user default company and payroll period. Company changes clear employee and refresh. Limit employees by company, offer department and optional declarations and default status to Active with blank, Inactive, Suspended and Left alternatives.

**Evidence** [income_tax_computation.js L5–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.js#L5-L65) `<module>`

---

<a id="h-pay-run-tax-195"></a>

### H-PAY-RUN-TAX-195 · Projection pipeline

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Read period dates when selected and start columns with employee identifier and name, department, designation, joining date, slab and gross. Build employee details and previews before gross, other income, component relief, categories, housing and standard relief. Then compute taxable basis, tax, deductions and balance. Return employee map values with columns, defaulting added columns to currency and normalized label keys. Without filters use an empty mapping and leave period bounds null unless a period was supplied. Additional columns translate labels, default to 140px and retain supplied options. Normalize implicit keys by lowercasing and replacing spaces and hyphens with underscores.

**Steps**

1. Read period dates when selected and start columns with employee identifier and name, department, designation, joining date, slab and gross.
2. Build employee details and previews before gross, other income, component relief, categories, housing and standard relief.
3. Then compute taxable basis, tax, deductions and balance.
4. Return employee map values with columns, defaulting added columns to currency and normalized label keys.

**Evidence** [income_tax_computation.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L13-L14) `execute`; [income_tax_computation.py L18–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L18-L28) `IncomeTaxComputationReport.__init__`; [income_tax_computation.py L30–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L30-L33) `IncomeTaxComputationReport.run`; [income_tax_computation.py L35–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L35-L49) `IncomeTaxComputationReport.get_data`; [income_tax_computation.py L599–607](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L599-L607) `IncomeTaxComputationReport.add_column`; [income_tax_computation.py L609–652](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L609-L652) `IncomeTaxComputationReport.get_fixed_columns`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`

**Tests cited** `TestIncomeTaxComputation.test_report`, `TestIncomeTaxComputation.test_get_report_for_all_employees`

---

<a id="h-pay-run-tax-196"></a>

### H-PAY-RUN-TAX-196 · Tax projection population

`validation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Select employees by company. An explicit employee replaces all other filters, otherwise department takes priority over status within company. Require a qualifying assignment and skip joining after period end or relief before period start. Both boundaries admit employment. The employee query requests no explicit order or limit and uses the unrestricted list method. Merge assignment data and retain the first accepted row per identifier. Missing joining dates are evaluated as today.

**Conditions**

- A qualifying assignment exists and employment overlaps the period.

**Refused when**

- If nobody remains, report no matching employees with a qualifying structure.

**Evidence** [income_tax_computation.py L51–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L51-L78) `IncomeTaxComputationReport.get_employee_details`; [income_tax_computation.py L80–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L80-L89) `IncomeTaxComputationReport.get_employee_filters`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestIncomeTaxComputation.test_employee_joined_after_payroll_period_is_excluded`, `TestIncomeTaxComputation.test_employee_relieved_before_payroll_period_is_excluded`, `TestIncomeTaxComputation.test_get_report_for_all_employees`

---

<a id="h-pay-run-tax-197"></a>

### H-PAY-RUN-TAX-197 · Tax assignment and opening amounts

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Scan submitted assignments for candidates in descending effective order requiring structure and slab. Keep the first per employee with an existing enabled slab, including future assignments. Copy structure, slab and exemption switch and initialize exemption to zero. Use numeric prior taxable earnings and tax deducted only if assignment start is on or after period opening, otherwise zero. No assignment company or slab submission condition is added here. Skip a disabled slab and continue looking at older assignments until one qualifies.

**Conditions**

- A submitted assignment has both links and a nondisabled slab. Opening amounts require start at or after period start without an upper bound.

**Evidence** [income_tax_computation.py L91–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L91-L138) `IncomeTaxComputationReport.get_ss_assignments`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-198"></a>

### H-PAY-RUN-TAX-198 · Projection starting point

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Use the latest submitted slip by start date within the inclusive period. If it ends on period close skip projection. Otherwise start the next day and reuse frequency and structure. With no slip start at period opening using Monthly and the selected assignment structure. The last-slip lookup has no company filter, end-date restriction or secondary ordering. Take one result.

**Conditions**

- Projection is unnecessary when last slip ends exactly at period close.

**Evidence** [income_tax_computation.py L140–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L140-L157) `IncomeTaxComputationReport.get_future_salary_slips`; [income_tax_computation.py L179–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L179-L192) `IncomeTaxComputationReport.get_last_salary_slip`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `Database.get_value`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-199"></a>

### H-PAY-RUN-TAX-199 · Simulate future pay

`automation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

While the proposed start is strictly before period close and strictly before relief if present, derive end by payroll frequency without clipping it. Preview a new slip with employee, dates, structure, frequency and filter company and retain its data. Advance to the day after the derived end. A processing exception silently stops this employee’s projection. Request the cycle end without company under [H-PAY-RUN-TAX-156](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-156). Date lookup and new document construction occur outside the handler. Errors while processing or storing a preview break the loop without removing earlier projections.

**Conditions**

- Start precedes both applicable limits.

**Steps**

1. While the proposed start is strictly before period close and strictly before relief if present, derive end by payroll frequency without clipping it.
2. Preview a new slip with employee, dates, structure, frequency and filter company and retain its data.
3. Advance to the day after the derived end.
4. A processing exception silently stops this employee’s projection.

**Edge cases**

- A last single day starting on the boundary is omitted.

**Evidence** [income_tax_computation.py L159–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L159-L177) `IncomeTaxComputationReport.get_future_salary_slips`

**Tests cited** `TestIncomeTaxComputation.test_report`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-200"></a>

### H-PAY-RUN-TAX-200 · Project gross pay

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Group submitted slips fully inside the period by employee and sum company currency gross pay. Add numeric opening earnings and all preview base gross amounts. Missing actual or future earnings contribute zero. No separate company filter is imposed on actual slips. Preserve an existing gross earnings key rather than replacing it.

**Conditions**

- Actual slips must be submitted and contained in the period.

**Edge cases**

- Missing actual or future earnings contribute zero.

**Formula**

Gross = `taxable_earnings_till_date` + actual and preview sums of `base_gross_pay`.

**Evidence** [income_tax_computation.py L194–216](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L194-L216) `IncomeTaxComputationReport.get_gross_earnings`; [income_tax_computation.py L218–223](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L218-L223) `IncomeTaxComputationReport.get_future_earnings`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-201"></a>

### H-PAY-RUN-TAX-201 · Other income column

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Sum submitted Employee Other Income amounts separately per employee for the requested company and payroll period. Default a missing sum to zero. Create the other income column before iterating and retain an existing employee value if present.

**Conditions**

- Employee, company, period and submitted status must match.

**Formula**

Other income = sum of qualifying amounts.

**Evidence** [income_tax_computation.py L428–446](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L428-L446) `IncomeTaxComputationReport.get_income_from_other_sources`

---

<a id="h-pay-run-tax-202"></a>

### H-PAY-RUN-TAX-202 · Actual component exemptions

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Create columns for enabled nontaxable earnings and enabled tax exempt deductions. With none skip component relief entirely. Otherwise aggregate included detail amounts on submitted contained slips by employee and matching component, without filtering child field. Retain the first sum per normalized component key. Only employees allowing exemptions receive these and preview additions. Add earning columns before deduction columns. The actual detail join tests only the parent identifier and does not filter by company or parent type. There is no tie breaker for normalized key collisions.

**Conditions**

- `do_not_include_in_total` is zero and the slab enables exemptions.

**Evidence** [income_tax_computation.py L225–263](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L225-L263) `IncomeTaxComputationReport.get_tax_exempted_earnings_and_deductions`; [income_tax_computation.py L279–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L279-L302) `IncomeTaxComputationReport.get_tax_exempted_components`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-203"></a>

### H-PAY-RUN-TAX-203 · Preview component exemptions

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

For each eligible employee, add each preview earning lacking tax applicability and each deduction marked exempt to the corresponding normalized component key. Merge keys into the employee and reset total exemption to their sum. The preview loop has no total exclusion predicate. No component master membership check is repeated on preview rows. Convert each qualifying preview amount to a number with missing values contributing zero.

**Conditions**

- The slab allows exemption and the component stage was reached.

**Formula**

Component relief = sum of combined actual and future exemption buckets.

**Evidence** [income_tax_computation.py L253–263](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L253-L263) `IncomeTaxComputationReport.get_tax_exempted_earnings_and_deductions`; [income_tax_computation.py L265–277](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L265-L277) `IncomeTaxComputationReport.add_exemptions_from_future_salary_slips`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestIncomeTaxComputation.test_report`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-204"></a>

### H-PAY-RUN-TAX-204 · Category proof precedence

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Add active category columns. Group submitted proof detail amounts by employee and category in the period. Optionally repeat for declarations, skipping all declarations for employees with any accepted proof group. For exemption enabled employees cap each sum at a truthy active category maximum only. Preserve existing display keys but add each accepted value to total relief even for inactive categories without limits. The grouped query has no company filter and does not apply subcategory limits. A zero proof group also blocks declarations for that employee.

**Conditions**

- The slab allows exemptions. Declaration fallback requires `consider_tax_exemption_declaration` and no proof group for that employee.

**Steps**

1. Add active category columns.
2. Group submitted proof detail amounts by employee and category in the period.
3. Optionally repeat for declarations, skipping all declarations for employees with any accepted proof group.
4. For exemption enabled employees cap each sum at a truthy active category maximum only.
5. Preserve existing display keys but add each accepted value to total relief even for inactive categories without limits.

**Formula**

Category contribution = lesser of numeric sum and a truthy maximum, otherwise numeric sum.

**Evidence** [income_tax_computation.py L304–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L304-L313) `IncomeTaxComputationReport.get_employee_tax_exemptions`; [income_tax_computation.py L315–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L315-L357) `IncomeTaxComputationReport.get_tax_exemptions`; [income_tax_computation.py L359–367](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L359-L367) `IncomeTaxComputationReport.get_max_exemptions_based_on_category`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-205"></a>

### H-PAY-RUN-TAX-205 · Projected housing relief

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · India-specific · confidence high

Only when declaration metadata includes `monthly_house_rent`, add a housing column and start a fresh proof tracking list. For exemption enabled employees use the first submitted proof’s eligible total for the period, otherwise the first submitted declaration’s annual amount if requested. Add it once, even when zero prevents fallback. There is no company predicate or explicit ordering. Preserve an existing display key but still add the selected raw amount, without numeric conversion or a null fallback.

**Conditions**

- Housing metadata and slab permission are required. Declaration fallback requires `consider_tax_exemption_declaration` and no accepted proof.

**Edge cases**

- Only when declaration metadata includes `monthly_house_rent`, add a housing column and start a fresh proof tracking list.

**Evidence** [income_tax_computation.py L369–378](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L369-L378) `IncomeTaxComputationReport.get_hra`; [income_tax_computation.py L380–405](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L380-L405) `IncomeTaxComputationReport.get_eligible_hra`

---

<a id="h-pay-run-tax-206"></a>

### H-PAY-RUN-TAX-206 · Standard relief

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Map submitted enabled slabs of the filter company to their standard exemption. Add the matching amount or zero to each employee’s total even when individual exemptions are disabled. Append standard and total exemption columns. The zero fallback applies when the slab key is absent. A present null value is added directly and can fail.

**Conditions**

- Only enabled submitted company slabs supply standard amounts.

**Formula**

Total exemption = accumulated relief + `standard_tax_exemption`.

**Evidence** [income_tax_computation.py L407–426](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L407-L426) `IncomeTaxComputationReport.get_standard_tax_exemption`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-207"></a>

### H-PAY-RUN-TAX-207 · Reconstruct taxable basis

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

When the last submitted slip ends exactly at period close use its annual tax fields. Otherwise take the first future preview, leaving zero if absent. For a truthy annual taxable amount restore the slip declaration, standard exemption and pre-tax deductions before subtracting report exemptions. A falsy basis stays zero without adjustment. Other income is not separately added here. Convert each restored slip field and the basis numerically before arithmetic. Write the result even if negative, without rounding or a floor. The closing test uses the last submitted slip by start within the period.

**Conditions**

- A closing slip or first preview exists and its annual taxable amount is truthy.

**Steps**

1. When the last submitted slip ends exactly at period close use its annual tax fields.
2. Otherwise take the first future preview, leaving zero if absent.
3. For a truthy annual taxable amount restore the slip declaration, standard exemption and pre-tax deductions before subtracting report exemptions.
4. A falsy basis stays zero without adjustment.
5. Other income is not separately added here.

**Edge cases**

- Otherwise take the first future preview, leaving zero if absent.

**Formula**

Taxable = `annual_taxable_amount` + `tax_exemption_declaration` + `standard_tax_exemption_amount` + `deductions_before_tax_calculation` − report exemptions.

**Evidence** [income_tax_computation.py L448–494](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L448-L494) `IncomeTaxComputationReport.get_total_taxable_amount`; [income_tax_computation.py L179–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L179-L192) `IncomeTaxComputationReport.get_last_salary_slip`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-208"></a>

### H-PAY-RUN-TAX-208 · Slab evaluation context

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Use the cached last slip when present. Otherwise process a new slip starting at the later of period opening and joining date with the employee’s selected structure, that structure’s frequency and the derived end. Return the slip’s allowed globals and evaluation locals. Take the first submitted slip by descending start within the inclusive period, irrespective of end date or company. For new slips derive the end without company and process outside preview mode. Use actual amounts as locals, discarding the separate full-cycle context.

**Conditions**

- Only missing prior slips cause new context construction.

**Evidence** [income_tax_computation.py L530–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L530-L550) `IncomeTaxComputationReport.get_data_for_eval`; [income_tax_computation.py L179–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L179-L192) `IncomeTaxComputationReport.get_last_salary_slip`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L1381–1404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1381-L1404) `SalarySlip.get_data_for_eval`

---

<a id="h-pay-run-tax-209"></a>

### H-PAY-RUN-TAX-209 · Applicable tax columns

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Append translated currency columns for slab tax, charges and total tax in order. Read one enabled variable component’s whole-unit rounding flag once, without filtering by company or component type. For a truthy slab identifier load that slab through cache and evaluate the report taxable amount with the latest submitted period slip or a newly processed slip as in [H-PAY-RUN-TAX-208](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-208). A falsy identifier gives zero tax and charges. If enabled, round inclusive tax and charges independently to whole units under [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) before subtraction. Overwrite `income_tax_slab_based` with their difference, `other_taxes_and_charges` with charges and `applicable_tax` with inclusive tax.

**Conditions**

- A truthy identifier requires successful document loading and evaluation. Only a truthy flag enables rounding.

**Settings**

- Salary Component `round_to_the_nearest_integer` controls both rounded amounts.

**Refused when**

- A missing named slab raises a missing document error. Context and tax errors propagate.

**Formula**

Slab tax = inclusive applicable tax − supplementary charges.

**Evidence** [income_tax_computation.py L496–528](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L496-L528) `IncomeTaxComputationReport.get_applicable_tax`; [income_tax_computation.py L179–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L179-L192) `IncomeTaxComputationReport.get_last_salary_slip`; [income_tax_computation.py L530–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L530-L550) `IncomeTaxComputationReport.get_data_for_eval`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L1381–1404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1381-L1404) `SalarySlip.get_data_for_eval`; [document.py L4110–4116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4110-L4116) `get_cached_doc`; [document.py L547–551](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L547-L551) `Document.load_from_db`; [income_tax_computation.py L599–607](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L599-L607) `IncomeTaxComputationReport.add_column`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `Database.get_value`

**Tests cited** `TestIncomeTaxComputation.test_report`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-210"></a>

### H-PAY-RUN-TAX-210 · Deducted tax column

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Select enabled deduction components marked income tax or variable with taxable salary. If none exist omit the deducted column. Otherwise sum matching deduction amounts on submitted contained slips per employee. Add opening deducted tax only for employees with a grouped result. When no components qualify the helper returns an empty list. The grouped query imposes no company or total-exclusion predicate and uses raw detail amounts. An existing deducted tax key is preserved.

**Conditions**

- A qualifying component exists and submitted deductions match within the period.

**Edge cases**

- Otherwise sum matching deduction amounts on submitted contained slips per employee.

**Formula**

Deducted tax = `tax_deducted_till_date` + sum of matching deductions.

**Evidence** [income_tax_computation.py L552–588](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L552-L588) `IncomeTaxComputationReport.get_total_deducted_tax`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-211"></a>

### H-PAY-RUN-TAX-211 · Outstanding annual tax

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Subtract numeric deducted tax from applicable tax for every employee. Missing deductions count as zero and excess deductions never produce a negative payable.

**Conditions**

- A negative result is replaced by zero.

**Edge cases**

- Missing deductions count as zero and excess deductions never produce a negative payable.

**Formula**

`payable_tax` = max(0, `applicable_tax` − `total_tax_deducted`).

**Evidence** [income_tax_computation.py L590–597](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L590-L597) `IncomeTaxComputationReport.get_payable_tax`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-212"></a>

### H-PAY-RUN-TAX-212 · Shared monthly report controls

`defaulting` · trigger `client` · applies to Income Tax Deductions, Salary Payments Based On Payment Mode, Salary Payments via ECS · confidence high

Income Tax Deductions, payments by mode and ECS require company, month and year. Default company from user and month from today using January as one. Offer distinct slip end years descending regardless of status or company, falling back to the current year and selecting the first. Department and branch are optional. ECS appends blank, Bank, Cash or Cheque type to the shared controls. The mode report emphasizes the second column on rows containing Total in the branch label.

**Porting notes**

- The shallow extension shares a filter array so appending a selector can affect other reports.

**Evidence** [income_tax_deductions.js L5–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.js#L5-L8) `<module>`; [salary_payments_based_on_payment_mode.js L5–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.js#L5-L17) `<module>`; [salary_payments_via_ecs.js L5–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.js#L5-L15) `<module>`; [salary_slip_deductions_report_filters.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L1-L65) `<module>`; [utils.py L348–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L348-L360) `get_years`

---

<a id="h-pay-run-tax-213"></a>

### H-PAY-RUN-TAX-213 · Income tax deduction lines

`report` · trigger `report:Income Tax Deductions` · applies to Income Tax Deductions · confidence high

Select all income tax flagged components without an enabled filter. For permitted submitted slips join matching Salary Slip deduction children. Apply populated company, department and branch and match month and year to slip start. Return employee, name, component, raw detail amount, slip gross and posting date per detail. No components gives no rows. The component list has no component type condition. The detail query tests both parent type and deductions field, with no total-exclusion check, ordering or pagination. Compare month and year directly without explicit integer conversion.

**Conditions**

- Only permitted submitted salary slips and flagged deduction details qualify.

**Evidence** [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [income_tax_deductions.py L22–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L22-L63) `get_columns`; [income_tax_deductions.py L81–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L81-L89) `get_data`; [income_tax_deductions.py L99–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L99-L145) `get_income_tax_deductions`

**Tests cited** `TestIncomeTaxDeductions.test_report`, `TestIncomeTaxDeductions.test_report_shows_only_permitted_salary_slips`

---

<a id="h-pay-run-tax-214"></a>

### H-PAY-RUN-TAX-214 · Tax identifier column

`report` · trigger `report:Income Tax Deductions` · applies to Income Tax Deductions · India-specific · confidence high

When the selected company region is India add a PAN column and, if deductions exist, batch fetch employee numbers. Attach the matching number by employee to each deduction row. Other regions skip enrichment. Resolve the selected company country, falling back to the company flag when no company is supplied and then to the country flag or system country without a company. Missing employee numbers become null.

**Conditions**

- Company region is India. Fetch requires deductions.

**Evidence** [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [income_tax_deductions.py L39–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L39-L42) `get_columns`; [income_tax_deductions.py L70–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L70-L96) `get_data`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`

---

<a id="h-pay-run-tax-215"></a>

### H-PAY-RUN-TAX-215 · Payment mode columns

`report` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Payments Based On Payment Mode · confidence high

Use distinct modes from all submitted slips before company, date or permission filtering. With none return empty columns and data. Otherwise show branch, one currency column per mode and total, plus chart and summary. Do not discard blank modes or impose sorting. Use mode values directly as keys. The branch link has width 200, mode columns 160 and total 140. With modes return columns, data, a null message, chart and summary.

**Conditions**

- A mode list is required for the report.

**Evidence** [salary_payments_based_on_payment_mode.py L14–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L24) `execute`; [salary_payments_based_on_payment_mode.py L27–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L27-L43) `get_columns`; [salary_payments_based_on_payment_mode.py L46–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L46-L55) `get_payment_modes`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-216"></a>

### H-PAY-RUN-TAX-216 · Net payroll by branch and mode

`calculation` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Payments Based On Payment Mode · confidence high

Limit submitted slips to permitted names. Apply populated department, branch, company and payment mode plus integer month and year of start. Group by branch and mode and sum raw gross and net. Retain each net bucket and sum all gross buckets. Use distinct branches from the same restricted population.

**Conditions**

- All populated filter predicates and slip permissions apply.

**Formula**

Cell = sum of net pay per branch and mode. Gross = sum of group gross amounts.

**Evidence** [salary_payments_based_on_payment_mode.py L72–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L72-L106) `get_data`; [salary_payments_based_on_payment_mode.py L58–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L58-L69) `prepare_data`; [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`

---

<a id="h-pay-run-tax-217"></a>

### H-PAY-RUN-TAX-217 · Mode totals and chart

`calculation` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Payments Based On Payment Mode · confidence high

Sum raw slip gross and net by branch and payment mode without exchange conversion. Populate only truthy net cells, including negatives, and sum them for each branch. Sum present cells by mode and then sum mode totals for net. With branch rows append totals, a spacer and gross, gross less net and net lines under the first mode. Label green gross, red deduction and blue net cards with company currency even for foreign slip values. Build a bar per mode from the totals map with each mode in a single-item label list, including zero bars when modes exist but no branches qualify.

**Conditions**

- At least one mode exists. Branch rows are required for summary lines and cards. A nonempty totals map enables the chart.

**Formula**

Net = sum of mode totals. Deductions = gross − net.

**Evidence** [salary_payments_based_on_payment_mode.py L108–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L108-L136) `get_data`; [salary_payments_based_on_payment_mode.py L139–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L139-L148) `get_total_based_on_mode_of_payment`; [salary_payments_based_on_payment_mode.py L151–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L151-L174) `get_report_summary`; [salary_payments_based_on_payment_mode.py L177–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L177-L188) `get_chart`; [salary_payments_based_on_payment_mode.py L14–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L24) `execute`; [salary_payments_based_on_payment_mode.py L58–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L58-L69) `prepare_data`; [salary_payments_based_on_payment_mode.py L72–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L72-L106) `get_data`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-218"></a>

### H-PAY-RUN-TAX-218 · ECS pay destination

`report` · trigger `report:Salary Payments via ECS` · applies to Salary Payments via ECS · confidence high

Read employee banking and branch data via the permitted employee list. Fetch submitted slips by optional company, department, branch and integer month and year of start. Output current employee branch, slip employee name and identifier and gross and net unchanged. For Bank mode show employee bank and account, otherwise display salary mode as account. A supplied type must equal current salary mode. Use the first employee row per identifier. The slip query applies no permission subquery, explicit ordering or limit. Employee lookup precedes the type filter, so an invisible employee can fail even for a mode that would be excluded. The amount columns reference a currency key omitted from the output rows.

**Conditions**

- Submitted slip matches filters and optional employee salary mode.

**Edge cases**

- A missing employee map entry is dereferenced without a guard.

**Evidence** [salary_payments_via_ecs.py L13–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L13-L17) `execute`; [salary_payments_via_ecs.py L20–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L20-L59) `get_columns`; [salary_payments_via_ecs.py L69–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L69-L84) `get_conditions`; [salary_payments_via_ecs.py L87–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L87-L149) `get_data`

---

<a id="h-pay-run-tax-219"></a>

### H-PAY-RUN-TAX-219 · Indian electronic transfer identifiers

`report` · trigger `report:Salary Payments via ECS` · applies to Salary Payments via ECS · India-specific · confidence high

When region resolves to India without a company argument, expose IFSC and MICR columns and load employee codes with empty values normalized to null. Only Bank salary mode populates those output fields. Without a company argument use the company flag and its cached country if available. Otherwise use the country flag or system country. The selected report company is not passed to this test.

**Conditions**

- Region is India and employee salary mode is Bank.

**Evidence** [salary_payments_via_ecs.py L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L60-L66) `get_columns`; [salary_payments_via_ecs.py L91–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L91-L109) `get_data`; [salary_payments_via_ecs.py L133–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L133-L140) `get_data`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`

---

<a id="h-pay-run-tax-220"></a>

### H-PAY-RUN-TAX-220 · Register selectors

`defaulting` · trigger `client` · applies to Salary Register · confidence high

Require dates from one month before today through today and company defaulted from the user. Default currency from the default company, status to Submitted and contributions off. Offer Draft and Cancelled too. Filter employee and department by company, clear employee and refresh after company change and offer branch and designation.

**Evidence** [salary_register.js L4–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.js#L4-L100) `<module>`

---

<a id="h-pay-run-tax-221"></a>

### H-PAY-RUN-TAX-221 · Register slip scope

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Select full Salary Slip dictionaries directly without adding a permission subquery, order or pagination. For a truthy status map Draft, Submitted and Cancelled to zero, one and two respectively. Numeric zero skips filtering. Apply populated company, employee, department, designation and branch equalities and inclusive start lower and end upper bounds. Restrict currency only for a truthy selection different from company currency. The helper returns a single list or an empty list, and only the report entry point returns empty columns and rows on a miss.

**Conditions**

- Apply each filter only when truthy. Currency filtering also requires a different company currency.

**Refused when**

- An unrecognized truthy status, including a case mismatch, raises a mapping key error.

**Evidence** [salary_register.py L17–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L17-L33) `execute`; [salary_register.py L353–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L353-L387) `get_salary_slips`

**Tests cited** `TestSalaryRegister.test_employer_contributions_hidden_by_default`, `TestSalaryRegister.test_employer_contributions_shown_with_filter`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-222"></a>

### H-PAY-RUN-TAX-222 · Discover register components

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Discover distinct child field and component pairs with nonzero amounts across selected slips. Process earnings then deductions, retaining each pay component name only in its first group. When requested process employer contributions independently so the same name may also appear there. Sort names within groups.

**Conditions**

- Only nonzero details create columns. Contributions require `show_employer_contributions`.

**Evidence** [salary_register.py L104–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L104-L108) `get_active_parentfields`; [salary_register.py L130–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L130-L146) `get_components_by_parentfield`; [salary_register.py L344–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L344-L350) `get_salary_components`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

**Tests cited** `TestSalaryRegister.test_employer_contributions_hidden_by_default`, `TestSalaryRegister.test_employer_contributions_shown_with_filter`, `TestSalaryRegister.test_component_shared_across_parentfields`

---

<a id="h-pay-run-tax-223"></a>

### H-PAY-RUN-TAX-223 · Register column identifiers

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Normalize each component by lowercasing and replacing spaces and hyphens with underscores. Prefix employer contributions with `employer_contribution_` and on reuse append an underscore and current count of used identifiers once. Map by child field and original component. Fixed column names are not reserved.

**Conditions**

- A previously used generated key receives the count suffix.

**Evidence** [salary_register.py L111–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L111-L127) `get_component_fieldnames`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`

**Tests cited** `TestSalaryRegister.test_component_shared_across_parentfields`, `TestSalaryRegister.test_scrubbed_names_do_not_clash_across_parentfields`

---

<a id="h-pay-run-tax-224"></a>

### H-PAY-RUN-TAX-224 · Register column sequence

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Show slip, employee identifier and name, joining date, branch, department, designation, company, interval, unpaid leave, absence and payment days. Follow with earnings, gross, deductions, loan repayment only with lending installed, total deduction and net. Append contribution components and their total only when discovered and finish with hidden currency. Use Currency fields of width 120 bound to the row currency for all component and pay amounts. The currency column itself is hidden text. The first two fields link to Salary Slip and Employee.

**Conditions**

- Lending adds the loan column. Discovered contributions add their total.

**Evidence** [salary_register.py L160–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L160-L246) `get_columns`; [salary_register.py L248–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L248-L341) `get_columns`

**Tests cited** `TestSalaryRegister.test_employer_contributions_hidden_by_default`, `TestSalaryRegister.test_employer_contributions_shown_with_filter`

---

<a id="h-pay-run-tax-225"></a>

### H-PAY-RUN-TAX-225 · Register column sizing

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

For nonnull branch, department, designation and unpaid leave values set zero based column positions 3, 4, 5 and 9 respectively to width 120. Those positions correspond to joining date, branch, department and end date. Column changes persist across rows.

**Conditions**

- Only nonnull triggering fields change widths.

**Evidence** [salary_register.py L149–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L149-L157) `update_column_width`; [salary_register.py L160–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L160-L246) `get_columns`

---

<a id="h-pay-run-tax-226"></a>

### H-PAY-RUN-TAX-226 · Register component values

`calculation` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Load all employee joining dates and write the matching value under `data_of_joining`. Per active child field sum matching slip details by slip and component. Convert each by its exchange rate or one when requested currency equals company currency. Otherwise retain raw amounts. Populate mapped keys and, when enabled columns exist, sum that slip’s contribution map separately. The amount query includes zero rows and does not check parent type, exclusion flags or statistical status. Sum numeric amounts without precision rounding. Missing employee matches give null joining dates and missing contribution maps sum to zero.

**Conditions**

- Only keys with generated columns are displayed. Currency equality enables conversion.

**Edge cases**

- Otherwise retain raw amounts.

**Formula**

Component total = sum of numeric detail amounts × applicable rate per slip.

**Evidence** [salary_register.py L35–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L35-L78) `execute`; [salary_register.py L390–395](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L390-L395) `get_employee_doj_map`; [salary_register.py L398–425](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L398-L425) `get_salary_slip_details`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSalaryRegister.test_employer_contributions_shown_with_filter`, `TestSalaryRegister.test_component_shared_across_parentfields`, `TestSalaryRegister.test_scrubbed_names_do_not_clash_across_parentfields`

---

<a id="h-pay-run-tax-227"></a>

### H-PAY-RUN-TAX-227 · Register pay totals

`calculation` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Label rows with requested currency or company currency. Add numeric loan repayment to total deductions. Only when requested currency equals company currency multiply gross, combined deduction and net by numeric slip exchange rate without a fallback to one. Leave the standalone loan amount unchanged. A blank requested currency can therefore display raw values under the company label. A missing or malformed rate becomes zero for header conversion. Neither branch applies a precision round. The loan key is included even when its column is hidden.

**Conditions**

- Only explicit currency equality converts header amounts.

**Edge cases**

- Only when requested currency equals company currency multiply gross, combined deduction and net by numeric slip exchange rate without a fallback to one.

**Formula**

Reported deduction = (`total_deduction` + `total_loan_repayment`) × applicable multiplier.

**Evidence** [salary_register.py L43–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L43-L60) `execute`; [salary_register.py L80–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L80-L101) `execute`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [salary_register.py L280–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L280-L289) `get_columns`

**Tests cited** `TestSalaryRegister.test_employer_contributions_shown_with_filter`

---

<a id="h-pay-run-tax-228"></a>

### H-PAY-RUN-TAX-228 · Holiday assignment precedence

`defaulting` · trigger `called-by:get_employees_with_unmarked_attendance` · applies to Payroll Entry · confidence high

Use submitted assignments ordered by effective date until the day before the next. Employee coverage takes priority over company coverage. For earlier gaps use the earliest employee assignment, otherwise earliest company assignment. Merge adjacent identical lists and clip to employment dates. Count holiday rows including weekly days off within each inclusive interval, with no date deduplication. Missing lists yield no holidays here.

**Conditions**

- An effective employee list overrides company coverage. Fallback requires a gap.

**Edge cases**

- Missing lists yield no holidays here.

**Porting notes**

- The bulk path leaves the exception option off. The single employee period calculation requests an exception instead.

**Evidence** [payroll_entry.py L1281–1295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1281-L1295) `PayrollEntry.get_employees_with_unmarked_attendance`; [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L215) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`; [holiday_list.py L396–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L396-L409) `clip_holiday_list_ranges`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`

**Tests cited** `TestPayrollEntry.test_validate_attendance_with_holiday_list_assignment`

---

<a id="h-pay-run-tax-229"></a>

### H-PAY-RUN-TAX-229 · Incentive component search permissions

`permission` · trigger `client` · applies to Employee Incentive · confidence high

Require component read and selected company access. Search enabled earnings by supplied field or name substring, left joined to accounts. Apply offset and limit before retaining rows with no company or matching company.

**Conditions**

- The form has a company. Returned mappings must be global or in that company.

**Refused when**

- Deny search without Salary Component read access.
- Deny selection of a company outside the user’s access.

**Evidence** [employee_incentive.js L46–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.js#L46-L54) `<module>`; [salary_structure.py L442–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L442-L474) `get_salary_component`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-230"></a>

### H-PAY-RUN-TAX-230 · Numeric conversion and rounding policy

`calculation` · trigger `called-by:flt, rounded` · applies to Payroll Entry, Gratuity, Employee Benefit Application, Employee Benefit Claim, Income Tax Computation, Employee CTC Break-up · confidence high

Numeric conversion maps null to zero, strips commas from strings and converts to floating point, applying rounding only with supplied precision. Conversion exceptions become zero except invalid rounding method. Direct rounding defaults to integer precision and selects an explicit method, the system method or legacy banker rounding in that priority. Integer precision conversion tries integer conversion then truncation through floating point and falls back to zero. Legacy rounding first rounds the scaled value to eight places, taking exact halves to even for whole units and toward positive infinity otherwise. Modern banker rounding resolves ties to even and commercial rounding targets ties away from zero. [H-PAY-RUN-TAX-231](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-231) through [H-PAY-RUN-TAX-233](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-233) give the floating point steps. Reject an application when its sum rounded to two places exceeds its maximum. When the report rounding flag is set, round inclusive tax and charges independently to whole units.

**Conditions**

- Numeric conversion rounds only with a precision. The benefit check uses two places and report rounding requires its component flag.

**Settings**

- System Settings `rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- An unknown method raises an invalid method error which numeric conversion propagates.
- An excess stops validation with the original sum and maximum.

**Formula**

Rounded output depends on integer precision and selected method.

**Evidence** [employee_benefit_application.py L65–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L65-L67) `EmployeeBenefitApplication.validate_max_benefit`; [income_tax_computation.py L522–524](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L522-L524) `IncomeTaxComputationReport.get_applicable_tax`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [employee_benefit_application.py L67–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L67-L72) `EmployeeBenefitApplication.validate_max_benefit`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-231"></a>

### H-PAY-RUN-TAX-231 · Legacy banker rounding

`calculation` · trigger `called-by:rounded` · applies to Payroll Entry, Gratuity, Employee Benefit Application, Employee Benefit Claim, Income Tax Computation, Employee CTC Break-up · confidence high

Scale the signed value by ten to the requested precision and round to eight decimals. At zero precision choose the even integer for exact halves. At nonzero precision take floor plus one for exact halves, including negative inputs. Round other values to nearest integer and undo scaling.

**Conditions**

- The selected method is legacy banker rounding.

**Formula**

Multiplier = 10 raised to precision.

**Evidence** [employee_benefit_application.py L67–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L67-L67) `EmployeeBenefitApplication.validate_max_benefit`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `<module>`

---

<a id="h-pay-run-tax-232"></a>

### H-PAY-RUN-TAX-232 · Banker rounding

`calculation` · trigger `called-by:rounded` · applies to Payroll Entry, Gratuity, Employee Benefit Application, Employee Benefit Claim, Income Tax Computation, Employee CTC Break-up · confidence high

Scale the absolute value and round to twelve places, returning zero for zero input or intermediate. If tolerance is below one half and the fraction differs from half by less than tolerance, take the even neighbor. Otherwise round normally to the nearest integer with ties to even. Restore sign and divide by scale.

**Conditions**

- The selected method is banker rounding.

**Formula**

Scale = 10 raised to precision. Tolerance = 2 raised to (base two logarithm of scaled value − 52.0).

**Evidence** [employee_benefit_application.py L67–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L67-L67) `EmployeeBenefitApplication.validate_max_benefit`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `<module>`

---

<a id="h-pay-run-tax-233"></a>

### H-PAY-RUN-TAX-233 · Commercial rounding

`calculation` · trigger `called-by:rounded` · applies to Payroll Entry, Gratuity, Employee Benefit Application, Employee Benefit Claim, Income Tax Computation, Employee CTC Break-up · confidence high

Return zero for zero. For a finite value with representable spacing at least a quarter of the rounding step, quantize the exact floating value in decimal at requested precision with half ties away from zero. Otherwise move one spacing away from zero and round to precision with ties to even.

**Conditions**

- The selected method is commercial rounding.

**Formula**

Rounding step = 10.0 raised to negative precision.

**Evidence** [employee_benefit_application.py L67–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L67-L67) `EmployeeBenefitApplication.validate_max_benefit`; [data.py L1282–1284](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1284) `<module>`; [data.py L1304–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1304-L1313) `<module>`

---

<a id="h-pay-run-tax-234"></a>

### H-PAY-RUN-TAX-234 · Bulk Salary Structure Assignment lifecycle

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

Bulk Salary Structure Assignment is a singleton. The definition enables copying. The row layout is dynamic. The toolbar is hidden.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L1–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L1-L29) `<module>`; [bulk_salary_structure_assignment.json L139–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L139-L181) `<module>`

---

<a id="h-pay-run-tax-235"></a>

### H-PAY-RUN-TAX-235 · Bulk Salary Structure Assignment roles

`permission` · trigger `permission` · applies to Bulk Salary Structure Assignment · confidence high

The Bulk Salary Structure Assignment definition grants HR User and HR Manager these rights at the base permission level. They may create, email, print, read, share and write.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L157–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L157-L181) `<module>`

---

<a id="h-pay-run-tax-236"></a>

### H-PAY-RUN-TAX-236 · Bulk Salary Structure Assignment · salary structure

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `salary_structure` is required. It refers to `Salary Structure`.

**Refused when**

- The document requires a value for `salary_structure` and rejects a missing value.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L35–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L35-L42) `<module>`

---

<a id="h-pay-run-tax-237"></a>

### H-PAY-RUN-TAX-237 · Bulk Salary Structure Assignment · from date

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the date field `from_date` is required.

**Refused when**

- The document requires a value for `from_date` and rejects a missing value.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L43–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L43-L49) `<module>`

---

<a id="h-pay-run-tax-238"></a>

### H-PAY-RUN-TAX-238 · Bulk Salary Structure Assignment · income tax slab

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `income_tax_slab` is optional. It refers to `Income Tax Slab`. Show it when `salary_structure` is set.

**Conditions**

- The display condition is met when `salary_structure` is set.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L50-L56) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-239"></a>

### H-PAY-RUN-TAX-239 · Bulk Salary Structure Assignment · payroll payable account

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `payroll_payable_account` is optional. It refers to `Account`. Fetch its value from `.default_payroll_payable_account`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L61–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L61-L67) `<module>`

---

<a id="h-pay-run-tax-240"></a>

### H-PAY-RUN-TAX-240 · Bulk Salary Structure Assignment · branch

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `branch` is optional. It refers to `Branch`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L68–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L68-L73) `<module>`

---
