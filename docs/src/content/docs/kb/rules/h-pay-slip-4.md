---
title: "H-PAY-SLIP: rules 361 to 382"
description: "Rule catalogue for Salary structures, components and salary slip calculation, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Salary structures, components and salary slip calculation](/kb/payroll/h-pay-slip/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-slip-361"></a>

### H-PAY-SLIP-361 · List email access

`permission` · trigger `client` · applies to Salary Slip · confidence high

Expose bulk email only for Administrator, System Manager, HR Manager or HR User. Require selected records and confirmation before sending their names to the queue endpoint.

**Conditions**

- Expose bulk email only for Administrator, System Manager, HR Manager or HR User.
- Require selected records and confirmation before sending their names to the queue endpoint.

**Refused when**

- An empty selection prompts selection and skips the request.

**Evidence** [salary_slip_list.js L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_list.js#L1-L26) `<module>`

---

<a id="h-pay-slip-362"></a>

### H-PAY-SLIP-362 · Amendment precedence

`naming` · trigger `called-by:set_new_name` · applies to Additional Salary, Arrear, Payroll Correction, Salary Slip, Salary Structure, Salary Structure Assignment, Salary Withholding · confidence high

The naming routine runs the pre-naming hook and clears the name except for prompt naming, UUID naming or import. Automatic sequence and UUID handling return before the amendment check. For an `amended_from` link, use the document-specific action or global default. Default Naming assigns nothing at this step. Otherwise append a hyphen and one to a first predecessor, or replace an amended predecessor’s final hyphen segment with its integer value plus one, using zero if conversion fails. If the document now has a name, return before naming rules, controller naming, metadata, hash fallback and final name validation. Otherwise ordinary naming continues.

**Conditions**

- An amendment requires a predecessor and must reach the amendment branch.
- Only a non-default action generates a suffix.
- A name present after amendment handling causes early return.

**Settings**

- Amended Document Naming Settings action overrides Document Naming Settings `default_amend_naming`.

**Refused when**

- A supplied invalid UUID string is refused in the earlier UUID branch.

**Evidence** [salary_slip.py L87–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L87-L89) `SalarySlip.autoname`; [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [naming.py L564–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L581) `_set_amended_name`; [additional_salary.json L125–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L125-L134) `<module>`; [arrear.json L31–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L31-L39) `<module>`; [payroll_correction.json L36–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L36-L46) `<module>`; [salary_slip.json L366–378](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L366-L378) `<module>`; [salary_structure.json L228–239](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L228-L239) `<module>`; [salary_structure_assignment.json L146–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L146-L157) `<module>`; [salary_withholding.json L143–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L143-L154) `<module>`; [naming.py L142–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L142-L177) `set_new_name`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Audit** round 1: inaccurate, then corrected

---

<a id="h-pay-slip-363"></a>

### H-PAY-SLIP-363 · Field precision

`defaulting` · trigger `called-by:SalarySlip.set_precision_for_component_amounts` · applies to Salary Slip · confidence high

Cache precision by parent table or main document and field. For Currency, Float and Percent honor truthy explicit precision converted to integer. Otherwise use configured currency precision even zero for currency fields. If absent take number format precision, preferring the currency format when enabled and present. Other numeric types handled here use integer float precision or 3. Missing or unsupported fields return null.

**Conditions**

- For Currency, Float and Percent honor truthy explicit precision converted to integer.
- Otherwise use configured currency precision even zero for currency fields.
- If absent take number format precision, preferring the currency format when enabled and present.
- Missing or unsupported fields return null.

**Steps**

1. Cache precision by parent table or main document and field.
2. For Currency, Float and Percent honor truthy explicit precision converted to integer.
3. Otherwise use configured currency precision even zero for currency fields.
4. If absent take number format precision, preferring the currency format when enabled and present.
5. Other numeric types handled here use integer float precision or 3.
6. Missing or unsupported fields return null.

**Settings**

- System defaults `currency_precision` and `float_precision` set decimal places. System Settings `use_number_format_from_currency` enables a per-currency override of format.

**Evidence** [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `get_field_precision`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`

---

<a id="h-pay-slip-364"></a>

### H-PAY-SLIP-364 · Integer denominator

`defaulting` · trigger `called-by:SalarySlip.get_amount_based_on_payment_days` · applies to Salary Slip · confidence high

An integer conversion first tries direct conversion, then conversion through a floating number. Both truncate fractions toward zero. Null or failed conversion returns the supplied fallback, zero by default. Thus ordinary proration tests the truncated working count.

**Conditions**

- Both truncate fractions toward zero.
- Null or failed conversion returns the supplied fallback, zero by default.

**Steps**

1. An integer conversion first tries direct conversion, then conversion through a floating number.
2. Both truncate fractions toward zero.
3. Null or failed conversion returns the supplied fallback, zero by default.
4. Thus ordinary proration tests the truncated working count.

**Evidence** [salary_slip.py L2210–2225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2210-L2225) `SalarySlip.get_amount_based_on_payment_days`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="h-pay-slip-365"></a>

### H-PAY-SLIP-365 · Lending payment source

`validation` · trigger `on_submit` · applies to Salary Slip, Salary Slip Loan · confidence high

For the default Normal Repayment type, a supplied payroll payable turns on salary repayment when the payroll fields exist. A new salary repayment reads employee accounting policy. Use payroll payable for salary repayment and the ordinary payment account otherwise.

**Conditions**

- For the default Normal Repayment type, a supplied payroll payable turns on salary repayment when the payroll fields exist.
- Use payroll payable for salary repayment and the ordinary payment account otherwise.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` is reread on new salary repayments.

**Refused when**

- A salary repayment without payroll payable requires that account.
- Failure to resolve a payment account prevents posting.

**Evidence** [salary_slip_loan_utils.py L135–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L135-L155) `make_loan_repayment_entry`; [loan_repayment.py L885–894](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L885-L894) `LoanRepayment.set_missing_values`; [loan_repayment.py L2606–2630](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2606-L2630) `LoanRepayment.get_payment_account`; [loan_repayment.json L366–375](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L366-L375) `<module>`; [loan_repayment.py L2750–2785](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2750-L2785) `create_repayment_entry`

---

<a id="h-pay-slip-366"></a>

### H-PAY-SLIP-366 · Lending principal and interest

`posting` · trigger `on_submit, on_cancel` · applies to Salary Slip, Salary Slip Loan · confidence high

For normal salary repayment with loan accounting enabled, test allocated principal and interest separately for positivity after currency precision rounding, default 2. Debit payroll payable and credit loan for principal and interest receivable for interest using the paid amounts in both account and ledger currency fields. Use the repayment cost center, loan reference and posting date or current date on repost. Keep the applicant on credits and omit debit party for customer or disabled employee accounting. On cancellation reverse by repayment voucher at current date.

**Conditions**

- For normal salary repayment with loan accounting enabled, test allocated principal and interest separately for positivity after currency precision rounding, default 2.
- Debit payroll payable and credit loan for principal and interest receivable for interest using the paid amounts in both account and ledger currency fields.
- Use the repayment cost center, loan reference and posting date or current date on repost.
- Keep the applicant on credits and omit debit party for customer or disabled employee accounting.
- On cancellation reverse by repayment voucher at current date.

**Steps**

1. For normal salary repayment with loan accounting enabled, test allocated principal and interest separately for positivity after currency precision rounding, default 2.
2. Debit payroll payable and credit loan for principal and interest receivable for interest using the paid amounts in both account and ledger currency fields.
3. Use the repayment cost center, loan reference and posting date or current date on repost.
4. Keep the applicant on credits and omit debit party for customer or disabled employee accounting.
5. On cancellation reverse by repayment voucher at current date.

**Settings**

- The integer currency precision (`currency_precision`) defaults to 2 when falsy.
- The employee accounting flag controls party handling on salary-funded debits.

**Refused when**

- For the separate write-off interest branch a missing loan account is refused.
- Ordinary positive interest needs an interest receivable account.
- If payroll payable cannot be resolved for a salary repayment, posting requires a payment account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payroll payable | Loan account for principal and product interest receivable for interest | Use the respective positive allocations without local conversion. | Reverse the Loan Repayment voucher on the current date. |

**Evidence** [salary_slip_loan_utils.py L135–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L135-L155) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L162–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L162-L169) `cancel_loan_repayment_entry`; [loan_repayment.py L293–296](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L293-L296) `LoanRepayment.on_submit`; [loan_repayment.py L790–791](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L790-L791) `LoanRepayment.on_cancel`; [loan_repayment.py L2252–2278](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2252-L2278) `LoanRepayment.make_gl_entries`; [loan_repayment.py L2300–2312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2300-L2312) `LoanRepayment.get_gl_map`; [loan_repayment.py L2530–2585](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2530-L2585) `LoanRepayment.add_gl_entry`; [loan_repayment.py L2618–2621](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2618-L2621) `LoanRepayment.get_payment_account`; [loan_repayment.py L2279–2298](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2279-L2298) `LoanRepayment.get_gl_map`; [loan_repayment.py L2606–2629](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2606-L2629) `LoanRepayment.get_payment_account`; [loan_repayment.json L366–375](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L366-L375) `<module>`

**Tests cited** `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

---

<a id="h-pay-slip-367"></a>

### H-PAY-SLIP-367 · Branch payments

`report` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Slip · confidence high

Discover distinct payment modes on submitted slips before user filters. Without modes return empty columns and rows. For permitted submitted slips satisfying the optional filters group by branch and mode, summing net and gross. Show branch, a net column per mode omitting zero cells, and row total. Sum columns for mode totals and bar chart. With data add total row, spacer and gross, deductions and net summaries labelled in company currency without converting figures.

**Conditions**

- Discover distinct payment modes on submitted slips before user filters.
- Without modes return empty columns and rows.
- For permitted submitted slips satisfying the optional filters group by branch and mode, summing net and gross.
- Show branch, a net column per mode omitting zero cells, and row total.
- Sum columns for mode totals and bar chart.
- With data add total row, spacer and gross, deductions and net summaries labelled in company currency without converting figures.

**Formula**

deductions = total gross − total net

**Evidence** [utils.py L327–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L327-L344) `get_conditions`; [salary_payments_based_on_payment_mode.py L14–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L55) `get_columns`; [salary_payments_based_on_payment_mode.py L58–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L58-L148) `get_data`; [salary_payments_based_on_payment_mode.py L151–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L151-L188) `get_report_summary`

---

<a id="h-pay-slip-368"></a>

### H-PAY-SLIP-368 · Employee cost presentation

`report` · trigger `report:Employee CTC Break-up` · applies to Salary Structure Assignment · confidence high

Show component, type, formula or amount, cycle amount labelled by frequency, annual amount and cost percentage with hidden currency. Display earnings, deductions, tax, employer contributions, net then gross. Outside tax add abbreviation and show formula or fixed cycle amount with a dash for missing values. Include employee profile, structure, assignment date, slab and monetary summaries in assignment currency to 2 places.

**Conditions**

- Show component, type, formula or amount, cycle amount labelled by frequency, annual amount and cost percentage with hidden currency.
- Outside tax add abbreviation and show formula or fixed cycle amount with a dash for missing values.
- Include employee profile, structure, assignment date, slab and monetary summaries in assignment currency to 2 places.

**Formula**

cycle cost = round(annual cost ÷ multiplier, 2)

**Evidence** [salary_structure_assignment.js L76–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.js#L76-L91) `<module>`; [employee_ctc_break_up.py L66–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L66-L83) `SalaryBreakupReport.get_data`; [employee_ctc_break_up.py L162–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L162-L173) `SalaryBreakupReport.set_abbr_type_and_formula`; [employee_ctc_break_up.py L229–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L229-L321) `SalaryBreakupReport.get_columns`

**Audit** round 2: incomplete

---

<a id="h-pay-slip-369"></a>

### H-PAY-SLIP-369 · Employee cost visibility

`permission` · trigger `after_install` · applies to Employee, Salary Structure Assignment · confidence high

During installation HRMS sets the employee cost field (`ctc`) to permission level one. For HR Manager, HR User and Employee it requests creation of a missing custom permission at that level. Creation defaults to read access. HRMS explicitly enables write for both HR roles, leaving any existing Employee permission unchanged. Employee fields enter the assignment evaluation context.

**Conditions**

- The creation check uses document type, role and level.
- Only the two HR roles receive the explicit write update.

**Evidence** [salary_structure_assignment.py L438–440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L438-L440) `SalaryStructureAssignment._get_component_eval_context`; [utils.py L109–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L109-L115) `get_component_eval_context`; [setup.py L16–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L16-L31) `after_install`; [setup.py L147–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L147-L168) `restrict_employee_ctc`; [setup.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L9-L9) `<module>`; [permissions.py L721–758](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L721-L758) `add_permission`

**Tests cited** `TestEmployeeCTC.test_ctc_is_on_permission_level_1`

---

<a id="h-pay-slip-370"></a>

### H-PAY-SLIP-370 · Optional repayment fields

`data-model` · trigger `after_install, after_app_install, before_app_uninstall` · applies to Salary Slip · confidence high

If Lending is installed during HR setup or installed afterward add the loans table of Salary Slip Loan hidden in print and read-only company currency principal, interest and repayment totals defaulting to zero. Show the repayment section for a truthy total and the details section outside draft. Installing Lending also adds self-service permissions. Uninstalling it removes these custom fields and permissions.

**Conditions**

- If Lending is installed during HR setup or installed afterward add the loans table of Salary Slip Loan hidden in print and read-only company currency principal, interest and repayment totals defaulting to zero.
- Show the repayment section for a truthy total and the details section outside draft.

**Evidence** [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [setup.py L16–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L16-L20) `after_install`; [setup.py L171–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L171-L188) `before_app_uninstall`; [setup.py L786–788](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L786-L788) `create_salary_slip_loan_fields`; [setup.py L960–1016](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L960-L1016) `get_salary_slip_loan_fields`

---

<a id="h-pay-slip-371"></a>

### H-PAY-SLIP-371 · Salary repayment flags

`data-model` · trigger `schema` · applies to Loan, Loan Repayment, Salary Slip · confidence high

The Loan salary collection flag defaults off and is displayed for employee applicants. Loan Repayment also defaults the flag off. Enabling it displays and requires the payroll payable account. The hidden employee accounting flag defaults off and has an employee applicant display condition.

**Conditions**

- The Loan salary collection flag defaults off and is displayed for employee applicants.
- Enabling it displays and requires the payroll payable account.

**Evidence** [salary_slip_loan_utils.py L119–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L148) `make_loan_repayment_entry`; [setup.py L1017–1054](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L1017-L1054) `get_salary_slip_loan_fields`

---

<a id="h-pay-slip-372"></a>

### H-PAY-SLIP-372 · Withheld payment basis

`calculation` · trigger `called-by:PayrollEntry.make_bank_entry` · applies to Payroll Entry, Salary Withholding, Journal Entry · confidence high

After checking run write access and payment account, clear employee totals and read the employee accounting setting. Select submitted slips linked to this run and fully inside its dates, taking only Withheld slips for release and excluding them otherwise. Include details counted in totals or excluded from totals but included in accounts. For nonstatistical components add earnings and subtract deductions, also accumulating each category by employee when enabled. With Lending, subtract the last selected row’s repayment once per employee and record nonzero repayments by employee if the map is populated. Only a positive run balance creates a draft crediting the payment account and debiting payroll payable, split by employee when the map has entries. Only release writes the saved journal name to all selected cycles.

**Conditions**

- Payroll Entry write access and a payment account are required.
- Release selects Withheld slips only. Ordinary payment excludes them.
- Only a positive run balance after loans creates a draft.
- Only a populated employee map produces employee debits.
- The master statistical flag excludes a component from category sums.
- Lending must be installed for repayment processing.

**Steps**

1. Check permission and payment account before resetting employee totals.
2. Select the slip details and compute the run balance and optional employee balances.
3. Deduct loan repayments once per employee when Lending is installed.
4. Save a draft only for a positive balance, linking selected cycles only for release.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` enables per-employee accumulation and requires parties on the journal.

**Refused when**

- Lack of payroll write rights prevents payment creation.
- Missing payment account requires setting one on the payroll run.

**Porting notes**

- The detail query has no explicit ordering. Multiple slips for one employee can make the selected repayment order-dependent.

**Formula**

bank amount = eligible earnings − eligible deductions − loan repayments

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The draft debits payroll payable in total or by employee and cost center. | The draft credits the payment account once. | Use the payment account for the credit and employee debit conversions and the payable account for a combined debit. Round each account-currency line at journal debit precision. | The payment call only saves a draft. Cancellation of a submitted release clears the linked cycle journal and release flag and recomputes withholding status. |

**Evidence** [payroll_entry.py L1058–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1058-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [payroll_entry.py L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L32-L32) `<module>`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L527–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L527-L571) `PayrollEntry.get_payroll_cost_centers_for_employee`; [payroll_entry.py L1169–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1169-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L782–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L827) `PayrollEntry.make_journal_entry`; [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestSalaryWithholding.test_release_withheld_salaries.test_run_payroll_for_cycle`, `TestPayrollEntry.test_bank_entry_without_payment_account`, `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-slip-373"></a>

### H-PAY-SLIP-373 · Employee payment allocation

`posting` · trigger `called-by:PayrollEntry.make_bank_entry` · applies to Payroll Entry, Salary Withholding, Journal Entry · confidence high

With employee accounting enabled, accumulate nonstatistical earnings and deductions separately by employee and keep the first truthy structure. Subtract deductions and applicable loan repayments from earnings, defaulting missing amounts to zero. For a positive run skip zero employee balances but retain negative ones. Convert each balance using the payment account, multiplying by the run rate and using unit journal rate for company currency, otherwise retaining the amount and run rate. Cache allocations by employee from the newest submitted matching structure assignment effective by run end, indexing percentages by center. If empty, allocate 100 percent to the employee payroll center, then department center if available, then run center in order of preference. Debit payroll payable for each converted percentage share rounded at journal debit precision with employee party, run reference, dimensions, center and exchange rate. Save the draft against a single payment credit and link all selected cycles only for withheld release.

**Conditions**

- Payroll Entry write access and a payment account are required.
- Release selects Withheld slips only. Ordinary payment excludes them.
- Only a positive run balance after loans creates a draft.
- Only a populated employee map produces employee debits.
- The accounting option must be enabled for category accumulation.
- Only installed Lending contributes the last selected repayment per employee.
- A matching assignment must be submitted and effective by run end.
- Fallback applies only without an allocation.

**Steps**

1. Accumulate amounts by employee and category.
2. Calculate the net and convert each nonzero amount using payment account currency.
3. Resolve percentages and round each center debit independently.
4. Save the draft and update cycle references only for withheld release.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` enables per-employee accumulation and requires parties on the journal.

**Refused when**

- Lack of payroll write rights prevents payment creation.
- Missing payment account requires setting one on the payroll run.

**Formula**

Employee net = earnings − deductions − loan repayment. Center debit = round(converted employee net × percentage ÷ 100, journal debit precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | The draft debits payroll payable in total or by employee and cost center. | The draft credits the payment account once. | Use the payment account for the credit and employee debit conversions and the payable account for a combined debit. Round each account-currency line at journal debit precision. | The payment call only saves a draft. Cancellation of a submitted release clears the linked cycle journal and release flag and recomputes withholding status. |

**Evidence** [payroll_entry.py L1058–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1058-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [payroll_entry.py L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L32-L32) `<module>`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L16–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L16-L19) `if_lending_app_installed.wrapper`; [payroll_entry.py L516–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L516-L525) `PayrollEntry.set_employee_based_payroll_payable_entries`; [payroll_entry.py L527–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L527-L571) `PayrollEntry.get_payroll_cost_centers_for_employee`; [payroll_entry.py L1169–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1169-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`; [payroll_entry.py L1014–1031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1014-L1031) `PayrollEntry.get_amount_and_exchange_rate_for_journal_entry`; [payroll_entry.py L1008–1012](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1008-L1012) `PayrollEntry.update_accounting_dimensions`; [payroll_entry.py L782–827](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L782-L827) `PayrollEntry.make_journal_entry`; [salary_withholding.py L137–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L137-L145) `link_bank_entry_in_salary_withholdings`; [salary_withholding.py L148–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L148-L169) `update_salary_withholding_payment_status`; [hooks.py L204–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L204-L217) `<module>`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L172–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L172-L193) `_update_payment_status_in_payroll`

**Tests cited** `TestSalaryWithholding.test_release_withheld_salaries`, `TestPayrollEntry.test_employee_wise_bank_entry_with_cost_centers`, `TestPayrollEntry.test_skip_bank_entry_for_employees_with_zero_amount`

**Audit** round 1: incomplete, then corrected

---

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

<a id="h-pay-slip-375"></a>

### H-PAY-SLIP-375 · Inputs to the remaining period calculation

`defaulting` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

Only with a payroll period does the slip request period factors. It supplies the employee, slip start and end, payroll frequency, payroll period and cached joining and relieving dates. The helper fetches the dates together only when neither value was supplied. The slip keeps only the remaining factor and otherwise leaves it unchanged.

**Conditions**

- The slip needs a payroll period.
- The fallback employee lookup requires both employment dates to be falsy.

**Evidence** [salary_slip.py L928–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L928-L937) `SalarySlip.calculate_net_pay`; [salary_slip.py L102–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L102-L107) `SalarySlip.joining_date`; [salary_slip.py L110–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L110-L115) `SalarySlip.relieving_date`; [payroll_period.py L99–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L115) `get_period_factor`; [payroll_period.py L137–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L137-L137) `get_period_factor`

**Tests cited** `TestSalarySlip.test_tax_period_for_mid_month_payroll_period`, `TestSalarySlip.test_tax_in_relieving_month_when_tax_depends_on_payment_days`

---

<a id="h-pay-slip-376"></a>

### H-PAY-SLIP-376 · Month counting for net pay

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

The slip omits the payment-day dependence argument, whose default is zero. Thus Monthly uses calendar month differences even if components depend on payment days. For the remaining factor use slip start and the earlier of relief and period end. Other frequencies use inclusive days over that interval divided by inclusive slip days. The slip ignores the total factor.

**Conditions**

- A payroll period must exist.
- Only Monthly with day dependence off uses month counts.

**Formula**

Months equal 12 times the year difference plus the month difference, plus one when the ending day is at least the starting day. The day factor equals inclusive interval days divided by inclusive slip days.

**Evidence** [salary_slip.py L928–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L928-L937) `SalarySlip.calculate_net_pay`; [payroll_period.py L99–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L137) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`

**Tests cited** `TestSalarySlip.test_tax_period_for_mid_month_payroll_period`, `TestSalarySlip.test_tax_in_relieving_month_when_tax_depends_on_payment_days`

---

<a id="h-pay-slip-377"></a>

### H-PAY-SLIP-377 · Employer contributions stay outside take-home pay

`calculation` · trigger `called-by:SalarySlip.calculate_net_pay` · applies to Salary Slip · confidence high

The slip calculates structure employer contributions only when a structure exists and calls the regional contribution hook in either case. It normalizes contribution amounts at row precision along with the other tables. Only earnings enter gross and only deductions enter the deduction total. Employer contribution rows do not enter net pay.

**Conditions**

- A structure is required only for its own contribution pass.
- Rows excluded from totals do not enter the respective sums.

**Formula**

Net pay equals gross earnings less the deduction total and loan repayment.

**Evidence** [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L939–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L939-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L975–982](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L982) `SalarySlip.set_net_pay`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

**Tests cited** `TestSalarySlipEmployerContributions.test_employer_contributions_excluded_from_totals`

---

<a id="h-pay-slip-378"></a>

### H-PAY-SLIP-378 · Leave selection before day weighting

`defaulting` · trigger `called-by:SalarySlip.calculate_lwp_or_ppl_based_on_leave_application` · applies to Salary Slip · confidence high

Before walking working dates the slip builds one map over its full interval for this employee. It joins applications to leave types and requires submitted, approved leave with an empty or null slip link, an unpaid or partially paid type and inclusive overlap. It indexes the entire application span, even dates beyond the slip. The last returned application wins for a shared date without an explicit sort. Missing dates contribute nothing.

**Conditions**

- Preview bypasses leave processing.
- A configured payroll basis other than Attendance selects applications.
- The application must start by slip end and end on or after slip start.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.

**Evidence** [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`; [salary_slip.py L480–500](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L500) `SalarySlip.get_working_days_details`; [salary_slip.py L507–520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L507-L520) `SalarySlip.get_working_days_details`; [salary_slip.py L2667–2705](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2667-L2705) `get_lwp_or_ppl_for_date_range`; [salary_slip.py L758–775](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L758-L775) `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_leave_application`, `TestSalarySlip.test_partially_paid_leave_lwp_is_consistent_across_payroll_based_on`, `TestSalarySlip.test_payment_days_calculation_for_lwp_on_month_boundaries`, `TestSalarySlip.test_lwp_on_half_day_holiday`

---

<a id="h-pay-slip-379"></a>

### H-PAY-SLIP-379 · Normalize leave flags and paid fraction

`calculation` · trigger `called-by:SalarySlip.calculate_lwp_or_ppl_based_on_leave_application` · applies to Salary Slip · confidence high

For a mapped working date through relief that survives full-holiday exclusion, the slip converts the paid fraction to float after stripping commas in text. It converts each half-day and partial-pay flag to an integer, retrying via float if necessary. Null and failed conversions yield zero. A nonzero half-day flag requires the designated date or a single-date application. A nonzero partial-pay flag applies the unpaid share, with a falsy fraction leaving the weight unchanged.

**Conditions**

- Preview bypasses leave processing.
- A configured payroll basis other than Attendance selects applications.
- A mapped date must survive the relief and holiday checks.

**Settings**

- Payroll Settings `payroll_based_on` selects the calculation.

**Formula**

For partial pay the multiplier equals 1 minus the numeric paid fraction. Otherwise it equals 1.

**Evidence** [salary_slip.py L758–800](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L758-L800) `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L528–539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L539) `SalarySlip.get_working_days_details`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSalarySlip.test_payment_days_based_on_leave_application`, `TestSalarySlip.test_partially_paid_leave_lwp_is_consistent_across_payroll_based_on`, `TestSalarySlip.test_payment_days_calculation_for_lwp_on_month_boundaries`, `TestSalarySlip.test_lwp_on_half_day_holiday`

---

<a id="h-pay-slip-380"></a>

### H-PAY-SLIP-380 · Benefit balances for the current calculation

`calculation` · trigger `called-by:SalarySlip.get_current_period_employee_benefit_amounts` · applies to Salary Slip · confidence high

The slip fetches Employee Benefit Ledger rows for this employee, payroll period and requested components without a date or slip exclusion. Sum amounts separately for each component and transaction type. For each input benefit supply its own Accrual and Payout sums to the payout calculation. Either missing sum contributes zero.

**Conditions**

- The slip has a payroll period and a benefit parent with matching flexible accrual details.

**Formula**

Each balance equals the sum of matching transaction amounts for the component and type.

**Evidence** [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [salary_slip.py L1534–1535](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1534-L1535) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1546–1551](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1546-L1551) `SalarySlip.get_current_period_employee_benefit_amounts`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

**Audit** round 2: incomplete

---

<a id="h-pay-slip-381"></a>

### H-PAY-SLIP-381 · Replace each benefit amount in place

`calculation` · trigger `called-by:SalarySlip.get_current_period_employee_benefit_amounts` · applies to Salary Slip · confidence high

For each selected benefit, round the policy result to Employee Benefit Detail amount precision. If whole-unit rounding is enabled, round that result or zero again to whole units. Save the returned accrual flag and overwrite the amount on the original row, including zero and negative values.

**Conditions**

- The slip has a payroll period and a benefit parent with matching flexible accrual details.
- Whole-unit rounding requires the component option.

**Settings**

- Benefit `round_to_the_nearest_integer` adds integer rounding.

**Formula**

The stored amount is the precision-rounded policy result, rounded again to a whole unit only when requested.

**Evidence** [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L1535–1539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1535-L1539) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1549–1559](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1549-L1559) `SalarySlip.get_current_period_employee_benefit_amounts`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-slip-382"></a>

### H-PAY-SLIP-382 · Return priced benefits for staging

`integration` · trigger `called-by:SalarySlip.add_employee_benefits` · applies to Salary Slip · confidence high

After updating the input rows, the pricing routine returns the same benefit collection. The slip passes that collection to the staging routine only for a nonempty selection. Rows with nonpositive amounts remain in the returned collection but are skipped during staging, as are components whose master no longer indicates a flexible benefit.

**Conditions**

- The slip has a payroll period and a benefit parent with matching flexible accrual details.
- Staging requires a positive amount and a flexible component.

**Evidence** [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L1538–1539](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1538-L1539) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1549–1559](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1549-L1559) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1478–1486](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1478-L1486) `SalarySlip.add_current_period_employee_benefits`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---
