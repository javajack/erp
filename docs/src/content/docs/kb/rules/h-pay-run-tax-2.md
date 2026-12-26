---
title: "H-PAY-RUN-TAX: rules 127 to 252"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 2 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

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

**Porting notes**

- Slip cancellation and deletion are ordinary calls with no permission bypass.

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

<a id="h-pay-run-tax-132"></a>

### H-PAY-RUN-TAX-132 · Resolve salary accounts

`validation` · trigger `called-by:get_salary_component_account` · applies to Payroll Entry · confidence high

The posting account of a salary component is read from the Salary Component Account row whose parent is the component and whose company is the run company, using a cached lookup. There is no fallback to any company-level default account. When no account is found the whole accounting step is refused with a message that links the Salary Component to be configured. Components are resolved one at a time while the split amounts are merged by account, so only the first component found without an account is named. Rows that recover an employee advance never reach this lookup.

**Conditions**

- A company component account is absent or blank.

**Refused when**

- Block accounting and link the component requiring an account.

**Edge cases**

- No fallback account is provided.

**Evidence** [payroll_entry.py L363–378](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L363-L378) `PayrollEntry.get_salary_component_account`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `Database.get_value`; [payroll_entry.py L424–436](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L424-L436) `PayrollEntry.get_salary_component_total`; [payroll_entry.py L573–582](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L573-L582) `PayrollEntry.get_account`

---

<a id="h-pay-run-tax-133"></a>

### H-PAY-RUN-TAX-133 · Accounting detail eligibility

`defaulting` · trigger `called-by:get_salary_components` · applies to Payroll Entry · confidence high

For one child table (`earnings`, `deductions` or `employer_contributions`) the run reads the detail rows of its submitted slips that are not yet linked to a journal ([H-PAY-RUN-TAX-121](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-121)), joined to their slip. Each row carries the component, amount, child table, `additional_salary`, and the slip salary structure and employee. A row is used when `do_not_include_in_total` is 0, or when it is 1 and `do_not_include_in_accounts` is 0; a row excluded from both is not posted. The query does not filter the statistical flag, the slip withholding status, or order or limit the rows, so withheld slips are accrued like any other. When there is no such slip the method returns nothing and the caller treats it as empty.

**Conditions**

- `do_not_include_in_total` equals zero or it equals one and `do_not_include_in_accounts` equals zero.

**Edge cases**

- Statistical components are normally absent because the slip does not add rows for them; the accounting query itself does not exclude them.

**Evidence** [payroll_entry.py L380–408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L380-L408) `PayrollEntry.get_salary_components`; [payroll_entry.py L313–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L313-L334) `PayrollEntry.get_sal_slip_list`; [salary_slip.py L1315–1318](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1315-L1318) `<module>`; [payroll_entry.py L608–609](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L608-L609) `PayrollEntry.make_accrual_jv_entry`

**Tests cited** `TestPayrollEntry.test_component_exclusion_from_accounting_entries`

---

<a id="h-pay-run-tax-134"></a>

### H-PAY-RUN-TAX-134 · Allocation hierarchy

`defaulting` · trigger `called-by:get_payroll_cost_centers_for_employee` · applies to Payroll Entry · confidence high

The cost center shares of an employee are resolved once and cached on the run document under the employee alone. The source is the submitted salary structure assignment of that employee for the given structure with the latest `from_date` on or before the run end date; its child rows give cost center and percentage. When that yields nothing, 100 percent goes to the employee `payroll_cost_center`, otherwise to the `payroll_cost_center` of the employee department, otherwise to the run `cost_center`. Shares are not normalised here; the assignment itself refuses cost center rows whose percentages do not total exactly 100 or that belong to another company. A repeated cost center keeps the last percentage returned, without explicit ordering, and a later request for another structure of the same employee reuses the cached shares.

**Conditions**

- Resolve only on a cache miss. Fallbacks require an empty assignment allocation.

**Refused when**

- The cited assignment validation refuses a cost center row that belongs to a company other than the assignment company.
- The cited assignment validation refuses cost center percentages that do not total exactly 100.

**Edge cases**

- Without children put 100 percent on the employee payroll center, else the department payroll center if available, else the run center.

**Porting notes**

- Structure changes within the same run reuse the first employee allocation. Duplicate centers collapse.

**Evidence** [payroll_entry.py L527–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L527-L571) `PayrollEntry.get_payroll_cost_centers_for_employee`; [salary_structure_assignment.py L240–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L240-L258) `SalaryStructureAssignment.validate_cost_centers`

**Tests cited** `TestPayrollEntry.test_payroll_entry_with_employee_cost_center`, `TestPayrollEntry.test_employee_cost_center_breakup`

---

<a id="h-pay-run-tax-135"></a>

### H-PAY-RUN-TAX-135 · Split and consolidate components

`calculation` · trigger `called-by:get_salary_component_total` · applies to Payroll Entry · confidence high

For the earnings or the deductions table, each usable detail row ([H-PAY-RUN-TAX-133](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-133)) is split over the employee cost center shares as the numeric amount times percentage divided by 100, with no rounding at this stage. If the row recovers an employee advance ([H-PAY-RUN-TAX-136](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-136)), each share is kept as a separate advance entry; otherwise it is added to a bucket keyed by component and cost center. When `process_payroll_accounting_entry_based_on_employee` is on, every share, advance or not, is also added to that employee total for the table. The component buckets are then turned into account and cost center buckets, adding together components that share an account. With no rows, or when every row is an advance recovery, the returned totals are empty.

**Conditions**

- Only rows with components enter allocation. Advance matches bypass ordinary accounts.
- The employee totals flag controls separate employee accumulation.

**Formula**

Allocation = amount × percentage / 100.

**Evidence** [payroll_entry.py L410–444](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L410-L444) `PayrollEntry.get_salary_component_total`; [payroll_entry.py L573–582](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L573-L582) `PayrollEntry.get_account`; [payroll_entry.py L584–588](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L584-L588) `PayrollEntry.make_accrual_jv_entry`

**Tests cited** `TestPayrollEntry.test_payroll_entry_with_employee_cost_center`, `TestPayrollEntry.test_employee_cost_center_breakup`, `TestPayrollEntry.test_advance_deduction_in_accrual_journal_entry`

---

<a id="h-pay-run-tax-136"></a>

### H-PAY-RUN-TAX-136 · Identify advance recoveries

`defaulting` · trigger `called-by:get_advance_deductions` · applies to Payroll Entry · confidence high

Advance recoveries are recognised only for the `deductions` table and only for rows that name an Additional Salary. Those Additional Salary records are joined to Employee Advance through their reference name where the reference type is Employee Advance, with no filter on document status, company or employee, and indexed by Additional Salary. For each cost center share of a matching row the run records the slip employee, the `advance_account` of the advance, the share amount, the cost center and the advance as reference. Shares are not merged, even for the same advance. Any other deduction, including one whose Additional Salary refers to something else, is posted to the component account.

**Conditions**

- The component group is deductions and the supplement refers to an existing Employee Advance.

**Evidence** [payroll_entry.py L446–467](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L446-L467) `PayrollEntry.get_advance_deductions`; [payroll_entry.py L469–485](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L469-L485) `PayrollEntry.add_advance_deduction_entry`

**Tests cited** `TestPayrollEntry.test_advance_deduction_in_accrual_journal_entry`

---

<a id="h-pay-run-tax-137"></a>

### H-PAY-RUN-TAX-137 · Employee payable accumulators

`calculation` · trigger `called-by:get_salary_component_total, make_bank_entry, process_loan_repayments_for_bank_entry` · applies to Payroll Entry · confidence high

When employee-based accounting is on, the run keeps one record per employee with a running total per kind (`earnings`, `deductions`, and for payments `total_loan_repayment`), each starting at 0 and increased by every supplied amount without rounding. A salary structure is stored only if a non-empty one is supplied and none is stored yet. The accrual step supplies no structure; the payment step supplies the slip structure, which later selects the cost center shares. Both the accrual and the payment method reset these records before collecting.

**Conditions**

- Structure is recorded only if provided and absent from the employee map.

**Formula**

New employee type total = previous total + supplied amount.

**Evidence** [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L438–440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L438-L440) `PayrollEntry.get_salary_component_total`; [payroll_entry.py L589–589](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L589-L589) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L1068–1068](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1068-L1068) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1159–1165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1159-L1165) `PayrollEntry.process_loan_repayments_for_bank_entry`

**Tests cited** `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`

---

<a id="h-pay-run-tax-138"></a>

### H-PAY-RUN-TAX-138 · Prepare accrual journals

`automation` · trigger `called-by:make_accrual_jv_entry` · applies to Payroll Entry · confidence high

