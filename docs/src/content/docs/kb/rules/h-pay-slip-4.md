---
title: "H-PAY-SLIP: rules 374 to 404"
description: "Rule catalogue for Salary structures, components and salary slip calculation, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Salary structures, components and salary slip calculation](/kb/payroll/h-pay-slip/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-slip-374"></a>

### H-PAY-SLIP-374 · Release journal instructions

`posting` · trigger `called-by:PayrollEntry.make_bank_entry` · applies to Payroll Entry, Salary Withholding, Journal Entry · confidence high

For a positive payment balance create a Cash Entry for a cash payment account and Bank Entry otherwise. Credit the payment account with bank account and run center. Debit payroll payable with the run reference, using the run center for a combined debit or one employee party line per center for each nonzero employee net. Apply run dimensions to each line. Convert the credit and employee amounts using payment account currency and a combined debit using payable currency. For company currency multiply by the run rate and use unit journal rate, otherwise retain amount and run rate. Round individual lines after any percentage allocation at journal debit precision. Include company currency and each currency consulted in the conversion list, flag multiple distinct currencies and save with run company and posting date bypassing journal permissions. Leave the journal in draft and link its name to selected cycles only for a release.

**Conditions**

- Payroll Entry write access and a payment account are required.
- Release selects Withheld slips only. Ordinary payment excludes them.
- Only a positive run balance after loans creates a draft.
- Only a populated employee map produces employee debits.
- Only a Cash account selects cash entry type.
- The employee setting determines the party waiver.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` enables per-employee accumulation and requires parties on the journal.

**Refused when**

- Lack of payroll write rights prevents payment creation.
- Missing payment account requires setting one on the payroll run.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The draft debits payroll payable in total or by employee and cost center. | The draft credits the payment account once. | Use the payment account for the credit and employee debit conversions and the payable account for a combined debit. Round each account-currency line at journal debit precision. | The payment call only saves a draft. Cancellation of a submitted release clears the linked cycle journal and release flag and recomputes withholding status. |

**Evidence** [payroll_entry.py L1058–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1058-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [payroll_entry.py L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L32-L32) `<module>`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L527–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L527-L571) `PayrollEntry.get_payroll_cost_centers_for_employee`; [payroll_entry.py L1169–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1169-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L782–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L827) `PayrollEntry.make_journal_entry`; [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`, `TestPayrollEntry.test_multi_currency_payroll_entry`, `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`

---

<a id="h-pay-slip-383"></a>

### H-PAY-SLIP-383 · Loan fields added to Salary Slip

`data-model` · trigger `called-by:after_app_install, after_install, after_app_install, before_app_uninstall` · applies to Salary Slip · confidence high

When the Lending application is present, custom fields are added to Salary Slip. A section `loan_repayment_sb_1` (shown when `total_loan_repayment` is truthy) follows `base_total_deduction` and holds the table `loans` of Salary Slip Loan rows, which is left out of print. A second section `loan_details_sb_1`, shown when the document status differs from 0, holds `total_principal_amount`, `total_interest_amount` and `total_loan_repayment`. These three are read-only Currency fields in the company default currency that default to 0. The same installation step also adds the Lending permissions for employee self-service, and uninstalling Lending removes both the fields and those permissions.

**Conditions**

- The Lending application is being installed, or is among the installed applications when the fields are created.

**Edge cases**

- Uninstalling the Lending application deletes these fields again.
- The three totals are declared in company currency, but net pay subtracts `total_loan_repayment` directly from the slip-currency gross and deductions.
- When the slip currency differs from the company currency the form tries to hide a section named `section_break_43`; the added loan sections have other names, so this call does not hide them.

