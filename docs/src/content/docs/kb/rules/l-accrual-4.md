---
title: "L-ACCRUAL: rules 361 to 396"
description: "Rule catalogue for Interest accrual, demands, restructuring, write-off and classification, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Interest accrual, demands, restructuring, write-off and classification](/kb/lending/l-accrual/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-accrual-361"></a>

### L-ACCRUAL-361 · Restructure limit and availability

`calculation` · trigger `called-by:calculate_monthly_restructure_limit` · applies to Loan Restructure Limit Log · confidence high

The limit is outstanding principal times the limit percentage over 100, and the available limit is that less utilised and in-process amounts. The delinquent limit is computed the same way from delinquent principal and the delinquent percentage; its availability is 0 when there is no delinquent principal. No rounding or floor is applied, so availability can be negative.

**Formula**

available = pos*percent/100 - utilized - in_process

**Evidence** [process_loan_restructure_limit.py L28–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L28-L85) `calculate_monthly_restructure_limit`

---

<a id="l-accrual-362"></a>

### L-ACCRUAL-362 · Outstanding principal of a branch

`calculation` · trigger `called-by:get_outstanding_pos` · applies to Loan · confidence high

Outstanding principal is summed over submitted loans of the branch and company in status Disbursed, Partially Disbursed or Active: total payment plus debit adjustments minus credit adjustments, principal paid and total interest payable. The delinquent variant keeps only loans with days past due of at least 1.

**Formula**

pos = total_payment + debit_adj - credit_adj - principal_paid - interest_payable

**Evidence** [process_loan_restructure_limit.py L124–154](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L124-L154) `get_outstanding_pos`; [process_loan_restructure_limit.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L8-L8) `<module>`

---

<a id="l-accrual-363"></a>

### L-ACCRUAL-363 · Utilised restructure limit

`calculation` · trigger `called-by:get_utilized_limit` · applies to Loan Restructure · confidence high

Utilised limit is the sum of pending principal amount of submitted restructures with status Approved of the company whose loan is in the branch and still in a running status; the delinquent variant requires pre-restructure days past due of at least 1. There is no date window.

**Evidence** [process_loan_restructure_limit.py L157–175](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L157-L175) `get_utilized_limit`; [process_loan_restructure_limit.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L8-L8) `<module>`

---

<a id="l-accrual-364"></a>

### L-ACCRUAL-364 · In-process restructure amount

`calculation` · trigger `called-by:get_in_process_limit` · applies to Loan Restructure · confidence high

In-process amount is the sum of pending principal of submitted restructures with status Initiated of the company for loans of the branch, whatever the loan status; the delinquent variant again requires pre-restructure days past due of at least 1.

**Evidence** [process_loan_restructure_limit.py L178–188](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L178-L188) `get_in_process_limit`

---

<a id="l-accrual-365"></a>

### L-ACCRUAL-365 · One limit log per company, branch and month

`state` · trigger `called-by:update_or_create_limit_log` · applies to Loan Restructure Limit Log · confidence high

The latest limit log of the company and branch dated within the month of the posting date is updated if present, else a new one is created. Its date becomes the posting date and the normal and delinquent figures are written to it before saving.

