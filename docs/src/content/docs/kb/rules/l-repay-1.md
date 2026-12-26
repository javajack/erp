---
title: "L-REPAY: rules 001 to 120"
description: "Rule catalogue for Loan repayment, schedules and repayment reposting, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Loan repayment, schedules and repayment reposting](/kb/lending/l-repay/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-repay-001"></a>

### L-REPAY-001 · Loan Repayment document lifecycle and naming

`naming` · trigger `document definition` · applies to Loan Repayment · confidence high

`Loan Repayment` is a submittable document numbered `LM-REP-.####`. Data import is allowed (`allow_import`) and changes are tracked (`track_changes`); lists sort by modification time, newest first.

**Evidence** [loan_repayment.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L3-L3) `<module>`; [loan_repayment.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L4-L4) `<module>`; [loan_repayment.json L588–588](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L588-L588) `<module>`; [loan_repayment.json L637–640](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L637-L640) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-002"></a>

### L-REPAY-002 · Repayment: loan, date and party fields

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

A repayment requires `against_loan` (a `Loan`) and a `posting_date` date-time that defaults to now. `applicant` is read-only, mandatory and fetched from the loan, its document type given by `applicant_type`; `loan_product` is hidden, read-only and fetched from the loan.

**Evidence** [loan_repayment.json L85–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L85-L143) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-003"></a>

### L-REPAY-003 · Repayment: amounts entered and derived

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`amount_paid` is mandatory and may not be negative. `payable_amount`, `penalty_amount`, `interest_payable` and `pending_principal_amount` are read-only company-currency amounts. `amended_from` links a previous repayment and is not copied. `company` is read-only and fetched from the loan; `cost_center` is an editable link.

**Evidence** [loan_repayment.json L107–201](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L107-L201) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-004"></a>

### L-REPAY-004 · Repayment: term-loan principal fields

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`is_term_loan` is read-only and fetched from the loan. `payable_principal_amount` is read-only and shown only when the loan is a term loan or a `payment_type` value equals Loan Closure; the form has no field of that name in this range, the repayment kind being `repayment_type`.

**Evidence** [loan_repayment.json L202–217](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L202-L217) `<module>`; [loan_repayment.json L366–376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L366-L376) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-005"></a>

### L-REPAY-005 · Repayment: references, totals and breakdown table

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`reference_number` and `reference_date` are optional. `principal_amount_paid` (default 0), `total_interest_paid`, `total_penalty_paid`, `shortfall_amount`, `due_date` and the `repayment_details` table of `Loan Repayment Detail` are read-only; `applicant_type` is hidden, fetched, and one of Employee, Member or Customer; `rate_of_interest` is hidden and fetched from the loan.

**Evidence** [loan_repayment.json L223–296](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L223-L296) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-006"></a>

### L-REPAY-006 · Repayment: accounting and delinquency fields

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`clearance_date` is hidden, read-only and not copied. `payment_account` is a selectable `Account`; `loan_account`, `is_npa` and `days_past_due` are fetched read-only from the loan and `penalty_income_account` is hidden and fetched. `total_charges_payable` is read-only.

**Evidence** [loan_repayment.json L297–365](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L297-L365) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-007"></a>

### L-REPAY-007 · Repayment types offered

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`repayment_type` is mandatory and defaults to Normal Repayment. The choices are Normal Repayment, Interest Waiver, Penalty Waiver, Charges Waiver, Principal Adjustment, Interest Carry Forward, Write Off Recovery, Security Deposit Adjustment, Advance Payment, Pre Payment, Subsidy Adjustments, Loan Closure, Partial Settlement, Full Settlement, Write Off Settlement, Charge Payment, Penalty Capitalization, Interest Capitalization, Charges Capitalization and Principal Capitalization.

**Evidence** [loan_repayment.json L366–376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L366-L376) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-008"></a>

### L-REPAY-008 · Repayment: restructure, disbursement and instrument links

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`loan_restructure` is read-only; `repayment_schedule_type` is hidden and fetched; `loan_disbursement`, `mode_of_payment` and `bank_account` are optional links; `total_charges_paid` is read-only. `prepayment_charges` is a table of `Prepayment Charges`.

**Evidence** [loan_repayment.json L377–430](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L377-L430) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-009"></a>

### L-REPAY-009 · Repayment: flags, excess, charges and remarks

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`is_write_off_waiver` and `excess_amount` are read-only (excess is not copied). `loan_adjustment` links a `Loan Adjustment`. The `payable_charges` table (`Loan Repayment Charges`) appears only when `repayment_type` is Charge Payment. `manual_remarks` is the only field here that stays editable after submission (`allow_on_submit`). `unbooked_interest_paid` and `unbooked_penalty_paid` are read-only and not copied.

**Evidence** [loan_repayment.json L431–481](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L431-L481) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-010"></a>

### L-REPAY-010 · Repayment: co-lending partner fields

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`loan_partner` is fetched from the loan. `loan_partner_payment_ratio`, `total_partner_principal_share`, `total_partner_interest_share` and `loan_partner_interest_rate` are read-only; `loan_partner_share_percentage` and `loan_partner_repayment_schedule_type` are plain editable fields.

**Evidence** [loan_repayment.json L482–533](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L482-L533) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-011"></a>

### L-REPAY-011 · Repayment: value date and system flags

`data-model` · trigger `document definition` · applies to Loan Repayment · confidence high

`value_date` is a mandatory date-time shown in lists. `is_backdated` is a hidden check defaulting to 0. `bulk_repayment_log` is optional, `is_imported` and `full_settlement_job` are read-only, and `is_invoice_generated` is hidden and read-only.

**Evidence** [loan_repayment.json L539–579](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L539-L579) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-012"></a>

### L-REPAY-012 · Loan Repayment role permissions

`permission` · trigger `document definition` · applies to Loan Repayment · confidence high

System Manager and Loan Manager may read, create, write, submit, cancel, amend and delete repayments, and report, export, print, email and share them. Loan Reporter may only read, report, export, print and email.