**Evidence** [setup.py L960–1016](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L960-L1016) `get_salary_slip_loan_fields`; [setup.py L171–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L171-L178) `after_app_install`; [setup.py L181–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L181-L188) `before_app_uninstall`; [setup.py L786–788](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L786-L788) `create_salary_slip_loan_fields`; [salary_slip.json L456–461](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L456-L461) `<module>`; [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip_loan_utils.py L28–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L28-L31) `set_loan_repayment`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [setup.py L16–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L16-L20) `after_install`; [setup.py L171–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L171-L188) `before_app_uninstall`; [salary_slip.py L980–982](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L980-L982) `SalarySlip.set_net_pay`; [salary_slip.js L105–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L105-L142) `<module>`; [salary_slip.js L105–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L105-L142) `<module>`

---

<a id="h-pay-slip-384"></a>

### H-PAY-SLIP-384 · India component type on Salary Component

`data-model` · trigger `called-by:make_custom_fields` · applies to Salary Component · India-specific · confidence high

The India localisation adds a custom Select field `component_type` to Salary Component, placed after `description`. Its choices are blank, Provident Fund, Additional Provident Fund, Provident Fund Loan and Professional Tax. The field is shown only when the component `type` is Deduction.

**Edge cases**

- The localisation uninstall routine deletes the field.
- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019).

**Evidence** [setup.py L28–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L28-L41) `get_custom_fields`; [setup.py L11–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L11-L24) `<module>`; [salary_component.json L68–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L68-L121) `<module>`; [salary_component.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L14-L14) `<module>`

---

<a id="h-pay-slip-385"></a>

### H-PAY-SLIP-385 · Expression suggestions for conditions and formulas

`automation` · trigger `client` · applies to Salary Component, Salary Structure · confidence high

The browser builds suggestions for the `condition` and `formula` editors from the fields of Employee, Salary Structure, Salary Structure Assignment and Salary Slip that hold a value, from the abbreviations of the listed Salary Component records, and from the two names `base` and `variable`. Field suggestions carry score 8, abbreviations score 9 and `base` and `variable` score 10. On a component form they are attached to the form fields; for a structure detail row they are attached to that row's `condition` and `formula` cells. The list only assists typing and does not validate the expression.

**Open questions**

- The component list request sets no page length; whether the framework therefore returns only a first page of components was not established.

