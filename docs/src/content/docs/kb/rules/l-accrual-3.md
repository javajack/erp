---
title: "L-ACCRUAL: rules 241 to 360"
description: "Rule catalogue for Interest accrual, demands, restructuring, write-off and classification, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Interest accrual, demands, restructuring, write-off and classification](/kb/lending/l-accrual/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-accrual-241"></a>

### L-ACCRUAL-241 · Retiring the old schedule and handling NPA on restructure

`state` · trigger `called-by:apply_workflow` · applies to Loan, Loan Repayment Schedule · confidence high

The submitted Active schedules of the loan (and disbursement) that do not belong to this restructure are set to Restructured for a Normal Restructure and to Rescheduled for any other type. A Normal Restructure also sets the Loan `days_past_due` to 0.

**Evidence** [loan_restructure.py L680–705](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L680-L705) `LoanRestructure.restructure_loan`

**Tests cited** `TestLoanRestructure.test_non_npa_restructure_resets_dpd_without_watch_period`

---

<a id="l-accrual-242"></a>

### L-ACCRUAL-242 · Restructuring an NPA loan: customer NPA status and watch period

`state` · trigger `called-by:apply_workflow` · applies to Loan, Customer, Loan NPA Log · confidence high

If a Normal Restructure has `is_npa` set, NPA status 1 is propagated to the applicant as of the restructure date (only if the loan was not already marked: then linked loans, their logs and the Customer are updated), and a watch period end date of restructure date plus the Company `watch_period_post_loan_restructure_in_days` is written to all submitted Disbursed, Partially Disbursed or Active loans of the applicant.

**Settings**

- Company `watch_period_post_loan_restructure_in_days`.

**Evidence** [loan_restructure.py L666–678](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L666-L678) `LoanRestructure.restructure_loan`; [loan.py L1898–1915](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1898-L1915) `update_all_linked_loan_customer_npa_status`; [loan.py L1962–1969](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1962-L1969) `update_watch_period_date_for_all_loans`

**Tests cited** `TestLoanRestructure.test_npa_restructure_keeps_classification_same`, `TestLoanRestructure.test_npa_restructure_watch_period_resets_on_dpd`

---

<a id="l-accrual-243"></a>

### L-ACCRUAL-243 · Loan totals rewritten from the new schedule

`state` · trigger `called-by:apply_workflow` · applies to Loan, Loan Repayment Schedule · confidence high

For a Normal Restructure the Initiated schedule of the restructure is read and its `total_payment` and interest are summed over all rows. The Loan receives the new loan amount, new rate, the schedule instalment and frequency, these totals, zero total principal paid and total amount paid, the new period count as `repayment_periods` and that count plus completed tenure as `tenure_post_restructure`. No rounding is applied.

**Edge cases**

- The routine has a cancel mode that would restore old values from the document, but the only call shown passes no cancel flag.

**Evidence** [loan_restructure.py L770–789](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L770-L789) `LoanRestructure.update_totals`; [loan_restructure.py L798–813](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L798-L813) `LoanRestructure.update_totals`; [loan_restructure.py L311–313](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L311-L313) `LoanRestructure.apply_workflow`

**Tests cited** `TestLoanRestructure.test_normal_restructure_repayment_schedule_matches_new_tenure`

---

<a id="l-accrual-244"></a>

### L-ACCRUAL-244 · Security deposit allocation recorded

`state` · trigger `on_submit, on_update_after_submit, on_cancel` · applies to Loan Security Deposit · confidence medium

The first Loan Security Deposit found for the loan has its `allocated_amount` increased by adjusted principal plus adjusted interest plus adjusted unaccrued interest of the restructure, or decreased by the same on cancel. Without a deposit record nothing happens. The penalty portion is not included.

**Edge cases**

- The deposit lookup has no document status filter or ordering.
- Because principal overdue can be assigned to the adjusted principal at approval, the allocation may grow without any deposit having been applied.

**Evidence** [loan_restructure.py L324–352](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L324-L352) `LoanRestructure.update_security_deposit_amount`

---

<a id="l-accrual-245"></a>

### L-ACCRUAL-245 · Restructure count on the Loan

`state` · trigger `on_submit, on_update_after_submit, on_cancel` · applies to Loan · confidence high

For a Normal Restructure only, the Loan `loan_restructure_count` is set to the document `current_restructure_count` plus 1, and on cancel back to `current_restructure_count` itself.

**Evidence** [loan_restructure.py L354–362](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L354-L362) `LoanRestructure.update_restructure_count`

---

<a id="l-accrual-246"></a>

### L-ACCRUAL-246 · Cancel guard for an approved installment skip

`validation` · trigger `before_cancel` · applies to Loan Restructure · confidence high

Cancelling an Approved Installment Skip restructure first checks that it is the latest one: the restructure linked to the current Active schedule must be this document.

**Refused when**

- A later restructure exists; the user is told to cancel that one first.

**Evidence** [loan_restructure.py L384–386](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L384-L386) `LoanRestructure.before_cancel`; [loan_installment_skip_request.py L444–450](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L444-L450) `InstallmentSkip.validate_latest_installment_skip`

---

<a id="l-accrual-247"></a>

### L-ACCRUAL-247 · Effects of cancelling a restructure

`state` · trigger `on_cancel` · applies to Loan Restructure, Loan, Loan Repayment, Loan Repayment Schedule · confidence high

On cancel the schedule of the restructure is always cancelled or cleaned up. Only for an Approved restructure: the previous schedule and frequency are restored, all Loan Repayments linked to the restructure are cancelled, the restructure count is restored, the security deposit allocation is reversed (Normal Restructure) and skipped loan terms are restored (Installment Skip).

**Edge cases**

- The cited steps do not restore loan amount, rate, totals, days past due, NPA flag or watch period on the Loan.
- Linked repayments are selected without a document status filter.

**Evidence** [loan_restructure.py L388–399](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L388-L399) `LoanRestructure.on_cancel`; [loan_restructure.py L959–962](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L959-L962) `LoanRestructure.cancel_loan_adjustments`; [loan_restructure.js L5–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L5-L8) `<module>`

**Tests cited** `TestLoanRestructure.test_cancel_restructure_after_its_repayment_schedule_is_gone`

---

<a id="l-accrual-248"></a>

### L-ACCRUAL-248 · Cancelling the restructured repayment schedule

`state` · trigger `on_cancel` · applies to Loan Repayment Schedule, Loan Interest Accrual, Loan Demand · confidence high

The non-draft schedule of the restructure (submitted preferred over cancelled; filtered by disbursement) is located; if none, nothing is done. If it is already cancelled, its accruals and demands from its posting date are reversed here. Otherwise it is cancelled with link checks off and `reverse_interest_accruals` set, so its own cancellation reverses them.

**Evidence** [loan_restructure.py L425–456](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L425-L456) `LoanRestructure.cancel_repayment_schedule`

---

<a id="l-accrual-249"></a>

### L-ACCRUAL-249 · Restoring the previous schedule after cancel

`state` · trigger `on_cancel` · applies to Loan Repayment Schedule, Loan · confidence medium

The submitted schedule of the loan (and disbursement) with the latest posting date, then latest creation, is locked and set to Active, and its repayment frequency is copied to the Loan.

**Edge cases**

- If no submitted schedule exists the step fails.

**Open questions**

- The status of the chosen schedule is not checked, so a Rejected schedule with a later posting date would be picked.

**Evidence** [loan_restructure.py L458–473](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L458-L473) `LoanRestructure.update_totals_and_status`

---

<a id="l-accrual-250"></a>

### L-ACCRUAL-250 · Restructure form field enabling and overdue preview

`defaulting` · trigger `client` · applies to Loan Restructure · confidence high

On the form, the new instalment can be edited only for Repay Fixed Amount per Period and the new period count only for Repay Over Number of Periods. Choosing the loan or restructure date (when both are set) calls the amounts computation with a blank payment type and fills pending principal, total, principal, interest and penalty overdue, charges, unaccrued interest and deposit; the server recalculates them on validate.

**Evidence** [loan_restructure.js L10–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L10-L18) `<module>`; [loan_restructure.js L29–60](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L29-L60) `<module>`

---

<a id="l-accrual-251"></a>

### L-ACCRUAL-251 · Restructure approval gate for waivers, capitalisation and adjustments

`state` · trigger `on_submit, on_update_after_submit` · applies to Loan Restructure · confidence high

When an approved, submitted Loan Restructure applies its workflow, the interest, penalty and charge waivers and capitalisations, the principal adjustment default and the principal and interest adjustment repayments run only if the restructure carries a non-zero `unaccrued_interest` and its `restructure_type` is Normal Restructure. They run in that order and before the loan itself is restructured. If `unaccrued_interest` is empty or zero, none of them runs, even when waiver or capitalisation amounts are filled in.

**Conditions**

- `status` is Approved and the document is submitted
- `unaccrued_interest` is non-zero
- `restructure_type` is Normal Restructure

**Open questions**

- Whether skipping all the waivers when there is no unaccrued interest is intended.

