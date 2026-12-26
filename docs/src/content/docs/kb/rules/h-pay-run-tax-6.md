---
title: "H-PAY-RUN-TAX: rules 623 to 642"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 6 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-run-tax-623"></a>

### H-PAY-RUN-TAX-623 · Journal checks that generated payroll rows must pass

`validation` · trigger `called-by:make_journal_entry (journal validate and before_submit)` · applies to Journal Entry, Payroll Entry · confidence high

The payroll journals go through the normal journal checks and get no round-off row. On saving, a row whose company-currency debit and credit are both zero is refused, so a generated row that rounds to zero stops the journal. On submission, total debit must equal total credit, so differences from independent rounding or conversion of rows stop it. On saving, a company-currency row gets rate 1, and a foreign-currency row whose rate is empty or exactly 1 can have it replaced by a looked-up rate. Company amounts are the rounded account-currency amount times the rate, rounded again.

**Refused when**

- Saving is refused when a row has neither a debit nor a credit after rounding.
- Submission is refused when total debit and total credit differ.

**Evidence** [payroll_entry.py L813–818](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L813-L818) `PayrollEntry.make_journal_entry`; [journal_entry.py L975–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L975-L988) `JournalEntry.validate_debit_credit_amount`; [journal_entry.py L212–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L212-L215) `JournalEntry.before_submit`; [journal_entry.py L1027–1055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1055) `JournalEntry.set_exchange_rate`

---

<a id="h-pay-run-tax-624"></a>

### H-PAY-RUN-TAX-624 · Large payroll journals are submitted in the background

`automation` · trigger `called-by:make_journal_entry` · applies to Journal Entry, Payroll Entry · confidence high

When a payroll journal that is to be submitted has more than 100 rows and the Journal Entry type is not itself configured to queue in the background, the submit call only queues the submission and returns. Payroll linking of the slips and the rest of the slip submission then carry on as if the journal were submitted, although it is still a draft until the queued job succeeds. This mostly affects employee-based accounting, which adds one payable row per employee.

**Conditions**

- The journal has more than 100 rows and submission was requested.

**Porting notes**

- A queued submission that later fails leaves slips linked to a draft journal; the payroll code does not check for this.

**Evidence** [journal_entry.py L197–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L197-L201) `JournalEntry.submit`; [payroll_entry.py L813–818](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L813-L818) `PayrollEntry.make_journal_entry`

---

<a id="h-pay-run-tax-625"></a>

### H-PAY-RUN-TAX-625 · Bank payment draft needs a reference before submission

`validation` · trigger `on_submit` · applies to Journal Entry · confidence high

The payroll payment draft is created without a reference number or reference date. When its voucher type is Bank Entry, submitting it is refused until both `cheque_no` and `cheque_date` are filled. A Cash Entry has no such requirement unless a reference date is given without a number.

**Refused when**

- Submitting a Bank Entry without reference number and date is refused.
- A reference date without a reference number is refused.

**Evidence** [journal_entry.py L683–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L683-L692) `JournalEntry.validate_cheque_info`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [payroll_entry.py L1250–1260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1250-L1260) `PayrollEntry.set_accounting_entries_for_bank_entry`

---

<a id="h-pay-run-tax-626"></a>

### H-PAY-RUN-TAX-626 · Payable rows without a party are allowed only for aggregate accounting

`posting` · trigger `called-by:make_journal_entry` · applies to Journal Entry, Payroll Entry · confidence high

A journal normally refuses a row on a Receivable or Payable account that has no party type and party. Payroll sets `party_not_required` on its journals exactly when employee-based accounting is off, which skips that refusal for the aggregate payroll payable row, and while building the ledger rows also sets a request-wide flag that makes the ledger entry skip its own party check. With employee-based accounting on, the relaxation is not set and the payable rows carry the Employee party.

**Refused when**

- Without the relaxation, a payable or receivable row lacking a party is refused.