Accrual booking requires write permission on the run. It resets the per-employee totals and the advance list, reads `process_payroll_accounting_entry_based_on_employee`, then collects the earnings and ordinary deductions buckets and, before any slip is linked to a journal, the employer contribution rows. The rounding precision is that of `debit_in_account_currency` on Journal Entry Account. The salary journal is built only when earnings or ordinary deductions are non-empty; the employer contribution journal is handled afterwards, independently. The amounts come from all submitted unlinked slips of the run, while the list passed in by the submission worker is used only to link slips to the salary journal.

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

**Evidence** [payroll_entry.py L584–619](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L584-L619) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L666–666](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L666-L666) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L1839–1841](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1839-L1841) `submit_salary_slips_for_employees`

**Tests cited** `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`, `TestPayrollEntry.test_employer_contribution_journal_entry`

---

<a id="h-pay-run-tax-139"></a>

### H-PAY-RUN-TAX-139 · Post salary accrual

`posting` · trigger `called-by:make_accrual_jv_entry` · applies to Payroll Entry · confidence high

The salary accrual journal has one debit per earnings bucket and one credit per deductions bucket (account and cost center, a missing cost center falling back to the run `cost_center`). It then has one credit per advance recovery share to the advance account, with the employee as party, the Employee Advance as reference and the advance flag set to Yes, whether or not employee-based accounting is on. Finally the payroll payable is credited at the run center with the run as reference: either once, for the residual of debits less credits, or per employee ([H-PAY-RUN-TAX-140](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-140)). The residual is accumulated in payroll currency from each bucket or advance share rounded to the journal debit precision, and each row is converted separately ([H-PAY-RUN-TAX-141](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-141)). The journal has voucher type Journal Entry, is titled with the payroll payable account, carries a remark naming the run period, and is saved and submitted; the slips are then linked to it ([H-PAY-RUN-TAX-147](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-147)).

**Conditions**

- Require run write permission and either earnings or ordinary deductions. Advance recoveries alone cannot trigger this journal. Individual payable credits require the employee switch.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` defaults off and replaces the combined payable credit when on.

**Refused when**

- No write permission stops accrual.

**Edge cases**

- When the only deductions are advance recoveries and there are no earnings, both bucket sets are empty, so no salary journal is made and the recoveries are not booked.
- No balancing or round-off row is added: independently rounded rows can leave debits unequal to credits, which the journal refuses on submission ([H-PAY-RUN-TAX-623](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-623)).
- A negative residual is passed on as a negative credit.

**Formula**

Residual = rounded earning debits − rounded ordinary credits − rounded advance credits in payroll amounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | salary component expense accounts of earnings | salary component accounts of deductions, employee advance accounts, payroll payable | each bucket amount converted to the account currency and rounded to journal debit precision; payable is the residual or the employee net | Cancelling the run first cancels the submitted Payment Ledger Entries of each submitted journal that references the run and then cancels that journal, with permission checks bypassed for both. |

**Evidence** [payroll_entry.py L620–664](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L620-L664) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L829–871](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L829-L871) `PayrollEntry.get_payable_amount_for_earnings_and_deductions`; [payroll_entry.py L487–514](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L487-L514) `PayrollEntry.set_accounting_entries_for_advance_deductions`; [payroll_entry.py L916–928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L916-L928) `PayrollEntry.set_payable_amount_against_payroll_payable_account`; [payroll_entry.py L958–979](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L958-L979) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L584–619](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L584-L619) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L885–915](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L885-L915) `PayrollEntry.set_payable_amount_against_payroll_payable_account`; [payroll_entry.py L981–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L981-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_settings.json L109–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L109-L115) `<module>`; [payroll_entry.py L811–818](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L811-L818) `PayrollEntry.make_journal_entry`; [payroll_entry.py L424–434](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L424-L434) `PayrollEntry.get_salary_component_total`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`, `TestPayrollEntry.test_advance_deduction_in_accrual_journal_entry`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-140"></a>

### H-PAY-RUN-TAX-140 · Employee accrual credits

`posting` · trigger `called-by:set_payable_amount_against_payroll_payable_account` · applies to Payroll Entry · confidence high

With employee-based accounting on, the single payable row is replaced by one credit to the payroll payable account per employee for whom a total was collected, at the run cost center, with the run as reference and the employee as party. The amount is the employee earnings total less the deductions total, a missing total counting as 0; the totals include advance recovery shares and are unrounded sums. Each employee net is converted and rounded on its own, so the employee credits can differ from the rounded debit and credit rows by rounding differences. A net that converts to exactly zero gives no row; a negative net is kept. Employer contributions are not part of these totals.

**Conditions**

- The ordinary accrual gate in [H-PAY-RUN-TAX-138](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-138) passed and employee accounting is enabled.

**Formula**

Individual payable = employee earnings − employee deductions.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | none (the debits are the earnings rows of the same journal) | payroll payable, one row per employee party | employee earnings less deductions, converted to the account currency and rounded to journal debit precision | Cancelling the run first cancels the submitted Payment Ledger Entries of each submitted journal that references the run and then cancels that journal, with permission checks bypassed for both. |

**Evidence** [payroll_entry.py L873–915](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L873-L915) `PayrollEntry.set_payable_amount_against_payroll_payable_account`; [payroll_entry.py L972–987](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L972-L987) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L424–440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L424-L440) `PayrollEntry.get_salary_component_total`; [payroll_entry.py L585–617](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L585-L617) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L947–979](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L947-L979) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L998–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L998-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`

**Tests cited** `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`

---

<a id="h-pay-run-tax-141"></a>

### H-PAY-RUN-TAX-141 · Build journal rows

`calculation` · trigger `called-by:get_accounting_entries_and_payable_amount` · applies to Payroll Entry · confidence high

Each accrual or contribution row is built from an account, cost center and amount. The row carries the converted rate ([H-PAY-RUN-TAX-142](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-142)), the cost center, the run `project` and, for every enabled accounting dimension, the value the run holds for it, even when empty. A debit row puts the converted amount, rounded to the given precision, in the debit column and adds the original amount (rounded at the same precision) to the running payable; a credit row does the same in the credit column and subtracts it. Any other type (used for the payable) is a credit that references the run and leaves the running total unchanged. A truthy party adds party type Employee; a supplied reference type replaces the reference and sets the advance flag to the value given. The row is appended only when the converted amount before rounding is non-zero, although the running total changes either way.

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-142"></a>

### H-PAY-RUN-TAX-142 · Journal currency conversion

`calculation` · trigger `called-by:get_amount_and_exchange_rate_for_journal_entry` · applies to Payroll Entry · confidence high

Register account and company currencies once each. For company currency accounts multiply numeric payroll amount by run rate and set row rate to one. Otherwise keep the payroll amount and set row rate to the run exchange rate. No third currency rate is queried. Numeric conversion treats absent or malformed amounts and conversion rates as zero. Registration precedes any row omission.

**Conditions**

- Conversion applies when account currency equals company currency.

**Edge cases**

- The run rate is applied only to company-currency accounts; any other account currency receives the payroll amount unchanged, so the code assumes that such an account is in the run payroll currency.
- The journal can replace a rate of exactly 1 on a foreign-currency account with a looked-up rate ([H-PAY-RUN-TAX-623](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-623)).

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

Employer contribution rows are booked in memory before any journal is made. Nothing happens for an empty list; otherwise every distinct component must have both accounts ([H-PAY-RUN-TAX-143](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-143)), even a component whose rows are zero. Each row amount is first rounded to the journal debit precision. For every employee cost center except the last, the share (amount times percentage divided by 100) is rounded to that precision; the last center receives the rounded difference, so its percentage is not used. Expense is accumulated by expense account and cost center, and the whole rounded amount by liability account, split per employee only when employee-based accounting is on. The order of centers is that of the allocation in [H-PAY-RUN-TAX-134](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-134), and the rounding method is in [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230).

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

If every expense bucket is zero, no contribution journal is made, whatever the liability buckets hold. Otherwise each expense bucket becomes a debit at its cost center (the run `cost_center` when empty) and each liability bucket a credit at the run cost center that references the run, with the employee as party when the bucket is per employee. The rows are converted and rounded one by one ([H-PAY-RUN-TAX-141](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-141)). A separate voucher of type Journal Entry with a fixed employer contribution title and a remark naming the run period is saved and submitted. No slips are passed to it, so it does not set any slip journal reference, and it does not touch the payroll payable.

**Conditions**

- Some expense aggregate is nonzero.

**Edge cases**

- If the salary journal was not made because earnings and ordinary deductions were both empty, the slips stay unlinked and a later submission would read their contributions again.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | employer contribution expense account per cost center | employer contribution liability account (the `liability_account` of the component), per employee when tagged | component amounts rounded to journal debit precision and converted per row | Cancelling the run first cancels the submitted Payment Ledger Entries of each submitted journal that references the run and then cancels that journal, with permission checks bypassed for both. |

**Evidence** [payroll_entry.py L707–755](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L707-L755) `PayrollEntry.make_employer_contribution_jv_entry`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L678–680](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L678-L680) `PayrollEntry.make_employer_contribution_jv_entry`; [payroll_entry.py L947–1006](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L947-L1006) `PayrollEntry.get_accounting_entries_and_payable_amount`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L620–620](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L620-L620) `PayrollEntry.make_accrual_jv_entry`; [payroll_entry.py L757–772](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L757-L772) `PayrollEntry.get_employer_contribution_accounts`

**Tests cited** `TestPayrollEntry.test_employer_contribution_journal_entry`, `TestPayrollEntry.test_employer_contribution_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_employer_contribution_jv_balances_with_cost_center_split_rounding`

---

<a id="h-pay-run-tax-146"></a>

### H-PAY-RUN-TAX-146 · Save journal header

`state` · trigger `called-by:make_journal_entry` · applies to Payroll Entry · confidence high

Every payroll journal is a new Journal Entry with the given voucher type and remark, the run company and the run `posting_date` as posting date, and the prepared rows. `multi_currency` is set when more than one distinct currency was recorded. `party_not_required` is set exactly when employee-based accounting is off. Only a voucher of type Journal Entry gets a title: the caller title, or otherwise the payroll payable account. The journal is saved with permission checks bypassed, and that flag stays on the document for the submission that may follow. A save error propagates directly; only submission and slip linking are inside the logging handler of [H-PAY-RUN-TAX-147](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-147).

**Conditions**

- Title assignment requires Journal Entry type and multiple currencies require more than one list entry.

**Steps**

1. Create a journal with caller type, remark and accounts, run posting date and company.
2. Set multi currency only for more than one recorded currency and relax party requirements only without employee accounting.
3. For ordinary journals use caller title or payroll payable.
4. Save bypassing permissions before optional submission.

**Evidence** [payroll_entry.py L782–812](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L812) `PayrollEntry.make_journal_entry`; [payroll_entry.py L813–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L813-L827) `PayrollEntry.make_journal_entry`; [document.py L825–826](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L825-L826) `Document._save`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_payroll_accrual_journal_entry_with_employee_tagging`, `TestPayrollEntry.test_payroll_accrual_journal_entry_without_employee_tagging`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-147"></a>

