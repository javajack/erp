---
title: "L-LOAN: rules 241 to 348"
description: "Rule catalogue for Loans, products, applications, disbursement and partners, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Loans, products, applications, disbursement and partners](/kb/lending/l-loan/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-loan-241"></a>

### L-LOAN-241 · Refusal when the instalment is too low

`validation` · trigger `called-by: calculate_payable_amount` · applies to Loan Application · confidence high

The refusal states the instalment and the period interest in company currency and advises reducing the periods (over-periods method) or increasing the amount (otherwise).

**Refused when**

- Always raises the refusal.

**Evidence** [loan_application.py L315–329](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L315-L329) `LoanApplication.throw_repayment_amount_too_low`

---

<a id="l-loan-242"></a>

### L-LOAN-242 · Secured application amounts

`defaulting` · trigger `validate` · applies to Loan Application · confidence high

A secured application without proposed pledges is refused. Otherwise `maximum_loan_amount` is the sum of post-haircut amounts, and an empty loan amount takes that maximum.

**Refused when**

- Refused when a secured application has no proposed pledges.

**Evidence** [loan_application.py L331–341](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L331-L341) `LoanApplication.set_loan_amount`

---

<a id="l-loan-243"></a>

### L-LOAN-243 · Tenure in months to instalment count

`calculation` · trigger `called-by: get_repayment_details, create_loan` · applies to Loan Application · confidence high

The application's periods are months: the instalment count is months times periods per year (Monthly by default) divided by 12, rounded half up, at least 1.

**Formula**

n = max(1, floor(months * freq / 12 + 0.5))

**Evidence** [loan_application.py L344–347](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L344-L347) `get_instalment_count`

---

<a id="l-loan-244"></a>

### L-LOAN-244 · Making a loan from an application

`integration` · trigger `api:lending.loan_management.doctype.loan_application.loan_application.create_loan, called-by: borrower portal` · applies to Loan Application · confidence high

The caller needs create permission on `Loan`. Only a submitted, Approved application can be mapped; same-named fields are copied into a new loan, which is submitted when `submit` is set and returned. The desk offers it only while no loan exists for the application.

**Refused when**

- Refused without create permission on loans.
- Refused by the mapping when the application is not submitted and Approved.

**Evidence** [loan_application.py L350–353](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L350-L353) `create_loan`; [loan_application.py L380–396](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L380-L396) `create_loan`

---

<a id="l-loan-245"></a>

### L-LOAN-245 · Accounts and tenure on the mapped loan

`defaulting` · trigger `called-by: create_loan` · applies to Loan Application · confidence high

The new loan takes payment, loan, interest income and penalty income accounts from the product, the `loan_application` link, a `maximum_loan_amount` of 0 when secured (filled when the pledge is linked), and for an over-periods term loan the periods converted to instalments.

**Evidence** [loan_application.py L354–378](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L354-L378) `create_loan.update_accounts`

---

<a id="l-loan-246"></a>

### L-LOAN-246 · Creating a security assignment from an application or loan

`automation` · trigger `api:lending.loan_management.doctype.loan_application.loan_application.create_loan_security_assignment, called-by: borrower portal` · applies to Loan Application, Loan Security Assignment · confidence high

The caller needs create permission on `Loan Security Assignment`. With a `loan_application`, read permission on it is required and applicant type, applicant, company and securities are taken from the application's `proposed_pledges`. Otherwise with a `loan`, read permission is required and the party and company come from the loan while the securities passed in are used. With neither, an `applicant` must be supplied.

**Refused when**

- Refused when neither a loan application, a loan nor applicant details are given.
- Refused without the create or read permission.

**Evidence** [loan_application.py L400–416](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L400-L416) `create_loan_security_assignment`

---

<a id="l-loan-247"></a>

### L-LOAN-247 · The assignment is submitted immediately

`data-model` · trigger `called-by: create_loan_security_assignment` · applies to Loan Application, Loan Security Assignment · confidence high

One row per pledge is added with security, quantity, `loan_security_price`, `haircut`, `lien_reference`, `mutual_fund_holding` and `purchase_date`; the assignment links both the application and loan passed. It is saved and submitted at once, a message names it, and the name is returned.

**Evidence** [loan_application.py L419–446](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L419-L446) `create_loan_security_assignment`

---

<a id="l-loan-248"></a>

### L-LOAN-248 · Sandbox valuation of proposed pledges

`calculation` · trigger `api:lending.loan_management.doctype.loan_application.loan_application.get_proposed_pledge` · applies to Loan Application · confidence high

Each security given (a list or its JSON text) needs a quantity or an amount. The current price is read; a missing quantity is amount divided by price truncated to a whole number. Amount is then quantity times price, and the post-haircut amount is amount less `haircut` percent truncated. The rows and the sum as `maximum_loan_amount` are returned; nothing is saved and no permission is checked.

**Refused when**

- Refused when a security has neither quantity nor amount.

**Open questions**

- A security without a current price would fail on the division or multiplication.

**Formula**

qty = int(amount / price); post_haircut = int(qty*price - qty*price*haircut/100)

**Evidence** [loan_application.py L450–477](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L450-L477) `get_proposed_pledge`

---

<a id="l-loan-249"></a>

### L-LOAN-249 · Duplicate borrower lookup

`integration` · trigger `api:lending.loan_management.doctype.loan_application.loan_application.check_duplicate_customers, client` · applies to Loan Application, Customer · confidence high

With read permission on `Customer`, returns the names of customers whose `mobile_no` equals the phone or whose `email_id` equals the e-mail supplied; either is enough. With neither value the result is empty. The application form calls it for a Customer application without applicant and offers to fill the first match's details.

**Refused when**

- Refused without read permission on customers.

**Evidence** [loan_application.py L480–502](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L480-L502) `check_duplicate_customers`; [loan_application.js L130–146](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L130-L146) `<module>`

---

<a id="l-loan-250"></a>

### L-LOAN-250 · Name of an imported disbursement

`naming` · trigger `autoname` · applies to Loan Disbursement · confidence high

An imported disbursement (`is_imported`) carrying a `loan_disbursement_id` takes that id as its name; others follow the normal naming.

**Evidence** [loan_disbursement.py L103–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L103-L106) `LoanDisbursement.autoname`

---

<a id="l-loan-251"></a>

### L-LOAN-251 · Order of disbursement validation

`automation` · trigger `validate` · applies to Loan Disbursement · confidence high

Saving a disbursement sets its status, fills missing values, checks the amount, derives the cycle date (lines of credit only), checks the repayment start date, totals the first-instalment charges and assigns a tranche number.

**Evidence** [loan_disbursement.py L108–117](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L108-L117) `LoanDisbursement.validate`

---

<a id="l-loan-252"></a>

### L-LOAN-252 · Draft repayment schedule follows the draft disbursement

`automation` · trigger `on_update, on_trash` · applies to Loan Disbursement · confidence high

Every save of a term disbursement creates or updates its draft repayment schedule. Deleting a draft term disbursement deletes that draft schedule.

**Evidence** [loan_disbursement.py L119–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L119-L126) `LoanDisbursement`; [loan_disbursement.py L146–152](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L146-L152) `LoanDisbursement.get_draft_schedule`; [loan_disbursement.py L123–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L123-L126) `LoanDisbursement.on_trash`

---

<a id="l-loan-253"></a>

### L-LOAN-253 · Data passed to the repayment schedule

`data-model` · trigger `called-by: make_update_draft_schedule` · applies to Loan Disbursement · confidence high