**Evidence** [payroll_entry.py L801–805](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L801-L805) `PayrollEntry.make_journal_entry`; [journal_entry.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L643-L656) `JournalEntry.validate_party`; [journal_entry.py L1242–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1242-L1245) `JournalEntry.build_gl_map`; [gl_entry.py L134–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L134-L138) `<module>`

---

<a id="h-pay-run-tax-627"></a>

### H-PAY-RUN-TAX-627 · Slip emails during run submission

`automation` · trigger `called-by:submit_salary_slips_for_employees` · applies to Salary Slip, Payroll Entry · confidence high

The submission worker marks the request as coming from the run, so a slip does not email itself on submission. After the accrual booking it emails only the slips it submitted in this operation, and only when `email_salary_slip_to_employee` is on in Payroll Settings; slips that had been submitted by hand before are accrued but not emailed again. The emailing happens before the run is marked submitted and inside the same error handling, so an exception while preparing an email rolls back the slip submissions and journals and marks the run failed. A slip submitted outside a run emails itself when the same setting is on.

**Settings**

- Payroll Settings `email_salary_slip_to_employee` turns the emails on.

**Porting notes**

- Mail jobs already handed to the queue before the failure are not tied to the rollback by this code; whether they are still sent depends on the queue.

**Evidence** [payroll_entry.py L1817–1817](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1817-L1817) `submit_salary_slips_for_employees`; [payroll_entry.py L1839–1854](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1839-L1854) `submit_salary_slips_for_employees`; [payroll_entry.py L358–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L358-L361) `PayrollEntry.email_salary_slip`; [salary_slip.py L202–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L202-L207) `<module>`

---

<a id="h-pay-run-tax-628"></a>

### H-PAY-RUN-TAX-628 · Payroll run choices for journal references

`permission` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_payroll_entries_for_jv` · applies to Payroll Entry, Journal Entry · confidence high

When a journal account row references a Payroll Entry, the reference search offers only submitted payroll runs that the user may read, whose name contains the typed text and which no journal account row already references as a Payroll Entry. Results are ordered by name and paged. The method is externally callable and its search inputs are sanitised by the framework before use; it returns bare rows holding only the run name.

**Conditions**

- The journal row reference type is Payroll Entry.

**Steps**

1. Collect the reference names of all journal account rows of reference type Payroll Entry, without testing the journal status.
2. Query submitted payroll runs with record permissions applied, excluding those names, using the requested offset and page length.

**Edge cases**

- A draft or cancelled journal that still carries the reference keeps the run out of the list.
- Search field and extra filter arguments are accepted and ignored.

**Porting notes**

- Decide whether cancelled journals should release a payroll run for referencing again.

**Evidence** [payroll_entry.py L1862–1886](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1862-L1886) `get_payroll_entries_for_jv`; [journal_entry.js L36–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/journal_entry.js#L36-L40) `<module>`; [payroll_entry.py L1860–1886](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1860-L1886) `get_payroll_entries_for_jv`

**Tests cited** `TestPayrollEntry.test_get_payroll_entries_for_jv_filters_docstatus`

---

<a id="h-pay-run-tax-629"></a>

### H-PAY-RUN-TAX-629 · Payroll employee search guard and paging

`permission` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.employee_query` · applies to Payroll Entry, Employee · confidence high

The payroll employee search first requires Employee selection permission and then a payroll frequency in the filters. It searches by name or employee name only, replacing any other search field with name, and returns identifier and employee name pairs from the eligible employee list with the requested offset and page length. The method is externally callable with framework sanitising of the search inputs. The payroll frequency is required even for a timesheet-based run, and user permission restrictions on employees are applied to the picker results.

**Conditions**

- The caller has Employee select permission and supplies a payroll frequency.

**Refused when**

- A caller without Employee select permission is refused.
- A missing payroll frequency stops the search and asks for one to be selected.

**Edge cases**

- Eligible employees already paid for the exact run dates are removed after paging, so a page can hold fewer rows than requested.