### H-PAY-RUN-TAX-147 · Link accrual slips

`state` · trigger `called-by:make_journal_entry` · applies to Payroll Entry · confidence high

After saving, the journal is submitted only when requested, and when a slip list was given, the journal name is then written directly to the accrual journal reference of those slips by name, without checking their status or earlier links and without running slip validation. The journal document is returned. Any failure in submission or linking is logged against the run and raised again; the extra on-screen message is shown only when the raised object is exactly a string, list or tuple, which an exception is not. When a journal is cancelled, the hook clears the reference, to an empty string, on every draft or submitted slip that points to it. A journal with more than 100 rows may only be queued for submission ([H-PAY-RUN-TAX-624](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-624)) while the slips are linked at once.

**Conditions**

- Submission requires `submit_journal_entry`. Linking requires a nonempty slip list. Cancellation clears only matching references with status below two.

**Steps**

1. Submit only when requested.
2. If given slips, bulk assign their journal reference by name, then return the journal document.
3. On submission or linking exception log and rethrow, displaying the exception directly only for exact string, list or tuple types.
4. Journal cancellation clears matching references on noncancelled slips.

**Refused when**

- Submission or linking failure is logged against the run and propagated to its caller.

**Evidence** [payroll_entry.py L813–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L813-L827) `PayrollEntry.make_journal_entry`; [payroll_entry.py L1262–1268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1262-L1268) `PayrollEntry.set_journal_entry_in_salary_slips`; [hooks.py L211–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L211-L217) `<module>`; [salary_slip.py L2581–2590](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2581-L2590) `<module>`; [journal_entry.py L197–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L197-L201) `JournalEntry.submit`

**Tests cited** `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`, `TestPayrollEntry.test_accrual_for_partially_manually_submitted_salary_slips`, `TestPayrollEntry.test_employer_contribution_journal_entry`

---

<a id="h-pay-run-tax-148"></a>

### H-PAY-RUN-TAX-148 · Check existing payments

`defaulting` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.has_bank_entries` · applies to Payroll Entry · confidence high

The check reports `has_bank_entries` as true when any journal of voucher type Bank Entry or Cash Entry has a row referencing this run (reference type Payroll Entry), whatever its document status, so a draft or cancelled payment journal also counts. It reports `has_bank_entries_for_withheld_salaries` as true when no employee row on the run is flagged `is_salary_withheld`, so despite its name the flag says that nothing is left withheld. The browser offers the regular payment only when the first is false, and otherwise offers releasing withheld pay when the second is false. It does not look at Payment Entry vouchers.

**Conditions**

- Any matching journal sets the first flag. Absence of flagged employees sets the second.

**Evidence** [payroll_entry.py L1034–1055](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1034-L1055) `PayrollEntry.has_bank_entries`; [payroll_entry.js L196–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L196-L222) `<module>`

---

<a id="h-pay-run-tax-150"></a>

### H-PAY-RUN-TAX-150 · Payment population

`defaulting` · trigger `called-by:get_salary_slip_details` · applies to Payroll Entry · confidence high

For a payment, the run reads the detail rows of every submitted slip linked to this run whose start and end lie within the run dates. A row is read when `do_not_include_in_total` is 0, or when it is 1 and `do_not_include_in_accounts` is 0. For a withheld release only slips with status Withheld are taken; otherwise slips with any other status. Each row carries the slip name, employee, salary structure, `salary_withholding_cycle`, component, amount and child table, plus `total_loan_repayment` when the lending application is installed. The query does not test timesheet mode, whether the slip was accrued, or whether it was already paid, and applies no ordering or limit.

**Conditions**

- Slip status must match the requested group and `do_not_include_in_total` must be zero or one with `do_not_include_in_accounts` zero in the latter case.

**Evidence** [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`

**Tests cited** `TestPayrollEntry.test_component_exclusion_from_accounting_entries`

---

<a id="h-pay-run-tax-151"></a>

### H-PAY-RUN-TAX-151 · Net bank payment

`calculation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.make_bank_entry` · applies to Payroll Entry · confidence high

The payment amount is the sum over the selected detail rows ([H-PAY-RUN-TAX-150](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-150)) of earnings amounts less deductions amounts, skipping components flagged `statistical_component` (cached lookup) and rows of any other child table, less the total loan repayment ([H-PAY-RUN-TAX-152](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-152)), with no rounding here. The stored slip net or rounded total is not used, so slip-level rounding is not paid. A row excluded from the slip total but not from accounts is still added or deducted. When employee-based accounting is on, the same rows also build per-employee totals. A payment journal is created only when the overall amount is greater than 0, even if some employees are negative; otherwise the method returns nothing and links no withholding cycle.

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

- Without the lending application the wrapper supplies no value and the caller subtracts 0.
- When an employee has two slips in the run, only the loan repayment of the last row read is counted.

**Formula**

Loan offset = sum of last repayment per employee.

**Evidence** [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L1081–1096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1081-L1096) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1143–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1143-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.py L1211–1213](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1211-L1213) `PayrollEntry.set_accounting_entries_for_bank_entry`

**Tests cited** `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="h-pay-run-tax-153"></a>

### H-PAY-RUN-TAX-153 · Draft bank or cash voucher

`posting` · trigger `called-by:set_accounting_entries_for_bank_entry` · applies to Payroll Entry · confidence high

When no per-employee totals exist, the payment journal has one credit to the run `payment_account`, carrying `bank_account` and the run cost center, and one debit to the payroll payable account for the whole amount at the run cost center with the run as reference and no party. Each side is converted by its own account currency and rounded to the journal debit precision; the `project` is not set on these rows but every enabled accounting dimension is. The voucher type is Cash Entry when the payment account type is Cash and Bank Entry otherwise, with a remark giving regular or withheld salaries and the run period. The journal is saved as a draft and not submitted.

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

**Porting notes**

- A draft of type Bank Entry can be saved without a reference number and date, but submission requires both ([H-PAY-RUN-TAX-625](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-625)).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | payroll payable | payment account (bank or cash) | positive net pay total converted to each account currency and rounded to journal debit precision; no ledger entry until a user submits the draft | Cancelling the run first cancels the submitted Payment Ledger Entries of each submitted journal that references the run and then cancels that journal, with permission checks bypassed for both. A draft payment journal is not selected by that cancellation. |

**Evidence** [payroll_entry.py L1169–1194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1169-L1194) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1232–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1232-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L782–815](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L815) `PayrollEntry.make_journal_entry`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L1095–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1095-L1104) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [journal_entry.py L683–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L683-L689) `JournalEntry.validate_cheque_info`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_loan_repayment_from_salary`

