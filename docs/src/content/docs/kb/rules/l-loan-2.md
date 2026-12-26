---
title: "L-LOAN: rules 121 to 240"
description: "Rule catalogue for Loans, products, applications, disbursement and partners, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Loans, products, applications, disbursement and partners](/kb/lending/l-loan/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-loan-121"></a>

### L-LOAN-121 · Margin cure days are required for margin calls

`validation` · trigger `validate` · applies to Lending Settings · confidence high

Saving `Lending Settings` is refused when `enable_margin_call` is on and `margin_cure_days`, read as an integer, is below 1 (a blank counts as 0).

**Settings**

- Lending Settings `enable_margin_call` turns the check on.

**Refused when**

- Refused when margin calls are enabled with margin cure days below 1.

**Evidence** [lending_settings.py L64–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L64-L70) `LendingSettings.validate`

---

<a id="l-loan-122"></a>

### L-LOAN-122 · One loan product per portal collateral

`validation` · trigger `validate` · applies to Lending Settings · confidence high

Each row of `portal_secured_loans` in `Lending Settings` must name a different collateral; a second row for the same `collateral` is refused, naming the row number and collateral.

**Refused when**

- Refused when two rows name the same collateral.

**Evidence** [lending_settings.py L72–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L72-L72) `LendingSettings.validate`; [lending_settings.py L77–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L77-L84) `LendingSettings.validate_portal_secured_loans`

---

<a id="l-loan-123"></a>

### L-LOAN-123 · Publishing the borrower portal pages

`automation` · trigger `on_update, after_migrate, called-by: studio build` · applies to Lending Settings · confidence high

After `Lending Settings` is saved, and also after a migration, every `Studio Page` of the portal app is published or unpublished. The pages `/apply` and `/register` are published only when both `enable_borrower_portal` and `enable_public_apply` are on; all other pages follow `enable_borrower_portal` alone. Only pages whose state differs are written, directly without a save, their document cache is cleared, and the site cache is cleared once if anything changed.

**Settings**

- Lending Settings `enable_borrower_portal` and `enable_public_apply`.

**Evidence** [lending_settings.py L12–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L12-L14) `<module>`; [lending_settings.py L74–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L74-L75) `LendingSettings.on_update`; [lending_settings.py L106–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L106-L130) `sync_portal_pages`; [hooks.py L116–118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L116-L118) `<module>`

---

<a id="l-loan-124"></a>

### L-LOAN-124 · Portal theme colour swatches

`integration` · trigger `api:lending.loan_management.doctype.lending_settings.lending_settings.get_theme_swatches` · applies to Lending Settings · confidence high

A user with write permission on `Lending Settings` receives a colour swatch for every built-in portal preset, plus one for the custom choice built from the `primary_color` and `secondary_color` supplied. Nothing is saved.

**Refused when**

- Refused without write permission on Lending Settings.

**Evidence** [lending_settings.py L87–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L87-L94) `get_theme_swatches`

---

<a id="l-loan-125"></a>

### L-LOAN-125 · Portal theme preview style

`integration` · trigger `api:lending.loan_management.doctype.lending_settings.lending_settings.get_theme_preview` · applies to Lending Settings · confidence high

A user with write permission on `Lending Settings` receives the brand style resolved from the chosen `theme`, `primary_color` and `secondary_color`, for preview only; nothing is saved.

**Refused when**

- Refused without write permission on Lending Settings.

**Evidence** [lending_settings.py L97–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L97-L103) `get_theme_preview`

---

<a id="l-loan-126"></a>

### L-LOAN-126 · Order of loan validation

`automation` · trigger `validate` · applies to Loan · confidence high

Saving a loan (and submitting it) first marks it `is_imported` when a data import is running, then in order: sets the status, checks the loan application, sets and checks the loan amount, fills missing fields, checks product, employee, cost center and accounts, checks the sanctioned limit, derives the cycle date, checks the imported repayment start date, fills charge accounts, sets the available limit and checks repayment terms. Totals are then recalculated for every non-term loan, and for a term loan only when it is not new.

**Evidence** [loan.py L144–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L144-L166) `Loan.validate`

---

<a id="l-loan-127"></a>

### L-LOAN-127 · Dashboard figures loaded with a submitted loan

`report` · trigger `onload` · applies to Loan · confidence high

Opening a submitted loan attaches dashboard figures: total principal equals `total_payment` minus `total_interest_payable`, pending principal is that less `total_principal_paid` (blanks as 0), and the currency is the company's default currency. The form shows them as indicators when the status is Disbursed.

**Formula**

total_principal = total_payment - total_interest_payable; pending_principal = total_principal - total_principal_paid

**Evidence** [loan.py L168–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L168-L171) `Loan.onload`; [loan.py L2390–2398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2390-L2398) `get_dashboard_info`

---

<a id="l-loan-128"></a>

### L-LOAN-128 · Loan product must belong to the loan company

`validation` · trigger `validate` · applies to Loan · confidence high

A loan is refused when the `company` of its `loan_product` differs from the loan's company.

**Refused when**

- Refused when the loan product belongs to another company.

**Evidence** [loan.py L173–176](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L173-L176) `Loan.validate_loan_product`

---

<a id="l-loan-129"></a>

### L-LOAN-129 · Employee borrower must belong to the company

`validation` · trigger `validate` · applies to Loan · confidence high

When the `applicant_type` is Employee, the employee's company must equal the loan's company, otherwise the save is refused naming both companies.

**Refused when**

- Refused when the employee belongs to another company.

**Evidence** [loan.py L178–186](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L178-L186) `Loan.validate_employee`

---

<a id="l-loan-130"></a>

### L-LOAN-130 · Loan accounts must belong to the company

`validation` · trigger `validate` · applies to Loan · confidence high

When loan accounting is enabled for the company, each of `payment_account`, `loan_account`, `interest_income_account` and `penalty_income_account` must be an `Account` of the loan's company; an empty account fails this test too. With accounting disabled (company flag `enable_loan_accounting` off) none are checked.

**Settings**

- Company `enable_loan_accounting`.

**Refused when**

- Refused when any of the four accounts is missing or belongs to another company.

**Evidence** [loan.py L188–205](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L188-L205) `Loan.validate_accounts`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-loan-131"></a>

### L-LOAN-131 · Cost center for interest-bearing loans

`defaulting` · trigger `validate` · applies to Loan · confidence high

If a loan has no `cost_center` and `rate_of_interest` is not 0.0, the company's `cost_center` is filled in; if the company has none, the save is refused.

**Refused when**

- Refused when an interest-bearing loan has no cost center and the company has no default.

**Evidence** [loan.py L207–212](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L207-L212) `Loan.validate_cost_center`

---

<a id="l-loan-132"></a>

### L-LOAN-132 · First repayment date from the cycle day

`defaulting` · trigger `validate` · applies to Loan · confidence high

For a loan with schedule type Monthly as per cycle date, `repayment_frequency` Monthly and no `repayment_start_date`, the date is derived from the product's cycle day and the loan's posting date (see the cycle date rule), then moved forward by `moratorium_tenure` months when one is set.

**Evidence** [loan.py L214–224](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L214-L224) `Loan.set_cyclic_date`

---

<a id="l-loan-133"></a>

### L-LOAN-133 · Income account of loan charges

`defaulting` · trigger `validate` · applies to Loan · confidence high

Every row of `loan_charges` without an `account` takes the `income_account` of the product's `Loan Charges` row for that charge type, or failing that the `income_account` of the charge item's `Item Default` for the company. If neither exists the account stays empty.

**Evidence** [loan.py L226–238](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L226-L238) `Loan.set_default_charge_account`

---

<a id="l-loan-134"></a>

### L-LOAN-134 · Available limit reset on validation

`calculation` · trigger `validate` · applies to Loan · confidence high

Validation sets `available_limit_amount` equal to `maximum_limit_amount`, ignoring any utilisation.

**Formula**

available_limit_amount = maximum_limit_amount

**Evidence** [loan.py L240–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L240-L241) `Loan.set_available_limit_amount`

---

<a id="l-loan-135"></a>

### L-LOAN-135 · Repayment term requirements

`validation` · trigger `validate` · applies to Loan · confidence high

For a term loan repaid Over Number of Periods, `repayment_periods` is mandatory. For a term loan that is not a Line of Credit and is repaid by a fixed amount per period, `monthly_repayment_amount` must be non-zero.

**Refused when**

- Refused when an over-periods term loan has no repayment periods.
- Refused when a fixed-amount term loan that is not a line of credit has no monthly repayment amount.

**Evidence** [loan.py L243–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L243-L254) `Loan.validate_repayment_terms`

---

<a id="l-loan-136"></a>

### L-LOAN-136 · Restrictions on flat interest rate loans

`validation` · trigger `validate` · applies to Loan · confidence high

A term loan with schedule type Flat Interest Rate may not use the Repay Fixed Amount per Period method, and its `repayment_frequency` must be Monthly or Yearly.

**Refused when**

- Refused when a flat rate loan uses the fixed amount method.
- Refused when a flat rate loan has a frequency other than monthly or yearly.

**Evidence** [loan.py L256–264](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L256-L264) `Loan.validate_repayment_terms`

---

<a id="l-loan-137"></a>