**Evidence** [payroll_entry.py L1931–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1931-L1953) `employee_query`; [payroll_entry.py L1909–1926](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1909-L1926) `get_employee_list`; [payroll_entry.py L1889–1919](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1889-L1919) `get_employee_list`; [payroll_entry.py L1929–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1929-L1953) `employee_query`

**Tests cited** `TestPayrollEntry.test_employee_query_searches_only_permitted_employee_fields`

---

<a id="h-pay-run-tax-630"></a>

### H-PAY-RUN-TAX-630 · Mark withheld employees on the run

`defaulting` · trigger `filling the payroll employee list` · applies to Payroll Entry, Salary Withholding · confidence high

After filling the employee list of a payroll run, flag each listed employee as salary withheld when a submitted withholding cycle that has not been released has a start and end exactly equal to the run start and end dates. Matching requires the release flag (`is_salary_released`) to differ from 1. Only matches are flagged: the flag is not cleared on other rows. Neither the company nor the document status of the parent Salary Withholding record is checked separately, and no distinct, order or limit is requested.

**Conditions**

- The cycle start equals the run start, the cycle end equals the run end, the cycle is submitted and it is not released.

**Steps**

1. Look up matching cycles across all employees, or for one employee when given, returning either the requested single column or the employee, withholding and cycle identifiers.
2. Set the withheld flag on each listed employee found in the result.

**Edge cases**

- A cycle that only overlaps the run dates does not match.
- The lookup has no company filter and no explicit ordering.

**Evidence** [payroll_entry.py L1956–1986](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1956-L1986) `get_salary_withholdings`; [payroll_entry.py L265–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L265-L270) `PayrollEntry.update_employees_with_withheld_salaries`; [payroll_entry.py L264–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L264-L269) `PayrollEntry.update_employees_with_withheld_salaries`

---

<a id="h-pay-run-tax-632"></a>

### H-PAY-RUN-TAX-632 · Projected pay is not prorated

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence medium

Salary slips previewed for the tax computation report count every calendar day of their period as worked: total working days and payment days are both set to the number of days from start to end inclusive. Attendance, leave without pay and holiday handling are skipped. The projection therefore does not reduce pay for a relieving date that falls inside a previewed period.

**Conditions**

- The slip is processed with `for_preview` set.

**Open questions**

- Whether individual components still prorate by joining or relieving date inside amount calculation was not traced beyond the day counts.

**Formula**

Payment days = total working days = end date - start date + 1.