The schedule receives the loan, method, start date, `tenure` as `repayment_periods`, the disbursement date as posting date, frequency, the disbursed amount as both disbursed and current principal, the monthly amount only for Repay Fixed Amount per Period (else 0), the disbursement name and `total_emi_charges` as disbursement charges.

**Evidence** [loan_disbursement.py L128–144](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L128-L144) `LoanDisbursement.get_schedule_details`

---

<a id="l-loan-254"></a>

### L-LOAN-254 · Start date of the draft schedule

`defaulting` · trigger `on_update` · applies to Loan Disbursement · confidence high

If the frequency is Monthly and no start date is set, it is derived from the loan product's cycle day and the disbursement posting date, and moved forward by `moratorium_tenure` months only while the loan is Sanctioned.

**Evidence** [loan_disbursement.py L157–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L157-L168) `LoanDisbursement.make_update_draft_schedule`

---

<a id="l-loan-255"></a>

### L-LOAN-255 · Saving the draft schedule and copying results back

`automation` · trigger `on_update` · applies to Loan Disbursement · confidence high

The draft schedule of this disbursement is updated, or a new one created, and saved with the disbursement's permission flag. Its `monthly_repayment_amount` is written back to the disbursement; while the loan is Sanctioned, `broken_period_interest` and its days are also written, rounded to currency precision (2 when unset).

**Evidence** [loan_disbursement.py L154–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L154-L160) `LoanDisbursement.make_update_draft_schedule`; [loan_disbursement.py L170–182](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L170-L182) `LoanDisbursement.make_update_draft_schedule`

---

<a id="l-loan-256"></a>

### L-LOAN-256 · Submission of a term disbursement

`state` · trigger `on_submit` · applies to Loan Disbursement · confidence high

For a term disbursement, when the loan is already Partially Disbursed, interest is first accrued up to the disbursement date (accrual type Disbursement). Then its Initiated draft schedule is submitted, later tranches are renumbered and schedule statuses updated.

**Evidence** [loan_disbursement.py L184–195](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L184-L195) `LoanDisbursement.on_submit`; [loan_disbursement.py L231–239](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L231-L239) `LoanDisbursement.submit_repayment_schedule`

---

<a id="l-loan-257"></a>

### L-LOAN-257 · Effects common to every disbursement submission

`automation` · trigger `on_submit` · applies to Loan Disbursement · confidence high

The loan amounts and status are updated, then security values, the limit change log, a withheld security deposit, charge demands and ledger entries are processed in that order.

**Evidence** [loan_disbursement.py L196–202](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L196-L202) `LoanDisbursement.on_submit`

---

<a id="l-loan-258"></a>

### L-LOAN-258 · Status of a disbursement

`state` · trigger `validate, on_cancel` · applies to Loan Disbursement · confidence high

A draft disbursement is Draft, a submitted one is set to Submitted and a cancelled one to Cancelled, the last two written directly.

**Evidence** [loan_disbursement.py L204–210](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L204-L210) `LoanDisbursement.set_status`

---

<a id="l-loan-259"></a>

### L-LOAN-259 · Broken period interest difference

`posting` · trigger `on_submit, on_cancel, repost` · applies to Loan Disbursement · confidence high

When `bpi_amount_difference` is positive, the product's `broken_period_interest_recovery_account` receives a negative debit (a credit) of that amount against the `disbursement_account`, with a BPI difference remark. A missing account is refused. This runs only under the Upfront Deduction recovery method.

**Refused when**

- Refused when the broken period interest recovery account is not set.
- Refused when the account is missing for the upfront broken period interest.

**Evidence** [loan_disbursement.py L212–229](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L212-L229) `LoanDisbursement.add_bpi_difference_entry`; [loan_disbursement.py L836–857](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L836-L857) `LoanDisbursement.make_gl_entries`

---

<a id="l-loan-260"></a>

### L-LOAN-260 · Cancelling the schedule of a disbursement

`state` · trigger `on_cancel` · applies to Loan Disbursement · confidence high

The submitted repayment schedule of the disbursement, if any, is cancelled with link checks off, passing on the `reverse_interest_accruals` choice.

**Evidence** [loan_disbursement.py L241–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L241-L254) `LoanDisbursement.cancel_and_delete_repayment_schedule`

---

<a id="l-loan-261"></a>

### L-LOAN-261 · Credit notes for disbursement charges

`posting` · trigger `on_cancel` · applies to Loan Disbursement, Sales Invoice · confidence high

Every submitted sales invoice of this disbursement gets a return invoice with `update_outstanding_for_self` off and the disbursement link cleared. If `reverse_charges` is given, only the items listed there are kept. The credit note is saved, submitted and its status updated.

**Evidence** [loan_disbursement.py L256–280](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L256-L280) `LoanDisbursement.make_credit_note`

---

<a id="l-loan-262"></a>

### L-LOAN-262 · Only the latest tranche schedule stays active

`state` · trigger `on_submit, on_cancel` · applies to Loan Disbursement · confidence high

For term loans that are not lines of credit, the submitted non line-of-credit disbursement with the highest `tranche_number` is the latest: its submitted schedule becomes Active and every other submitted schedule of the loan Outdated, without changing modification stamps. Without any such disbursement nothing changes.

**Evidence** [loan_disbursement.py L282–310](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L282-L310) `LoanDisbursement.update_current_repayment_schedule`; [loan_disbursement.py L334–337](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L334-L337) `LoanDisbursement.on_cancel`

---

<a id="l-loan-263"></a>

### L-LOAN-263 · Activating the submitted schedule

`state` · trigger `on_submit` · applies to Loan Disbursement · confidence high

One submitted schedule of the loan in status Initiated is set to Active (the reverse direction, Active to Initiated, exists for a cancel flag). The lookup is by loan only, not by disbursement.

**Edge cases**

- With no matching schedule the update is issued with no name.

**Evidence** [loan_disbursement.py L313–327](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L313-L327) `LoanDisbursement.update_repayment_schedule_status`

---

<a id="l-loan-264"></a>

### L-LOAN-264 · Order of disbursement cancellation

`state` · trigger `on_cancel` · applies to Loan Disbursement · confidence high

Cancellation first restores the loan amounts, then for a term disbursement cancels its schedule and renumbers tranches, then issues charge credit notes, cancels any security deposit, returns security utilisation, reverses the ledger, ignores GL and Payment Ledger links and sets the status.

**Evidence** [loan_disbursement.py L329–351](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L329-L351) `LoanDisbursement.on_cancel`

---

<a id="l-loan-265"></a>

### L-LOAN-265 · Disbursement date and posting date defaults

`defaulting` · trigger `validate` · applies to Loan Disbursement · confidence high

An empty `disbursement_date` becomes today and `posting_date` is always overwritten with today. An empty `cost_center` takes the company's default.

**Evidence** [loan_disbursement.py L353–360](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L353-L360) `LoanDisbursement.set_missing_values`

---

<a id="l-loan-266"></a>

### L-LOAN-266 · Paying account of a disbursement

`defaulting` · trigger `validate` · applies to Loan Disbursement · confidence high

An empty `disbursement_account` is taken from the `bank_account` ledger account. When a `mode_of_payment` is set, its default account for the company overrides whatever was there.

**Evidence** [loan_disbursement.py L362–370](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L362-L370) `LoanDisbursement.set_missing_values`

---

<a id="l-loan-267"></a>

### L-LOAN-267 · Repayment terms inherited from the loan

`defaulting` · trigger `validate` · applies to Loan Disbursement · confidence high

Unless the loan is a line of credit, the loan's `repayment_frequency` is copied, and an empty start date takes the loan's start date if that is on or after the disbursement date. For Repay Fixed Amount per Period the loan's `monthly_repayment_amount` is copied.