---

<a id="h-pay-run-tax-154"></a>

### H-PAY-RUN-TAX-154 · Employee payment allocations

`posting` · trigger `called-by:set_accounting_entries_for_bank_entry` · applies to Payroll Entry · confidence high

When per-employee totals exist and the overall amount is positive, the journal credits the `payment_account` once, at the run cost center with the bank account, for the converted overall amount. For each employee the net is earnings less deductions less loan repayments, a missing total counting as 0; only an exact zero is skipped, so negative nets give negative debits and a tiny floating remainder still gives a row. The net is converted using the payment account currency (also used for the rate on the debit, not the payable account currency), split by the cost center shares of the employee, and each share is rounded separately to the journal debit precision with no remainder correction. Each share debits payroll payable with party Employee and the run as reference. The draft is then saved as in [H-PAY-RUN-TAX-153](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-153).

**Conditions**

- Run payment is positive, employee totals exist and only nonzero employee nets receive allocations.

**Steps**

1. Copy dimensions to both sides and retain rounded zero shares. There is no residual correction.
2. Save without submission as a Cash Entry for a Cash payment account or Bank Entry otherwise, with payment description and period.

**Edge cases**

- Rounding of separate shares can leave the debits unequal to the credit, and a share that rounds to zero is still appended; the journal refuses such rows or imbalance ([H-PAY-RUN-TAX-623](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-623)).

**Formula**

Debit share = rounded(converted earnings less deductions and loans × percentage / 100).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | payroll payable, per employee and cost center | payment account (bank or cash) | employee net less loan repayment, split by cost center percentage; credit is the overall total; effective only when the draft is submitted | Cancelling the run first cancels the submitted Payment Ledger Entries of each submitted journal that references the run and then cancels that journal, with permission checks bypassed for both. |

**Evidence** [payroll_entry.py L1172–1178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1172-L1178) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1196–1231](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1196-L1231) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L171–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L171-L194) `PayrollEntry.cancel_linked_journal_entries`; [payroll_entry.py L130–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L130-L135) `PayrollEntry.on_cancel`; [payroll_entry.py L1095–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1095-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1180–1194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1180-L1194) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1250–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1250-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L782–816](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L816) `PayrollEntry.make_journal_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`

**Tests cited** `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`, `TestPayrollEntry.test_skip_bank_entry_for_employees_with_zero_amount`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-155"></a>

### H-PAY-RUN-TAX-155 · Release withheld pay

`state` · trigger `called-by:make_bank_entry` · applies to Payroll Entry · confidence high

After a withheld payment journal is drafted, its name is written to the `journal_entry` field of every withholding cycle named by the selected detail rows. When that journal is submitted or cancelled, a hook finds submitted cycles carrying its name and does nothing if there are none. It sets every slip of those cycles to Submitted on payment or Withheld on cancellation, sets `is_salary_withheld` to 0 or 1 on every payroll employee row of those employees in any run, marks each cycle released or not released, clears the journal field on cancellation, and recomputes the withholding status ([H-PAY-RUN-TAX-517](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-517)).

**Conditions**

- Creation requires withheld mode and positive total. Journal hooks do nothing without matching submitted cycles.

**Steps**

1. For positive withheld payment store the journal on the selected cycles.
2. Journal submission or cancellation finds submitted cycles by journal.
3. Set related slips to Submitted on payment or Withheld on reversal.
4. Clear or restore the employee withholding flag across all payroll detail rows for those employees.
5. Mark matching cycles released or unreleased, clear the journal on reversal and refresh parent status.

**Edge cases**

- Until the draft is submitted the slips stay Withheld, so another withheld payment can be drafted and overwrites the link; submitting the earlier draft then releases nothing.

**Porting notes**

- The employee detail update is unrestricted by payroll parent.

