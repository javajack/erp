---
title: "L-LOAN: rules 001 to 120"
description: "Rule catalogue for Loans, products, applications, disbursement and partners, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Loans, products, applications, disbursement and partners](/kb/lending/l-loan/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-loan-001"></a>

### L-LOAN-001 · Lending Settings is a single renamable record

`permission` · trigger `validate` · applies to Lending Settings · confidence high

Lending Settings is a single settings record in module Loan Management that may be renamed (`allow_rename`). Only the System Manager role is listed, with create, delete, email, print, read, share and write.

**Evidence** [lending_settings.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L3-L3) `<module>`; [lending_settings.json L247–247](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L247-L247) `<module>`; [lending_settings.json L251–251](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L251-L251) `<module>`; [lending_settings.json L255–264](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L255-L264) `<module>`; [lending_settings.py L17–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L17-L18) `LendingSettings`

---

<a id="l-loan-002"></a>

### L-LOAN-002 · Loan origination and borrower portal switches

`data-model` · trigger `validate` · applies to Lending Settings · confidence high

`auto_create_customer` (default 0) turns on a duplicate check and automatic customer creation when a lead becomes an application. `enable_borrower_portal` (default 0) turns on the borrower portal. `enable_public_apply` (default 0), shown only when the portal is on, lets visitors apply publicly; when off only staff can raise a lead. `portal_brand_name`, `portal_support_email` (email), and public logo attachments `portal_logo` and `portal_logo_dark` brand the portal.

**Settings**

- Lending Settings.auto_create_customer
- Lending Settings.enable_borrower_portal
- Lending Settings.enable_public_apply

**Evidence** [lending_settings.json L47–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L47-L53) `<module>`; [lending_settings.json L63–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L63-L90) `<module>`; [lending_settings.json L95–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L95-L108) `<module>`; [lending_settings.py L17–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L17-L18) `LendingSettings`

---

<a id="l-loan-003"></a>

### L-LOAN-003 · Portal theme, appearance and footer fields

`data-model` · trigger `validate` · applies to Lending Settings · confidence high

`portal_theme` is a hidden choice among blank, Ocean, Navy &amp; Teal, Forest, Teal &amp; Orange, Royal, Plum, Indigo, Graphite and Custom. `portal_appearance` is System (default), Light or Dark and applies until a borrower chooses. `portal_primary_color` and `portal_secondary_color` show only when the theme is blank or Custom. `portal_copyright` is the footer line and `portal_footer_links` a table of Top Bar Item rows.

**Evidence** [lending_settings.json L121–149](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L121-L149) `<module>`; [lending_settings.json L156–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L156-L168) `<module>`; [lending_settings.py L17–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L17-L18) `LendingSettings`

---

<a id="l-loan-004"></a>

### L-LOAN-004 · Portal secured loans and approval mode

`data-model` · trigger `validate` · applies to Lending Settings · confidence high

`portal_secured_loans` is a table of Portal Secured Loan rows, one per collateral that borrowers can apply against online; collateral without a row shows as coming soon. `portal_loan_approval` is Automatic (default: the loan opens as soon as the borrower signs the sanction letter) or Staff Review (the application waits for staff approval).

**Settings**

- Lending Settings.portal_loan_approval

**Evidence** [lending_settings.json L169–190](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L169-L190) `<module>`; [lending_settings.py L17–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L17-L18) `LendingSettings`

---

<a id="l-loan-005"></a>

### L-LOAN-005 · Margin call, sale charge and mutual fund settings

`data-model` · trigger `validate` · applies to Lending Settings · confidence high

`enable_margin_call` (default 0) runs daily margin call notices for new security shortfalls. `margin_cure_days` (default 7, not negative, shown only when margin calls are on) is the working days to cure from the notice. `sale_charge` is an Item for the security sale fee. `mutual_fund_registry_adapter` and `mutual_fund_nav_adapter` choose integrations; empty means the steps or prices are handled by hand.

**Settings**

- Lending Settings.enable_margin_call
- Lending Settings.margin_cure_days