**Evidence** [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [income_tax_computation.py L171–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L171-L173) `IncomeTaxComputationReport.get_future_salary_slips`

---

<a id="h-pay-run-tax-633"></a>

### H-PAY-RUN-TAX-633 · Projection for employees without slips starts at period opening

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence medium

When an employee has no submitted slip in the period, the projection starts at the payroll period start date, not at the joining date. Each preview needs a submitted assignment of that structure effective on or before the actual start, which is the joining date only when joining falls inside the previewed period. For a new joiner whose assignment starts at joining, a first period that ends before the joining date finds no assignment, the preview fails silently and nothing at all is projected. If an assignment already covers the earlier dates, periods before joining are previewed too.

**Conditions**

- No submitted slip starts inside the payroll period.

**Edge cases**

- A failed projection leaves gross earnings at opening plus submitted amounts and, per [H-PAY-RUN-TAX-207](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-207), a zero taxable amount.

**Open questions**

- No test demonstrates the mid-period joiner case, and the outcome rests on the slip processing raising for a period before the assignment.

**Evidence** [income_tax_computation.py L148–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L148-L175) `IncomeTaxComputationReport.get_future_salary_slips`; [salary_slip.py L122–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L122-L126) `SalarySlip.actual_start_date`; [salary_slip.py L896–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L896-L918) `SalarySlip.set_salary_structure_assignment`

---

<a id="h-pay-run-tax-634"></a>

### H-PAY-RUN-TAX-634 · Tax computation report mixes currencies

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence medium

Gross earnings add `base_gross_pay` of submitted and previewed slips, but component exemptions and deducted tax add raw slip detail `amount` values. A preview is built without an exchange rate, so it keeps the field default of 1 and its `base_gross_pay` equals its slip-currency gross. For slips paid in a foreign currency the report therefore combines company-currency and slip-currency amounts.

**Edge cases**

- With a single currency throughout, the figures are consistent.

**Formula**

Preview base gross = gross pay x exchange rate, where the rate is the default 1.

**Evidence** [income_tax_computation.py L197–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L197-L214) `IncomeTaxComputationReport.get_gross_earnings`; [income_tax_computation.py L235–251](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L235-L251) `IncomeTaxComputationReport.get_tax_exempted_earnings_and_deductions`; [income_tax_computation.py L572–588](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L572-L588) `IncomeTaxComputationReport.get_total_deducted_tax`; [income_tax_computation.py L164–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L164-L172) `IncomeTaxComputationReport.get_future_salary_slips`; [salary_slip.json L447–455](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L447-L455) `<module>`; [salary_slip.py L921–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L921-L925) `SalarySlip.calculate_net_pay`

---

<a id="h-pay-run-tax-635"></a>

### H-PAY-RUN-TAX-635 · Non-taxable earnings are deducted twice from the report taxable amount

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence medium

The slip `annual_taxable_amount` already excludes non-taxable earnings: they are added into cost to company and then subtracted. The report restores the declaration, standard exemption and pre-tax deductions but not the non-taxable earnings, and then subtracts its `total_exemption`, which includes columns for enabled earning components that are not tax applicable. For an employee whose slab allows exemption and who has such earnings, the report taxable amount is therefore lower than the slip figure by those earnings a second time.

**Conditions**

- The slab allows tax exemption.
- The employee has earnings of enabled non-taxable components on submitted or previewed slips.

**Open questions**

- This follows from reading both code paths; the report tests seen use no non-taxable earning, so it is not demonstrated by a test. Decide whether to reproduce it or treat it as a defect.

**Formula**

Report taxable = slip annual taxable + declaration + standard + pre-tax deductions - report total exemption, where the last term again contains non-taxable earnings.

**Evidence** [salary_slip.py L1073–1097](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1073-L1097) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1115–1126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1115-L1126) `SalarySlip.compute_ctc`; [income_tax_computation.py L279–296](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L279-L296) `IncomeTaxComputationReport.get_tax_exempted_components`; [income_tax_computation.py L484–492](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L484-L492) `IncomeTaxComputationReport.get_total_taxable_amount`

---

<a id="h-pay-run-tax-636"></a>

### H-PAY-RUN-TAX-636 · Report rows are filtered by user permissions after the query

`permission` · trigger `report:Income Tax Computation, report:Income Tax Deductions, report:Salary Payments Based On Payment Mode, report:Salary Payments via ECS, report:Salary Register` · applies to Income Tax Computation, Income Tax Deductions, Salary Payments Based On Payment Mode, Salary Payments via ECS, Salary Register · confidence medium

After any of these reports returns, the framework filters its rows against the user permissions of the doctypes named by the report link columns, such as Employee, Branch or Department. A row is dropped when a value in one of those columns is an existing record outside the allowed set, and, once such permissions apply, also when the user has no level 0 read permission on Salary Slip beyond owner-only access. One exception keeps a row regardless: when the report has a column linking to Salary Slip and the row value in that column is a record shared with the user. Of these reports only Salary Register has such a column, so the exception does not apply to the others. Chart and summary cards are not filtered. This applies even where the report query itself has no permission condition.

**Conditions**

- The report returned rows and the user has permission restrictions on a linked doctype.

**Edge cases**

- Totals computed inside a report, such as the payment mode summary, still include amounts of hidden rows.
- The automatic total row of the salary register is computed after filtering.

**Open questions**

- The exact match conditions produced for each doctype come from the framework permission builder and were not traced further.