**Evidence** [loan_disbursement.py L372–387](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L372-L387) `LoanDisbursement.set_missing_values`

---

<a id="l-loan-268"></a>

### L-LOAN-268 · Security deposit withheld from the payout

`automation` · trigger `on_submit, on_cancel` · applies to Loan Disbursement, Loan Security Deposit · confidence high

With `withhold_security_deposit`, submission creates and submits a `Loan Security Deposit` whose deposit and available amounts equal `monthly_repayment_amount`. Cancellation cancels that deposit with link checks off and deletes it.

**Evidence** [loan_disbursement.py L389–400](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L389-L400) `LoanDisbursement.withheld_security_deposit`; [loan_disbursement.py L420–425](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L420-L425) `LoanDisbursement.delete_security_deposit`

---

<a id="l-loan-269"></a>

### L-LOAN-269 · Cycle date for line-of-credit drawdowns

`calculation` · trigger `validate` · applies to Loan Disbursement · confidence high

For a line of credit with Monthly frequency and no start date, the date is the last day of the posting month plus `cyclic_day_of_the_month` days; if fewer than `min_days_bw_disbursement_first_repayment` days separate it from the posting date, it becomes the last day of that date's month plus the cycle day.

**Evidence** [loan_disbursement.py L402–418](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L402-L418) `LoanDisbursement.set_cyclic_date`; [loan_disbursement.py L112–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L112-L113) `LoanDisbursement.validate`

---

<a id="l-loan-270"></a>

### L-LOAN-270 · Repayment start date not before disbursement

`validation` · trigger `validate` · applies to Loan Disbursement · confidence high

A `repayment_start_date` earlier than the `disbursement_date` is refused.

**Refused when**

- Refused when the start date precedes the disbursement date.

**Evidence** [loan_disbursement.py L427–431](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L427-L431) `LoanDisbursement.validate_repayment_start_date`

---

<a id="l-loan-271"></a>

### L-LOAN-271 · Charges added to the first instalment

`calculation` · trigger `validate` · applies to Loan Disbursement · confidence high

`total_emi_charges` is the sum of the `amount` of disbursement charge rows whose treatment is Add to first repayment.

**Evidence** [loan_disbursement.py L433–439](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L433-L439) `LoanDisbursement.calculate_total_emi_charges`

---

<a id="l-loan-272"></a>

### L-LOAN-272 · Tranche number assignment

`calculation` · trigger `validate` · applies to Loan Disbursement · confidence high

For a disbursement that is not a line of credit and has no tranche number (0), the number is 1 plus the count of submitted non line-of-credit disbursements of the loan dated earlier, or on the same date and created earlier.

**Evidence** [loan_disbursement.py L441–467](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L441-L467) `LoanDisbursement.assign_tranche_number`

---

<a id="l-loan-273"></a>

### L-LOAN-273 · Renumbering later tranches

`state` · trigger `on_submit, on_cancel` · applies to Loan Disbursement · confidence high

Later submitted non line-of-credit disbursements (by date, then creation) are renumbered consecutively without touching modification stamps: on submit starting at this tranche plus 1, on cancel starting at this tranche number, after setting this one to 0. Lines of credit are skipped.

**Evidence** [loan_disbursement.py L469–509](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L469-L509) `LoanDisbursement.update_future_disbursements`

---

<a id="l-loan-274"></a>

### L-LOAN-274 · No drawdown while a shortfall is open

`validation` · trigger `validate` · applies to Loan Disbursement · confidence high

A disbursement is refused while the loan has a `Loan Security Shortfall` in status Pending, Notified, Escalated or Sale Triggered.

**Refused when**

- Refused while a security shortfall is open.

**Evidence** [loan_disbursement.py L511–518](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L511-L518) `LoanDisbursement.validate_disbursal_amount`; [loan_disbursement.py L1001–1008](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1001-L1008) `get_open_shortfall`; [loan_security_shortfall.py L49–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L49-L49) `<module>`

---

<a id="l-loan-275"></a>

### L-LOAN-275 · Disbursement amount limits

`validation` · trigger `validate` · applies to Loan Disbursement · confidence high

The amount must be non-zero. It may not exceed the possible disbursal amount, except for an unsecured line of credit. For a line of credit the disbursement date must lie within `limit_applicable_start` and `limit_applicable_end` inclusive. A non-zero `available_limit_amount` of the loan is also a ceiling; a zero one is not checked.

**Refused when**

- Refused when the disbursed amount is zero.
- Refused when it exceeds the loan limit or security value.
- Refused when a line-of-credit date is outside the limit period.
- Refused when it exceeds the available limit.

**Evidence** [loan_disbursement.py L520–551](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L520-L551) `LoanDisbursement.validate_disbursal_amount`

---

<a id="l-loan-276"></a>

### L-LOAN-276 · Utilisation log for line-of-credit drawdowns

`automation` · trigger `on_submit` · applies to Loan Limit Change Log · confidence high

A line-of-credit disbursement writes a limit change log (event Disbursement, value type Utilized Limit Amount) with the disbursed amount and date.

**Evidence** [loan_disbursement.py L553–561](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L553-L561) `LoanDisbursement.create_loan_limit_change_log`

---

<a id="l-loan-277"></a>

### L-LOAN-277 · Loan figures written after a disbursement or its cancellation

`state` · trigger `on_submit, on_cancel` · applies to Loan · confidence high

The loan's `disbursement_date`, `disbursed_amount`, status, `total_payment`, `total_interest_payable`, available and utilized limit are written directly from the submit or cancel calculation.

**Evidence** [loan_disbursement.py L563–614](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L563-L614) `LoanDisbursement.set_status_and_amounts`

---

<a id="l-loan-278"></a>

### L-LOAN-278 · Loan totals restored on cancellation

`calculation` · trigger `on_cancel` · applies to Loan · confidence high

Disbursed amount is reduced by this disbursement. For a term loan, each row of this disbursement's submitted schedule is subtracted from total payment and interest; if there is none, the totals are the sums over the loan's other submitted schedules (0 when none). For a non-term loan total payment is reduced by the amount. Outside lines of credit, when the loan had disbursed more than `loan_amount`, total payment is further reduced by the excess, capped at this disbursement.

**Evidence** [loan_disbursement.py L616–658](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L616-L658) `LoanDisbursement.get_values_on_cancel`

---

<a id="l-loan-279"></a>

### L-LOAN-279 · Loan status and limits after cancellation

`state` · trigger `on_cancel` · applies to Loan · confidence high

A line of credit becomes Active. Otherwise the loan is Sanctioned when the remaining disbursed amount is 0 or less, Disbursed when it reaches the loan amount, else Partially Disbursed. The available limit is raised and the utilized limit lowered by the amount.

**Evidence** [loan_disbursement.py L660–680](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L660-L680) `LoanDisbursement.get_values_on_cancel`

---

<a id="l-loan-280"></a>

### L-LOAN-280 · Interest accrued before a further demand-loan drawdown

`automation` · trigger `on_submit` · applies to Loan Disbursement · confidence high

For a loan that is not a term loan and is already Disbursed or Partially Disbursed, interest is accrued up to the day before the disbursement date (accrual type Disbursement).

**Evidence** [loan_disbursement.py L693–698](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L693-L698) `LoanDisbursement.get_values_on_submit`

---

<a id="l-loan-281"></a>

### L-LOAN-281 · Loan totals after a disbursement

`calculation` · trigger `on_submit` · applies to Loan · confidence high

Disbursed amount is the old value plus this one. A line-of-credit loan keeps its totals; other loans restart from 0. For a term disbursement, rows of its schedule with payment date on or after the start date add their total payment and interest, each rounded to currency precision (2 when unset). A non-term loan's total payment is the disbursed total.