### L-LOAN-137 · Imported loans need a real repayment start date

`validation` · trigger `validate` · applies to Loan · confidence high

For an imported term loan whose status is not Closed and whose schedule type is not Pro-rated calendar months, a repayment start date is mandatory: on every `loan_import_details` row for a line of credit, otherwise on the loan itself.

**Refused when**

- Refused when a line-of-credit import row has no repayment start date.
- Refused when another imported term loan has no repayment start date.

**Evidence** [loan.py L266–284](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L266-L284) `Loan.validate_imported_repayment_start_date`; [loan.py L295–296](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L295-L296) `Loan.is_line_of_credit_loan`

---

<a id="l-loan-138"></a>

### L-LOAN-138 · Migration date of an imported loan

`validation` · trigger `on_submit` · applies to Loan · confidence high

Only imported loans have a migration date. It is mandatory for them: submission of an imported loan without `migration_date` is refused. Non-imported loans skip all migration processing.

**Refused when**

- Refused when an imported loan has no migration date.

**Evidence** [loan.py L286–293](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L286-L293) `Loan.get_migration_date_for_import`; [loan.py L298–301](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L298-L301) `Loan.process_migrated_loan_after_submit`

---

<a id="l-loan-139"></a>

### L-LOAN-139 · Migrated loan: one disbursement per import row

`automation` · trigger `on_submit` · applies to Loan · confidence high

On submit of an imported loan that is not Closed, each `loan_import_details` row creates and submits a `Loan Disbursement`. A line of credit takes repayment method, frequency, tenure and start date from the row; other loans take them from the loan itself. The row supplies the disbursement id, date and `disbursed_amount` rounded to currency precision; the posting date is the loan's `posting_date` or else the disbursement date, the record is flagged imported and inserted ignoring permissions.

**Conditions**

- The loan is imported, has a migration date and its status is not Closed.

**Settings**

- System default `currency_precision`, 2 when unset.

**Evidence** [loan.py L298–327](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L298-L327) `Loan.process_migrated_loan_after_submit`; [loan.py L370–400](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L370-L400) `Loan.import_loan_disbursement`

---

<a id="l-loan-140"></a>

### L-LOAN-140 · Migrated loan: past instalments marked as demanded

`state` · trigger `on_submit` · applies to Loan · confidence high

After each imported disbursement, every row of its active submitted repayment schedule dated up to the migration date is marked as demand generated, so that no demand is raised again for it.

**Conditions**

- The loan is imported, has a migration date and its status is not Closed.

**Evidence** [loan.py L329–334](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L329-L334) `Loan.process_migrated_loan_after_submit`; [utils.py L446–465](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L446-L465) `update_repayment_schedule_demand_generated`

---

<a id="l-loan-141"></a>

### L-LOAN-141 · Migrated loan: opening demands

`posting` · trigger `on_submit` · applies to Loan · confidence high

For each import row, five opening demands may be raised, each only when its amount rounded to currency precision is above 0: EMI Principal, EMI Interest, Penalty, Additional Interest and Charges, from the opening principal, interest, penalty, additional and charge outstanding fields. Each is a submitted `Loan Demand` dated and posted on the migration date, linked to the new disbursement, with paid amount 0 and flagged imported.

**Conditions**

- The loan is imported, has a migration date and its status is not Closed.

**Settings**

- System default `currency_precision`, 2 when unset.

**Evidence** [loan.py L346–368](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L346-L368) `Loan.process_migrated_loan_after_submit`; [loan_demand.py L540–565](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L540-L565) `create_loan_demand`; [loan.py L303–303](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L303-L303) `Loan.process_migrated_loan_after_submit`

---

<a id="l-loan-142"></a>

### L-LOAN-142 · Migrated loan: opening interest accruals

`posting` · trigger `on_submit` · applies to Loan · confidence high

For each imported disbursement, when the opening interest outstanding is above 0 a Regular Normal Interest accrual is created on the migration date with the opening principal as base. When opening penalty plus additional outstanding is above 0, a Regular Penal Interest accrual with base 0 is created, its amount and additional interest both equal to that sum. Both carry the loan's `rate_of_interest` rounded to currency precision, are flagged imported and are submitted.

**Conditions**

- The loan is imported, has a migration date and its status is not Closed.

**Settings**

- System default `currency_precision`, 2 when unset.

**Formula**

total_penal = round(penalty_outstanding + additional_outstanding, precision)

**Evidence** [loan.py L337–344](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L337-L344) `Loan.process_migrated_loan_after_submit`; [loan.py L402–452](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L402-L452) `Loan.create_migrated_interest_accruals`; [loan_interest_accrual.py L563–587](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L563-L587) `make_loan_interest_accrual_entry`

---

<a id="l-loan-143"></a>

### L-LOAN-143 · Opening principal limited to the overdue part

`validation` · trigger `on_submit` · applies to Loan · confidence high

When the imported disbursement has an active submitted repayment schedule, the row's opening principal outstanding must not exceed the principal of schedule rows already marked as demanded, rounded to currency precision. Without such a schedule no check is made.

**Conditions**

- The loan is imported, has a migration date and its status is not Closed.

**Settings**

- System default `currency_precision`, 2 when unset.

**Refused when**

- Refused when the opening principal exceeds the principal due before the migration date.

**Evidence** [loan.py L335–335](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L335-L335) `Loan.process_migrated_loan_after_submit`; [loan.py L840–859](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L840-L859) `Loan.validate_opening_principal`

---

<a id="l-loan-144"></a>

### L-LOAN-144 · Requested pledge verified before submission

`validation` · trigger `before_submit` · applies to Loan · confidence high

Before a secured loan made from an application is submitted, the submitted `Loan Security Assignment` in status Pledge Requested for that application, if any, is re-checked: its lines must pass the mutual fund detail and holding checks, the lien must be marked, and its securities and security limits are validated again.

**Refused when**

- Refused when any pledge, lien, security or limit check fails.

**Evidence** [loan.py L454–455](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L454-L455) `Loan.before_submit`; [loan.py L685–695](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L685-L695) `Loan.get_requested_loan_security_assignment`; [loan.py L697–705](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L697-L705) `Loan.validate_requested_pledge`; [pledge.py L27–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L27-L31) `validate_application_pledge`

---

<a id="l-loan-145"></a>

### L-LOAN-145 · Steps on loan submission

`automation` · trigger `on_submit` · applies to Loan · confidence high

Submitting a loan links any requested pledge, records a Loan Booking limit change (lines of credit), processes migrated history, books opening GL entries for imported loans, and, when `auto_create_disbursement_on_loan_booking` is on, creates and submits a disbursement using the loan's `posting_date` and `disbursement_date`.

**Settings**

- Loan `auto_create_disbursement_on_loan_booking`.

**Evidence** [loan.py L457–467](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L457-L467) `Loan.on_submit`

---

<a id="l-loan-146"></a>

### L-LOAN-146 · Linking the requested security to the new loan

`state` · trigger `on_submit` · applies to Loan, Loan Security Assignment · confidence high

For a secured loan with an application, the pledge-requested assignment is updated with this `loan`, the current time as `pledge_time` and status Pledged, and the loan's `maximum_loan_amount` is set to the assignment's `maximum_loan_value`.

**Evidence** [loan.py L685–695](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L685-L695) `Loan.get_requested_loan_security_assignment`; [loan.py L707–720](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L707-L720) `Loan.link_loan_security_assignment`

---

<a id="l-loan-147"></a>

### L-LOAN-147 · Cancelling a loan: schedules and process documents

`state` · trigger `on_cancel` · applies to Loan · confidence high

Cancelling a loan cancels every submitted `Loan Repayment Schedule` of the loan, then every submitted Process Loan Demand, Process Loan Classification, Process Loan Interest Accrual and Process Loan Security Shortfall record whose `loan` is this one, each with link checks switched off.

**Evidence** [loan.py L470–472](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L470-L472) `Loan.on_cancel`; [loan.py L627–634](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L627-L634) `Loan.cancel_and_delete_repayment_schedule`; [loan.py L732–750](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L732-L750) `Loan.cancel_process_loan_documents`

---

<a id="l-loan-148"></a>

### L-LOAN-148 · Cancelling a loan: pledges

`state` · trigger `on_cancel` · applies to Loan · confidence high

Only for a loan without a loan application, every `Loan Security Assignment` of the loan in status Pledged is cancelled. For a loan made from an application the assignments are left as they are.

**Evidence** [loan.py L722–730](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L722-L730) `Loan.cancel_loan_security_assignment`

---

<a id="l-loan-149"></a>

### L-LOAN-149 · Cancelling a loan: ignored links, status and entries

`state` · trigger `on_cancel` · applies to Loan · confidence high

Cancellation is not blocked by links from GL and Payment Ledger entries, Sales Invoice, Journal Entry, or loan accrual, demand, repayment, adjustment, transfer, restructure and process records listed by the loan. The status is set to Cancelled, and for an imported loan the posted opening GL entries are reversed.

**Evidence** [loan.py L473–492](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L473-L492) `Loan.on_cancel`; [loan.py L752–759](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L752-L759) `Loan.make_gl_entries`

---

<a id="l-loan-150"></a>