**Evidence** [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [salary_payments_based_on_payment_mode.py L14–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.py#L14-L24) `execute`; [salary_payments_via_ecs.py L115–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L115-L120) `get_data`; [salary_register.py L99–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L99-L101) `execute`; [income_tax_computation.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L13-L14) `execute`; [income_tax_computation.py L611–637](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L611-L637) `IncomeTaxComputationReport.get_fixed_columns`; [query_report.py L176–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L176-L184) `generate_report_result`; [query_report.py L1004–1048](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1004-L1048) `get_filtered_data`; [query_report.py L1088–1116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1088-L1116) `has_match`; [query_report.py L1129–1150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1129-L1150) `has_unrestricted_read_access`

---

<a id="h-pay-run-tax-637"></a>

### H-PAY-RUN-TAX-637 · Salary register automatic total row

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

The Salary Register report definition has `add_total_row` set, so when rows remain the framework appends one total row. It sums every currency and decimal column, including leave without pay, absent days, payment days, each component and the pay totals, ignoring cells that are zero or empty. Because the first column is a link, that cell reads Total.

**Conditions**

- The report returned at least one row after permission filtering.

**Edge cases**

- Amounts of slips in different currencies are added together as plain numbers.

**Evidence** [salary_register.py L99–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L99-L101) `execute`; [salary_register.py L169–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L169-L175) `get_columns`; [salary_register.json L1–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.json#L1-L10) `<module>`; [query_report.py L181–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L181-L184) `generate_report_result`; [query_report.py L899–934](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L899-L934) `add_total_row`

---

<a id="h-pay-run-tax-638"></a>

### H-PAY-RUN-TAX-638 · Shared filters of the monthly payroll reports

`defaulting` · trigger `client` · applies to Income Tax Deductions, Salary Payments Based On Payment Mode, Salary Payments via ECS · confidence high

These three reports share client filters: company (required, default the user default company), month (required, default the current month), year (required), department and branch. On load the client asks the server for the list of years, sets it as the year options and selects the first. The bank transfer report adds a `type` filter with the choices empty, Bank, Cash and Cheque. The month defaults to the current month with January as 1. The years offered are the distinct years of the end dates of all salary slips, newest first, regardless of status or company; when there are no slips the current year is offered. Department and branch are optional. The payment-mode report also shows the second column in bold on rows whose branch text contains Total.

**Porting notes**

- The reports copy the shared filter object shallowly, so they all hold the same filter list; appending the `type` selector for the bank transfer report can make it appear on the other two reports.

**Evidence** [salary_slip_deductions_report_filters.js L3–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L3-L45) `<module>`; [salary_slip_deductions_report_filters.js L46–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L46-L65) `<module>`; [salary_payments_via_ecs.js L5–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.js#L5-L15) `<module>`; [income_tax_deductions.js L5–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.js#L5-L8) `<module>`; [salary_payments_based_on_payment_mode.js L5–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.js#L5-L8) `<module>`; [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [salary_payments_based_on_payment_mode.js L5–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.js#L5-L17) `<module>`; [salary_slip_deductions_report_filters.js L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/salary_slip_deductions_report_filters.js#L1-L65) `<module>`; [utils.py L348–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L348-L360) `get_years`

---

<a id="h-pay-run-tax-639"></a>

### H-PAY-RUN-TAX-639 · Salary register filter defaults

`defaulting` · trigger `client` · applies to Salary Register · confidence high

The register screen requires a from date (default one month before today), a to date (default today) and a company (default the user default company). Currency defaults to the currency of the default company, document status to Submitted and `show_employer_contributions` to off. Document status can also be set to Draft or Cancelled, and filters for designation and branch are offered. Employee and department choices are limited to the chosen company, and changing the company clears the employee and refreshes. The employee overview can open the report preset with company, employee, a date range and Submitted status.

**Evidence** [salary_register.js L4–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.js#L4-L66) `<module>`; [salary_register.js L67–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.js#L67-L100) `<module>`; [employee_overview.js L783–793](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L783-L793) `<module>`; [salary_register.py L104–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L104-L108) `get_active_parentfields`; [salary_register.js L4–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.js#L4-L100) `<module>`

---

<a id="h-pay-run-tax-640"></a>

### H-PAY-RUN-TAX-640 · Salary register print layout

`report` · trigger `client` · applies to Salary Register · confidence medium

The printed salary register shows the letter head, the report name and the from and to dates, then a table of the printable columns without the first one (the salary slip identifier), followed by the print time. Currency cells are formatted without passing a row currency, dates in the user format, and empty values are left blank.

**Edge cases**

- A foreign-currency register prints its amounts with the default currency formatting.

**Evidence** [salary_register.html L1–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.html#L1-L42) `<module>`; [salary_register.py L161–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L161-L168) `get_columns`

---

<a id="h-pay-run-tax-641"></a>

### H-PAY-RUN-TAX-641 · Register component amount selection

`report` · trigger `called-by:execute, report:Salary Register` · applies to Salary Register · confidence high

For each component table it shows, the salary register reads once the Salary Detail rows whose parent is one of the selected salary slips and whose `parentfield` equals that table, joined to the slip to obtain its `exchange_rate`. The tables are `earnings` and `deductions`, plus the employer contribution table when `show_employer_contributions` is on. Rows are not filtered on amount, on exclusion from totals or on parent type, and no ordering or limit is applied. Document status is restricted only through the slip selection of [H-PAY-RUN-TAX-221](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-221).

**Conditions**

- At least one salary slip was selected.

**Settings**

- Report filter `show_employer_contributions` adds the employer contribution table.

**Edge cases**

- Rows flagged as excluded from totals still appear in their component cells, so component cells need not add up to the slip gross pay or total deduction.

**Evidence** [salary_register.py L398–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L398-L412) `get_salary_slip_details`; [salary_register.py L26–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L26-L38) `execute`; [salary_register.py L104–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L104-L108) `get_active_parentfields`

**Tests cited** `TestSalaryRegister.test_employer_contributions_shown_with_filter`

---

<a id="h-pay-run-tax-642"></a>

### H-PAY-RUN-TAX-642 · Register component amounts per slip and currency

`calculation` · trigger `called-by:execute, report:Salary Register` · applies to Salary Register · confidence high

The register totals the detail amounts per salary slip and component name, starting from zero, so several rows of the same component on one slip and table are added together. When the chosen report currency equals the company currency, each row amount is multiplied by the `exchange_rate` of its slip before adding, using 1 when the rate is missing or zero. Otherwise, the amounts are added as stored. A missing amount counts as zero and nothing is rounded. Only amounts whose component has a column are written into a row. Each row also carries the joining date of its employee under `data_of_joining`, read from a map of all employees, and empty when none is found. When there are employer contribution columns, `total_employer_contribution` is the sum of the contribution amounts of that slip. Which detail rows are read is stated in [H-PAY-RUN-TAX-641](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-641).

**Conditions**

- Conversion requires the chosen `currency` to equal `company_currency`.

**Edge cases**

- A slip with no row in the table has no entry, so its component cells are left out and its employer contribution total is zero.
- The fallback rate of 1 differs from the pay totals of [H-PAY-RUN-TAX-227](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-227), where a missing or zero rate gives zero.
- With no currency chosen, foreign-currency slips keep their own amounts.

**Formula**

Cell(slip, component) = sum over rows of `amount` x rate, with rate = `exchange_rate` or 1 when converting, and 1 otherwise.

**Evidence** [salary_register.py L414–425](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L414-L425) `get_salary_slip_details`; [salary_register.py L64–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L64-L78) `execute`; [salary_register.py L35–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L35-L78) `execute`; [salary_register.py L390–395](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L390-L395) `get_employee_doj_map`; [salary_register.py L398–425](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L398-L425) `get_salary_slip_details`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSalaryRegister.test_component_shared_across_parentfields`, `TestSalaryRegister.test_employer_contributions_shown_with_filter`, `TestSalaryRegister.test_scrubbed_names_do_not_clash_across_parentfields`

---