**Evidence** [process_loan_restructure_limit.py L99–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_restructure_limit/process_loan_restructure_limit.py#L99-L121) `update_or_create_limit_log`

---

<a id="l-accrual-366"></a>

### L-ACCRUAL-366 · Shortfall run form time stamp

`defaulting` · trigger `client, onload` · applies to Process Loan Security Shortfall · confidence high

When the shortfall run form loads, the current date and time is supplied to the form, and the browser sets `update_time` to now.

**Evidence** [process_loan_security_shortfall.py L33–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L33-L34) `ProcessLoanSecurityShortfall.onload`

---

<a id="l-accrual-367"></a>

### L-ACCRUAL-367 · Submitting a shortfall run checks all secured loans

`automation` · trigger `on_submit` · applies to Process Loan Security Shortfall · confidence high

Submitting a run performs the loan-to-value shortfall check for the whole book, passing only the run name; any loan or borrower filled on the run is not passed on.

**Open questions**

- Whether the loan and borrower fields are meant to restrict the check.

**Evidence** [process_loan_security_shortfall.py L36–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L36-L37) `ProcessLoanSecurityShortfall.on_submit`

---

<a id="l-accrual-368"></a>

### L-ACCRUAL-368 · Cancelling a shortfall run

`state` · trigger `on_cancel` · applies to Process Loan Security Shortfall · confidence high

Cancelling ignores linked Loan Security Shortfall records; the shortfalls remain.

**Evidence** [process_loan_security_shortfall.py L39–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L39-L40) `ProcessLoanSecurityShortfall.on_cancel`

---

<a id="l-accrual-369"></a>

### L-ACCRUAL-369 · Shortfall runs are serialised

`automation` · trigger `scheduler:daily_long, called-by:run_shortfall_check` · applies to Process Loan Security Shortfall · confidence high

The background shortfall job takes a file lock with a timeout of 20 times 60 seconds, discards its current transaction so it sees the previous run results, performs the run and commits before releasing the lock, so overlapping runs cannot create duplicate shortfalls. It runs daily and is queued after a security price update.

**Evidence** [process_loan_security_shortfall.py L43–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L43-L51) `run_shortfall_check_job`; [process_loan_security_shortfall.py L14–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L14-L15) `<module>`; [hooks.py L245–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L254) `<module>`; [loan_security_price_update.py L273–273](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L273-L273) `run_shortfall_check`

---

<a id="l-accrual-370"></a>

### L-ACCRUAL-370 · Creating a shortfall run and sending margin calls

`automation` · trigger `called-by:create_process_loan_security_shortfall` · applies to Process Loan Security Shortfall · confidence high

Only when there are secured loans or pledged collateral, a run stamped with the current time is submitted and then open shortfalls are processed for margin calls, so notices cover what this run found. Otherwise nothing happens. The security price update service also calls this directly, without the lock.

**Evidence** [process_loan_security_shortfall.py L55–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L55-L62) `create_process_loan_security_shortfall`; [api.py L81–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L81-L81) `update_loan_security_price`

---

<a id="l-accrual-371"></a>

### L-ACCRUAL-371 · When a book counts as secured

`validation` · trigger `called-by:check_for_secured_loans` · applies to Loan, Loan Security Assignment · confidence high

The check is true when at least one submitted loan is marked secured, or at least one submitted security assignment has status Pledged.

**Evidence** [process_loan_security_shortfall.py L65–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L65-L67) `check_for_secured_loans`

---

<a id="l-accrual-372"></a>

### L-ACCRUAL-372 · Margin call processing is optional

`automation` · trigger `called-by:process_open_shortfalls` · applies to Loan Security Shortfall · confidence high

Open shortfalls are processed only when Lending Settings `enable_margin_call` is set, using `margin_cure_days`; each shortfall in a processed status runs under its own savepoint, and a failure is rolled back to it and logged.

**Settings**

- Lending Settings.`enable_margin_call`
- Lending Settings.`margin_cure_days`

**Evidence** [margin_call.py L17–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L17-L34) `process_open_shortfalls`; [process_loan_security_shortfall.py L55–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L55-L62) `create_process_loan_security_shortfall`

---

<a id="l-accrual-373"></a>

### L-ACCRUAL-373 · Documents linked on a restructure

`integration` · trigger `client, onload` · applies to Loan Restructure · confidence high

The connections panel of a restructure lists its Loan Repayment Schedule and Loan Repayment records through the `loan_restructure` field; Loan Balance Adjustment is mapped to link through `reference_name` but is not listed among the shown items.

**Evidence** [loan_restructure_dashboard.py L1–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure_dashboard.py#L1-L10) `get_data`

---

<a id="l-accrual-374"></a>

### L-ACCRUAL-374 · Documents linked on a demand run

`integration` · trigger `client, onload` · applies to Process Loan Demand · confidence high

The connections panel lists the Loan Demand records created by the run through `process_loan_demand`.

**Evidence** [process_loan_demand_dashboard.py L1–5](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand_dashboard.py#L1-L5) `get_data`

---

<a id="l-accrual-375"></a>

### L-ACCRUAL-375 · Documents linked on an accrual run

`integration` · trigger `client, onload` · applies to Process Loan Interest Accrual · confidence high

The connections panel lists the Loan Interest Accrual records of the run through `process_loan_interest_accrual`.

**Evidence** [process_loan_interest_accrual_dashboard.py L1–5](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual_dashboard.py#L1-L5) `get_data`

---

<a id="l-accrual-376"></a>

### L-ACCRUAL-376 · Documents linked on a shortfall run

`integration` · trigger `client, onload` · applies to Process Loan Security Shortfall · confidence high

The connections panel lists the Loan Security Shortfall records of the run through `process_loan_security_shortfall`.

**Evidence** [process_loan_security_shortfall_dashboard.py L1–5](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall_dashboard.py#L1-L5) `get_data`

---

<a id="l-accrual-377"></a>

### L-ACCRUAL-377 · Statement run default subject, body and file name

`defaulting` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

An empty subject, body or PDF name is filled with a default template: the subject and body address the applicant by name and the body also states the from and to dates; the PDF name is the applicant name. All three templates are then validated as templates.

**Refused when**

- Refused when the subject, body or PDF name is not a valid template.

**Evidence** [process_loan_statement_of_accounts.py L63–87](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L63-L87) `ProcessLoanStatementofAccounts.validate`

---

<a id="l-accrual-378"></a>

### L-ACCRUAL-378 · Statement run needs applicants

`validation` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

A statement run without applicant rows is refused. Rows without an applicant name get the name looked up for their applicant type and applicant.

**Refused when**

- Refused when no applicant is selected.

**Evidence** [process_loan_statement_of_accounts.py L63–87](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L63-L87) `ProcessLoanStatementofAccounts.validate`

---

<a id="l-accrual-379"></a>

### L-ACCRUAL-379 · Statement period under auto email

`calculation` · trigger `validate` · applies to Process Loan Statement of Accounts · confidence high

When auto email is enabled and the start date is today or later, the to date is set to the start date and the from date to that date minus `filter_duration` months (12 if empty). With a past start date the dates are left as they are.

**Formula**

from_date = add_months(start_date, -(filter_duration or 12))

**Evidence** [process_loan_statement_of_accounts.py L63–87](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L63-L87) `ProcessLoanStatementofAccounts.validate`

---

<a id="l-accrual-380"></a>

### L-ACCRUAL-380 · Report filters for one applicant

`integration` · trigger `called-by:get_report_filters` · applies to Process Loan Statement of Accounts · confidence high

The statement report is run with the company, the applicant type and applicant of the row, the loan product (none if empty), the from and to dates and the grouping (Detailed if empty).

**Evidence** [process_loan_statement_of_accounts.py L91–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L91-L101) `get_report_filters`

---

<a id="l-accrual-381"></a>

### L-ACCRUAL-381 · Statements built per permitted applicant

`report` · trigger `called-by:get_statement_dict` · applies to Process Loan Statement of Accounts · confidence high

For each applicant row, applicants the user cannot read are skipped; the Loan Statement of Account report is run and empty statements are skipped; the rendered page is stored under the applicant id, so a repeated applicant keeps the last one.

**Evidence** [process_loan_statement_of_accounts.py L107–116](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L107-L116) `get_statement_dict`; [process_loan_statement_of_accounts.py L14–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L14-L19) `<module>`

---

<a id="l-accrual-382"></a>

### L-ACCRUAL-382 · When a statement is empty

`report` · trigger `called-by:is_empty_statement` · applies to Process Loan Statement of Accounts · confidence high

A statement is empty when no data row has a posting date and the balance of the last row is zero or empty; a statement with only a non-zero balance is still sent.

**Evidence** [process_loan_statement_of_accounts.py L120–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L120-L121) `is_empty_statement`

---

<a id="l-accrual-383"></a>

### L-ACCRUAL-383 · Letter head of a statement

`report` · trigger `called-by:get_rendered_letter_head` · applies to Process Loan Statement of Accounts · confidence high

The letter head content and footer are rendered as templates with a context document giving the company, the report name as document type and the applicant as name, plus the company logo (empty if none).

**Evidence** [process_loan_statement_of_accounts.py L125–141](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L125-L141) `get_rendered_letter_head`

---

<a id="l-accrual-384"></a>

### L-ACCRUAL-384 · Statement page layout

`report` · trigger `called-by:get_html` · applies to Process Loan Statement of Accounts · confidence high

The statement template gets the filters, rows, columns, the letter head only when one is chosen, and the terms text only when terms are chosen; the result is wrapped in the standard print page with print styles and a title naming the applicant.

**Evidence** [process_loan_statement_of_accounts.py L145–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L145-L174) `get_html`; [process_loan_statement_of_accounts.py L18–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L18-L19) `<module>`

---

<a id="l-accrual-385"></a>

### L-ACCRUAL-385 · Statement PDF output

`report` · trigger `called-by:get_report_pdf` · applies to Process Loan Statement of Accounts · confidence high

With no statements the result is false. Consolidated output joins all pages, with a page break between them only when `include_break` is set, into one PDF in the chosen orientation. Otherwise one PDF per applicant is produced.

**Evidence** [process_loan_statement_of_accounts.py L178–188](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L178-L188) `get_report_pdf`

---

<a id="l-accrual-386"></a>

### L-ACCRUAL-386 · Template values for statement e-mails

`integration` · trigger `called-by:get_context` · applies to Process Loan Statement of Accounts · confidence high

E-mail templates see a copy of the run without the applicants table, with from and to dates formatted for display, the applicant row (its name looked up when missing) and the framework utility functions.

**Evidence** [process_loan_statement_of_accounts.py L192–205](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L192-L205) `get_context`

---

<a id="l-accrual-387"></a>

### L-ACCRUAL-387 · Statement recipients and copies

`integration` · trigger `called-by:get_recipients_and_cc` · applies to Process Loan Statement of Accounts · confidence high

Recipients are the addresses of the applicant row e-mail split on commas, trimmed, blanks dropped. Copies are the e-mail addresses of the users listed in `cc_to` that have one.

**Evidence** [process_loan_statement_of_accounts.py L209–222](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L209-L222) `get_recipients_and_cc`

---

<a id="l-accrual-388"></a>

### L-ACCRUAL-388 · Default e-mail address of an applicant

`defaulting` · trigger `called-by:get_applicant_email` · applies to Customer, Employee · confidence high

A customer e-mail is `email_id`; an employee e-mail is the personal e-mail, else the company e-mail; otherwise, and for other types, it is empty.

**Evidence** [process_loan_statement_of_accounts.py L226–232](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L226-L232) `get_applicant_email`

---

<a id="l-accrual-389"></a>

### L-ACCRUAL-389 · Display name of an applicant

`defaulting` · trigger `called-by:_get_applicant_name` · applies to Customer, Employee · confidence high

The name is the customer name or employee name; when empty, or for another type, the applicant id is used.

**Evidence** [process_loan_statement_of_accounts.py L236–240](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L236-L240) `_get_applicant_name`

---

<a id="l-accrual-390"></a>

### L-ACCRUAL-390 · Applicant name and e-mail lookup

`permission` · trigger `api:lending.loan_management.doctype.process_loan_statement_of_accounts.process_loan_statement_of_accounts.get_applicant_details, client` · applies to Process Loan Statement of Accounts · confidence high

The callable lookup requires permission on statement runs and read permission on the applicant, then returns the applicant name and default e-mail. The form calls it when an applicant is chosen in a row.

**Refused when**

- Refused without permission on Process Loan Statement of Accounts.
- Refused without read permission on the applicant.

**Evidence** [process_loan_statement_of_accounts.py L245–250](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L245-L250) `get_applicant_details`

---

<a id="l-accrual-391"></a>

### L-ACCRUAL-391 · Fetching applicants for a statement run

`report` · trigger `api:lending.loan_management.doctype.process_loan_statement_of_accounts.process_loan_statement_of_accounts.fetch_applicants, client` · applies to Process Loan Statement of Accounts · confidence high

The caller needs permission on statement runs. The distinct applicants of submitted loans of the company and applicant type (and loan product when collecting by Loan Product) are returned with name and default e-mail, leaving out applicants the user cannot read. Loan status is not filtered.

**Refused when**

- Refused without permission on Process Loan Statement of Accounts.
- Refused when collecting by Loan Product without a loan product.

**Evidence** [process_loan_statement_of_accounts.py L255–288](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L255-L288) `fetch_applicants`

---

<a id="l-accrual-392"></a>

### L-ACCRUAL-392 · Downloading statements

`report` · trigger `api:lending.loan_management.doctype.process_loan_statement_of_accounts.process_loan_statement_of_accounts.download_statements, client` · applies to Process Loan Statement of Accounts · confidence high

The caller needs read permission on the run. The consolidated PDF is returned as a file named after the run; a failure is logged and re-raised; with no statements no file is set.

**Refused when**

- Refused without read permission on the run.
- Any error while building the PDF is logged and raised.

**Evidence** [process_loan_statement_of_accounts.py L293–303](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L293-L303) `download_statements`

---

<a id="l-accrual-393"></a>

### L-ACCRUAL-393 · E-mailing statements

`integration` · trigger `api:lending.loan_management.doctype.process_loan_statement_of_accounts.process_loan_statement_of_accounts.send_emails, client, called-by:send_auto_email` · applies to Process Loan Statement of Accounts · confidence high

The caller needs e-mail permission on the run. One PDF per applicant is built; if none, false is returned and nothing else happens. Applicants with no recipient address are skipped, even if copy addresses exist. File name, subject and message are rendered per applicant, the sender is the chosen e-mail account address else the default sender, and each message with its PDF is queued on the short queue referencing the run. A comment records the send time and true is returned.

**Refused when**

- Refused without e-mail permission on the run.

**Porting notes**

- The job is queued without waiting for the database commit.

**Evidence** [process_loan_statement_of_accounts.py L308–352](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L308-L352) `send_emails`

---

<a id="l-accrual-394"></a>

### L-ACCRUAL-394 · Advancing the schedule only for scheduled sends

`state` · trigger `called-by:send_emails` · applies to Process Loan Statement of Accounts · confidence high

After sending, the schedule dates advance only when auto email is enabled and the call says it comes from the scheduler. The flag is a parameter of the callable method, so a client call could also set it. When there was nothing to send the dates do not advance.

**Evidence** [process_loan_statement_of_accounts.py L307–349](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L307-L349) `send_emails`

---

<a id="l-accrual-395"></a>

### L-ACCRUAL-395 · Next schedule date and period

`calculation` · trigger `called-by:set_next_schedule_date` · applies to Process Loan Statement of Accounts · confidence high

The new start and to date is the old start date (today if none) plus 1 day for Daily, 7 for Weekly, 14 for Biweekly, 1 month for Monthly and 3 months for any other frequency; the from date is that minus `filter_duration` months (12 if empty). All three are written directly to the record.

**Edge cases**

- An overdue schedule advances one step per daily run until it passes today.

**Formula**

to = start + step; from = add_months(to, -(filter_duration or 12))

**Evidence** [process_loan_statement_of_accounts.py L356–366](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L356-L366) `set_next_schedule_date`

---

<a id="l-accrual-396"></a>

### L-ACCRUAL-396 · Daily automatic statement e-mails

`automation` · trigger `scheduler:daily_long` · applies to Process Loan Statement of Accounts · confidence high

Every run with auto email enabled and a start date on or before today is sent as a scheduled send. There is no per-run error handling, so one failure stops the remaining runs.

**Evidence** [process_loan_statement_of_accounts.py L370–378](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_statement_of_accounts/process_loan_statement_of_accounts.py#L370-L378) `send_auto_email`; [hooks.py L245–254](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L254) `<module>`

---