**Evidence** [payroll_utils.js L2–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/payroll_utils.js#L2-L56) `<module>`; [index.js L244–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L244-L258) `<module>`; [salary_structure.js L298–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.js#L298-L302) `<module>`; [salary_component.js L41–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L41-L43) `<module>`

---

<a id="h-pay-slip-386"></a>

### H-PAY-SLIP-386 · List structures that use a component

`integration` · trigger `api:hrms.payroll.doctype.salary_component.salary_component.SalaryComponent.get_structures_to_be_updated; called-by:SalaryComponent.update_salary_structures; client` · applies to Salary Component, Salary Structure · confidence high

To find the salary structures affected by a Salary Component, the system joins Salary Structure to Salary Detail on the parent name and returns the structure names whose rows use this component and whose `docstatus` is not 2, so drafts and submitted structures are included and cancelled ones are not. The form uses the list to confirm a condition or formula sync, and the sync uses it when no structures are supplied.

**Conditions**

- The call is made on a saved Salary Component.

**Edge cases**

- A structure that has several rows for the component is returned once per row.
- The query itself applies no permission or company filter.
- The query does not filter the component rows by parent type and does not ask for distinct names.

**Evidence** [salary_component.py L99–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L99-L110) `SalaryComponent.get_structures_to_be_updated`; [salary_component.py L118–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L118-L119) `SalaryComponent.update_salary_structures`; [salary_component.js L117–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.js#L117-L125) `<module>`

**Tests cited** `TestSalaryComponent.test_update_salary_structures`

---

<a id="h-pay-slip-387"></a>

### H-PAY-SLIP-387 · Generated Additional Salary block cancellation

`validation` · trigger `on_cancel` · applies to Arrear, Payroll Correction, Additional Salary · confidence high

Submitting an Arrear or a Payroll Correction creates submitted Additional Salary records that point back to it through `ref_doctype` and `ref_docname`, and neither cancel handler cancels them. After the handler runs, the framework refuses the cancellation while any submitted record still points to the document. The user must first cancel those Additional Salary records.

**Conditions**

- At least one generated Additional Salary is still submitted.
- The caller has not set the flag that ignores links.

**Refused when**

- The document is linked with a submitted Additional Salary, so it cannot be cancelled.

**Edge cases**

- A document that produced only benefit ledger entries has no such block.

**Evidence** [arrear.py L34–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L34-L35) `Arrear.on_cancel`; [arrear.py L423–429](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L423-L429) `Arrear.create_additional_salary`; [payroll_correction.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L53-L54) `PayrollCorrection.on_cancel`; [payroll_correction.py L211–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L211-L217) `PayrollCorrection.create_additional_salary`; [additional_salary.json L163–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L163-L169) `<module>`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [document.py L1924–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1924-L1930) `Document.check_no_back_links_exist`; [delete_doc.py L462–500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L462-L500) `get_dynamic_linked_docs`; [delete_doc.py L516–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L516-L523) `check_if_doc_is_dynamically_linked`; [delete_doc.py L534–539](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L534-L539) `raise_link_exists_exception`

---

<a id="h-pay-slip-388"></a>

### H-PAY-SLIP-388 · Load employee, day and structure details into a slip

`automation` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.SalarySlip.get_emp_and_working_day_details; validate (both pay tables empty); make_salary_slip_from_timesheet; client` · applies to Salary Slip · confidence high

When an employee is set, detail loading empties the earnings, deductions, employer contributions and (if present) loans tables. It derives dates from the frequency, checks them against employment, recalculates the day counts without a manual unpaid-leave override and chooses a salary structure. If one is found, the structure’s timesheet setting overwrites `salary_slip_based_on_timesheet`; in timesheet mode the timesheets and the wage row are loaded; then the structure is mapped onto the slip, which computes pay. Finally loan interest accrual and demand processing is requested, whether or not a structure was found. Without an employee nothing happens.

**Conditions**

- The slip has an employee.

**Steps**

1. Empty the pay and loan tables.
2. Derive and check dates, then count days.
3. Choose the structure.
4. Load timesheet pay when the structure requires it.
5. Map the structure onto the slip and compute.
6. Request loan interest processing.

**Edge cases**

- The form calls this when the employee, end date or timesheet flag changes.
- Loan processing runs after the pay computation that read the loan amounts; a later validation recomputes them.
- Loan processing does nothing unless Lending is installed and the employee has qualifying loans.

**Porting notes**

- The mapping step runs the structure processing again, so day counts are computed twice.

**Evidence** [salary_slip.py L357–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L357-L387) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L145–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L147) `SalarySlip.validate`; [salary_slip.py L2738–2738](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2738-L2738) `make_salary_slip_from_timesheet`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.js L256–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L256-L265) `<module>`; [salary_slip.js L223–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L223-L235) `<module>`; [salary_slip.js L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L56-L57) `<module>`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`; [salary_slip_loan_utils.py L89–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L89-L94) `process_loan_interest_accrual_and_demand`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`

**Tests cited** `TestSalarySlip.test_salary_slip_from_timesheet`, `TestSalarySlipEmployerContributions.test_employer_contributions_reset_on_reload`

---

<a id="h-pay-slip-389"></a>

### H-PAY-SLIP-389 · Write calculated tax to the deduction row

`state` · trigger `called-by:SalarySlip.add_tax_components` · applies to Salary Slip, Salary Detail · confidence high

For each ordinary tax candidate that was calculated, the slip writes the component's current tax amount, before any payment-day scaling, into the deductions table through the row updater. No zero-removal option is passed, so a zero tax still produces or updates a row. The amount also becomes the row's default amount with no increment, replacing earlier values on an existing unlinked row of the component, and the row is then adjusted for payment days like other components.

**Conditions**

- The candidate has a non-empty result entry.
- A tax overwrite from Additional Salary skips this write; the row already carries its amount.

**Evidence** [salary_slip.py L1746–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1746-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1741–1744](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1741-L1744) `SalarySlip.add_tax_components`; [salary_slip.py L1893–1916](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1893-L1916) `SalarySlip.update_component_row`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-390"></a>

### H-PAY-SLIP-390 · Reversed unpaid days must match corrections

`validation` · trigger `called-by:SalarySlip.get_working_days_details` · applies to Salary Slip, Payroll Correction · confidence high

When a strictly positive number of reversed unpaid days is passed into the working-day calculation, the system sums `days_to_reverse` over submitted Payroll Correction records of the employee whose referenced slip has exactly the same start and end dates, taking zero if none. If the passed number is not exactly equal to that sum the calculation is refused; otherwise the number is added to payment days.

**Conditions**

- Only for a supplied value above zero.
- The referenced slip's own document state is not tested.
- Reached from the arrear previews and from `make_salary_slip` when the caller passes `lwp_days_corrected`.

**Refused when**

- The reversed days differ from the total of submitted payroll corrections for the employee and period; the message states both figures, the employee and the dates.

**Edge cases**

- The comparison is exact, with no rounding tolerance.
- Payment days are not capped at total working days after the addition.
- The reversed days are added even when the preliminary payment days were set to zero.
- A preview calculation returns before this step, so nothing is checked or added.

**Evidence** [salary_slip.py L2755–2783](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2755-L2783) `verify_lwp_days_corrected`; [salary_slip.py L581–583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L581-L583) `SalarySlip.get_working_days_details`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L2370–2375](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2375) `SalarySlip.process_salary_structure`; [salary_structure.py L349–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L349-L368) `make_salary_slip`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-391"></a>

### H-PAY-SLIP-391 · Request bulk slip emailing

`permission` · trigger `api:hrms.payroll.doctype.salary_slip.salary_slip.enqueue_email_salary_slips, client` · applies to Salary Slip · confidence high

The bulk email call accepts only POST with a list of slip names or its JSON text, removes duplicates keeping first-seen order, and refuses more than 2500 distinct names. It then checks read permission on every slip, so one unreadable slip stops the whole request, queues one background job for all names and shows a notice pointing to the Email Queue. It tests neither the slips' document state nor the automatic-email setting. The slip list offers this action, after a confirmation, to users holding Administrator, System Manager, HR Manager or HR User roles.

**Refused when**

- More than 2500 distinct slips in one request is refused.
- Missing read permission on any listed slip is refused.

**Edge cases**

- The limit applies after removing duplicates; exactly 2500 is accepted.
- The role list limits only the menu item, not the server call.
- With no records selected in the list, the menu action only asks the user to select slips and sends no request.

**Evidence** [salary_slip.py L2790–2813](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2790-L2813) `enqueue_email_salary_slips`; [salary_slip_list.js L1–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_list.js#L1-L25) `<module>`; [salary_slip_list.js L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_list.js#L1-L26) `<module>`

---

<a id="h-pay-slip-392"></a>

### H-PAY-SLIP-392 · Recalculate after unpaid days are edited

`calculation` · trigger `api:process_salary_based_on_working_days, client` · applies to Salary Slip · confidence high

When a user changes `leave_without_pay` on a slip that has an employee and both dates, the client calls a slip method that recalculates working days using the slip's current value as the override and then recalculates net pay. A value of zero or empty is replaced by the figure computed from records; a different nonzero value is kept and a warning says it does not match the records named by `payroll_based_on`. The method itself does not save the slip or recompute year-to-date, month-to-date or leave details.

**Conditions**

- The client requires employee, start date and end date.

**Edge cases**

- Because zero counts as not supplied, a user cannot force zero unpaid days this way when records show some.

**Evidence** [salary_slip.py L2387–2390](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2387-L2390) `SalarySlip.process_salary_based_on_working_days`; [salary_slip.py L541–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L541-L550) `SalarySlip.get_working_days_details`; [salary_slip.js L237–247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L237-L247) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-393"></a>

### H-PAY-SLIP-393 · Server-created assignment defaults

`defaulting` · trigger `called-by:create_salary_structure_assignment, called-by:assign_salary_structure_for_employees, called-by:BulkSalaryStructureAssignment._bulk_assign_structure` · applies to Salary Structure Assignment · confidence high

An assignment created by the mass-assignment helper is given only employee, structure, company, currency, payable account, date, base, variable and tax slab. Its schema fills an empty base from the grade default base pay and an empty benefit ceiling from the structure. Benefit rows of the structure are not copied by server code; copying them is done only by the assignment form.

**Conditions**

- A fetch rule marked fill-if-empty applies only when the field is empty.

**Steps**

1. Set the listed fields on a new assignment.
2. Save and submit, letting the schema fetch rules fill empty fields.
3. Return the name of the new assignment.

**Settings**

- Employee Grade `default_base_pay`
- Salary Structure `max_benefits`

**Edge cases**

- With no benefit rows the benefit limit check returns at once, and the assignment can carry a ceiling without any benefit lines.

**Porting notes**

- Decide explicitly whether programmatic assignment should copy structure benefits.

**Evidence** [salary_structure.py L310–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L310-L320) `create_salary_structure_assignment`; [salary_structure_assignment.json L115–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L115-L122) `<module>`; [salary_structure_assignment.json L258–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L258-L265) `<module>`; [salary_structure_assignment.js L124–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L124-L137) `<module>`; [salary_structure.py L477–479](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L477-L479) `validate_max_benefit_for_flexible_benefit`; [salary_structure.py L310–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L310-L322) `create_salary_structure_assignment`; [bulk_salary_structure_assignment.py L87–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L87-L97) `BulkSalaryStructureAssignment._bulk_assign_structure`

**Tests cited** `TestSalaryStructure.test_employee_grade_defaults`, `TestSalaryStructure.test_salary_structures_assignment`

---

<a id="h-pay-slip-396"></a>

### H-PAY-SLIP-396 · Employees offered for slip preview

`permission` · trigger `api:hrms.payroll.doctype.salary_structure.salary_structure.get_employees` · applies to Salary Structure, Salary Structure Assignment · confidence high

The preview lookup lists the employees of submitted assignments for the given structure, using the permission-filtered list query. It refuses when the result is empty. Otherwise it returns each employee once, in no guaranteed order. It applies no date, company or employee status filter.

**Conditions**

- Only submitted assignments of the named structure are considered.

**Steps**

1. Query the permitted assignments.
2. Refuse an empty result.
3. Remove repeated employees.

**Refused when**

- With no visible submitted assignment the request is refused, asking for the structure to be assigned to an employee first.

**Edge cases**

- A user whose permissions hide every assignment receives the same refusal as for an unassigned structure.

**Evidence** [salary_structure.py L422–437](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L422-L437) `get_employees`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`

---

<a id="h-pay-slip-397"></a>

### H-PAY-SLIP-397 · Component search for structure rows

`permission` · trigger `api:hrms.payroll.doctype.salary_structure.salary_structure.get_salary_component` · applies to Salary Component, Salary Structure · confidence high

The component picker requires read access on Salary Component and, when a company filter is given, select access on that company. It left joins the company account rows and returns enabled components of the requested type whose search field or name contains the typed text. Offset and page size apply to the joined rows first; only then are rows kept that have no company or the requested company. Each result is name, account and company.

**Conditions**

- The company permission check runs only when a company is supplied.

**Steps**

1. Check permissions.
2. Query enabled components of the requested type with their account rows, paged.
3. Keep rows without a company and rows of the requested company.

**Refused when**

- Missing Salary Component read access refuses the search.
- Missing select access on the supplied company refuses the search.

**Edge cases**

- A component whose account rows all belong to other companies is not offered.
- A page can come back shorter than requested, or empty, although later pages hold matches.
- If no company filter is supplied and a row has a company, reading the missing filter key fails.
- No sort order is specified for the query.
- A component with several account rows is returned once per kept row.
- The search inputs are passed through the framework sanitising check for search queries before the method runs.

**Porting notes**

- Filter by company before paging.
- The browser sends lowercase component types, so matching the stored type relies on the case rules of the database collation.

**Evidence** [salary_structure.py L440–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L440-L474) `get_salary_component`; [salary_structure.py L439–444](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L439-L444) `get_salary_component`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-398"></a>

### H-PAY-SLIP-398 · Currency of the latest assignment

`defaulting` · trigger `api:hrms.payroll.doctype.salary_structure_assignment.salary_structure_assignment.get_employee_currency` · applies to Salary Structure Assignment, Employee · confidence high

The lookup requires read access on the employee and returns the currency of that employee's submitted assignment with the newest effective date. It applies no cut-off date, so an assignment that starts in the future wins. When no currency is found it refuses. Other payroll forms use it to set their currency.

**Conditions**

- Only submitted assignments are considered.

**Steps**

1. Check employee read access.
2. Take the currency of the newest submitted assignment.
3. Refuse when none is found.

**Refused when**

- Missing employee read access refuses the lookup.
- With no submitted assignment the request is refused until a salary structure is assigned.

**Evidence** [salary_structure_assignment.py L589–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L589-L605) `get_employee_currency`; [utils.py L872–885](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L872-L885) `validate_loan_repay_from_salary`; [salary_structure_assignment.py L590–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L590-L605) `get_employee_currency`

**Tests cited** `TestSalaryStructureAssignment.test_employee_currency_ignores_draft_and_cancelled_assignments`

---

<a id="h-pay-slip-399"></a>

### H-PAY-SLIP-399 · CTC solver fallback: bisect the base

`calculation` · trigger `called-by:solve_base_for_ctc` · applies to Salary Structure Assignment, Job Offer, Employee Promotion · confidence high

Once an upper bound reaching the target CTC has been found, the solver halves the interval between the lower and upper base amounts at most 60 times. Before each halving it stops if the interval width is less than or equal to the tolerance (0.01 by default, applied here to the width of the base interval, not to the CTC). At each step the midpoint is evaluated: if its CTC is strictly below the target the lower bound moves to the midpoint, otherwise the upper bound does. The result is the upper bound rounded to 2 decimals, together with the CTC evaluated again at that rounded base; the function does not check how close that CTC is to the target.

**Conditions**

- A bound reaching the target was found ([H-PAY-SLIP-122](/kb/rules/h-pay-slip-2/#h-pay-slip-122)).

**Steps**

1. Stop when upper minus lower is at most the tolerance, or after 60 halvings.
2. Evaluate CTC at (lower + upper) ÷ 2; move the lower bound there if it is below the target, else the upper bound.
3. Round the upper bound to 2 decimals and evaluate its CTC.

**Edge cases**

- When the formulas step (slabs, caps, conditions) so that the target cannot be produced, the result is the upper side of the step, so the returned CTC can exceed the target; callers compare and announce the adjusted figure.
- Because each evaluation rounds the base to 2 decimals first, midpoints closer than that precision give the same CTC.

**Porting notes**

- The solver leaves the in-memory assignment with the last evaluated base.

**Formula**

midpoint = (lower + upper) ÷ 2; result base = round(upper, 2)

**Evidence** [utils.py L247–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L247-L257) `_bisect_base_for_ctc`; [utils.py L181–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L184) `<module>`; [utils.py L187–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L187-L201) `solve_base_for_ctc`; [employee_promotion.py L58–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L58-L68) `EmployeePromotion.solve_revised_base_on_save`; [job_offer.py L314–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L314-L315) `compute_compensation`; [data.py L1123–1175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1175) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Tests cited** `TestEmployeePromotion.test_unreachable_revised_ctc_is_adjusted`, `TestJobOffer.test_unreachable_ctc_snaps_to_the_achievable_figure`

---

<a id="h-pay-slip-400"></a>

### H-PAY-SLIP-400 · CTC break-up: amounts of each row and of Gross Pay, CTC and take-home

`calculation` · trigger `called-by:get_breakup_rows` · applies to Job Offer, Employee Promotion · confidence high

Every break-up row carries a label, a per-cycle amount (`per_cycle`), a yearly amount equal to the unrounded per-cycle amount times the periods per year, the currency of the assignment and a flag marking summary rows. Component rows show the component name and its full-cycle default amount. Gross Pay is the assignment yearly gross (`annual_gross_earning`) divided by the periods; total CTC is the CTC passed by the caller divided by the periods; take-home is gross minus the sum of the non-statistical, non-zero deductions that are not flagged `do_not_include_in_total`. No income tax is computed or subtracted beyond what such a deduction row itself evaluates to, although the label says income tax applies, and the function applies no rounding precision of its own.

**Edge cases**

- The yearly gross was itself rounded to the field precision when the assignment computed it, so dividing it again can differ slightly from the sum of the rows.
- If the assignment has a zero base, its yearly gross and CTC are set to 0, while components with fixed amounts are still evaluated and listed.
- Employer contributions never reduce take-home.

**Formula**

gross = annual_gross_earning ÷ periods; take-home = gross − Σ included deductions; CTC per cycle = total_ctc ÷ periods; yearly = per_cycle × periods

**Evidence** [utils.py L288–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L288-L309) `get_breakup_rows`; [utils.py L274–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L274-L281) `get_breakup_rows.row`; [utils.py L283–286](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L283-L286) `get_breakup_rows.payable`; [salary_structure_assignment.py L318–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L318-L350) `SalaryStructureAssignment.calculate_ctc_and_gross`

**Tests cited** `TestJobOffer.test_take_home_nets_off_employee_deductions`, `TestJobOffer.test_take_home_ignores_deductions_not_included_in_total`, `TestEmployeePromotion.test_ctc_breakup_is_filled_from_revised_base`

---

<a id="h-pay-slip-401"></a>

### H-PAY-SLIP-401 · Payment-mode report: net pay by branch and mode

`calculation` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Slip · confidence high

Net pay (`net_pay`) and gross pay (`gross_pay`) of the selected slips are summed per combination of branch and payment mode. The report shows one row per distinct branch: each mode column holds that branch and mode net pay sum, the cell is left out when the sum is zero or absent, and the row total (`total`) is the sum of the cells shown. Gross pay is accumulated over every branch and mode group into one report-wide figure and is not shown per branch.

**Edge cases**

- Slips without a branch are grouped together in one row with no branch.
- Slip amounts are added as stored in each slip, with no currency conversion.

**Formula**

row total = Σ net pay over modes; report gross = Σ gross pay over all groups

**Evidence** [salary_payments_based_on_payment_mode.py L58–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L58-L69) `prepare_data`; [salary_payments_based_on_payment_mode.py L89–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L89-L119) `get_data`; [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`

---

<a id="h-pay-slip-402"></a>

### H-PAY-SLIP-402 · Payment-mode report: totals, summary rows, cards and chart

`report` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Slip · confidence high

Each mode column is totalled over the branch rows and the totals are added into the overall net pay. Total deductions is report gross pay minus that overall net pay, not a sum of slip deduction fields. Only when at least one branch row exists does the report append the total row, a blank row and three rows for total gross pay, total deductions and total net pay, whose figures all sit in the first payment-mode column, and also return three summary cards for the same figures labelled with the default currency of the filtered company. A bar chart shows the total of each payment mode and is built from the total row even when there are no branch rows.

**Edge cases**

- With no company filter the card currency is looked up for no company.
- The report screen bolds the first column of rows whose branch label contains the word Total.

**Formula**

total deductions = Σ gross pay − Σ net pay

**Evidence** [salary_payments_based_on_payment_mode.py L121–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L121-L136) `get_data`; [salary_payments_based_on_payment_mode.py L139–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L139-L148) `get_total_based_on_mode_of_payment`; [salary_payments_based_on_payment_mode.py L151–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L151-L174) `get_report_summary`; [salary_payments_based_on_payment_mode.py L177–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L177-L188) `get_chart`; [salary_payments_based_on_payment_mode.py L20–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L20-L24) `execute`; [salary_payments_based_on_payment_mode.js L5–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.js#L5-L18) `<module>`; [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`

---

<a id="h-pay-slip-403"></a>

### H-PAY-SLIP-403 · Payroll day-calculation settings for the salary slip form

`integration` · trigger `api:hrms.payroll.utils.get_payroll_settings_for_payment_days (client: Salary Slip form setup and validate)` · applies to Salary Slip, Payroll Settings · confidence high

A whitelisted method returns, from the cached Payroll Settings record, exactly four values: `payroll_based_on`, `consider_unmarked_attendance_as`, `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays`. It takes no arguments and performs no role or permission check of its own. The Salary Slip form calls it, only while the slip is a draft, to show the explanatory note on how payment days are calculated; the method changes nothing.

**Settings**

- Payroll Settings `payroll_based_on` (declared default Leave; options Leave or Attendance) is returned as stored.
- Payroll Settings `consider_unmarked_attendance_as` (Present or Absent) is returned as stored.
- Payroll Settings `include_holidays_in_total_working_days` and `consider_marked_attendance_on_holidays` (both default off) are returned as stored.

**Edge cases**

- The form note reports the holiday-attendance option as enabled only when both holiday settings are on (display rule [H-PAY-SLIP-358](/kb/rules/h-pay-slip-3/#h-pay-slip-358)).

**Evidence** [utils.py L312–324](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L312-L324) `get_payroll_settings_for_payment_days`; [document.py L4203–4220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4220) `get_cached_value`; [salary_slip.js L271–314](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L271-L314) `<module>`; [salary_slip.js L43–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.js#L43-L48) `<module>`; [payroll_settings.json L38–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L38-L57) `<module>`; [payroll_settings.json L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L96-L102) `<module>`; [payroll_settings.json L153–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L153-L159) `<module>`

---

<a id="h-pay-slip-404"></a>

### H-PAY-SLIP-404 · Year choices for salary report filters

`report` · trigger `api:hrms.payroll.utils.get_years (client: onload of the salary deduction report filters)` · applies to Salary Slip · confidence high

A whitelisted method lists the distinct years of the end date (`end_date`) of all Salary Slips, newest first, as one newline-separated text. It filters neither by document status nor by company, and performs no permission check of its own. If there are no slips it returns only the current year. The reports that share these filters (Salary Payments via ECS, Salary Payments Based On Payment Mode and Income Tax Deductions) use the list as the Year options and preselect the first, newest one.

**Edge cases**

- Draft and cancelled slips contribute years even though the reports may show nothing for them.

**Evidence** [utils.py L347–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L347-L360) `get_years`; [salary_slip_deductions_report_filters.js L51–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L51-L63) `<module>`; [salary_payments_via_ecs.js L5–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.js#L5-L8) `<module>`; [salary_payments_based_on_payment_mode.js L5–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.js#L5-L7) `<module>`; [income_tax_deductions.js L5–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.js#L5-L8) `<module>`

---
