---
title: "L-ACCRUAL: rules 001 to 120"
description: "Rule catalogue for Interest accrual, demands, restructuring, write-off and classification, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Interest accrual, demands, restructuring, write-off and classification](/kb/lending/l-accrual/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-accrual-001"></a>

### L-ACCRUAL-001 · Days Past Due Log: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Days Past Due Log · confidence high

Days Past Due Log is a stand-alone record (not a child table, not a settings singleton, not a tree and not submittable) that holds one days-past-due reading for a loan or loan disbursement. The definition sets `in_create`, so users are not offered manual creation of new records from the user interface; the records are written by the system. The list is titled by the field `loan`, opens in the List view and is sorted by last modification, newest first. The definition sets no naming rule and no change tracking.

**Open questions**

- The definition sets no naming rule, so record names follow the framework default, which is not shown in this package.

**Evidence** [days_past_due_log.json L1–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.json#L1-L15) `<module>`; [days_past_due_log.json L56–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.json#L56-L103) `<module>`; [days_past_due_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.py#L8-L8) `DaysPastDueLog`

---

<a id="l-accrual-002"></a>

### L-ACCRUAL-002 · Days Past Due Log: permissions by role

`permission` · trigger `validate` · applies to Days Past Due Log · confidence high

On Days Past Due Log the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share. The role Loan Reporter has only read, email, export, print and report. No role is given submit, cancel or amend, which is consistent with the record not being submittable. Every field is nevertheless read-only on the form, so manual editing through the form is not possible even for roles with write access.

**Evidence** [days_past_due_log.json L64–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.json#L64-L97) `<module>`; [days_past_due_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.py#L8-L8) `DaysPastDueLog`; [days_past_due_log.json L15–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.json#L15-L56) `<module>`

---

<a id="l-accrual-003"></a>

### L-ACCRUAL-003 · Days Past Due Log: fields

`data-model` · trigger `validate` · applies to Days Past Due Log · confidence high

A Days Past Due Log records which loan and disbursement had how many days past due on which date, and which classification run produced it. All five fields are optional at the data level. `loan` is a link to Loan; it is read-only, indexed in the database. `posting_date` is a date; it is read-only, indexed in the database. `days_past_due` is a whole number; it is read-only. `process_loan_classification` is a link to Process Loan Classification; it is read-only. `loan_disbursement` is a link to Loan Disbursement; it is read-only, indexed in the database.

**Evidence** [days_past_due_log.json L16–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.json#L16-L55) `<module>`; [days_past_due_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.py#L8-L8) `DaysPastDueLog`

---

<a id="l-accrual-004"></a>

### L-ACCRUAL-004 · Loan Accrual Repost: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Accrual Repost · confidence high

Loan Accrual Repost is a submittable document with a draft, submitted and cancelled lifecycle. It is a request to repost interest accruals for a date range over a list of loans. It may be renamed (`allow_rename`), keeps a link to the document it amends, and is sorted by creation time, newest first. The definition sets no naming rule, no change tracking and no settings-singleton or tree flag.

**Open questions**

- The definition sets no naming rule, so record names follow the framework default.

**Evidence** [loan_accrual_repost.json L1–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.json#L1-L16) `<module>`; [loan_accrual_repost.json L59–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.json#L59-L89) `<module>`; [loan_accrual_repost.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L11-L11) `LoanAccrualRepost`

---

<a id="l-accrual-005"></a>

### L-ACCRUAL-005 · Loan Accrual Repost: permissions by role

`permission` · trigger `validate` · applies to Loan Accrual Repost · confidence high

Only the role System Manager appears in the permission table of Loan Accrual Repost, with create, read, write, delete, email, export, print, report and share, plus submit. The table grants neither cancel nor amend to any role, so cancelling or amending a submitted repost is not possible for ordinary users through role permissions.

**Evidence** [loan_accrual_repost.json L69–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.json#L69-L83) `<module>`; [loan_accrual_repost.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L11-L11) `LoanAccrualRepost`

---

<a id="l-accrual-006"></a>

### L-ACCRUAL-006 · Loan Accrual Repost: date range and loan list

`data-model` · trigger `validate` · applies to Loan Accrual Repost · confidence high

A Loan Accrual Repost names the period and the loans to be reposted. The definition itself does not require at least one loan row and does not compare the two dates. `from_date` is a date; it is mandatory. `to_date` is a date; it is mandatory. `loans` is a child table of Loan Accrual Repost Detail rows. `amended_from` is a link to Loan Accrual Repost; it is read-only, not carried over when the record is copied or amended, indexed in the database.

**Porting notes**

- The child table of loans has no mandatory flag, so an empty list passes the framework checks.

**Evidence** [loan_accrual_repost.json L21–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.json#L21-L30) `<module>`; [loan_accrual_repost.json L40–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.json#L40-L58) `<module>`; [loan_accrual_repost.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L11-L11) `LoanAccrualRepost`

---

<a id="l-accrual-007"></a>

### L-ACCRUAL-007 · Loan Accrual Repost Detail: child table of loans to repost

`data-model` · trigger `validate` · applies to Loan Accrual Repost Detail · confidence high

Loan Accrual Repost Detail is a child table used as the rows of a Loan Accrual Repost. It has a single editable column and has no permissions of its own, so access follows the parent document.

**Evidence** [loan_accrual_repost_detail.json L1–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost_detail/loan_accrual_repost_detail.json#L1-L11) `<module>`; [loan_accrual_repost_detail.json L19–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost_detail/loan_accrual_repost_detail.json#L19-L35) `<module>`; [loan_accrual_repost_detail.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost_detail/loan_accrual_repost_detail.py#L8-L8) `LoanAccrualRepostDetail`

---

<a id="l-accrual-008"></a>

### L-ACCRUAL-008 · Loan Accrual Repost Detail: row field

`data-model` · trigger `validate` · applies to Loan Accrual Repost Detail · confidence high

Each row identifies one loan to repost. `loan` is a link to Loan.

**Evidence** [loan_accrual_repost_detail.json L12–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost_detail/loan_accrual_repost_detail.json#L12-L18) `<module>`; [loan_accrual_repost_detail.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost_detail/loan_accrual_repost_detail.py#L8-L8) `LoanAccrualRepostDetail`

---

<a id="l-accrual-009"></a>

### L-ACCRUAL-009 · Loan Adjustment: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Adjustment · confidence high

Loan Adjustment is a submittable document with a draft, submitted and cancelled lifecycle. It may be renamed (`allow_rename`), keeps a link to the document it amends, and is sorted by last modification, newest first. The definition sets no naming rule and no change tracking.

**Open questions**

- The definition sets no naming rule, so record names follow the framework default.

**Evidence** [loan_adjustment.json L1–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.json#L1-L19) `<module>`; [loan_adjustment.json L85–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.json#L85-L114) `<module>`; [loan_adjustment.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L13-L13) `LoanAdjustment`

---

<a id="l-accrual-010"></a>

### L-ACCRUAL-010 · Loan Adjustment: permissions by role

`permission` · trigger `validate` · applies to Loan Adjustment · confidence high

Only the role System Manager appears in the permission table of Loan Adjustment, with create, read, write, delete, email, export, print, report and share, plus submit. No role is granted cancel or amend, and the Loan Manager and Loan Reporter roles have no access at all.

**Evidence** [loan_adjustment.json L94–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.json#L94-L108) `<module>`; [loan_adjustment.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L13-L13) `LoanAdjustment`

---

<a id="l-accrual-011"></a>

### L-ACCRUAL-011 · Loan Adjustment: header fields

`data-model` · trigger `validate` · applies to Loan Adjustment · confidence high

A Loan Adjustment applies a set of repayment-type amounts to one loan at a given date and time. The foreclosure type and payment account are optional in the definition, and the list of adjustment rows is not flagged mandatory. `loan` is a link to Loan; it is mandatory, indexed in the database. `posting_date` is a date and time; it is mandatory. `loan_disbursement` is a link to Loan Disbursement. `foreclosure_type` is a choice among Manual Foreclosure, Internal Foreclosure (a blank choice is also offered). `payment_account` is a link to Account. `adjustments` is a child table of Loan Adjustment Detail rows. `amended_from` is a link to Loan Adjustment; it is read-only, not carried over when the record is copied or amended, indexed in the database.

**Evidence** [loan_adjustment.json L24–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.json#L24-L64) `<module>`; [loan_adjustment.json L73–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.json#L73-L84) `<module>`; [loan_adjustment.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L13-L13) `LoanAdjustment`

---

<a id="l-accrual-012"></a>

### L-ACCRUAL-012 · Loan Adjustment Detail: child table of adjustment lines

`data-model` · trigger `validate` · applies to Loan Adjustment Detail · confidence high

Loan Adjustment Detail is a child table used as the `adjustments` rows of a Loan Adjustment. It has no permissions of its own, so access follows the parent document. Its rows are editable in the grid.

**Evidence** [loan_adjustment_detail.json L1–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment_detail/loan_adjustment_detail.json#L1-L12) `<module>`; [loan_adjustment_detail.json L26–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment_detail/loan_adjustment_detail.json#L26-L39) `<module>`; [loan_adjustment_detail.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment_detail/loan_adjustment_detail.py#L8-L8) `LoanAdjustmentDetail`

---

<a id="l-accrual-013"></a>

### L-ACCRUAL-013 · Loan Adjustment Detail: row fields

`data-model` · trigger `validate` · applies to Loan Adjustment Detail · confidence high

Each row pairs a repayment type with an amount. Neither column is mandatory in the definition, and the amount has no currency option set. `loan_repayment_type` is a choice among Normal Repayment, Interest Waiver, Penalty Waiver, Charges Waiver, Principal Capitalization, Interest Capitalization, Charges Capitalization, Penalty Capitalization, Principal Adjustment, Interest Adjustment, Interest Carry Forward, Loan Closure, Security Deposit Adjustment. `amount` is a money amount.

**Evidence** [loan_adjustment_detail.json L13–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment_detail/loan_adjustment_detail.json#L13-L25) `<module>`; [loan_adjustment_detail.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment_detail/loan_adjustment_detail.py#L8-L8) `LoanAdjustmentDetail`

---

<a id="l-accrual-014"></a>

### L-ACCRUAL-014 · Loan Balance Adjustment: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Balance Adjustment · confidence high

Loan Balance Adjustment is a submittable document that records a credit or debit adjustment to a loan. New records are named by the series pattern `LM-ADJ-.#####`. Changes are tracked (`track_changes`), the document keeps a link to the one it amends, and the list is sorted by last modification, newest first.

**Evidence** [loan_balance_adjustment.json L1–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L1-L29) `<module>`; [loan_balance_adjustment.json L160–215](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L160-L215) `<module>`; [loan_balance_adjustment.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L16-L16) `LoanBalanceAdjustment`

---

<a id="l-accrual-015"></a>

### L-ACCRUAL-015 · Loan Balance Adjustment: permissions by role

`permission` · trigger `validate` · applies to Loan Balance Adjustment · confidence high

On Loan Balance Adjustment the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus submit, cancel and amend. The role Loan Reporter has only read, email, export, print and report.

**Evidence** [loan_balance_adjustment.json L170–209](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L170-L209) `<module>`; [loan_balance_adjustment.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L16-L16) `LoanBalanceAdjustment`

---

<a id="l-accrual-016"></a>

### L-ACCRUAL-016 · Loan Balance Adjustment: loan and party fields

`data-model` · trigger `validate` · applies to Loan Balance Adjustment · confidence high

A Loan Balance Adjustment is raised against one loan. The applicant type, applicant and company are copied from that loan and cannot be typed by the user. The posting date is pre-filled with the current date. The cost center sits in a collapsible accounting dimensions section. `loan` is a link to Loan; it is mandatory. `applicant_type` is a choice among Employee, Member, Customer; it is read-only, filled from the linked-record path `loan.applicant_type`. `applicant` is a dynamic link whose target record type is taken from the field `applicant_type`; it is read-only, filled from the linked-record path `loan.applicant`. `company` is a link to Company; it is mandatory, read-only, filled from the linked-record path `loan.company`. `posting_date` is a date; it is mandatory, defaulting to `Today`. `cost_center` is a link to Cost Center. `reference_number` is a short text. `remarks` is a short text. `amended_from` is a link to Loan Balance Adjustment; it is read-only, not carried over when the record is copied or amended.

**Evidence** [loan_balance_adjustment.json L30–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L30-L56) `<module>`; [loan_balance_adjustment.json L61–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L61-L78) `<module>`; [loan_balance_adjustment.json L85–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L85-L90) `<module>`; [loan_balance_adjustment.json L100–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L100-L113) `<module>`; [loan_balance_adjustment.json L137–141](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L137-L141) `<module>`; [loan_balance_adjustment.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L16-L16) `LoanBalanceAdjustment`; [loan_balance_adjustment.json L79–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L79-L84) `<module>`

---

<a id="l-accrual-017"></a>

### L-ACCRUAL-017 · Loan Balance Adjustment: amount, type, accounts and reference

`data-model` · trigger `validate` · applies to Loan Balance Adjustment · confidence high

The user chooses the direction of the adjustment, the amount and the offsetting account. The optional reference pair links the adjustment to the Loan Repayment or Loan Restructure that caused it. `adjustment_type` is a choice among Credit Adjustment, Debit Adjustment; it is mandatory. `amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is mandatory. `adjustment_account` is a link to Account; it is mandatory. `adjustment_receivable_account` is a link to Account. `reference_document_type` is a choice among Loan Repayment, Loan Restructure. `reference_name` is a dynamic link whose target record type is taken from the field `reference_document_type`.

**Edge cases**

- The definition does not require the amount to be positive beyond requiring a value.
- The receivable account is optional in the definition.

**Evidence** [loan_balance_adjustment.json L114–136](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L114-L136) `<module>`; [loan_balance_adjustment.json L142–159](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.json#L142-L159) `<module>`; [loan_balance_adjustment.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L16-L16) `LoanBalanceAdjustment`

---

<a id="l-accrual-018"></a>

### L-ACCRUAL-018 · Loan Classification: record type, naming and lifecycle flags

`naming` · trigger `validate` · applies to Loan Classification · confidence high

Loan Classification is a master record (not submittable) naming one asset classification category. The record name is taken from the field `classification_code` (`autoname` is `field:classification_code`). It may be renamed, changes are tracked (`track_changes`), and it opens in the List view.

**Evidence** [loan_classification.json L1–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification/loan_classification.json#L1-L14) `<module>`; [loan_classification.json L30–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification/loan_classification.json#L30-L78) `<module>`; [loan_classification.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification/loan_classification.py#L8-L8) `LoanClassification`

---

<a id="l-accrual-019"></a>

### L-ACCRUAL-019 · Loan Classification: permissions by role

`permission` · trigger `validate` · applies to Loan Classification · confidence high

On Loan Classification the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share. The role Loan Reporter has only read, email, export, print and report.

**Evidence** [loan_classification.json L39–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification/loan_classification.json#L39-L72) `<module>`; [loan_classification.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification/loan_classification.py#L8-L8) `LoanClassification`

---

<a id="l-accrual-020"></a>

### L-ACCRUAL-020 · Loan Classification: fields

`data-model` · trigger `validate` · applies to Loan Classification · confidence high

A classification has a code and a display name. `classification_code` is a short text; it is mandatory, unique across records. `classification_name` is a short text; it is mandatory.

**Evidence** [loan_classification.json L15–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification/loan_classification.json#L15-L29) `<module>`; [loan_classification.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification/loan_classification.py#L8-L8) `LoanClassification`

---

<a id="l-accrual-021"></a>

### L-ACCRUAL-021 · Loan Classification Range: child table of classification bands

`data-model` · trigger `validate` · applies to Loan Classification Range · confidence high

Loan Classification Range is a child table whose rows map a days-past-due band to a Loan Classification. It has no permissions of its own, so access follows the parent record.

**Evidence** [loan_classification_range.json L1–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification_range/loan_classification_range.json#L1-L15) `<module>`; [loan_classification_range.json L54–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification_range/loan_classification_range.json#L54-L67) `<module>`; [loan_classification_range.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification_range/loan_classification_range.py#L8-L8) `LoanClassificationRange`

---

<a id="l-accrual-022"></a>

### L-ACCRUAL-022 · Loan Classification Range: row fields

`data-model` · trigger `validate` · applies to Loan Classification Range · confidence high

Each row gives a classification, its lower and upper days-past-due bounds, and a flag for rows that apply to written-off loans. The definition makes no column mandatory and does not check that the bands are ordered or non-overlapping. `classification_code` is a link to Loan Classification. `classification_name` is a short text; it is read-only, filled from the linked-record path `classification_code.classification_name`. `min_dpd_range` is a whole number. `max_dpd_range` is a whole number. `is_written_off` is a yes/no checkbox; it is unchecked by default.

**Porting notes**

- Band boundary inclusiveness is decided by the code that reads these rows, not by this definition.

**Evidence** [loan_classification_range.json L16–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification_range/loan_classification_range.json#L16-L53) `<module>`; [loan_classification_range.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_classification_range/loan_classification_range.py#L8-L8) `LoanClassificationRange`

---

<a id="l-accrual-023"></a>

### L-ACCRUAL-023 · Loan Demand: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Demand · confidence high

Loan Demand is a submittable document representing one amount that has become due on a loan. New records are named by the pattern `LM-LD-.#####`. The definition sets `in_create`, so users are not offered manual creation of new demands from the user interface; they are created by the system. It keeps a link to the document it amends and is sorted by last modification, newest first. Change tracking is not switched on.

**Evidence** [loan_demand.json L1–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L1-L51) `<module>`; [loan_demand.json L321–374](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L321-L374) `<module>`; [loan_demand.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L22-L22) `LoanDemand`

---

<a id="l-accrual-024"></a>

### L-ACCRUAL-024 · Loan Demand: permissions by role

`permission` · trigger `validate` · applies to Loan Demand · confidence high

On Loan Demand the role System Manager has create, read, write, delete, email, export, print, report and share, plus submit and cancel. The role Loan Manager has create, read, write, delete, email, export, print, report and share, plus submit, but no cancel. The role Loan Reporter has only read, email, export, print and report. No role has amend.

**Evidence** [loan_demand.json L332–368](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L332-L368) `<module>`; [loan_demand.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L22-L22) `LoanDemand`

---

<a id="l-accrual-025"></a>

### L-ACCRUAL-025 · Loan Demand: demand type and amounts

`data-model` · trigger `validate` · applies to Loan Demand · confidence high

A Loan Demand states when an amount fell due, what kind it is, and how much of it has been paid, waived and is still outstanding. The sub-type is free text. The two partner share amounts hold the co-lending partner portion and the part of it already allocated. None of these fields is mandatory in the definition. `demand_date` is a date and time; it is indexed in the database. `demand_type` is a choice among EMI, Penalty, Normal, Charges, BPI, Additional Interest. `demand_subtype` is a short text. `demand_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `paid_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `waived_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `outstanding_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `partner_share` is a money amount in the company's default currency (`Company:company:default_currency`). `partner_share_allocated` is a money amount in the company's default currency (`Company:company:default_currency`).

**Edge cases**

- The amount fields carry no read-only flag in the definition, so protection against editing relies on the submitted state and on the absence of an allow-after-submit flag.

**Evidence** [loan_demand.json L57–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L57-L77) `<module>`; [loan_demand.json L100–118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L100-L118) `<module>`; [loan_demand.json L148–153](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L148-L153) `<module>`; [loan_demand.json L232–243](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L232-L243) `<module>`; [loan_demand.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L22-L22) `LoanDemand`

---

<a id="l-accrual-026"></a>

### L-ACCRUAL-026 · Loan Demand: loan, party and company links

`data-model` · trigger `validate` · applies to Loan Demand · confidence high

A Loan Demand points to the loan and, where relevant, to the disbursement and repayment schedule it arose from. Several values are copied from the linked loan or schedule. The applicant type here is a link to a record type, unlike the fixed choice list used on other documents of this area. `loan` is a link to Loan; it is indexed in the database. `loan_product` is a link to Loan Product; it is filled from the linked-record path `loan.loan_product`. `applicant_type` is a link to DocType; it is filled from the linked-record path `loan.applicant_type`, indexed in the database. `applicant` is a dynamic link whose target record type is taken from the field `applicant_type`; it is filled from the linked-record path `loan.applicant`. `company` is a link to Company; it is filled from the linked-record path `loan.company`. `cost_center` is a link to Cost Center; it is filled from the linked-record path `loan.cost_center`. `loan_partner` is a link to Loan Partner; it is filled from the linked-record path `loan.loan_partner`. `is_term_loan` is a yes/no checkbox; it is read-only, hidden, unchecked by default, filled from the linked-record path `loan.is_term_loan`. `loan_disbursement` is a link to Loan Disbursement; it is filled from the linked-record path `.`, indexed in the database. `disbursement_date` is a date; it is hidden, filled from the linked-record path `loan_repayment_schedule.posting_date`. `loan_repayment_schedule` is a link to Loan Repayment Schedule; it is indexed in the database.

**Edge cases**

- The disbursement field declares a fetch path of a single dot, which names no linked record; the value therefore has to be set by the code that creates the demand.

**Open questions**

- The effect of the fetch path consisting of a single dot on the disbursement field depends on the framework and was not established.

**Evidence** [loan_demand.json L87–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L87-L95) `<module>`; [loan_demand.json L119–140](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L119-L140) `<module>`; [loan_demand.json L154–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L154-L160) `<module>`; [loan_demand.json L168–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L168-L174) `<module>`; [loan_demand.json L181–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L181-L220) `<module>`; [loan_demand.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L22-L22) `LoanDemand`

---

<a id="l-accrual-027"></a>

### L-ACCRUAL-027 · Loan Demand: source and processing references

`data-model` · trigger `validate` · applies to Loan Demand · confidence high

These fields record where a demand came from and what has been done with its accounting: the schedule row, the Sales Invoice and its date, the demand run, the repayment, the import flag, the ledger reversal flag, the partial pre-paid interest flag and the consolidated accounting voucher that posted it. `repayment_schedule_detail` is a short text; it is hidden, indexed in the database. `sales_invoice` is a link to Sales Invoice; it is indexed in the database. `invoice_date` is a date; it is filled from the linked-record path `sales_invoice.posting_date`. `posting_date` is a date and time. `process_loan_demand` is a link to Process Loan Demand. `loan_repayment` is a link to Loan Repayment. `is_imported` is a yes/no checkbox; it is read-only, unchecked by default. `is_gl_cancelled` is a yes/no checkbox; it is read-only, hidden, unchecked by default. `is_partial_pre_paid_interest` is a yes/no checkbox; it is unchecked by default. `process_loan_accounting_voucher` is a link to Process Loan Accounting; it is read-only, not carried over when the record is copied or amended. `amended_from` is a link to Loan Demand; it is read-only, not carried over when the record is copied or amended.

**Evidence** [loan_demand.json L78–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L78-L86) `<module>`; [loan_demand.json L141–147](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L141-L147) `<module>`; [loan_demand.json L161–167](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L161-L167) `<module>`; [loan_demand.json L175–180](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L175-L180) `<module>`; [loan_demand.json L221–231](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L221-L231) `<module>`; [loan_demand.json L286–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.json#L286-L320) `<module>`; [loan_demand.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L22-L22) `LoanDemand`

---

<a id="l-accrual-028"></a>

### L-ACCRUAL-028 · Loan Demand Offset Detail: child table of offset components

`data-model` · trigger `validate` · applies to Loan Demand Offset Detail · confidence high

Loan Demand Offset Detail is a child table whose rows list, in order, the kinds of dues handled by a Loan Demand Offset Order. It has no permissions of its own, so access follows the parent record.

**Evidence** [loan_demand_offset_detail.json L1–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_detail/loan_demand_offset_detail.json#L1-L12) `<module>`; [loan_demand_offset_detail.json L25–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_detail/loan_demand_offset_detail.json#L25-L38) `<module>`; [loan_demand_offset_detail.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_detail/loan_demand_offset_detail.py#L8-L8) `LoanDemandOffsetDetail`

---

<a id="l-accrual-029"></a>

### L-ACCRUAL-029 · Loan Demand Offset Detail: row field

`data-model` · trigger `validate` · applies to Loan Demand Offset Detail · confidence high

Each row names one due component. The column is not mandatory, and the choices differ from the demand types of a Loan Demand: EMI is split into its principal and interest parts. `demand_type` is a choice among EMI (Principal + Interest), Principal, Interest, Additional Interest, Penalty, Charges.

**Evidence** [loan_demand_offset_detail.json L18–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_detail/loan_demand_offset_detail.json#L18-L24) `<module>`; [loan_demand_offset_detail.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_detail/loan_demand_offset_detail.py#L8-L8) `LoanDemandOffsetDetail`

---

<a id="l-accrual-030"></a>

### L-ACCRUAL-030 · Loan Demand Offset Order: record type, naming and lifecycle flags

`naming` · trigger `validate` · applies to Loan Demand Offset Order · confidence high

Loan Demand Offset Order is a master record (not submittable) that names a repayment appropriation sequence. The record name is taken from the field `title` (`autoname` is `field:title`), and the record may be renamed.

**Evidence** [loan_demand_offset_order.json L1–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.json#L1-L12) `<module>`; [loan_demand_offset_order.json L25–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.json#L25-L51) `<module>`; [loan_demand_offset_order.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.py#L8-L8) `LoanDemandOffsetOrder`

---

<a id="l-accrual-031"></a>

### L-ACCRUAL-031 · Loan Demand Offset Order: permissions by role

`permission` · trigger `validate` · applies to Loan Demand Offset Order · confidence high

Only the role System Manager appears in the permission table of Loan Demand Offset Order, with create, read, write, delete, email, export, print, report and share.

**Evidence** [loan_demand_offset_order.json L34–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.json#L34-L47) `<module>`; [loan_demand_offset_order.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.py#L8-L8) `LoanDemandOffsetOrder`

---

<a id="l-accrual-032"></a>

### L-ACCRUAL-032 · Loan Demand Offset Order: fields

`data-model` · trigger `validate` · applies to Loan Demand Offset Order · confidence high

An offset order has a unique title and an ordered list of components. Neither is flagged mandatory in the definition, and nothing in the definition prevents a component from being listed twice. `title` is a short text; it is unique across records. `components` is a child table of Loan Demand Offset Detail rows.

**Evidence** [loan_demand_offset_order.json L13–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.json#L13-L24) `<module>`; [loan_demand_offset_order.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.py#L8-L8) `LoanDemandOffsetOrder`

---

<a id="l-accrual-033"></a>

### L-ACCRUAL-033 · Loan Interest Accrual: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Interest Accrual · confidence high

Loan Interest Accrual is a submittable document recording interest or penal interest accrued on a loan. New records are named by the pattern `LM-LIA-.#####`. The definition sets `in_create` (users are not offered manual creation from the user interface), `quick_entry` and change tracking (`track_changes`). It keeps a link to the document it amends and is sorted by last modification, newest first.

**Evidence** [loan_interest_accrual.json L1–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L1-L50) `<module>`; [loan_interest_accrual.json L313–371](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L313-L371) `<module>`; [loan_interest_accrual.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L38-L38) `LoanInterestAccrual`

---

<a id="l-accrual-034"></a>

### L-ACCRUAL-034 · Loan Interest Accrual: permissions by role

`permission` · trigger `validate` · applies to Loan Interest Accrual · confidence high

On Loan Interest Accrual the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus submit, cancel and amend. The role Loan Reporter has only read, email, export, print and report.

**Evidence** [loan_interest_accrual.json L324–363](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L324-L363) `<module>`; [loan_interest_accrual.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L38-L38) `LoanInterestAccrual`

---

<a id="l-accrual-035"></a>

### L-ACCRUAL-035 · Loan Interest Accrual: loan and party fields

`data-model` · trigger `validate` · applies to Loan Interest Accrual · confidence high

Only the loan is mandatory. The party, company, product, cost center, term-loan flag, non-performing flag and the manual non-performing override are copied from the linked loan, and the disbursement is copied from the linked repayment schedule. `loan` is a link to Loan; it is mandatory, indexed in the database. `applicant_type` is a choice among Employee, Member, Customer; it is filled from the linked-record path `loan.applicant_type`, indexed in the database. `applicant` is a dynamic link whose target record type is taken from the field `applicant_type`; it is filled from the linked-record path `loan.applicant`. `company` is a link to Company; it is filled from the linked-record path `loan.company`. `loan_product` is a link to Loan Product; it is read-only, hidden, filled from the linked-record path `loan.loan_product`. `cost_center` is a link to Cost Center; it is filled from the linked-record path `loan.cost_center`. `is_term_loan` is a yes/no checkbox; it is read-only, unchecked by default, filled from the linked-record path `loan.is_term_loan`. `is_npa` is a yes/no checkbox; it is unchecked by default, filled from the linked-record path `loan.is_npa`. `unmark_npa` is a yes/no checkbox; it is unchecked by default, filled from the linked-record path `loan.unmark_npa`. `loan_disbursement` is a link to Loan Disbursement; it is filled from the linked-record path `loan_repayment_schedule.loan_disbursement`, indexed in the database. `loan_repayment_schedule` is a link to Loan Repayment Schedule; it is indexed in the database. `loan_repayment_schedule_detail` is a short text; it is read-only, indexed in the database.

**Evidence** [loan_interest_accrual.json L51–60](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L51-L60) `<module>`; [loan_interest_accrual.json L83–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L83-L98) `<module>`; [loan_interest_accrual.json L108–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L108-L122) `<module>`; [loan_interest_accrual.json L153–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L153-L168) `<module>`; [loan_interest_accrual.json L208–214](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L208-L214) `<module>`; [loan_interest_accrual.json L221–235](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L221-L235) `<module>`; [loan_interest_accrual.json L247–253](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L247-L253) `<module>`; [loan_interest_accrual.json L283–289](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L283-L289) `<module>`; [loan_interest_accrual.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L38-L38) `LoanInterestAccrual`

---

<a id="l-accrual-036"></a>

### L-ACCRUAL-036 · Loan Interest Accrual: period, rate and amounts

`data-model` · trigger `validate` · applies to Loan Interest Accrual · confidence high

An accrual states the period it covers, its kind (normal or penal interest, and the event that produced it), the amount the interest was computed on, the rate and the resulting interest and additional interest. None of these fields is mandatory in the definition. `posting_date` is a date and time; it is indexed in the database. `accrual_date` is a date; it is indexed in the database. `start_date` is a date and time. `last_accrual_date` is a date; it is read-only, hidden. `interest_type` is a choice among Normal Interest, Penal Interest; it is indexed in the database. `accrual_type` is a choice among Regular, Repayment, Disbursement, Credit Adjustment, Debit Adjustment, Refund. `base_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `rate_of_interest` is a decimal number; it is filled from the linked-record path `.rate_of_interest`. `interest_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `additional_interest_amount` is a money amount in the company's default currency (`Company:company:default_currency`).

**Edge cases**

- The rate field declares a fetch path that starts with a dot and names no linked record, so the rate has to be set by the creating code.

**Open questions**

- The effect of a fetch path with no linked field on the rate field depends on the framework and was not established.

**Evidence** [loan_interest_accrual.json L61–73](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L61-L73) `<module>`; [loan_interest_accrual.json L137–152](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L137-L152) `<module>`; [loan_interest_accrual.json L169–200](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L169-L200) `<module>`; [loan_interest_accrual.json L215–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L215-L220) `<module>`; [loan_interest_accrual.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L38-L38) `LoanInterestAccrual`

---

<a id="l-accrual-037"></a>

### L-ACCRUAL-037 · Loan Interest Accrual: process, voucher and status references

`data-model` · trigger `validate` · applies to Loan Interest Accrual · confidence high

These fields link an accrual to the run that created it, to the demand concerned, to the Journal Entries raised for normal and additional interest, and to the consolidated accounting voucher. The import and ledger-reversal flags are set by the system. `process_loan_interest_accrual` is a link to Process Loan Interest Accrual. `loan_demand` is a link to Loan Demand; it is indexed in the database. `normal_interest_journal_entry` is a link to Journal Entry. `additional_interest_suspense_entry` is a link to Journal Entry. `is_imported` is a yes/no checkbox; it is read-only, unchecked by default. `is_gl_cancelled` is a yes/no checkbox; it is read-only, hidden, unchecked by default. `process_loan_accounting_voucher` is a link to Process Loan Accounting; it is read-only, not carried over when the record is copied or amended. `amended_from` is a link to Loan Interest Accrual; it is read-only, not carried over when the record is copied or amended.

**Evidence** [loan_interest_accrual.json L74–82](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L74-L82) `<module>`; [loan_interest_accrual.json L127–132](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L127-L132) `<module>`; [loan_interest_accrual.json L201–207](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L201-L207) `<module>`; [loan_interest_accrual.json L271–282](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L271-L282) `<module>`; [loan_interest_accrual.json L290–312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.json#L290-L312) `<module>`; [loan_interest_accrual.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L38-L38) `LoanInterestAccrual`

---

<a id="l-accrual-038"></a>

### L-ACCRUAL-038 · Loan NPA Log: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan NPA Log · confidence high

Loan NPA Log is a stand-alone record (not submittable and not a child table) that logs one change of the non-performing asset state of a loan. It may be renamed (`allow_rename`) and is sorted by last modification, newest first. The definition sets no naming rule and no change tracking.

**Open questions**

- The definition sets no naming rule, so record names follow the framework default.

**Evidence** [loan_npa_log.json L1–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.json#L1-L15) `<module>`; [loan_npa_log.json L52–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.json#L52-L78) `<module>`; [loan_npa_log.py L9–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.py#L9-L9) `LoanNPALog`

---

<a id="l-accrual-039"></a>

### L-ACCRUAL-039 · Loan NPA Log: permissions by role

`permission` · trigger `validate` · applies to Loan NPA Log · confidence high

Only the role System Manager appears in the permission table of Loan NPA Log, with create, read, write, delete, email, export, print, report and share. The fields are not read-only, so that role can create or edit log entries by hand.

**Evidence** [loan_npa_log.json L60–73](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.json#L60-L73) `<module>`; [loan_npa_log.py L9–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.py#L9-L9) `LoanNPALog`; [loan_npa_log.json L15–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.json#L15-L52) `<module>`

---

<a id="l-accrual-040"></a>

### L-ACCRUAL-040 · Loan NPA Log: fields

`data-model` · trigger `validate` · applies to Loan NPA Log · confidence high

A log entry states the loan, whether it was marked non-performing, whether the marking was manual, which event caused the entry, the date, and whether the entry has been delinked. None of the fields is mandatory. `loan` is a link to Loan; it is indexed in the database. `npa` is a yes/no checkbox; it is unchecked by default. `manual_npa` is a yes/no checkbox; it is unchecked by default. `event` is a short text. `npa_date` is a date. `delinked` is a yes/no checkbox; it is unchecked by default.

**Evidence** [loan_npa_log.json L16–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.json#L16-L51) `<module>`; [loan_npa_log.py L9–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.py#L9-L9) `LoanNPALog`

---

<a id="l-accrual-041"></a>

### L-ACCRUAL-041 · Loan Restructure: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Restructure · confidence high

Loan Restructure is a submittable document that changes the terms of a loan. New records are named by the pattern `LOAN-RES-.YYYY.-.#####`. Changes are tracked (`track_changes`), the document keeps a link to the one it amends, it opens in the List view and is sorted by last modification, newest first.

**Evidence** [loan_restructure.json L1–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L1-L85) `<module>`; [loan_restructure.json L548–602](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L548-L602) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-042"></a>

### L-ACCRUAL-042 · Loan Restructure: permissions by role

`permission` · trigger `validate` · applies to Loan Restructure · confidence high

On Loan Restructure the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus select and submit. The role Loan Reporter has only read, email, export, print and report. The table grants neither cancel nor amend to any role, so ordinary users cannot cancel a submitted restructure through role permissions.

**Evidence** [loan_restructure.json L558–595](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L558-L595) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-043"></a>

### L-ACCRUAL-043 · Loan Restructure: loan identification and dates

`data-model` · trigger `validate` · applies to Loan Restructure · confidence high

A Loan Restructure requires a loan and a restructure date and time. The party, company and product are copied from the loan. The restructure type is not mandatory and has no default in the definition. `loan` is a link to Loan; it is mandatory, indexed in the database. `loan_disbursement` is a link to Loan Disbursement. `applicant_type` is a choice among Employee, Member, Customer; it is read-only, hidden, filled from the linked-record path `loan.applicant_type`. `applicant` is a dynamic link whose target record type is taken from the field `applicant_type`; it is read-only, filled from the linked-record path `loan.applicant`. `company` is a link to Company; it is read-only, filled from the linked-record path `loan.company`. `loan_product` is a link to Loan Product; it is hidden, filled from the linked-record path `loan.loan_product`. `restructure_date` is a date and time; it is mandatory. `restructure_type` is a choice among Normal Restructure, Pre Payment, Advance Payment, Installment Skip. `repayment_start_date` is a date. `reason_for_restructure` is a multi-line text. `loan_repayment` is a link to Loan Repayment; it is read-only, indexed in the database. `amended_from` is a link to Loan Restructure; it is read-only, not carried over when the record is copied or amended.

**Evidence** [loan_restructure.json L86–112](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L86-L112) `<module>`; [loan_restructure.json L117–133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L117-L133) `<module>`; [loan_restructure.json L146–150](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L146-L150) `<module>`; [loan_restructure.json L209–215](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L209-L215) `<module>`; [loan_restructure.json L230–234](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L230-L234) `<module>`; [loan_restructure.json L249–256](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L249-L256) `<module>`; [loan_restructure.json L263–268](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L263-L268) `<module>`; [loan_restructure.json L482–495](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L482-L495) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-044"></a>

### L-ACCRUAL-044 · Loan Restructure: approval status

`state` · trigger `validate` · applies to Loan Restructure · confidence high

The approval status is a separate field from the document state. It is shown only on a submitted record and is one of the few values that may be changed after submission. `status` is a choice among Initiated, Approved, Rejected (a blank choice is also offered); it is shown only when `eval:doc.docstatus == 1`, changeable after submission.

**Porting notes**

- No other field of this document is flagged as changeable after submission.

**Evidence** [loan_restructure.json L283–290](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L283-L290) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-045"></a>

### L-ACCRUAL-045 · Loan Restructure: snapshot of the loan before restructuring

`data-model` · trigger `validate` · applies to Loan Restructure · confidence high

These fields keep the position of the loan as it was before restructuring, together with the resulting new loan amount. Most are copied from the loan and are read-only or hidden. The completed number of installments is editable on the form. `disbursed_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `new_loan_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `old_loan_amount` is a money amount; it is filled from the linked-record path `loan.loan_amount`. `old_rate_of_interest` is a percentage; it is read-only, filled from the linked-record path `loan.rate_of_interest`. `old_tenure` is a whole number; it is read-only. `old_emi` is a money amount; it is read-only, filled from the linked-record path `loan.monthly_repayment_amount`. `old_repayment_frequency` is a short text; it is filled from the linked-record path `loan.repayment_frequency`. `repayment_method` is a short text; it is hidden, filled from the linked-record path `loan.repayment_method`. `current_restructure_count` is a whole number; it is read-only, filled from the linked-record path `loan.loan_restructure_count`. `pre_restructure_dpd` is a whole number; it is read-only, filled from the linked-record path `loan.days_past_due`. `is_npa` is a yes/no checkbox; it is read-only, hidden, unchecked by default, filled from the linked-record path `loan.is_npa`. `total_amount_paid` is a money amount; it is hidden, filled from the linked-record path `loan.total_amount_paid`. `total_principal_paid` is a money amount; it is hidden, filled from the linked-record path `loan.total_principal_paid`. `completed_tenure` is a whole number.

**Evidence** [loan_restructure.json L139–145](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L139-L145) `<module>`; [loan_restructure.json L216–229](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L216-L229) `<module>`; [loan_restructure.json L242–248](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L242-L248) `<module>`; [loan_restructure.json L276–282](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L276-L282) `<module>`; [loan_restructure.json L291–297](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L291-L297) `<module>`; [loan_restructure.json L305–317](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L305-L317) `<module>`; [loan_restructure.json L424–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L424-L428) `<module>`; [loan_restructure.json L462–481](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L462-L481) `<module>`; [loan_restructure.json L496–501](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L496-L501) `<module>`; [loan_restructure.json L507–515](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L507-L515) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-046"></a>

### L-ACCRUAL-046 · Loan Restructure: new repayment terms

`data-model` · trigger `validate` · applies to Loan Restructure · confidence high

These are the terms chosen by the user for the restructured loan, including how overdue interest, penal interest and unaccrued interest are treated. Normal interest and unaccrued interest default to being added to the first installment, and penal interest defaults to being capitalized. `new_repayment_method` is a choice among Repay Fixed Amount per Period, Repay Over Number of Periods (a blank choice is also offered). `new_repayment_period_in_months` is a whole number. `new_monthly_repayment_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `new_rate_of_interest` is a percentage. `moratorium_end_date` is a date. `treatment_of_normal_interest` is a choice among Capitalize, Add To First EMI; it is defaulting to `Add To First EMI`. `treatment_of_penal_interest` is a choice among Capitalize, Carry Forward; it is defaulting to `Capitalize`. `unaccrued_interest_treatment` is a choice among Capitalize, Add To First EMI; it is defaulting to `Add To First EMI`.

**Evidence** [loan_restructure.json L156–177](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L156-L177) `<module>`; [loan_restructure.json L318–331](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L318-L331) `<module>`; [loan_restructure.json L455–461](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L455-L461) `<module>`; [loan_restructure.json L502–506](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L502-L506) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-047"></a>

### L-ACCRUAL-047 · Loan Restructure: overdue amounts, deposit adjustments and balances

`data-model` · trigger `validate` · applies to Loan Restructure · confidence high

These fields hold the amounts outstanding at the restructure date, the parts settled out of the security deposit, and the balances that remain. All are read-only on the form. `pending_principal_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `total_overdue_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `principal_overdue` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `interest_overdue` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `penalty_overdue` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `unaccrued_interest` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `available_security_deposit` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `principal_adjusted` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `adjusted_interest_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `adjusted_unaccrued_interest` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `balance_principal` is a money amount; it is read-only. `balance_interest_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `balance_penalty_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `balance_unaccrued_interest` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only.

**Evidence** [loan_restructure.json L188–208](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L188-L208) `<module>`; [loan_restructure.json L235–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L235-L241) `<module>`; [loan_restructure.json L269–275](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L269-L275) `<module>`; [loan_restructure.json L298–304](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L298-L304) `<module>`; [loan_restructure.json L345–351](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L345-L351) `<module>`; [loan_restructure.json L360–366](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L360-L366) `<module>`; [loan_restructure.json L371–377](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L371-L377) `<module>`; [loan_restructure.json L386–392](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L386-L392) `<module>`; [loan_restructure.json L401–407](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L401-L407) `<module>`; [loan_restructure.json L412–417](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L412-L417) `<module>`; [loan_restructure.json L435–441](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L435-L441) `<module>`; [loan_restructure.json L448–454](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L448-L454) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-048"></a>

### L-ACCRUAL-048 · Loan Restructure: waivers and restructure charges

`data-model` · trigger `validate` · applies to Loan Restructure · confidence high

The user enters the amounts of interest, penal interest and unaccrued interest to be waived, and reviews the charge rows. The restructure charges total is read-only. `interest_waiver_amount` is a money amount in the company's default currency (`Company:company:default_currency`). `penal_interest_waiver` is a money amount in the company's default currency (`Company:company:default_currency`). `unaccrued_interest_waiver` is a money amount in the company's default currency (`Company:company:default_currency`). `waive_off_restructure_charges` is a yes/no checkbox; it is unchecked by default. `restructure_charges` is a money amount; it is read-only. `loan_restructure_charges` is a child table of Loan Restructure Charges rows.

**Edge cases**

- The definition itself puts no upper or lower limit on any waiver amount.

**Evidence** [loan_restructure.json L182–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L182-L187) `<module>`; [loan_restructure.json L257–262](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L257-L262) `<module>`; [loan_restructure.json L418–423](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L418-L423) `<module>`; [loan_restructure.json L429–434](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L429-L434) `<module>`; [loan_restructure.json L442–447](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L442-L447) `<module>`; [loan_restructure.json L520–525](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L520-L525) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`

---

<a id="l-accrual-049"></a>

### L-ACCRUAL-049 · Loan Restructure: installment skip fields

`data-model` · trigger `validate` · applies to Loan Restructure · confidence high

The section for skipping installments, its table of skipped installments and the link to the originating skip request are shown only when the restructure type is Installment Skip (`restructure_type`). The section break itself carries the same display condition. `skipped_installments` is a child table of Loan Skipped Installment rows; it is shown only when `eval:doc.restructure_type == 'Installment Skip'`. `loan_installment_skip_request` is a link to Loan Installment Skip Request; it is read-only, shown only when `eval:doc.restructure_type == 'Installment Skip'`, not carried over when the record is copied or amended.

**Evidence** [loan_restructure.json L532–547](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L532-L547) `<module>`; [loan_restructure.py L25–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L25-L25) `LoanRestructure`; [loan_restructure.json L526–531](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L526-L531) `<module>`

---

<a id="l-accrual-050"></a>

### L-ACCRUAL-050 · Loan Restructure Charges: child table of restructure charges

`data-model` · trigger `validate` · applies to Loan Restructure Charges · confidence high

Loan Restructure Charges is a child table used as the charge rows of a Loan Restructure. It has no permissions of its own, so access follows the parent document. It is sorted by creation time.

**Evidence** [loan_restructure_charges.json L1–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_charges/loan_restructure_charges.json#L1-L18) `<module>`; [loan_restructure_charges.json L93–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_charges/loan_restructure_charges.json#L93-L110) `<module>`; [loan_restructure_charges.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_charges/loan_restructure_charges.py#L8-L8) `LoanRestructureCharges`

---

<a id="l-accrual-051"></a>

### L-ACCRUAL-051 · Loan Restructure Charges: row fields

`data-model` · trigger `validate` · applies to Loan Restructure Charges · confidence high

Each row is either an existing overdue charge or a new charge raised after restructuring, as told by the post-restructure flag. For existing charges the row carries the overdue amount, its treatment, the balance, the amount capitalized and the amount waived. For a post-restructure charge only the charge amount is entered, and it is then mandatory. `charge` is a link to Item. `is_post_restructure_charge` is a yes/no checkbox; it is unchecked by default. `charges_overdue` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only. `treatment_of_other_charges` is a choice among Capitalize, Carry Forward; it is defaulting to `Capitalize`, shown only when `eval:doc.is_post_restructure_charge==0`. `balance_charges` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only, shown only when `eval:doc.is_post_restructure_charge==0`. `capitalize_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is shown only when `eval:doc.is_post_restructure_charge==0`. `charges_waiver_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is read-only, shown only when `eval:doc.is_post_restructure_charge==0`. `restructure_charge_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is shown only when `eval:doc.is_post_restructure_charge==1`, mandatory when `eval:doc.is_post_restructure_charge==1`.

**Edge cases**

- The overdue amount column is not conditionally hidden, unlike the other columns for existing charges.

**Evidence** [loan_restructure_charges.json L19–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_charges/loan_restructure_charges.json#L19-L92) `<module>`; [loan_restructure_charges.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_charges/loan_restructure_charges.py#L8-L8) `LoanRestructureCharges`

---

<a id="l-accrual-052"></a>

### L-ACCRUAL-052 · Loan Restructure Limit Log: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Restructure Limit Log · confidence high

Loan Restructure Limit Log is a stand-alone record (not submittable and not a child table) holding the restructuring limit position of one branch and company on a date. The definition sets `in_create`, so users are not offered manual creation from the user interface. The list is titled by the field `branch`, opens in the List view and may be renamed.

**Open questions**

- The definition sets no naming rule, so record names follow the framework default.

**Evidence** [loan_restructure_limit_log.json L1–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.json#L1-L31) `<module>`; [loan_restructure_limit_log.json L135–185](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.json#L135-L185) `<module>`; [loan_restructure_limit_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.py#L8-L8) `LoanRestructureLimitLog`

---

<a id="l-accrual-053"></a>

### L-ACCRUAL-053 · Loan Restructure Limit Log: permissions by role

`permission` · trigger `validate` · applies to Loan Restructure Limit Log · confidence high

On Loan Restructure Limit Log the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus select. The role Loan Reporter has only read, email, export, print and report. No role has submit.

**Evidence** [loan_restructure_limit_log.json L144–179](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.json#L144-L179) `<module>`; [loan_restructure_limit_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.py#L8-L8) `LoanRestructureLimitLog`

---

<a id="l-accrual-054"></a>

### L-ACCRUAL-054 · Loan Restructure Limit Log: normal limit figures

`data-model` · trigger `validate` · applies to Loan Restructure Limit Log · confidence high

The first set of figures describes the restructuring limit computed over all running loans of the branch: the principal outstanding, the percentage allowed, the resulting limit and how much is used, in process and still available. No field is mandatory or read-only in the definition. `branch` is a link to Branch. `company` is a link to Company. `date` is a date. `principal_outstanding` is a money amount. `limit_percent` is a percentage. `limit_amount` is a money amount. `utilized_limit` is a money amount. `in_process_limit` is a money amount. `available_limit` is a money amount.

**Evidence** [loan_restructure_limit_log.json L32–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.json#L32-L81) `<module>`; [loan_restructure_limit_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.py#L8-L8) `LoanRestructureLimitLog`

---

<a id="l-accrual-055"></a>

### L-ACCRUAL-055 · Loan Restructure Limit Log: delinquent limit figures

`data-model` · trigger `validate` · applies to Loan Restructure Limit Log · confidence high

A second set of the same figures is kept for delinquent loans. No field is mandatory or read-only in the definition. `delinquent_principal_outstanding` is a money amount. `delinquent_limit_percent` is a percentage. `delinquent_limit_amount` is a money amount. `delinquent_utilized_limit` is a money amount. `delinquent_in_process_limit` is a money amount. `delinquent_available_limit` is a money amount.

**Evidence** [loan_restructure_limit_log.json L100–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.json#L100-L114) `<module>`; [loan_restructure_limit_log.json L119–134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.json#L119-L134) `<module>`; [loan_restructure_limit_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure_limit_log/loan_restructure_limit_log.py#L8-L8) `LoanRestructureLimitLog`

---

<a id="l-accrual-056"></a>

### L-ACCRUAL-056 · Loan Write Off: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Loan Write Off · confidence high

Loan Write Off is a submittable document that writes off the outstanding principal of a loan. New records are named by the pattern `LM-WO-.#####`. The definition sets `queue_in_background`, which asks the framework to run its submission in a background job where it supports this, and change tracking (`track_changes`). It keeps a link to the document it amends and is sorted by last modification, newest first.

**Porting notes**

- A re-implementation should expect submission to be asynchronous, so the caller cannot assume that ledger entries exist when the submit request returns.

**Evidence** [loan_write_off.json L1–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L1-L28) `<module>`; [loan_write_off.json L156–213](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L156-L213) `<module>`; [loan_write_off.py L21–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L21-L21) `LoanWriteOff`

---

<a id="l-accrual-057"></a>

### L-ACCRUAL-057 · Loan Write Off: permissions by role

`permission` · trigger `validate` · applies to Loan Write Off · confidence high

On Loan Write Off the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus submit, cancel and amend. The role Loan Reporter has only read, email, export, print and report.

**Evidence** [loan_write_off.json L166–205](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L166-L205) `<module>`; [loan_write_off.py L21–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L21-L21) `LoanWriteOff`

---

<a id="l-accrual-058"></a>

### L-ACCRUAL-058 · Loan Write Off: loan and party fields

`data-model` · trigger `validate` · applies to Loan Write Off · confidence high

A Loan Write Off requires the loan, the company, the posting date and the value date. The company, party, product and non-performing flag are copied from the loan. The posting date is pre-filled with the current date. `loan` is a link to Loan; it is mandatory, indexed in the database. `loan_disbursement` is a link to Loan Disbursement. `company` is a link to Company; it is mandatory, read-only, filled from the linked-record path `loan.company`. `applicant_type` is a choice among Employee, Member, Customer; it is read-only, filled from the linked-record path `loan.applicant_type`. `applicant` is a dynamic link whose target record type is taken from the field `applicant_type`; it is read-only, filled from the linked-record path `loan.applicant`. `loan_product` is a link to Loan Product; it is hidden, filled from the linked-record path `loan.loan_product`. `is_npa` is a yes/no checkbox; it is read-only, unchecked by default, filled from the linked-record path `loan.is_npa`. `posting_date` is a date; it is mandatory, defaulting to `Today`. `value_date` is a date; it is mandatory. `cost_center` is a link to Cost Center. `amended_from` is a link to Loan Write Off; it is read-only, not carried over when the record is copied or amended.

**Edge cases**

- The server overwrites the posting date with the current date during validation, so a date entered by the user is not kept.

**Evidence** [loan_write_off.json L29–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L29-L46) `<module>`; [loan_write_off.json L51–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L51-L77) `<module>`; [loan_write_off.json L84–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L84-L89) `<module>`; [loan_write_off.json L113–137](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L113-L137) `<module>`; [loan_write_off.json L144–155](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L144-L155) `<module>`; [loan_write_off.py L21–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L21-L21) `LoanWriteOff`; [loan_write_off.py L46–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L46-L48) `LoanWriteOff.validate`; [loan_write_off.py L50–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L50-L62) `LoanWriteOff.set_missing_values`

---

<a id="l-accrual-059"></a>

### L-ACCRUAL-059 · Loan Write Off: amount, account and settlement flag

`data-model` · trigger `validate` · applies to Loan Write Off · confidence high

The document requires a write-off amount. The expense account is optional in the definition, and a flag marks a write-off that results from a settlement. `write_off_amount` is a money amount in the company's default currency (`Company:company:default_currency`); it is mandatory. `write_off_account` is a link to Account. `is_settlement_write_off` is a yes/no checkbox; it is unchecked by default.

**Evidence** [loan_write_off.json L95–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L95-L108) `<module>`; [loan_write_off.json L138–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.json#L138-L143) `<module>`; [loan_write_off.py L21–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L21-L21) `LoanWriteOff`

---

<a id="l-accrual-060"></a>

### L-ACCRUAL-060 · Process Collection Dunning: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Process Collection Dunning · confidence high

Process Collection Dunning is a submittable document that represents one run of the collection dunning process. New records are named by the series pattern `PCD-.#####`. Changes are tracked (`track_changes`), it keeps a link to the document it amends and opens in the List view.

**Evidence** [process_collection_dunning.json L1–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.json#L1-L16) `<module>`; [process_collection_dunning.json L54–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.json#L54-L107) `<module>`; [process_collection_dunning.py L9–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L9-L9) `ProcessCollectionDunning`

---

<a id="l-accrual-061"></a>

### L-ACCRUAL-061 · Process Collection Dunning: permissions by role

`permission` · trigger `validate` · applies to Process Collection Dunning · confidence high

On Process Collection Dunning the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus submit and cancel. The role Loan Officer has only read, email, export, print and report. No role has amend.

**Evidence** [process_collection_dunning.json L64–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.json#L64-L101) `<module>`; [process_collection_dunning.py L9–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L9-L9) `ProcessCollectionDunning`

---

<a id="l-accrual-062"></a>

### L-ACCRUAL-062 · Process Collection Dunning: run filters

`data-model` · trigger `validate` · applies to Process Collection Dunning · confidence high

A dunning run needs only a posting date. The loan product, loan and company narrow the run and are optional. `posting_date` is a date; it is mandatory. `loan_product` is a link to Loan Product. `loan` is a link to Loan. `company` is a link to Company. `amended_from` is a link to Process Collection Dunning; it is read-only, not carried over when the record is copied or amended.

**Evidence** [process_collection_dunning.json L17–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.json#L17-L53) `<module>`; [process_collection_dunning.py L9–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_collection_dunning/process_collection_dunning.py#L9-L9) `ProcessCollectionDunning`

---

<a id="l-accrual-063"></a>

### L-ACCRUAL-063 · Process Loan Accounting: record type, naming and lifecycle flags

`naming` · trigger `validate` · applies to Process Loan Accounting · confidence high

Process Loan Accounting is a submittable voucher that posts the consolidated monthly ledger entries of a loan. Its name is built from the pattern `format:PLA-{month_end_date}-{#####}`, that is, the month end date followed by a running number. It may be renamed, keeps a link to the document it amends and is sorted by last modification, newest first.

**Evidence** [process_loan_accounting.json L1–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.json#L1-L22) `<module>`; [process_loan_accounting.json L108–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.json#L108-L148) `<module>`; [process_loan_accounting.py L40–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L40-L40) `ProcessLoanAccounting`

---

<a id="l-accrual-064"></a>

### L-ACCRUAL-064 · Process Loan Accounting: permissions by role

`permission` · trigger `validate` · applies to Process Loan Accounting · confidence high

On Process Loan Accounting the roles System Manager and Loan Manager each have create, read, write, delete, email, print, report, share and submit. Neither role has export, cancel or amend, and no other role has any access.

**Evidence** [process_loan_accounting.json L117–142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.json#L117-L142) `<module>`; [process_loan_accounting.py L40–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L40-L40) `ProcessLoanAccounting`

---

<a id="l-accrual-065"></a>

### L-ACCRUAL-065 · Process Loan Accounting: scope and dates

`data-model` · trigger `validate` · applies to Process Loan Accounting · confidence high

One voucher covers one loan of one company for one month. The posting date is the date on which the ledger entries are actually posted: it equals the month end date when that month is still open, and is otherwise a date in the current open period for a backdated correction. The adjustment flag marks a delta voucher for a month that had already been consolidated. `company` is a link to Company; it is mandatory. `loan` is a link to Loan; it is mandatory. `month_end_date` is a date; it is mandatory. `posting_date` is a date; it is mandatory. `period_start_date` is a date. `period_end_date` is a date. `is_adjustment` is a yes/no checkbox; it is unchecked by default. `amended_from` is a link to Process Loan Accounting; it is read-only, not carried over when the record is copied or amended.

**Open questions**

- The choice of posting date is made by the server code; this definition only states the intent in the field description.

**Evidence** [process_loan_accounting.json L23–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.json#L23-L54) `<module>`; [process_loan_accounting.json L59–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.json#L59-L75) `<module>`; [process_loan_accounting.json L99–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.json#L99-L107) `<module>`; [process_loan_accounting.py L40–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L40-L40) `ProcessLoanAccounting`

---

<a id="l-accrual-066"></a>

### L-ACCRUAL-066 · Process Loan Accounting: consolidation detail and reversal memory

`data-model` · trigger `validate` · applies to Process Loan Accounting · confidence high

The detail table lists what the voucher rolled up, one line per account and source type. The hidden field of reversed source documents is an internal list of cancelled source records whose reversal this voucher captured, so that cancelling the voucher reopens exactly those records. `consolidation_details` is a child table of Process Loan Accounting Detail rows; it is read-only. `reversed_source_docs` is a multi-line text; it is read-only, hidden, not carried over when the record is copied or amended.

**Evidence** [process_loan_accounting.json L81–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.json#L81-L98) `<module>`; [process_loan_accounting.py L40–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L40-L40) `ProcessLoanAccounting`

---

<a id="l-accrual-067"></a>

### L-ACCRUAL-067 · Process Loan Accounting Detail: child table of consolidated lines

`data-model` · trigger `validate` · applies to Process Loan Accounting Detail · confidence high

Process Loan Accounting Detail is a child table showing the lines that a Process Loan Accounting voucher consolidated. All its columns are read-only and it has no permissions of its own, so access follows the parent document.

**Evidence** [process_loan_accounting_detail.json L1–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting_detail/process_loan_accounting_detail.json#L1-L17) `<module>`; [process_loan_accounting_detail.json L85–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting_detail/process_loan_accounting_detail.json#L85-L98) `<module>`; [process_loan_accounting_detail.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting_detail/process_loan_accounting_detail.py#L7-L7) `ProcessLoanAccountingDetail`

---

<a id="l-accrual-068"></a>

### L-ACCRUAL-068 · Process Loan Accounting Detail: row fields

`data-model` · trigger `validate` · applies to Process Loan Accounting Detail · confidence high

Each line gives the kind of source record, the disbursement, the account, the summed debit and credit and the number of source records merged. The source record link is meant to be filled only when the line comes from a single record. `source_type` is a choice among Loan Interest Accrual, Loan Demand; it is read-only. `source_document` is a dynamic link whose target record type is taken from the field `source_type`; it is read-only. `loan_disbursement` is a link to Loan Disbursement; it is read-only. `account` is a link to Account; it is read-only. `debit` is a money amount; it is read-only. `credit` is a money amount; it is read-only. `source_doc_count` is a whole number; it is read-only.

**Evidence** [process_loan_accounting_detail.json L18–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting_detail/process_loan_accounting_detail.json#L18-L55) `<module>`; [process_loan_accounting_detail.json L60–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting_detail/process_loan_accounting_detail.json#L60-L84) `<module>`; [process_loan_accounting_detail.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting_detail/process_loan_accounting_detail.py#L7-L7) `ProcessLoanAccountingDetail`

---

<a id="l-accrual-069"></a>

### L-ACCRUAL-069 · Process Loan Classification: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Process Loan Classification · confidence high

Process Loan Classification is a submittable document that represents one run of days-past-due and asset classification. New records are named by the pattern `LM-ACC-.#####`. Changes are tracked (`track_changes`), it keeps a link to the document it amends and opens in the List view.

**Evidence** [process_loan_classification.json L1–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.json#L1-L19) `<module>`; [process_loan_classification.json L79–132](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.json#L79-L132) `<module>`; [process_loan_classification.py L10–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L10-L10) `ProcessLoanClassification`

---

<a id="l-accrual-070"></a>

### L-ACCRUAL-070 · Process Loan Classification: permissions by role

`permission` · trigger `validate` · applies to Process Loan Classification · confidence high

On Process Loan Classification the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus submit and cancel. The role Loan Reporter has only read, email, export, print and report. No role has amend.

**Evidence** [process_loan_classification.json L89–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.json#L89-L126) `<module>`; [process_loan_classification.py L10–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L10-L10) `ProcessLoanClassification`

---

<a id="l-accrual-071"></a>

### L-ACCRUAL-071 · Process Loan Classification: run filters and flags

`data-model` · trigger `validate` · applies to Process Loan Classification · confidence high

A classification run needs only a posting date. It can be narrowed to a product, a loan or a disbursement. The repayment reference and the backdated flag are set by the system. The force flag asks the run to write the days past due to the loan. `posting_date` is a date; it is mandatory. `loan_product` is a link to Loan Product. `loan` is a link to Loan. `loan_disbursement` is a link to Loan Disbursement; it is restricted by a link filter to disbursements whose `against_loan` equals the loan on this record. `payment_reference` is a link to Loan Repayment; it is read-only. `is_backdated` is a yes/no checkbox; it is read-only, unchecked by default. `force_update_dpd_in_loan` is a yes/no checkbox; it is unchecked by default. `amended_from` is a link to Process Loan Classification; it is read-only, not carried over when the record is copied or amended.

**Edge cases**

- The disbursement lookup offers only disbursements of the loan chosen on the run.

**Evidence** [process_loan_classification.json L20–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.json#L20-L78) `<module>`; [process_loan_classification.py L10–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.py#L10-L10) `ProcessLoanClassification`

---

<a id="l-accrual-072"></a>

### L-ACCRUAL-072 · Process Loan Demand: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Process Loan Demand · confidence high

Process Loan Demand is a submittable document that represents one run of demand generation. It may be renamed, keeps a link to the document it amends and is sorted by last modification, newest first. The definition sets no naming rule and no change tracking.

**Open questions**

- The definition sets no naming rule, so record names follow the framework default.

**Evidence** [process_loan_demand.json L1–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.json#L1-L15) `<module>`; [process_loan_demand.json L56–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.json#L56-L83) `<module>`; [process_loan_demand.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L14-L14) `ProcessLoanDemand`

---

<a id="l-accrual-073"></a>

### L-ACCRUAL-073 · Process Loan Demand: permissions by role

`permission` · trigger `validate` · applies to Process Loan Demand · confidence high

Only the role System Manager appears in the permission table of Process Loan Demand, with create, read, write, delete, email, export, print, report and share, plus submit. No role has cancel or amend.

**Evidence** [process_loan_demand.json L65–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.json#L65-L79) `<module>`; [process_loan_demand.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L14-L14) `ProcessLoanDemand`

---

<a id="l-accrual-074"></a>

### L-ACCRUAL-074 · Process Loan Demand: run filters

`data-model` · trigger `validate` · applies to Process Loan Demand · confidence high

A demand run needs only a posting date and can be narrowed to a product, a loan or a disbursement. `posting_date` is a date; it is mandatory. `loan_product` is a link to Loan Product. `loan` is a link to Loan. `loan_disbursement` is a link to Loan Disbursement. `amended_from` is a link to Process Loan Demand; it is read-only, not carried over when the record is copied or amended, indexed in the database.

**Evidence** [process_loan_demand.json L20–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.json#L20-L55) `<module>`; [process_loan_demand.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L14-L14) `ProcessLoanDemand`

---

<a id="l-accrual-075"></a>

### L-ACCRUAL-075 · Process Loan Interest Accrual: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Process Loan Interest Accrual · confidence high

Process Loan Interest Accrual is a submittable document that represents one run of interest accrual. New records are named by the pattern `LM-PLA-.#####`. Changes are tracked (`track_changes`), it keeps a link to the document it amends and is sorted by last modification, newest first.

**Evidence** [process_loan_interest_accrual.json L1–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.json#L1-L17) `<module>`; [process_loan_interest_accrual.json L67–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.json#L67-L121) `<module>`; [process_loan_interest_accrual.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L16-L16) `ProcessLoanInterestAccrual`

---

<a id="l-accrual-076"></a>

### L-ACCRUAL-076 · Process Loan Interest Accrual: permissions by role

`permission` · trigger `validate` · applies to Process Loan Interest Accrual · confidence high

On Process Loan Interest Accrual the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus submit and cancel. The role Loan Reporter has only read, email, export, print and report. No role has amend.

**Evidence** [process_loan_interest_accrual.json L77–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.json#L77-L114) `<module>`; [process_loan_interest_accrual.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L16-L16) `ProcessLoanInterestAccrual`

---

<a id="l-accrual-077"></a>

### L-ACCRUAL-077 · Process Loan Interest Accrual: run filters

`data-model` · trigger `validate` · applies to Process Loan Interest Accrual · confidence high

An accrual run needs only a posting date. It can be narrowed by product, loan, disbursement and company. The accrual type is hidden and read-only, so only code can set it. `posting_date` is a date; it is mandatory. `loan_product` is a link to Loan Product. `loan` is a link to Loan. `loan_disbursement` is a link to Loan Disbursement. `company` is a link to Company. `accrual_type` is a choice among Regular, Repayment, Disbursement, Credit Adjustment, Debit Adjustment, Refund; it is read-only, hidden. `amended_from` is a link to Process Loan Interest Accrual; it is read-only, not carried over when the record is copied or amended.

**Evidence** [process_loan_interest_accrual.json L18–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.json#L18-L66) `<module>`; [process_loan_interest_accrual.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L16-L16) `ProcessLoanInterestAccrual`

---

<a id="l-accrual-078"></a>

### L-ACCRUAL-078 · Process Loan Restructure Limit: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Process Loan Restructure Limit · confidence high

Process Loan Restructure Limit is a document flagged as submittable that represents one computation of the branch restructuring limits. It may be renamed, keeps a link to the document it amends and opens in the List view. The definition sets no naming rule and no change tracking.

**Open questions**

- The definition sets no naming rule, so record names follow the framework default.

**Evidence** [process_loan_restructure_limit.json L1–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.json#L1-L13) `<module>`; [process_loan_restructure_limit.json L28–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.json#L28-L75) `<module>`; [process_loan_restructure_limit.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L11-L11) `ProcessLoanRestructureLimit`

---

<a id="l-accrual-079"></a>

### L-ACCRUAL-079 · Process Loan Restructure Limit: permissions by role

`permission` · trigger `validate` · applies to Process Loan Restructure Limit · confidence high

On Process Loan Restructure Limit the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share. The role Loan Reporter has only read, email, export, print and report. Although the document is submittable and its computation runs on submission, the table grants submit, cancel and amend to no role.

**Edge cases**

- A user who holds only these roles cannot submit the document, so submission depends on an administrator or on code that bypasses permissions.

**Open questions**

- Whether a site adds the submit permission through customisation cannot be seen from this definition.

**Evidence** [process_loan_restructure_limit.json L37–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.json#L37-L70) `<module>`; [process_loan_restructure_limit.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L11-L11) `ProcessLoanRestructureLimit`

---

<a id="l-accrual-080"></a>

### L-ACCRUAL-080 · Process Loan Restructure Limit: fields

`data-model` · trigger `validate` · applies to Process Loan Restructure Limit · confidence high

The run has a posting date, which is not mandatory. `posting_date` is a date. `amended_from` is a link to Process Loan Restructure Limit; it is read-only, not carried over when the record is copied or amended.

**Evidence** [process_loan_restructure_limit.json L14–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.json#L14-L27) `<module>`; [process_loan_restructure_limit.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L11-L11) `ProcessLoanRestructureLimit`

---

<a id="l-accrual-081"></a>

### L-ACCRUAL-081 · Process Loan Security Shortfall: record type, naming and lifecycle flags

`data-model` · trigger `validate` · applies to Process Loan Security Shortfall · confidence high

Process Loan Security Shortfall is a submittable document that represents one run of the security shortfall check. New records are named by the pattern `LM-PLS-.#####`. Changes are tracked (`track_changes`), it keeps a link to the document it amends and is sorted by last modification, newest first.

**Evidence** [process_loan_security_shortfall.json L1–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.json#L1-L14) `<module>`; [process_loan_security_shortfall.json L44–96](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.json#L44-L96) `<module>`; [process_loan_security_shortfall.py L18–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L18-L18) `ProcessLoanSecurityShortfall`

---

<a id="l-accrual-082"></a>

### L-ACCRUAL-082 · Process Loan Security Shortfall: permissions by role

`permission` · trigger `validate` · applies to Process Loan Security Shortfall · confidence high

On Process Loan Security Shortfall the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share, plus select and submit. The role Loan Reporter has only read, email, export, print and report. No role has cancel or amend.

**Evidence** [process_loan_security_shortfall.json L52–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.json#L52-L89) `<module>`; [process_loan_security_shortfall.py L18–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L18-L18) `ProcessLoanSecurityShortfall`

---

<a id="l-accrual-083"></a>

### L-ACCRUAL-083 · Process Loan Security Shortfall: fields

`data-model` · trigger `validate` · applies to Process Loan Security Shortfall · confidence high

A shortfall run records the time of the check. The borrower and loan fields are optional. `update_time` is a date and time; it is mandatory, read-only. `applicant_borrower` is a link to Customer. `loan` is a link to Loan. `amended_from` is a link to Process Loan Security Shortfall; it is read-only, not carried over when the record is copied or amended.

**Edge cases**

- The update time is mandatory and read-only, so it must be supplied by code or by the form script.

**Evidence** [process_loan_security_shortfall.json L15–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.json#L15-L43) `<module>`; [process_loan_security_shortfall.py L18–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L18-L18) `ProcessLoanSecurityShortfall`

---

<a id="l-accrual-084"></a>

### L-ACCRUAL-084 · Process Loan Statement of Accounts: record type, naming and lifecycle flags

`naming` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

Process Loan Statement of Accounts is a saved configuration record (not submittable, not a settings singleton) for producing and e-mailing loan statements. The user types the record name (`autoname` is `Prompt`). It may be renamed, changes are tracked (`track_changes`), and the list is sorted by creation time, newest first.

**Evidence** [process_loan_statement_of_accounts.json L1–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L1-L48) `<module>`; [process_loan_statement_of_accounts.json L266–313](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L266-L313) `<module>`; [process_loan_statement_of_accounts.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L22-L22) `ProcessLoanStatementofAccounts`

---

<a id="l-accrual-085"></a>

### L-ACCRUAL-085 · Process Loan Statement of Accounts: permissions by role

`permission` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

On Process Loan Statement of Accounts the roles System Manager and Loan Manager each have create, read, write, delete, email, export, print, report and share. The role Loan Reporter has only read, email, export, print and report.

**Evidence** [process_loan_statement_of_accounts.json L274–307](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L274-L307) `<module>`; [process_loan_statement_of_accounts.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L22-L22) `ProcessLoanStatementofAccounts`

---

<a id="l-accrual-086"></a>

### L-ACCRUAL-086 · Process Loan Statement of Accounts: report, filter and grouping fields

`data-model` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

The report is fixed to the loan statement of account. The company is mandatory. The from and to dates are shown and required only when automatic e-mail is switched off. `report` is a choice among Loan Statement of Account; it is mandatory, read-only, defaulting to `Loan Statement of Account`. `company` is a link to Company; it is mandatory. `from_date` is a date; it is shown only when `eval:!doc.enable_auto_email`, mandatory when `eval:!doc.enable_auto_email`. `to_date` is a date; it is shown only when `eval:!doc.enable_auto_email`, mandatory when `eval:!doc.enable_auto_email`. `loan_product` is a link to Loan Product. `group_by` is a choice among Detailed, Grouped; it is defaulting to `Detailed`.

**Evidence** [process_loan_statement_of_accounts.json L49–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L49-L57) `<module>`; [process_loan_statement_of_accounts.json L63–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L63-L83) `<module>`; [process_loan_statement_of_accounts.json L88–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L88-L101) `<module>`; [process_loan_statement_of_accounts.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L22-L22) `ProcessLoanStatementofAccounts`

---

<a id="l-accrual-087"></a>

### L-ACCRUAL-087 · Process Loan Statement of Accounts: applicant selection

`data-model` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

The user chooses the applicant type, optionally a way of collecting applicants, and the list of applicants. The fetch button appears only once a collection method is chosen, and at least one applicant row is required. `applicant_type` is a choice among Customer, Employee; it is mandatory, defaulting to `Customer`. `collection_based_on` is a choice among Loan Product, All Loans (a blank choice is also offered). `fetch_applicants` is a button; it is shown only when `eval:doc.collection_based_on`. `applicants` is a child table of Process Loan Statement of Accounts Applicant rows; it is mandatory.

**Evidence** [process_loan_statement_of_accounts.json L107–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L107-L120) `<module>`; [process_loan_statement_of_accounts.json L125–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L125-L139) `<module>`; [process_loan_statement_of_accounts.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L22-L22) `ProcessLoanStatementofAccounts`

---

<a id="l-accrual-088"></a>

### L-ACCRUAL-088 · Process Loan Statement of Accounts: print layout

`data-model` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

These fields control the printed statement: letter head, page orientation, terms text and a page break option that is on by default. `letter_head` is a link to Letter Head. `orientation` is a choice among Portrait, Landscape; it is defaulting to `Portrait`. `terms_and_conditions` is a link to Terms and Conditions. `include_break` is a yes/no checkbox; it is defaulting to `1`.

**Evidence** [process_loan_statement_of_accounts.json L145–157](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L145-L157) `<module>`; [process_loan_statement_of_accounts.json L162–173](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L162-L173) `<module>`; [process_loan_statement_of_accounts.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L22-L22) `ProcessLoanStatementofAccounts`

---

<a id="l-accrual-089"></a>

### L-ACCRUAL-089 · Process Loan Statement of Accounts: e-mail and schedule

`data-model` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

These fields configure automatic sending. The schedule section is shown only when automatic e-mail is enabled. The frequency defaults to monthly, the number of months of history included in each statement defaults to 12, and the schedule start date defaults to the current date. The subject, body and file name accept template tags that can use the document and the applicant row. `enable_auto_email` is a yes/no checkbox; it is unchecked by default. `sender` is a link to Email Account. `cc_to` is a multi-select child table of Process Statement Of Accounts CC rows. `frequency` is a choice among Daily, Weekly, Biweekly, Monthly, Quarterly; it is defaulting to `Monthly`. `filter_duration` is a whole number; it is defaulting to `12`. `start_date` is a date; it is defaulting to `Today`. `pdf_name` is a short text. `subject` is a short text. `body` is a rich text. `help_text` is a display-only HTML block.

**Evidence** [process_loan_statement_of_accounts.json L179–190](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L179-L190) `<module>`; [process_loan_statement_of_accounts.json L195–200](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L195-L200) `<module>`; [process_loan_statement_of_accounts.json L207–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L207-L220) `<module>`; [process_loan_statement_of_accounts.json L225–230](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L225-L230) `<module>`; [process_loan_statement_of_accounts.json L236–245](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L236-L245) `<module>`; [process_loan_statement_of_accounts.json L250–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L250-L254) `<module>`; [process_loan_statement_of_accounts.json L260–265](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L260-L265) `<module>`; [process_loan_statement_of_accounts.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L22-L22) `ProcessLoanStatementofAccounts`

---

<a id="l-accrual-090"></a>

### L-ACCRUAL-090 · Process Loan Statement of Accounts Applicant: child table of statement applicants

`data-model` · trigger `validate` · applies to Process Loan Statement of Accounts Applicant · confidence high

Process Loan Statement of Accounts Applicant is a child table listing the applicants who receive a statement. It has no permissions of its own, so access follows the parent record.

**Evidence** [process_loan_statement_of_accounts_applicant.json L1–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts_applicant/process_loan_statement_of_accounts_applicant.json#L1-L14) `<module>`; [process_loan_statement_of_accounts_applicant.json L48–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts_applicant/process_loan_statement_of_accounts_applicant.json#L48-L62) `<module>`; [process_loan_statement_of_accounts_applicant.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts_applicant/process_loan_statement_of_accounts_applicant.py#L8-L8) `ProcessLoanStatementofAccountsApplicant`

---

<a id="l-accrual-091"></a>

### L-ACCRUAL-091 · Process Loan Statement of Accounts Applicant: row fields

`data-model` · trigger `validate` · applies to Process Loan Statement of Accounts Applicant · confidence high

Each row requires the applicant type and the applicant. The name is read-only and the e-mail address may be edited. `applicant_type` is a choice among Customer, Employee; it is mandatory. `applicant` is a dynamic link whose target record type is taken from the field `applicant_type`; it is mandatory. `applicant_name` is a short text; it is read-only. `email` is a short text.

**Evidence** [process_loan_statement_of_accounts_applicant.json L15–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts_applicant/process_loan_statement_of_accounts_applicant.json#L15-L47) `<module>`; [process_loan_statement_of_accounts_applicant.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts_applicant/process_loan_statement_of_accounts_applicant.py#L8-L8) `ProcessLoanStatementofAccountsApplicant`

---

<a id="l-accrual-092"></a>

### L-ACCRUAL-092 · Accounting ledger shortcut and hidden company on demand, accrual and write-off forms

`report` · trigger `client` · applies to Loan Demand, Loan Interest Accrual, Loan Write Off · confidence high

On each refresh of a Loan Demand, Loan Interest Accrual or Loan Write Off form, the browser reads the setting `enable_loan_accounting` of the company on the record. When that setting is on and the document is submitted or cancelled (`docstatus` above zero), an Accounting Ledger button is added under the View group. The button opens the General Ledger report filtered to this voucher number and company, using one date as both the start and end date, grouped by voucher (consolidated), and including cancelled entries only when the document is cancelled. The same refresh handler also hides the company through the ERP helper `hide_company`.

**Conditions**

- The company of the record has `enable_loan_accounting` switched on.
- The document status is greater than 0.

**Steps**

1. Take the accrual date (`accrual_date`) if the record has one.
2. Otherwise take the posting date (`posting_date`) converted to a year-month-day string.
3. Otherwise take the demand date (`demand_date`).

**Settings**

- Company `enable_loan_accounting`: when off, no ledger button is shown.

**Porting notes**

- The button exists only in the browser; the report itself applies its own permissions.
- The call that hides the company runs on every refresh regardless of the accounting setting.

**Evidence** [loan_common.js L6–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/loan_common.js#L6-L29) `<module>`; [loan_demand.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.js#L4-L4) `<module>`; [loan_interest_accrual.js L4–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.js#L4-L10) `<module>`; [loan_write_off.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.js#L4-L4) `<module>`

---

<a id="l-accrual-093"></a>

### L-ACCRUAL-093 · Loan Adjustment form: loan, disbursement and payment account pickers

`validation` · trigger `client` · applies to Loan Adjustment · confidence high

On the Loan Adjustment form, the loan picker offers only submitted loans whose status is neither Closed nor Draft, so loans in other statuses, including settled or written-off ones, remain selectable. The payment account picker offers only accounts that are not group accounts and not disabled, without restricting them to the company of the loan. When the loan is changed, the disbursement picker is limited to disbursements made against that loan (`against_loan`); when the loan is cleared, the disbursement picker is left unfiltered.

**Conditions**

- The loan filter and the payment account filter are installed when the form loads.
- The disbursement filter is installed only when the loan field is changed, not when an existing record is opened.

**Edge cases**

- The disbursement picker does not filter on the document status of the disbursement.
- These are picker filters only; a value set through the programming interface is not checked by them.

**Evidence** [loan_adjustment.js L4–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.js#L4-L23) `<module>`; [loan_adjustment.js L25–45](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.js#L25-L45) `<module>`

---

<a id="l-accrual-094"></a>

### L-ACCRUAL-094 · Loan Balance Adjustment form: ledger button

`report` · trigger `client` · applies to Loan Balance Adjustment · confidence high

When a submitted Loan Balance Adjustment is shown (`docstatus` equal to 1), the form adds an Accounting Ledger button under the View group. It opens the General Ledger report filtered to the voucher number of this document and its company, with both the start and end date set to the posting date (`posting_date`) in year-month-day form.

**Conditions**

- The document is submitted; drafts and cancelled documents get no button.

**Evidence** [loan_balance_adjustment.js L4–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.js#L4-L19) `<module>`

---

<a id="l-accrual-095"></a>

### L-ACCRUAL-095 · Loan Restructure form: cancel-all exclusions and field enabling

`state` · trigger `client` · applies to Loan Restructure · confidence high

On every refresh the Loan Restructure form enables or disables the repayment term inputs and registers that the record types Loan Balance Adjustment, Loan Repayment, Loan Repayment Schedule and Process Loan Classification are to be skipped by the framework step that offers to cancel all linked documents. The new monthly repayment amount (`new_monthly_repayment_amount`) is editable only when the new repayment method is Repay Fixed Amount per Period. The new number of months (`new_repayment_period_in_months`) is editable only when the method is Repay Over Number of Periods. The enabling is re-evaluated whenever the method (`new_repayment_method`) changes.

**Edge cases**

- With a blank repayment method both inputs are disabled.

**Porting notes**

- The exclusion list affects only the cancel-all dialogue in the browser; it does not by itself cancel or protect those documents.

**Evidence** [loan_restructure.js L4–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L4-L13) `<module>`; [loan_restructure.js L35–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L35-L38) `<module>`

---

<a id="l-accrual-096"></a>

### L-ACCRUAL-096 · Loan Restructure form: live fetch of overdue amounts and completed tenure

`defaulting` · trigger `client` · applies to Loan Restructure · confidence high

When the loan or the restructure date (`restructure_date`) is changed and both are filled, the form asks the server method `calculate_amounts` for the position of the loan on that date, with an empty payment type, and copies the answer into the form. It copies the pending principal, the total payable amount into the total overdue amount, the payable principal into the principal overdue, the interest, the penalty, the total charges payable, the unaccrued interest and the available security deposit. Changing the loan also calls the server method `set_completed_tenure` and writes its result to `completed_tenure`.

**Conditions**

- The overdue amounts are fetched only when both the loan and the restructure date have values.
- The completed tenure call runs on every change of the loan field, including when it is cleared.

**Steps**

1. Set `pending_principal_amount` from the returned `pending_principal_amount`.
2. Set `total_overdue_amount` from the returned `payable_amount`.
3. Set `principal_overdue` from the returned `payable_principal_amount`.
4. Set `interest_overdue` from the returned `interest_amount`.
5. Set `penalty_overdue` from the returned `penalty_amount`.
6. Set `charges_overdue` from the returned `total_charges_payable`.
7. Set `unaccrued_interest` and `available_security_deposit` from the values of the same names.

**Edge cases**

- The form writes the total charges to a field called `charges_overdue`, but the Loan Restructure definition has no field of that name (it exists only on the charge child rows), so that value is not stored on the restructure itself.
- The form does not pass the chosen disbursement to the amounts calculation, while the server validation does pass it, so for a multi-disbursement loan the preview can differ from the saved figures.
- The server also adds the unbooked interest to the unaccrued interest and floors the result at zero, which the form preview does not do.

**Porting notes**

- These values are a preview. The server validation recalculates amounts and tenure, so a re-implementation must not trust the figures sent by the browser.

**Evidence** [loan_restructure.js L15–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L15-L33) `<module>`; [loan_restructure.js L40–60](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L40-L60) `<module>`; [loan_restructure.py L225–237](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L225-L237) `LoanRestructure.set_completed_tenure`; [loan_restructure.py L99–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L99-L103) `LoanRestructure.validate`; [loan_restructure.py L401–423](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L401-L423) `LoanRestructure.update_overdue_amounts`

---

<a id="l-accrual-097"></a>

### L-ACCRUAL-097 · Loan Restructure list: status indicator

`state` · trigger `client` · applies to Loan Restructure · confidence high

In the list of Loan Restructure records, each row shows its approval status (`status`) as a coloured indicator, with colours defined for the values Draft (red), Rejected (red), Initiated (blue) and Approved (green). Clicking the indicator filters the list to records with the same value of `status`. The indicator is based on the approval status field, not on the document state.

**Edge cases**

- The status field offers no Draft choice, so the Draft colour is not reached through that field, and a record whose status is still blank has no colour defined.

**Evidence** [loan_restructure_list.js L4–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure_list.js#L4-L14) `<module>`; [loan_restructure.json L283–290](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.json#L283-L290) `<module>`

---

<a id="l-accrual-098"></a>

### L-ACCRUAL-098 · Loan Write Off form: expense account picker

`validation` · trigger `client` · applies to Loan Write Off · confidence high

On the Loan Write Off form, the picker for the write off account (`write_off_account`) offers only accounts that belong to the company of the document, have the root type Expense and are not group accounts. The filter is installed on each refresh.

**Edge cases**

- This is a picker filter in the browser; it does not by itself reject another account set by code.

**Evidence** [loan_write_off.js L13–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.js#L13-L23) `<module>`

---

<a id="l-accrual-099"></a>

### L-ACCRUAL-099 · Loan Write Off form: pending principal hint

`calculation` · trigger `client` · applies to Loan Write Off · confidence high

While a Loan Write Off is a draft and a loan is chosen, the form reads four totals from the Loan and shows the resulting pending principal as the help text under the write off amount (`write_off_amount`). The figure is the total payment less the total interest payable, less the total principal paid and less the amount already written off, rounded to 2 decimals. It is shown for information only: the form does not fill or check the amount. It is refreshed when the form loads and when the loan changes.

**Conditions**

- A loan is selected.
- The document status is 0 (draft).

**Refused when**

- The cited server check refuses the write off when the write off amount differs from the pending principal; the user is shown both amounts. The form hint itself refuses nothing.

**Edge cases**

- The hint can differ from the figure the server enforces: the server helper `get_pending_principal_amount` also applies the debit and credit adjustment totals, does not subtract `written_off_amount` in any of its branches, treats Line of Credit disbursements and other loan statuses differently, and the figure compared by the server is rounded to the site currency precision.

**Porting notes**

- A re-implementation should show the same figure that the server validation uses; the two differ in this code.

**Formula**

hint = round(total_payment - total_interest_payable - total_principal_paid - written_off_amount, 2)

**Evidence** [loan_write_off.js L7–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.js#L7-L12) `<module>`; [loan_write_off.js L24–36](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.js#L24-L36) `<module>`; [loan_repayment.py L2907–2943](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2943) `get_pending_principal_amount`; [loan_write_off.py L64–96](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.py#L64-L96) `LoanWriteOff.validate_write_off_amount`

---

<a id="l-accrual-100"></a>

### L-ACCRUAL-100 · Process Loan Accounting form: ledger button

`report` · trigger `client` · applies to Process Loan Accounting · confidence high

On a submitted or cancelled Process Loan Accounting voucher (`docstatus` greater than 0), the form adds a Ledger button under the View group. It opens the General Ledger report filtered to this voucher number and company, with the posting date (`posting_date`) as both start and end date, grouped by voucher (consolidated), ignoring prepared reports, and showing cancelled entries only when the voucher is cancelled (`docstatus` equal to 2).

**Conditions**

- The voucher is submitted or cancelled; drafts have no button.

**Evidence** [process_loan_accounting.js L4–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.js#L4-L25) `<module>`

---

<a id="l-accrual-101"></a>

### L-ACCRUAL-101 · Process run forms: loan picker filter

`validation` · trigger `client` · applies to Process Loan Classification, Process Loan Demand, Process Loan Interest Accrual · confidence high

On the classification, demand and interest accrual run forms, the loan picker offers only submitted loans whose status is not Closed, Draft, Settled or Written Off. Choosing a loan product (`loan_product`) narrows the picker to loans of that product. On the interest accrual run form, choosing a company also narrows it to loans of that company.

**Conditions**

- The base filter is installed when the form loads.

**Edge cases**

- The product and company conditions are added to a filter object shared by the whole form script and are never removed. Clearing the product or company therefore leaves the old restriction in force until the page is reloaded, and it can carry over to another record of the same type opened in the same session.

**Porting notes**

- A re-implementation should build the filter from the current field values each time. These filters exist only in the browser and do not validate the value that is saved.

**Evidence** [process_loan_classification.js L9–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.js#L9-L39) `<module>`; [process_loan_demand.js L9–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.js#L9-L39) `<module>`; [process_loan_interest_accrual.js L10–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.js#L10-L42) `<module>`; [process_loan_interest_accrual.js L51–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.js#L51-L59) `<module>`

---

<a id="l-accrual-102"></a>

### L-ACCRUAL-102 · Process run forms: disbursement picker and loan back-fill

`defaulting` · trigger `client` · applies to Process Loan Classification, Process Loan Demand, Process Loan Interest Accrual · confidence high

On the classification, demand and interest accrual run forms, changing the loan limits the disbursement picker to disbursements against that loan (`against_loan`), and clearing the loan removes the limit. On the classification and demand run forms only, changing the disbursement (`loan_disbursement`) reads the loan of that disbursement and writes it into the loan field. The interest accrual run form does not back-fill the loan.

**Edge cases**

- The back-fill handler does not first check that a disbursement value is present, so clearing the disbursement still performs the lookup; what the loan field then receives depends on the framework.
- The disbursement picker does not filter on the document status of the disbursement.

**Open questions**

- Which value the lookup returns when the disbursement is cleared was not established from this code.

**Evidence** [process_loan_classification.js L40–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_classification/process_loan_classification.js#L40-L55) `<module>`; [process_loan_demand.js L40–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.js#L40-L55) `<module>`; [process_loan_interest_accrual.js L43–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.js#L43-L50) `<module>`

---

<a id="l-accrual-103"></a>

### L-ACCRUAL-103 · Security shortfall run: update time defaults to now

`defaulting` · trigger `client` · applies to Process Loan Security Shortfall · confidence high

When a Process Loan Security Shortfall form is loaded, the browser sets the update time (`update_time`) to the current date and time. The handler has no condition on the record being new, so it also runs when an existing record is opened. The server separately attaches its own current time to the data sent with the form when it loads.

**Edge cases**

- Opening a saved or submitted run attempts to overwrite its stored update time on screen; the field is not saved unless the framework allows saving the record again.

**Open questions**

- Whether the framework marks a submitted record as changed by this assignment was not established.

**Evidence** [process_loan_security_shortfall.js L4–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.js#L4-L8) `<module>`; [process_loan_security_shortfall.py L33–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L33-L34) `ProcessLoanSecurityShortfall.onload`

---

<a id="l-accrual-104"></a>

### L-ACCRUAL-104 · Statement run form: Send Emails and Download buttons

`integration` · trigger `client` · applies to Process Loan Statement of Accounts · confidence high

A saved Process Loan Statement of Accounts form offers two buttons. Send Emails calls the server method `send_emails` with the record name and reports either that e-mails were queued or, when the answer is empty, that there are no records for the settings. Download first requests the server method `download_statements` for the record and, only when the reply is not empty, sends the browser to the same address to fetch the file.

**Conditions**

- The record has been saved at least once; new records show no buttons.
- The form has no unsaved changes when either button is pressed.

**Refused when**

- Pressing Send Emails on a form with unsaved changes is refused and the user is told to save first.
- Pressing Download on a form with unsaved changes is refused and the user is told to save first.

**Porting notes**

- The download request is made twice, once to test for content and once to deliver the file, so the statements are generated twice.

**Evidence** [process_loan_statement_of_accounts.js L5–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.js#L5-L43) `<module>`

---

<a id="l-accrual-105"></a>

### L-ACCRUAL-105 · Statement run form: default period, product filter and collection label

`defaulting` · trigger `client` · applies to Process Loan Statement of Accounts · confidence high

When a new Process Loan Statement of Accounts form is loaded, the from date (`from_date`) is set to 12 months before today and the to date (`to_date`) to today. The loan product picker is limited to products of the company on the record. The label of the collection method field (`collection_based_on`) is reworded to name the chosen applicant type, falling back to the generic word applicant when none is chosen. Changing the applicant type (`applicant_type`) empties the applicant list and rewords the label.

**Conditions**

- The two dates are preset only for records that have not yet been saved.

**Edge cases**

- The preset dates are written even though the date fields are hidden when automatic e-mail is enabled.
- Records created through the programming interface receive no such preset.

**Evidence** [process_loan_statement_of_accounts.js L45–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.js#L45-L64) `<module>`; [process_loan_statement_of_accounts.json L71–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L71-L77) `<module>`; [process_loan_statement_of_accounts.json L88–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.json#L88-L94) `<module>`

---

<a id="l-accrual-106"></a>

### L-ACCRUAL-106 · Statement run form: fetch applicants

`automation` · trigger `client` · applies to Process Loan Statement of Accounts · confidence high

The fetch applicants button asks the server method `fetch_applicants` for applicants matching the company, applicant type, collection method and loan product on the record. When at least one is returned, the current applicant rows are replaced by one row per result, carrying the applicant type, applicant, name and e-mail address. The rows are only placed in the form and must still be saved.

**Conditions**

- A collection method (`collection_based_on`) has been chosen.

**Refused when**

- Without a collection method the action is refused and the user is asked to choose one.
- When the server returns no applicants the user is told that none were found, and the existing rows are left unchanged.

**Evidence** [process_loan_statement_of_accounts.js L66–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.js#L66-L97) `<module>`

---

<a id="l-accrual-107"></a>

### L-ACCRUAL-107 · Statement run form: fill applicant name and e-mail

`defaulting` · trigger `client` · applies to Process Loan Statement of Accounts Applicant · confidence high

When the applicant is chosen in a statement applicant row and both the applicant type and the applicant are filled, the form asks the server method `get_applicant_details` and copies the returned name (`applicant_name`) and e-mail address into the row, replacing what was there. When either value is missing, nothing happens.

**Conditions**

- Both `applicant_type` and `applicant` are filled.
- The server returns a result.

**Evidence** [process_loan_statement_of_accounts.js L99–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.js#L99-L119) `<module>`

---

<a id="l-accrual-108"></a>

### L-ACCRUAL-108 · Day count conventions treated as thirty-day months

`calculation` · trigger `called-by:get_interest_days` · applies to Loan Interest Accrual, Company · confidence high

Two values of the company setting for the interest day count convention (`interest_day_count_convention`) are treated as thirty-day-month conventions: 30/360 and 30/365. A company is using thirty-day months when its setting is one of these two. The year divisor is chosen independently: 365 for Actual/365 and 30/365, 360 for Actual/360 and 30/360, and for any other value, including a blank one, the actual number of days in the year of the posting date.

**Settings**

- Company `interest_day_count_convention`: selects both the way days are counted and the year divisor.

**Evidence** [loan_interest_accrual.py L35–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L35-L35) `<module>`; [loan_interest_accrual.py L1233–1240](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1233-L1240) `get_year_divisor`; [loan_interest_accrual.py L1243–1247](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1243-L1247) `is_thirty_day_convention`

---

<a id="l-accrual-109"></a>

### L-ACCRUAL-109 · Sources covered by monthly ledger consolidation

`posting` · trigger `called-by:ProcessLoanAccounting.build_consolidated_gl` · applies to Process Loan Accounting, Loan Interest Accrual, Loan Demand · confidence high

Monthly consolidation covers exactly two record types: Loan Interest Accrual and Loan Demand. When loans with pending entries are looked for, accruals are placed in a period by their posting date (`posting_date`) and demands by their demand date (`demand_date`). A source record is pending when it is submitted and carries no consolidation voucher, and pending reversal when it is cancelled and still carries one.

**Conditions**

- The period starts at the date returned by `consolidation_start_date_for_company` and ends at the given period end.

**Evidence** [process_loan_accounting.py L18–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L18-L18) `<module>`; [process_loan_accounting.py L472–492](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L472-L492) `loans_with_deferred_gl`

---

<a id="l-accrual-110"></a>

### L-ACCRUAL-110 · Merge key of consolidated ledger lines

`posting` · trigger `called-by:ProcessLoanAccounting.build_consolidated_gl` · applies to Process Loan Accounting · confidence high

When source entries are consolidated, two ledger lines are merged only when they agree on all of the account, the against account, the cost center, the party type, the party, the against voucher type and the against voucher. The debit and credit amounts of merged lines are summed separately, and lines of cancelled source records are added with a negative sign. The detail breakdown uses the same key extended by the source record type and the disbursement (`loan_disbursement`).

**Edge cases**

- Any other attribute of a source ledger line that is not part of the key is not preserved as a separate line.

**Formula**

bucket debit = sum(sign x debit); bucket credit = sum(sign x credit); sign = -1 for a cancelled source, else 1

**Evidence** [process_loan_accounting.py L22–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L22-L30) `<module>`; [process_loan_accounting.py L156–188](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L156-L188) `ProcessLoanAccounting.build_consolidated_gl`

---

<a id="l-accrual-111"></a>

### L-ACCRUAL-111 · Consolidation batch size for company-wide runs

`automation` · trigger `called-by:run_consolidation_for_company` · applies to Process Loan Accounting · confidence high

A company-wide consolidation splits the loans that have pending entries into batches of 3000 loans (`CONSOLIDATION_BATCH_SIZE`). Each batch is queued as its own job on the long background queue, and the jobs are released only after the current database transaction commits.

**Evidence** [process_loan_accounting.py L493–493](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L493-L493) `<module>`; [process_loan_accounting.py L496–518](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L496-L518) `run_consolidation_for_company`

---

<a id="l-accrual-112"></a>

### L-ACCRUAL-112 · Loan statuses counted as running for restructure limits

`calculation` · trigger `called-by:get_outstanding_pos` · applies to Process Loan Restructure Limit, Loan Restructure Limit Log · confidence high

For the branch restructuring limits, a loan counts as running only when its status is Disbursed, Partially Disbursed or Active. The same list restricts both the principal outstanding of the branch and the already utilised restructure limit. Loans in every other status are left out of both figures.

**Evidence** [process_loan_restructure_limit.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L8-L8) `<module>`; [process_loan_restructure_limit.py L124–133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L124-L133) `get_outstanding_pos`; [process_loan_restructure_limit.py L157–165](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L157-L165) `get_utilized_limit`

---

<a id="l-accrual-113"></a>

### L-ACCRUAL-113 · Serialisation of security shortfall jobs

`automation` · trigger `called-by:run_shortfall_check_job` · applies to Process Loan Security Shortfall · confidence high

The security shortfall job runs one at a time: it takes a file lock named for the process and waits for it for up to `20 * 60` seconds (twenty minutes). After getting the lock it rolls back its current transaction, so that it sees what the previous run committed, then performs the check and commits before releasing the lock.

**Porting notes**

- A file lock serialises only processes that share the same file system; a distributed re-implementation needs a lock visible to all workers.
- Two overlapping runs would otherwise each create a shortfall record for the same loan.

**Evidence** [process_loan_security_shortfall.py L15–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L15-L15) `<module>`; [process_loan_security_shortfall.py L43–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L43-L52) `run_shortfall_check_job`

---

<a id="l-accrual-114"></a>

### L-ACCRUAL-114 · Statement report name and print template

`integration` · trigger `called-by:get_html` · applies to Process Loan Statement of Accounts · confidence high

Statement runs are tied to one report, named Loan Statement of Account (`REPORT_NAME`), and to one HTML print template stored next to the document type (`TEMPLATE_PATH`). The rendered page is given the report name and columns, the data rows, the filters and the letter head, and the letter head is rendered with the report name as its record type.

**Evidence** [process_loan_statement_of_accounts.py L18–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L18-L19) `<module>`; [process_loan_statement_of_accounts.py L124–141](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L124-L141) `get_rendered_letter_head`; [process_loan_statement_of_accounts.py L144–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L144-L166) `get_html`

---

<a id="l-accrual-115"></a>

### L-ACCRUAL-115 · Logs and run records that do not block deletion of linked documents

`data-model` · trigger `on_trash` · applies to Days Past Due Log, Loan NPA Log, Loan Restructure Limit Log, Process Loan Classification, Process Loan Demand, Process Loan Interest Accrual, Process Loan Security Shortfall · confidence high

The application registers certain record types in `ignore_links_on_delete`, which tells the framework not to treat links held by them as a reason to refuse deletion of the linked document. Among the record types of this area these are Days Past Due Log, Loan NPA Log, Loan Restructure Limit Log, Process Loan Classification, Process Loan Demand, Process Loan Interest Accrual and Process Loan Security Shortfall.

**Edge cases**

- After such a deletion the log or run record can keep a reference to a document that no longer exists.

**Evidence** [hooks.py L313–324](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L313-L324) `<module>`; [days_past_due_log.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/days_past_due_log/days_past_due_log.py#L8-L8) `DaysPastDueLog`

---

<a id="l-accrual-116"></a>

### L-ACCRUAL-116 · Accounting dimensions on accrual and demand records

`data-model` · trigger `validate` · applies to Loan Interest Accrual, Loan Demand · confidence high

The application lists Loan Interest Accrual and Loan Demand among the record types that carry accounting dimensions (`accounting_dimension_doctypes`), so dimensions configured in the ERP are extended to these records. Other record types of this area, such as Loan Write Off and Loan Balance Adjustment, are not in that list.

**Open questions**

- How the dimension values are then copied to ledger entries is decided outside this list.

**Evidence** [hooks.py L222–231](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L222-L231) `<module>`; [loan_interest_accrual.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L38-L38) `LoanInterestAccrual`; [loan_demand.py L22–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L22-L22) `LoanDemand`

---

<a id="l-accrual-117"></a>

### L-ACCRUAL-117 · Audit trail requirement for ledger-posting loan documents

`data-model` · trigger `validate` · applies to Loan Balance Adjustment, Loan Interest Accrual, Loan Write Off · India-specific · confidence high

The application registers Loan Balance Adjustment, Loan Interest Accrual and Loan Write Off among the record types for which an audit trail must be kept (`audit_trail_doctypes`). The code states that the reason is that they create ledger entries and that Indian company law requires a trail for such records. Loan Demand is not in the list.

**Open questions**

- What the audit trail records and how it is enforced is decided by the ERP outside this repository.

**Evidence** [hooks.py L20–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L20-L29) `<module>`; [loan_interest_accrual.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L38-L38) `LoanInterestAccrual`

---

<a id="l-accrual-118"></a>

### L-ACCRUAL-118 · Accrual repost runs on submit, queued when more than 10 loans

`automation` · trigger `on_submit` · applies to Loan Accrual Repost · confidence high

When a Loan Accrual Repost is submitted, the system reposts the ledger entries of interest accruals for every loan listed in its `loans` table. If the table has more than 10 rows the work is put on the long background queue; with 10 rows or fewer it runs inside the submit request. The cited lines define no cancel handler, so cancelling the document does not undo what the repost did.

**Porting notes**

- A queued run is not tied to the success of the submit: the submitted document does not record whether the background run finished.

**Evidence** [loan_accrual_repost.py L30–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L30-L34) `LoanAccrualRepost.on_submit`

---

<a id="l-accrual-119"></a>

### L-ACCRUAL-119 · Accrual entries picked up by a repost

`report` · trigger `called-by:LoanAccrualRepost.repost_interest_accruals` · applies to Loan Accrual Repost · confidence high

For one loan, the repost reads every Loan Interest Accrual of that loan whose interest type is Normal Interest and whose `posting_date` lies between the from and to dates of the repost document. It reads the name, posting date, document status and loan product. Draft, submitted and cancelled accruals are all returned because no document status filter is applied; penal interest accruals are never returned.

**Edge cases**

- No ordering is specified, so entries are processed in database default order.

**Porting notes**

- `posting_date` of an accrual is a date-time; how the between filter treats times on the end date depends on the database layer of the framework.

**Evidence** [loan_accrual_repost.py L98–109](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L98-L109) `LoanAccrualRepost.get_interest_accrual_entries`

---

<a id="l-accrual-120"></a>

### L-ACCRUAL-120 · Repost for a written-off or settled loan: rebuild before the write-off date, reverse on or after it

`posting` · trigger `on_submit` · applies to Loan Accrual Repost, Loan Interest Accrual · confidence high

For a loan whose status is Written Off or Settled, the repost first reads the `posting_date` of a Loan Write Off of that loan with `is_settlement_write_off` equal to 0. If there is none, nothing is done for the loan. Otherwise, a submitted accrual that has no uncancelled general ledger entry and is dated strictly before the write-off date gets its ledger entries made again; a submitted accrual that does have an uncancelled ledger entry and is dated on or after the write-off date has that entry reversed.

**Conditions**

- The loan status is Written Off or Settled
- A non-settlement Loan Write Off of the loan exists

**Edge cases**

- The write-off lookup does not filter on document status, so a draft or cancelled write-off can supply the date.
- Submitted accruals dated before the write-off date that already have ledger entries, and accruals dated on or after it that have none, are left unchanged.
- Rebuilding goes through the normal ledger routine of the accrual, so accounting switches and the written-off date rule of that routine still apply.

**Evidence** [loan_accrual_repost.py L37–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L37-L63) `LoanAccrualRepost.repost_interest_accruals`

---