**Evidence** [loan_repayment.json L596–635](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.json#L596-L635) `<module>`; [loan_repayment.py L36–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L114) `LoanRepayment`

---

<a id="l-repay-013"></a>

### L-REPAY-013 · Repayment schedule lifecycle and naming

`naming` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`Loan Repayment Schedule` is submittable and numbered `LN-RS-.YYYY.-.#####`. Users cannot create it from the list (`in_create`); no change tracking is declared.

**Evidence** [loan_repayment_schedule.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L3-L3) `<module>`; [loan_repayment_schedule.json L394–394](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L394-L394) `<module>`; [loan_repayment_schedule.json L396–396](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L396-L396) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-014"></a>

### L-REPAY-014 · Schedule: loan and product terms

`data-model` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`loan` is mandatory. `loan_product` and `repayment_schedule_type` are hidden and fetched from the loan and product. `loan_amount` is fetched from the loan; `repayment_method` (Repay Fixed Amount per Period or Repay Over Number of Periods) and `monthly_repayment_amount` are fetched only when empty. `amended_from` is read-only and not copied.

**Evidence** [loan_repayment_schedule.json L63–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L63-L121) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-015"></a>

### L-REPAY-015 · Repayment schedule statuses

`state` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

The hidden `status` field of a schedule takes one of Initiated, Rejected, Active, Restructured, Rescheduled, Outdated, Draft, Cancelled or Closed.

**Evidence** [loan_repayment_schedule.json L122–129](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L122-L129) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-016"></a>

### L-REPAY-016 · Schedule: rows, periods, rate and links

`data-model` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`repayment_start_date` is a date; the `repayment_schedule` table of rows is read-only. `repayment_periods` and `rate_of_interest` are fetched from the loan when empty. `posting_date` is a date-time, `loan_restructure` and `adjusted_interest` are read-only and `company` is fetched from the loan.

**Evidence** [loan_repayment_schedule.json L130–188](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L130-L188) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-017"></a>

### L-REPAY-017 · Schedule: frequency and interest treatment

`data-model` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`repayment_frequency` is Monthly, Daily, Weekly, Bi-Weekly, Quarterly or One Time. `treatment_of_interest` (Capitalize or Add to first repayment) is fetched from the loan and shown only when `moratorium_tenure` exceeds 0. `repayment_date_on` (Start of the next month or End of the current month) is fetched from the product and shown only for the Pro-rated calendar months schedule type. `moratorium_tenure` may not be negative.

**Evidence** [loan_repayment_schedule.json L189–217](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L189-L217) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-018"></a>

### L-REPAY-018 · Schedule: disbursement and principal figures

`data-model` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`disbursed_amount` and `current_principal_amount` are company-currency amounts; `loan_disbursement`, `broken_period_interest` and `broken_period_interest_days` are read-only; `moratorium_end_date` is shown only when `moratorium_tenure` exceeds 0.

**Evidence** [loan_repayment_schedule.json L218–257](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L218-L257) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-019"></a>

### L-REPAY-019 · Schedule: instalment counters and restructure kind

`data-model` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`total_installments_paid`, `total_installments_overdue` and `total_installments_raised` are read-only counters. `moratorium_type` is fetched from the loan. `restructure_type` is blank, Normal Restructure, Advance Payment, Pre Payment or Installment Skip.

**Evidence** [loan_repayment_schedule.json L273–311](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L273-L311) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-020"></a>

### L-REPAY-020 · Schedule: co-lender fields

`data-model` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`colender_schedule` (rows of `Co-Lender Schedule`) and `partner_monthly_repayment_amount` are read-only. `loan_partner` is fetched from the loan; `loan_partner_rate_of_interest` and `partner_base_interest_rate` from the partner's base rate, `partner_loan_share_percentage` and `partner_repayment_schedule_type` from the partner.

**Evidence** [loan_repayment_schedule.json L318–370](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L318-L370) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-021"></a>

### L-REPAY-021 · Schedule: maturity and disbursement charges

`data-model` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

`maturity_date` is read-only; `disbursement_charges` is an amount field.

**Evidence** [loan_repayment_schedule.json L371–386](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L371-L386) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-022"></a>

### L-REPAY-022 · Repayment schedule role permissions

`permission` · trigger `document definition` · applies to Loan Repayment Schedule · confidence high

System Manager and Loan Manager may read, create, write, submit and delete schedules (with report, export, print, email, share); neither has cancel or amend permission. Loan Reporter may only read, report, export, print and email.

**Evidence** [loan_repayment_schedule.json L404–439](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.json#L404-L439) `<module>`; [loan_repayment_schedule.py L44–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L44-L100) `LoanRepaymentSchedule`

---

<a id="l-repay-023"></a>

### L-REPAY-023 · Schedule list indicator colours

`report` · trigger `client` · applies to Loan Repayment Schedule · confidence high

The schedule list shows its status with colours Draft red, Active green, Restructured orange and Closed green; other statuses get no colour, and clicking filters by status.

**Evidence** [loan_repayment_schedule_list.js L4–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule_list.js#L4-L14) `<module>`

---

<a id="l-repay-024"></a>

### L-REPAY-024 · Schedule row fields

`data-model` · trigger `document definition` · applies to Repayment Schedule · confidence high

Each schedule row (child table `Repayment Schedule`) has `payment_date`, read-only `principal_amount`, `interest_amount`, `total_payment` and `balance_loan_amount` in company currency, an editable `number_of_days`, a read-only `demand_generated` flag defaulting to 0 and a `charges` amount. Principal, interest and balance are not copied when a document is duplicated.

**Porting notes**

- The child table tracks changes and has no permissions of its own.

**Evidence** [repayment_schedule.json L18–82](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/repayment_schedule/repayment_schedule.json#L18-L82) `<module>`; [repayment_schedule.py L9–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/repayment_schedule/repayment_schedule.py#L9-L29) `RepaymentSchedule`

---

<a id="l-repay-025"></a>

### L-REPAY-025 · Repayment detail and payable charge rows

`data-model` · trigger `document definition` · applies to Loan Repayment Detail · confidence high

A `Loan Repayment Detail` row records `loan_demand`, `paid_amount`, `demand_type`, `sales_invoice` (fetched from the demand), `demand_subtype` and `partner_share`.

**Evidence** [loan_repayment_detail.json L16–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_detail/loan_repayment_detail.json#L16-L54) `<module>`; [loan_repayment_detail.py L9–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_detail/loan_repayment_detail.py#L9-L27) `LoanRepaymentDetail`

---

<a id="l-repay-026"></a>

### L-REPAY-026 · Payable charge rows of a charge payment

`data-model` · trigger `document definition` · applies to Loan Repayment Charges · confidence high

A `Loan Repayment Charges` child row holds a `charge_code` (an `Item`) and an `amount`.

**Evidence** [loan_repayment_charges.json L13–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_charges/loan_repayment_charges.json#L13-L25) `<module>`; [loan_repayment_charges.py L8–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_charges/loan_repayment_charges.py#L8-L22) `LoanRepaymentCharges`

---

<a id="l-repay-027"></a>

### L-REPAY-027 · Repost document naming and lifecycle

`naming` · trigger `document definition` · applies to Loan Repayment Repost · confidence high

`Loan Repayment Repost` is submittable and named from the pattern Repost on `{timestamp}` for `{loan}`; renaming is allowed (`allow_rename`).

**Evidence** [loan_repayment_repost.json L3–133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.json#L3-L133) `<module>`; [loan_repayment_repost.py L21–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L21-L49) `LoanRepaymentRepost`

---

<a id="l-repay-028"></a>

### L-REPAY-028 · Repost: status, loan and date

`data-model` · trigger `document definition` · applies to Loan Repayment Repost · confidence high

`status` is read-only, not copied, and one of Draft (default), Queued, In Process, Completed or Cancelled. `loan` is mandatory, `loan_disbursement` optional, and `repost_date` is a mandatory date meaning entries on and after it are reposted. `amended_from` is read-only and not copied.

**Evidence** [loan_repayment_repost.json L31–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.json#L31-L79) `<module>`; [loan_repayment_repost.py L21–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L21-L49) `LoanRepaymentRepost`

---

<a id="l-repay-029"></a>

### L-REPAY-029 · Repost: entry lists and options

`data-model` · trigger `document definition` · applies to Loan Repayment Repost · confidence high

`repayment_entries` lists repayments to repost and `entries_to_cancel` repayments to cancel. Checks `ignore_on_cancel_amount_update`, `clear_demand_allocation_before_repost`, `cancel_future_emi_demands`, `delete_gl_entries` and `cancel_future_accruals_and_demands` all default to 0.

**Evidence** [loan_repayment_repost.json L89–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.json#L89-L130) `<module>`; [loan_repayment_repost.py L21–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L21-L49) `LoanRepaymentRepost`

---

<a id="l-repay-030"></a>

### L-REPAY-030 · Repost entry rows

`data-model` · trigger `document definition` · applies to Loan Repayment Repost Detail · confidence high

A repost entry row (`Loan Repayment Repost Detail`) holds a `loan_repayment` link and its `posting_date`.

**Evidence** [loan_repayment_repost_detail.json L13–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost_detail/loan_repayment_repost_detail.json#L13-L24) `<module>`; [loan_repayment_repost_detail.py L8–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost_detail/loan_repayment_repost_detail.py#L8-L22) `LoanRepaymentRepostDetail`

---

<a id="l-repay-031"></a>

### L-REPAY-031 · Repost cancel rows

`data-model` · trigger `document definition` · applies to Loan Repayment Repost Cancel Detail · confidence high

A row of the entries to cancel (`Loan Repayment Repost Cancel Detail`) holds only a `loan_repayment` link.

**Evidence** [loan_repayment_repost_cancel_detail.json L12–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost_cancel_detail/loan_repayment_repost_cancel_detail.json#L12-L18) `<module>`; [loan_repayment_repost_cancel_detail.py L8–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost_cancel_detail/loan_repayment_repost_cancel_detail.py#L8-L21) `LoanRepaymentRepostCancelDetail`

---

<a id="l-repay-032"></a>

### L-REPAY-032 · Repost permissions

`permission` · trigger `document definition` · applies to Loan Repayment Repost · confidence high

Only System Manager has permissions on reposts: read, create, write, submit, delete, report, export, print, email and share. No role is given cancel or amend.

**Evidence** [loan_repayment_repost.json L141–155](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.json#L141-L155) `<module>`; [loan_repayment_repost.py L21–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L21-L49) `LoanRepaymentRepost`

---

<a id="l-repay-033"></a>

### L-REPAY-033 · Repost form locked while processing

`state` · trigger `client` · applies to Loan Repayment Repost · confidence high

While a repost's `status` is Queued or In Process the form disables saving, removes the primary button, makes all fields read-only and shows a notice to wait.

**Evidence** [loan_repayment_repost.js L4–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.js#L4-L19) `<module>`

---

<a id="l-repay-034"></a>

### L-REPAY-034 · Repost list indicator

`report` · trigger `client` · applies to Loan Repayment Repost · confidence high

The repost list colours statuses Draft red, Queued yellow, In Process orange, Completed green and Cancelled red; a missing status counts as Draft, and drafts keep the indicator (`has_indicator_for_draft`).

**Evidence** [loan_repayment_repost_list.js L1–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost_list.js#L1-L14) `<module>`

---

<a id="l-repay-035"></a>

### L-REPAY-035 · Skip request lifecycle and naming

`naming` · trigger `document definition` · applies to Loan Installment Skip Request · confidence high

`Loan Installment Skip Request` is submittable, tracks changes, is numbered `LOAN-SKIP-.YYYY.-.#####` and lists newest first by creation.

**Evidence** [loan_installment_skip_request.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L3-L3) `<module>`; [loan_installment_skip_request.json L173–173](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L173-L173) `<module>`; [loan_installment_skip_request.json L219–222](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L219-L222) `<module>`; [loan_installment_skip_request.py L16–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L16-L47) `LoanInstallmentSkipRequest`

---

<a id="l-repay-036"></a>

### L-REPAY-036 · Skip request: loan and borrower fields

`data-model` · trigger `document definition` · applies to Loan Installment Skip Request · confidence high

`loan` is mandatory. `applicant_type`, `applicant`, `applicant_name`, `company` and `loan_product` are read-only and fetched from the loan.

**Evidence** [loan_installment_skip_request.json L30–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L30-L81) `<module>`; [loan_installment_skip_request.py L16–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L16-L47) `LoanInstallmentSkipRequest`

---

<a id="l-repay-037"></a>

### L-REPAY-037 · Skip request: status and approver

`state` · trigger `document definition` · applies to Loan Installment Skip Request · confidence high

`status` is read-only, not copied, defaults to Open and may be Approved, Rejected or Cancelled. `approver` is a read-only user fetched from the loan's `installment_skip_approver` only when empty, with the approver's full name shown.

**Evidence** [loan_installment_skip_request.json L82–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L82-L108) `<module>`; [loan_installment_skip_request.py L16–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L16-L47) `LoanInstallmentSkipRequest`

---

<a id="l-repay-038"></a>

### L-REPAY-038 · Skip request: installments and new terms

`data-model` · trigger `document definition` · applies to Loan Installment Skip Request · confidence high

The `skipped_installments` table (`Loan Skipped Installment`) is mandatory. `new_repayment_method` defaults to Repay Fixed Amount per Period (keep the instalment, extend the tenure) with Repay Over Number of Periods as the alternative (keep the tenure, raise the instalment). `reason` and `approver_remarks` are optional, `loan_restructure` is read-only and not copied. `amended_from` is read-only and not copied.

**Evidence** [loan_installment_skip_request.json L114–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L114-L160) `<module>`; [loan_installment_skip_request.json L161–170](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L161-L170) `<module>`; [loan_installment_skip_request.py L16–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L16-L47) `LoanInstallmentSkipRequest`

---

<a id="l-repay-039"></a>

### L-REPAY-039 · Skip request permissions

`permission` · trigger `document definition` · applies to Loan Installment Skip Request · confidence high

System Manager may read, create, write, submit, cancel and delete requests; Loan Manager the same except delete; an Employee may create, read, write and delete only requests they own (`if_owner`) and cannot submit them.

**Evidence** [loan_installment_skip_request.json L181–217](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.json#L181-L217) `<module>`; [loan_installment_skip_request.py L16–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L16-L47) `LoanInstallmentSkipRequest`

---

<a id="l-repay-040"></a>

### L-REPAY-040 · Skip request form: loan choice and buttons

`integration` · trigger `client` · applies to Loan Installment Skip Request · confidence high

The loan field offers only loans returned by `search_skippable_loans`. On a saved draft with status Open the form offers Select Installments and decision buttons and hides the primary button until the form is edited, when Save returns.

**Evidence** [loan_installment_skip_request.js L4–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.js#L4-L27) `<module>`

---

<a id="l-repay-041"></a>

### L-REPAY-041 · Skip request form: choosing installments

`integration` · trigger `client` · applies to Loan Installment Skip Request · confidence high

Choosing a loan clears `skipped_installments` and opens the picker. The picker needs a loan, lists the upcoming installments from `get_upcoming_installments` (date and `total_payment`), pre-ticks those already chosen and replaces the table with one row per ticked `payment_date`. With none upcoming only a message is shown.

**Evidence** [loan_installment_skip_request.js L29–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.js#L29-L34) `<module>`; [loan_installment_skip_request.js L49–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.js#L49-L93) `<module>`

---

<a id="l-repay-042"></a>

### L-REPAY-042 · Skip request form: approve or reject

`permission` · trigger `client` · applies to Loan Installment Skip Request · confidence high

Approve and Reject buttons appear to the named approver and to Loan Manager or System Manager roles. Either sets `status` to Approved or Rejected and submits. The browser check does not exclude the requester, unlike the server check, which lets the owner decide only with System Manager.

**Evidence** [loan_installment_skip_request.js L36–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.js#L36-L47) `<module>`; [loan_installment_skip_request.js L96–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.js#L96-L99) `<module>`; [loan_installment_skip_request.py L157–164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L157-L164) `LoanInstallmentSkipRequest.can_decide`

---

<a id="l-repay-043"></a>

### L-REPAY-043 · Loan manager roles for installment skips

`permission` · trigger `module constant` · applies to Loan Installment Skip Request · confidence high

The roles treated as loan managers for installment skip requests (`LOAN_MANAGER_ROLES`) are Loan Manager and System Manager. Being a loan manager is decided by role, not by read access, because every Employee can read a loan.

**Evidence** [loan_installment_skip_request.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L13-L13) `<module>`; [loan_installment_skip_request.py L590–592](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L590-L592) `is_loan_manager`

---

<a id="l-repay-044"></a>

### L-REPAY-044 · Schedule types that rebuild the rows

`state` · trigger `module constant` · applies to Loan Repayment Schedule · confidence high

Restructured schedules of type Normal Restructure or Installment Skip (`REBUILD_SCHEDULE_TYPES`) are treated as rebuilds by the schedule logic, as distinct from Advance Payment or Pre Payment schedules.

**Evidence** [loan_repayment_schedule.py L40–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L40-L40) `<module>`

---

<a id="l-repay-045"></a>

### L-REPAY-045 · Repayment types creatable from a bank transaction

`validation` · trigger `module constant` · applies to Loan Repayment · confidence high

Only Normal Repayment, Advance Payment, Pre Payment, Loan Closure, Partial Settlement, Full Settlement, Write Off Recovery and Charge Payment (`BANK_RECONCILIATION_REPAYMENT_TYPES`) may be created from a bank transaction; any other type is refused.

**Refused when**

- Refused when a bank transaction asks for another repayment type.

**Evidence** [loan_repayment.py L3558–3567](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3558-L3567) `<module>`; [loan_repayment.py L3628–3629](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3628-L3629) `create_loan_repayment_bts`

---

<a id="l-repay-046"></a>

### L-REPAY-046 · Repayment form: dialog setup and choices

`integration` · trigger `client` · applies to Loan Repayment · confidence high

On cancel-all the form ignores linked process classification, repost, adjustment, restructure, schedule, invoice, demand, accrual and other repayment records. If a `repay_from_salary` field exists it is fetched from the loan. Only submitted loans are offered for `against_loan`, and `payment_account` lists non-group accounts of the company.

**Evidence** [loan_repayment.js L6–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.js#L6-L31) `<module>`

---

<a id="l-repay-047"></a>

### L-REPAY-047 · Repayment form: disbursement and adjustment filters

`integration` · trigger `client` · applies to Loan Repayment · confidence high

After a loan is chosen, `loan_disbursement` offers only submitted disbursements of that loan and `loan_adjustment` only submitted adjustments of it.

**Evidence** [loan_repayment.js L44–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.js#L44-L66) `<module>`

---

<a id="l-repay-048"></a>

### L-REPAY-048 · Repayment form: when amounts are recalculated

`automation` · trigger `client` · applies to Loan Repayment · confidence high

With both a loan and a `value_date`, amounts are recalculated when a new form loads and whenever the loan, value date or `repayment_type` changes, using `calculate_amounts` with the value date and repayment type.

**Evidence** [loan_repayment.js L33–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.js#L33-L48) `<module>`; [loan_repayment.js L68–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.js#L68-L81) `<module>`

---

<a id="l-repay-049"></a>

### L-REPAY-049 · Repayment form: applying calculated amounts

`defaulting` · trigger `client` · applies to Loan Repayment · confidence high

The result fills pending principal, `interest_payable`, `penalty_amount`, `payable_amount` and `total_charges_payable`. For term loans payable principal is filled and an empty `amount_paid` takes the payable amount. Returned charges are written to a `pending_charges` table.

**Edge cases**

- The form tests `payment_type`, not the repayment type field, so the Loan Closure branches that lock the amount or fill principal for non-term loans never trigger from the chosen type.

**Open questions**

- The `pending_charges` table is not among the fields of the repayment definition, so charge rows appear to be discarded.

**Evidence** [loan_repayment.js L82–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.js#L82-L108) `<module>`

---

<a id="l-repay-050"></a>

### L-REPAY-050 · Ledger button on repayment forms

`report` · trigger `client` · applies to Loan Repayment · confidence high

For a company with `enable_loan_accounting`, submitted or cancelled repayments show an Accounting Ledger button that opens the General Ledger for the voucher and date, including cancelled entries for cancelled documents. The company field is hidden.

**Evidence** [loan_common.js L6–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/loan_common.js#L6-L29) `<module>`; [loan_repayment.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.js#L4-L4) `<module>`

---

<a id="l-repay-051"></a>

### L-REPAY-051 · Framework registrations of repayments

`integration` · trigger `hooks` · applies to Loan Repayment · confidence high

`Loan Repayment` is registered for the audit trail, accepts accounting dimensions, may be reposted by the accounting repost tool and is offered in bank reconciliation.

**Evidence** [hooks.py L20–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L20-L29) `<module>`; [hooks.py L222–236](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L222-L236) `<module>`; [hooks.py L264–267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L264-L267) `<module>`; [loan_repayment.py L36–36](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L36-L36) `LoanRepayment`

---

<a id="l-repay-052"></a>

### L-REPAY-052 · Loan access needed to raise a skip request

`permission` · trigger `validate` · applies to Loan Installment Skip Request · confidence high

When a new skip request is saved, the user must have access to the loan: a loan manager, or, for a loan whose applicant is an `Employee`, the user linked to that employee. Later saves do not repeat this check, so an approver can decide without loan access.

**Refused when**

- Refused with a permission error when the user has no access to the loan.

**Evidence** [loan_installment_skip_request.py L50–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L50-L52) `LoanInstallmentSkipRequest.validate`; [loan_installment_skip_request.py L576–587](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L576-L587) `has_loan_access`; [loan_installment_skip_request.py L585–587](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L585-L587) `validate_loan_access`

---

<a id="l-repay-053"></a>

### L-REPAY-053 · Who counts as a loan manager

`permission` · trigger `called-by: has_loan_access, search_skippable_loans` · applies to Loan Installment Skip Request · confidence high

A loan manager is a user holding Loan Manager or System Manager (`LOAN_MANAGER_ROLES`); read access to loans does not count because every employee has it.

**Evidence** [loan_installment_skip_request.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L13-L13) `<module>`; [loan_installment_skip_request.py L590–592](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L590-L592) `is_loan_manager`

---

<a id="l-repay-054"></a>

### L-REPAY-054 · Order of skip request validation

`automation` · trigger `validate` · applies to Loan Installment Skip Request · confidence high

Each save checks access on a new request, resets the status, sets the approver, checks that the installments can be skipped, rejects overlap with other requests and checks who is deciding.

**Evidence** [loan_installment_skip_request.py L49–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L49-L58) `LoanInstallmentSkipRequest.validate`

---

<a id="l-repay-055"></a>

### L-REPAY-055 · A new request starts as Open

`state` · trigger `validate` · applies to Loan Installment Skip Request · confidence high

A new request is forced to status Open unless the system's automatic approval flag (`auto_approved`) is set.

**Evidence** [loan_installment_skip_request.py L88–91](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L88-L91) `LoanInstallmentSkipRequest.set_status_for_new_request`

---

<a id="l-repay-056"></a>

### L-REPAY-056 · Approver comes from the loan

`defaulting` · trigger `validate` · applies to Loan Installment Skip Request · confidence high

While the request is a draft, `approver` is overwritten with the loan's `installment_skip_approver` and `approver_name` with that user's full name (empty without an approver), so a requester cannot choose one.

**Evidence** [loan_installment_skip_request.py L93–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L93-L97) `LoanInstallmentSkipRequest.set_approver`

---

<a id="l-repay-057"></a>

### L-REPAY-057 · Eligibility check while the request is Open

`validation` · trigger `validate` · applies to Loan Installment Skip Request · confidence high

Only for a draft request with status Open, the loan conditions, the no-overdue condition and the selected installments are checked, using the skip date as restructure date and the loan's `payable_amount` as of today as overdue amount. Decided requests are not rechecked here.

**Evidence** [loan_installment_skip_request.py L99–117](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L99-L117) `LoanInstallmentSkipRequest.validate_installments_can_be_skipped`

---

<a id="l-repay-058"></a>

### L-REPAY-058 · One live request per installment

`validation` · trigger `validate` · applies to Loan Installment Skip Request · confidence high

The request is refused if any selected `payment_date` appears in another request of the same loan that is not cancelled (document status below 2) and is Open or Approved. With no rows nothing is checked.

**Refused when**

- Refused naming the installment date and the other request.

**Evidence** [loan_installment_skip_request.py L119–144](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L119-L144) `LoanInstallmentSkipRequest.validate_no_other_request_for_installments`

---

<a id="l-repay-059"></a>

### L-REPAY-059 · Who may approve or reject

`permission` · trigger `validate, before_submit` · applies to Loan Installment Skip Request · confidence high

When the status is Approved or Rejected (and not automatically approved) the user must be able to decide: the owner of the request only with System Manager, anyone else if they are the `approver` or hold Loan Manager or System Manager.

**Refused when**

- Refused when the user may not decide on the request.

**Evidence** [loan_installment_skip_request.py L146–164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L146-L164) `LoanInstallmentSkipRequest`; [loan_installment_skip_request.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L13-L13) `<module>`; [loan_installment_skip_request.py L146–155](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L146-L155) `LoanInstallmentSkipRequest.validate_approver_for_decision`; [loan_installment_skip_request.py L157–164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L157-L164) `LoanInstallmentSkipRequest.can_decide`

---

<a id="l-repay-060"></a>

### L-REPAY-060 · Sharing with the approver or approving automatically

`automation` · trigger `after_insert` · applies to Loan Installment Skip Request · confidence high

If the loan product's `installment_skip_needs_approval` is on, a new request is shared with the approver; otherwise it is approved automatically.

**Evidence** [loan_installment_skip_request.py L60–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L60-L64) `LoanInstallmentSkipRequest.after_insert`; [loan_installment_skip_request.py L85–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L85-L86) `LoanInstallmentSkipRequest.needs_approval`

---

<a id="l-repay-061"></a>

### L-REPAY-061 · Rights given to the approver

`permission` · trigger `called-by: after_insert` · applies to Loan Installment Skip Request · confidence high

Without an approver nothing is shared. Otherwise the approver gets read, write and submit rights on the request with a notification, and read access to the loan, both ignoring share permission.

**Evidence** [loan_installment_skip_request.py L166–184](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L166-L184) `LoanInstallmentSkipRequest.share_with_approver`

---

<a id="l-repay-062"></a>

### L-REPAY-062 · Automatic approval

`state` · trigger `called-by: after_insert` · applies to Loan Installment Skip Request · confidence high

A fresh copy of the request is marked automatically approved, given status Approved and submitted without permission checks; the original is then reloaded.

**Evidence** [loan_installment_skip_request.py L186–195](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L186-L195) `LoanInstallmentSkipRequest.approve_automatically`

---

<a id="l-repay-063"></a>

### L-REPAY-063 · Submission of a decided request

`validation` · trigger `before_submit` · applies to Loan Installment Skip Request · confidence high

Only a request with status Approved or Rejected can be submitted, and the right to decide is checked again.

**Refused when**

- Refused when the status is neither Approved nor Rejected.

**Evidence** [loan_installment_skip_request.py L66–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L66-L70) `LoanInstallmentSkipRequest.before_submit`

---

<a id="l-repay-064"></a>

### L-REPAY-064 · Approved request creates the restructure

`automation` · trigger `on_submit` · applies to Loan Installment Skip Request · confidence high

On submit of an Approved request a restructure is made with the selected dates, `new_repayment_method`, reason and request name, and its name stored in `loan_restructure`. A Rejected request creates nothing.

**Evidence** [loan_installment_skip_request.py L72–74](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L72-L74) `LoanInstallmentSkipRequest.on_submit`; [loan_installment_skip_request.py L197–204](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L197-L204) `LoanInstallmentSkipRequest.make_loan_restructure`

---

<a id="l-repay-065"></a>

### L-REPAY-065 · Cancelling a skip request

`state` · trigger `on_cancel` · applies to Loan Installment Skip Request · confidence high

The status is set to Cancelled; if the linked restructure is still submitted it is cancelled too, ignoring permissions.

**Evidence** [loan_installment_skip_request.py L76–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L76-L83) `LoanInstallmentSkipRequest.on_cancel`

---

<a id="l-repay-066"></a>

### L-REPAY-066 · Listing skippable installments

`integration` · trigger `api:lending.loan_management.doctype.loan_installment_skip_request.loan_installment_skip_request.get_upcoming_installments` · applies to Loan Installment Skip Request · confidence high

With loan access, returns the date, principal, interest and total of the active schedule rows that have no demand yet, have a non-zero total and fall on or after the skip date, in date order.

**Evidence** [loan_installment_skip_request.py L207–223](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L207-L223) `get_upcoming_installments`; [loan_installment_skip_request.py L326–330](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L326-L330) `InstallmentSkip.upcoming_rows`

---

<a id="l-repay-067"></a>

### L-REPAY-067 · Loan search for skip requests

`permission` · trigger `api:lending.loan_management.doctype.loan_installment_skip_request.loan_installment_skip_request.search_skippable_loans` · applies to Loan Installment Skip Request · confidence high

Offers submitted term loans with status Disbursed whose name or applicant name contains the text, paged and permission filtered. A user who is not a loan manager sees only loans whose applicant is an employee record linked to their user.

**Evidence** [loan_installment_skip_request.py L226–249](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L226-L249) `search_skippable_loans`

---

<a id="l-repay-068"></a>

### L-REPAY-068 · Creating and approving the skip restructure

`automation` · trigger `called-by: LoanInstallmentSkipRequest.make_loan_restructure` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

Under a savepoint, demands are first generated up to the day before the skip date without permission checks. A `Loan Restructure` of type Installment Skip dated the skip date is built with the skipped dates, submitted ignoring permissions and, when `approve` is true (default 1), saved as Approved. Any error rolls everything back.

**Evidence** [loan_installment_skip_request.py L252–305](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L252-L305) `skip_installments`

---

<a id="l-repay-069"></a>

### L-REPAY-069 · Skip date

`calculation` · trigger `called-by: skip request, get_upcoming_installments, skip_installments` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

The skip date is the latest of the requested restructure date (today by default) and the latest submitted interest accrual posting date and demand date of the loan.

**Evidence** [loan_installment_skip_request.py L595–617](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L595-L617) `get_skip_date`; [loan_installment_skip_request.py L602–617](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L602-L617) `get_last_accrual_and_demand_dates`

---

<a id="l-repay-070"></a>

### L-REPAY-070 · Active schedule lookup

`data-model` · trigger `called-by: skip logic` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

The schedule used is the submitted Active `Loan Repayment Schedule` of the loan, narrowed by disbursement and excluding a named one when given. If none exists the operation is refused.

**Refused when**

- Refused when the loan has no active repayment schedule.

**Evidence** [loan_installment_skip_request.py L318–324](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L318-L324) `InstallmentSkip.schedule`; [loan_installment_skip_request.py L644–651](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L644-L651) `get_active_schedule_name`

---

<a id="l-repay-071"></a>

### L-REPAY-071 · Loans that cannot skip installments

`validation` · trigger `called-by: validate, prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

Refused for a Partially Disbursed loan, a Line of Credit loan, a loan with a `loan_partner`, and a loan with `repayment_frequency` One Time.

**Refused when**

- Refused when the loan is only partially disbursed.
- Refused for a line of credit or co-lender loan.
- Refused for a single-payment loan.

**Evidence** [loan_installment_skip_request.py L348–365](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L348-L365) `InstallmentSkip.validate_loan`

---

<a id="l-repay-072"></a>

### L-REPAY-072 · No unpaid dues when skipping

`validation` · trigger `called-by: validate, prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

When the restructure carries a positive overdue amount (`total_overdue_amount`), the installment skip is refused and the dues must be collected first.

**Refused when**

- Refused while the loan has unpaid dues, showing the amount.

**Evidence** [loan_installment_skip_request.py L367–374](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L367-L374) `InstallmentSkip.validate_no_overdue`

---

<a id="l-repay-073"></a>

### L-REPAY-073 · Checks on the selected installments

`validation` · trigger `called-by: validate, prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

At least one installment is needed. Each selected date must be unique, must match an open row (no demand yet) and may not be before the restructure date. The row's principal, interest and total are copied onto the selection.

**Refused when**

- Refused when nothing is selected.
- Refused when a date is selected twice.
- Refused when no open installment exists on the date.
- Refused when the date precedes the restructure date.

**Evidence** [loan_installment_skip_request.py L376–402](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L376-L402) `InstallmentSkip.validate_skipped_installments`

---

<a id="l-repay-074"></a>

### L-REPAY-074 · Restructure date after the last processed date

`validation` · trigger `called-by: prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

The restructure date may not be earlier than the latest accrual or demand date.

**Refused when**

- Refused when the restructure date is before the last processed date.

**Evidence** [loan_installment_skip_request.py L404–412](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L404-L412) `InstallmentSkip.validate_after_last_demand`

---

<a id="l-repay-075"></a>

### L-REPAY-075 · Due installments must have demands

`validation` · trigger `called-by: prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

If an open row with a non-zero total is dated before the restructure date, demand processing must run first.

**Refused when**

- Refused naming the first due installment without a demand.

**Evidence** [loan_installment_skip_request.py L414–424](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L414-L424) `InstallmentSkip.validate_demand_generated_for_due_installments`

---

<a id="l-repay-076"></a>

### L-REPAY-076 · No demand after the first open installment

`validation` · trigger `called-by: prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

No schedule row after the first open one may already have a demand and a non-zero total.

**Refused when**

- Refused when a later row already has a demand.

**Evidence** [loan_installment_skip_request.py L426–435](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L426-L435) `InstallmentSkip.validate_no_demand_generated_ahead`

---

<a id="l-repay-077"></a>

### L-REPAY-077 · No demand raised since the request

`validation` · trigger `called-by: Loan Restructure approval` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

A submitted `Loan Demand` dated on any skipped date blocks approval.

**Refused when**

- Refused when a demand was generated for a skipped date.

**Evidence** [loan_installment_skip_request.py L437–442](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L437-L442) `InstallmentSkip.validate_demand_not_generated_since_request`

---

<a id="l-repay-078"></a>

### L-REPAY-078 · Only the latest skip can be cancelled

`validation` · trigger `called-by: Loan Restructure cancellation` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

The active schedule of the loan must belong to this restructure.

**Refused when**

- Refused when a later restructure exists.

**Evidence** [loan_installment_skip_request.py L444–450](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L444-L450) `InstallmentSkip.validate_latest_installment_skip`

---

<a id="l-repay-079"></a>

### L-REPAY-079 · Order of preparing a skip

`automation` · trigger `called-by: Loan Restructure` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

Preparation runs the loan, processed-date, due-demand, overdue, selection and later-demand checks in that order and then sets the new terms.

**Evidence** [loan_installment_skip_request.py L332–339](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L332-L339) `InstallmentSkip.prepare`

---

<a id="l-repay-080"></a>

### L-REPAY-080 · Terms forced by a skip

`defaulting` · trigger `called-by: prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

Normal and unaccrued interest are both set to Add To First EMI (interest is never capitalised or waived), the repayment start date to the first open installment, `old_tenure` to the loan's `repayment_periods` if empty, and the method to Repay Fixed Amount per Period if empty.

**Evidence** [loan_installment_skip_request.py L452–462](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L452-L462) `InstallmentSkip.set_terms`

---

<a id="l-repay-081"></a>

### L-REPAY-081 · New tenure and instalment after a skip

`calculation` · trigger `called-by: prepare` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

Keeping the instalment (Repay Fixed Amount per Period) keeps the schedule's monthly amount and sets the periods to completed rows plus earlier skips plus open rows plus the number skipped. Otherwise the periods exclude the newly skipped count, and at least one open row must remain beyond the skipped ones.

**Refused when**

- Refused when no installment would remain after skipping.

**Formula**

periods = completed + earlier_skips + upcoming_count (+ skip_count when the instalment is kept)

**Evidence** [loan_installment_skip_request.py L464–473](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L464-L473) `InstallmentSkip.set_terms`; [loan_installment_skip_request.py L341–343](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L341-L343) `InstallmentSkip.emi_periods`

---

<a id="l-repay-082"></a>

### L-REPAY-082 · Row counts used for the new tenure

`calculation` · trigger `called-by: set_terms` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

Completed rows are those before the first open date; earlier skips are approved skipped dates of other restructures after that date; open rows are all rows without demand.

**Evidence** [loan_installment_skip_request.py L475–483](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L475-L483) `InstallmentSkip.get_row_counts`; [loan_installment_skip_request.py L620–641](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L620-L641) `get_approved_skipped_dates`

---

<a id="l-repay-083"></a>

### L-REPAY-083 · Approved skipped dates of a loan

`data-model` · trigger `called-by: skip logic` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

Skipped dates are read from the `Loan Skipped Installment` rows of submitted, Approved restructures of type Installment Skip, not from schedule rows, optionally excluding one restructure.

**Evidence** [loan_installment_skip_request.py L620–641](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L620-L641) `get_approved_skipped_dates`

---

<a id="l-repay-084"></a>

### L-REPAY-084 · Loan terms after approving or cancelling a skip

`state` · trigger `called-by: Loan Restructure` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

The loan receives the active schedule's monthly amount and a period count of `old_tenure` plus the rows gained over the replaced schedule, or the old instalment and tenure on cancel. Total payment and interest are the sums over the active schedule rows; amounts already paid are untouched.

**Evidence** [loan_installment_skip_request.py L485–502](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L485-L502) `InstallmentSkip.update_loan_terms`

---

<a id="l-repay-085"></a>

### L-REPAY-085 · Rows of the replaced schedule

`calculation` · trigger `called-by: update_loan_terms` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

The replaced schedule is the newest submitted Rescheduled schedule of the loan created before the current one; its row count is used, 0 if none.

**Evidence** [loan_installment_skip_request.py L504–517](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L504-L517) `InstallmentSkip.get_replaced_row_count`

---

<a id="l-repay-086"></a>

### L-REPAY-086 · Previous schedule and original start date

`data-model` · trigger `called-by: Loan Repayment Schedule` · applies to Loan Repayment Schedule · confidence high

The previous schedule is the active one other than the new schedule; the original start date comes from it when it exists. The resume date is the restructure's `repayment_start_date`.

**Evidence** [loan_installment_skip_request.py L530–541](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L530-L541) `SkipScheduleRows`

---

<a id="l-repay-087"></a>

### L-REPAY-087 · Earlier rows carried into the new schedule

`automation` · trigger `called-by: Loan Repayment Schedule` · applies to Loan Repayment Schedule · confidence high

Rows of the previous schedule dated before the new start date are copied unchanged, including balance, days and `demand_generated`.

**Evidence** [loan_installment_skip_request.py L543–561](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L543-L561) `SkipScheduleRows.copy_completed_rows`

---

<a id="l-repay-088"></a>

### L-REPAY-088 · Dates that stay skipped

`calculation` · trigger `called-by: Loan Repayment Schedule` · applies to Loan Repayment Schedule · confidence high

Skipped dates are approved skips of other restructures plus those of this one, kept only when on or after the new start date.

**Evidence** [loan_installment_skip_request.py L563–573](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L563-L573) `SkipScheduleRows.get_skipped_dates`

---

<a id="l-repay-089"></a>

### L-REPAY-089 · Payment account defaulting before validation

`defaulting` · trigger `before_validate` · applies to Loan Repayment · confidence high

An empty `payment_account` is taken from the `mode_of_payment` company default account, else from the `bank_account` ledger account. For Interest Waiver, Penalty Waiver and Security Deposit Adjustment it then falls back to the product's waiver or security deposit account, and in every case finally to the product's `payment_account`.

**Evidence** [loan_repayment.py L116–117](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L116-L117) `LoanRepayment.before_validate`; [loan_repayment.py L620–635](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L620-L635) `LoanRepayment.set_repayment_account`; [loan_repayment.py L648–654](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L648-L654) `LoanRepayment.set_repayment_account`

---

<a id="l-repay-090"></a>

### L-REPAY-090 · Write-off recovery account replaces the loan account

`defaulting` · trigger `before_validate` · applies to Loan Repayment · confidence high

For Write Off Recovery and Write Off Settlement the loan product's `write_off_recovery_account` is required and overwrites `loan_account` on the repayment.

**Refused when**

- Refused when the product has no write off recovery account.

**Evidence** [loan_repayment.py L637–646](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L637-L646) `LoanRepayment.set_repayment_account`

---

<a id="l-repay-091"></a>

### L-REPAY-091 · Imported repayments skip normal validation

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

During a data import the repayment is flagged `is_imported`, only the total is checked and nothing else is validated or allocated.

**Evidence** [loan_repayment.py L119–123](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L119-L123) `LoanRepayment.validate`

---

<a id="l-repay-092"></a>

### L-REPAY-092 · Import total must reconcile

`validation` · trigger `validate (import)` · applies to Loan Repayment · confidence high

`amount_paid` must equal principal, interest, penalty, charges, unbooked interest and unbooked penalty paid, each rounded to currency precision (2 when unset).

**Refused when**

- Refused when the amount paid differs from the sum of its parts.

**Evidence** [loan_repayment.py L430–442](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L430-L442) `LoanRepayment.check_import_total_amount`

---

<a id="l-repay-093"></a>

### L-REPAY-093 · Posting and value date on validation

`defaulting` · trigger `validate` · applies to Loan Repayment · confidence high

`posting_date` is always set to now and an empty `value_date` is set to now.

**Evidence** [loan_repayment.py L125–128](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L125-L128) `LoanRepayment.validate`

---

<a id="l-repay-094"></a>

### L-REPAY-094 · Payable charges only on charge-type repayments

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

Rows in `payable_charges` are accepted for Charge Payment, or for Charges Waiver or Charges Capitalization that belongs to a `loan_restructure`; their `charge_code` values restrict the amounts calculated.

**Refused when**

- Refused when payable charges are given for another kind of repayment.

**Evidence** [loan_repayment.py L130–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L130-L135) `LoanRepayment.validate`

---

<a id="l-repay-095"></a>

### L-REPAY-095 · Order of repayment validation and allocation

`automation` · trigger `validate` · applies to Loan Repayment · confidence high

After type and disbursement-link checks come the open-disbursement check (only with a disbursement and not for the three waivers), moratorium, restructure, migrated-penalty, later-entry and partner ratio steps. Amounts are then calculated as of the value date with `for_update`, copied to the document, checked and allocated.

**Evidence** [loan_repayment.py L137–164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L137-L164) `LoanRepayment.validate`

---

<a id="l-repay-096"></a>

### L-REPAY-096 · Reschedule prepared on save of a partial prepayment

`automation` · trigger `on_update` · applies to Loan Repayment, Loan Restructure · confidence high

Except for imports, an Advance Payment or Pre Payment whose principal paid is below the pending principal and whose amount exceeds `payable_amount` (all rounded to currency precision) creates or updates a loan reschedule from the value date.

**Evidence** [loan_repayment.py L166–188](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L166-L188) `LoanRepayment.on_update`

---

<a id="l-repay-097"></a>

### L-REPAY-097 · Early exits of repayment submission

`state` · trigger `on_submit` · applies to Loan Repayment · confidence high

An imported repayment only locks the loan row and updates paid amounts. A repayment created by bulk upload (`from_bulk_payment`) does nothing on submit here.

**Evidence** [loan_repayment.py L190–194](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L190-L194) `LoanRepayment.on_submit`; [loan_repayment.py L216–217](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L216-L217) `LoanRepayment.on_submit`

---

<a id="l-repay-098"></a>

### L-REPAY-098 · Prepayment charge invoice

`posting` · trigger `on_submit` · applies to Loan Repayment, Sales Invoice · confidence high

When `prepayment_charges` exist and loan accounting is enabled, a sales invoice for them is raised dated the value date, with the applicant as customer only for Customer borrowers.

**Evidence** [loan_repayment.py L223–232](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L223-L232) `LoanRepayment.on_submit`

---

<a id="l-repay-099"></a>

### L-REPAY-099 · Future accruals and demands reversed for prepayments

`state` · trigger `on_submit` · applies to Loan Repayment · confidence high

For Advance Payment and Pre Payment, future entries are reversed; it is flagged as a settlement or closure when principal paid is positive and at least the pending principal.

**Evidence** [loan_repayment.py L234–240](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L234-L240) `LoanRepayment.on_submit`

---

<a id="l-repay-100"></a>

### L-REPAY-100 · Partial principal prepayment reschedules the loan

`automation` · trigger `on_submit` · applies to Loan Repayment · confidence high

When principal paid is below pending principal and the loan is a term loan with an Advance or Pre Payment, or prepayment charges exist, amounts are recalculated, reallocated and saved. For the two prepayment types a reschedule is then created and the linked restructure approved.

**Evidence** [loan_repayment.py L242–269](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L242-L269) `LoanRepayment.on_submit`

---

<a id="l-repay-101"></a>

### L-REPAY-101 · Approving the prepayment restructure

`state` · trigger `on_submit` · applies to Loan Restructure · confidence high

The `Loan Restructure` of this repayment is marked Approved and submitted, ignoring links.

**Evidence** [loan_repayment.py L573–577](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L573-L577) `LoanRepayment.process_reschedule`

---

<a id="l-repay-102"></a>

### L-REPAY-102 · Booking unbooked amounts and remaining principal

`posting` · trigger `on_submit` · applies to Loan Repayment · confidence high

Unless this is a partial Advance or Pre Payment, unbooked interest and penalty are turned into demands, and for term loans the principal paid ahead of demand is booked. Paid totals, auto write-off of principal, demand settlement and security deposit use are then applied.

**Evidence** [loan_repayment.py L271–281](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L271-L281) `LoanRepayment.on_submit`

---

<a id="l-repay-103"></a>

### L-REPAY-103 · Follow-up jobs on submission

`automation` · trigger `on_submit` · applies to Loan Repayment · confidence high

Unless it is a write-off waiver, installment counts are refreshed. A Full Settlement posts its waivers and write-off in a background job whose name is stored in `full_settlement_job`. Then shortfall status, pledged security use, the limit log and ledger entries follow.

**Evidence** [loan_repayment.py L283–296](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L283-L296) `LoanRepayment.on_submit`

---

<a id="l-repay-104"></a>

### L-REPAY-104 · Penalty accruals and demands reversed for backdating

`state` · trigger `on_submit` · applies to Loan Repayment · confidence high

For term loans, except the three waivers and Write Off Recovery and not during a repost, penal interest accruals from the value date are reversed (in background for Full Settlement). Full and Write Off Settlement also reverse normal interest accruals in background. Unless a write-off waiver, penalty demands including future ones are reversed.

**Edge cases**

- The reversal of normal interest accruals for the two settlement types passes no disbursement, so on a Line of Credit loan it is not limited to the disbursement being settled.

**Evidence** [loan_repayment.py L298–334](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L298-L334) `LoanRepayment.on_submit`

---

<a id="l-repay-105"></a>

### L-REPAY-105 · Classification and reaccrual after reversals

`automation` · trigger `on_submit` · applies to Loan Repayment · confidence high

This applies only to term loans, for repayment types other than the three waivers and Write Off Recovery, and not during a repost (`from_repost`). If accruals were reversed, loan classification runs as backdated; otherwise it is queued after commit. When not a write-off waiver and the latest reversed posting date is after the value date, interest is accrued up to that date and demands processed to the next day.

**Evidence** [loan_repayment.py L336–376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L336-L376) `LoanRepayment.on_submit`; [loan_repayment.py L298–303](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L298-L303) `LoanRepayment.on_submit`

---

<a id="l-repay-106"></a>

### L-REPAY-106 · Demand loans accrue and demand at payment

`automation` · trigger `on_submit` · applies to Loan Repayment · confidence high

For loans that are not term loans, interest is accrued and demands processed up to the value date.

**Evidence** [loan_repayment.py L378–389](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L378-L389) `LoanRepayment.on_submit`

---

<a id="l-repay-107"></a>

### L-REPAY-107 · Backdated repayments trigger a repost

`automation` · trigger `on_submit` · applies to Loan Repayment · confidence high

A backdated repayment that is not a write-off waiver queues a repost and skips auto waiver; otherwise the auto waiver step runs.

**Evidence** [loan_repayment.py L391–401](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L391-L401) `LoanRepayment.on_submit`

---

<a id="l-repay-108"></a>

### L-REPAY-108 · Repost created for a backdated repayment

`automation` · trigger `called-by: on_submit, on_cancel` · applies to Loan Repayment Repost · confidence high

A `Loan Repayment Repost` from the value date, for the loan and disbursement, is inserted with future accrual and demand cancellation and future EMI demand cancellation on. It is marked Queued and run in the long queue (timeout 36000, one job per repost).

**Evidence** [loan_repayment.py L403–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L403-L428) `LoanRepayment.create_repost`

---

<a id="l-repay-109"></a>

### L-REPAY-109 · Suspense reversal for NPA loans

`posting` · trigger `called-by: repayment posting and cancellation` · applies to Loan Repayment · confidence high

For an NPA loan, when the type is not one of the three waivers, Principal Adjustment, Write Off Recovery or Write Off Settlement, or the loan adjustment has a foreclosure type, suspense entries are written off for interest and penalty paid (penalty excluding additional interest) if positive, and charges paid likewise. A foreclosure waiver is treated as a write-off.

**Edge cases**

- Cancellation passes the reverse flag through.

**Evidence** [loan_repayment.py L444–500](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L444-L500) `LoanRepayment.post_suspense_entries`

---

<a id="l-repay-110"></a>

### L-REPAY-110 · Suspense write-off of paid charges

`posting` · trigger `called-by: post_suspense_entries` · applies to Loan Repayment · confidence high

Paid Charges rows are grouped by the product's `suspense_account` for each charge and handed to the charge write-off routine.

**Edge cases**

- Two charges sharing one suspense account keep only the last amount.

**Evidence** [loan_repayment.py L502–538](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L502-L538) `LoanRepayment.write_off_charges`

---

<a id="l-repay-111"></a>

### L-REPAY-111 · Principal paid ahead of demand

`posting` · trigger `on_submit` · applies to Loan Demand · confidence high

If principal paid exceeds the principal paid on demands and the latter covers `payable_principal_amount`, a paid EMI Principal demand is created for the excess. A Partial Settlement paying less than the payable amount is excluded.

**Evidence** [loan_repayment.py L540–571](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L540-L571) `LoanRepayment.book_pending_principal`

---

<a id="l-repay-112"></a>

### L-REPAY-112 · Reversing future schedule effects of a prepayment

`state` · trigger `called-by: repayment submit and cancel` · applies to Loan Repayment · confidence high

Normal interest accruals and EMI demands from the value date are reversed. If a restructure already exists for this prepayment (backdated case), they are limited to its schedule and future ones are included. The reversed accruals are returned.

**Evidence** [loan_repayment.py L579–618](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L579-L618) `LoanRepayment.reverse_future_accruals_and_demands`

---

<a id="l-repay-113"></a>

### L-REPAY-113 · Credit notes for charge waivers

`posting` · trigger `called-by: suspense posting` · applies to Sales Invoice, Loan Repayment · confidence high

A Charges Waiver raises one credit note per repayment detail row against the demand's invoice, using the product's charge waiver account, and totals the base net amount per account. On cancel its submitted return invoices are cancelled and totalled instead.

**Evidence** [loan_repayment.py L656–711](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L656-L711) `LoanRepayment.make_credit_note_for_charge_waivers`

---

<a id="l-repay-114"></a>

### L-REPAY-114 · Waiver account per charge

`validation` · trigger `called-by: make_credit_note_for_charge_waivers` · applies to Loan Repayment · confidence high

The `waiver_account` of the charge in the product's `Loan Charges` is required.

**Refused when**

- Refused when the charge has no waiver account.

**Evidence** [loan_repayment.py L2632–2644](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2632-L2644) `LoanRepayment.get_charges_waiver_account`

---

<a id="l-repay-115"></a>

### L-REPAY-115 · Limit log for line-of-credit repayments

`automation` · trigger `on_submit` · applies to Loan Limit Change Log · confidence high

A Line of Credit repayment logs a Repayment change to the available limit equal to principal paid.

**Evidence** [loan_repayment.py L713–721](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L713-L721) `LoanRepayment.create_loan_limit_change_log`

---

<a id="l-repay-116"></a>

### L-REPAY-116 · No cancellation of payments before a restructure

`validation` · trigger `before_cancel` · applies to Loan Repayment · confidence high

A repayment not made by a restructure cannot be cancelled if its value date is on or before the date of the loan's last normal restructure.

**Refused when**

- Refused naming the restructure that must be cancelled first.

**Evidence** [loan_repayment.py L723–740](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L723-L740) `LoanRepayment`; [loan_repayment.py L726–740](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L726-L740) `LoanRepayment.validate_cancel_after_restructure`

---

<a id="l-repay-117"></a>

### L-REPAY-117 · Cancelling a Full Settlement

`state` · trigger `on_cancel` · applies to Loan Repayment · confidence high

Link checks are ignored and, for Full Settlement, later or same-time waivers (by disbursement for lines of credit), oldest first, and the settlement write-off are cancelled in a queued job.

**Evidence** [loan_repayment.py L755–761](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L755-L761) `LoanRepayment.on_cancel`; [loan_repayment.py L2683–2727](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2683-L2727) `LoanRepayment.cancel_linked_repayments_and_write_off`

---

<a id="l-repay-118"></a>

### L-REPAY-118 · Core effects of cancelling a repayment

`state` · trigger `on_cancel` · applies to Loan Repayment · confidence high

The loan totals and statuses are restored, demand payments undone, demands booked by this repayment reversed, the security deposit restored, `days_past_due` written back, a prepayment restructure cancelled, security use reverted and ledger and suspense entries reversed. Counts are refreshed unless a write-off waiver and the backdated flag is recomputed. Bulk repayments stop here.

**Evidence** [loan_repayment.py L763–799](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L763-L799) `LoanRepayment.on_cancel`

---

<a id="l-repay-119"></a>

### L-REPAY-119 · Catch-up processing after cancellation

`automation` · trigger `on_cancel` · applies to Loan Repayment · confidence high

A backdated cancellation queues a repost. Otherwise, if interest was accrued after the value date, NPA logs from the value date are delinked and accrual, demand processing and backdated classification are queued up to the latest accrual date.

**Evidence** [loan_repayment.py L801–847](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L801-L847) `LoanRepayment.on_cancel`

---

<a id="l-repay-120"></a>

### L-REPAY-120 · Cancelling the prepayment restructure

`state` · trigger `on_cancel` · applies to Loan Restructure · confidence high

A submitted restructure linked to this repayment is cancelled ignoring links.

**Evidence** [loan_repayment.py L849–856](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L849-L856) `LoanRepayment.cancel_loan_restructure`

---