### L-LOAN-150 · Deleting a loan removes its ledger rows when allowed

`data-model` · trigger `on_trash` · applies to Loan · confidence high

Only when Accounts Settings `delete_linked_ledger_entries` is on, deleting a loan removes, directly in the database, all GL Entry and Payment Ledger Entry rows that have the loan as voucher or as against voucher.

**Settings**

- Accounts Settings `delete_linked_ledger_entries`.

**Evidence** [loan.py L494–503](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L494-L503) `Loan.on_trash`

---

<a id="l-loan-151"></a>

### L-LOAN-151 · Loan status from document state

`state` · trigger `validate, on_cancel` · applies to Loan · confidence high

A draft loan has status Draft, a submitted one is set to Sanctioned and a cancelled one to Cancelled, the latter two written directly to the database. An imported loan already marked Closed keeps its status.

**Edge cases**

- Validation during submission resets the status to Sanctioned.

**Evidence** [loan.py L506–515](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L506-L515) `Loan.set_status`

---

<a id="l-loan-152"></a>

### L-LOAN-152 · Un-marking NPA only after the watch period

`validation` · trigger `on_update_after_submit` · applies to Loan · confidence high

Setting `unmark_npa` on a submitted loan is refused while today is earlier than its `watch_period_end_date`. When it is accepted the loan's `is_npa` is set to 0.

**Refused when**

- Refused when un-marking before the watch period end date.

**Evidence** [loan.py L526–528](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L526-L528) `Loan.on_update_after_submit`; [loan.py L542–544](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L542-L544) `Loan.on_update_after_submit`

---

<a id="l-loan-153"></a>

### L-LOAN-153 · Manual NPA marking on a submitted loan

`state` · trigger `on_update_after_submit` · applies to Loan · confidence high

When `manual_npa` changes, the applicant-wide NPA update is run with the new value as both NPA and manual flag, dated today (see the applicant NPA rules). When it is turned on, the loan's overdue interest is also moved to suspense with value date today.

**Evidence** [loan.py L530–540](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L530-L540) `Loan.on_update_after_submit`

---

<a id="l-loan-154"></a>

### L-LOAN-154 · Freezing a loan

`state` · trigger `on_update_after_submit` · applies to Loan, Loan Freeze Log · confidence high

When `freeze_account` is switched on: a freeze log is written with `freeze_date` and reason, demands of the loan dated on or after the freeze date are reversed, interest accruals are reversed from that date, days past due are recalculated and interest accrual is processed as of the freeze date.

**Evidence** [loan.py L546–551](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L546-L551) `Loan.on_update_after_submit`; [loan.py L2349–2358](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2349-L2358) `create_loan_feeze_log`; [loan_demand.py L580–591](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L580-L591) `reverse_demands`

---

<a id="l-loan-155"></a>

### L-LOAN-155 · Unfreezing a loan

`state` · trigger `on_update_after_submit` · applies to Loan, Loan Freeze Log · confidence high

When `freeze_account` is switched off, `freeze_date` is cleared, interest accrual is processed up to today, and a freeze log with `unfreeze_date` today and no freeze date is written.

**Evidence** [loan.py L552–555](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L552-L555) `Loan.on_update_after_submit`; [loan.py L2349–2358](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2349-L2358) `create_loan_feeze_log`

---

<a id="l-loan-156"></a>

### L-LOAN-156 · Limit changes on a submitted loan

`calculation` · trigger `before_update_after_submit, on_update_after_submit` · applies to Loan · confidence high

Before an update of a submitted loan is saved, a `maximum_limit_amount` below `utilized_limit_amount` is refused, and `available_limit_amount` is increased by the new maximum minus the stored maximum (a decrease lowers it). After saving, a changed maximum is copied to `loan_amount`.

**Refused when**

- Refused when the new maximum limit is below the utilised amount.

**Formula**

new available limit = old `available_limit_amount` + new `maximum_limit_amount` - stored `maximum_limit_amount`

**Evidence** [loan.py L576–577](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L576-L577) `Loan.before_update_after_submit`; [loan.py L579–585](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L579-L585) `Loan.update_available_limit_amount`; [loan.py L557–558](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L557-L558) `Loan.on_update_after_submit`

---

<a id="l-loan-157"></a>

### L-LOAN-157 · Limit change log for lines of credit

`automation` · trigger `on_submit, on_update_after_submit` · applies to Loan, Loan Limit Change Log · confidence high

Only for schedule type Line of Credit, a `Loan Limit Change Log` for value type Maximum Limit Amount is written: at booking (dated the posting date) with the whole maximum limit, and after every update of the submitted loan (event Limit Renewal, dated today) with the new maximum minus the value before the save, which is 0 when the limit did not change.