**Evidence** [lending_settings.json L196–211](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L196-L211) `<module>`; [lending_settings.json L216–222](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L216-L222) `<module>`; [lending_settings.json L228–233](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L228-L233) `<module>`; [lending_settings.json L238–243](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.json#L238-L243) `<module>`; [lending_settings.py L17–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L17-L18) `LendingSettings`

---

<a id="l-loan-006"></a>

### L-LOAN-006 · Constants for public portal pages

`naming` · trigger `module` · applies to Lending Settings · confidence high

The public application route `APPLY_ROUTE` is /apply, and the pages published only when public application is on, `PUBLIC_APPLY_ROUTES`, are that route and /register.

**Evidence** [lending_settings.py L12–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.py#L12-L14) `<module>`

---

<a id="l-loan-007"></a>

### L-LOAN-007 · Margin call constants

`automation` · trigger `module` · applies to Loan Security Shortfall · confidence high

Margin call processing handles shortfalls whose status is Pending, Notified, Escalated or Sale Triggered (`PROCESSED_STATUSES`), and the reminder constant `REMINDER_DAYS` is 2.

**Evidence** [margin_call.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L12-L13) `<module>`

---

<a id="l-loan-008"></a>

### L-LOAN-008 · Interest accounts shared with regular interest

`data-model` · trigger `module` · applies to Loan Product · confidence high

`REGULAR_INTEREST_ACCOUNTS` maps each additional interest account to its regular counterpart: income to `interest_income_account`, accrued to `interest_accrued_account`, receivable to `interest_receivable_account`, suspense to `suspense_interest_income` and waiver to `interest_waiver_account`. It applies when the product uses the same accounts as regular interest.

**Evidence** [loan_product.py L217–224](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L217-L224) `<module>`

---

<a id="l-loan-009"></a>

### L-LOAN-009 · Loan document identity

`data-model` · trigger `validate` · applies to Loan · confidence high

A Loan is submittable, named ACC-LOAN-.YYYY.-.##### by expression, searchable by `posting_date`, sorted by creation descending, importable and change tracked (`track_changes`).

**Evidence** [loan.json L3–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L3-L4) `<module>`; [loan.json L775–775](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L775-L775) `<module>`; [loan.json L813–817](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L813-L817) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-010"></a>

### L-LOAN-010 · Loan parties and origin

`data-model` · trigger `validate` · applies to Loan · confidence high

`applicant_type` (Customer or Employee) and `applicant` (a link to that type) are mandatory; `applicant_name` is read-only. `loan_application` is a read-only, not copied link. `loan_product` and `company` are mandatory, the company remembered from the last choice, and `posting_date` is mandatory, defaults to Today and is not copied.

**Evidence** [loan.json L107–147](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L107-L147) `<module>`; [loan.json L152–169](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L152-L169) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-011"></a>

### L-LOAN-011 · Loan status values

`data-model` · trigger `validate` · applies to Loan · confidence high

`status` is a read-only, not copied choice of Draft, Sanctioned, Partially Disbursed, Disbursed, Active, Loan Closure Requested, Closed, Written Off or Settled (blank allowed). The definition marks it mandatory when `is_imported` is set.

**Evidence** [loan.json L170–180](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L170-L180) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-012"></a>

### L-LOAN-012 · Loan amount, rate and repayment inputs

`data-model` · trigger `validate` · applies to Loan · confidence high

`loan_amount` (non-negative, hidden for Line of Credit) and mandatory `rate_of_interest`, fetched from the product only when empty. `disbursement_date` shows when status is Disbursed. `repayment_start_date`, `repayment_method` (Repay Fixed Amount per Period or Repay Over Number of Periods), `repayment_periods` and `monthly_repayment_amount` show for term loans that are not Line of Credit; the monthly amount is fetched from the application when empty.

**Evidence** [loan.json L186–214](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L186-L214) `<module>`; [loan.json L219–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L219-L241) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-013"></a>

### L-LOAN-013 · Loan accounts fetched from the product

`defaulting` · trigger `validate` · applies to Loan · confidence high

`payment_account`, `loan_account`, `interest_income_account`, `penalty_income_account` and `disbursement_account` are read-only account links copied from the Loan Product, and `cost_center` is an editable link.

**Evidence** [loan.json L248–255](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L248-L255) `<module>`; [loan.json L260–275](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L260-L275) `<module>`; [loan.json L336–343](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L336-L343) `<module>`; [loan.json L383–390](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L383-L390) `<module>`; [loan.json L397–402](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L397-L402) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-014"></a>

### L-LOAN-014 · Loan running totals

`data-model` · trigger `validate` · applies to Loan · confidence high

Read-only, mostly not copied totals in company currency: `total_payment` and `total_interest_payable` (default 0), `total_amount_paid` (updatable after submit), `total_principal_paid`, `disbursed_amount`, `written_off_amount`, `refund_amount`, `credit_adjustment_amount`, `debit_adjustment_amount` and `excess_amount_paid`.

**Evidence** [loan.json L281–289](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L281-L289) `<module>`; [loan.json L294–312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L294-L312) `<module>`; [loan.json L344–359](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L344-L359) `<module>`; [loan.json L369–376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L369-L376) `<module>`; [loan.json L403–426](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L403-L426) `<module>`; [loan.json L668–675](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L668-L675) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-015"></a>

### L-LOAN-015 · Loan security and term flags

`data-model` · trigger `validate` · applies to Loan · confidence high

`is_secured_loan` (default 0) controls the read-only `maximum_loan_amount`. `is_term_loan` is read-only from the product. `amended_from` links the amended loan, and `closure_date` and `cancellation_date` and `settlement_date` are read-only dates.

**Evidence** [loan.json L313–335](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L313-L335) `<module>`; [loan.json L360–368](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L360-L368) `<module>`; [loan.json L377–382](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L377-L382) `<module>`; [loan.json L635–640](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L635-L640) `<module>`; [loan.json L683–688](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L683-L688) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-016"></a>

### L-LOAN-016 · Loan delinquency and restructure fields

`data-model` · trigger `validate` · applies to Loan · confidence high

`is_npa` is read-only, shown once submitted, and marks a non performing asset. `manual_npa` can be set after submit and `unmark_npa` too. `days_past_due`, `loan_restructure_count`, `watch_period_end_date`, `tenure_post_restructure`, `classification_code` and its fetched `classification_name` are read-only and not copied.

**Evidence** [loan.json L427–436](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L427-L436) `<module>`; [loan.json L455–478](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L455-L478) `<module>`; [loan.json L483–512](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L483-L512) `<module>`; [loan.json L655–661](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L655-L661) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-017"></a>

### L-LOAN-017 · Loan schedule options

`data-model` · trigger `validate` · applies to Loan · confidence high

Hidden `repayment_schedule_type` and `no_interest_till_month_end` are copied from the product. `repayment_frequency` (Monthly, Daily, Weekly, Bi-Weekly, Quarterly, One Time) shows for non Line of Credit term loans, as does `moratorium_type` (EMI or Principal). `moratorium_tenure` shows when a moratorium type is set, and `treatment_of_interest` (Capitalize or Add to first repayment) is shown and mandatory when the tenure is set and the type is EMI.

**Evidence** [loan.json L437–454](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L437-L454) `<module>`; [loan.json L518–524](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L518-L524) `<module>`; [loan.json L538–551](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L538-L551) `<module>`; [loan.json L611–617](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L611-L617) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-018"></a>

### L-LOAN-018 · Line of Credit limit fields

`data-model` · trigger `validate` · applies to Loan · confidence high

For Line of Credit loans `limit_applicable_start`, `limit_applicable_end` and `maximum_limit_amount` are mandatory, editable after submit and not copied. `available_limit_amount` (editable after submit) and `utilized_limit_amount` are read-only. `loan_category` is fetched from the product.

**Evidence** [loan.json L558–565](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L558-L565) `<module>`; [loan.json L570–610](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L570-L610) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-019"></a>

### L-LOAN-019 · Loan freeze, partner and charges fields

`data-model` · trigger `validate` · applies to Loan · confidence high

`freeze_account` can be set after submit and makes `freeze_date` shown and mandatory. `loan_partner` links a partner; `fldg_triggered` and `fldg_trigger_date` track the first loss guarantee. `penalty_charges_rate` is fetched from the product `penalty_interest_rate` when empty. `loan_charges` (Loan Disbursement Charge rows) shows only for Customer applicants.

**Evidence** [loan.json L525–531](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L525-L531) `<module>`; [loan.json L618–634](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L618-L634) `<module>`; [loan.json L641–654](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L641-L654) `<module>`; [loan.json L662–667](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L662-L667) `<module>`; [loan.json L676–682](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L676-L682) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-020"></a>

### L-LOAN-020 · Imported loan and other options

`data-model` · trigger `validate` · applies to Loan · confidence high

`is_imported` is a read-only flag; `migration_date` shows when set, and `loan_import_details` (Loan Import Details rows) is mandatory for imported loans that are not Closed. `auto_create_disbursement_on_loan_booking` defaults to 0. `installment_skip_approver` (a User, editable after submit) approves skip requests; when empty any Loan Manager can.

**Evidence** [loan.json L723–729](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L723-L729) `<module>`; [loan.json L739–745](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L739-L745) `<module>`; [loan.json L752–772](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L752-L772) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-021"></a>

### L-LOAN-021 · Loan permissions

`permission` · trigger `validate` · applies to Loan · confidence high

Loan Manager can create, read, write, delete, submit, cancel, amend, export, print, email, report and share loans. Loan Reporter can read, export, print, email and report. The Employee role can only read.

**Evidence** [loan.json L784–810](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.json#L784-L810) `<module>`; [loan.py L56–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L56-L57) `Loan`

---

<a id="l-loan-022"></a>

### L-LOAN-022 · Loan Application identity

`data-model` · trigger `validate` · applies to Loan Application · confidence high

A Loan Application is submittable, named ACC-LOAP-.YYYY.-.##### by expression, titled by `applicant`, shown in the applicant's timeline, searched by applicant type, applicant, loan product and amount, sorted by modification and change tracked.

**Evidence** [loan_application.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L3-L3) `<module>`; [loan_application.json L454–454](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L454-L454) `<module>`; [loan_application.json L554–555](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L554-L555) `<module>`; [loan_application.json L558–560](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L558-L560) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-023"></a>

### L-LOAN-023 · Applicant and request fields

`data-model` · trigger `validate` · applies to Loan Application · confidence high

`applicant_type` (Employee or Customer, default Customer) is mandatory. `applicant` shows for Employee type or when set, and is read-only for Customer type. `posting_date` (default Today) and `company` are mandatory; `loan_lead` is a read-only link. `loan_product` is mandatory, `loan_amount` is the requested amount and `loan_purpose` a link.

**Evidence** [loan_application.json L68–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L68-L85) `<module>`; [loan_application.json L90–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L90-L105) `<module>`; [loan_application.json L115–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L115-L122) `<module>`; [loan_application.json L128–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L128-L143) `<module>`; [loan_application.json L396–401](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L396-L401) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-024"></a>

### L-LOAN-024 · Application status and results of the decision

`data-model` · trigger `validate` · applies to Loan Application · confidence high

`status` is Open, Approved or Rejected, has a permission level above the rest, can change after submit and is not copied. `recommended_amount`, `recommended_roi`, `recommended_tenure` and `decision` (a Loan Decision) are read-only, not copied, and the first three show only when filled.

**Evidence** [loan_application.json L106–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L106-L114) `<module>`; [loan_application.json L170–194](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L170-L194) `<module>`; [loan_application.json L228–235](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L228-L235) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-025"></a>

### L-LOAN-025 · Application repayment fields

`data-model` · trigger `validate` · applies to Loan Application · confidence high

For term loans, `repayment_method` is Repay Fixed Amount per Period or Repay Over Number of Periods (default the latter); `repayment_frequency` (Monthly default, Weekly, Bi-Weekly, Quarterly) shows only for the number-of-periods method; `repayment_amount` and `repayment_periods` show once a method is chosen. `rate_of_interest` is fetched from the product when empty. `total_payable_interest` and `total_payable_amount` are read-only.

**Evidence** [loan_application.json L148–169](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L148-L169) `<module>`; [loan_application.json L195–202](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L195-L202) `<module>`; [loan_application.json L207–227](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L207-L227) `<module>`; [loan_application.json L236–242](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L236-L242) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-026"></a>

### L-LOAN-026 · Application security fields

`data-model` · trigger `validate` · applies to Loan Application · confidence high

`is_secured_loan` (default 0) shows the `proposed_pledges` table of Proposed Pledge rows. `maximum_loan_amount` is read-only, `is_term_loan` is read-only from the product, and `amended_from` links the amended application.

**Evidence** [loan_application.json L243–257](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L243-L257) `<module>`; [loan_application.json L264–285](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L264-L285) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-027"></a>

### L-LOAN-027 · Application contact, address and documents

`data-model` · trigger `validate` · applies to Loan Application · confidence high

For Customer applicants `applicant_email_address` and `applicant_phone_number` are shown and mandatory, `applicant_name` is mandatory while there is no applicant, and address fields `address_line_1`, `address_line_2`, `zip_code`, `city`, `state`, `country` are shown. `documents` (Loan Application Document) and `co_applicants` (Loan Co-Applicants) are child tables.

**Evidence** [loan_application.json L300–314](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L300-L314) `<module>`; [loan_application.json L320–337](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L320-L337) `<module>`; [loan_application.json L342–360](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L342-L360) `<module>`; [loan_application.json L366–371](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L366-L371) `<module>`; [loan_application.json L377–389](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L377-L389) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-028"></a>

### L-LOAN-028 · Portal and e-signing fields

`data-model` · trigger `validate` · applies to Loan Application · confidence high

`portal_collateral` (Mutual Funds, Shares, Gold, Vehicle) is read-only and set for portal applications. `bank_account`, `sanction_letter`, `esign_reference` and `signed_on` are read-only and may be written after submit; the account is where the loan is paid.

**Evidence** [loan_application.json L409–425](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L409-L425) `<module>`; [loan_application.json L430–451](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L430-L451) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-029"></a>

### L-LOAN-029 · Loan Application permissions

`permission` · trigger `validate` · applies to Loan Application · confidence high

Loan Manager and Employee can create, read, write, delete, submit, amend, export, print, email, report and share; only Loan Manager can cancel. Loan Reporter can read, export, print, email and report. Loan LOS User can create, read, write, delete, submit, cancel and share. Loan Underwriter can read, export, print and report.

**Evidence** [loan_application.json L463–551](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L463-L551) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-030"></a>

### L-LOAN-030 · Permission level for the application status

`permission` · trigger `validate` · applies to Loan Application · confidence high

At permission level 1 (the `status` field), Loan Manager can read, write, delete, export, print, email, report and share; Loan Reporter can read, export, print, email and report; the Employee role can read, export, print, email, report and share but not write.

**Evidence** [loan_application.json L106–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L106-L114) `<module>`; [loan_application.json L463–551](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.json#L463-L551) `<module>`; [loan_application.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L29-L30) `LoanApplication`

---

<a id="l-loan-031"></a>

### L-LOAN-031 · Loan Disbursement identity

`data-model` · trigger `validate` · applies to Loan Disbursement · confidence high

A Loan Disbursement is submittable, named LM-DIS-.##### by expression, sorted by modification and change tracked.

**Evidence** [loan_disbursement.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L3-L3) `<module>`; [loan_disbursement.json L405–405](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L405-L405) `<module>`; [loan_disbursement.json L454–454](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L454-L454) `<module>`; [loan_disbursement.json L457–457](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L457-L457) `<module>`; [loan_disbursement.py L48–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L48-L49) `LoanDisbursement`

---

<a id="l-loan-032"></a>

### L-LOAN-032 · Disbursement core fields

`data-model` · trigger `validate` · applies to Loan Disbursement · confidence high

`against_loan` (a Loan), `disbursement_date` and non-negative `disbursed_amount` are mandatory. `company`, `applicant` and `applicant_type` are mandatory, read-only and fetched from the loan. `posting_date` is hidden and read-only. `status` is Draft (default), Submitted, Cancelled or Closed and read-only.

**Evidence** [loan_disbursement.json L61–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L61-L85) `<module>`; [loan_disbursement.json L95–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L95-L114) `<module>`; [loan_disbursement.json L127–134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L127-L134) `<module>`; [loan_disbursement.json L144–153](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L144-L153) `<module>`; [loan_disbursement.json L358–367](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L358-L367) `<module>`; [loan_disbursement.py L48–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L48-L49) `LoanDisbursement`

---

<a id="l-loan-033"></a>

### L-LOAN-033 · Disbursement accounts and references

`data-model` · trigger `validate` · applies to Loan Disbursement · confidence high

`disbursement_account` is fetched from the loan when empty and `loan_account` is read-only from it. `refund_account` may change after submit. `bank_account`, `mode_of_payment`, `cost_center`, `reference_date`, `reference_number` are entries, and `clearance_date` is read-only and not copied. `amended_from` links the amended record.

**Evidence** [loan_disbursement.json L86–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L86-L94) `<module>`; [loan_disbursement.json L121–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L121-L126) `<module>`; [loan_disbursement.json L154–159](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L154-L159) `<module>`; [loan_disbursement.json L170–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L170-L174) `<module>`; [loan_disbursement.json L179–190](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L179-L190) `<module>`; [loan_disbursement.json L196–203](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L196-L203) `<module>`; [loan_disbursement.json L208–215](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L208-L215) `<module>`; [loan_disbursement.json L327–333](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L327-L333) `<module>`; [loan_disbursement.json L379–384](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L379-L384) `<module>`; [loan_disbursement.py L48–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L48-L49) `LoanDisbursement`

---

<a id="l-loan-034"></a>

### L-LOAN-034 · Disbursement terms taken from the loan

`defaulting` · trigger `validate` · applies to Loan Disbursement · confidence high

Fetched from the loan: `is_term_loan`, `monthly_repayment_amount` (read-only), hidden read-only `loan_product` and `repayment_schedule_type`, `repayment_frequency`, `repayment_method` (when empty), read-only `sanctioned_loan_amount` (the loan amount) and `current_disbursed_amount`, and `loan_partner`. `withhold_security_deposit` defaults to 0.

**Evidence** [loan_disbursement.json L216–245](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L216-L245) `<module>`; [loan_disbursement.json L259–274](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L259-L274) `<module>`; [loan_disbursement.json L287–311](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L287-L311) `<module>`; [loan_disbursement.json L320–326](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L320-L326) `<module>`; [loan_disbursement.py L48–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L48-L49) `LoanDisbursement`

---

<a id="l-loan-035"></a>

### L-LOAN-035 · Disbursement schedule, charges and interest fields

`data-model` · trigger `validate` · applies to Loan Disbursement · confidence high

`repayment_start_date` is editable. `tenure` shows for Line of Credit term loans not repaid One Time, and is mandatory for any Line of Credit. `repayment_method` hides for One Time. `loan_disbursement_charges` show only for Customer applicants. `broken_period_interest` is read-only, with `broken_period_interest_days`, `bpi_difference_date` and `bpi_amount_difference` (both editable after submit).

**Evidence** [loan_disbursement.json L252–258](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L252-L258) `<module>`; [loan_disbursement.json L275–295](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L275-L295) `<module>`; [loan_disbursement.json L312–319](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L312-L319) `<module>`; [loan_disbursement.json L339–351](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L339-L351) `<module>`; [loan_disbursement.json L374–378](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L374-L378) `<module>`; [loan_disbursement.py L48–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L48-L49) `LoanDisbursement`

---

<a id="l-loan-036"></a>

### L-LOAN-036 · Disbursement imported and tracking fields

`data-model` · trigger `validate` · applies to Loan Disbursement · confidence high

`days_past_due`, `principal_amount_paid`, `total_emi_charges`, a read-only `tranche_number` and a read-only `is_imported` flag (default 0) record progress and origin.

**Evidence** [loan_disbursement.json L334–338](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L334-L338) `<module>`; [loan_disbursement.json L352–357](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L352-L357) `<module>`; [loan_disbursement.json L385–402](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L385-L402) `<module>`; [loan_disbursement.py L48–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L48-L49) `LoanDisbursement`

---

<a id="l-loan-037"></a>

### L-LOAN-037 · Loan Disbursement permissions

`permission` · trigger `validate` · applies to Loan Disbursement · confidence high

System Manager and Loan Manager have full rights including submit, cancel and amend. Loan Reporter can read, export, print, email and report.

**Evidence** [loan_disbursement.json L414–451](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.json#L414-L451) `<module>`; [loan_disbursement.py L48–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L48-L49) `LoanDisbursement`

---

<a id="l-loan-038"></a>

### L-LOAN-038 · Loan Category master

`data-model` · trigger `validate` · applies to Loan Category · confidence high

A Loan Category has a mandatory unique `loan_category_name` and a mandatory unique `loan_category_code`, which names the record; it may be renamed, and `disabled` defaults to 0.

**Evidence** [loan_category.json L3–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_category/loan_category.json#L3-L4) `<module>`; [loan_category.json L14–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_category/loan_category.json#L14-L35) `<module>`; [loan_category.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_category/loan_category.py#L8-L9) `LoanCategory`

---

<a id="l-loan-039"></a>

### L-LOAN-039 · Loan Category permissions

`permission` · trigger `validate` · applies to Loan Category · confidence high

System Manager and Loan Manager can create, read, write, delete, export, print, email, report and share. Loan Reporter can read, export, print, email and report.

**Evidence** [loan_category.json L46–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_category/loan_category.json#L46-L77) `<module>`; [loan_category.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_category/loan_category.py#L8-L9) `LoanCategory`

---

<a id="l-loan-040"></a>

### L-LOAN-040 · Charge rows of a loan product

`data-model` · trigger `validate` · applies to Loan Charges · confidence high

Loan Charges is a child table. A row has `charge_type` (an Item), `charge_based_on` (Percentage or Fixed Amount), `amount`, `percentage` and accounts `income_account`, `receivable_account`, `waiver_account`, `write_off_account` and `suspense_account`; none is mandatory in the definition.

**Evidence** [loan_charges.json L95–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charges/loan_charges.json#L95-L95) `<module>`; [loan_charges.json L23–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charges/loan_charges.json#L23-L55) `<module>`; [loan_charges.json L69–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charges/loan_charges.json#L69-L92) `<module>`; [loan_charges.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charges/loan_charges.py#L8-L9) `LoanCharges`

---

<a id="l-loan-041"></a>

### L-LOAN-041 · Charge rows on a disbursement or loan

`data-model` · trigger `validate` · applies to Loan Disbursement Charge · confidence high

Loan Disbursement Charge is a child table with `charge` (an Item), `amount`, `account` and `treatment_of_charge` (Billed Separately or Add to first repayment).

**Evidence** [loan_disbursement_charge.json L43–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement_charge/loan_disbursement_charge.json#L43-L43) `<module>`; [loan_disbursement_charge.json L15–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement_charge/loan_disbursement_charge.json#L15-L40) `<module>`; [loan_disbursement_charge.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement_charge/loan_disbursement_charge.py#L8-L9) `LoanDisbursementCharge`

---

<a id="l-loan-042"></a>

### L-LOAN-042 · Loan Product identity

`data-model` · trigger `validate` · applies to Loan Product · confidence high

A Loan Product is named by its `product_code`, may be renamed and imported, is change tracked, and has mandatory unique `product_code` and `product_name`, a mandatory `company` and `amended_from`.

**Evidence** [loan_product.json L3–5](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L3-L5) `<module>`; [loan_product.json L650–650](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L650-L650) `<module>`; [loan_product.json L192–207](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L192-L207) `<module>`; [loan_product.json L333–347](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L333-L347) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-043"></a>

### L-LOAN-043 · Product basic terms

`data-model` · trigger `validate` · applies to Loan Product · confidence high

`maximum_loan_amount` (non-negative), mandatory `rate_of_interest`, `is_term_loan` (default 0), `loan_category`, and `disabled` (default 0, editable after submit).

**Evidence** [loan_product.json L93–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L93-L105) `<module>`; [loan_product.json L110–116](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L110-L116) `<module>`; [loan_product.json L166–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L166-L171) `<module>`; [loan_product.json L474–479](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L474-L479) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-044"></a>

### L-LOAN-044 · Product portal offer

`data-model` · trigger `validate` · applies to Loan Product · confidence high

`show_on_portal` (default 0) offers the product on the public application form. `portal_applicant_type` (blank, Individual or Business) shows only when offered; blank offers it to people and companies.

**Evidence** [loan_product.json L117–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L117-L131) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-045"></a>

### L-LOAN-045 · Product penalty and grace settings

`data-model` · trigger `validate` · applies to Loan Product · confidence high

`penalty_interest_rate` is charged daily on overdue amounts. `grace_period_in_days` (non-negative) delays penalty after the due date. `cooling_period_days` (non-negative) is the wait before a rejected applicant's lead moves forward, overriding the workflow task; 0 falls back to it.

**Evidence** [loan_product.json L172–191](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L172-L191) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-046"></a>

### L-LOAN-046 · Product schedule type and dates

`data-model` · trigger `validate` · applies to Loan Product · confidence high

For term loans `repayment_schedule_type` is mandatory: Monthly as per repayment start date, Pro-rated calendar months, Monthly as per cycle date, Line of Credit or Flat Interest Rate. Pro-rated months require `repayment_date_on` (Start of the next month or End of the current month). Cycle date requires `cyclic_day_of_the_month` and allows `min_days_bw_disbursement_first_repayment` (default 0, non-negative). Line of Credit allows `no_interest_till_month_end`, which starts accrual from the 1st of the next month.

**Evidence** [loan_product.json L223–248](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L223-L248) `<module>`; [loan_product.json L319–326](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L319-L326) `<module>`; [loan_product.json L348–355](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L348-L355) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-047"></a>

### L-LOAN-047 · Product advance payment, EMI rounding and skip approval

`data-model` · trigger `validate` · applies to Loan Product · confidence high

`advance_payment_handling` is Reduce Tenure (default) or Reduce EMI. `emi_rounding_method` is Round to Nearest (default), Round Up or No Rounding. `installment_skip_needs_approval` defaults to 1 and shows for term loans; unticked, a skip request is approved when saved.

**Settings**

- Loan Product.advance_payment_handling
- Loan Product.emi_rounding_method
- Loan Product.installment_skip_needs_approval

**Evidence** [loan_product.json L249–256](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L249-L256) `<module>`; [loan_product.json L585–600](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L585-L600) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-048"></a>

### L-LOAN-048 · Product broken period interest options

`data-model` · trigger `validate` · applies to Loan Product · confidence high

`bpi_recovery_method` is Upfront Deduction (default), Amortized Over Tenure, Add to First EMI or Add to Last EMI. `bpi_treatment` (On top of first EMI or Adjust within the EMI amount) shows only for Add to First EMI.

**Evidence** [loan_product.json L571–584](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L571-L584) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-049"></a>

### L-LOAN-049 · Product thresholds and limits

`data-model` · trigger `validate` · applies to Loan Product · confidence high

`days_past_due_threshold_for_npa` (non-negative) marks loans NPA above it. `write_off_amount` (non-negative, editable after submit) triggers automatic write off on closure request below it. `excess_amount_acceptance_limit` allows excess at closure. `sanctioned_amount_tolerance_percentage` (default 0, non-negative) allows loans above the sanctioned limit. `validate_normal_repayment` defaults to 0.

**Evidence** [loan_product.json L208–216](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L208-L216) `<module>`; [loan_product.json L257–263](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L257-L263) `<module>`; [loan_product.json L486–499](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L486-L499) `<module>`; [loan_product.json L506–511](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L506-L511) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-050"></a>

### L-LOAN-050 · Product charges, partners and offset orders

`data-model` · trigger `validate` · applies to Loan Product · confidence high

`loan_charges` (Loan Charges rows, editable after submit) lists charges; `loan_partners` lists Loan Product Loan Partner links. Demand allocation order links exist for standard, sub standard, written off and settlement collections: `collection_offset_sequence_for_standard_asset`, `collection_offset_sequence_for_sub_standard_asset`, `collection_offset_sequence_for_written_off_asset` and `collection_offset_sequence_for_settlement_collection`.

**Evidence** [loan_product.json L306–312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L306-L312) `<module>`; [loan_product.json L327–332](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L327-L332) `<module>`; [loan_product.json L512–535](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L512-L535) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-051"></a>

### L-LOAN-051 · Product core ledger accounts

`data-model` · trigger `validate` · applies to Loan Product · confidence high

Account links: `payment_account`, `loan_account`, `interest_income_account`, `penalty_income_account`, `disbursement_account`, `security_deposit_account`, `interest_waiver_account`, `penalty_waiver_account`, `suspense_interest_income`, `suspense_collection_account`, `interest_receivable_account` and `penalty_receivable_account`.

**Evidence** [loan_product.json L138–149](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L138-L149) `<module>`; [loan_product.json L154–165](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L154-L165) `<module>`; [loan_product.json L217–222](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L217-L222) `<module>`; [loan_product.json L264–299](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L264-L299) `<module>`; [loan_product.json L313–318](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L313-L318) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-052"></a>

### L-LOAN-052 · Product accrual, write off and additional interest accounts

`data-model` · trigger `validate` · applies to Loan Product · confidence high

Further accounts: `interest_accrued_account`, `broken_period_interest_recovery_account`, `penalty_accrued_account`, `penalty_suspense_account`, `write_off_account`, `write_off_recovery_account`, `subsidy_adjustment_account` and `customer_refund_account`. `same_as_regular_interest_accounts` (default 0) hides the five additional interest accounts (`additional_interest_income`, `additional_interest_accrued`, `additional_interest_receivable`, `additional_interest_suspense`, `additional_interest_waiver`).

**Evidence** [loan_product.json L362–379](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L362-L379) `<module>`; [loan_product.json L390–403](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L390-L403) `<module>`; [loan_product.json L408–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L408-L428) `<module>`; [loan_product.json L435–440](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L435-L440) `<module>`; [loan_product.json L445–450](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L445-L450) `<module>`; [loan_product.json L457–462](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L457-L462) `<module>`; [loan_product.json L468–473](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L468-L473) `<module>`; [loan_product.json L480–485](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L480-L485) `<module>`; [loan_product.json L500–505](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L500-L505) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-053"></a>

### L-LOAN-053 · Loan Product permissions

`permission` · trigger `validate` · applies to Loan Product · confidence high

System Manager and Loan Manager can create, read, write, delete, import, export, print, email, report and share. Loan Reporter can read, export, print, email and report.

**Evidence** [loan_product.json L611–644](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L611-L644) `<module>`; [loan_product.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L12-L13) `LoanProduct`

---

<a id="l-loan-054"></a>

### L-LOAN-054 · Loan Partner identity

`data-model` · trigger `validate` · applies to Loan Partner · confidence high

A Loan Partner is named by its mandatory unique `partner_code` (renamable, change tracked, marked beta) and has a mandatory unique `partner_name` and mandatory `effective_date`.

**Evidence** [loan_partner.json L3–5](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L3-L5) `<module>`; [loan_partner.json L314–314](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L314-L314) `<module>`; [loan_partner.json L56–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L56-L61) `<module>`; [loan_partner.json L120–127](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L120-L127) `<module>`; [loan_partner.json L189–195](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L189-L195) `<module>`; [loan_partner.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L12-L13) `LoanPartner`

---

<a id="l-loan-055"></a>

### L-LOAN-055 · Partner co-lending terms

`data-model` · trigger `validate` · applies to Loan Partner · confidence high

Mandatory: `repayment_schedule_type` (EMI (PMT) based, Collection at partner's percentage, or POS reduction plus interest at partner ROI), `organization_type` (Centralized or Decentralized), `partner_loan_share_percentage` and `partner_base_interest_rate`. `shareables` holds Loan Partner Shareable rows; `servicer_fee`, `waiving_of_charges_applicable` and `restructure_of_loans_applicable` are flags.

**Evidence** [loan_partner.json L62–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L62-L68) `<module>`; [loan_partner.json L74–80](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L74-L80) `<module>`; [loan_partner.json L114–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L114-L119) `<module>`; [loan_partner.json L128–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L128-L139) `<module>`; [loan_partner.json L179–184](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L179-L184) `<module>`; [loan_partner.json L202–213](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L202-L213) `<module>`; [loan_partner.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L12-L13) `LoanPartner`

---

<a id="l-loan-056"></a>

### L-LOAN-056 · First loss guarantee settings

`data-model` · trigger `validate` · applies to Loan Partner · confidence high

`type_of_fldg_applicable` is blank, Fixed Deposit Only, Corporate Guarantee Only or Both Fixed Deposit and Corporate Guarantee. `fldg_fixed_deposit_percentage` and `fldg_corporate_guarantee_percentage` show for the matching type; their mandatory expressions compare with lowercase 'only' values, so they are mandatory only for the Both option. `fldg_trigger_dpd` and `fldg_limit_calculation_component` (Disbursement, Outstanding Principal, or Outstanding Principal &amp; Interest Accrued) complete the setup.

**Edge cases**

- A single-type guarantee leaves its percentage optional.

**Evidence** [loan_partner.json L145–149](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L145-L149) `<module>`; [loan_partner.json L154–173](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L154-L173) `<module>`; [loan_partner.json L196–201](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L196-L201) `<module>`; [loan_partner.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L12-L13) `LoanPartner`

---

<a id="l-loan-057"></a>

### L-LOAN-057 · Partner accounts and address

`data-model` · trigger `validate` · applies to Loan Partner · confidence high

Account links `receivable_account`, `credit_account`, `payable_account`, `fldg_account` and `partner_interest_share`; `partial_payment_mechanism` is free text and `enable_partner_accounting` a flag. `address_html` and `primary_address` show only for saved records.

**Evidence** [loan_partner.json L95–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L95-L108) `<module>`; [loan_partner.json L223–228](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L223-L228) `<module>`; [loan_partner.json L233–267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L233-L267) `<module>`; [loan_partner.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L12-L13) `LoanPartner`

---

<a id="l-loan-058"></a>

### L-LOAN-058 · Loan Partner permissions

`permission` · trigger `validate` · applies to Loan Partner · confidence high

System Manager and Loan Manager can create, read, write, delete, export, print, email, report and share. Loan Reporter can read, export, print, email and report.

**Evidence** [loan_partner.json L278–309](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.json#L278-L309) `<module>`; [loan_partner.py L12–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.py#L12-L13) `LoanPartner`

---

<a id="l-loan-059"></a>

### L-LOAN-059 · Partner address rows

`data-model` · trigger `validate` · applies to Loan Partner Address · confidence high

Loan Partner Address is a child table with a mandatory `address` link and a `primary` flag (default 0).

**Evidence** [loan_partner_address.json L30–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_address/loan_partner_address.json#L30-L30) `<module>`; [loan_partner_address.json L13–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_address/loan_partner_address.json#L13-L27) `<module>`; [loan_partner_address.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_address/loan_partner_address.py#L8-L9) `LoanPartnerAddress`

---

<a id="l-loan-060"></a>

### L-LOAN-060 · Adhoc charge sharing rows

`data-model` · trigger `validate` · applies to Loan Partner Adhoc Charges Shared · confidence high

Loan Partner Adhoc Charges Shared is a child table: `charge_type` (Item) and `sharing_parameter` (Ratio or Percentage). For Ratio, `partner_ratio` and `own_ratio` are mandatory and `partner_percentage` is read-only; for Percentage, `partner_percentage` is mandatory and the ratios read-only.

**Evidence** [loan_partner_adhoc_charges_shared.json L56–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_adhoc_charges_shared/loan_partner_adhoc_charges_shared.json#L56-L56) `<module>`; [loan_partner_adhoc_charges_shared.json L16–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_adhoc_charges_shared/loan_partner_adhoc_charges_shared.json#L16-L53) `<module>`; [loan_partner_adhoc_charges_shared.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_adhoc_charges_shared/loan_partner_adhoc_charges_shared.py#L8-L9) `LoanPartnerAdhocChargesShared`

---

<a id="l-loan-061"></a>

### L-LOAN-061 · Partner shareable rows

`data-model` · trigger `validate` · applies to Loan Partner Shareable · confidence high

Loan Partner Shareable is a child table with mandatory `shareable_type` (Item) and `sharing_parameter` (Collection Percentage or Loan Amount Percentage), plus `partner_collection_percentage`, `company_collection_percentage`, `partner_loan_amount_percentage` and `minimum_partner_loan_amount_percentage`.

**Evidence** [loan_partner_shareable.json L59–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_shareable/loan_partner_shareable.json#L59-L59) `<module>`; [loan_partner_shareable.json L17–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_shareable/loan_partner_shareable.json#L17-L56) `<module>`; [loan_partner_shareable.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner_shareable/loan_partner_shareable.py#L8-L9) `LoanPartnerShareable`

---

<a id="l-loan-062"></a>

### L-LOAN-062 · Partners offered on a product

`data-model` · trigger `validate` · applies to Loan Product Loan Partner · confidence high

Loan Product Loan Partner is a child table with one mandatory `loan_partner` link.

**Evidence** [loan_product_loan_partner.json L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product_loan_partner/loan_product_loan_partner.json#L22-L22) `<module>`; [loan_product_loan_partner.json L12–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product_loan_partner/loan_product_loan_partner.json#L12-L19) `<module>`; [loan_product_loan_partner.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product_loan_partner/loan_product_loan_partner.py#L8-L9) `LoanProductLoanPartner`

---

<a id="l-loan-063"></a>

### L-LOAN-063 · Loan Refund document

`data-model` · trigger `validate` · applies to Loan Refund · confidence high

A Loan Refund is submittable, named LM-RF-.#####, change tracked. `loan` is mandatory; `applicant_type`, `applicant`, `company` (mandatory) and `loan_product` are read-only from the loan. `posting_date` (default Today), `value_date`, `refund_account` and `refund_amount` are mandatory.

**Evidence** [loan_refund.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L3-L3) `<module>`; [loan_refund.json L154–154](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L154-L154) `<module>`; [loan_refund.json L206–206](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L206-L206) `<module>`; [loan_refund.json L29–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L29-L53) `<module>`; [loan_refund.json L58–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L58-L75) `<module>`; [loan_refund.json L93–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L93-L100) `<module>`; [loan_refund.json L105–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L105-L111) `<module>`; [loan_refund.json L138–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L138-L151) `<module>`; [loan_refund.py L16–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L16-L17) `LoanRefund`

---

<a id="l-loan-064"></a>

### L-LOAN-064 · Refund classification fields

`data-model` · trigger `validate` · applies to Loan Refund · confidence high

`is_excess_amount_refund` and `is_security_amount_refund` default to 0; `reference_number`, `cost_center` and `amended_from` are optional.

**Evidence** [loan_refund.json L82–87](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L82-L87) `<module>`; [loan_refund.json L112–137](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L112-L137) `<module>`; [loan_refund.py L16–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L16-L17) `LoanRefund`

---

<a id="l-loan-065"></a>

### L-LOAN-065 · Loan Refund permissions

`permission` · trigger `validate` · applies to Loan Refund · confidence high

System Manager and Loan Manager have full rights including submit, cancel and amend. Loan Reporter can read, export, print, email and report.

**Evidence** [loan_refund.json L163–200](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.json#L163-L200) `<module>`; [loan_refund.py L16–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.py#L16-L17) `LoanRefund`

---

<a id="l-loan-066"></a>

### L-LOAN-066 · Loan Transfer document

`data-model` · trigger `validate` · applies to Loan Transfer · confidence high

A Loan Transfer is submittable and renamable. `loans` holds Loan Transfer Detail rows, `applicant` (a Customer) is optional, `company`, `transfer_date` (default Today), `from_branch` and `to_branch` (Branch) are mandatory and `amended_from` links the amended record.

**Evidence** [loan_transfer.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.json#L3-L3) `<module>`; [loan_transfer.json L93–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.json#L93-L93) `<module>`; [loan_transfer.json L30–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.json#L30-L35) `<module>`; [loan_transfer.json L40–71](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.json#L40-L71) `<module>`; [loan_transfer.json L77–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.json#L77-L90) `<module>`; [loan_transfer.py L13–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L13-L14) `LoanTransfer`

---

<a id="l-loan-067"></a>

### L-LOAN-067 · Loan Transfer permissions

`permission` · trigger `validate` · applies to Loan Transfer · confidence high

System Manager and Loan Manager can create, read, write, delete, submit, cancel, export, print, email, report and share (no amend). Loan Reporter can read, export, print, email and report.

**Evidence** [loan_transfer.json L101–136](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.json#L101-L136) `<module>`; [loan_transfer.py L13–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.py#L13-L14) `LoanTransfer`

---

<a id="l-loan-068"></a>

### L-LOAN-068 · Loans listed in a transfer

`data-model` · trigger `validate` · applies to Loan Transfer Detail · confidence high

Loan Transfer Detail is a child table whose rows each hold a `loan` link to a Loan. The definition marks no field mandatory and lists no permissions of its own.

**Evidence** [loan_transfer_detail.json L21–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer_detail/loan_transfer_detail.json#L21-L21) `<module>`; [loan_transfer_detail.json L12–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer_detail/loan_transfer_detail.json#L12-L18) `<module>`; [loan_transfer_detail.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer_detail/loan_transfer_detail.py#L8-L9) `LoanTransferDetail`

---

<a id="l-loan-069"></a>

### L-LOAN-069 · Settings refresh and published state

`defaulting` · trigger `client` · applies to Lending Settings · confidence high

When the settings form loads or is saved, the client remembers whether the portal (`enable_borrower_portal`) and public apply (both switches on) are published, then loads mutual fund adapter choices and theme swatches, syncs the preview button and reloads an open preview.

**Evidence** [lending_settings.js L35–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L35-L47) `<module>`

---

<a id="l-loan-070"></a>

### L-LOAN-070 · Theme swatches and custom colours

`defaulting` · trigger `client` · applies to Lending Settings · confidence high

When the portal is enabled the client asks the server for swatches using the two colours and draws one card per theme, marking the current `portal_theme` or Custom when blank; clicking a card sets `portal_theme`. Colour changes reload swatches and preview after 300 milliseconds.

**Evidence** [lending_settings.js L49–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L49-L81) `<module>`; [lending_settings.js L83–109](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L83-L109) `<module>`

---

<a id="l-loan-071"></a>

### L-LOAN-071 · Preview button availability

`defaulting` · trigger `client` · applies to Lending Settings · confidence high

A Preview button sits in the theme section heading. It is disabled with a hint to save until the portal is published, and opening a second preview or one while unpublished does nothing.

**Evidence** [lending_settings.js L111–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L111-L139) `<module>`; [lending_settings.js L181–182](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L181-L182) `<module>`

---

<a id="l-loan-072"></a>

### L-LOAN-072 · Theme preview overlay

`defaulting` · trigger `client` · applies to Lending Settings · confidence high

Preview opens a full screen frame with page and light or dark selectors and a close control; Escape or navigating away closes it and restores page scrolling. It opens in light mode.

**Evidence** [lending_settings.js L181–208](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L181-L208) `<module>`; [lending_settings.js L249–257](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L249-L257) `<module>`

---

<a id="l-loan-073"></a>

### L-LOAN-073 · Preview pages and unsaved theme

`defaulting` · trigger `client` · applies to Lending Settings · confidence high

The preview offers portal pages (overview, loans, applications, statement, certificate, profile, apply, track), with apply only when public apply is published; it closes if the portal is no longer published. Pages load with a preview flag (`lending_preview`) and the server's style for the unsaved theme and colours is laid over them.

**Evidence** [lending_settings.js L24–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L24-L33) `<module>`; [lending_settings.js L259–290](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L259-L290) `<module>`; [lending_settings.js L293–324](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L293-L324) `<module>`; [lending_settings.js L4–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L4-L7) `<module>`

---

<a id="l-loan-074"></a>

### L-LOAN-074 · Mutual fund adapter choices

`defaulting` · trigger `client` · applies to Lending Settings · confidence high

The adapter fields get an empty choice (integration off) plus the registry's keys, keeping a saved value whose app no longer offers it.

**Evidence** [lending_settings.js L341–359](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_settings/lending_settings.js#L341-L359) `<module>`

---

<a id="l-loan-075"></a>

### L-LOAN-075 · Loan list status colours

`naming` · trigger `client` · applies to Loan · confidence high

The Loan list shows the status with a colour: Draft red, Sanctioned blue, Disbursed and Active orange, Partially Disbursed yellow, Loan Closure Requested and Closed green; other statuses have none, and the indicator filters by that status.

**Evidence** [loan_list.js L4–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan_list.js#L4-L17) `<module>`

---

<a id="l-loan-076"></a>

### L-LOAN-076 · Loan form make actions and cancel exemptions

`automation` · trigger `client` · applies to Loan · confidence high

The Loan form's make menu creates disbursement, security release and write off entries. A new loan loads its application data. Cancelling all linked documents skips Loan Security Assignment, Loan Repayment Schedule, Sales Invoice, Loan Transfer and Journal Entry.

**Evidence** [loan.js L9–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L9-L24) `<module>`

---

<a id="l-loan-077"></a>

### L-LOAN-077 · Loan link filters

`validation` · trigger `client` · applies to Loan · confidence high

`loan_application` offers submitted, Approved applications of the applicant; `loan_product` those of the company. Income accounts (penalty and interest) must be company ledger accounts with root type Income; payment, loan and disbursement accounts must be company ledger accounts with root type Asset.

**Evidence** [loan.js L26–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L26-L68) `<module>`

---

<a id="l-loan-078"></a>

### L-LOAN-078 · Loan buttons by status

`automation` · trigger `client` · applies to Loan · confidence high

On submitted loans: Disbursed or Partially Disbursed (and not repaid from salary, `repay_from_salary`) offer Request Loan Closure and Loan Repayment; Sanctioned, Partially Disbursed or Active offer Loan Disbursement; Loan Closure Requested offers Loan Security Release. For Pro-rated calendar months the start date label reads Interest Calculation Start Date.

**Evidence** [loan.js L74–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L74-L100) `<module>`

---

<a id="l-loan-079"></a>

### L-LOAN-079 · Loan write off, refund, closure and view buttons

`automation` · trigger `client` · applies to Loan · confidence high

Loan Closure Requested, Disbursed or Partially Disbursed offer Loan Write Off and Loan Refund. A term, unsecured loan in Loan Closure Requested offers Close Loan. Disbursed term loans offer Installment Skip Request. Submitted secured loans link to the Loan Security Ledger report filtered to the loan.

**Evidence** [loan.js L102–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L102-L135) `<module>`

---

<a id="l-loan-080"></a>

### L-LOAN-080 · Loan dashboard indicators

`report` · trigger `client` · applies to Loan · confidence high

A submitted Disbursed loan shows the disbursed principal (`total_principal`) and pending principal in the loan currency when the server supplied `dashboard_info`.

**Evidence** [loan.js L138–163](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L138-L163) `<module>`

---

<a id="l-loan-081"></a>

### L-LOAN-081 · Loan field toggles

`defaulting` · trigger `client` · applies to Loan · confidence high

The start date label follows the schedule type (Interest Calculation Start Date for Pro-rated calendar months, else Repayment Start Date). On product change `repayment_method` is required for term loans not Line of Credit, and method and periods show for term loans. `monthly_repayment_amount` is editable only for Repay Fixed Amount per Period and `repayment_periods` only for Repay Over Number of Periods.

**Evidence** [loan.js L164–176](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L164-L176) `<module>`; [loan.js L332–339](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L332-L339) `<module>`

---

<a id="l-loan-082"></a>

### L-LOAN-082 · Starting a disbursement or repayment from a loan

`automation` · trigger `client` · applies to Loan · confidence high

Make Loan Disbursement calls the server with the loan, company, applicant, dates, frequency and term flag, proposing the undisbursed amount (`loan_amount` minus `disbursed_amount`, never below 0). Make Repayment passes loan, applicant, product and company. The returned draft is opened.

**Formula**

disbursement_amount = max(loan_amount - disbursed_amount, 0)

**Evidence** [loan.js L179–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L179-L220) `<module>`

---

<a id="l-loan-083"></a>

### L-LOAN-083 · Write off, refund, closure and release calls

`automation` · trigger `client` · applies to Loan · confidence high

Write off and refund open drafts built by the server; Close Loan calls the unsecured term loan closure and refreshes; Request Loan Closure asks for confirmation first; security release opens the drafted release; skip installment opens a new request for the loan.

**Evidence** [loan.js L222–279](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L222-L279) `<module>`; [loan.js L281–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L281-L294) `<module>`; [loan.js L70–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L70-L72) `<module>`

---

<a id="l-loan-084"></a>

### L-LOAN-084 · Copying application terms into a loan

`defaulting` · trigger `client` · applies to Loan · confidence high

Choosing a `loan_application` copies product, amount, repayment method, monthly amount, periods, rate, secured flag, applicant, applicant type and `maximum_loan_amount` from the server and makes them read-only; secured loans also get security rows with security, quantity, price, amount and haircut. Clearing it makes those fields editable again.

**Evidence** [loan.js L6–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L6-L7) `<module>`; [loan.js L296–330](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L296-L330) `<module>`

---

<a id="l-loan-085"></a>

### L-LOAN-085 · Application make actions and product filter

`validation` · trigger `client` · applies to Loan Application · confidence high

Loan and Loan Security Assignment may be made only from a submitted Approved application. `loan_product` offers products of the company.

**Evidence** [loan_application.js L6–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L6-L33) `<module>`

---

<a id="l-loan-086"></a>

### L-LOAN-086 · Application repayment field behaviour

`defaulting` · trigger `client` · applies to Loan Application · confidence high

Changing `repayment_method` clears amount and periods and resets frequency to Monthly. The amount is enabled and required for Repay Fixed Amount per Period, the periods for Repay Over Number of Periods. The method shows and is required for term loans, and `proposed_pledges` is required for secured loans.

**Evidence** [loan_application.js L34–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L34-L53) `<module>`; [loan_application.js L100–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L100-L106) `<module>`

---

<a id="l-loan-087"></a>

### L-LOAN-087 · Applicant type visibility

`defaulting` · trigger `client` · applies to Loan Application, Loan Origination Settings · confidence high

The `applicant_type` field is hidden unless Loan Origination Settings `employee_loans` is on or the application is already for an Employee.

**Settings**

- Loan Origination Settings.employee_loans

**Evidence** [loan_application.js L40–45](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L40-L45) `<module>`

---

<a id="l-loan-088"></a>

### L-LOAN-088 · Application create buttons

`automation` · trigger `client` · applies to Loan Application · confidence high

On submitted Approved applications a secured one offers Loan Security Assignment, and Loan is offered only when none exists for the application, otherwise `status` becomes read-only. Creating a loan is refused unless Approved; creating a security assignment is refused unless secured.

**Refused when**

- Refused when the application is not approved.
- Refused when the loan is not secured.

**Evidence** [loan_application.js L54–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L54-L99) `<module>`

---

<a id="l-loan-089"></a>

### L-LOAN-089 · Proposed pledge amounts in the application

`calculation` · trigger `client` · applies to Loan Application, Proposed Pledge · confidence high

Choosing a security fetches its price. On security, quantity or price change the row amount is quantity times price and the post haircut amount is amount less the haircut percent, truncated to a whole number. `maximum_loan_amount` is set to the sum of post haircut amounts when non-zero.

**Edge cases**

- A zero sum leaves the previous maximum.

**Formula**

amount = qty * loan_security_price; post_haircut_amount = int(amount - amount * haircut / 100)

**Evidence** [loan_application.js L108–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L108-L122) `<module>`; [loan_application.js L173–197](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L173-L197) `<module>`

---

<a id="l-loan-090"></a>

### L-LOAN-090 · Duplicate borrower offer

`integration` · trigger `client` · applies to Loan Application, Customer · confidence high

Entering a phone or email on a Customer application without an applicant searches for borrowers with the same details. If any, the user may confirm to use the first: applicant, phone, email, primary address fields and primary contact first name are filled.

**Evidence** [loan_application.js L124–169](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L124-L169) `<module>`

---

<a id="l-loan-091"></a>

### L-LOAN-091 · Disbursement form cancel exemptions and loan filter

`validation` · trigger `client` · applies to Loan Disbursement · confidence high

Cancelling all linked documents skips Loan Security Deposit, Loan Repayment Schedule, Sales Invoice, Loan Interest Accrual, Loan Demand, Loan Restructure, Loan Repayment and Process Loan Classification. `against_loan` offers submitted loans that are Sanctioned, Active or Partially Disbursed.

**Evidence** [loan_disbursement.js L6–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.js#L6-L19) `<module>`

---

<a id="l-loan-092"></a>

### L-LOAN-092 · Repayment from a disbursement

`automation` · trigger `client` · applies to Loan Disbursement · confidence high

A submitted disbursement with a `repayment_schedule_type` and status not Closed offers Loan Repayment, which opens a server drafted repayment for the loan and this disbursement.

**Evidence** [loan_disbursement.js L20–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.js#L20-L44) `<module>`

---

<a id="l-loan-093"></a>

### L-LOAN-093 · Disbursement list colours

`naming` · trigger `client` · applies to Loan Disbursement · confidence high

Disbursement list indicators: Draft and Cancelled red, Submitted blue, Closed green.

**Evidence** [loan_disbursement_list.js L4–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement_list.js#L4-L14) `<module>`

---

<a id="l-loan-094"></a>

### L-LOAN-094 · Loan Partner address filter and panel

`validation` · trigger `client` · applies to Loan Partner · confidence high

`primary_address` offers addresses linked to this partner. Saved partners show the address and contact panel.

**Evidence** [loan_partner.js L4–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.js#L4-L22) `<module>`

---

<a id="l-loan-095"></a>

### L-LOAN-095 · Complementary collection percentages

`calculation` · trigger `client` · applies to Loan Partner Shareable · confidence high

Entering one of `partner_collection_percentage` or `company_collection_percentage` sets the other to 100 minus it.

**Formula**

other = 100 - entered

**Evidence** [loan_partner.js L26–36](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_partner/loan_partner.js#L26-L36) `<module>`

---

<a id="l-loan-096"></a>

### L-LOAN-096 · Loan Product account filters

`validation` · trigger `client` · applies to Loan Product · confidence high

Income accounts (penalty and interest) are company ledger accounts with root type Income; payment, loan and disbursement accounts are company ledger Asset or Liability accounts; the remaining listed accounts only need to be company ledger accounts. A company fetch of `min_days_bw_disbursement_first_repayment` is also declared.

**Evidence** [loan_product.js L4–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.js#L4-L52) `<module>`

---

<a id="l-loan-097"></a>

### L-LOAN-097 · Default accounts for a charge type

`defaulting` · trigger `client` · applies to Loan Product, Loan Charges · confidence high

Choosing a `charge_type` on a charge row asks the server for the default accounts of that item in the company and writes each returned account into the row.

**Evidence** [loan_product.js L54–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.js#L54-L76) `<module>`

---

<a id="l-loan-098"></a>

### L-LOAN-098 · Refund account filter

`validation` · trigger `client` · applies to Loan Refund · confidence high

`refund_account` offers enabled ledger accounts of the company.

**Evidence** [loan_refund.js L6–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.js#L6-L17) `<module>`

---

<a id="l-loan-099"></a>

### L-LOAN-099 · Loan Transfer cancel exemption

`automation` · trigger `client` · applies to Loan Transfer · confidence high

Cancelling all linked documents from a Loan Transfer skips Journal Entry.

**Evidence** [loan_transfer.js L4–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_transfer/loan_transfer.js#L4-L8) `<module>`

---

<a id="l-loan-100"></a>

### L-LOAN-100 · Accounting ledger button on loan documents

`report` · trigger `client` · applies to Loan Disbursement, Loan Refund, Loan Application, Loan · confidence high

When the company has `enable_loan_accounting`, submitted or cancelled Loan Disbursement, Loan Repayment, Loan Interest Accrual, Loan Write Off, Loan Demand and Loan Refund documents offer the General Ledger for that voucher and date, consolidated, including cancelled entries for cancelled documents. The company field is hidden by the shared helper.

**Settings**

- Company.enable_loan_accounting

**Evidence** [loan_common.js L5–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/loan_common.js#L5-L33) `<module>`; [loan_disbursement.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.js#L4-L4) `<module>`

---

<a id="l-loan-101"></a>

### L-LOAN-101 · Applicant name on the loan form

`defaulting` · trigger `client` · applies to Loan · confidence high

On a Loan, choosing an applicant sets `applicant_name` from the applicant record's employee or member name, so a Customer applicant gets no name from this handler; clearing the applicant clears it.

**Evidence** [loan_common.js L31–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/loan_common.js#L31-L46) `<module>`; [loan.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L4-L4) `<module>`

---

<a id="l-loan-102"></a>

### L-LOAN-102 · Collections react to every days-past-due log save

`automation` · trigger `after_insert / on_update of Days Past Due Log` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

The collections handler runs whenever a `Days Past Due Log` is inserted or updated, which includes every record written by the days-past-due calculation and repost. It does nothing during installation, migration or patching, or when the log's `loan` cannot be found. It reads the loan's company, applicant type, applicant, product, status and `repayment_schedule_type`; the event date is the log's `posting_date`, or today when blank.

**Evidence** [collections.py L21–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L21-L41) `on_dpd_log_upsert`; [hooks.py L178–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L178-L181) `<module>`

---

<a id="l-loan-103"></a>

### L-LOAN-103 · Stale history does not move a collection case

`state` · trigger `after_insert / on_update of Days Past Due Log` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

The latest collection event for the loan is the newest `Collection Case Log` (by `posting_date`, then creation time) whose event is Case Opened, Bucket Escalated, Bucket De-escalated or Resolved. If the incoming date is strictly earlier than that log's date, the whole update is ignored. Dunning Sent and Hardship Requested entries are not considered, so their wall-clock dates do not block later days-past-due updates.

**Evidence** [collections.py L43–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L43-L58) `on_dpd_log_upsert`

---

<a id="l-loan-104"></a>

### L-LOAN-104 · Days past due used by collections

`calculation` · trigger `called-by: on_dpd_log_upsert` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

For a loan whose `repayment_schedule_type` is not Line of Credit, the days past due are the log's value, a blank counting as 0. For a line of credit they are the largest `days_past_due` among the loan's submitted `Loan Disbursement` records, or 0 when there is none or the value is empty; the triggering log's own figure is ignored.

**Evidence** [collections.py L60–60](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L60-L60) `on_dpd_log_upsert`; [collections.py L134–146](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L134-L146) `get_loan_days_past_due`

---

<a id="l-loan-105"></a>

### L-LOAN-105 · Target bucket and unchanged-bucket handling

`state` · trigger `after_insert / on_update of Days Past Due Log` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

The target bucket is the classification code for the loan's days past due and company, using the written-off ranges when the loan status is `Written Off`; an empty code results when no range matches. The source bucket is the `to_bucket` of the latest collection event, or none. When the two are equal, no log is written: if an open case exists and days past due are above 0, only its days past due and outstanding amount are refreshed.

**Evidence** [collections.py L60–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L60-L79) `on_dpd_log_upsert`; [loan.py L1972–1995](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1972-L1995) `get_classification_code_and_name`

---

<a id="l-loan-106"></a>

### L-LOAN-106 · Resolving a case when the arrears clear

`state` · trigger `after_insert / on_update of Days Past Due Log` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

When the bucket differs and days past due are 0 or less, an open case (status neither Resolved nor Closed) is resolved and a `Resolved` event is logged from the previous bucket to the new code, or to the previous bucket when the new code is empty. Without an open case nothing happens.

**Evidence** [collections.py L81–88](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L81-L88) `on_dpd_log_upsert`

---

<a id="l-loan-107"></a>

### L-LOAN-107 · De-escalation keeps the case on the lower bucket

`state` · trigger `after_insert / on_update of Days Past Due Log` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

When the bucket changes, arrears remain and the move is not an escalation, no case is created. An existing open case has its days past due and outstanding refreshed; if the new code is not empty its `bucket` and `classification_code` are set to it and a Bucket De-escalated event is logged. Without an open case, or with an empty code, no event is written.

**Evidence** [collections.py L90–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L90-L107) `on_dpd_log_upsert`

---

<a id="l-loan-108"></a>

### L-LOAN-108 · Escalation opens or escalates a case

`automation` · trigger `after_insert / on_update of Days Past Due Log` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

On an escalation the handler collects the applicant's branch, e-mail and the loan's outstanding amount, then creates or updates the loan's single open case with company, branch, product, applicant, bucket, classification code, days past due and outstanding. It then logs Case Opened if there was no open case, otherwise Bucket Escalated, linked to that case.

**Evidence** [collections.py L109–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L109-L131) `on_dpd_log_upsert`

---

<a id="l-loan-109"></a>

### L-LOAN-109 · What counts as a bucket escalation

`calculation` · trigger `called-by: on_dpd_log_upsert` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

An empty target bucket is never an escalation; any non-empty target is an escalation when there is no source bucket. Otherwise the `Loan Classification Range` rows of the company give each code its `min_dpd_range`, and the move is an escalation only if the target's value is strictly greater than the source's; a code without a row ranks 0.

**Evidence** [collections.py L149–165](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L149-L165) `is_bucket_escalation`

---

<a id="l-loan-110"></a>

### L-LOAN-110 · Applicant branch and e-mail for a case

`defaulting` · trigger `called-by: on_dpd_log_upsert` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

The case branch is the employee's `branch` for an Employee applicant and empty otherwise. The applicant e-mail is the Customer's `email_id`, or for an Employee the `personal_email` falling back to `company_email`; other applicant types get none. The address is stored on the case so that notifications can read it as a plain field.

**Evidence** [collections.py L168–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L168-L171) `get_applicant_branch`; [collections.py L174–185](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L174-L185) `get_applicant_email`

---

<a id="l-loan-111"></a>

### L-LOAN-111 · Case outstanding amount

`calculation` · trigger `called-by: get_or_create_case, refresh_case_amounts` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

A case's outstanding amount is the pending principal plus the interest amount that the repayment amount calculation returns for the loan at the given date; a missing component counts as 0. Penalty and other charges are not included. Refreshing an open case writes days past due and this amount directly, without changing the case's modification stamp.

**Formula**

outstanding = pending_principal_amount + interest_amount

**Evidence** [collections.py L188–200](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L188-L200) `refresh_case_amounts`; [collections.py L203–207](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L203-L207) `get_case_outstanding_amount`

---

<a id="l-loan-112"></a>

### L-LOAN-112 · One open collection case per loan

`data-model` · trigger `called-by: on_dpd_log_upsert` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

A loan has at most one open case (status neither Resolved nor Closed). If one exists it is loaded with a row lock and its company, branch, product, applicant, e-mail, bucket, classification code, days past due and outstanding amount are overwritten, leaving status and agent unchanged. Otherwise a new `Collection Case` is created with status Open, `opened_on` today and an automatically allocated agent. It is saved ignoring permissions.

**Evidence** [collections.py L210–247](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L210-L247) `get_or_create_case`

---

<a id="l-loan-113"></a>

### L-LOAN-113 · Closing a case as resolved

`state` · trigger `called-by: on_dpd_log_upsert` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

Resolving takes the loan's open case, if any, under a row lock and sets status Resolved, `closed_on` today, days past due 0 and the given resolution reason, or a standard text saying days past due returned to 0. It saves ignoring permissions and does nothing when there is no open case.

**Evidence** [collections.py L250–264](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L250-L264) `resolve_case`

---

<a id="l-loan-114"></a>

### L-LOAN-114 · Allocating a collection agent

`automation` · trigger `called-by: get_or_create_case` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

Candidates are enabled users holding the role `Loan Officer`; with none, the case has no agent. Each candidate's open cases (not Resolved or Closed) are counted across all companies. The candidate with the fewest is chosen; among equals, one who has had any case in the applicant's branch wins, and otherwise the first in the pool.

**Edge cases**

- The company and loan product arguments do not filter the pool.
- Without a branch no candidate gets a tie-break preference.

**Evidence** [collections.py L267–310](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L267-L310) `allocate_agent`

---

<a id="l-loan-115"></a>

### L-LOAN-115 · One collection log per loan, date and event

`data-model` · trigger `called-by: on_dpd_log_upsert, send_dunning_for_case, launch_hardship` · applies to Collection Case, Collection Case Log, Days Past Due Log · confidence high

A collection event is stored once per loan, `posting_date` (today when not given) and event type: an existing log is locked and overwritten, otherwise a new one is created. When no case is passed, the log is attached to the loan's open case, else to its most recently created case. It records source and target bucket, days past due, event and the dunning run, and is saved ignoring permissions.

**Evidence** [collections.py L313–346](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L313-L346) `create_collection_case_log`

---

<a id="l-loan-116"></a>

### L-LOAN-116 · Choosing the dunning rule

`calculation` · trigger `called-by: send_dunning_for_case` · applies to Dunning Rule, Collection Case · confidence high

Candidate `Dunning Rule` records belong to the company, are not disabled and have `min_dpd` not above and `max_dpd` not below the case's days past due. A rule is kept if its `loan_product` is blank or equals the case's product and its `classification_code` is blank or equals the case's code. The rule with the smallest `max_dpd` minus `min_dpd` wins; with no match none applies.

**Evidence** [collections.py L349–374](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L349-L374) `pick_dunning_rule`

---

<a id="l-loan-117"></a>

### L-LOAN-117 · Batch handling of dunning

`automation` · trigger `called-by: Process Collection Dunning` · applies to Process Collection Dunning, Collection Case · confidence high

Each case of a dunning run is processed in turn. With more than one case, each success is committed, and a failing case is logged as an error against that case and rolled back so the rest continue. With exactly one case nothing is committed here and an error is raised to the caller.

**Evidence** [collections.py L377–392](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L377-L392) `process_collection_dunning_batch`

---

<a id="l-loan-118"></a>

### L-LOAN-118 · When a dunning reminder is sent

`automation` · trigger `called-by: process_collection_dunning_batch` · applies to Collection Case · confidence high

A case is skipped if it is Resolved or Closed at run time or no dunning rule matches. The last activity of type `System Dunning` in the case's activity list is found; if its date plus the rule's `cadence_days` is later than today (not the run's posting date), no reminder is sent. A reminder due exactly today is sent.

**Evidence** [collections.py L395–417](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L395-L417) `send_dunning_for_case`

---

<a id="l-loan-119"></a>

### L-LOAN-119 · Effects of sending a dunning reminder

`automation` · trigger `called-by: process_collection_dunning_batch` · applies to Collection Case · confidence high

Sending runs the case's `notify_dunning` method event, which triggers any enabled notification configured for it, appends a System Dunning activity dated today noting the rule used, saves the case ignoring permissions and logs a Dunning Sent event with the current bucket on both sides and the dunning run reference, dated today.

**Porting notes**

- Message text, channel and recipients live in the notification record, not in code.

**Evidence** [collections.py L419–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L419-L438) `send_dunning_for_case`

---

<a id="l-loan-120"></a>

### L-LOAN-120 · Launching a hardship restructure from a case

`integration` · trigger `api:lending.loan_management.collections.launch_hardship` · applies to Collection Case, Loan Restructure · confidence high

The caller must have write permission on the case and create permission on `Loan Restructure` and `Loan Repayment Schedule`. A restructure of the requested type is inserted for the case's loan, dated today; if the loan's `repayment_method` is Repay Fixed Amount per Period, the method and `monthly_repayment_amount` are copied to it. The case is linked to it, set to Hardship Requested, saved ignoring permissions, a Hardship Requested event is logged and the restructure name returned.

**Refused when**

- Refused when the user lacks any of the three permissions.

**Edge cases**

- The server does not check the case status or an already linked restructure.
- The desk button is hidden when a restructure is linked, the case is Resolved or Closed, or the user cannot create a restructure.

**Evidence** [collections.py L441–478](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/collections.py#L441-L478) `launch_hardship`

---