**Evidence** [payroll_entry.py L1098–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1098-L1109) `PayrollEntry.make_bank_entry`; [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`; [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L46–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L46-L60) `SalaryWithholding.set_status`; [payroll_entry.py L1147–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1147-L1150) `PayrollEntry.get_salary_slip_details`

---

<a id="h-pay-run-tax-156"></a>

### H-PAY-RUN-TAX-156 · Derive payroll window

`defaulting` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_start_end_dates; called-by:set_start_end_dates, overtime slip validation, salary slip date fill, assignment cycle preview` · applies to Payroll Entry · confidence high

Given a frequency, a date and optionally a company, the function returns a start and an end date. For Monthly or an empty frequency the dates are the first and last day of the month of the given date within the fiscal year ([H-PAY-RUN-TAX-157](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-157)). For Bimonthly, a day of month up to and including 15 gives the month start to the 15th, and a later day gives the 16th to the month end. Weekly and Fortnightly keep the given date as start and add 6 and 13 days. Daily ends on the start date. The run method `set_start_end_dates` passes the run start date, or posting date, and company and writes both results onto the run; the browser calls the function directly on a frequency change.

**Conditions**

- Monthly, blank and Bimonthly need fiscal year resolution.

**Edge cases**

- Unknown or mis-cased frequencies fail as described in [H-PAY-RUN-TAX-562](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-562).

**Evidence** [payroll_entry.py L1270–1273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1270-L1273) `PayrollEntry.set_start_end_dates`; [payroll_entry.py L1605–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1634) `get_start_end_dates`; [payroll_entry.py L1671–1675](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1671-L1675) `get_month_details`; [overtime_slip.py L84–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L84-L90) `OvertimeSlip.get_frequency_and_dates`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `<module>`; [salary_structure_assignment.py L458–463](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L458-L463) `<module>`; [payroll_entry.js L393–411](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L393-L411) `<module>`

---

<a id="h-pay-run-tax-157"></a>

### H-PAY-RUN-TAX-157 · Fiscal month anchors

`calculation` · trigger `called-by:get_start_end_dates` · applies to Payroll Entry · confidence high

Move the fiscal year start forward by the target month difference, adding twelve months if negative. Use that shifted date for month start and its year for calendar month length, last day and midpoint dates. Return the year, length and four dates.

**Conditions**

- A fiscal year start date must exist.

**Refused when**

- If no year start exists, report the missing fiscal year.

**Edge cases**

- The month start keeps the day of month of the fiscal year start, so it is not the first day when the year opens mid month. The month end and midpoints use fixed calendar days.

**Formula**

Month offset = (target month − fiscal opening month) modulo 12. Midpoints are days 15 and 16.

**Evidence** [payroll_entry.py L1662–1687](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1662-L1687) `get_month_details`

---

<a id="h-pay-run-tax-158"></a>

### H-PAY-RUN-TAX-158 · End from arbitrary start

`calculation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_end_date; client (start date change on Payroll Entry)` · applies to Payroll Entry · confidence high

Require both arguments. Normalize the start as a date, using today for a falsy value. Lowercase a truthy frequency and use monthly only for a supplied falsy frequency. Add one calendar month for monthly and bimonthly, fourteen days for fortnightly, seven for weekly or one for daily, then subtract one day. Return the end as a hyphenated year, two-digit month and two-digit day except for bimonthly, which returns an empty end after computing the date.

**Conditions**

- Both inputs are supplied and the normalized frequency has an interval. Only bimonthly suppresses the result.

**Refused when**

- An omitted argument fails argument binding.
- An unknown nonempty frequency has no interval mapping and raises a type error before formatting.

**Edge cases**

- A month addition from a day that the next month lacks is clamped to the last day of that month before one day is subtracted.
- The run form calls this when a populated start date changes, unless the change came from the frequency handler; for a bimonthly run it then writes an empty end date.

**Formula**

End = supplied start + selected interval − 1 day.

**Evidence** [payroll_entry.py L1648–1659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1648-L1659) `get_end_date`; [payroll_entry.py L1637–1644](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1637-L1644) `get_frequency_kwargs`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`; [data.py L312–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L322) `add_to_date`; [data.py L67–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L67) `<module>`; [data.py L312–314](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L314) `add_to_date`; [payroll_entry.js L375–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L375-L387) `<module>`; [payroll_entry.js L412–425](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L412-L425) `<module>`

**Tests cited** `TestPayrollEntry.test_get_end_date`

**Audit** round 1 (before the re-read): inaccurate, then corrected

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

`validation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.get_overtime_slip_details; onload; create_overtime_slips` · applies to Payroll Entry · confidence high

The overtime probe returns two booleans: whether any run employee is eligible for a new overtime slip and whether any draft overtime slip is linked to the run. Both are false unless `create_overtime_slip` is on in Payroll Settings. Eligible employees are those with at least one submitted Present attendance within the run dates (inclusive) that has a non-blank overtime type, less those with any overtime slip not cancelled whose period overlaps the run dates, sharing an end date included. The company of the attendance or slip is not filtered. The draft check asks for at most one record. The creation method applies the same eligibility filter regardless of the setting.

**Conditions**

- Payroll Settings `create_overtime_slip` enables the eligibility probe. Matching attendance and no overlapping live slip are required.

**Settings**

- Payroll Settings `create_overtime_slip` gates the probe.

**Edge cases**

- Empty input or no attendance yields no candidates.

**Evidence** [payroll_entry.py L1443–1455](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1443-L1455) `PayrollEntry.get_overtime_slip_details`; [overtime_slip.py L391–438](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L391-L438) `filter_employees_for_overtime_slip_creation`; [payroll_entry.py L1373–1376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1373-L1376) `PayrollEntry.create_overtime_slips`; [payroll_entry.py L42–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L42-L51) `PayrollEntry.onload`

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

**Edge cases**

- A relieving date before the run start gives a start after the end, which the slip validation refuses for that employee.

**Porting notes**

- Creation uses no savepoint per employee, so partial writes of a failed employee are not undone by this loop.
- Each slip is inserted by loading its overtime rows and saving, under the permissions of the acting user.

**Evidence** [payroll_entry.py L1387–1401](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1387-L1401) `PayrollEntry.create_overtime_slips`; [overtime_slip.py L441–476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L441-L476) `create_overtime_slips_for_employees`; [overtime_slip.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L26-L27) `OvertimeSlip.validate`; [overtime_slip.py L108–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L108-L108) `OvertimeSlip.get_emp_and_overtime_details`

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

**Porting notes**

- The loop sets no savepoint and rolls nothing back per slip, so a slip that fails part way through its submission can leave earlier writes, such as an already submitted supplement, to be committed with the rest.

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

On a submitted run the form first removes its custom buttons and then offers actions in this order of precedence. If `salary_slips_submitted` is set, or the form-load flag `submitted_ss` is set (slips were all submitted by hand, [H-PAY-RUN-TAX-102](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-102)), it asks the server which bank entries exist. Otherwise, if salary slips were created and the status is not Queued, it offers Submit Salary Slip; if no slips were created and the status is Failed, it offers Create Salary Slips. In the payment case, and only while the form has no unsaved edits, Make Bank Entry is offered when no Bank Entry or Cash Entry references the run; otherwise Release Withheld Salaries is offered when `has_bank_entries_for_withheld_salaries` is false, which the server returns when at least one employee row has `is_salary_withheld` set. Editing the form removes both payment buttons.

**Conditions**

- The run is submitted (`docstatus` 1).
- Payment buttons require a clean form.

**Edge cases**

- The release button depends only on whether any row is marked withheld, not on whether the withheld amounts have already been paid.

**Evidence** [payroll_entry.js L112–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L112-L115) `<module>`; [payroll_entry.js L158–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L158-L220) `<module>`; [payroll_entry.js L225–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L225-L229) `<module>`; [payroll_entry.py L53–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L53-L60) `PayrollEntry.onload`; [payroll_entry.py L1038–1055](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1038-L1055) `PayrollEntry.has_bank_entries`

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

**Porting notes**

- The employee and component identifiers are placed into an inline click handler without escaping, so a quote character in a component name breaks the link and allows script injection. Encode the values or use a bound event.

**Evidence** [accrued_earnings_report.py L167–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L167-L181) `get_data`; [accrued_earnings_report.js L98–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.js#L98-L113) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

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
- Because document status is not filtered, draft and cancelled payroll runs can enter the run selection; the slip status test is what limits the output.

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

**Porting notes**

- The report multipliers of 24 for Fortnightly and 6 for Bimonthly disagree with the periods per year used by the salary structure assignment, which are 26 and 24. A rebuild should use one shared table.

**Open questions**

- Are the report multipliers for Fortnightly and Bimonthly a defect? The assignment module uses 26 and 24.

**Evidence** [employee_ctc_break_up.py L26–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L26-L50) `SalaryBreakupReport.__init__`; [salary_structure.py L371–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L414) `_make_salary_slip`; [employee_ctc_break_up.py L134–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L134-L142) `SalaryBreakupReport.calculate_yearly_amounts_and_percent_of_ctc`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2378–2385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2378-L2385) `SalarySlip.pull_emp_details`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`

**Tests cited** `TestEmployeeCTCBreakup.test_ctc_summary_cards`, `TestEmployeeCTCBreakup.test_income_tax_net_pay_calculation_at_the_start_of_payroll_period`, `TestEmployeeCTCBreakup.test_income_tax_net_pay_calculation_at_the_end_of_payroll_period`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-191"></a>

### H-PAY-RUN-TAX-191 · Section totals

`calculation` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

Prepend a bold heading to each of the four sections even if empty. Independently sum cycle and displayed annual amounts starting at zero. Compute percentage from summed annual amounts and leave type and formula blank.

**Formula**

Section share = sum of annual amounts × 100 / cost, rounded to 2 places.

**Evidence** [employee_ctc_break_up.py L174–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L174-L200) `SalaryBreakupReport.set_totals_row_for_component_types`; [employee_ctc_break_up.py L175–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L175-L179) `SalaryBreakupReport.set_totals_row_for_component_types.calculate_total`; [employee_ctc_break_up.py L181–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L181-L197) `SalaryBreakupReport.set_totals_row_for_component_types.set_totals_row`; [employee_ctc_break_up.py L226–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L226-L227) `SalaryBreakupReport.calculate_percent_of_ctc`

**Tests cited** `TestEmployeeCTCBreakup.test_report`, `TestEmployeeCTCBreakup.test_employer_contributions_section`

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Edge cases**

- Choosing an employee also drops the company restriction on the employee query.

**Porting notes**

- The employee and assignment queries bypass record permissions, so anyone allowed to run the report can see every matching employee. Apply row-level access in a rebuild.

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

For each employee not skipped by [H-PAY-RUN-TAX-198](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-198), the report previews unsaved salary slips period by period while the proposed start date is strictly before the payroll period end date and, if the employee has a relieving date, strictly before that relieving date. Each preview gets its end date from the payroll frequency (`get_start_end_dates`), without clipping it to the period or to relief, and carries the employee, start and end dates, salary structure, frequency and the company chosen in the report filter. It is processed with `for_preview` set and kept in memory; the next start is the day after that end date. An exception while processing or keeping a preview is swallowed and ends the projection for this employee only, leaving the previews already kept.

**Conditions**

- Start precedes both applicable limits.

**Steps**

1. Test the proposed start against period end and relieving date.
2. Derive the end date and build a new Salary Slip document.
3. Process the salary structure in preview mode and keep the result.
4. Move the start to the day after the end date and repeat.

**Edge cases**

- A final day that equals the period end date as a start date is not previewed, and neither is a start equal to the relieving date.
- Because the preview already has an end date, date processing does not realign the start: after a slip that ended mid-month, the next monthly preview starts the following day and ends at the month end.
- Deriving the end date and creating the document happen outside the exception handler, so errors there stop the whole report.

**Porting notes**

- The swallowed exception gives no report-level warning, so an under-projected employee looks like a normal row. A refusal message raised inside the processing may still be queued for the user, because the framework queues the message before raising.

**Evidence** [income_tax_computation.py L147–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L147-L177) `IncomeTaxComputationReport.get_future_salary_slips`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [payroll_entry.py L1605–1640](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1640) `get_start_end_dates`; [messages.py L45–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/messages.py#L45-L63) `msgprint`

**Tests cited** `TestIncomeTaxComputation.test_report`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-200"></a>

### H-PAY-RUN-TAX-200 · Project gross pay

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

The gross earnings column of each employee is the sum of three company-currency figures: the opening `taxable_earnings_till_date` taken from the assignment, the total `base_gross_pay` of submitted salary slips that start on or after the period start and end on or before the period end, and the total `base_gross_pay` of the previews of [H-PAY-RUN-TAX-199](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-199). A missing figure counts as zero. No company filter is applied to the submitted slips. A value already stored under `gross_earnings` is not overwritten.

**Conditions**

- Submitted slips must have document status 1 and lie wholly inside the period.

**Edge cases**

- A submitted slip that starts inside the period but ends after it is excluded from this sum, although [H-PAY-RUN-TAX-198](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-198) can still pick it as the last slip.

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

The report first lists every enabled Salary Component that is either an Earning not marked tax applicable or a Deduction marked `exempted_from_income_tax`, and adds one currency column for each, earnings before deductions. If the list is empty, this whole step ends and no component relief is computed, including from previews. Otherwise it sums, per employee and component, the detail amounts of submitted slips that lie wholly inside the period, skipping rows flagged `do_not_include_in_total`. Only employees whose slab allows tax exemption (`allow_tax_exemption`) receive these sums.

**Conditions**

- At least one qualifying enabled component exists.
- Slip document status is 1, start date is on or after period start and end date on or before period end.

**Edge cases**

- The detail amounts are the raw slip amounts, not company-currency amounts.
- The detail join matches only the parent name; child table, parent type and company are not restricted.
- When two component names normalise to the same column key, only the first grouped sum is kept and no tie order is defined.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-205"></a>

### H-PAY-RUN-TAX-205 · Projected housing relief

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · India-specific · confidence high

The housing step runs only if Employee Tax Exemption Declaration has the field `monthly_house_rent`; otherwise there is no `HRA` column and no housing relief. It reads submitted Employee Tax Exemption Proof Submission records of the period and takes `total_eligible_hra_exemption`; if `consider_tax_exemption_declaration` is on, it then reads submitted declarations and takes `annual_hra_exemption` for employees not already served. For each employee whose slab allows exemption only the first record found is used: its amount is stored under `hra` (an existing value is kept) and added to `total_exemption` with no cap and no numeric conversion. A proof with a zero amount still blocks the declaration.

**Conditions**

- The declaration metadata has `monthly_house_rent`.
- Records have document status 1, the chosen payroll period and an employee of the report.

**Edge cases**

- The list of employees already served is reset for this step, so it is independent of the category list of [H-PAY-RUN-TAX-204](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-204): any submitted proof blocks the declaration for housing even if it had no category rows.
- There is no company filter and no explicit ordering among several records of one employee.
- A null stored amount would make the addition fail.

**Evidence** [income_tax_computation.py L369–378](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L369-L378) `IncomeTaxComputationReport.get_hra`; [income_tax_computation.py L380–405](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L380-L405) `IncomeTaxComputationReport.get_eligible_hra`; [setup.py L125–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L125-L160) `get_custom_fields`

---

<a id="h-pay-run-tax-206"></a>

### H-PAY-RUN-TAX-206 · Standard relief

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

The report maps each submitted, enabled Income Tax Slab of the chosen company to its `standard_tax_exemption_amount`. Every employee gets the amount of their slab, or zero when the slab is not in the map, stored under `standard_tax_exemption` and added to `total_exemption`. This happens even for a slab that does not allow individual tax exemptions. The columns for standard tax exemption and total exemption are added here, around this loop.

**Conditions**

- Only enabled submitted company slabs supply standard amounts.

**Edge cases**

- A salary slip applies the standard exemption only when its slab allows tax exemption, but this report subtracts it regardless, so for such a slab the report taxable amount is lower than the slip figure.
- A slab belonging to another company is not in the map and contributes zero.

**Formula**

Total exemption = accumulated relief + `standard_tax_exemption`.

**Evidence** [income_tax_computation.py L407–426](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L407-L426) `IncomeTaxComputationReport.get_standard_tax_exemption`; [salary_slip.py L1081–1086](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1081-L1086) `SalarySlip.compute_income_tax_breakup`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-207"></a>

### H-PAY-RUN-TAX-207 · Reconstruct taxable basis

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

The total taxable amount starts from annual figures of one salary slip. If the latest submitted slip of the period (by start date) ends exactly on the period end date, its stored `annual_taxable_amount`, `tax_exemption_declaration`, `deductions_before_tax_calculation` and `standard_tax_exemption_amount` are used; otherwise the same fields of the first preview are used. When `annual_taxable_amount` is non-zero, the report adds the three other figures back to it and subtracts its own `total_exemption`. Otherwise the amount stays zero. The result is stored unrounded and may be negative.

**Conditions**

- A closing slip or a first preview exists and its `annual_taxable_amount` is non-zero.

**Steps**

1. Choose the closing slip, or else the first preview.
2. If the annual figure is non-zero, convert the four slip figures to numbers and restore the declaration, standard exemption and pre-tax deductions.
3. Subtract the report total exemption and store the result.

**Edge cases**

- An employee with no closing slip and no preview, for example one relieved earlier in the period or one whose preview failed, gets a taxable amount of zero even though earlier slips exist.
- Income from other sources is not added here; the slip annual figure already contains it.

**Formula**

Taxable = `annual_taxable_amount` + `tax_exemption_declaration` + `standard_tax_exemption_amount` + `deductions_before_tax_calculation` − report exemptions.

**Evidence** [income_tax_computation.py L448–494](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L448-L494) `IncomeTaxComputationReport.get_total_taxable_amount`; [income_tax_computation.py L179–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L179-L192) `IncomeTaxComputationReport.get_last_salary_slip`; [salary_slip.py L1077–1097](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1077-L1097) `SalarySlip.compute_income_tax_breakup`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-208"></a>

### H-PAY-RUN-TAX-208 · Slab evaluation context

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

To evaluate slab conditions, the report builds the formula context from one slip of the employee. It uses the latest submitted slip by start date inside the period, whatever its end date or company, loaded through the document cache. If there is none, it builds a new slip with the employee and assigned salary structure, a start date equal to the later of the period start and the joining date, the structure `payroll_frequency` and the derived end date, and processes it in normal (not preview) mode. It returns the slip allowed globals (`whitelisted_globals`) and the first of the two evaluation dictionaries, the one with actual amounts.

**Conditions**

- Called only for an employee with a slab identifier ([H-PAY-RUN-TAX-564](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-564)).

**Refused when**

- Any refusal raised while processing the new slip, for example a missing structure assignment, stops the whole report because no handler catches it.

**Edge cases**

- The new slip is given no company by the report.
- The second evaluation dictionary, holding unprorated default amounts, is discarded.

**Evidence** [income_tax_computation.py L530–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L530-L550) `IncomeTaxComputationReport.get_data_for_eval`; [income_tax_computation.py L179–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L179-L192) `IncomeTaxComputationReport.get_last_salary_slip`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L1381–1404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1381-L1404) `SalarySlip.get_data_for_eval`; [salary_slip.py L896–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L896-L918) `SalarySlip.set_salary_structure_assignment`

---

<a id="h-pay-run-tax-210"></a>

### H-PAY-RUN-TAX-210 · Deducted tax column

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Select enabled deduction components marked income tax or variable with taxable salary. If none exist omit the deducted column. Otherwise sum matching deduction amounts on submitted contained slips per employee. Add opening deducted tax only for employees with a grouped result. When no components qualify the helper returns an empty list. The grouped query imposes no company or total-exclusion predicate and uses raw detail amounts. An existing deducted tax key is preserved.

**Conditions**

- A qualifying component exists and submitted deductions match within the period.

**Edge cases**

- The sum uses raw slip detail amounts, so for slips in a foreign currency it is not in company currency.
- Rows flagged as excluded from totals are not filtered out.
- An employee with an opening `tax_deducted_till_date` but no matching deduction on any slip of the period gets no deducted value, so the opening amount is lost for that employee.
- When no component qualifies the column is omitted and payable tax of [H-PAY-RUN-TAX-211](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-211) equals applicable tax.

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

<a id="h-pay-run-tax-213"></a>

### H-PAY-RUN-TAX-213 · Income tax deduction lines

`report` · trigger `report:Income Tax Deductions` · applies to Income Tax Deductions · confidence high

The report lists one row per matching Salary Slip deduction detail whose component is marked `is_income_tax_component`, including disabled components and components of any type. If no component is marked, there are no rows. Slips must be submitted and readable by the user under the permission-checked slip query. Company, department and branch filters are applied when filled, and month and year are compared with the slip start date. Each row carries employee, employee name, component, detail amount, slip `gross_pay` and posting date.

**Conditions**

- Slip document status is 1 and passes the permission-checked slip list.
- The detail row belongs to the `deductions` table of a Salary Slip.

**Edge cases**

- Amounts and gross pay are raw slip values, not converted to company currency.
- Zero amounts and rows excluded from totals are listed.
- A slip with several matching details repeats its gross pay on each row, so summing that column over-counts.
- No ordering or row limit is set.

**Evidence** [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [income_tax_deductions.py L22–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L22-L63) `get_columns`; [income_tax_deductions.py L81–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L81-L89) `get_data`; [income_tax_deductions.py L99–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L99-L145) `get_income_tax_deductions`

**Tests cited** `TestIncomeTaxDeductions.test_report`, `TestIncomeTaxDeductions.test_report_shows_only_permitted_salary_slips`

---

<a id="h-pay-run-tax-214"></a>

### H-PAY-RUN-TAX-214 · Tax identifier column

`report` · trigger `report:Income Tax Deductions` · applies to Income Tax Deductions · India-specific · confidence high

The deduction report treats the run as Indian when the region of the company filter is India. The region is the country of that company; with no company filter the framework company flag is used if set, and otherwise the country flag or the system country. For an Indian run a PAN column is added and, when there is at least one deduction row, the `pan_number` of the listed employees is read in one unrestricted query and attached to each row. An employee without a number gets an empty value. Other regions add neither the column nor the value.

**Conditions**

- Region is India.
- The number lookup also needs at least one deduction row.

**Evidence** [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [income_tax_deductions.py L39–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L39-L42) `get_columns`; [income_tax_deductions.py L70–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L70-L96) `get_data`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`

**Tests cited** `TestIncomeTaxDeductions.test_report`

---

<a id="h-pay-run-tax-215"></a>

### H-PAY-RUN-TAX-215 · Payment mode columns

`report` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Payments Based On Payment Mode · confidence high

The report first collects the distinct `mode_of_payment` values of all submitted salary slips of the site, before any company, month or permission filtering. If there are none, it returns empty columns and data. Otherwise the columns are branch, one currency column per mode keyed by the mode value itself, and total, and the result also carries a null message, a chart and summary cards. A slip takes its mode from the salary mode of the employee when its salary structure is processed.

**Conditions**

- At least one submitted slip exists.

**Edge cases**

- A mode used only by another company or month still gets a column, possibly empty.
- Blank modes are not removed and no ordering is applied to the modes.

**Evidence** [salary_payments_based_on_payment_mode.py L14–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L24) `execute`; [salary_payments_based_on_payment_mode.py L27–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L27-L43) `get_columns`; [salary_payments_based_on_payment_mode.py L46–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L46-L55) `get_payment_modes`; [salary_slip.py L2378–2386](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2378-L2386) `SalarySlip.pull_emp_details`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-216"></a>

### H-PAY-RUN-TAX-216 · Net payroll by branch and mode

`calculation` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Payments Based On Payment Mode · confidence high

The payment mode report selects submitted salary slips that the user may read, narrowed by any filled department, branch, company and `mode_of_payment` filters and by the integer month and year of the slip start date. It sums `net_pay` and `gross_pay` grouped by branch and mode, without rounding or currency conversion. The net sum of each group becomes the cell of that branch and mode, and the gross sums of all groups are added into one overall gross figure. The rows are the distinct branches of the same slip population.

**Conditions**

- All populated filter predicates and slip permissions apply.

**Steps**

1. Build the filter clauses and the permission restriction.
2. Query the grouped sums.
3. Map branch to mode to net and accumulate gross.
4. Query the distinct branches under the same conditions.

**Edge cases**

- A branch value that is empty forms its own row.
- No ordering is applied to the branches.

**Formula**

Cell(branch, mode) = sum of `net_pay`. Overall gross = sum over groups of `gross_pay`.

**Evidence** [salary_payments_based_on_payment_mode.py L72–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L72-L106) `get_data`; [salary_payments_based_on_payment_mode.py L58–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L58-L69) `prepare_data`; [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`

---

<a id="h-pay-run-tax-217"></a>

### H-PAY-RUN-TAX-217 · Mode totals and chart

`calculation` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Payments Based On Payment Mode · confidence high

For each branch row only non-zero net cells are filled, including negative ones, and the row total is their sum. The total row sums the filled cells per mode and then the mode totals. When there is at least one branch row, the report appends the total row, an empty row and three lines for total gross pay, total deductions and total net pay, each value placed in the first mode column; it also builds green, red and blue summary cards labelled with the company currency. Total deductions is the overall gross minus the overall net, so it includes loan repayments as well as salary deductions.

**Conditions**

- At least one payment mode exists.
- Summary lines and cards need at least one branch row.

**Edge cases**

- The amounts are raw slip-currency sums even though the cards carry the company currency.
- The chart is a bar per mode built from the total row, so it is produced with zero bars when modes exist but no branch qualifies.
- No rounding is applied; the slip rounded totals are not used.

**Formula**

Total net = sum of mode totals. Total deductions = overall gross - total net.

**Evidence** [salary_payments_based_on_payment_mode.py L108–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L108-L136) `get_data`; [salary_payments_based_on_payment_mode.py L139–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L139-L148) `get_total_based_on_mode_of_payment`; [salary_payments_based_on_payment_mode.py L151–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L151-L174) `get_report_summary`; [salary_payments_based_on_payment_mode.py L177–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L177-L188) `get_chart`; [salary_payments_based_on_payment_mode.py L14–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L24) `execute`; [salary_payments_based_on_payment_mode.py L58–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L58-L69) `prepare_data`; [salary_payments_based_on_payment_mode.py L72–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L72-L106) `get_data`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`; [salary_slip.py L978–987](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L978-L987) `SalarySlip.set_net_pay`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-218"></a>

### H-PAY-RUN-TAX-218 · ECS pay destination

`report` · trigger `report:Salary Payments via ECS` · applies to Salary Payments via ECS · confidence high

The bank transfer report reads banking data from the Employee records the user is allowed to list, with no row limit, and keys them by the `employee` field. It then reads every submitted salary slip matching the filled department, branch and company filters and the integer month and year of the start date. Each row shows the current branch of the employee, the slip employee name and identifier, and the slip `gross_pay` and `net_pay` unchanged. When the current `salary_mode` of the employee is Bank, the bank name and account number are shown; otherwise only the account column is filled, with the salary mode. A filled `type` filter keeps only employees whose current salary mode equals it.

**Conditions**

- Submitted slip matches filters and optional employee salary mode.

**Refused when**

- If a matching slip belongs to an employee absent from the permitted employee list, the report fails with a lookup error on the missing entry, even when the `type` filter would have excluded that row. A user without read permission on Employee is refused by the list query itself.

**Edge cases**

- The slip query has no permission restriction, explicit ordering or limit.
- The `type` filter uses the employee record as it is now, not the mode stored on the slip.
- The amount columns take their currency from a `currency` key that rows never carry, and the amounts are raw slip-currency values.

**Evidence** [salary_payments_via_ecs.py L13–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L13-L17) `execute`; [salary_payments_via_ecs.py L20–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L20-L59) `get_columns`; [salary_payments_via_ecs.py L69–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L69-L84) `get_conditions`; [salary_payments_via_ecs.py L87–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L87-L149) `get_data`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`

---

<a id="h-pay-run-tax-219"></a>

### H-PAY-RUN-TAX-219 · Indian electronic transfer identifiers

`report` · trigger `report:Salary Payments via ECS` · applies to Salary Payments via ECS · India-specific · confidence high

When region resolves to India without a company argument, expose IFSC and MICR columns and load employee codes with empty values normalized to null. Only Bank salary mode populates those output fields. Without a company argument use the company flag and its cached country if available. Otherwise use the country flag or system country. The selected report company is not passed to this test.

**Conditions**

- Region is India and employee salary mode is Bank.

**Evidence** [salary_payments_via_ecs.py L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L60-L66) `get_columns`; [salary_payments_via_ecs.py L91–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L91-L109) `get_data`; [salary_payments_via_ecs.py L133–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L133-L140) `get_data`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`

---

<a id="h-pay-run-tax-221"></a>

### H-PAY-RUN-TAX-221 · Register slip selection

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

The salary register selects every field of Salary Slip and applies only the filters that are filled: `docstatus` (Draft, Submitted or Cancelled mapped to 0, 1 or 2), start date on or after `from_date`, end date on or before `to_date`, and equality on company, employee, department, designation and branch. The currency filter restricts slips only when the chosen currency differs from the company currency; choosing the company currency keeps slips of all currencies. The query has no permission condition, ordering, limit or offset. It returns a list of dictionaries, or an empty list.

**Conditions**

- Each filter applies only when its value is non-empty.
- Currency filtering also requires a currency different from the company currency.

**Refused when**

- A non-empty `docstatus` value other than the three exact, case-sensitive labels fails with a key lookup error before the query runs.

**Edge cases**

- An empty status, including a numeric zero, leaves all document statuses, cancelled ones included.
- Date bounds are inclusive, so slips that only partly overlap the range are excluded.

**Evidence** [salary_register.py L353–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L353-L387) `get_salary_slips`

**Tests cited** `TestSalaryRegister.test_employer_contributions_hidden_by_default`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-222"></a>

### H-PAY-RUN-TAX-222 · Discover register components

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Component columns come from the salary detail rows of the selected slips that have a non-zero `amount`. Earnings are processed first and then deductions, and a component name is listed only under the first of the two where it appears. When `show_employer_contributions` is on, employer contribution components are collected independently, so a name may also appear there. Names are sorted within each group.

**Conditions**

- Only nonzero details create columns. Contributions require `show_employer_contributions`.

**Edge cases**

- A component that appears as an earning on one slip and as a deduction on another gets only the earning column; its deduction amounts are in no component column of the register, though they remain in the total deduction.
- A component whose amounts are zero on every selected slip gets no column.

**Evidence** [salary_register.py L104–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L104-L108) `get_active_parentfields`; [salary_register.py L130–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L130-L146) `get_components_by_parentfield`; [salary_register.py L344–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L344-L350) `get_salary_components`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`; [salary_register.py L64–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L64-L69) `execute`

**Tests cited** `TestSalaryRegister.test_component_shared_across_parentfields`

---

<a id="h-pay-run-tax-223"></a>

### H-PAY-RUN-TAX-223 · Register column identifiers

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Each component column key is the component name in lower case with spaces and hyphens replaced by underscores. Employer contribution keys also get the prefix `employer_contribution_`. If a key was already given to an earlier component, an underscore and the number of keys used so far are appended, once. Earnings are keyed before deductions and contributions, and each key is remembered per child table and component name.

**Conditions**

- A previously used generated key receives the count suffix.

**Edge cases**

- The fixed column names are not reserved: a component whose key equals `gross_pay`, `net_pay` or `total_deduction` has its cell overwritten by the slip figure.

**Evidence** [salary_register.py L111–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L111-L127) `get_component_fieldnames`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`; [salary_register.py L64–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L64-L96) `execute`

**Tests cited** `TestSalaryRegister.test_scrubbed_names_do_not_clash_across_parentfields`

---

<a id="h-pay-run-tax-224"></a>

### H-PAY-RUN-TAX-224 · Register column sequence

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

The register columns appear in this order: salary slip link, employee link, employee name, date of joining, branch, department, designation, company, start date, end date, leave without pay, absent days and payment days; then one column per earning component, gross pay, one column per deduction component, loan repayment only when the `lending` application is installed, total deduction and net pay. Employer contribution columns and a total employer contribution column follow only when such components were found. A hidden currency column comes last. Money columns are of type currency, width 120, and take the currency of the row.

**Conditions**

- The loan column requires the `lending` application.
- The contribution total requires at least one contribution column.

**Edge cases**

- Component columns are labelled with the raw component name.
- The day columns are decimal numbers, not money.

**Evidence** [salary_register.py L160–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L160-L246) `get_columns`; [salary_register.py L248–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L248-L341) `get_columns`

**Tests cited** `TestSalaryRegister.test_employer_contributions_shown_with_filter`

---

<a id="h-pay-run-tax-225"></a>

### H-PAY-RUN-TAX-225 · Register column sizing

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

For nonnull branch, department, designation and unpaid leave values set zero based column positions 3, 4, 5 and 9 respectively to width 120. Those positions correspond to joining date, branch, department and end date. Column changes persist across rows.

**Conditions**

- Only nonnull triggering fields change widths.

**Evidence** [salary_register.py L149–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L149-L157) `update_column_width`; [salary_register.py L160–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L160-L246) `get_columns`

---

<a id="h-pay-run-tax-227"></a>

### H-PAY-RUN-TAX-227 · Register pay totals

`calculation` · trigger `report:Salary Register` · applies to Salary Register · confidence high

Every register row is labelled with the chosen currency, or else the company currency. Total deduction is the slip `total_deduction` plus `total_loan_repayment`. Only when the chosen currency equals the company currency are gross pay, that combined deduction and net pay multiplied by the slip `exchange_rate`; otherwise, including when no currency is chosen, the slip values are shown as stored. No rounding is applied.

**Conditions**

- Only explicit currency equality converts header amounts.

**Edge cases**

- A missing or zero `exchange_rate` turns the three converted figures into zero, unlike the component cells, which fall back to a rate of 1.
- The separate loan repayment column is never converted.
- With no currency chosen, foreign-currency slips show their own amounts under the company currency label.
- Gross pay minus total deduction equals net pay, so the loan repayment appears both in its own column and inside total deduction.

**Formula**

Total deduction = (`total_deduction` + `total_loan_repayment`) x rate, where rate is the slip exchange rate or 1 as above.

**Evidence** [salary_register.py L43–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L43-L60) `execute`; [salary_register.py L80–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L80-L101) `execute`; [salary_register.py L416–423](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L416-L423) `get_salary_slip_details`

**Tests cited** `TestSalaryRegister.test_employer_contributions_shown_with_filter`

---

<a id="h-pay-run-tax-228"></a>

### H-PAY-RUN-TAX-228 · Holiday assignment precedence

`defaulting` · trigger `called-by:get_employees_with_unmarked_attendance` · applies to Payroll Entry · confidence high

Holiday lists in effect are resolved for all employees together from submitted Holiday List Assignments of the employees and their companies. Each assignment applies from its `from_date` until the day before the next one of the same holder, clipped to the period. Employee ranges take priority and company ranges fill their gaps. Dates still uncovered take the latest assignment starting on or before the first uncovered day (employee first, then company), and failing that the earliest employee assignment, otherwise the earliest company assignment. Adjacent ranges with the same list are merged, and the attendance check then clips them to the employment window. Holiday rows of each list are counted within its inclusive range, weekly days off included, without removing duplicate dates. An employee with no list gets no holidays.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-239"></a>

### H-PAY-RUN-TAX-239 · Bulk Salary Structure Assignment · payroll payable account

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `payroll_payable_account` is optional. It refers to `Account`. Fetch its value from `.default_payroll_payable_account`.

**Edge cases**

- The fetch expression starts with a dot and names no source link field, so the value shown in the tool is the one the browser sets from the company default ([H-PAY-RUN-TAX-005](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-005)).

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L61–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L61-L67) `<module>`; [bulk_salary_structure_assignment.js L91–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L91-L95) `<module>`

---

<a id="h-pay-run-tax-240"></a>

### H-PAY-RUN-TAX-240 · Bulk Salary Structure Assignment · branch

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `branch` is optional. It refers to `Branch`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L68–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L68-L73) `<module>`

---

<a id="h-pay-run-tax-241"></a>

### H-PAY-RUN-TAX-241 · Bulk Salary Structure Assignment · department

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `department` is optional. It refers to `Department`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L74–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L74-L79) `<module>`

---

<a id="h-pay-run-tax-242"></a>

### H-PAY-RUN-TAX-242 · Bulk Salary Structure Assignment · designation

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `designation` is optional. It refers to `Designation`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L84–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L84-L89) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-243"></a>

### H-PAY-RUN-TAX-243 · Bulk Salary Structure Assignment · company

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `company` is required. It refers to `Company`. Fetch its value from `salary_structure.company`. It is read only.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L111–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L111-L119) `<module>`

---

<a id="h-pay-run-tax-244"></a>

### H-PAY-RUN-TAX-244 · Bulk Salary Structure Assignment · employment type

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `employment_type` is optional. It refers to `Employment Type`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L120–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L120-L125) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-245"></a>

### H-PAY-RUN-TAX-245 · Bulk Salary Structure Assignment · grade

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `grade` is optional. It refers to `Employee Grade`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L126–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L126-L131) `<module>`

---

<a id="h-pay-run-tax-246"></a>

### H-PAY-RUN-TAX-246 · Bulk Salary Structure Assignment · currency

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `currency` is optional. It refers to `Currency`. Fetch its value from `salary_structure.currency`. Show it when `salary_structure` is set. It is read only.

**Conditions**

- The display condition is met when `salary_structure` is set.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L138–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L138-L146) `<module>`

---

<a id="h-pay-run-tax-247"></a>

### H-PAY-RUN-TAX-247 · Employee Benefit Application lifecycle

`naming` · trigger `metadata` · applies to Employee Benefit Application · confidence high

Employee Benefit Application is a submittable document. The default naming expression is `HR-BEN-APP-.YY.-.MM.-.#####`. The definition enables import. The definition enables renaming. The definition enables change tracking. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used. Quick entry is enabled. The row layout is dynamic.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L1–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L1-L32) `<module>`; [employee_benefit_application.json L152–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L152-L232) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-248"></a>

### H-PAY-RUN-TAX-248 · Employee Benefit Application roles

`permission` · trigger `permission` · applies to Employee Benefit Application · confidence high

The Employee Benefit Application definition grants System Manager, HR Manager and HR User these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write. The Employee Benefit Application definition grants Employee these rights at the base permission level. They may create, delete, email, export, print, read, report, share and write.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L165–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L165-L232) `<module>`

---

<a id="h-pay-run-tax-249"></a>

### H-PAY-RUN-TAX-249 · Employee Benefit Application · employee

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the link field `employee` is required. It refers to `Employee`.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L33–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L33-L40) `<module>`

---

<a id="h-pay-run-tax-250"></a>

### H-PAY-RUN-TAX-250 · Employee Benefit Application · employee name

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L41–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L41-L47) `<module>`

---

<a id="h-pay-run-tax-251"></a>

### H-PAY-RUN-TAX-251 · Employee Benefit Application · max benefits

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the currency field `max_benefits` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L48–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L48-L54) `<module>`

---

<a id="h-pay-run-tax-252"></a>

### H-PAY-RUN-TAX-252 · Employee Benefit Application · remaining benefit

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the currency field `remaining_benefit` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L55–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L55-L61) `<module>`

---