**Evidence** [loan.py L460–460](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L460-L460) `Loan.on_submit`; [loan.py L562–574](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L562-L574) `Loan.create_loan_limit_change_log`; [loan_limit_change_log.py L27–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.py#L27-L29) `create_loan_limit_change_log`

---

<a id="l-loan-158"></a>

### L-LOAN-158 · Missing loan fields

`defaulting` · trigger `validate` · applies to Loan · confidence high

An empty `company` takes the default company and an empty `posting_date` today. An empty or zero `rate_of_interest` takes the product's rate. A draft term loan that is not a line of credit and has no `repayment_frequency` is set to Monthly.

**Evidence** [loan.py L587–605](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L587-L605) `Loan.set_missing_fields`

---

<a id="l-loan-159"></a>

### L-LOAN-159 · Sanctioned amount ceiling on a loan

`validation` · trigger `validate` · applies to Loan · confidence high

If a `Sanctioned Loan Amount` record with a non-zero `sanctioned_amount_limit` exists for the applicant and company, the loan amount plus the applicant's existing exposure must not exceed the limit raised by the product's `sanctioned_amount_tolerance_percentage` (blank as 0). Equality is allowed; without a limit nothing is checked.

**Refused when**

- Refused when the sanctioned amount limit is crossed.

**Formula**

allowed = sanctioned_amount_limit * (1 + tolerance / 100); refuse if loan_amount + total_loan_amount &gt; allowed

**Evidence** [loan.py L607–625](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L607-L625) `Loan.check_sanctioned_amount_limit`; [loan.py L1018–1023](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1018-L1023) `get_sanctioned_amount_limit`

---

<a id="l-loan-160"></a>

### L-LOAN-160 · Loan totals

`calculation` · trigger `validate` · applies to Loan · confidence high

Recalculating totals sets `total_interest_payable` and `total_amount_paid` to 0 and `total_payment` to 0, except that a non-term loan gets `total_payment` equal to `loan_amount`. When asked to persist on insert, interest payable, monthly repayment amount and total payment are written directly.

**Evidence** [loan.py L636–647](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L636-L647) `Loan.calculate_totals`

---

<a id="l-loan-161"></a>

### L-LOAN-161 · Loan application must be submitted and approved

`validation` · trigger `validate` · applies to Loan · confidence high

When a loan with a `loan_application` is new or being submitted, the application must be submitted (document status 1) and have status Approved. Other saves skip the check, so a draft made earlier is checked again at submission.

**Refused when**

- Refused when the application is not submitted.
- Refused when the application status is not Approved.

**Evidence** [loan.py L649–665](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L649-L665) `Loan.validate_loan_application`

---

<a id="l-loan-162"></a>

### L-LOAN-162 · Deriving the loan amount

`defaulting` · trigger `validate` · applies to Loan · confidence high

For a Line of Credit the loan amount is always the `maximum_limit_amount`. Otherwise an empty loan amount is taken from the linked loan application's `loan_amount`.

**Evidence** [loan.py L667–672](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L667-L672) `Loan.set_loan_amount`

---

<a id="l-loan-163"></a>

### L-LOAN-163 · Loan amount checks

`validation` · trigger `validate` · applies to Loan · confidence high

A loan amount above a non-zero `maximum_limit_amount` is refused. A loan amount is mandatory except for a line of credit. A secured loan without a loan application must have a `maximum_loan_amount`.

**Refused when**

- Refused when the loan amount exceeds the maximum limit amount.
- Refused when the loan amount is empty and the loan is not a line of credit.
- Refused when a secured loan without application has no maximum loan amount.

**Evidence** [loan.py L674–683](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L674-L683) `Loan.validate_loan_amount`

---

<a id="l-loan-164"></a>

### L-LOAN-164 · Opening GL entries of an imported loan

`posting` · trigger `on_submit, on_cancel` · applies to Loan · confidence high

With loan accounting enabled, an imported loan posts one opening entry pair per positive opening balance, dated the migration date (else the posting date, else today), with accounts from the loan product. On cancel the posted entries of the loan are reversed instead of rebuilt. Nothing is submitted to the ledger when there are no positive balances.

**Settings**

- Company `enable_loan_accounting`: nothing is posted when off.

**Edge cases**

- Posting goes through the loan controller, whose import skip applies only to disbursement, demand, accrual and repayment records, not to the loan itself.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | loan account and receivable accounts of the product | product payment account | opening balances in company currency | reverse entries for the voucher |

**Evidence** [loan.py L752–777](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L752-L777) `Loan.make_gl_entries`; [loan.py L861–865](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L861-L865) `Loan.get_opening_posting_date`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-loan-165"></a>

### L-LOAN-165 · Loan controller posting switch

`posting` · trigger `called-by: LoanController.make_gl_entries` · applies to Loan, Loan Disbursement, Loan Demand, Loan Interest Accrual, Loan Repayment · confidence high

All loan vouchers post to the general ledger only when the company has `enable_loan_accounting`. Disbursement, demand, interest accrual and repayment records additionally skip posting when flagged `is_imported` or when an import is running.

**Settings**

- Company `enable_loan_accounting`: nothing is posted when off.

**Evidence** [loan_controller.py L10–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/controllers/loan_controller.py#L10-L28) `LoanController.make_gl_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-loan-166"></a>

### L-LOAN-166 · Opening balances of an imported loan

`calculation` · trigger `on_submit` · applies to Loan · confidence high

The balances are: the loan account with the outstanding principal; and the product's interest, penalty and additional interest receivable accounts with the sums of the import rows' opening interest, penalty and additional outstanding. Each amount is rounded to currency precision (2 when unset); those of 0 or less are dropped, and a positive amount with no account is refused. Opening charge outstanding is not included.

**Refused when**

- Refused when a positive balance has no receivable account in the loan product.

**Evidence** [loan.py L779–807](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L779-L807) `Loan.get_opening_balances`; [loan_product.py L227–239](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L227-L239) `get_loan_product_accounts`

---

<a id="l-loan-167"></a>

### L-LOAN-167 · Outstanding principal of an imported loan

`calculation` · trigger `on_submit` · applies to Loan · confidence high

Outstanding principal is the sum of the import rows' opening principal outstanding plus the principal of all rows not yet demanded in the loan's active submitted repayment schedules, rounded to currency precision.

**Formula**

outstanding = sum(opening_principal_outstanding) + sum(principal_amount where demand_generated = 0)

**Evidence** [loan.py L809–815](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L809-L815) `Loan.get_outstanding_principal_amount`; [loan.py L817–818](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L817-L818) `Loan.get_opening_amount`; [loan.py L820–838](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L820-L838) `Loan.get_schedule_principal`

---

<a id="l-loan-168"></a>

### L-LOAN-168 · Opening entry accounts must be set on the product

`validation` · trigger `on_submit` · applies to Loan · confidence high

Opening entries need the loan product's `loan_account` and `payment_account`; either being empty is refused.

**Refused when**

- Refused when the product has no loan account.
- Refused when the product has no payment account.

**Evidence** [loan.py L867–885](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L867-L885) `Loan.get_opening_accounts_from_loan_product`

---

<a id="l-loan-169"></a>

### L-LOAN-169 · Shape of an opening GL entry pair

`posting` · trigger `on_submit` · applies to Loan · confidence high

For each balance two rows are built: the balance account debited by the amount, and the payment account with a negative debit of the same amount (which becomes a credit). Both rows have voucher and against voucher equal to the loan, the loan's cost center, the opening posting date, `is_opening` Yes and a remark naming the loan. Party type and party are set only on a row whose account type is Receivable or Payable.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | balance account | payment account (as negative debit) | balance, account and company currency equal | voucher reversal |

**Evidence** [loan.py L887–944](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L887-L944) `Loan.add_opening_gl_entry`

---

<a id="l-loan-170"></a>

### L-LOAN-170 · Exposure: principal still at risk

`calculation` · trigger `called-by: check_sanctioned_amount_limit` · applies to Loan · confidence medium

An applicant's exposure in a company sums, over submitted loans not Closed: for Disbursed, Active and Loan Closure Requested loans `total_payment` minus interest payable, principal paid and written off amount; for Partially Disbursed the same using `disbursed_amount` instead of `total_payment`; for Sanctioned loans `total_payment`. Other statuses add nothing, and blanks count as 0.

**Edge cases**

- A sanctioned term loan has total payment 0 until its schedule sets it, so it may add nothing.

**Evidence** [loan.py L947–966](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L947-L966) `get_total_loan_amount`; [loan.py L995–1011](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L995-L1011) `get_total_loan_amount`

---

<a id="l-loan-171"></a>

### L-LOAN-171 · Exposure: unpaid interest

`calculation` · trigger `called-by: check_sanctioned_amount_limit` · applies to Loan · confidence high

To the principal exposure is added the sum of `interest_amount` of all submitted interest accruals of the applicant in the company minus the sum of `total_interest_paid` of all submitted repayments, whatever the status of the loans, including closed ones.

**Formula**

interest = sum(accrued interest) - sum(interest paid)

**Evidence** [loan.py L968–993](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L968-L993) `get_total_loan_amount`; [loan.py L1013–1015](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1013-L1015) `get_total_loan_amount`

---

<a id="l-loan-172"></a>

### L-LOAN-172 · Loan closure request: what is outstanding

`calculation` · trigger `api:lending.loan_management.doctype.loan.loan.request_loan_closure` · applies to Loan · confidence high

A user with write permission on the loan asks to close it as of a date (today by default). The outstanding is pending principal plus interest plus penalty minus excess amount paid, as returned by the repayment amount calculation.

**Refused when**

- Refused without write permission on the loan.

**Formula**

pending = pending_principal_amount + interest_amount + penalty_amount - excess_amount_paid

**Evidence** [loan.py L1027–1042](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1027-L1042) `request_loan_closure`

---

<a id="l-loan-173"></a>

### L-LOAN-173 · Loan closure request: small balances and refusal

`validation` · trigger `api:lending.loan_management.doctype.loan.loan.request_loan_closure` · applies to Loan · confidence high

If the outstanding is non-zero with absolute value below the product's `write_off_amount`, or the loan status is Settled, a write-off is created through the write-off helper and submitted. Otherwise, if the outstanding rounded to currency precision is above 0, the request is refused stating the amount. Zero or negative outstanding passes.

**Settings**

- Loan Product `write_off_amount` is the automatic write-off limit.

**Refused when**

- Refused when an outstanding above the write-off limit remains.

**Evidence** [loan.py L1044–1053](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1044-L1053) `request_loan_closure`

---

<a id="l-loan-174"></a>

### L-LOAN-174 · Loan closure request: resulting state

`state` · trigger `api:lending.loan_management.doctype.loan.loan.request_loan_closure` · applies to Loan · confidence high

With `auto_close` the loan becomes Closed with `closure_date` equal to the request date, and its active submitted repayment schedule is set to Closed; otherwise the loan becomes Loan Closure Requested. A message saying which happened is returned and the closure is reported to telemetry. The desk offers the request on Disbursed and Partially Disbursed loans not repaid from salary.

**Edge cases**

- Only one active schedule is fetched, so a line of credit with several keeps the others active.
- The server does not check the loan status before changing it.

**Evidence** [loan.py L1055–1077](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1055-L1077) `request_loan_closure`

---

<a id="l-loan-175"></a>

### L-LOAN-175 · Fetching an application for the loan form

`integration` · trigger `api:lending.loan_management.doctype.loan.loan.get_loan_application` · applies to Loan · confidence high

A user with read permission on the `Loan Application` receives the whole application record. The loan form copies its fields, makes them read only and, for secured loans, loads the proposed pledges.

**Refused when**

- Refused without read permission on the application.

**Evidence** [loan.py L1081–1086](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1081-L1086) `get_loan_application`

---

<a id="l-loan-176"></a>

### L-LOAN-176 · Closing an unsecured term loan

`state` · trigger `api:lending.loan_management.doctype.loan.loan.close_unsecured_term_loan` · applies to Loan · confidence high

A user with write permission may set a loan to Closed only when its status is Loan Closure Requested, it is a term loan and it is not secured; otherwise the request is refused. No closure date or schedule status is written.

**Refused when**

- Refused when the loan is not a closure-requested unsecured term loan.
- Refused without write permission.

**Evidence** [loan.py L1090–1105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1090-L1105) `close_unsecured_term_loan`

---

<a id="l-loan-177"></a>

### L-LOAN-177 · Creating a disbursement from a loan

`integration` · trigger `api:lending.loan_management.doctype.loan.loan.make_loan_disbursement, called-by: Loan.on_submit` · applies to Loan · confidence high

The caller needs create permission on `Loan Disbursement` and read permission on the loan. A new disbursement is built (not saved), submitted only when `submit` is set, and returned, as a plain dictionary when `as_dict` is set. The desk button is shown for Sanctioned, Partially Disbursed and Active loans and passes the loan amount minus the disbursed amount, or 0.

**Refused when**

- Refused without either permission.

**Edge cases**

- An amount of 0 falls back to the full loan amount in the builder.

**Evidence** [loan.py L1109–1141](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1109-L1141) `make_loan_disbursement`

---

<a id="l-loan-178"></a>

### L-LOAN-178 · Default content of a new disbursement

`defaulting` · trigger `called-by: make_loan_disbursement, borrower portal` · applies to Loan · confidence high

The disbursement takes the loan, applicant and company. Its `disbursement_date` is the `posting_date` argument or today, and its `posting_date` is the `disbursement_date` argument or today (the two are crossed). Start date and frequency default from the loan, the amount is the requested amount or `loan_amount`, `is_term_loan` comes from the argument or loan, and `repayment_method` is copied except for lines of credit. This builder checks no permissions.

**Evidence** [loan.py L1144–1171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1144-L1171) `new_loan_disbursement`

---

<a id="l-loan-179"></a>

### L-LOAN-179 · Charges copied to a new disbursement

`defaulting` · trigger `called-by: new_loan_disbursement` · applies to Loan · confidence high

Every row of the loan's `loan_charges` is appended to `loan_disbursement_charges` with its charge, amount, account and `treatment_of_charge`.

**Evidence** [loan.py L1173–1184](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1173-L1184) `new_loan_disbursement`

---

<a id="l-loan-180"></a>

### L-LOAN-180 · Creating a repayment entry from a loan

`integration` · trigger `api:lending.loan_management.doctype.loan.loan.make_repayment_entry` · applies to Loan · confidence high

A user with read permission on the loan receives an unsaved `Loan Repayment` carrying the supplied loan, applicant, product, company and optional disbursement, with `posting_date` and `value_date` today.

**Refused when**

- Refused without read permission on the loan.

**Evidence** [loan.py L1188–1212](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1188-L1212) `make_repayment_entry`

---

<a id="l-loan-181"></a>

### L-LOAN-181 · Drafting a loan write-off

`integration` · trigger `api:lending.loan_management.doctype.loan.loan.make_loan_write_off, called-by: request_loan_closure` · applies to Loan · confidence high

The caller needs write permission on `Loan Write Off` and on the loan. The pending principal is computed at the posting date (today by default). A supplied amount above it is refused; no amount means the whole pending principal. A write-off with the company's `write_off_account`, that amount and `is_settlement_write_off` set is saved as a draft and returned.

**Refused when**

- Refused without the two write permissions.
- Refused when the amount exceeds the pending principal.

**Evidence** [loan.py L1216–1251](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1216-L1251) `make_loan_write_off`

---

<a id="l-loan-182"></a>

### L-LOAN-182 · Releasing securities of a whole loan

`integration` · trigger `api:lending.loan_management.doctype.loan.loan.unpledge_security` · applies to Loan Security Release · confidence high

The caller needs create permission on `Loan Security Release`, and write permission on the loan when one is given. Without a `security_map` every quantity still pledged on the loan is released; a map given as text is parsed. A release for the loan's company and applicant is built with it.

**Refused when**

- Refused without create permission on releases.
- Refused without write permission on the loan.

**Evidence** [loan.py L1254–1282](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1254-L1282) `unpledge_security`; [loan_security_release.py L288–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L288-L294) `get_pledged_security_qty`

---

<a id="l-loan-183"></a>

### L-LOAN-183 · Releasing the securities of one assignment

`integration` · trigger `api:lending.loan_management.doctype.loan.loan.unpledge_security` · applies to Loan Security Release · confidence high

When no loan is given but a `loan_security_assignment` is, the caller needs read permission on it. Quantities are summed per security over the assignment's rows (a mutual fund scheme can appear on several) and a release is built for the assignment's loan, company and applicant.

**Refused when**

- Refused without read permission on the assignment.

**Open questions**

- With neither a loan nor an assignment the code would fail on an undefined release.

**Evidence** [loan.py L1284–1301](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1284-L1301) `unpledge_security`

---

<a id="l-loan-184"></a>

### L-LOAN-184 · Saving, submitting and approving a release

`state` · trigger `api:lending.loan_management.doctype.loan.loan.unpledge_security` · applies to Loan Security Release · confidence high

Each release row gets the `release_reference` supplied for its security, if any. The release is saved and submitted only when asked. Approval sets its status to Approved and saves, and is refused unless the release is submitted. The record is returned.

**Refused when**

- Refused when approval is requested for a release that is not submitted.

**Evidence** [loan.py L1303–1322](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1303-L1322) `unpledge_security`

---

<a id="l-loan-185"></a>

### L-LOAN-185 · Release rows skip zero quantities

`data-model` · trigger `called-by: unpledge_security` · applies to Loan Security Release · confidence high

A new release takes the applicant, loan and company, and one row per security whose quantity is non-zero; zero or empty quantities are left out.

**Evidence** [loan.py L1325–1336](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1325-L1336) `create_loan_security_release`

---

<a id="l-loan-186"></a>

### L-LOAN-186 · Number card for unpaid shortfalls

`report` · trigger `api:lending.loan_management.doctype.loan.loan.get_shortfall_applicants` · applies to Loan · confidence high

The number card counts the distinct loans, readable by the user, that have a `Loan Security Shortfall` in an open status (Pending, Notified, Escalated or Sale Triggered), and returns it as an integer. Despite its name it counts loans, not applicants.

**Evidence** [loan.py L1340–1348](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1340-L1348) `get_shortfall_applicants`; [loan_security_shortfall.py L49–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L49-L49) `<module>`

---

<a id="l-loan-187"></a>

### L-LOAN-187 · Refund amount of excess payment

`calculation` · trigger `api:lending.loan_management.doctype.loan.loan.make_refund_jv` · applies to Loan · confidence high

The caller needs write permission on `Journal Entry` and on the loan. Without an amount the refund is `total_principal_paid` minus `total_payment`, refused when negative; zero passes. A supplied non-zero amount is not checked against anything.

**Refused when**

- Refused when no excess amount is pending.
- Refused without the two write permissions.

**Formula**

amount = total_principal_paid - total_payment

**Evidence** [loan.py L1352–1380](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1352-L1380) `make_refund_jv`

---

<a id="l-loan-188"></a>

### L-LOAN-188 · Refund journal entry

`posting` · trigger `api:lending.loan_management.doctype.loan.loan.make_refund_jv` · applies to Loan · confidence medium

A payment journal entry is generated against the loan, debiting the party's `loan_account` and crediting the bank side `payment_account` with the refund amount, with the optional cheque number and date. It is submitted only when `submit` is set, otherwise returned unsaved. The desk offers it for Loan Closure Requested, Disbursed and Partially Disbursed loans.

**Open questions**

- The construction of the journal entry is in the ERP payment helper and was not examined.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | loan account (party) | payment account | refund amount | cancel the journal entry |

**Evidence** [loan.py L1382–1403](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1382-L1403) `make_refund_jv`

---

<a id="l-loan-189"></a>

### L-LOAN-189 · Days-past-due update: entry and schedules covered

`automation` · trigger `api:lending.loan_management.doctype.loan.loan.update_days_past_due_in_loans, called-by: Process Loan Classification, loan freeze` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

Days past due are recalculated for one loan (write permission required) as of a posting date, today by default, with the loan product defaulting to the loan's. The disbursements processed are those of the loan's submitted repayment schedules with status Active or Closed, optionally only the given `loan_disbursement`. Without such a schedule nothing happens.

**Refused when**

- Refused without write permission on the loan.

**Evidence** [loan.py L1406–1436](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1406-L1436) `update_days_past_due_in_loans`; [loan.py L1463–1463](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1463-L1463) `update_days_past_due_in_loans`

---

<a id="l-loan-190"></a>

### L-LOAN-190 · Back-dated days-past-due runs are reposted

`automation` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

If the posting date is earlier than yesterday and `force_update_dpd_in_loan` is off, the history is reposted instead: immediately during tests or imports, otherwise as a long-queue job after commit. The routine then returns, so only the first disbursement in the list is reposted in that call.

**Porting notes**

- The early return inside the loop looks unintended for loans with several disbursements.

**Evidence** [loan.py L1463–1494](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1463-L1494) `update_days_past_due_in_loans`

---

<a id="l-loan-191"></a>

### L-LOAN-191 · Frozen loans stop the days-past-due update

`state` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

For current-date processing, unless `ignore_freeze` is set, a loan whose `freeze_date` is earlier than the posting date is left entirely untouched. NPA thresholds per loan product and write-off thresholds per company are read from hourly caches.

**Evidence** [loan.py L1496–1500](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1496-L1500) `update_days_past_due_in_loans`; [loan.py L1998–2011](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1998-L2011) `get_dpd_threshold_map`

---

<a id="l-loan-192"></a>

### L-LOAN-192 · Days past due from the oldest unpaid instalment

`calculation` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

The first unpaid EMI demand of the disbursement up to the posting date (ordered by demand date) is used. Days past due are the days from its `demand_date` to the freeze date, or to the posting date when not frozen, plus 1, never below 0. The loan is NPA when the value is positive and strictly above a non-zero product threshold `days_past_due_threshold_for_npa`. When the loan has a freeze date both are then forced to 0.

**Formula**

dpd = max(0, (freeze_date or posting_date) - demand_date + 1)

**Evidence** [loan.py L1464–1472](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1464-L1472) `update_days_past_due_in_loans`; [loan.py L1502–1518](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1502-L1518) `update_days_past_due_in_loans`; [loan_repayment.py L2809–2821](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2809-L2821) `get_unpaid_demands`; [loan.py L1999–2002](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1999-L2002) `get_dpd_threshold_map`

---

<a id="l-loan-193"></a>

### L-LOAN-193 · Loan status updated only for yesterday or when forced

`state` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

With an overdue demand, loan and applicant classification is updated only if the posting date equals yesterday or `force_update_dpd_in_loan` is set; a run dated today records the log but does not update the loan.

**Evidence** [loan.py L1520–1533](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1520-L1533) `update_days_past_due_in_loans`

---

<a id="l-loan-194"></a>

### L-LOAN-194 · Watch period set from days past due

`state` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

If the loan already has a watch period end and days past due are exactly 1, a new watch period starts at the demand date. Otherwise, if the loan is NPA, has no watch period and has an approved submitted Normal Restructure for the company, it starts at the posting date. The end date is the start plus the company's `watch_period_post_loan_restructure_in_days`, applied to all the applicant's open loans.

**Settings**

- Company `watch_period_post_loan_restructure_in_days`.

**Evidence** [loan.py L1446–1461](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1446-L1461) `update_days_past_due_in_loans`; [loan.py L1535–1547](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1535-L1547) `update_days_past_due_in_loans`

---

<a id="l-loan-195"></a>

### L-LOAN-195 · Log and automatic write-off after a days-past-due update

`automation` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

After an overdue demand is evaluated a days-past-due log is stored for the disbursement and date. When the company's `days_past_due_threshold_for_auto_write_off` is non-zero and the value is strictly greater, an automatic write-off is created.

**Settings**

- Company `days_past_due_threshold_for_auto_write_off`.

**Evidence** [loan.py L1549–1556](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1549-L1556) `update_days_past_due_in_loans`; [loan.py L2005–2011](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2005-L2011) `get_dpd_threshold_write_off_map`

---

<a id="l-loan-196"></a>

### L-LOAN-196 · No unpaid demand resets days past due

`state` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

When a disbursement has no unpaid EMI demand, the loan and applicant status are updated with 0 days and not NPA (whatever the posting date) and a log with 0 is stored.

**Evidence** [loan.py L1557–1573](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1557-L1573) `update_days_past_due_in_loans`

---

<a id="l-loan-197"></a>

### L-LOAN-197 · Repost: demands and the no-demand case

`calculation` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

The repost reads submitted EMI demands of the loan, filtered by product and disbursement when given, summed by demand date and subtype and ordered by date. If there are none, status is reset to 0 days, not NPA, as of the posting date and a log with 0 is stored.

**Evidence** [loan.py L1576–1624](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1576-L1624) `repost_days_past_due_log`

---

<a id="l-loan-198"></a>

### L-LOAN-198 · Repost: applying repayments to demands

`calculation` · trigger `called-by: repost_days_past_due_log` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

Submitted repayments of the loan are summed per `value_date` in date order (filtered by product, and by disbursement only for a line of credit). For each date, in turn, every demand dated on or before it has its amount reduced by the remaining interest paid (Interest demands) or principal paid (Principal demands), each step capped at the demand amount and rounded to currency precision; the used part is consumed from the payment.

**Settings**

- System default `currency_precision`, 2 when unset.

**Evidence** [loan.py L1626–1669](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1626-L1669) `repost_days_past_due_log`; [loan.py L1580–1580](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1580-L1580) `repost_days_past_due_log`

---

<a id="l-loan-199"></a>

### L-LOAN-199 · Repost: daily log between repayments

`calculation` · trigger `called-by: repost_days_past_due_log` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

After each repayment date, every day from it to the next repayment date (today after the last), both ends included, that is not before the posting date gets a log: the days since the earliest demand still positive and due by that day, plus 1, or 0 when none. The log is stored under the disbursement of the last demand in the list. The loan's `days_past_due` is set to the last value, 0 if no day qualified. With no repayments at all nothing is logged or changed.

**Edge cases**

- Boundary days are processed twice, the later pass overwriting the log.

**Porting notes**

- One upsert per day can be very slow for old loans.

**Evidence** [loan.py L1649–1695](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1649-L1695) `repost_days_past_due_log`; [utils.py L17–20](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/utils.py#L17-L20) `daterange`

---

<a id="l-loan-200"></a>

### L-LOAN-200 · Automatic write-off record

`automation` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan, Loan Write Off · confidence high

An automatic write-off is created and submitted with just the loan and posting date, unless the loan's status is already Written Off.

**Evidence** [loan.py L1698–1703](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1698-L1703) `create_loan_write_off`

---

<a id="l-loan-201"></a>

### L-LOAN-201 · One days-past-due log per loan, date and disbursement

`data-model` · trigger `called-by: update_days_past_due_in_loans, repost, NPA restore` · applies to Loan, Days Past Due Log, Loan Disbursement · confidence high

The log for a loan, `posting_date` and disbursement is updated under a row lock if it exists, otherwise created, with days past due and the classification run reference, and saved ignoring permissions. Saving it triggers the collections handler.

**Evidence** [loan.py L1706–1727](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1706-L1727) `create_dpd_record`; [hooks.py L178–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L178-L181) `<module>`

---

<a id="l-loan-202"></a>

### L-LOAN-202 · Days past due of a line of credit

`calculation` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

For a Line of Credit the given value is stored on the disbursement (without changing its modification stamp) and the loan's value becomes the highest `days_past_due` among its submitted disbursements, which is then used for classification and storage.

**Evidence** [loan.py L1757–1775](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1757-L1775) `update_loan_and_customer_status`

---

<a id="l-loan-203"></a>

### L-LOAN-203 · Classification held during the watch period

`state` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

While the loan's `watch_period_end_date` is on or after the posting date, its current classification code and name are kept. Otherwise they are derived from days past due and company, using written-off ranges when the status is Written Off.

**Evidence** [loan.py L1748–1755](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1748-L1755) `update_loan_and_customer_status`; [loan.py L1777–1784](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1777-L1784) `update_loan_and_customer_status`

---

<a id="l-loan-204"></a>

### L-LOAN-204 · Stored classification result

`state` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

At the end the loan's days past due, classification code and name are written directly without changing the modification stamp.

**Evidence** [loan.py L1873–1882](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1873-L1882) `update_loan_and_customer_status`

---

<a id="l-loan-205"></a>

### L-LOAN-205 · Settled loans clear suspense and charges

`posting` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

For a loan with status Settled, the suspense entries and charges are written off as of the posting date and no NPA evaluation takes place.

**Evidence** [loan.py L1786–1788](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1786-L1788) `update_loan_and_customer_status`

---

<a id="l-loan-206"></a>

### L-LOAN-206 · Back-dated repayment: removing NPA

`state` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

When the update is flagged back-dated, the loan is not Settled and days past due are below the product threshold, the previous NPA flag is the newest non-delinked `Loan NPA Log` dated before the posting date. The actual days are days past due plus the days from the posting date to the newest days-past-due log. NPA is removed for the applicant (event Loan Repayment) and suspense and charges are written off as of that log date if (no previous NPA and actual days are below the threshold), or actual days are 0, or days past due are 0.

**Formula**

`actual_dpd` = `days_past_due` + (newest log date - `posting_date`)

**Evidence** [loan.py L1789–1816](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1789-L1816) `update_loan_and_customer_status`

---

<a id="l-loan-207"></a>

### L-LOAN-207 · Back-dated repayment: restoring NPA

`state` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

Otherwise, if the previous NPA flag was set and the loan is not marked `unmark_npa`, the applicant is marked NPA again, a log with the actual days is stored, and overdue interest and charges are moved to suspense as of the newest log date.

**Edge cases**

- The test on a current NPA value reads a field that is not fetched, so it never blocks.

**Evidence** [loan.py L1817–1823](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1817-L1823) `update_loan_and_customer_status`

---

<a id="l-loan-208"></a>

### L-LOAN-208 · Marking the applicant NPA

`state` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

When the loan qualifies as NPA and is not `unmark_npa`, every open loan of the applicant not yet NPA first has its overdue interest and charges moved to suspense as of the posting date; then the applicant-wide NPA flag is set.

**Evidence** [loan.py L1825–1840](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1825-L1840) `update_loan_and_customer_status`

---

<a id="l-loan-209"></a>

### L-LOAN-209 · Clearing NPA when no arrears remain

`state` · trigger `called-by: update_loan_and_customer_status` · applies to Loan, Loan Disbursement, Customer · confidence high

In other cases the highest stored days past due across all loan records of the applicant is read (before this update is written). Only if it is 0, or a freeze date was passed, and this loan is currently NPA, are suspense and charges written off for every open loan and the applicant-wide flag updated with the given value.

**Edge cases**

- Because the stored value of this loan is still the old one, NPA can be cleared only on a later run.
- The maximum is not limited by company or loan status.

**Evidence** [loan.py L1842–1871](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1842-L1871) `update_loan_and_customer_status`

---

<a id="l-loan-210"></a>

### L-LOAN-210 · Open loans of an applicant

`data-model` · trigger `called-by: update_loan_and_customer_status` · applies to Loan · confidence high

An applicant's open loans are submitted loans of that applicant type and applicant with status Disbursed, Partially Disbursed or Active, in any company.

**Evidence** [loan.py L1885–1895](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1885-L1895) `get_all_active_loans_for_the_customer`

---

<a id="l-loan-211"></a>

### L-LOAN-211 · Applicant-wide NPA change only on a change

`state` · trigger `called-by: manual NPA, status update, loan restructure` · applies to Loan, Loan Disbursement, Customer · confidence high

The NPA flag is propagated only when it differs from the named loan's current `is_npa`; then the applicant's loans are updated and the `Customer` record with the applicant's name gets `is_npa` set.

**Evidence** [loan.py L1898–1915](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1898-L1915) `update_all_linked_loan_customer_npa_status`

---

<a id="l-loan-212"></a>

### L-LOAN-212 · Loans updated by an NPA change

`state` · trigger `called-by: update_all_linked_loan_customer_npa_status` · applies to Loan, Loan Disbursement, Customer · confidence high

The update locks and changes the applicant's submitted loans that are not `unmark_npa`, have status Disbursed, Partially Disbursed or Active, and have no watch period or one that ended before the posting date. Each gets `is_npa`, plus `manual_npa` only when that flag is truthy (it is never cleared here), and an NPA log.

**Evidence** [loan.py L1918–1947](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1918-L1947) `update_npa_check`

---

<a id="l-loan-213"></a>

### L-LOAN-213 · NPA log entry

`data-model` · trigger `called-by: update_npa_check` · applies to Loan NPA Log · confidence high

An NPA log records loan, `npa_date`, the NPA value, the manual flag (with `manual_npa_date` when set) and the triggering event, saved ignoring permissions.

**Evidence** [loan.py L1950–1959](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1950-L1959) `create_loan_npa_log`

---

<a id="l-loan-214"></a>

### L-LOAN-214 · Watch period end applied to all open loans

`state` · trigger `called-by: update_days_past_due_in_loans` · applies to Loan · confidence high

The given end date is written to `watch_period_end_date` of all the applicant's submitted loans with status Disbursed, Partially Disbursed or Active, across companies.

**Evidence** [loan.py L1962–1969](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1962-L1969) `update_watch_period_date_for_all_loans`

---

<a id="l-loan-215"></a>

### L-LOAN-215 · Classification ranges

`calculation` · trigger `called-by: days-past-due update and collections` · applies to Loan, Company · confidence high

The company's `Loan Classification Range` rows are read in order of `min_dpd_range`; the first whose minimum and maximum include the days past due (both inclusive) and whose written-off flag equals the loan's is chosen. With no match the code and name are empty.

**Evidence** [loan.py L1972–1995](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1972-L1995) `get_classification_code_and_name`

---

<a id="l-loan-216"></a>

### L-LOAN-216 · NPA: overdue amounts to move to suspense

`calculation` · trigger `called-by: NPA marking, manual NPA` · applies to Loan, Journal Entry · confidence high

As of a posting date (today by default), the receivable balance of each of the product's interest, additional interest and penalty receivable accounts is the sum of credit minus debit of non-cancelled GL rows against the loan dated up to that date. Unbooked interest is the accrued normal interest since the last demand (submitted, non-imported accruals dated before the posting date) less partially pre-paid interest demands.

**Evidence** [loan.py L2014–2078](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2014-L2078) `move_unpaid_interest_to_suspense_ledger`; [loan_repayment.py L3437–3448](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3437-L3448) `get_unbooked_interest`; [loan_repayment.py L3482–3496](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3482-L3496) `get_accrued_interest`; [loan_product.py L227–239](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L227-L239) `get_loan_product_accounts`

---

<a id="l-loan-217"></a>

### L-LOAN-217 · NPA: moving normal interest to suspense

`posting` · trigger `called-by: move_unpaid_interest_to_suspense_ledger` · applies to Loan, Journal Entry · confidence high

If the interest receivable balance is non-zero or unbooked interest is positive, a journal entry for the absolute balance plus unbooked interest debits interest income and credits `suspense_interest_income`. A missing suspense account is refused.

**Refused when**

- Refused when the suspense account is not set on the loan product.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | interest income | interest suspense | absolute receivable balance plus unbooked interest | by write-off of suspense entries |

**Evidence** [loan.py L2080–2094](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2080-L2094) `move_unpaid_interest_to_suspense_ledger`; [loan_product.py L247–258](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L247-L258) `validate_suspense_account`

---

<a id="l-loan-218"></a>

### L-LOAN-218 · NPA: moving penalty and additional interest to suspense

`posting` · trigger `called-by: move_unpaid_interest_to_suspense_ledger` · applies to Loan, Journal Entry · confidence high

A non-zero penalty receivable balance is moved, debiting penalty income and crediting `penalty_suspense_account`. A non-zero additional interest balance is moved (debit additional interest income, credit `additional_interest_suspense`) only when its receivable account differs from the interest receivable account. Each needs its suspense account.

**Refused when**

- Refused when a needed suspense account is missing on the product.

**Evidence** [loan.py L2096–2130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2096-L2130) `move_unpaid_interest_to_suspense_ledger`; [loan_product.py L247–258](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L247-L258) `validate_suspense_account`

---

<a id="l-loan-219"></a>

### L-LOAN-219 · Suspense entry for interest accrued on an NPA loan

`posting` · trigger `on_submit of Loan Interest Accrual` · applies to Loan Interest Accrual, Journal Entry · confidence high

On submit of an accrual of an NPA, not un-marked loan that is not Written Off (unless consolidation defers it), a suspense entry is made if loan accounting is on: penal for any interest type other than Normal Interest. The amount less `additional_interest` debits the penalty or interest income account and credits the matching suspense account; a positive additional interest part is booked separately to the additional accounts. The journal names are returned and stored on the accrual.

**Refused when**

- Refused when a needed suspense account is missing and the amount is positive.

**Evidence** [loan.py L2133–2187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2133-L2187) `make_suspense_journal_entry`; [loan_interest_accrual.py L134–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L134-L160) `LoanInterestAccrual.on_submit`

---

<a id="l-loan-220"></a>

### L-LOAN-220 · NPA: overdue charges to suspense

`posting` · trigger `called-by: NPA marking, on_submit of Sales Invoice` · applies to Loan, Journal Entry · confidence high

Each unpaid Charges demand of the loan up to the date (only those of one invoice when a charge invoice is submitted for an NPA loan) is converted to its net amount and, only if the product's `Loan Charges` row for that charge has a `suspense_account`, a journal entry debits the charge `income_account` and credits the suspense account.

**Evidence** [loan.py L2190–2228](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2190-L2228) `move_receivable_charges_to_suspense_ledger`; [sales_invoice.py L138–145](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L138-L145) `make_suspense_gl_entry_for_charges`

---

<a id="l-loan-221"></a>

### L-LOAN-221 · Net amount of a charge for suspense

`calculation` · trigger `called-by: move_receivable_charges_to_suspense_ledger` · applies to Sales Invoice · confidence high

The tax-exclusive amount is found by building an unsaved `Sales Invoice` in the default currency at conversion rate 1 with one item (the charge type, quantity 1, rate the outstanding amount), filling defaults, validating it and taking `base_net_total`.

**Porting notes**

- A full invoice validation is run only to strip taxes.

**Evidence** [loan.py L2231–2264](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2231-L2264) `get_base_charge_amount`

---

<a id="l-loan-222"></a>

### L-LOAN-222 · Loan journal entry

`posting` · trigger `called-by: suspense and write-off routines` · applies to Loan, Journal Entry · confidence high

Nothing is posted when the amount rounds to 0 at currency precision or loan accounting is off. Otherwise a journal entry is submitted debiting one account and crediting the other by the amount (swapped when `is_reverse`), both lines referencing the loan with its cost center, or the company default. Journal validation is skipped, update notices are suppressed during reposts, and the entry's name is returned.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | given debit account | given credit account | the amount passed | post with is_reverse or cancel |

**Evidence** [loan.py L2267–2326](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2267-L2326) `make_journal_entry`; [utils.py L441–443](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L441-L443) `get_loan_cost_center`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-loan-223"></a>

### L-LOAN-223 · Cycle date of the first instalment

`calculation` · trigger `api:lending.loan_management.doctype.loan.loan.get_cyclic_date` · applies to Loan, Loan Disbursement, Loan Repayment Schedule · confidence high

The cycle date is the last day of the posting date's month plus the product's `cyclic_day_of_the_month` days. Unless broken-period interest is ignored, if the days from posting date to that date are fewer than `min_days_bw_disbursement_first_repayment`, it becomes the last day of that date's month plus the cycle day.

**Formula**

d = last day of the month of `posting_date` + `cycle_day`; if d - `posting_date` &lt; minimum days then d = last day of the month of d + `cycle_day`

**Evidence** [loan.py L2329–2346](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2329-L2346) `get_cyclic_date`

---

<a id="l-loan-224"></a>

### L-LOAN-224 · Automatic closing of expired lines of credit

`automation` · trigger `scheduler:daily_long` · applies to Loan · confidence high

Submitted Line of Credit loans in status Active whose `limit_applicable_end` is set and not after the run date (today by default) and whose `utilized_limit_amount` is 0 are set to Closed with that `closure_date`, by one direct update.

**Evidence** [loan.py L2361–2377](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2361-L2377) `auto_close_loc_loans`; [hooks.py L251–251](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L251-L251) `<module>`

---

<a id="l-loan-225"></a>

### L-LOAN-225 · Voucher subtype for ledger views

`report` · trigger `called-by: voucher_subtypes hook` · applies to Loan Repayment, Loan Interest Accrual, Loan Demand · confidence high

The voucher subtype shown for a repayment is its `repayment_type`, for an accrual its `interest_type` and for a demand its `demand_subtype`.

**Evidence** [loan.py L2380–2387](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2380-L2387) `get_voucher_subtypes`

---

<a id="l-loan-226"></a>

### L-LOAN-226 · Order of application validation

`automation` · trigger `validate` · applies to Loan Application · confidence high

Saving a loan application computes pledge values, derives the loan amount, checks it, checks the repayment method (term loans only), the product's company and the employee's company, computes repayment figures and checks the sanctioned limit.

**Evidence** [loan_application.py L86–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L86-L98) `LoanApplication.validate`

---

<a id="l-loan-227"></a>

### L-LOAN-227 · Status change after submission

`validation` · trigger `before_update_after_submit` · applies to Loan Application · confidence high

A submitted application's `status` cannot be changed once a loan that is not cancelled exists for it.

**Refused when**

- Refused when a draft or submitted loan already exists for the application.

**Evidence** [loan_application.py L100–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L100-L101) `LoanApplication.before_update_after_submit`; [loan_application.py L162–175](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L162-L175) `LoanApplication.validate_status_change`

---

<a id="l-loan-228"></a>

### L-LOAN-228 · Reusing an existing customer for an applicant

`defaulting` · trigger `before_save` · applies to Loan Application · confidence high

For a Customer application without an `applicant`, the customer proven to own `applicant_email_address` is used: one reached through a contact e-mail or the customer's own e-mail, whose portal logins (if any) include that address. The login user is linked to it only when it is also the single unclaimed customer whose primary address this is; nothing else is created.

**Porting notes**

- This runs after validate, so the sanctioned limit check saw no applicant.

**Evidence** [loan_application.py L103–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L103-L111) `LoanApplication.before_save`; [accounts.py L9–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/portal/accounts.py#L9-L34) `customer_for_email`; [accounts.py L67–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/portal/accounts.py#L67-L95) `customer_owning_email`

---

<a id="l-loan-229"></a>

### L-LOAN-229 · Creating a customer from an application

`automation` · trigger `before_save` · applies to Loan Application · confidence high

When no customer is found, a first name (`applicant_name`, not blank) is required. A `Customer` of type Company is saved with the name and phone, then a Contact with the e-mail and phone linked to it, and a Billing Address only if any of the address lines, city, state or zip code is filled. They become the customer's primary contact and address, the applicant is set, and the matching user is linked as portal user.

**Refused when**

- Refused when the applicant name is blank and a customer must be created.

**Evidence** [loan_application.py L112–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L112-L160) `LoanApplication.before_save`; [accounts.py L98–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/portal/accounts.py#L98-L108) `link_portal_user`

---

<a id="l-loan-230"></a>

### L-LOAN-230 · Repayment method requirements

`validation` · trigger `validate` · applies to Loan Application · confidence high

For a term loan, Repay Over Number of Periods requires `repayment_periods`. Repay Fixed Amount per Period forces the frequency to Monthly, requires `repayment_amount` and refuses one above the loan amount.

**Refused when**

- Refused when periods are missing.
- Refused when the repayment amount is missing.
- Refused when the repayment amount exceeds the loan amount.

**Evidence** [loan_application.py L177–186](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L177-L186) `LoanApplication.validate_repayment_method`

---

<a id="l-loan-231"></a>

### L-LOAN-231 · Application product must match the company

`validation` · trigger `validate` · applies to Loan Application · confidence high

The application is refused when the product's company differs from the application's company.

**Refused when**

- Refused when the loan product belongs to another company.

**Evidence** [loan_application.py L188–191](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L188-L191) `LoanApplication.validate_loan_product`

---

<a id="l-loan-232"></a>

### L-LOAN-232 · Application employee must match the company

`validation` · trigger `validate` · applies to Loan Application · confidence high

For an Employee applicant the employee's company must equal the application's company.

**Refused when**

- Refused when the employee belongs to another company.

**Evidence** [loan_application.py L193–201](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L193-L201) `LoanApplication.validate_employee`

---

<a id="l-loan-233"></a>

### L-LOAN-233 · Application loan amount limits

`validation` · trigger `validate` · applies to Loan Application · confidence high

The loan amount is mandatory, must not exceed a non-zero `maximum_loan_amount` of the loan product, and must not exceed the application's own non-zero maximum from proposed securities.

**Refused when**

- Refused when the loan amount is empty.
- Refused when it exceeds the product maximum.
- Refused when it exceeds the maximum allowed by the proposed securities.

**Evidence** [loan_application.py L203–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L203-L220) `LoanApplication.validate_loan_amount`

---

<a id="l-loan-234"></a>

### L-LOAN-234 · Sanctioned amount ceiling on an application

`validation` · trigger `validate` · applies to Loan Application · confidence high

If the applicant has a non-zero sanctioned limit in the company, the requested amount plus existing exposure (as computed for loans) must not exceed the limit plus the product's `sanctioned_amount_tolerance_percentage`; equality passes.

**Refused when**

- Refused when the sanctioned amount limit is crossed.

**Formula**

loan_amount + total_loan_amount &lt;= limit * (1 + tolerance / 100)

**Evidence** [loan_application.py L222–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L222-L241) `LoanApplication.check_sanctioned_amount_limit`

---

<a id="l-loan-235"></a>

### L-LOAN-235 · Valuing proposed pledges

`calculation` · trigger `validate` · applies to Loan Application · confidence high

Every `proposed_pledges` row needs a quantity. A row without `loan_security_price` takes the price valid at the current time, and is refused if none exists. Amount is quantity times price, and the post-haircut amount is amount less `haircut` percent, truncated to a whole number.

**Refused when**

- Refused when a pledge row has no quantity.
- Refused when no valid security price is found.

**Formula**

amount = qty * price; post_haircut = int(amount - amount * haircut / 100)

**Evidence** [loan_application.py L243–264](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L243-L264) `LoanApplication.set_pledge_amount`; [loan_security_price.py L88–102](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L88-L102) `get_loan_security_price`

---

<a id="l-loan-236"></a>

### L-LOAN-236 · Instalment amount for a number of periods

`calculation` · trigger `validate` · applies to Loan Application · confidence high

For a term loan repaid over a number of periods, the instalment is computed from amount, rate, the converted instalment count, the frequency (Monthly when empty) and the product's `emi_rounding_method` (Round to Nearest when unset).

**Settings**

- Loan Product `emi_rounding_method`.

**Evidence** [loan_application.py L266–280](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L266-L280) `LoanApplication.get_repayment_details`

---

<a id="l-loan-237"></a>

### L-LOAN-237 · Annuity formula for the instalment

`calculation` · trigger `called-by: get_repayment_details` · applies to Loan Application · confidence high

With a non-zero rate the periodic rate is the annual rate divided by (periods per year times 100) and the instalment is P*r*(1+r)^n/((1+r)^n-1), otherwise P divided by n; both rounded by the chosen method. Periods per year are Monthly 12, Bi-Weekly 26, Weekly 52, Daily 365, Quarterly 4, One Time 1; One Time forces n to 1.

**Formula**

r = rate / (freq * 100); emi = round(P r (1+r)^n / ((1+r)^n - 1))

**Evidence** [utils.py L33–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L33-L48) `get_monthly_repayment_amount`; [utils.py L95–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L95-L103) `get_frequency`; [loan_application.py L273–279](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L273-L279) `LoanApplication.get_repayment_details`

---

<a id="l-loan-238"></a>

### L-LOAN-238 · Periods implied by a fixed instalment

`calculation` · trigger `validate` · applies to Loan Application · confidence high

For a fixed amount per period the monthly rate is the annual rate divided by (12 times 100). With a non-zero rate the amount must be greater than the loan amount times that rate, and periods are the ceiling of (ln A - ln(A - I)) / ln(1 + r); the refusal quotes the minimum to 2 decimals. With a zero rate periods are loan amount divided by instalment, not rounded. The payable amount is then computed.

**Refused when**

- Refused when the instalment does not exceed one month of interest.

**Formula**

I = loan_amount * r; n = ceil((ln A - ln(A - I)) / ln(1 + r))

**Evidence** [loan_application.py L281–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L281-L294) `LoanApplication.get_repayment_details`

---

<a id="l-loan-239"></a>

### L-LOAN-239 · Total payable for non-term applications

`calculation` · trigger `validate` · applies to Loan Application · confidence high

An application that is not a term loan has `total_payable_amount` equal to the loan amount; no interest is computed.

**Evidence** [loan_application.py L266–267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L266-L267) `LoanApplication.get_repayment_details`; [loan_application.py L295–296](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L295-L296) `LoanApplication.get_repayment_details`

---

<a id="l-loan-240"></a>

### L-LOAN-240 · Total interest of a term application

`calculation` · trigger `called-by: get_repayment_details` · applies to Loan Application · confidence high

The balance starts at the loan amount; each period interest (balance times the periodic rate) is rounded to currency precision (2 when unset), the balance becomes balance plus interest less the instalment (rounded), and interest accumulates until the balance is 0 or less. A period that does not reduce the balance is refused. Total payable is loan amount plus total interest.

**Formula**

each period: interest = round(balance * periodic rate); next balance = round(balance + interest - instalment)

**Evidence** [loan_application.py L298–313](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L298-L313) `LoanApplication.calculate_payable_amount`

---