**Edge cases**

- For a term loan with several tranches the totals reflect only the schedule of the new disbursement.

**Evidence** [loan_disbursement.py L682–707](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L682-L707) `LoanDisbursement.get_values_on_submit`

---

<a id="l-loan-282"></a>

### L-LOAN-282 · Loan status and limits after a disbursement

`state` · trigger `on_submit` · applies to Loan · confidence high

A line-of-credit disbursement leaves the loan Active; otherwise the loan is Disbursed when the disbursed total reaches the loan amount, else Partially Disbursed. When the loan has a `maximum_limit_amount`, the available limit falls and the utilized limit rises by the amount; otherwise both are set to 0.

**Evidence** [loan_disbursement.py L709–743](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L709-L743) `LoanDisbursement.get_values_on_submit`

---

<a id="l-loan-283"></a>

### L-LOAN-283 · Security utilisation follows disbursements and repayments

`calculation` · trigger `on_submit, on_cancel` · applies to Loan Security, Loan Disbursement, Loan Repayment · confidence high

Only for secured loans, the amount is spread over the distinct securities pledged to the loan: on submission utilised value rises and available falls, capped at the original value, the remainder going to the next security; cancellation reverses it. Values are rounded to currency precision.

**Evidence** [loan_disbursement.py L198–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L198-L198) `LoanDisbursement.on_submit`; [loan_security_assignment.py L425–499](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L425-L499) `update_loan_securities_values`

---

<a id="l-loan-284"></a>

### L-LOAN-284 · Shape of disbursement ledger rows

`posting` · trigger `called-by: make_gl_entries` · applies to Loan Disbursement · confidence high

Each movement is a pair: the account debited by the amount and the counter account with the negative debit. Against voucher is the loan unless an invoice is given for the first row. Party is set only on Receivable or Payable accounts. The posting date is the disbursement's when submitted, otherwise today (so reversals use today).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | first account | counter account | as passed | reverse entries |

**Evidence** [loan_disbursement.py L745–790](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L745-L790) `LoanDisbursement.add_gl_entry`

---

<a id="l-loan-285"></a>

### L-LOAN-285 · Charge demands when accounting is off

`automation` · trigger `on_submit` · applies to Loan Demand · confidence high

Only when loan accounting is disabled for the company (and not on cancel or repost), each disbursement charge raises a Charges demand dated the disbursement date, since no sales invoice is created.

**Evidence** [loan_disbursement.py L792–801](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L792-L801) `LoanDisbursement.make_demand_for_disbursement_charges`

---

<a id="l-loan-286"></a>

### L-LOAN-286 · Principal payout posting

`posting` · trigger `on_submit, on_cancel, repost` · applies to Loan Disbursement · confidence high

Nothing is posted when loan accounting is off. The `loan_account` is debited and the bank account credited with the disbursed amount; the bank account is the `disbursement_account`, or the `refund_account` on cancel when set. A cancel merges the rows before reversing, and imported disbursements are skipped by the loan controller.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | loan account | disbursement bank account | disbursed amount | reverse entries |