**Evidence** [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-252"></a>

### L-ACCRUAL-252 · Capitalisation of overdue interest on restructure

`posting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Loan Repayment · confidence high

If the restructure has a non-zero `balance_interest_amount` and `treatment_of_normal_interest` is Capitalize, a Loan Repayment of type Interest Capitalization is created and submitted for that amount, dated (value date) on the `restructure_date` and linked to the restructure. Any other treatment creates nothing.

**Conditions**

- The restructure approval gate has passed

**Evidence** [loan_restructure.py L818–825](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L818-L825) `LoanRestructure.make_waiver_and_capitalization_for_interest`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-253"></a>

### L-ACCRUAL-253 · Waiver of overdue interest on restructure

`posting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Loan Repayment · confidence high

If `interest_waiver_amount` is non-zero, a Loan Repayment of type Interest Waiver for that amount is created and submitted on the `restructure_date`, linked to the restructure. It runs after the overdue interest capitalisation.

**Evidence** [loan_restructure.py L827–834](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L827-L834) `LoanRestructure.make_waiver_and_capitalization_for_interest`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-254"></a>

### L-ACCRUAL-254 · Capitalisation of unaccrued interest on restructure

`posting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Loan Repayment · confidence high

If `balance_unaccrued_interest` is non-zero and `unaccrued_interest_treatment` is Capitalize, a second Loan Repayment of type Interest Capitalization is created for the unaccrued amount on the `restructure_date`, linked to the restructure.

**Evidence** [loan_restructure.py L836–843](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L836-L843) `LoanRestructure.make_waiver_and_capitalization_for_interest`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-255"></a>

### L-ACCRUAL-255 · Waiver of unaccrued interest books a demand first

`posting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Loan Demand, Loan Repayment · confidence high

If `unaccrued_interest_waiver` is non-zero, the system first creates and submits a Loan Demand of type EMI, subtype Interest, for that amount dated on the `restructure_date`, and then creates an Interest Waiver repayment for the same amount linked to the restructure. The demand amount is rounded to the currency precision (system default, or 2) and no demand is created for an empty or zero amount. The demand is not linked to the restructure by this call.

**Porting notes**

- The cancellation path of the restructure reverses repayments linked to it; this code does not show the demand being cancelled.

**Evidence** [loan_restructure.py L845–860](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L845-L860) `LoanRestructure.make_waiver_and_capitalization_for_interest`; [loan_demand.py L540–563](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L540-L563) `create_loan_demand`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-256"></a>

### L-ACCRUAL-256 · Penal interest waiver and capitalisation on restructure

`posting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Loan Repayment · confidence high

A non-zero `penal_interest_waiver` creates a Loan Repayment of type Penalty Waiver for that amount. Then, if `balance_penalty_amount` is non-zero and `treatment_of_penal_interest` is Capitalize, a Penalty Capitalization repayment is created for the balance. Both are dated on the `restructure_date` and linked to the restructure.

**Evidence** [loan_restructure.py L862–879](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L862-L879) `LoanRestructure.make_waiver_and_capitalization_for_penalty`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-257"></a>

### L-ACCRUAL-257 · Charge waivers and capitalisation per restructure charge row

`posting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Loan Repayment · confidence high

For every row of `loan_restructure_charges` that is not a post restructure charge, a positive `charges_waiver_amount` creates a Charges Waiver repayment, and a positive `capitalize_amount` creates a Charges Capitalization repayment only when the row `treatment_of_other_charges` is Capitalize. Each repayment is dated on the `restructure_date`, linked to the restructure and carries one payable charge row with the row charge and the amount. Rows flagged `is_post_restructure_charge` are skipped, as are zero, negative or missing amounts.

**Evidence** [loan_restructure.py L881–903](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L881-L903) `LoanRestructure.make_waiver_and_capitalization_for_charges`; [loan_restructure.py L989–1000](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L989-L1000) `create_loan_repayment`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-258"></a>

### L-ACCRUAL-258 · Default principal adjustment from overdue principal

`defaulting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure · confidence high

If `principal_overdue` is greater than zero and `principal_adjusted` is exactly zero or empty, the restructure sets `principal_adjusted` to the overdue principal. A user-entered non-zero adjustment is kept. The value is assigned on the document in memory just before the adjustment repayments are made.

**Open questions**

- Whether the assigned value is persisted depends on later code outside these lines.

**Evidence** [loan_restructure.py L905–907](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L905-L907) `LoanRestructure.set_principal_adjustment_on_restructure`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-259"></a>

### L-ACCRUAL-259 · Post restructure charges are selected from charge rows

`calculation` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure · confidence high

For an approved Normal Restructure (independently of unaccrued interest), after the loan is restructured the system collects the charge rows flagged `is_post_restructure_charge` whose `restructure_charge_amount` is greater than zero, taking each charge and amount. If the list is empty nothing is invoiced or repaid.

**Evidence** [loan_restructure.py L914–920](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L914-L920) `LoanRestructure.make_post_restructure_charge_demands`; [loan_restructure.py L309–312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L309-L312) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-260"></a>

### L-ACCRUAL-260 · Sales invoice for post restructure charges and their capitalisation

`integration` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Sales Invoice, Loan Repayment · confidence high

The collected post restructure charges are raised on one Sales Invoice for the restructure, dated with the `restructure_date`, with the customer set only when `applicant_type` is Customer (otherwise no customer is passed). If an invoice is returned, a Charges Capitalization repayment is created on the `restructure_date` for the invoice grand total, linked to the restructure, with one payable charge row per collected charge carrying that charge and its amount.

**Edge cases**

- Row amounts exclude tax while the capitalised figure is the invoice grand total.

**Open questions**

- A non-customer applicant leaves the invoice without a customer; whether the invoice then fails validation is decided by the framework.

**Evidence** [loan_restructure.py L920–938](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L920-L938) `LoanRestructure.make_post_restructure_charge_demands`; [loan_restructure.py L989–995](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L989-L995) `create_loan_repayment`

---

<a id="l-accrual-261"></a>

### L-ACCRUAL-261 · How the restructure charge invoice is built

`posting` · trigger `called-by:make_sales_invoice_for_charge` · applies to Sales Invoice · confidence high

The charge invoice is for the given customer and loan, links back to the restructure through `loan_restructure`, has posting date today, value date and due date equal to the restructure date, conversion rate 1, and is recorded against the Loan. Each charge becomes one line with quantity 1 at the charge amount; the income account is the one of the loan product charge of that type, else the item default income account of the company. Default payment terms templates are ignored; the invoice is saved and submitted. The debit account is overridden only for disbursement invoices, not here.

**Evidence** [loan_disbursement.py L914–958](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L914-L958) `make_sales_invoice_for_charge`; [loan_restructure.py L921–929](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L921-L929) `LoanRestructure.make_post_restructure_charge_demands`

---

<a id="l-accrual-262"></a>

### L-ACCRUAL-262 · Principal and interest adjustment repayments on restructure

`posting` · trigger `called-by:LoanRestructure.apply_workflow` · applies to Loan Restructure, Loan Repayment · confidence high

A non-zero `principal_adjusted` creates a Loan Repayment of type Principal Capitalization, and then a non-zero `adjusted_interest_amount` creates one of type Interest Adjustment. Both are dated on the `restructure_date` and linked to the restructure.

**Evidence** [loan_restructure.py L940–957](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L940-L957) `LoanRestructure.make_loan_repayment_for_adjustment`; [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

---

<a id="l-accrual-263"></a>

### L-ACCRUAL-263 · A restructure principal capitalisation posts no repayment ledger entry

`posting` · trigger `on_submit, on_cancel` · applies to Loan Repayment · confidence high

A Loan Repayment of type Principal Capitalization that carries a `loan_restructure` link returns from ledger posting immediately, so it creates and reverses no general ledger entries of its own.

**Evidence** [loan_repayment.py L2249–2250](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2249-L2250) `LoanRepayment.make_gl_entries`; [loan_restructure.py L942–948](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L942-L948) `LoanRestructure.make_loan_repayment_for_adjustment`

---

<a id="l-accrual-264"></a>

### L-ACCRUAL-264 · Cancelling a restructure cancels its linked repayments

`state` · trigger `on_cancel` · applies to Loan Restructure, Loan Repayment · confidence high

When an Approved Loan Restructure is cancelled, after the loan totals and status are restored, every Loan Repayment whose `loan_restructure` is this restructure is loaded and cancelled one by one. The query does not filter by document status, so a linked repayment that is already cancelled or still draft is also passed to cancel.

**Open questions**

- Cancelling a draft or cancelled repayment would be refused by the framework; whether such rows can exist was not established.

**Evidence** [loan_restructure.py L959–962](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L959-L962) `LoanRestructure.cancel_loan_adjustments`; [loan_restructure.py L388–392](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L388-L392) `LoanRestructure.on_cancel`

---

<a id="l-accrual-265"></a>

### L-ACCRUAL-265 · Loan Repayment created by another process

`defaulting` · trigger `called-by:create_loan_repayment` · applies to Loan Repayment · confidence high

System-generated repayments are built with: the loan in `against_loan`, `offset_based_on_npa` set to 1, the value date, the repayment type, the amount in `amount_paid`, and the optional links `loan_adjustment`, `loan_restructure`, `payment_account`, `loan_disbursement` and the flag `is_write_off_waiver` (0 unless passed). The document is inserted already submitted so validation runs once, and is returned. Callers are restructure approval, Loan Adjustment submission, write-off waivers and several Loan Repayment paths.

**Porting notes**

- Saving and then submitting would run validation and write child rows twice; the port must create in one step.

**Evidence** [loan_restructure.py L977–1005](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L977-L1005) `create_loan_repayment`; [loan_adjustment.py L94–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L94-L105) `LoanAdjustment.on_submit`; [loan_write_off.py L312–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L312-L320) `make_loan_waivers`; [loan_repayment.py L2241–2247](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2241-L2247) `LoanRepayment.make_gl_entries`

---

<a id="l-accrual-266"></a>

### L-ACCRUAL-266 · Charge breakdown on system-created repayments

`defaulting` · trigger `called-by:create_loan_repayment` · applies to Loan Repayment · confidence high

Payable charge rows are added only when a charge code is supplied and the amount is greater than zero. A list of charges adds one row per entry with its own charge and amount; a single code adds one row with the whole repayment amount.

**Evidence** [loan_restructure.py L989–1000](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L989-L1000) `create_loan_repayment`

---

<a id="l-accrual-267"></a>

### L-ACCRUAL-267 · Draft restructure created or refreshed for a part prepayment

`automation` · trigger `called-by:create_update_loan_reschedule` · applies to Loan Repayment, Loan Restructure · confidence high

For an Advance Payment or Pre Payment the system keeps one draft Loan Restructure per repayment: if a draft restructure with this `loan_repayment` exists it is loaded, otherwise a new one is started with that link. Its fields are overwritten with freshly computed restructure details, with the repayment principal paid as `principal_adjusted` and the unbooked interest paid as the allocated interest, and it is saved (not submitted). It runs when a repayment is updated when the principal paid is below the pending principal and the amount paid exceeds the payable amount, again on submission, and during a repayment repost.

**Edge cases**

- The load by `loan_repayment` after the draft check does not itself filter on draft status.

**Evidence** [loan_restructure.py L1017–1034](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L1017-L1034) `create_update_loan_reschedule`; [loan_repayment.py L178–188](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L178-L188) `LoanRepayment.on_update`; [loan_repayment.py L258–269](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L258-L269) `LoanRepayment.on_submit`; [loan_repayment_repost.py L445–456](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L445-L456) `LoanRepaymentRepost.trigger_on_submit_events`

---

<a id="l-accrual-268"></a>

### L-ACCRUAL-268 · Fields of a prepayment restructure

`defaulting` · trigger `called-by:create_update_loan_reschedule` · applies to Loan Restructure · confidence high

The restructure records the loan, `restructure_type` equal to the repayment type, `restructure_date` equal to the value date passed, the repayment start date and moratorium end date derived from the active schedule, `principal_adjusted`, the allocated interest in `adjusted_unaccrued_interest`, and the disbursement if any.

**Evidence** [loan_restructure.py L1037–1074](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L1037-L1074) `get_restructure_details`

---

<a id="l-accrual-269"></a>

### L-ACCRUAL-269 · Reduce EMI versus reduce tenure on advance payment

`calculation` · trigger `called-by:get_restructure_details` · applies to Loan Restructure · confidence high

When the repayment type is Advance Payment, the loan product handling is Reduce EMI, and principal adjusted plus allocated interest is at least the current monthly repayment amount, the new method is Repay Over Number of Periods with the period count taken from the current schedule (so the instalment is recomputed). In every other case, including all Pre Payments, the method is Repay Fixed Amount per Period with the current monthly amount and the same period count.

**Settings**

- Loan Product.`advance_payment_handling`

**Formula**

paid = principal_adjusted + allocated_interest; reduce EMI when paid &gt;= monthly_repayment_amount

**Evidence** [loan_restructure.py L1037–1074](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L1037-L1074) `get_restructure_details`

---

<a id="l-accrual-270"></a>

### L-ACCRUAL-270 · Advance payment handling defaults to Reduce Tenure

`defaulting` · trigger `called-by:get_restructure_details` · applies to Loan Product · confidence high

The handling is read from the loan product of the loan (`advance_payment_handling`); when it is empty it is Reduce Tenure.

**Settings**

- Loan Product.`advance_payment_handling`

**Evidence** [loan_restructure.py L1077–1081](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L1077-L1081) `get_advance_payment_handling`

---

<a id="l-accrual-271"></a>

### L-ACCRUAL-271 · Schedule used to derive prepayment restructure terms

`calculation` · trigger `called-by:get_restructure_details` · applies to Loan Repayment Schedule · confidence high

The terms come from the submitted, Active repayment schedule of the loan (restricted to the disbursement when one is given): its `repayment_periods`, `monthly_repayment_amount`, `repayment_frequency`, `repayment_start_date` and `moratorium_end_date`. The period count returned is the schedule total as stored, not a count of instalments still unpaid.

**Edge cases**

- No active schedule gives no row to unpack and the operation fails with a programming error.

**Evidence** [loan_restructure.py L1084–1125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L1084-L1125) `get_pending_tenure_and_start_date`

---

<a id="l-accrual-272"></a>

### L-ACCRUAL-272 · Repayment start date of a prepayment restructure

`calculation` · trigger `called-by:get_restructure_details` · applies to Loan Restructure · confidence high

For frequency One Time, or when the value date is on or before the current repayment start date, the current start date is kept. Otherwise the start date is the earliest `payment_date` of a schedule row on or after the value date (empty when there is none).

**Evidence** [loan_restructure.py L1084–1125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L1084-L1125) `get_pending_tenure_and_start_date`

---

<a id="l-accrual-273"></a>

### L-ACCRUAL-273 · Moratorium kept only while not expired

`defaulting` · trigger `called-by:get_restructure_details` · applies to Loan Restructure · confidence high

The schedule moratorium end date is carried to the restructure only if the value date is not after it; a value date later than the moratorium end clears it.

**Evidence** [loan_restructure.py L1084–1125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L1084-L1125) `get_pending_tenure_and_start_date`

---

<a id="l-accrual-274"></a>

### L-ACCRUAL-274 · Write-off defaults and forced posting date

`defaulting` · trigger `validate` · applies to Loan Write Off · confidence high

On every validation an empty `cost_center` takes the company default cost center, an empty `write_off_account` takes the loan product `write_off_account`, `posting_date` is always overwritten with today, and an empty `value_date` takes that posting date.

**Settings**

- Loan Product.`write_off_account`

**Evidence** [loan_write_off.py L46–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L46-L48) `LoanWriteOff.validate`; [loan_write_off.py L50–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L50-L62) `LoanWriteOff.set_missing_values`

---

<a id="l-accrual-275"></a>

### L-ACCRUAL-275 · Write-off amount must equal pending principal

`validation` · trigger `validate` · applies to Loan Write Off · confidence high

The pending principal is computed for the loan (and disbursement) and rounded to the currency precision (system default, or 2). If `write_off_amount` is empty or zero and this is not a settlement write-off, it is filled with the pending principal. The write-off is then refused unless the amount is exactly equal to the pending principal; this applies to settlement write-offs too, so partial principal write-off is impossible.

**Refused when**

- Refused when the write-off amount differs from the pending principal; the message shows both figures.

**Edge cases**

- A settlement write-off with an empty amount is refused unless pending principal is zero.
- The entered amount is compared without being rounded first.

**Evidence** [loan_write_off.py L64–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L64-L98) `LoanWriteOff.validate_write_off_amount`; [loan_write_off.py L46–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L46-L48) `LoanWriteOff.validate`

---

<a id="l-accrual-276"></a>

### L-ACCRUAL-276 · Pending principal used by write-off

`calculation` · trigger `called-by:get_pending_principal_amount` · applies to Loan, Loan Disbursement · confidence high

For a Line of Credit loan with a disbursement given, pending principal is the disbursed amount minus principal paid of that disbursement (0 if none). A Cancelled loan gives 0. For statuses Disbursed, Closed, Active, Written Off or Settled on non Line of Credit loans it is total payment + debit adjustments - credit adjustments - principal paid - total interest payable. Otherwise it is disbursed amount + debit adjustments - credit adjustments - principal paid. The last two are rounded to the currency precision; `written_off_amount` is not deducted.

**Formula**

see statement

**Evidence** [loan_repayment.py L2908–2942](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2908-L2942) `get_pending_principal_amount`; [loan_write_off.py L64–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L64-L98) `LoanWriteOff.validate_write_off_amount`

---

<a id="l-accrual-277"></a>

### L-ACCRUAL-277 · Order of work when a write-off is submitted

`automation` · trigger `on_submit` · applies to Loan Write Off · confidence high

Submission runs, in order: unless it is a settlement write-off, demand processing for the loan up to the value date; booking of unbooked interest; the write-off ledger entry; the waiver, suspense and classification step (queued on the long queue after commit, or run at once in tests); reversal of charge suspense with the write-off flag; closing of a salary-repaid employee loan; and the update of the loan written-off amount and status.

**Porting notes**

- Waivers, suspense reversal and classification happen asynchronously after the write-off is committed, so the port must tolerate a written-off loan whose dues are still open for a moment.

**Evidence** [loan_write_off.py L100–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L100-L122) `LoanWriteOff.on_submit`

---

<a id="l-accrual-278"></a>

### L-ACCRUAL-278 · Demands are processed up to the value date before write-off

`automation` · trigger `on_submit` · applies to Loan Write Off, Process Loan Demand · confidence high

For a write-off that is not a settlement write-off, a Process Loan Demand is submitted for this loan with posting date equal to the write-off value date, so that all dues up to that date are demanded before writing off. A settlement write-off skips this.

**Evidence** [loan_write_off.py L105–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L105-L106) `LoanWriteOff.on_submit`; [process_loan_demand.py L48–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L48-L57) `process_daily_loan_demands`

---

<a id="l-accrual-279"></a>

### L-ACCRUAL-279 · Unbooked interest is demanded at write-off

`posting` · trigger `on_submit` · applies to Loan Write Off, Loan Demand · confidence high

For every write-off (settlement or not) the system finds the last interest demand date up to the value date, computes the unbooked interest since then, and if it is greater than zero creates a submitted EMI Interest demand for it, rounded to the currency precision, dated on the value date. The demand type is EMI for every kind of loan.

**Evidence** [loan_write_off.py L140–157](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L140-L157) `LoanWriteOff.process_unbooked_interest`; [loan_write_off.py L108–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L108-L108) `LoanWriteOff.on_submit`; [loan_demand.py L540–563](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L540-L563) `create_loan_demand`

---

<a id="l-accrual-280"></a>

### L-ACCRUAL-280 · Last demand date lookup

`calculation` · trigger `called-by:get_last_demand_date` · applies to Loan Demand · confidence high

The last demand date is the latest `demand_date` of submitted demands of the loan with the requested subtype (Interest by default), dated on or before the given date and not marked as partial pre-paid interest, optionally for one disbursement. If there is none, the last disbursement date of the loan is used.

**Evidence** [loan_repayment.py L3388–3410](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3388-L3410) `get_last_demand_date`; [loan_write_off.py L147–147](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L147-L147) `LoanWriteOff.process_unbooked_interest`

---

<a id="l-accrual-281"></a>

### L-ACCRUAL-281 · Unbooked interest is accrued interest less partial prepaid interest

`calculation` · trigger `called-by:get_unbooked_interest` · applies to Loan Interest Accrual, Loan Demand · confidence high

Accrued interest is the sum of `interest_amount` of submitted, not imported, Normal Interest accruals of the loan posted strictly before the given date and on or after the last demand date. It is rounded to the currency precision and reduced by the paid amount of submitted EMI Interest demands marked as partial pre-paid interest dated after the last demand date.

**Edge cases**

- The result can be negative; the write-off then books nothing.

**Formula**

unbooked = round(sum accruals) - sum paid partial prepaid interest

**Evidence** [loan_repayment.py L3438–3448](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3438-L3448) `get_unbooked_interest`; [loan_repayment.py L3482–3503](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3482-L3503) `get_accrued_interest`; [loan_repayment.py L3452–3474](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3452-L3474) `get_partial_pre_paid_interest`; [loan_write_off.py L149–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L149-L151) `LoanWriteOff.process_unbooked_interest`

---

<a id="l-accrual-282"></a>

### L-ACCRUAL-282 · Queued write-off step: waivers, suspense and classification

`automation` · trigger `on_submit` · applies to Loan Write Off · confidence high

The follow-up step of a write-off first waives all open dues as of the value date (skipped for a settlement write-off), then moves the interest, penalty and additional interest suspense balances, and finally submits a classification run for the loan and its loan product with posting date equal to the value date.

**Evidence** [loan_write_off.py L124–138](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L124-L138) `LoanWriteOff.process_write_off_waivers_and_classification`; [loan_write_off.py L100–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L100-L122) `LoanWriteOff.on_submit`

---

<a id="l-accrual-283"></a>

### L-ACCRUAL-283 · Suspense reversal at write-off uses the NPA flag

`posting` · trigger `on_submit` · applies to Loan Write Off · confidence high

The write-off moves suspense balances dated with its posting date and value date. The waiver accounts are chosen instead of income accounts when the write-off is flagged `is_npa` (copied from the loan); otherwise income accounts are used unless the loan has a submitted Full Settlement repayment.

**Evidence** [loan_write_off.py L159–167](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L159-L167) `LoanWriteOff.cancel_suspense_entries`; [loan_write_off.py L361–365](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L361-L365) `write_off_suspense_entries`

---

<a id="l-accrual-284"></a>

### L-ACCRUAL-284 · Cancelling a write-off

`state` · trigger `on_cancel` · applies to Loan Write Off · confidence high

Cancellation ignores linked GL Entry and Payment Ledger Entry records, cancels write-off waivers when allowed, reverses the write-off ledger entry, reopens a salary-repaid employee loan and restores the loan amounts and status. It does not cancel the interest demand booked at submission, the suspense and charge journal entries, or the classification run.

**Edge cases**

- Those omitted documents have to be reversed by other means; the handler itself does not do it.

**Evidence** [loan_write_off.py L169–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L169-L174) `LoanWriteOff.on_cancel`

---

<a id="l-accrual-285"></a>

### L-ACCRUAL-285 · Write-off waivers are cancelled only when no other write-off remains

`state` · trigger `on_cancel` · applies to Loan Write Off, Loan Repayment · confidence high

If the loan still has at least one submitted write-off, no waiver is touched. Otherwise every submitted Loan Repayment of the loan flagged `is_write_off_waiver` with value date on or before the write-off value date (taken as a date-time) is cancelled, ignoring link checks. This includes write-off waivers created by other processes, not only by this write-off.

**Evidence** [loan_write_off.py L176–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L176-L187) `LoanWriteOff.cancel_waiver_entries`; [loan_write_off.py L587–598](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L587-L598) `get_write_off_waivers_for_cancel`

---

<a id="l-accrual-286"></a>

### L-ACCRUAL-286 · Loan written-off amount and status on submit

`state` · trigger `on_submit` · applies to Loan Write Off, Loan · confidence high

The loan `written_off_amount` is increased by the write-off amount. The status is set to Written Off when the write-off is not a settlement write-off, or when the loan now has more than one submitted write-off. A first settlement write-off leaves the status unchanged; the branch that would set Disbursed can never be reached.

**Formula**

written_off_amount += write_off_amount

**Evidence** [loan_write_off.py L189–218](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L189-L218) `LoanWriteOff.update_outstanding_amount_and_status`

---

<a id="l-accrual-287"></a>

### L-ACCRUAL-287 · Loan written-off amount and status on cancel

`state` · trigger `on_cancel` · applies to Loan Write Off, Loan · confidence high

The write-off amount is subtracted from the loan `written_off_amount`. For a write-off without a loan product (migrated from version 15) it is also subtracted from `credit_adjustment_amount`. The status becomes Written Off if another submitted write-off remains, else Disbursed, whatever it was before.

**Formula**

written_off_amount -= write_off_amount

**Evidence** [loan_write_off.py L189–218](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L189-L218) `LoanWriteOff.update_outstanding_amount_and_status`

---

<a id="l-accrual-288"></a>

### L-ACCRUAL-288 · Write-off ledger entry

`posting` · trigger `on_submit, on_cancel` · applies to Loan Write Off · confidence high

When the company has loan accounting enabled, the write-off posts two unmerged rows for the write-off amount: debit the write-off account and credit the loan account with the borrower as party. Both are against the Loan and use the document cost center. The posting date is the document posting date while submitted and today when reversing. With loan accounting disabled nothing is posted.

**Settings**

- Company.`enable_loan_accounting`

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | write-off account | loan account (party: borrower) | write-off amount, same figure in account currency | cancel passes the same rows to the cancel routine of the ledger |

**Evidence** [loan_write_off.py L220–263](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L220-L263) `LoanWriteOff.make_gl_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-accrual-289"></a>

### L-ACCRUAL-289 · Salary-repaid employee loan is closed when nothing is pending

`state` · trigger `on_submit` · applies to Loan Write Off, Loan · confidence high

Only for an Employee applicant whose loan is unsecured and repaid from salary: if the pending principal of the loan, rounded to the currency precision, is zero or less, the loan status is set to Closed and a message is shown. A missing `repay_from_salary` field counts as not repaid from salary. The loan status update that follows on submit may overwrite Closed with Written Off.

**Edge cases**

- Pending principal does not deduct the written-off amount, so a write-off alone normally does not close the loan.

**Evidence** [loan_write_off.py L265–301](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L265-L301) `LoanWriteOff.close_employee_loan`; [loan_write_off.py L121–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L121-L122) `LoanWriteOff.on_submit`

---

<a id="l-accrual-290"></a>

### L-ACCRUAL-290 · Cancel path for salary-repaid employee loan

`state` · trigger `on_cancel` · applies to Loan Write Off, Loan · confidence medium

On cancel, for the same kind of loan, the code writes status Disbursed to a Loan record named by the field `loan` of the loaded Loan itself rather than by the loan name, so it does not evidently update the intended loan; the later status restore sets the status again.

**Open questions**

- What the framework does when the record name passed is empty was not established.

**Evidence** [loan_write_off.py L265–301](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L265-L301) `LoanWriteOff.close_employee_loan`; [loan_write_off.py L173–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L173-L174) `LoanWriteOff.on_cancel`

---

<a id="l-accrual-291"></a>

### L-ACCRUAL-291 · Write-off waives all open penalty

`posting` · trigger `called-by:make_loan_waivers` · applies to Loan Write Off, Loan Repayment · confidence high

The open amounts of the loan as of the value date are computed with row locking (the caller needs read permission on the loan). A positive penalty amount is waived by a Penalty Waiver repayment flagged as a write-off waiver.

**Evidence** [loan_write_off.py L304–343](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L304-L343) `make_loan_waivers`; [loan_repayment.py L3232–3242](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3232-L3242) `calculate_amounts`

---

<a id="l-accrual-292"></a>

### L-ACCRUAL-292 · Write-off waives interest including unaccrued and unbooked interest

`posting` · trigger `called-by:make_loan_waivers` · applies to Loan Write Off, Loan Repayment · confidence high

Only when the due interest amount is positive, an Interest Waiver write-off repayment is created for the due interest plus unaccrued interest plus unbooked interest, rounded to the currency precision. If due interest is zero, unaccrued or unbooked interest is not waived by this step.

**Formula**

waiver = round(interest_amount + unaccrued_interest + unbooked_interest)

**Evidence** [loan_write_off.py L304–343](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L304-L343) `make_loan_waivers`

---

<a id="l-accrual-293"></a>

### L-ACCRUAL-293 · Write-off waives all payable charges

`posting` · trigger `called-by:make_loan_waivers` · applies to Loan Write Off, Loan Repayment · confidence high

A positive total of payable charges is waived by a Charges Waiver write-off repayment. The three waivers are created in the order penalty, interest, charges, and principal is never waived here.

**Evidence** [loan_write_off.py L304–343](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L304-L343) `make_loan_waivers`

---

<a id="l-accrual-294"></a>

### L-ACCRUAL-294 · Suspense balances read from the ledger

`calculation` · trigger `called-by:write_off_suspense_entries` · applies to Loan, GL Entry · confidence high

For the loan, the balance of the interest suspense, penalty suspense and additional interest suspense accounts of its loan product is credit minus debit of not cancelled GL entries against the Loan dated on or before the posting date, grouped by account.

**Formula**

balance = sum(credit) - sum(debit)

**Evidence** [loan_write_off.py L346–415](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L346-L415) `write_off_suspense_entries`

---

<a id="l-accrual-295"></a>

### L-ACCRUAL-295 · Full settlement switches suspense reversal to waiver accounts

`defaulting` · trigger `called-by:write_off_suspense_entries` · applies to Loan · confidence high

If the loan has any submitted Full Settlement repayment and the call is not part of payment allocation, the write-off mode is forced on, whatever the caller passed.

**Evidence** [loan_write_off.py L346–415](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L346-L415) `write_off_suspense_entries`

---

<a id="l-accrual-296"></a>

### L-ACCRUAL-296 · Regular interest accounts substituted for additional interest accounts

`defaulting` · trigger `called-by:get_loan_product_accounts` · applies to Loan Product · confidence high

When the loan product is set to use the same accounts as regular interest, each requested additional interest account is replaced by its regular counterpart: income by interest income, accrued by interest accrued, receivable by interest receivable, suspense by suspense interest income, waiver by interest waiver.

**Settings**

- Loan Product.`same_as_regular_interest_accounts`

**Evidence** [loan_product.py L227–238](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L227-L238) `get_loan_product_accounts`; [loan_product.py L218–224](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L218-L224) `<module>`; [process_loan_accounting.py L369–379](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L369-L379) `ProcessLoanAccounting.live_suspense_buckets`

---

<a id="l-accrual-297"></a>

### L-ACCRUAL-297 · Interest suspense moved to income or waiver

`posting` · trigger `called-by:write_off_suspense_entries` · applies to Loan, Journal Entry · confidence high

If the interest suspense balance is positive, the amount moved is the requested interest amount when it is non-zero and not above the balance (or the call is a reversal), otherwise the whole balance. A journal entry debits interest suspense and credits the interest waiver account in write-off mode, else the interest income account. During payment allocation nothing is moved unless a positive interest amount was requested. Afterwards the remembered balance is reduced (or increased on reversal) so that additional interest sharing the account sees the new balance.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | suspense interest income | interest waiver or interest income | requested amount or full balance | is_reverse swaps debit and credit |

**Evidence** [loan_write_off.py L416–488](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L416-L488) `write_off_suspense_entries`; [loan_write_off.py L346–415](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L346-L415) `write_off_suspense_entries`

---

<a id="l-accrual-298"></a>

### L-ACCRUAL-298 · Penalty suspense moved to income or waiver

`posting` · trigger `called-by:write_off_suspense_entries` · applies to Loan, Journal Entry · confidence high

The same selection applies to the penalty suspense balance with the requested penalty amount: a journal entry debits penalty suspense and credits the penalty waiver account in write-off mode, else the penalty income account; nothing happens during payment allocation without a positive penalty amount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | penalty suspense | penalty waiver or penalty income | requested amount or full balance | is_reverse swaps debit and credit |

**Evidence** [loan_write_off.py L416–488](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L416-L488) `write_off_suspense_entries`

---

<a id="l-accrual-299"></a>

### L-ACCRUAL-299 · Additional interest suspense moved to income or waiver

`posting` · trigger `called-by:write_off_suspense_entries` · applies to Loan, Journal Entry · confidence high

The same selection applies to the additional interest suspense balance with the requested additional interest amount: a journal entry debits additional interest suspense and credits the additional interest waiver account in write-off mode, else the additional interest income account.

**Edge cases**

- A reversal call moves nothing for an account whose current balance is zero or negative.
- Amounts are not rounded here.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | additional interest suspense | additional interest waiver or income | requested amount or full balance | is_reverse swaps debit and credit |

**Evidence** [loan_write_off.py L416–488](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L416-L488) `write_off_suspense_entries`

---

<a id="l-accrual-300"></a>

### L-ACCRUAL-300 · When suspense balances are released

`integration` · trigger `called-by:write_off_suspense_entries` · applies to Loan Repayment, Loan, Loan Write Off · confidence high

Suspense release is reached from a write-off; from a repayment on an NPA loan whose type is not a waiver, principal adjustment or write-off recovery or settlement (or that comes from a foreclosure adjustment), only when interest or penalty was paid, passing the interest paid, penalty paid less additional interest, and additional interest, in write-off mode only for foreclosure waivers and reversed on cancel; and from the loan NPA status update for settled loans, cured backdated loans and customers whose highest days past due is zero.

**Evidence** [loan_repayment.py L458–497](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L458-L497) `LoanRepayment.post_suspense_entries`; [loan.py L1786–1788](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1786-L1788) `update_loan_and_customer_status`; [loan.py L1807–1867](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1807-L1867) `update_loan_and_customer_status`; [loan_write_off.py L159–167](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L159-L167) `LoanWriteOff.cancel_suspense_entries`

---

<a id="l-accrual-301"></a>

### L-ACCRUAL-301 · Loan journal entry helper

`posting` · trigger `called-by:make_journal_entry` · applies to Journal Entry · confidence high

A loan journal entry is skipped when the amount rounds to zero at the currency precision or the company has loan accounting disabled. A reversal swaps debit and credit accounts. The entry has two rows of the same amount referencing the Loan with the loan cost center, carries the posting date, value date and remark, skips journal validation and is submitted at once; during a repost no update notification is sent.

**Settings**

- Company.`enable_loan_accounting`

**Evidence** [loan.py L2278–2326](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2278-L2326) `make_journal_entry`; [loan_write_off.py L429–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L429-L438) `write_off_suspense_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-accrual-302"></a>

### L-ACCRUAL-302 · Cost center of loan journal entries

`defaulting` · trigger `called-by:get_loan_cost_center` · applies to Loan, Journal Entry · confidence high

The cost center is the one stored on the loan, else the company default cost center.

**Evidence** [utils.py L441–443](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L441-L443) `get_loan_cost_center`; [process_loan_accounting.py L306–306](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L306-L306) `ProcessLoanAccounting.sync_consolidated_suspense_je`

---

<a id="l-accrual-303"></a>

### L-ACCRUAL-303 · Charge suspense accounts and balances

`calculation` · trigger `called-by:write_off_charges` · applies to Loan Charges, GL Entry · confidence high

Charge suspense release maps each charge suspense account of the loan product to the charge write-off account when called for a write-off, else to the charge income account. Without any charge rows nothing happens. Each account balance is credit minus debit of not cancelled entries against the Loan dated up to the posting date, and only positive balances are processed.

**Formula**

balance = sum(credit) - sum(debit)

**Evidence** [loan_write_off.py L491–551](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L491-L551) `write_off_charges`; [loan_write_off.py L552–584](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L552-L584) `write_off_charges`

---

<a id="l-accrual-304"></a>

### L-ACCRUAL-304 · Partial release of charge suspense for given amounts

`calculation` · trigger `called-by:write_off_charges` · applies to Loan Repayment · confidence high

When the caller supplies amounts per suspense account, an account is released for the supplied amount if it is non-zero and not above the balance; an account with no supplied amount is skipped; a supplied amount larger than the balance releases the whole balance. An empty set of amounts releases every full balance.

**Evidence** [loan_write_off.py L552–584](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L552-L584) `write_off_charges`

---

<a id="l-accrual-305"></a>

### L-ACCRUAL-305 · Charge suspense journal entries

`posting` · trigger `called-by:write_off_charges` · applies to Loan, Journal Entry · confidence high

For each processed account a journal entry debits the suspense account and credits the mapped write-off or income account for the amount. A reversal call swaps the sides.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | charge suspense | charge write-off or income account | balance or supplied amount | is_reverse swaps debit and credit |

**Evidence** [loan_write_off.py L552–584](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L552-L584) `write_off_charges`

---

<a id="l-accrual-306"></a>

### L-ACCRUAL-306 · Base amount split in charge write-off mode

`posting` · trigger `called-by:write_off_charges` · applies to Loan, Journal Entry · confidence high

In write-off mode with a base amount map, when the base amount for the mapped write-off account is positive, an additional journal entry first moves the released amount less the base amount, debiting the write-off account and crediting the charge income account; the main entry for the full released amount then follows.

**Edge cases**

- If the base amount exceeds the released amount the extra entry amount is negative.

**Formula**

income_amount = amount - base_amount

**Evidence** [loan_write_off.py L552–584](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L552-L584) `write_off_charges`

---

<a id="l-accrual-307"></a>

### L-ACCRUAL-307 · Charge suspense amounts taken from repayment rows

`integration` · trigger `called-by:LoanRepayment.write_off_charges` · applies to Loan Repayment · confidence high

A repayment releases charge suspense for the charges it paid: each Charges demand row gives its subtype and paid amount, the suspense account of that charge type on the loan product is looked up, and the amount is keyed by account, a later row for the same account replacing an earlier one.

**Evidence** [loan_repayment.py L505–538](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L505-L538) `LoanRepayment.write_off_charges`; [loan_write_off.py L491–500](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L491-L500) `write_off_charges`

---

<a id="l-accrual-308"></a>

### L-ACCRUAL-308 · Totals of write-off waivers per type

`calculation` · trigger `called-by:get_write_off_waivers` · applies to Loan Repayment · confidence high

The write-off waivers of a loan are totalled per repayment type from submitted repayments flagged `is_write_off_waiver` with value date on or before the given date. A later write-off recovery or settlement computes what is still recoverable from these totals.

**Evidence** [loan_write_off.py L601–623](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L601-L623) `get_write_off_waivers`

---

<a id="l-accrual-309"></a>

### L-ACCRUAL-309 · Totals already recovered after write-off

`calculation` · trigger `called-by:get_write_off_recovery_details` · applies to Loan Repayment · confidence high

Penalty, interest, charges and principal paid are summed over submitted repayments of the loan posted on or before the given date. If a settlement date is given, only repayments with value date after it are counted, of any type; otherwise only Write Off Recovery and Write Off Settlement repayments.

**Evidence** [loan_write_off.py L626–653](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L626-L653) `get_write_off_recovery_details`

---

<a id="l-accrual-310"></a>

### L-ACCRUAL-310 · Accrued interest and penalty for recovery

`calculation` · trigger `called-by:get_accrued_interest_for_write_off_recovery` · applies to Loan Interest Accrual · confidence high

Two figures are returned: Normal Interest accrued since the last interest demand date and Penal Interest accrued since the last demand date of subtype Penalty, both for accruals posted before the given date.

**Evidence** [loan_write_off.py L656–675](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L656-L675) `get_accrued_interest_for_write_off_recovery`; [loan_repayment.py L3482–3501](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3482-L3501) `get_accrued_interest`

---

<a id="l-accrual-311"></a>

### L-ACCRUAL-311 · Dunning run selects open collection cases

`automation` · trigger `on_submit` · applies to Process Collection Dunning · confidence high

Submitting a dunning run selects every Collection Case whose status is neither Resolved nor Closed, narrowed by the loan, company and loan product filled on the run. No ordering or document-status filter is applied.

**Conditions**

- Empty filter fields do not restrict

**Evidence** [process_collection_dunning.py L25–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L25-L51) `ProcessCollectionDunning.on_submit`

---

<a id="l-accrual-312"></a>

### L-ACCRUAL-312 · Dunning run processing mode

`automation` · trigger `on_submit` · applies to Process Collection Dunning · confidence high

When the run names a loan the selected cases are processed at once in the request. Otherwise they are split into batches of 5000 and each batch is queued on the long queue to start after the database commit.

**Porting notes**

- No batches are queued when no case matches.

**Evidence** [process_collection_dunning.py L25–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L25-L51) `ProcessCollectionDunning.on_submit`

---

<a id="l-accrual-313"></a>

### L-ACCRUAL-313 · Dunning batch isolates failures per case

`automation` · trigger `called-by:process_collection_dunning_batch` · applies to Process Collection Dunning, Collection Case · confidence high

Each case of a batch is dunned in turn. In a batch of more than one case every success is committed, and a failure is logged against the case and rolled back before the next; with a single case the error is raised to the caller.

**Refused when**

- A single-case run fails with the underlying error.

**Evidence** [collections.py L378–392](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L378-L392) `process_collection_dunning_batch`; [process_collection_dunning.py L39–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L39-L51) `ProcessCollectionDunning.on_submit`

---

<a id="l-accrual-314"></a>

### L-ACCRUAL-314 · What dunning does for one case

`automation` · trigger `called-by:send_dunning_for_case` · applies to Collection Case · confidence high

A case that became Resolved or Closed since selection is skipped, as is one with no matching dunning rule for its company, loan product, classification code and days past due. If the latest System Dunning activity date plus the rule cadence in days is after today, nothing is sent. Otherwise the dunning notification method is run, a System Dunning activity dated today is added, the case is saved ignoring permissions and a Dunning Sent log is written with the run name.

**Evidence** [collections.py L396–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L396-L438) `send_dunning_for_case`; [process_collection_dunning.py L39–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L39-L51) `ProcessCollectionDunning.on_submit`

---

<a id="l-accrual-315"></a>

### L-ACCRUAL-315 · Cancelling a dunning run

`state` · trigger `on_cancel` · applies to Process Collection Dunning · confidence high

Cancelling a dunning run only ignores linked Collection Case Log records so cancellation is allowed; reminders already sent and activities written are not undone.

**Evidence** [process_collection_dunning.py L53–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L53-L54) `ProcessCollectionDunning.on_cancel`

---

<a id="l-accrual-316"></a>

### L-ACCRUAL-316 · Creating a dunning run and its daily schedule

`automation` · trigger `scheduler:daily_long` · applies to Process Collection Dunning · confidence high

A dunning run is created with posting date defaulting to yesterday and optional loan product, loan and company, then submitted immediately; its name is returned. The daily long scheduler calls it without arguments, covering all open cases.

**Evidence** [process_collection_dunning.py L57–65](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L57-L65) `create_process_collection_dunning`; [hooks.py L245–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L254) `<module>`

---

<a id="l-accrual-317"></a>

### L-ACCRUAL-317 · Consolidation start date of a company

`defaulting` · trigger `called-by:consolidation_start_date_for_company` · applies to Company, Process Loan Accounting · confidence high

The company consolidation start date (`loan_gl_consolidation_start_date`) is used when set; otherwise the fallback date passed by the caller. Accruals and demands dated before it were posted with their own ledger entries and must not be picked up again.

**Settings**

- Company.`loan_gl_consolidation_start_date`

**Evidence** [process_loan_accounting.py L33–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L33-L37) `consolidation_start_date_for_company`

---

<a id="l-accrual-318"></a>

### L-ACCRUAL-318 · Defaults of a consolidation voucher

`defaulting` · trigger `validate` · applies to Process Loan Accounting · confidence high

An empty company is taken from the loan. The month end date is moved to the last day of its month. An empty period start takes the default start, an empty period end takes the month end, and an empty posting date takes today (the run date, not the month end, so a closed period is never written).

**Evidence** [process_loan_accounting.py L64–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L64-L79) `ProcessLoanAccounting.validate`

---

<a id="l-accrual-319"></a>

### L-ACCRUAL-319 · Adjustment flag of a consolidation voucher

`state` · trigger `validate` · applies to Process Loan Accounting · confidence high

The voucher is marked `is_adjustment` whenever its posting date differs from its month end date, and unmarked when they are equal.

**Evidence** [process_loan_accounting.py L64–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L64-L79) `ProcessLoanAccounting.validate`

---

<a id="l-accrual-320"></a>

### L-ACCRUAL-320 · Default period start of a consolidation voucher

`calculation` · trigger `validate` · applies to Process Loan Accounting · confidence medium

The system looks for the submitted voucher of the loan with the latest month end date before this month. If found, the period starts the day after its period end date. Otherwise it starts at the later of the company consolidation start date and the first day of the month, giving a mid-month start a partial first period. Only earlier months are considered so a re-run of the same month covers the same period again.

**Edge cases**

- With no company start date the helper falls back to the still empty period start, which resolves to today.
- Documents dated before the default start that were never consolidated are not included.

**Open questions**

- A later run detects pending documents from the company start date but the voucher gathers from this period start; documents between the two would stay pending.

**Evidence** [process_loan_accounting.py L81–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L81-L93) `ProcessLoanAccounting.default_period_start_date`; [process_loan_accounting.py L228–229](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L228-L229) `ProcessLoanAccounting.consolidation_start_date`

---

<a id="l-accrual-321"></a>

### L-ACCRUAL-321 · Submitting a consolidation voucher

`posting` · trigger `on_submit` · applies to Process Loan Accounting · confidence high

Nothing happens when the company has loan accounting disabled. Otherwise the consolidated ledger rows are built, the detail lines saved, the rows posted without further merging if there are any, the covered source documents marked, and finally the NPA suspense journal entries are rebuilt.

**Settings**

- Company.`enable_loan_accounting`

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | accounts of the deferred accrual and demand entries with a net debit | accounts with a net credit | net per bucket in company currency | cancel makes reverse entries for the voucher |

**Evidence** [process_loan_accounting.py L95–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L95-L107) `ProcessLoanAccounting.on_submit`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-accrual-322"></a>

### L-ACCRUAL-322 · Saving consolidation detail lines

`data-model` · trigger `on_submit` · applies to Process Loan Accounting · confidence high

The detail rows built during submission are inserted directly into the database as children of the voucher, because the document has already been saved at that point.

**Evidence** [process_loan_accounting.py L109–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L109-L114) `ProcessLoanAccounting.save_consolidation_details`; [process_loan_accounting.py L95–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L95-L107) `ProcessLoanAccounting.on_submit`

---

<a id="l-accrual-323"></a>

### L-ACCRUAL-323 · Documents gathered into a consolidation voucher

`calculation` · trigger `called-by:ProcessLoanAccounting.build_consolidated_gl` · applies to Loan Interest Accrual, Loan Demand, Process Loan Accounting · confidence high

For accruals (by posting date) and demands (by demand date) of the loan, within the later of period start and company start date up to period end, two sets are gathered: submitted documents without a voucher link and not imported, and cancelled documents that still carry a voucher link (so their earlier posting must be reversed).

**Evidence** [process_loan_accounting.py L189–226](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L189-L226) `ProcessLoanAccounting.get_deferred_docs`; [process_loan_accounting.py L18–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L18-L18) `<module>`; [process_loan_accounting.py L228–229](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L228-L229) `ProcessLoanAccounting.consolidation_start_date`

---

<a id="l-accrual-324"></a>

### L-ACCRUAL-324 · Netting source ledger rows into buckets

`calculation` · trigger `called-by:ProcessLoanAccounting.build_consolidated_gl` · applies to Process Loan Accounting · confidence high

Each gathered document rebuilds its own ledger rows; rows of cancelled documents are applied with the sign reversed. Rows merge when account, against, cost center, party type, party, against voucher type and against voucher are all equal, adding debits and credits without rounding. A parallel detail total is kept additionally per source type and loan disbursement, remembering the contributing document names. Every gathered document is recorded as covered even if it produced no rows.

**Evidence** [process_loan_accounting.py L156–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L156-L187) `ProcessLoanAccounting.build_consolidated_gl`; [process_loan_accounting.py L22–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L22-L30) `<module>`

---

<a id="l-accrual-325"></a>

### L-ACCRUAL-325 · Consolidated ledger rows from buckets

`posting` · trigger `called-by:ProcessLoanAccounting.buckets_to_gl_map` · applies to Process Loan Accounting · confidence high

Per bucket the debit and credit totals are each rounded to the currency precision (system default, or 2) and netted. A zero net is dropped. A positive net becomes a debit, a negative one a credit of the absolute value, the same figure in account currency, dated on the voucher posting date with remarks naming the loan and period.

**Formula**

net = round(debit) - round(credit)

**Evidence** [process_loan_accounting.py L231–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L231-L254) `ProcessLoanAccounting.buckets_to_gl_map`

---

<a id="l-accrual-326"></a>

### L-ACCRUAL-326 · Consolidation detail lines

`data-model` · trigger `called-by:ProcessLoanAccounting.fill_consolidation_details` · applies to Process Loan Accounting · confidence high

The detail table is rebuilt with one line per source type, disbursement and ledger bucket whose rounded net is not zero: account, loan disbursement, debit or credit of the net, the number of contributing documents, and the document name only when exactly one contributed.

**Evidence** [process_loan_accounting.py L256–280](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L256-L280) `ProcessLoanAccounting.fill_consolidation_details`

---

<a id="l-accrual-327"></a>

### L-ACCRUAL-327 · Marking covered source documents

`state` · trigger `on_submit` · applies to Loan Interest Accrual, Loan Demand, Process Loan Accounting · confidence high

Each covered submitted document gets this voucher in `process_loan_accounting_voucher`; each covered cancelled document has the link cleared so it is not reversed twice. The modified timestamp is not touched. The list of reversed documents (type and name) is stored as JSON in `reversed_source_docs` on the voucher.

**Evidence** [process_loan_accounting.py L400–413](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L400-L413) `ProcessLoanAccounting.flag_covered_docs`

---

<a id="l-accrual-328"></a>

### L-ACCRUAL-328 · Cancelling a consolidation voucher reverses its ledger and journal entries

`state` · trigger `on_cancel` · applies to Process Loan Accounting, Journal Entry · confidence high

Cancellation ignores linked GL Entry and Payment Ledger Entry records, makes reverse ledger entries for the voucher, and cancels (ignoring link checks) every submitted Journal Entry that matches the loan, this voucher and its month end date.

**Edge cases**

- Suspense entries of earlier vouchers of the month that this run had cancelled are not recreated.

**Evidence** [process_loan_accounting.py L116–137](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L116-L137) `ProcessLoanAccounting.on_cancel`

---

<a id="l-accrual-329"></a>

### L-ACCRUAL-329 · Cancelling a consolidation voucher returns documents to pending

`state` · trigger `on_cancel` · applies to Loan Interest Accrual, Loan Demand · confidence high

All accruals and demands linked to the voucher have the link cleared, so they are pending again. The cancelled documents this voucher had reversed, read from its stored list (empty if none), get the voucher link back, so they are again waiting to be reversed.

**Evidence** [process_loan_accounting.py L139–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L139-L151) `ProcessLoanAccounting.on_cancel`; [process_loan_accounting.py L153–154](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L153-L154) `ProcessLoanAccounting.get_reversed_source_docs`

---

<a id="l-accrual-330"></a>

### L-ACCRUAL-330 · NPA suspense entries are rebuilt for the month

`posting` · trigger `on_submit` · applies to Journal Entry, Process Loan Accounting · confidence high

All submitted Journal Entries of the loan carrying this month end are cancelled, ignoring link checks. Then, if live NPA amounts exist, one journal entry per debit and credit account pair is posted for the amount rounded to the currency precision (zero skipped): both rows reference the Loan with the loan cost center, the entry is dated on the voucher posting date, is linked to voucher and month end, and is submitted ignoring permissions.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | interest or penalty income | corresponding suspense account | live NPA accrual total for the month | cancelled and recreated on each run; cancelled with the voucher |

**Evidence** [process_loan_accounting.py L282–346](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L282-L346) `ProcessLoanAccounting.sync_consolidated_suspense_je`

---

<a id="l-accrual-331"></a>

### L-ACCRUAL-331 · Which accruals feed the monthly NPA suspense

`calculation` · trigger `called-by:ProcessLoanAccounting.live_suspense_buckets` · applies to Loan Interest Accrual · confidence high

A Written Off loan yields nothing. Otherwise submitted accruals of the loan flagged NPA and not unmarked, with posting date in the voucher period, are used; accruals whose loan product has no account record are skipped.

**Edge cases**

- The rebuild does not subtract suspense already released by repayments during the month.

**Evidence** [process_loan_accounting.py L348–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L348-L398) `ProcessLoanAccounting.live_suspense_buckets`

---

<a id="l-accrual-332"></a>

### L-ACCRUAL-332 · Suspense amounts per account pair

`calculation` · trigger `called-by:ProcessLoanAccounting.live_suspense_buckets` · applies to Loan Interest Accrual, Loan Product · confidence high

Normal Interest accruals move from interest income to suspense interest income; other interest types from penalty income to penalty suspense. The normal part is interest amount minus additional interest amount (added when non-zero and both accounts exist). The additional part moves from additional interest income to additional interest suspense when both exist. Amounts are totalled per account pair.

**Formula**

normal = interest_amount - additional_interest_amount

**Evidence** [process_loan_accounting.py L348–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L348-L398) `ProcessLoanAccounting.live_suspense_buckets`; [loan_product.py L227–238](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L227-L238) `get_loan_product_accounts`

---

<a id="l-accrual-333"></a>

### L-ACCRUAL-333 · Consolidating one loan for a month

`automation` · trigger `called-by:run_consolidation_for_loan` · applies to Process Loan Accounting · confidence high

The company is taken from the loan when not given; nothing is done without a company or with loan accounting disabled. Unless forced, consolidation must be enabled for the company on the given date (today if none). The month end is the last day of that month and the lookup starts at the company start date (else the first of the month). The loan row is locked, and if it has nothing deferred in the range no voucher is made. Otherwise a voucher for company, loan and month end is inserted ignoring permissions and submitted, and its name returned.

**Porting notes**

- The row lock stops two concurrent callers posting the same delta twice.
- Re-running a month posts only documents not yet covered.

**Evidence** [process_loan_accounting.py L416–447](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L416-L447) `run_consolidation_for_loan`

---

<a id="l-accrual-334"></a>

### L-ACCRUAL-334 · When consolidation applies to a company

`validation` · trigger `called-by:gl_consolidation_enabled` · applies to Company · confidence high

Deferred consolidation is on only when the company flag `loan_gl_consolidation` is set, a start date is set, and the reference date (today if none) is on or after the start date.

**Settings**

- Company.`loan_gl_consolidation`
- Company.`loan_gl_consolidation_start_date`

**Evidence** [utils.py L424–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L424-L438) `gl_consolidation_enabled`; [process_loan_accounting.py L426–427](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L426-L427) `run_consolidation_for_loan`

---

<a id="l-accrual-335"></a>

### L-ACCRUAL-335 · Detecting deferred documents for one loan

`calculation` · trigger `called-by:loan_has_deferred_gl` · applies to Loan Interest Accrual, Loan Demand · confidence high

A loan has work when any accrual (by posting date) or demand (by demand date) between the company start date (else the given start) and the period end is either submitted without a voucher link or cancelled with one. Imported documents are not excluded here, unlike when gathering.

**Edge cases**

- A loan whose only pending documents are imported gets a voucher with no ledger rows on each run.

**Evidence** [process_loan_accounting.py L450–469](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L450-L469) `loan_has_deferred_gl`

---

<a id="l-accrual-336"></a>

### L-ACCRUAL-336 · Listing loans with deferred documents

`calculation` · trigger `called-by:loans_with_deferred_gl` · applies to Loan Interest Accrual, Loan Demand · confidence high

The same two conditions are applied per company over both document types; the distinct non-empty loan names of either form the list.

**Evidence** [process_loan_accounting.py L472–490](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L472-L490) `loans_with_deferred_gl`

---

<a id="l-accrual-337"></a>

### L-ACCRUAL-337 · Company-wide consolidation is queued in batches

`automation` · trigger `called-by:run_consolidation_for_company` · applies to Process Loan Accounting · confidence high

Nothing happens with loan accounting disabled, or, unless forced, when consolidation is not enabled for the given date. The loans with deferred documents up to the month end are split into batches of 3000, each queued on the long queue after commit.

**Evidence** [process_loan_accounting.py L496–518](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L496-L518) `run_consolidation_for_company`; [process_loan_accounting.py L493–493](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L493-L493) `<module>`; [process_loan_accounting.py L521–523](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L521-L523) `get_batches`

---

<a id="l-accrual-338"></a>

### L-ACCRUAL-338 · Consolidation batch commits each loan

`automation` · trigger `called-by:run_consolidation_for_loan_batch` · applies to Process Loan Accounting · confidence high

Each loan of a batch is consolidated in forced mode. An error is logged against the loan and the loop continues, committing after every loan. The handler does not roll back before that commit, so partial writes of a failed loan are committed.

**Porting notes**

- A port should roll back the failed loan before committing.

**Evidence** [process_loan_accounting.py L526–538](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L526-L538) `run_consolidation_for_loan_batch`

---

<a id="l-accrual-339"></a>

### L-ACCRUAL-339 · Daily consolidation scheduler covers every completed month

`automation` · trigger `scheduler:daily_long` · applies to Company, Process Loan Accounting · confidence high

Each day, for every company with `loan_gl_consolidation` and `enable_loan_accounting` set and consolidation enabled on the posting date (today unless passed), one company job is queued per completed month end since the start date, with a job id of company and month and de-duplication, so missed months are caught up.

**Evidence** [process_loan_accounting.py L541–568](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L541-L568) `process_loan_accounting`; [hooks.py L245–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L254) `<module>`

---

<a id="l-accrual-340"></a>

### L-ACCRUAL-340 · Completed month ends

`calculation` · trigger `called-by:completed_month_ends` · applies to Process Loan Accounting · confidence high

The list starts at the month end of the start date and takes each following month end while it is on or before the posting date; a month whose last day is the posting date counts.

**Evidence** [process_loan_accounting.py L571–580](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L571-L580) `completed_month_ends`

---

<a id="l-accrual-341"></a>

### L-ACCRUAL-341 · Consolidation after a repayment repost

`automation` · trigger `called-by:LoanRepaymentRepost.reconsolidate_gl` · applies to Loan Repayment Repost, Process Loan Accounting · confidence high

A repost of a loan whose company has a consolidation start date queues, after commit, a job that consolidates each month from the month of the later of repost date and first day of the start month through the current month, committing per month.

**Evidence** [loan_repayment_repost.py L146–165](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L146-L165) `LoanRepaymentRepost.reconsolidate_gl`; [loan_repayment_repost.py L606–618](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L606-L618) `reconsolidate_gl_for_loan`; [process_loan_accounting.py L416–429](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L416-L429) `run_consolidation_for_loan`

---

<a id="l-accrual-342"></a>

### L-ACCRUAL-342 · Backdated classification needs a loan

`validation` · trigger `validate` · applies to Process Loan Classification · confidence high

A classification run whose posting date is earlier than yesterday is refused unless it names a loan.

**Refused when**

- Refused when the posting date is before yesterday and no loan is given.

**Evidence** [process_loan_classification.py L29–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L29-L31) `ProcessLoanClassification.validate`

---

<a id="l-accrual-343"></a>

### L-ACCRUAL-343 · Loans picked by a classification run

`automation` · trigger `on_submit` · applies to Process Loan Classification, Loan · confidence high

The run takes submitted loans with status Disbursed, Partially Disbursed, Active, Written Off or Settled. When a loan is named, only it is taken and Closed is also allowed. A loan product further restricts the set. Loans are ordered by applicant.

**Evidence** [process_loan_classification.py L33–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L33-L78) `ProcessLoanClassification.on_submit`

---

<a id="l-accrual-344"></a>

### L-ACCRUAL-344 · Classification run execution and parameters

`automation` · trigger `on_submit` · applies to Process Loan Classification · confidence high

With a named loan the batch runs in the request; otherwise loans are split into batches of 5000 queued on the long queue after commit. Posting date, loan product, run name, disbursement, payment reference, backdated flag and the force-update flag are passed to each batch.

**Evidence** [process_loan_classification.py L33–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L33-L78) `ProcessLoanClassification.on_submit`; [process_loan_classification.py L124–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L124-L126) `get_batches`

---

<a id="l-accrual-345"></a>

### L-ACCRUAL-345 · Classification of each loan and failure handling

`automation` · trigger `called-by:process_loan_classification_batch` · applies to Process Loan Classification, Loan · confidence high

For each loan the days-past-due update is run with the run parameters; loan freeze is ignored only when there is a payment reference. With several loans each success is committed, and a failure is logged and then rolled back; with a single loan the error is raised.

**Refused when**

- A single-loan run fails with the underlying error.

**Porting notes**

- The error log is written before the rollback; check that the port keeps it.

**Evidence** [process_loan_classification.py L84–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L84-L121) `process_loan_classification_batch`

---

<a id="l-accrual-346"></a>

### L-ACCRUAL-346 · The days-past-due update needs write access

`permission` · trigger `called-by:process_loan_classification_batch` · applies to Loan · confidence high

The update invoked for each loan first requires write permission on that loan and refuses otherwise.

**Refused when**

- Refused when the user running the job lacks write permission on the loan.

**Evidence** [loan.py L1419–1419](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1419-L1419) `update_days_past_due_in_loans`; [process_loan_classification.py L96–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L96-L107) `process_loan_classification_batch`

---

<a id="l-accrual-347"></a>

### L-ACCRUAL-347 · Cancelling a classification run

`state` · trigger `on_cancel` · applies to Process Loan Classification · confidence high

Cancelling ignores linked Days Past Due Log records; classification already applied is not reversed.

**Evidence** [process_loan_classification.py L80–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L80-L81) `ProcessLoanClassification.on_cancel`

---

<a id="l-accrual-348"></a>

### L-ACCRUAL-348 · Creating a classification run

`defaulting` · trigger `called-by:create_process_loan_classification, scheduler:daily_long` · applies to Process Loan Classification · confidence high

A run is created with posting date defaulting to yesterday, the optional loan product, loan, disbursement and payment reference, the backdated and force-update flags (0 by default), and submitted at once. The daily long scheduler calls it without arguments; write-off and repayment flows call it for one loan.

**Evidence** [process_loan_classification.py L129–147](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L129-L147) `create_process_loan_classification`; [hooks.py L245–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L254) `<module>`; [loan_repayment.py L336–353](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L336-L353) `LoanRepayment.on_submit`; [loan_write_off.py L134–138](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L134-L138) `LoanWriteOff.process_write_off_waivers_and_classification`

---

<a id="l-accrual-349"></a>

### L-ACCRUAL-349 · Demand run generates term and demand loan dues

`automation` · trigger `on_submit` · applies to Process Loan Demand, Loan Demand · confidence high

Submitting a demand run first generates term loan demands for the posting date, filtered by loan product, loan and disbursement, and then demand loan demands for the posting date and loan; the loan product and disbursement filters are not passed to the demand loan step. Both record the run name.

**Open questions**

- The selection and calculation inside the two generators belong to the Loan Demand rules.

**Evidence** [process_loan_demand.py L30–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L30-L42) `ProcessLoanDemand.on_submit`

---

<a id="l-accrual-350"></a>

### L-ACCRUAL-350 · Cancelling a demand run keeps its demands

`state` · trigger `on_cancel` · applies to Process Loan Demand · confidence high

Cancelling a demand run only ignores the link from Loan Demand; the demands it created stay as they are.

**Evidence** [process_loan_demand.py L44–45](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L44-L45) `ProcessLoanDemand.on_cancel`

---

<a id="l-accrual-351"></a>

### L-ACCRUAL-351 · Creating the demand run

`automation` · trigger `scheduler:daily_long, called-by:process_daily_loan_demands` · applies to Process Loan Demand · confidence high

A demand run is created with posting date defaulting to today and optional loan product and loan, optionally ignoring permissions, submitted, and its name returned. The daily long scheduler calls it without arguments; write-off and other loan flows call it for a single loan.

**Evidence** [process_loan_demand.py L48–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L48-L57) `process_daily_loan_demands`; [hooks.py L245–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L254) `<module>`; [loan_write_off.py L106–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L106-L106) `LoanWriteOff.on_submit`

---

<a id="l-accrual-352"></a>

### L-ACCRUAL-352 · Accrual run invokes the accrual engine

`automation` · trigger `on_submit` · applies to Process Loan Interest Accrual · confidence high

Submitting an accrual run creates accrual entries for the posting date (also used as accrual date), passing the run name, loan, loan product, disbursement, company, accrual type and whether the run was triggered by a demand.

**Evidence** [process_loan_interest_accrual.py L36–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L36-L47) `ProcessLoanInterestAccrual.on_submit`

---

<a id="l-accrual-353"></a>

### L-ACCRUAL-353 · Cancelling an accrual run keeps its accruals

`state` · trigger `on_cancel` · applies to Process Loan Interest Accrual · confidence high

Cancelling an accrual run only ignores the link from Loan Interest Accrual records; they are not cancelled.

**Evidence** [process_loan_interest_accrual.py L49–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L49-L50) `ProcessLoanInterestAccrual.on_cancel`

---

<a id="l-accrual-354"></a>

### L-ACCRUAL-354 · Daily accrual scheduler honours the company frequency

`automation` · trigger `scheduler:daily_long` · applies to Company, Process Loan Interest Accrual · confidence high

Each day, for every company that is not a group, the posting date is yesterday; an accrual run for the company is made only when that date is an accrual day for the company loan accrual frequency.

**Evidence** [process_loan_interest_accrual.py L53–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L53-L59) `schedule_accrual`; [hooks.py L245–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L254) `<module>`; [loan_interest_accrual.py L1424–1428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1424-L1428) `get_loan_accrual_frequency`

---

<a id="l-accrual-355"></a>

### L-ACCRUAL-355 · Accrual days by frequency

`calculation` · trigger `called-by:is_posting_date_accrual_day` · applies to Company · confidence high

Frequency Daily accrues every date; Weekly only when the date is a Monday (weekday 0); Monthly only on day 1 of the month. Any other or empty frequency never matches.

**Evidence** [loan_interest_accrual.py L515–526](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L515-L526) `is_posting_date_accrual_day`

---

<a id="l-accrual-356"></a>

### L-ACCRUAL-356 · Creating an accrual run

`defaulting` · trigger `called-by:process_loan_interest_accrual_for_loans` · applies to Process Loan Interest Accrual · confidence high

An accrual run takes the posting date (default yesterday), loan product, loan, disbursement, accrual type (default Regular), company and the demand-triggered flag (default false), is submitted and its name returned. It is used by the scheduler and by loan, disbursement, repayment, demand and adjustment flows.

**Evidence** [process_loan_interest_accrual.py L62–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L62-L81) `process_loan_interest_accrual_for_loans`; [process_loan_interest_accrual.py L59–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L59-L59) `schedule_accrual`

---

<a id="l-accrual-357"></a>

### L-ACCRUAL-357 · Bulk interest rate change

`state` · trigger `on_submit` · applies to Loan, Process Loan Interest Change · confidence medium

With a loan product, the rate of interest of every loan of that product in status Disbursed, Partially Disbursed or Sanctioned is set to the new rate. Without a product but with listed loans, the same is done for the listed loans in those statuses. With neither, nothing happens. The rows are updated by a direct query, without document events, a document-status filter or schedule regeneration.

**Open questions**

- No DocType definition file for Process Loan Interest Change exists in this version, so whether the handler is reachable could not be established.

**Evidence** [process_loan_interest_change.py L10–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_change/process_loan_interest_change.py#L10-L21) `ProcessLoanInterestChange.on_submit`

---

<a id="l-accrual-358"></a>

### L-ACCRUAL-358 · Restructure limit run triggers

`automation` · trigger `on_submit, scheduler:monthly_long` · applies to Process Loan Restructure Limit · confidence high

Restructure limits are recalculated when a limit run is submitted (for its posting date) and by the monthly long scheduler (without arguments).

**Evidence** [process_loan_restructure_limit.py L24–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L24-L25) `ProcessLoanRestructureLimit.on_submit`; [hooks.py L255–257](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L255-L257) `<module>`

---

<a id="l-accrual-359"></a>

### L-ACCRUAL-359 · Restructure limits are per company and branch

`automation` · trigger `called-by:calculate_monthly_restructure_limit` · applies to Loan Restructure Limit Log · confidence high

Nothing is done unless Loan has a `branch` field. The posting date defaults to today and the branches to the one given or all branches. Every company is combined with every branch.

**Evidence** [process_loan_restructure_limit.py L28–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L28-L85) `calculate_monthly_restructure_limit`

---

<a id="l-accrual-360"></a>

### L-ACCRUAL-360 · Restructure limit percentage lookup

`defaulting` · trigger `called-by:get_limit_percent` · applies to Branch, Company · confidence high

Each of the two percentages (`loan_restructure_limit` and `delinquent_limit`) is read from the branch first and then the company, taking the first non-zero value where the field exists; if neither has one it is empty and counts as 0.

**Settings**

- Branch or Company.`loan_restructure_limit`
- Branch or Company.`delinquent_limit`

**Evidence** [process_loan_restructure_limit.py L88–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L88-L93) `get_limit_percent`; [process_loan_restructure_limit.py L28–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L28-L85) `calculate_monthly_restructure_limit`

---