**Evidence** [loan_disbursement.py L803–817](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L803-L817) `LoanDisbursement.make_gl_entries`; [loan_disbursement.py L904–908](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L904-L908) `LoanDisbursement.make_gl_entries`; [loan_controller.py L21–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/controllers/loan_controller.py#L21-L26) `LoanController.make_gl_entries`

---

<a id="l-loan-287"></a>

### L-LOAN-287 · Deductions from the payout

`posting` · trigger `on_submit, on_cancel, repost` · applies to Loan Disbursement · confidence high

A withheld deposit credits the product's `security_deposit_account` with the monthly repayment amount against the bank. Under the Upfront Deduction method a non-zero broken period interest is credited to the recovery account, rounded to currency precision, against the bank; a missing account is refused.

**Refused when**

- Refused when the recovery account is missing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | bank account | security deposit and broken period interest accounts | deposit and interest | reverse entries |

**Evidence** [loan_disbursement.py L819–855](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L819-L855) `LoanDisbursement.make_gl_entries`

---

<a id="l-loan-288"></a>

### L-LOAN-288 · Charges invoiced and netted from the payout

`posting` · trigger `on_submit, on_cancel` · applies to Loan Disbursement · confidence high

On submission (not repost) a sales invoice is raised for the charges, with a customer only for Customer applicants. Each submitted non-return invoice of this disbursement then debits the bank and credits its `debit_to` account with its grand total. On cancel the rows are built from all submitted return invoices of the loan, not only this disbursement's.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | bank account | invoice receivable account | absolute grand total | reverse entries |

**Evidence** [loan_disbursement.py L859–891](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L859-L891) `LoanDisbursement.make_gl_entries`

---

<a id="l-loan-289"></a>

### L-LOAN-289 · Partner share of a co-lent disbursement

`posting` · trigger `on_submit, on_cancel` · applies to Loan Disbursement · confidence high

When the disbursement's `loan_partner` has `enable_partner_accounting`, the partner's `receivable_account` is debited and `credit_account` credited with the disbursed amount times `partner_loan_share_percentage` divided by 100.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | partner receivable | partner credit account | disbursed amount * share / 100 | reverse entries |

**Evidence** [loan_disbursement.py L893–902](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L893-L902) `LoanDisbursement.make_gl_entries`

---

<a id="l-loan-290"></a>

### L-LOAN-290 · Sales invoice for loan charges

`posting` · trigger `called-by: disbursement, repayment, restructure, sale proceeds, apply_charge` · applies to Sales Invoice · confidence high

With no charges nothing happens. Otherwise an invoice dated today (value and due date the given date, conversion rate 1) is built against the loan with one line per charge at its amount, income account from the product's `Loan Charges` row or else the item's company default. Default payment terms are ignored; it is saved and submitted.

**Porting notes**

- The receivable account is taken from the charge only when the third argument equals Loan Disbursement, but the disbursement passes its own name there, so it is not applied for disbursements.
- The `apply_charge` endpoint passes one argument more than the function accepts, which would fail.

**Open questions**

- Whether apply_charge with accounting enabled works at all.

**Evidence** [loan_disbursement.py L911–958](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L911-L958) `make_sales_invoice_for_charge`; [api.py L139–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L139-L148) `apply_charge`; [loan_disbursement.py L860–867](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L860-L867) `LoanDisbursement.make_gl_entries`

---

<a id="l-loan-291"></a>

### L-LOAN-291 · Value of pledged securities

`calculation` · trigger `called-by: calculate_disbursal_amount, shortfall check` · applies to Loan Security · confidence high

Current prices are those whose validity window contains now. For each pledged security the value is price times quantity times (100 minus `haircut`) percent; in a shortfall check the loan-to-value ratio (of the security, else its type) replaces that percentage. A security without price or ratio counts 0.

**Formula**

value = sum(price * qty * (100 - haircut) / 100)

**Evidence** [loan_disbursement.py L961–998](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L961-L998) `get_total_pledged_security_value`

---

<a id="l-loan-292"></a>

### L-LOAN-292 · Reading the drawable amount

`integration` · trigger `api:lending.loan_management.doctype.loan_disbursement.loan_disbursement.get_disbursal_amount` · applies to Loan Disbursement · confidence high

A user with read permission on the loan receives the calculated disbursal amount (and pending principal) for it.

**Refused when**

- Refused without read permission on the loan.

**Evidence** [loan_disbursement.py L1011–1015](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1011-L1015) `get_disbursal_amount`

---

<a id="l-loan-293"></a>

### L-LOAN-293 · Drawable amount: pending principal and security value

`calculation` · trigger `called-by: validate_disbursal_amount, get_disbursal_amount, borrower portal` · applies to Loan Disbursement · confidence high

The loan row is locked. A secured loan with an open shortfall yields 0 (a single number, not a pair). Pending principal is the available limit for a line of credit, else the computed pending principal. For a secured loan the security value is either the current-price value, or the summed `maximum_loan_value` of its assignments (else the loan's `maximum_loan_amount`) less the sold value, not below 0. An unsecured loan uses `loan_amount`.

**Evidence** [loan_disbursement.py L1018–1063](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1018-L1063) `calculate_disbursal_amount`; [loan_disbursement.py L1080–1089](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1080-L1089) `get_maximum_amount_as_per_pledged_security`

---

<a id="l-loan-294"></a>

### L-LOAN-294 · Drawable amount: final figure

`calculation` · trigger `called-by: validate_disbursal_amount` · applies to Loan Disbursement · confidence high

The amount is security value minus pending principal. A secured line of credit whose pending figure exceeds the security value gets the whole security value. A term loan that is not a line of credit and has a positive result gets `loan_amount` minus `disbursed_amount`, replacing the security figure.

**Evidence** [loan_disbursement.py L1065–1077](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1065-L1077) `calculate_disbursal_amount`

---

<a id="l-loan-295"></a>

### L-LOAN-295 · Pending principal of a loan

`calculation` · trigger `called-by: calculate_disbursal_amount` · applies to Loan · confidence high

A Cancelled loan has 0. Disbursed, Closed, Active, Written Off and Settled loans that are not lines of credit use total payment plus debit adjustments minus credit adjustments, principal paid and interest payable. Other cases use disbursed amount plus debit adjustments minus credit adjustments and principal paid. Results are rounded to currency precision.

**Evidence** [loan_repayment.py L2907–2942](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2942) `get_pending_principal_amount`; [loan_disbursement.py L1046–1052](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1046-L1052) `calculate_disbursal_amount`

---

<a id="l-loan-296"></a>

### L-LOAN-296 · Maximum loan value from assignments

`calculation` · trigger `called-by: calculate_disbursal_amount` · applies to Loan Disbursement · confidence high

The sum of `maximum_loan_value` over all security assignments linked to the loan, with no filter on document status or assignment status; 0 when there are none.

**Evidence** [loan_disbursement.py L1080–1089](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1080-L1089) `get_maximum_amount_as_per_pledged_security`

---

<a id="l-loan-297"></a>

### L-LOAN-297 · Value of securities already sold

`calculation` · trigger `called-by: calculate_disbursal_amount` · applies to Loan Disbursement · confidence high

Value per unit of each security is the summed post-haircut amount divided by quantity over submitted Pledged or Repossessed assignments of the loan. The sold value is each submitted sale's sold quantity times that unit value, 0 for securities without one.

**Evidence** [loan_disbursement.py L1092–1118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L1092-L1118) `get_sold_security_value`

---

<a id="l-loan-298"></a>

### L-LOAN-298 · Partner share and base rate ranges

`validation` · trigger `validate` · applies to Loan Partner · confidence high

`partner_loan_share_percentage` and `partner_base_interest_rate` are mandatory and must be from 1 to 99 inclusive.

**Refused when**

- Refused when either is empty or outside 1 to 99.

**Evidence** [loan_partner.py L67–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L67-L76) `LoanPartner`

---

<a id="l-loan-299"></a>

### L-LOAN-299 · FLDG percentages required by guarantee type

`validation` · trigger `validate` · applies to Loan Partner · confidence high

Depending on `type_of_fldg_applicable`, the fixed deposit percentage, the corporate guarantee percentage, or both must be from 1 to 99. With no type chosen neither is checked.

**Refused when**

- Refused when a required guarantee percentage is outside 1 to 99.

**Evidence** [loan_partner.py L78–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L78-L92) `LoanPartner.validate_percentage_and_interest_fields`

---

<a id="l-loan-300"></a>

### L-LOAN-300 · Shareable rows: uniqueness and collection split

`validation` · trigger `validate` · applies to Loan Partner · confidence high

A `shareable_type` may appear once. A row shared by Collection Percentage needs partner and company collection percentages from 1 to 99, and its loan amount percentage fields are reset to 0.

**Refused when**

- Refused when a shareable type is repeated.
- Refused when a collection percentage is outside 1 to 99.

**Evidence** [loan_partner.py L94–115](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L94-L115) `LoanPartner.validate_shareables`

---

<a id="l-loan-301"></a>

### L-LOAN-301 · Shareable rows by loan amount percentage

`validation` · trigger `validate` · applies to Loan Partner · confidence high

A row shared by Loan Amount Percentage needs `partner_loan_amount_percentage` from 1 to 99; a minimum percentage, when given, must be in the same range. Its collection percentages are reset to 0.

**Refused when**

- Refused when the partner loan amount percentage is missing or out of range.
- Refused when the minimum percentage is out of range.

**Evidence** [loan_partner.py L116–138](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L116-L138) `LoanPartner.validate_shareables`

---

<a id="l-loan-302"></a>

### L-LOAN-302 · Partner payout: accounts and balances read

`report` · trigger `api:lending.loan_management.doctype.loan_partner.loan_partner.get_colender_payout_details` · applies to Loan Partner · confidence high

For a posting date, the FLDG, credit and interest share accounts of all partners are collected. GL rows up to that date on those accounts, excluding Loan Disbursement vouchers, are summed per against voucher and account. Cancelled rows are not filtered out, and no permission is checked.

**Evidence** [loan_partner.py L141–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L141-L148) `get_colender_payout_details`; [loan_partner.py L237–285](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L237-L285) `get_payable_balances`; [loan_partner.py L257–278](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L257-L278) `get_account_details_and_map`

---

<a id="l-loan-303"></a>

### L-LOAN-303 · Partner payout: figures per loan

`report` · trigger `api:lending.loan_management.doctype.loan_partner.loan_partner.get_colender_payout_details` · applies to Loan Partner · confidence high

For each loan the current dues (principal outstanding, accrued and overdue interest, penalty, charges) and FLDG trigger date are listed; total overdue is interest plus penalty plus charges. A balance on the loan partner's FLDG account adds debit minus credit to payable FLDG, debit to invoked and credit to paid; on the credit account to payable principal, EMI and total; on the interest share account to payable interest, EMI and total.

**Edge cases**

- A loan for which no current dues are returned has empty overdue figures, and adding them together would fail.

**Evidence** [loan_partner.py L150–207](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L150-L207) `get_colender_payout_details`; [loan_partner.py L210–234](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L210-L234) `get_initial_balances`; [loan_partner.py L287–309](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L287-L309) `get_partner_map`; [loan_partner.py L303–309](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L303-L309) `get_account_type`

---

<a id="l-loan-304"></a>

### L-LOAN-304 · Minimum first-repayment gap from company

`defaulting` · trigger `before_validate` · applies to Loan Product · confidence high

When a loan product has no value (not even 0) for `min_days_bw_disbursement_first_repayment`, the company's non-zero value is copied.

**Evidence** [loan_product.py L87–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L87-L89) `LoanProduct.before_validate`; [loan_product.py L97–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L97-L105) `LoanProduct.set_missing_values`

---

<a id="l-loan-305"></a>

### L-LOAN-305 · Product account checks

`validation` · trigger `validate` · applies to Loan Product · confidence high

Only when loan accounting is enabled: each set payment, loan, interest income and penalty income account must belong to the product's company (accounts without company pass), and the loan and payment accounts must differ.

**Refused when**

- Refused when an account belongs to another company.
- Refused when loan account and payment account are the same.

**Evidence** [loan_product.py L91–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L91-L93) `LoanProduct.validate`; [loan_product.py L107–128](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L107-L128) `LoanProduct.validate_accounts`

---

<a id="l-loan-306"></a>

### L-LOAN-306 · Negative rates are refused

`validation` · trigger `validate` · applies to Loan Product · confidence high

`rate_of_interest` and `penalty_interest_rate` may not be negative.

**Refused when**

- Refused when a rate is negative.

**Evidence** [loan_product.py L94–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L94-L94) `LoanProduct.validate`; [loan_product.py L130–133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L130-L133) `LoanProduct.validate_rates`

---

<a id="l-loan-307"></a>

### L-LOAN-307 · Collection offset sequences are mandatory

`validation` · trigger `validate` · applies to Loan Product · confidence high

The offset sequences for standard and sub-standard assets must each be set on the product or on its company.

**Settings**

- Company offset sequences are the fallback.

**Refused when**

- Refused when a sequence is set in neither place.

**Evidence** [loan_product.py L95–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L95-L95) `LoanProduct.validate`; [loan_product.py L135–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L135-L151) `LoanProduct.validate_demand_offset_sequences`

---

<a id="l-loan-308"></a>

### L-LOAN-308 · Accounts mandatory with loan accounting

`validation` · trigger `before_validate` · applies to Loan Product · confidence high

With loan accounting enabled, disbursement, payment, loan, security deposit, customer refund, interest income, accrued, waiver and receivable, broken period recovery, penalty income, accrued, waiver and receivable, write-off and write-off recovery accounts are all required; the refusal lists every missing one.

**Refused when**

- Refused listing the missing accounts.

**Evidence** [loan_product.py L153–189](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L153-L189) `LoanProduct.set_optional_accounts`

---

<a id="l-loan-309"></a>

### L-LOAN-309 · Default accounts of a charge type

`defaulting` · trigger `api:lending.loan_management.doctype.loan_product.loan_product.get_default_charge_accounts` · applies to Loan Product · confidence high

Returns the company `Item Default` accounts of the charge item as income, receivable, waiver, write-off and suspense accounts; the product form fills the charge row with them. No permission is checked.

**Open questions**

- Without an Item Default row for the company the call would fail.

**Evidence** [loan_product.py L192–214](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L192-L214) `get_default_charge_accounts`

---

<a id="l-loan-310"></a>

### L-LOAN-310 · Additional interest may share regular accounts

`defaulting` · trigger `called-by: posting routines` · applies to Loan Product · confidence high

Product accounts are read with caching. When `same_as_regular_interest_accounts` is on, each requested additional-interest account (income, accrued, receivable, suspense, waiver) is replaced by the corresponding regular interest account. A single-account lookup returns nothing for an empty field name.

**Evidence** [loan_product.py L217–244](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L217-L244) `get_loan_product_accounts`; [loan_product.py L241–244](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L241-L244) `get_loan_product_account`

---

<a id="l-loan-311"></a>

### L-LOAN-311 · Suspense account required for NPA moves

`validation` · trigger `called-by: suspense routines` · applies to Loan Product · confidence high

If the needed suspense account is empty the operation is refused, naming the field; with shared accounts the regular field is named.

**Refused when**

- Refused when the suspense account is not set.

**Evidence** [loan_product.py L247–258](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L247-L258) `validate_suspense_account`

---

<a id="l-loan-312"></a>

### L-LOAN-312 · Refund dating and cost center

`defaulting` · trigger `validate` · applies to Loan Refund · confidence high

Saving a refund sets `posting_date` to today and fills an empty cost center with the company default. No refund amount limit is checked here.

**Evidence** [loan_refund.py L45–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L45-L52) `LoanRefund`

---

<a id="l-loan-313"></a>

### L-LOAN-313 · Net paid amount limit is defined but not applied

`validation` · trigger `none (call is commented out)` · applies to Loan Refund · confidence high

A check that the refund does not exceed the loan's total amount paid minus refunds already made exists but validation does not call it.

**Refused when**

- The refusal for exceeding the net paid amount is never reached from validation.

**Evidence** [loan_refund.py L45–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L45-L58) `LoanRefund`; [loan_repayment.py L3546–3555](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3546-L3555) `get_net_paid_amount`; [loan_refund.py L54–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L54-L58) `LoanRefund.validate_refund_amount`

---

<a id="l-loan-314"></a>

### L-LOAN-314 · Refund submission and cancellation

`state` · trigger `on_submit, on_cancel` · applies to Loan Refund · confidence high

Submission updates the loan balances and posts the ledger. Cancellation reverses the balance update, ignores GL and Payment Ledger links and reverses the ledger.

**Evidence** [loan_refund.py L60–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L60-L70) `LoanRefund`; [loan_refund.py L60–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L60-L62) `LoanRefund.on_submit`; [loan_refund.py L64–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L64-L70) `LoanRefund.on_cancel`

---

<a id="l-loan-315"></a>

### L-LOAN-315 · Cancelling a version 15 refund

`state` · trigger `on_cancel` · applies to Loan Refund · confidence high

A refund without `loan_product` (from the old version) has the refund amount subtracted from the loan's `debit_adjustment_amount` and its own ledger entries reversed.

**Evidence** [loan_refund.py L67–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L67-L79) `LoanRefund`; [loan_refund.py L72–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L72-L79) `LoanRefund.cancel_v15_refund`

---

<a id="l-loan-316"></a>

### L-LOAN-316 · Excess amount refund

`calculation` · trigger `on_submit, on_cancel` · applies to Loan Refund · confidence high

For `is_excess_amount_refund`, the loan's `excess_amount_paid` is reduced by the refund (raised on cancel). A result of 0 closes the loan; a negative result is refused.

**Refused when**

- Refused when more than the excess paid would be refunded.

**Edge cases**

- Cancelling a refund that closed the loan restores the excess figure but does not reopen the loan or its schedule.

**Evidence** [loan_refund.py L81–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L81-L86) `LoanRefund.update_outstanding_amount`; [loan_refund.py L98–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L98-L107) `LoanRefund.update_outstanding_amount`; [loan_refund.py L125–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L125-L125) `LoanRefund.update_outstanding_amount`

---

<a id="l-loan-317"></a>

### L-LOAN-317 · Security deposit and other refunds

`calculation` · trigger `on_submit, on_cancel` · applies to Loan Refund · confidence high

Otherwise the loan's `refund_amount` is raised by the refund (lowered on cancel). For a security refund, submission is refused above the `available_amount` of the loan's deposit, and every deposit record of the loan has its available amount reduced and refunded amount increased by the refund (reversed on cancel).

**Refused when**

- Refused when the refund exceeds the available deposit.

**Evidence** [loan_refund.py L87–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L87-L101) `LoanRefund.update_outstanding_amount`; [loan_refund.py L108–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L108-L125) `LoanRefund.update_outstanding_amount`

---

<a id="l-loan-318"></a>

### L-LOAN-318 · Closing a fully refunded loan

`state` · trigger `on_submit, on_cancel` · applies to Loan Refund · confidence high

The loan is set to Closed with `closure_date` the refund's `value_date`, and its active submitted schedule is set to Closed.

**Evidence** [loan_refund.py L127–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L127-L135) `LoanRefund.mark_loan_as_closed`

---

<a id="l-loan-319"></a>

### L-LOAN-319 · Refund ledger entries

`posting` · trigger `on_submit, on_cancel` · applies to Loan Refund · confidence high

With loan accounting on, the product must have a `customer_refund_account`. The `refund_account` is credited, and the deposit account (security refund) or the customer refund account (all others) debited with the refund amount; only the debit row carries the party. Entries reference the loan, are not merged and are reversed on cancel.

**Refused when**

- Refused when the customer refund account is missing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | security deposit or customer refund account | refund account | refund amount | reverse entries |

**Evidence** [loan_refund.py L137–196](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L137-L196) `LoanRefund.make_gl_entries`

---

<a id="l-loan-320"></a>

### L-LOAN-320 · Branch transfer prerequisites and loan selection

`validation` · trigger `validate` · applies to Loan Transfer · confidence high

Branch must be set up as an accounting dimension. With no loans listed, all submitted loans of the from-branch (and applicant, if given) are added; none found is refused.

**Refused when**

- Refused when Branch is not an accounting dimension.
- Refused when no loan is found.

**Evidence** [loan_transfer.py L35–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L35-L57) `LoanTransfer`; [loan_transfer.py L35–45](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L35-L45) `LoanTransfer.validate`; [loan_transfer.py L47–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L47-L57) `LoanTransfer.validate_branch_accounting_dimension`

---

<a id="l-loan-321"></a>

### L-LOAN-321 · Loans of a branch

`data-model` · trigger `api:lending.loan_management.doctype.loan_transfer.loan_transfer.get_loans` · applies to Loan Transfer · confidence high

With read permission on loans, returns submitted loans whose branch dimension equals the branch, filtered by applicant when given.

**Refused when**

- Refused without read permission on loans.

**Evidence** [loan_transfer.py L177–191](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L177-L191) `get_loans`

---

<a id="l-loan-322"></a>

### L-LOAN-322 · Branch transfer on submit

`state` · trigger `on_submit` · applies to Loan Transfer · confidence high

Each listed loan's branch field is set to `to_branch`, then a long-queue job after commit creates and submits journal entries, only when loan accounting is enabled.

**Evidence** [loan_transfer.py L69–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L69-L89) `LoanTransfer`; [loan_transfer.py L171–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L171-L174) `LoanTransfer.on_submit_actions`; [loan_transfer.py L78–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L78-L89) `LoanTransfer.update_branch`

---

<a id="l-loan-323"></a>

### L-LOAN-323 · Balances moved by a transfer

`calculation` · trigger `called-by: on_submit_actions` · applies to Loan Transfer · confidence high

Per loan and account, the account-currency debit minus credit of non-cancelled GL rows against the loan, carrying the from-branch and dated up to `transfer_date`, is taken.

**Evidence** [loan_transfer.py L59–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L59-L67) `LoanTransfer.get_balances_and_make_journal_entry`; [loan_transfer.py L194–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L194-L241) `get_balances_based_on_dimensions`

---

<a id="l-loan-324"></a>

### L-LOAN-324 · Transfer journal entry

`posting` · trigger `called-by: on_submit_actions` · applies to Loan Transfer · confidence high

One journal entry per loan (an existing one is reused with rows cleared), dated the transfer date. Each balance with absolute value above 0.01 gives two lines on the same account: a debit of the balance under `to_branch` and a credit under `from_branch`, referencing the loan, with party only for Receivable or Payable accounts. It is saved if it has lines and then submitted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | account in destination branch | same account in source branch | balance in account currency | cancel the journal entry |

**Evidence** [loan_transfer.py L112–169](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L112-L169) `LoanTransfer.make_update_journal_entry`; [loan_transfer.py L99–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L99-L110) `LoanTransfer.submit_cancel_journal_entries`

---

<a id="l-loan-325"></a>

### L-LOAN-325 · Cancelling a branch transfer

`state` · trigger `on_cancel` · applies to Loan Transfer · confidence high

A long-queue job after commit sets each loan back to `from_branch` and, with accounting enabled, cancels the transfer's journal entries.

**Evidence** [loan_transfer.py L91–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L91-L110) `LoanTransfer`; [loan_transfer.py L83–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L83-L84) `LoanTransfer.update_branch`; [loan_transfer.py L94–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L94-L97) `LoanTransfer.cancel_functions`

---

<a id="l-loan-326"></a>

### L-LOAN-326 · Margin call run

`automation` · trigger `called-by: create_process_loan_security_shortfall (daily)` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

After a shortfall process is submitted (only when secured loans or pledges exist), and only if `enable_margin_call` is on, each shortfall in Pending, Notified, Escalated or Sale Triggered is processed with the configured `margin_cure_days`, each under a savepoint; a failure is rolled back and logged and the run continues.

**Settings**

- Lending Settings `enable_margin_call`, `margin_cure_days`.

**Evidence** [margin_call.py L12–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L12-L34) `process_open_shortfalls`; [process_loan_security_shortfall.py L54–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L54-L67) `create_process_loan_security_shortfall`

---

<a id="l-loan-327"></a>

### L-LOAN-327 · Margin call skips

`state` · trigger `called-by: process_open_shortfalls` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

The shortfall is row-locked. Nothing happens if its status is no longer one of those four or it has `missing_price`, or if it is applicant-wide (no loan) while the applicant has an open loan-wise shortfall.

**Evidence** [margin_call.py L37–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L37-L50) `MarginCall`; [margin_call.py L76–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L76-L85) `MarginCall.has_open_loan_shortfall`

---

<a id="l-loan-328"></a>

### L-LOAN-328 · First margin notice

`automation` · trigger `called-by: process_open_shortfalls` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

A shortfall without `notified_on` is notified; if its status is Sale Triggered a sale is drafted too, even when the notice could not be sent. Nothing else happens in that run.

**Evidence** [margin_call.py L52–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L52-L58) `MarginCall.process`

---

<a id="l-loan-329"></a>

### L-LOAN-329 · Reminder, escalation and repeat sale drafting

`state` · trigger `called-by: process_open_shortfalls` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

A missing `cure_by` is set from the notice date plus the cure working days. A Notified shortfall past `cure_by` is escalated; with 2 or fewer days left and no `reminded_on` it is reminded once. Escalated and Sale Triggered shortfalls get a sale drafted again if none is open.

**Evidence** [margin_call.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L13-L13) `<module>`; [margin_call.py L60–74](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L60-L74) `MarginCall.process`; [margin_call.py L87–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L87-L90) `MarginCall.remind`; [margin_call.py L111–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L111-L113) `MarginCall.escalate`

---

<a id="l-loan-330"></a>

### L-LOAN-330 · Sending the margin call notice

`automation` · trigger `called-by: MarginCall.process` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

Without an applicant e-mail, `email_missing` is set once (saved so that alerts fire) and no notice is sent. Otherwise the flag is cleared, `notified_on` is now, `cure_by` is today plus the cure working days, Pending becomes Notified, the record is saved and the `notify_margin_call` notification is run.

**Evidence** [margin_call.py L92–109](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L92-L109) `MarginCall.notify`

---

<a id="l-loan-331"></a>

### L-LOAN-331 · Drafting the security sale

`automation` · trigger `called-by: escalate, process` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

Only a loan-wise shortfall gets a sale, and only if it has no uncancelled sale still short of Proceeds Applied. The draft has reason Margin Call Not Cured, dated today, with items prefilled, mandatory checks skipped and permissions ignored.

**Evidence** [margin_call.py L115–136](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L115-L136) `MarginCall.draft_sale`

---

<a id="l-loan-332"></a>

### L-LOAN-332 · Holiday calendar for cure periods

`defaulting` · trigger `called-by: MarginCall` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

The holiday list is the default list of the loan's company, or of the default company for an applicant-wide shortfall.

**Evidence** [margin_call.py L138–144](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L138-L144) `MarginCall.get_holiday_list`

---

<a id="l-loan-333"></a>

### L-LOAN-333 · Adding working days

`calculation` · trigger `called-by: margin call, price validity` · applies to Loan Security Shortfall, Loan Security Price · confidence high

Starting at the date, each of the given number of days advances one day and then skips every date in the holiday list (holidays after the start date). Weekends count unless listed. Zero days returns the start date.

**Evidence** [utils.py L492–509](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L492-L509) `add_working_days`

---

<a id="l-loan-334"></a>

### L-LOAN-334 · Loan entries offered for bank clearance

`report` · trigger `hook:get_payment_entries_for_bank_clearance` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

Submitted disbursements from the account (credit = net bank amount) and submitted repayments into it (debit = amount paid) within the date range are listed, only uncleared ones unless reconciled entries are wanted; salary-recovered repayments are excluded when that column exists.

**Evidence** [utils.py L12–73](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L12-L73) `get_payment_entries_for_bank_clearance`; [hooks.py L275–277](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L275-L277) `<module>`

---

<a id="l-loan-335"></a>

### L-LOAN-335 · Matching loan vouchers to bank transactions

`integration` · trigger `hook:get_matching_queries` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

Disbursements are matched only to withdrawals when `loan_disbursement` is among the document types, repayments only to deposits when `loan_repayment` is.

**Evidence** [utils.py L76–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L76-L105) `get_matching_queries`; [hooks.py L271–271](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L271-L271) `<module>`

---

<a id="l-loan-336"></a>

### L-LOAN-336 · Disbursement match candidates and ranking

`integration` · trigger `called-by: get_matching_queries` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

Uncleared submitted disbursements from the bank account are ranked 1, plus 1 for an equal reference number, plus 1 for the same party. With exact match the net bank amount must equal the unallocated amount, otherwise it must be positive.

**Evidence** [utils.py L108–157](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L108-L157) `get_ld_matching_query`

---

<a id="l-loan-337"></a>

### L-LOAN-337 · Repayment match candidates and ranking

`integration` · trigger `called-by: get_matching_queries` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

Uncleared submitted repayments into the account (not from salary) are ranked the same way, matching `amount_paid` exactly or any positive amount.

**Evidence** [utils.py L160–209](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L160-L209) `get_lr_matching_query`

---

<a id="l-loan-338"></a>

### L-LOAN-338 · Bank clearance summary rows

`report` · trigger `hook:get_entries_for_bank_clearance_summary` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

Lists disbursements (amount negative) and repayments (positive) of the account in the date range, newest first, disbursements before repayments.

**Evidence** [utils.py L212–261](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L212-L261) `get_entries_for_bank_clearance_summary`; [hooks.py L279–281](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L279-L281) `<module>`

---

<a id="l-loan-339"></a>

### L-LOAN-339 · Loan entries uncleared at the report date

`report` · trigger `hook:get_entries_for_bank_reconciliation_statement` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

For disbursements and repayments with bank GL rows posted up to the report date and clearance empty or later, debit, credit and latest posting date are summed per voucher.

**Evidence** [utils.py L264–289](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L264-L289) `get_entries_for_bank_reconciliation_statement`; [utils.py L311–334](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L311-L334) `get_loan_bank_gl_query`; [hooks.py L283–285](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L283-L285) `<module>`

---

<a id="l-loan-340"></a>

### L-LOAN-340 · Cleared by bank but posted later

`report` · trigger `hook:get_amounts_not_reflected_in_system_for_bank_reconciliation_statement` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

The net debit minus credit of bank GL rows posted after the report date whose voucher was cleared on or before it is totalled over disbursements and repayments.

**Evidence** [utils.py L292–308](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L292-L308) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`; [utils.py L311–334](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L311-L334) `get_loan_bank_gl_query`

---

<a id="l-loan-341"></a>

### L-LOAN-341 · Net bank amount and date of a disbursement

`calculation` · trigger `called-by: bank screens` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

The bank amount is credit minus debit of the disbursement's non-cancelled GL rows on the account, falling back to `disbursed_amount`; the bank date is the earliest such posting date, falling back to `posting_date`.

**Evidence** [utils.py L337–362](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L337-L362) `get_ld_bank_amount`; [utils.py L347–351](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L347-L351) `get_ld_bank_posting_date`

---

<a id="l-loan-342"></a>

### L-LOAN-342 · Date filtering on bank screens

`calculation` · trigger `called-by: bank screens` · applies to Loan Disbursement, Loan Repayment, Bank Reconciliation · confidence high

Ranges are whole days, from the start date up to but not including the day after the end date. A disbursement must have posting or disbursement date in range and its bank date in range. Matching uses reference dates when filtering by them (only with both bounds), else both posting bounds; otherwise no date filter.

**Evidence** [utils.py L365–394](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L365-L394) `get_ld_date_filter`; [utils.py L374–389](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L374-L389) `get_voucher_date_filter`

---

<a id="l-loan-343"></a>

### L-LOAN-343 · Loan accounting and cost center helpers

`defaulting` · trigger `called-by: posting routines` · applies to Company, Loan · confidence high

Loan accounting is on when the company's `enable_loan_accounting` is set. A loan's cost center is its own, else the company default.

**Evidence** [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`; [utils.py L441–443](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L441-L443) `get_loan_cost_center`

---

<a id="l-loan-344"></a>

### L-LOAN-344 · When ledger reversal is asynchronous

`state` · trigger `called-by: demand and accrual cancel` · applies to Loan Demand, Loan Interest Accrual · confidence high

Reversal is queued only when `enable_async_gl_reversal` is on, a start date is set and the cancellation date (today by default) is on or after it.

**Evidence** [utils.py L401–416](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L401-L416) `async_gl_reversal_enabled`

---

<a id="l-loan-345"></a>

### L-LOAN-345 · When ledger posting is consolidated

`state` · trigger `called-by: demand, accrual, consolidation` · applies to Loan Demand, Loan Interest Accrual, Company · confidence high

Posting is deferred for monthly consolidation only when `loan_gl_consolidation` is on, a start date is set and the posting date (today by default) is on or after it.

**Evidence** [utils.py L419–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L419-L438) `gl_consolidation_enabled`

---

<a id="l-loan-346"></a>

### L-LOAN-346 · Marking schedule rows as demanded or not

`state` · trigger `called-by: loan migration, repayment repost` · applies to Loan Repayment Schedule · confidence high

Rows of the loan's active submitted schedules (optionally one disbursement), with payment date from `from_date` inclusive to `to_date` exclusive, get the given flag. When clearing it, zero-payment rows of Installment Skip schedules stay marked.

**Evidence** [utils.py L446–490](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L446-L490) `update_repayment_schedule_demand_generated`

---

<a id="l-loan-347"></a>

### L-LOAN-347 · Creating a charge item on demand

`automation` · trigger `called-by: apply_charge` · applies to Item · confidence high

If no item exists for the charge type, a non-stock item in group Services is inserted.

**Evidence** [utils.py L512–521](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L512-L521) `create_charge_master`; [api.py L127–127](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L127-L127) `apply_charge`

---

<a id="l-loan-348"></a>

### L-LOAN-348 · Hourly posting of queued ledger reversals

`automation` · trigger `scheduler:hourly_long` · applies to Loan Demand, Loan Interest Accrual · confidence high

For demands and then interest accruals that are cancelled but not `is_gl_cancelled`, up to 5000 each are processed: locked, skipped if already done, reversed, flagged and committed one by one; errors are rolled back and logged.

**Evidence** [utils.py L524–563](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L524-L563) `process_cancelled_gl_entries`; [hooks.py L260–260](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L260-L260) `<module>`; [utils.py L536–563](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L536-L563) `process_cancelled_documents`

---
