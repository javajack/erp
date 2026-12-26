---
title: "L-REST-1: rules 121 to 240"
description: "Rule catalogue for Loan security, collateral, origination, integrations and reports (part 1), part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Loan security, collateral, origination, integrations and reports (part 1)](/kb/lending/l-rest-1/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-rest-1-121"></a>

### L-REST-1-121 · Fetching holdings with borrower consent

`integration` · trigger `client` · applies to Loan Security Assignment · confidence high

Fetch Holdings first saves unsaved changes, reads the tax id and mobile number of the Customer named as applicant and opens a dialog with those values (both mandatory). The first confirmation sends an OTP through the registry and keeps the returned request id, then requires the OTP and locks the tax id and mobile. The second sends tax id, request id and OTP to fetch holdings and opens the unit selection.

**Evidence** [loan_security_assignment.js L121–188](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L121-L188) `<module>`

---

<a id="l-rest-1-122"></a>

### L-REST-1-122 · Which mutual fund lots can be pledged

`calculation` · trigger `client` · applies to Loan Security Assignment · confidence high

For each holding, its free units are handed out to its purchase lots in order: each lot gets the smaller of its units and what is left. A lot cannot be pledged when the holding has no approved `loan_security`, or the holding has a lock in period and purchase date plus `lock_in_days` is after today, or no free units remain. Pledgeable lots are pre-filled with their free units, others with 0.

**Steps**

1. Take holdings in order, lots in order
2. free = holding free units; lot available = min(lot units, free); free minus available
3. Apply the three refusal reasons in the order approval, lock in, already pledged

**Evidence** [loan_security_assignment.js L190–224](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L190-L224) `<module>`

---

<a id="l-rest-1-123"></a>

### L-REST-1-123 · Adding selected lots to the pledge

`integration` · trigger `client` · applies to Loan Security Assignment · confidence high

The selection table allows no added or removed rows. Only selected lots that can be pledged and have a quantity above 0 are sent to the server to be added to the assignment; with none, a message asks for a selection. The form then reloads.

**Refused when**

- Refused in the browser when no pledgeable lot with a positive quantity is selected.

**Edge cases**

- The browser does not limit the typed quantity to the free units.

**Evidence** [loan_security_assignment.js L226–271](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L226-L271) `<module>`

---

<a id="l-rest-1-124"></a>

### L-REST-1-124 · Requesting and confirming a lien

`integration` · trigger `client` · applies to Loan Security Assignment · confidence high

Request Lien saves unsaved changes, asks the registry to mark a lien for the assignment and, on success, tells the user the borrower receives an OTP. Confirm Lien asks for that OTP, submits it and reports the lien as marked. Both reload the form.

**Evidence** [loan_security_assignment.js L273–307](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L273-L307) `<module>`

---

<a id="l-rest-1-125"></a>

### L-REST-1-125 · Security assignment list colours

`report` · trigger `client` · applies to Loan Security Assignment · confidence high

The list colours `status`: Unpledged orange, Pledged blue, Pledge Requested and Release Requested grey, Released green, Repossessed red.

**Evidence** [loan_security_assignment_list.js L5–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment_list.js#L5-L17) `<module>`

---

<a id="l-rest-1-126"></a>

### L-REST-1-126 · Securities offered on a price update

`defaulting` · trigger `client` · applies to Loan Security Price Update · confidence high

On a price update, item rows may pick only securities of the chosen `loan_security_type` that are not disabled.

**Evidence** [loan_security_price_update.js L5–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.js#L5-L9) `<module>`

---

<a id="l-rest-1-127"></a>

### L-REST-1-127 · Price update actions

`automation` · trigger `client` · applies to Loan Security Price Update · confidence high

A draft price update with a security type offers Get Securities, which runs the server method `get_securities`. Changing the type redraws the form so the actions follow it.

**Evidence** [loan_security_price_update.js L11–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.js#L11-L21) `<module>`

---

<a id="l-rest-1-128"></a>

### L-REST-1-128 · Fetching the latest NAV into a price update

`integration` · trigger `client` · applies to Loan Security Price Update · confidence high

The Fetch Latest NAV action is added only when the chosen security type is a mutual fund type and a NAV source is set up. It sends the document to the NAV fetch method; if the document was still new the form opens the saved record, otherwise it reloads, and it reports the number of prices filled when above zero.

**Evidence** [loan_security_price_update.js L23–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.js#L23-L58) `<module>`

---

<a id="l-rest-1-129"></a>

### L-REST-1-129 · Release form holding picker and pledge summary

`report` · trigger `client` · applies to Loan Security Release · confidence high

The `mutual_fund_holding` picker on release rows is limited to the holdings of the same applicant and row security. When the release names a loan, a summary of pledged securities of that loan is fetched and shown on the form if it is not empty.

**Evidence** [loan_security_release.js L5–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.js#L5-L15) `<module>`; [loan_security_release.js L16–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.js#L16-L50) `<module>`

---

<a id="l-rest-1-130"></a>

### L-REST-1-130 · Revoking a lien from a release

`integration` · trigger `client` · applies to Loan Security Release · confidence high

A submitted release whose `status` is Requested offers Revoke Lien, only when a mutual fund registry is set up; it calls the registry revoke method for the release and reloads.

**Evidence** [loan_security_release.js L20–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.js#L20-L22) `<module>`; [loan_security_release.js L53–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.js#L53-L75) `<module>`

---

<a id="l-rest-1-131"></a>

### L-REST-1-131 · Security release list colours

`report` · trigger `client` · applies to Loan Security Release · confidence high

The release list shows `status` Requested in orange and Approved in green.

**Evidence** [loan_security_release_list.js L5–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release_list.js#L5-L13) `<module>`

---

<a id="l-rest-1-132"></a>

### L-REST-1-132 · Pickers on a security sale

`defaulting` · trigger `client` · applies to Loan Security Sale · confidence high

The `loan` picker lists submitted secured loans (`is_secured_loan`), the shortfall picker the shortfalls of that loan, and the item holding picker the holdings of the same applicant and row security.

**Evidence** [loan_security_sale.js L5–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.js#L5-L19) `<module>`

---

<a id="l-rest-1-133"></a>

### L-REST-1-133 · Security sale actions by state

`state` · trigger `client` · applies to Loan Security Sale · confidence high

A draft sale with a loan offers Prefill Items (`prefill_items`). A submitted sale with `status` Sold offers Apply Proceeds: it asks for a mandatory proceeds date, defaulting to the sale posting date, runs `apply_proceeds` and reloads.

**Evidence** [loan_security_sale.js L22–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.js#L22-L24) `<module>`; [loan_security_sale.js L30–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.js#L30-L54) `<module>`

---

<a id="l-rest-1-134"></a>

### L-REST-1-134 · Requesting redemption of mutual fund units

`integration` · trigger `client` · applies to Loan Security Sale · confidence high

A saved draft sale without a `redemption_reference` offers Request Redemption when a mutual fund registry is set up. It saves unsaved changes, asks the registry to redeem for the sale, shows the returned reference and reloads.

**Evidence** [loan_security_sale.js L26–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.js#L26-L28) `<module>`; [loan_security_sale.js L85–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.js#L85-L113) `<module>`

---

<a id="l-rest-1-135"></a>

### L-REST-1-135 · Sale proceeds calculated in the browser

`calculation` · trigger `client` · applies to Loan Security Sale, Loan Security Sale Item · confidence high

Changing sold quantity or sale price sets the row `proceeds` to their product and `gross_proceeds` to the sum of row proceeds. `net_proceeds` is gross proceeds less `deductions` and `charges`, recalculated also when either of those changes. Missing values count as zero and nothing is rounded.

**Formula**

proceeds = sold_qty * sale_price; net = gross - deductions - charges

**Evidence** [loan_security_sale.js L57–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.js#L57-L83) `<module>`; [loan_security_sale.js L115–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.js#L115-L120) `<module>`

---

<a id="l-rest-1-136"></a>

### L-REST-1-136 · Shortfall form actions and missing e-mail notice

`integration` · trigger `client` · applies to Loan Security Shortfall · confidence high

The shortfall form always offers Add Loan Security, which asks the server for a new assignment for the loan and opens it. When `email_missing` is set and `status` is not Completed, a notice explains that no margin call was sent and the cure period has not started until the borrower has an e-mail address, after which the next daily run sends it.

**Evidence** [loan_security_shortfall.js L5–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.js#L5-L16) `<module>`; [loan_security_shortfall.js L18–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.js#L18-L31) `<module>`

---

<a id="l-rest-1-137"></a>

### L-REST-1-137 · Shortfall list indicators

`report` · trigger `client` · applies to Loan Security Shortfall · confidence high

For a shortfall that is not Completed, Email Missing (orange) takes precedence, then Prices Missing (`missing_price`, orange). Otherwise `status` is coloured: Pending orange, Notified yellow, Escalated and Sale Triggered red, Completed green.

**Evidence** [loan_security_shortfall_list.js L4–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall_list.js#L4-L22) `<module>`

---

<a id="l-rest-1-138"></a>

### L-REST-1-138 · Scheduled jobs of the application

`automation` · trigger `scheduler` · applies to all transactions · confidence high

Daily jobs capture the portfolio telemetry and update mutual fund NAVs. Daily long jobs run accrual scheduling, demand processing, the security shortfall job, loan classification, collection dunning, auto close of line of credit loans, loan GL consolidation and automatic statements. A monthly long job recalculates restructure limits, and hourly long jobs process pending credit notes and cancelled GL entries.

**Evidence** [hooks.py L240–262](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L240-L262) `<module>`

---

<a id="l-rest-1-139"></a>

### L-REST-1-139 · Sales invoice and journal event wiring

`integration` · trigger `validate, on_submit, on_cancel` · applies to Company, Sales Invoice, Custom Field, Journal Entry, Days Past Due Log · confidence high

Company validation checks the loan tables. A Sales Invoice is validated by the lending override; on submission it generates demands, updates waived amounts, makes partner charge entries and charge suspense entries, in that order; on cancel its demands are cancelled. Custom Field insertion updates accounting dimensions, Journal Entry cancellation adds ignored links, and a Days Past Due Log insert or update feeds collections.

**Evidence** [hooks.py L158–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L158-L181) `<module>`

---

<a id="l-rest-1-140"></a>

### L-REST-1-140 · Usage telemetry event wiring

`integration` · trigger `on_submit, after_insert` · applies to all transactions · confidence high

Submitting the listed loan documents and process runs, inserting NPA logs, freeze logs and collection cases, and first inserting setup records such as products, partners, rules and categories each call a telemetry handler.

**Evidence** [hooks.py L182–219](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L182-L219) `<module>`

---

<a id="l-rest-1-141"></a>

### L-REST-1-141 · Accounting integration lists

`integration` · trigger `module load` · applies to Loan, Loan Disbursement, Loan Repayment, Sales Invoice, Journal Entry · confidence high

Accounting dimensions apply to Loan, Loan Disbursement, Loan Interest Accrual, Loan Demand, Loan Repayment, Loan Refund, Sales Invoice and Journal Entry. Loan Repayment and Loan Disbursement may be reposted and take part in bank reconciliation. Audit trail is required for the lending documents that post ledger entries, and GL entries receive the value date through an override.

**Evidence** [hooks.py L222–236](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L222-L236) `<module>`; [hooks.py L264–285](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L264-L285) `<module>`; [hooks.py L20–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L20-L31) `<module>`; [hooks.py L294–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L294-L294) `<module>`

---

<a id="l-rest-1-142"></a>

### L-REST-1-142 · Deletion links ignored and log retention

`data-model` · trigger `module load` · applies to all transactions · confidence high

Deleting a record is not blocked by links from bulk repayment, days past due, freeze, limit change, NPA and restructure limit logs or from classification, demand, accrual and shortfall runs. Integration Request logs are kept for 3650 days by default, and portal application cache keys survive cache clearing.

**Evidence** [hooks.py L313–324](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L313-L324) `<module>`; [hooks.py L396–402](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L396-L402) `<module>`

---

<a id="l-rest-1-143"></a>

### L-REST-1-143 · Borrower portal menu and site hooks

`integration` · trigger `module load` · applies to Loan · confidence high

The portal menu offers account overview, loan accounts, application, statement of account, interest certificate and personal details. Portal login redirection, a theme step after each request, and after install, after migrate (portal page sync and print formats) and before uninstall steps are wired.

**Evidence** [hooks.py L68–82](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L68-L82) `<module>`; [hooks.py L114–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L114-L125) `<module>`; [hooks.py L329–329](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L329-L329) `<module>`

---

<a id="l-rest-1-144"></a>

### L-REST-1-144 · Workflow task methods offered to workflows

`automation` · trigger `module load` · applies to Loan Lead · confidence high

Workflows can call these tasks: convert to loan application, validate cooling period, validate live loan limit, run pre-qualification rules, run knockout rules and pull a credit bureau report.

**Evidence** [hooks.py L368–393](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L368-L393) `<module>`

---

<a id="l-rest-1-145"></a>

### L-REST-1-145 · Fields added to Sales Invoice

`data-model` · trigger `after_install` · applies to Sales Invoice · confidence high

Installation adds to Sales Invoice: `loan` (link to Loan, not printed), `loan_disbursement` and `loan_repayment` (read only links, not printed) and an indexed `value_date`.

**Evidence** [install.py L7–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L7-L42) `<module>`

---

<a id="l-rest-1-146"></a>

### L-REST-1-146 · Company fields: restructure, accrual and accounting switches

`data-model` · trigger `after_install` · applies to Company · confidence high

Company gets a lending tab with: `loan_restructure_limit` (percent), `watch_period_post_loan_restructure_in_days`, `interest_day_count_convention` (Actual/365, Actual/Actual, 30/365, 30/360 or Actual/360), `min_days_bw_disbursement_first_repayment` (not negative), `loan_accrual_frequency` (Daily, Weekly or Monthly), `enable_loan_accounting` and `enable_async_gl_reversal` with `async_gl_reversal_start_date`, shown and mandatory when reversal is enabled.

**Settings**

- Company.`loan_accrual_frequency`
- Company.`interest_day_count_convention`

**Evidence** [install.py L43–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L43-L113) `<module>`

---

<a id="l-rest-1-147"></a>

### L-REST-1-147 · Company fields: consolidation and collection settings

`data-model` · trigger `after_install` · applies to Company · confidence high

Company also gets `loan_gl_consolidation` and its `loan_gl_consolidation_start_date` (shown and mandatory when consolidation is on), `collection_offset_logic_based_on` (NPA Flag or Days Past Due), the non negative `days_past_due_threshold` and `days_past_due_threshold_for_auto_write_off`, demand offset orders for sub standard, standard, written off and settlement collection, and tables of classification ranges and IRAC provisioning.

**Evidence** [install.py L114–197](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L114-L197) `<module>`

---

<a id="l-rest-1-148"></a>

### L-REST-1-148 · Fields added to Customer and Item Default

`data-model` · trigger `after_install` · applies to Customer, Item Default · confidence high

Customer gets an `is_npa` flag on a Loan Details tab. Item Default gets default receivable, waiver, write off and suspense accounts.

**Evidence** [install.py L199–253](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L199-L253) `<module>`

---

<a id="l-rest-1-149"></a>

### L-REST-1-149 · Fields added to Journal Entry and GL Entry

`data-model` · trigger `after_install` · applies to Journal Entry, GL Entry · confidence high

Journal Entry gets indexed `loan_transfer`, `loan` and `value_date` fields and the read only, not copied `process_loan_accounting_voucher` and `process_loan_accounting_month_end`. GL Entry gets an indexed `value_date`.

**Evidence** [install.py L254–307](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L254-L307) `<module>`

---

<a id="l-rest-1-150"></a>

### L-REST-1-150 · Shipped loan lead rule scripts

`automation` · trigger `after_install` · applies to Loan Lead · confidence high

Three editable workflow scripts are shipped: an Individual applicant under 18 (missing age counts as 0) is refused; a cooling period check with 30 days; and a live loan limit check with a maximum of 0, the value being passed to the server check.

**Refused when**

- An individual applicant below 18 is refused.

**Evidence** [install.py L355–384](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L355-L384) `<module>`

---

<a id="l-rest-1-151"></a>

### L-REST-1-151 · Shipped adverse action reason codes

`data-model` · trigger `after_install` · applies to Adverse Action Reason · confidence high

The reason codes installed are LOW_BUREAU_SCORE, NO_CREDIT_HISTORY, INSUFFICIENT_INCOME, EXCESSIVE_OBLIGATIONS, AGE_OUT_OF_RANGE, EMPLOYMENT_NOT_ELIGIBLE, LOAN_AMOUNT_TOO_HIGH, TENURE_NOT_ELIGIBLE, INSUFFICIENT_SECURITY and INCOMPLETE_INFORMATION.

**Evidence** [install.py L404–415](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L404-L415) `<module>`

---

<a id="l-rest-1-152"></a>

### L-REST-1-152 · Shipped loan roles and workflow tasks

`permission` · trigger `after_install` · applies to Loan Application, Loan Lead · confidence high

The roles are Loan Manager, Loan LOS User, Loan Officer, Loan Processor, Loan Appraiser and Loan Underwriter. The loan lead tasks are: basic rules (age, cooling period and live loan limit scripts), pre-qualification (rules then bureau pull) and knockout rules.

**Evidence** [install.py L429–458](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L429-L458) `<module>`

---

<a id="l-rest-1-153"></a>

### L-REST-1-153 · Loan Application workflow

`state` · trigger `after_install` · applies to Loan Application · confidence high

States and editing roles: Draft (Loan Officer), Initiated (all), KYC Pending (Loan Appraiser) are drafts; Rejected (all), KYC Complete (Loan Underwriter) and Approved (all) are submitted. Transitions: Draft to Initiated by Loan Officer; Initiated to KYC Pending or Rejected by Loan Processor; KYC Pending to Approved or Rejected by Loan Appraiser; KYC Complete to Approved or Rejected by Loan Underwriter.

**Edge cases**

- No transition leads into KYC Complete.

**Evidence** [install.py L460–481](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L460-L481) `<module>`

---

<a id="l-rest-1-154"></a>

### L-REST-1-154 · Loan Lead workflow

`state` · trigger `after_install` · applies to Loan Lead · confidence high

Loan Officer drives the lead: Incoming to Scrubbing (basic rule tasks), Scrubbing to Pre-Qualification (pre-qualification tasks), Pre-Qualification to Pre-Qualified (knockout tasks), Pre-Qualified to Qualified on conversion; each of the four draft states may also be rejected. Qualified and Rejected are submitted states.

**Evidence** [install.py L482–527](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L482-L527) `<module>`

---

<a id="l-rest-1-155"></a>

### L-REST-1-155 · Mutual fund module constants

`data-model` · trigger `module load` · applies to Mutual Fund Holding · confidence high

Joint holdings are Joint and Anyone or Survivor. An assignment is open in Pledge Requested, Pledged, Release Requested or Repossessed. Once pledged, `applicant_type`, `applicant`, `loan_security` and `folio_number` of a holding are fixed. Units count as pledged under Pledged and Repossessed.

**Evidence** [mutual_fund_holding.py L12–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L12-L15) `<module>`; [folio.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L11-L11) `<module>`

---

<a id="l-rest-1-156"></a>

### L-REST-1-156 · Mutual fund adapter settings names

`data-model` · trigger `module load` · applies to Lending Settings · confidence high

The registry and NAV adapters are chosen in Lending Settings through `mutual_fund_registry_adapter` and `mutual_fund_nav_adapter`.

**Evidence** [registry.py L12–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L12-L17) `<module>`

---

<a id="l-rest-1-157"></a>

### L-REST-1-157 · Sample mutual fund adapter constants

`data-model` · trigger `module load` · applies to Mutual Fund Holding · confidence high

The sample adapter accepts OTP 123456, has one unlisted scheme with code 199999, and prices redemptions with a factor of 0.98, an exit load of 0.01 and taxes of 0.00001.

**Evidence** [sample.py L20–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L20-L24) `<module>`

---

<a id="l-rest-1-158"></a>

### L-REST-1-158 · Integration log redaction patterns

`permission` · trigger `module load` · applies to Integration Request · confidence high

Keys matching secret, password, OTP, Aadhaar, token, PIN, CVV, URL, link, PAN, tax id, mobile, phone, email, date of birth, address or name, ignoring case, and values containing a web address are treated as sensitive and shown as ***. Failed calls are marked Failed and unrecorded ones Authorized.

**Evidence** [log.py L10–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L10-L23) `<module>`

---

<a id="l-rest-1-159"></a>

### L-REST-1-159 · Credit bureau integration limits

`integration` · trigger `module load` · applies to Credit Bureau Report · confidence high

A bureau report download is limited to 10 times 1024 times 1024 bytes and 3 redirects; settings come from Loan Origination Settings and the provider type is Credit Bureau.

**Settings**

- Loan Origination Settings

**Evidence** [bureau.py L18–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L18-L27) `<module>`

---

<a id="l-rest-1-160"></a>

### L-REST-1-160 · Verification services and adapter fields

`integration` · trigger `module load` · applies to Loan Origination Settings · confidence high

Four verification services (tax id, KYC, bank account, eSign) each take their adapter from `tax_id_verification_adapter`, `kyc_adapter`, `bank_verification_adapter` and `esign_adapter`, with generic default labels for the tax id, KYC provider, documents and branch code.

**Evidence** [verification.py L11–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L11-L35) `<module>`

---

<a id="l-rest-1-161"></a>

### L-REST-1-161 · Sample verification adapter constants

`data-model` · trigger `module load` · applies to Loan Lead · confidence high

The sample verification adapter accepts OTP 123456 and serves consent and signing pages at its two portal routes, keeping state under portal application cache keys.

**Evidence** [sample_verification.py L24–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L24-L30) `<module>`

---

<a id="l-rest-1-162"></a>

### L-REST-1-162 · Security valuation module constants

`data-model` · trigger `module load` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

Shortfalls in Pending, Notified, Escalated or Sale Triggered are open. The drawn secured loans checked are Disbursed or Partially Disbursed secured loans. A sale tracks both `qty` and `sold_qty`. A price update triggers the shortfall job.

**Evidence** [loan_security_shortfall.py L49–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L49-L62) `<module>`; [loan_security_sale.py L35–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L35-L35) `<module>`; [loan_security_price_update.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L16-L16) `<module>`

---

<a id="l-rest-1-163"></a>

### L-REST-1-163 · Telemetry vocabularies and windows

`data-model` · trigger `module load` · applies to Lending Telemetry Milestone · confidence high

Telemetry only reports values from fixed vocabularies (such as applicant type, repayment type and bureau). The activation window is 30 days and the conversion window 14 days, and first time events are recorded as milestones.

**Evidence** [telemetry.py L18–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L18-L58) `<module>`; [telemetry.py L164–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L164-L166) `<module>`; [telemetry.py L108–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L108-L108) `<module>`

---

<a id="l-rest-1-164"></a>

### L-REST-1-164 · Telemetry event names by document

`data-model` · trigger `module load` · applies to all transactions · confidence high

Each submitted document and process run maps to an event name, some with a first time event and selected property fields; setup records map to first creation events.

**Evidence** [telemetry.py L307–334](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L307-L334) `<module>`; [telemetry.py L397–404](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L397-L404) `<module>`; [telemetry.py L417–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L417-L428) `<module>`

---

<a id="l-rest-1-165"></a>

### L-REST-1-165 · Preview repayment schedule API

`calculation` · trigger `whitelisted API get_repayment_schedule` · applies to Loan Repayment Schedule, Loan Product · confidence high

The preview builds an unsaved repayment schedule for a loan product with method Repay Over Number of Periods, the given tenure as number of periods, rate, amount (also used as current principal), frequency defaulting to Monthly, posting date today, the given repayment start date, no moratorium, and the schedule type of the product, then runs the normal schedule validation. It returns amount, rate, tenure, start date and each period with payment date and principal, interest, total payment and balance, the money values rounded to 2 decimals. A telemetry event records frequency and tenure.

**Edge cases**

- No permission check is made inside the function.
- A missing start date is passed to the date parser as is.

**Evidence** [api.py L21–60](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L21-L60) `get_repayment_schedule`

---

<a id="l-rest-1-166"></a>

### L-REST-1-166 · Bulk update of loan security prices by API

`integration` · trigger `whitelisted API update_loan_security_price` · applies to Loan Security Price · confidence high

The caller needs write permission on Loan Security Price. The input maps each security to a price, `valid_from` and `valid_upto`; a text input is parsed as JSON. For each security the price record found by `loan_security` is overwritten directly, without document validation or hooks. Afterwards the security shortfall process is created, a success message is returned and telemetry records the number of securities.

**Edge cases**

- The API assumes exactly one price record per security; a missing key writes an empty value.
- Date overlap checks and the sanctioned limit refresh of a saved price do not run.

**Evidence** [api.py L63–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L63-L83) `update_loan_security_price`

---

<a id="l-rest-1-167"></a>

### L-REST-1-167 · Due details of a loan as on a date

`report` · trigger `whitelisted API get_due_details` · applies to Loan · confidence high

With read permission on the loan, the API runs the repayment amount calculation for the loan, date and optional disbursement and returns overdue penalty, interest and principal, principal outstanding, total overdue, unaccrued interest, unbooked interest and penalty, oldest due date, charges payable, available security deposit, written off amount and excess amount paid.

**Evidence** [api.py L86–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L86-L111) `get_due_details`

---

<a id="l-rest-1-168"></a>

### L-REST-1-168 · Manual charge: amount basis

`calculation` · trigger `whitelisted API apply_charge` · applies to Loan, Loan Demand · confidence high

Applying a charge needs write permission on the loan and first ensures the charge type exists as an item. On Outstanding Principal takes `percentage` percent of the pending principal; On Total Payable Amount takes that percent of the payable amount for a Loan Closure as of today; Flat takes the given `amount`.

**Conditions**

- A new charge item is created in item group Services as a non stock item.

**Edge cases**

- Any other basis leaves the amount undefined and the call fails.
- No rounding is applied here.

**Formula**

charge = base * percentage / 100

**Evidence** [api.py L114–159](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L114-L159) `apply_charge`; [utils.py L512–521](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L512-L521) `create_charge_master`

---

<a id="l-rest-1-169"></a>

### L-REST-1-169 · Manual charge: invoice or demand

`posting` · trigger `whitelisted API apply_charge` · applies to Loan, Sales Invoice, Loan Demand · confidence high

When the company of the loan has loan accounting enabled, the charge is raised as a sales invoice for the charge on the given applicable date; otherwise a Charges loan demand is created directly with the charge type as subtype, dated the applicable date. A success message with the amount is returned and telemetry records the basis.

**Settings**

- Company.`enable_loan_accounting`

**Evidence** [api.py L114–159](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/api.py#L114-L159) `apply_charge`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-rest-1-170"></a>

### L-REST-1-170 · Mutual fund holding pledged units and status

`state` · trigger `read of virtual fields` · applies to Mutual Fund Holding · confidence high

`pledged_units` is computed from pledges, releases and sales (0 for an unsaved record). `status` is Free when nothing is pledged, Partly Pledged when `units_held` is set and pledged units are less than it, and Pledged otherwise.

**Evidence** [mutual_fund_holding.py L49–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L49-L50) `MutualFundHolding.pledged_units`; [mutual_fund_holding.py L53–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L53-L59) `MutualFundHolding.status`

---

<a id="l-rest-1-171"></a>

### L-REST-1-171 · Mutual fund holding validation order

`validation` · trigger `validate` · applies to Mutual Fund Holding · confidence high

Saving a holding trims the folio number (empty when missing). For an existing record it locks the row and reads pledged units with a lock. It then checks fields fixed once pledged, the scheme, holding type, duplicates and units held, sets the applicant name and sets the title to folio number, a hyphen and the security.

**Evidence** [mutual_fund_holding.py L61–74](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L61-L74) `MutualFundHolding.validate`

---

<a id="l-rest-1-172"></a>

### L-REST-1-172 · Holding identity is fixed while units are pledged

`validation` · trigger `validate` · applies to Mutual Fund Holding · confidence high

While any units are pledged, `applicant_type`, `applicant`, `loan_security` and `folio_number` cannot be changed.

**Refused when**

- A change of one of the fixed fields is refused while units are pledged.

**Evidence** [mutual_fund_holding.py L76–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L76-L85) `MutualFundHolding.validate_fixed_once_pledged`; [mutual_fund_holding.py L15–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L15-L15) `<module>`

---

<a id="l-rest-1-173"></a>

### L-REST-1-173 · Holding must be of a mutual fund scheme

`validation` · trigger `validate` · applies to Mutual Fund Holding, Loan Security · confidence high

The security of a holding must be a Loan Security flagged `is_mutual_fund`.

**Refused when**

- A security that is not a mutual fund scheme is refused.

**Evidence** [mutual_fund_holding.py L87–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L87-L89) `MutualFundHolding.validate_scheme`

---

<a id="l-rest-1-174"></a>

### L-REST-1-174 · Minor and joint folios

`validation` · trigger `validate` · applies to Mutual Fund Holding · confidence high

Units of a folio with holding type Minor cannot be pledged at all. For Joint or Anyone or Survivor holdings `all_holders_signed` must be ticked.

**Refused when**

- A minor folio is refused.
- A joint folio without every holder signature is refused.

**Evidence** [mutual_fund_holding.py L91–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L91-L99) `MutualFundHolding.validate_holding_type`; [mutual_fund_holding.py L12–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L12-L12) `<module>`

---

<a id="l-rest-1-175"></a>

### L-REST-1-175 · One holding per applicant, scheme and folio

`validation` · trigger `validate and schema update` · applies to Mutual Fund Holding · confidence high

Applicant type, applicant, security and folio number must be unique; a duplicate is refused on save and a database unique constraint enforces the same.

**Refused when**

- A second record for the same applicant, scheme and folio is refused, naming the existing one.

**Evidence** [mutual_fund_holding.py L101–117](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L101-L117) `MutualFundHolding.validate_duplicate`; [mutual_fund_holding.py L134–140](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L134-L140) `on_doctype_update`

---

<a id="l-rest-1-176"></a>

### L-REST-1-176 · Units held cannot fall below pledged units

`validation` · trigger `validate` · applies to Mutual Fund Holding · confidence high

When `units_held` is set it must not be less than the units currently pledged from the folio. A zero or empty value is not checked.

**Refused when**

- Units held below the pledged units are refused.

**Evidence** [mutual_fund_holding.py L119–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L119-L125) `MutualFundHolding.validate_units_held`

---

<a id="l-rest-1-177"></a>

### L-REST-1-177 · Holding applicant name

`defaulting` · trigger `validate` · applies to Mutual Fund Holding · confidence high

For a Customer applicant the name is the customer name, for an Employee the employee name; other applicant types leave the field unchanged.

**Evidence** [mutual_fund_holding.py L127–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L127-L131) `MutualFundHolding.set_applicant_name`

---

<a id="l-rest-1-178"></a>

### L-REST-1-178 · Computing pledged units of a folio

`calculation` · trigger `pledged_units, pledge validation, portal` · applies to Mutual Fund Holding, Pledge · confidence high

Pledge rows of the holding on submitted assignments with status Pledge Requested, Pledged, Release Requested or Repossessed are summed per assignment and grouped into buckets by loan, or by applicant when there is no loan. Rows of an excluded assignment are removed from their bucket, then units released and sold in the same bucket are subtracted, each bucket is floored at zero and the buckets are added. Optionally the pledge rows are locked.

**Edge cases**

- Releases and sales of one loan never reduce pledges of another.

**Formula**

sum over buckets of max(pledged - excluded - released - sold, 0)

**Evidence** [mutual_fund_holding.py L143–175](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L143-L175) `get_pledged_units`; [mutual_fund_holding.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L14-L14) `<module>`

---

<a id="l-rest-1-179"></a>

### L-REST-1-179 · Released and sold units per bucket

`calculation` · trigger `pledged units computation` · applies to Loan Security Release, Loan Security Sale · confidence high

Units taken out of a holding are the quantities of unpledge rows on submitted releases with status Approved plus the sold quantities on submitted security sales, grouped by loan or else by applicant type and applicant.

**Evidence** [mutual_fund_holding.py L178–207](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L178-L207) `get_released_and_sold_units`

---

<a id="l-rest-1-180"></a>

### L-REST-1-180 · Which securities are mutual funds

`data-model` · trigger `folio allocation and checks` · applies to Loan Security · confidence high

Of the given security names, blanks are ignored and only those flagged `is_mutual_fund` are returned; an empty list returns nothing.

**Evidence** [folio.py L14–20](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L14-L20) `get_mutual_fund_securities`

---

<a id="l-rest-1-181"></a>

### L-REST-1-181 · Folio balances still pledged

`calculation` · trigger `release and sale validate` · applies to Loan Security Release, Loan Security Sale · confidence high

For the given securities, pledged units are summed per security and holding from submitted assignments with status Pledged or Repossessed, with the earliest pledge time. Units of submitted Approved releases and submitted sales are subtracted and each balance is floored at zero. Rows without a holding are ignored. Balances are ordered by first pledge time, then holding name, so the oldest pledge comes first.

**Edge cases**

- An empty security list gives an empty result.

**Evidence** [folio.py L23–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L23-L114) `get_folio_balances`; [folio.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L11-L11) `<module>`

---

<a id="l-rest-1-182"></a>

### L-REST-1-182 · Folio balances scope: loan or applicant without loan

`calculation` · trigger `release and sale validate` · applies to Loan Security Release, Loan Security Sale · confidence high

With a loan, only pledges, releases and sales of that loan count. Without a loan, only pledges and releases of the applicant that have no loan count and sales are ignored. The current document can be excluded from releases and sales, and the queries can lock the rows.

**Conditions**

- `exclude` is the name of the release or sale being validated.

**Evidence** [folio.py L23–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L23-L114) `get_folio_balances`

---

<a id="l-rest-1-183"></a>

### L-REST-1-183 · Splitting mutual fund rows across folios

`automation` · trigger `release and sale validate` · applies to Loan Security Release, Loan Security Sale · confidence high

Only when some mutual fund row lacks a holding, such rows are allocated to folio balances of the same security in oldest first order, after subtracting units already taken by rows that name a holding. Each quantity field takes at most the free units of the folio, and the folio is charged with the largest of those parts. The first part stays on the original row and further parts become new rows copying it. Rows are reordered and renumbered. Non mutual fund rows and rows already naming a holding are unchanged.

**Steps**

1. Skip if no unallocated mutual fund row
2. Charge named holdings
3. For each unallocated row, take from folios with free units while quantity is left
4. Append the unfilled remainder, or the whole row, without a holding

**Edge cases**

- Quantities are treated as left over only when above zero at 9 decimals.

**Evidence** [folio.py L117–156](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L117-L156) `split_by_folio`; [folio.py L190–191](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L190-L191) `has_units`

---

<a id="l-rest-1-184"></a>

### L-REST-1-184 · Folio units check on release and sale

`validation` · trigger `validate and submit` · applies to Loan Security Release, Loan Security Sale · confidence high

Every mutual fund row must name a mutual fund holding. The units taken per security and holding, taking for each row the largest of its quantity fields, must not exceed the folio balance, compared at 9 decimals.

**Refused when**

- A mutual fund row without a holding is refused because no pledged folio has the units left.
- Taking more units from a folio than are pledged there is refused.

**Evidence** [folio.py L159–183](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L159-L183) `validate_folio_units`; [folio.py L186–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/folio.py#L186-L187) `get_row_units`

---

<a id="l-rest-1-185"></a>

### L-REST-1-185 · Daily mutual fund NAV update

`automation` · trigger `daily scheduler` · applies to Loan Security Price Update · confidence high

Nothing happens unless a NAV adapter is set and it returns prices. For every mutual fund security type, a price update is created for each NAV date found among the pledged schemes of that type. A failure for one date is logged and the job continues.

**Settings**

- Lending Settings.`mutual_fund_nav_adapter`

**Evidence** [nav_job.py L11–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L11-L26) `update_navs`; [hooks.py L241–244](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L241-L244) `<module>`; [registry.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L16-L16) `<module>`

---

<a id="l-rest-1-186"></a>

### L-REST-1-186 · Fetching NAVs from the adapter

`integration` · trigger `daily job and form action` · applies to Lending Settings · confidence high

NAVs are requested for today through the logged adapter call against Lending Settings; no answer means no prices.

**Evidence** [nav_job.py L29–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L29-L31) `fetch_navs`

---

<a id="l-rest-1-187"></a>

### L-REST-1-187 · Creating a price update for one NAV date

`automation` · trigger `daily NAV job` · applies to Loan Security Price Update · confidence high

No update is created when a draft or submitted update already exists for the type and price date. Otherwise a new one lists the active securities of the type; if it has no rows nothing happens. Prices are filled, the document is inserted ignoring permissions and submitted.

**Evidence** [nav_job.py L34–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L34-L51) `create_price_update`

---

<a id="l-rest-1-188"></a>

### L-REST-1-188 · Fetch latest NAV into a draft price update

`integration` · trigger `whitelisted POST from the form` · applies to Loan Security Price Update · confidence high

The user needs write permission and the draft must be valid for fetching. If the adapter answers, prices are filled and the document is saved, returning its name and the number filled; otherwise nothing is returned.

**Evidence** [nav_job.py L55–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L55-L66) `fetch_latest_nav`

---

<a id="l-rest-1-189"></a>

### L-REST-1-189 · Filling NAV prices into the items

`calculation` · trigger `daily job and form fetch` · applies to Loan Security Price Update · confidence high

Only NAVs dated exactly the price date and above zero are used, keyed by trimmed scheme code. Each active security of the type that has a scheme code and a NAV gets the price on its row, adding the row if missing. If none is filled the action is refused. Rows without a positive price are then removed.

**Refused when**

- No NAV of the price date for any security of the type is refused.

**Evidence** [nav_job.py L69–91](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L69-L91) `fill_prices`; [nav_job.py L94–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L94-L99) `navs_on`; [nav_job.py L116–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L116-L126) `get_securities_to_price`

---

<a id="l-rest-1-190"></a>

### L-REST-1-190 · When NAVs may be fetched into an update

`validation` · trigger `fetch latest NAV` · applies to Loan Security Price Update · confidence high

The update must be a draft, have a price date, and its security type must be flagged `is_mutual_fund`.

**Refused when**

- A submitted or cancelled update is refused.
- A missing price date is refused.
- A type that is not a mutual fund is refused.

**Evidence** [nav_job.py L102–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L102-L113) `validate_price_update`

---

<a id="l-rest-1-191"></a>

### L-REST-1-191 · Pledged scheme codes of a type

`calculation` · trigger `daily NAV job` · applies to Loan Security Price Update · confidence high

The schemes considered are the trimmed scheme codes of the pledged securities of the type; securities without a code are skipped.

**Evidence** [nav_job.py L129–142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L129-L142) `get_pledged_scheme_codes`

---

<a id="l-rest-1-192"></a>

### L-REST-1-192 · Which NAV dates get a price update

`calculation` · trigger `daily NAV job` · applies to Loan Security Price Update · confidence high

For each pledged scheme the latest date with a positive NAV is taken; the distinct dates are processed in ascending order, one update per date.

**Evidence** [nav_job.py L145–155](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/nav_job.py#L145-L155) `get_nav_dates`

---

<a id="l-rest-1-193"></a>

### L-REST-1-193 · Mutual fund checks on assignment save

`validation` · trigger `validate and update after submit` · applies to Loan Security Assignment · confidence high

Mutual fund rows are always checked for holding and lock in; holding and purchase date are compulsory only when the assignment is submitted and its status is not Pledge Requested.

**Evidence** [pledge.py L15–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L15-L17) `validate_mutual_fund_lines`

---

<a id="l-rest-1-194"></a>

### L-REST-1-194 · Direct pledge without a loan application

`validation` · trigger `before submit` · applies to Loan Security Assignment · confidence high

An assignment submitted without a loan application must have complete mutual fund details and a marked lien. With a loan application these are deferred.

**Evidence** [pledge.py L20–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L20-L24) `validate_direct_pledge`

---

<a id="l-rest-1-195"></a>

### L-REST-1-195 · Pledge of an application checked when the loan uses it

`validation` · trigger `requested pledge validation on the loan` · applies to Loan, Loan Security Assignment · confidence high

The requested assignment of a loan application is reloaded and must have complete mutual fund details and a marked lien; errors are titled with the assignment name.

**Evidence** [pledge.py L27–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L27-L31) `validate_application_pledge`; [loan.py L701–702](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L701-L702) `Loan.validate_requested_pledge`

---

<a id="l-rest-1-196"></a>

### L-REST-1-196 · Mutual fund flag copied to securities of a type

`automation` · trigger `type on update` · applies to Loan Security Type, Loan Security · confidence high

When `is_mutual_fund` of a security type changes, the flag is bulk written to every Loan Security of that type, bypassing document hooks.

**Evidence** [pledge.py L34–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L34-L42) `update_securities`; [loan_security_type.py L36–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L36-L37) `LoanSecurityType.on_update`

---

<a id="l-rest-1-197"></a>

### L-REST-1-197 · Row checks for mutual fund pledge lines

`validation` · trigger `validate` · applies to Loan Security Assignment, Pledge · confidence high

Only rows whose security is a mutual fund are checked. The pledge date is the pledge time, or today. Each row is checked for required details when demanded, for its holding when named, and for lock in; units are then totalled per holding and checked against the folio.

**Evidence** [pledge.py L45–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L45-L61) `validate_lines`

---

<a id="l-rest-1-198"></a>

### L-REST-1-198 · Folio and purchase date are compulsory

`validation` · trigger `assignment submit` · applies to Pledge · confidence high

A mutual fund pledge row needs a mutual fund holding, and a purchase date too when the security has a lock in period.

**Refused when**

- A missing holding or purchase date is refused, naming the row and security.

**Evidence** [pledge.py L64–73](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L64-L73) `validate_details`

---

<a id="l-rest-1-199"></a>

### L-REST-1-199 · Pledge row holding must match applicant and security

`validation` · trigger `validate` · applies to Pledge, Mutual Fund Holding · confidence high

The named holding must belong to the applicant type and applicant of the assignment and hold the security of the row.

**Refused when**

- A holding of another applicant is refused.
- A holding of a different security is refused.

**Evidence** [pledge.py L76–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L76-L99) `validate_holding`

---

<a id="l-rest-1-200"></a>

### L-REST-1-200 · Pledged units cannot exceed units held in the folio

`validation` · trigger `validate` · applies to Pledge, Mutual Fund Holding · confidence high

The holding is locked; if its units held are empty or zero there is no check. Units pledged by other assignments plus the units on this one must not exceed units held. For an already submitted assignment the units on this one are what it still holds after releases and sales.

**Refused when**

- Exceeding the folio units is refused, stating the units still available (not below zero).

**Evidence** [pledge.py L102–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L102-L122) `validate_units_held`

---

<a id="l-rest-1-201"></a>

### L-REST-1-201 · Units a submitted pledge still holds

`calculation` · trigger `validation of a submitted assignment` · applies to Pledge · confidence high

Remaining units are all pledged units of the holding minus those pledged elsewhere, plus any units on this document that are not yet saved (never negative).

**Formula**

pledged(all) - elsewhere + max(units - saved units, 0)

**Evidence** [pledge.py L138–154](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L138-L154) `get_remaining_units`

---

<a id="l-rest-1-202"></a>

### L-REST-1-202 · Lock in check

`validation` · trigger `validate` · applies to Pledge · confidence high

When the security has lock in days and the row has a purchase date, the lock in ends that many days after purchase; it must not end after the pledge date.

**Refused when**

- Units still locked in are refused with the unlock date.

**Edge cases**

- Ending on the pledge date is allowed.

**Evidence** [pledge.py L125–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L125-L135) `validate_lock_in`

---

<a id="l-rest-1-203"></a>

### L-REST-1-203 · Lock in days of mutual fund securities

`data-model` · trigger `pledge validation` · applies to Loan Security, Loan Security Type · confidence high

Only securities whose type is a mutual fund are returned, each with its `lock_in_days` as a whole number (empty is 0).

**Evidence** [pledge.py L157–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/pledge.py#L157-L171) `get_mutual_fund_lock_in`

---

<a id="l-rest-1-204"></a>

### L-REST-1-204 · Registry and NAV adapter contract

`integration` · trigger `adapter implementation` · applies to Mutual Fund Holding · confidence high

A registry adapter must implement sending a consent OTP (returns `request_id`), fetching holdings (scheme code and name, folio, units, free units, holding mode and type, purchase lots), requesting a lien (returns `request_id`), confirming it (lien reference per row), revoking it (release reference per row) and invoking it (redemption reference and per security units, NAV, exit load and taxes). A NAV adapter returns scheme code, NAV and date for each scheme at its latest date.

**Refused when**

- Sending the consent OTP is not implemented on the base adapter.
- Fetching holdings is not implemented on the base adapter.
- Requesting a lien is not implemented on the base adapter.
- Confirming a lien is not implemented on the base adapter.
- Revoking a lien is not implemented on the base adapter.
- Invoking a lien is not implemented on the base adapter.
- Fetching NAVs is not implemented on the base adapter.

**Porting notes**

- The base methods only signal that they are not implemented.

**Evidence** [registry.py L25–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L25-L27) `RegistryAdapter.send_otp`; [registry.py L29–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L29-L32) `RegistryAdapter.fetch_holdings`; [registry.py L34–36](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L34-L36) `RegistryAdapter.mark_lien`; [registry.py L38–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L38-L40) `RegistryAdapter.confirm_lien`; [registry.py L42–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L42-L44) `RegistryAdapter.revoke_lien`; [registry.py L46–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L46-L49) `RegistryAdapter.invoke_lien`; [registry.py L57–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L57-L59) `NavAdapter.fetch_navs`

---

<a id="l-rest-1-205"></a>

### L-REST-1-205 · Calling a mutual fund adapter

`integration` · trigger `registry and NAV operations` · applies to Integration Request, Lending Settings · confidence high

The configured adapter key is read from Lending Settings; none configured is refused. Every call, including repeats, is logged as a new Integration Request and then run. On any failure the request is marked failed and either a Refused error is raised (portal use) or a red message is shown and nothing is returned. On success the output is stored and returned.

**Refused when**

- A missing adapter setting is refused.
- With the refuse option an adapter failure is raised to the caller.

**Evidence** [registry.py L66–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L66-L98) `call`; [registry.py L62–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L62-L63) `get_adapter_key`

---

<a id="l-rest-1-206"></a>

### L-REST-1-206 · Lien lines and registry use

`data-model` · trigger `lien handling` · applies to Pledge · confidence high

A pledge row needs a lien when it is a mutual fund held as Statement of Account. A registry is in use when the registry adapter setting is filled.

**Evidence** [registry.py L101–102](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L101-L102) `is_lien_line`; [registry.py L105–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L105-L106) `uses_registry`; [registry.py L17–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L17-L17) `<module>`

---

<a id="l-rest-1-207"></a>

### L-REST-1-207 · Adapter choices and setup flags

`permission` · trigger `whitelisted GET` · applies to Lending Settings · confidence high

Listing the registry and NAV adapter keys needs read permission on Lending Settings. The setup query, open to any logged in caller, reports whether a registry and a NAV adapter are configured.

**Evidence** [registry.py L110–115](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L110-L115) `adapter_choices`; [registry.py L119–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L119-L120) `get_setup`

---

<a id="l-rest-1-208"></a>

### L-REST-1-208 · Permission checked document load for registry actions

`permission` · trigger `whitelisted registry actions` · applies to Loan Security Assignment, Loan Security Release, Loan Security Sale · confidence high

Registry actions load the named document and require write permission on it by default.

**Evidence** [registry.py L123–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L123-L126) `get_doc_for`

---

<a id="l-rest-1-209"></a>

### L-REST-1-209 · Applicant contact sent to the registry

`integration` · trigger `lien request` · applies to Loan Security Assignment · confidence high

Only a Customer applicant contributes contact data: tax id, mobile number and name from the customer record; other applicant types send none.

**Evidence** [registry.py L129–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L129-L139) `get_applicant_contact`

---

<a id="l-rest-1-210"></a>

### L-REST-1-210 · Sending the holdings consent OTP

`integration` · trigger `whitelisted POST send_holdings_otp` · applies to Loan Security Assignment · confidence high

The tax id is trimmed and upper cased and sent with the mobile number to the registry; the request id is returned, or nothing if the call failed.

**Evidence** [registry.py L146–149](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L146-L149) `send_holdings_otp`

---

<a id="l-rest-1-211"></a>

### L-REST-1-211 · Fetching holdings with the OTP

`integration` · trigger `whitelisted POST fetch_holdings` · applies to Loan Security Assignment · confidence high

The tax id is normalised the same way and sent with request id and OTP. A failed call returns nothing; otherwise the holdings are matched to loan securities.

**Evidence** [registry.py L153–163](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L153-L163) `fetch_holdings`

---

<a id="l-rest-1-212"></a>

### L-REST-1-212 · Matching registry holdings to securities

`automation` · trigger `holdings fetch, portal` · applies to Loan Security · confidence high

Holdings are matched by scheme code to securities that are not disabled and are flagged mutual fund. A match sets `loan_security` and `lock_in_days` on the holding; unmatched ones get none and 0.

**Evidence** [registry.py L166–180](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L166-L180) `match_holdings`

---

<a id="l-rest-1-213"></a>

### L-REST-1-213 · Adding fetched holdings to an assignment

`automation` · trigger `whitelisted POST add_holdings` · applies to Loan Security Assignment · confidence high

On a draft assignment each selected line is appended as a pledge row. On a submitted assignment in Pledge Requested the existing rows are filled instead. Other states are refused. The document is saved and its name returned.

**Refused when**

- Adding to an assignment in any other state is refused.

**Evidence** [registry.py L184–197](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L184-L197) `add_holdings`

---

<a id="l-rest-1-214"></a>

### L-REST-1-214 · Saving a mutual fund holding from a fetched line

`automation` · trigger `add holdings, fill requested rows` · applies to Mutual Fund Holding · confidence high

The holding is found by applicant type, applicant, security and folio number, or created. Holding mode and type are overwritten; units held is replaced only when the line units are non zero. When lots are supplied they replace the stored lots and the fetch time is stamped. It is saved ignoring permissions.

**Evidence** [registry.py L200–223](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L200-L223) `save_holding`

---

<a id="l-rest-1-215"></a>

### L-REST-1-215 · Pledge row built from a fetched line

`defaulting` · trigger `add holdings on a draft` · applies to Pledge · confidence high

A new row takes the security, the chosen quantity, the holding saved from the line and the purchase date.

**Evidence** [registry.py L226–232](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L226-L232) `get_pledge_line`

---

<a id="l-rest-1-216"></a>

### L-REST-1-216 · Filling requested pledge rows

`automation` · trigger `add holdings on a Pledge Requested assignment` · applies to Pledge · confidence high

Only the first line per security is used. Each row with a line for its security gets the holding and purchase date; quantity is not changed and other rows stay.

**Evidence** [registry.py L235–245](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L235-L245) `fill_requested_lines`

---

<a id="l-rest-1-217"></a>

### L-REST-1-217 · Requesting a lien from the desk

`integration` · trigger `whitelisted POST request_lien` · applies to Loan Security Assignment · confidence high

The action needs write permission on the assignment and then sends the lien OTP.

**Evidence** [registry.py L252–253](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L252-L253) `request_lien`

---

<a id="l-rest-1-218"></a>

### L-REST-1-218 · Sending the lien OTP

`state` · trigger `request lien, portal borrower consent` · applies to Loan Security Assignment · confidence high

A lien cannot be requested once marked, or for a submitted assignment that is not Pledge Requested, or when no row is a Statement of Account mutual fund, or when such a row lacks a folio number. Contact data and lines are sent; on success `lien_status` becomes OTP Sent and the request id is stored.

**Refused when**

- An already marked lien is refused.
- A submitted pledge that is not Pledge Requested is refused.
- No eligible mutual fund row is refused.
- A row without folio number is refused.

**Evidence** [registry.py L256–275](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L256-L275) `send_lien_otp`; [secured.py L846–846](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/portal/secured.py#L846-L846) `<module>`

---

<a id="l-rest-1-219"></a>

### L-REST-1-219 · Lien lines sent to the registry

`data-model` · trigger `lien OTP request and confirmation` · applies to Pledge · confidence high

Each eligible row sends its row id, row number, scheme code of the security, folio number and quantity as units.

**Evidence** [registry.py L300–311](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L300-L311) `get_lien_lines`

---

<a id="l-rest-1-220"></a>

### L-REST-1-220 · Confirming a lien

`integration` · trigger `whitelisted POST confirm_lien` · applies to Loan Security Assignment · confidence high

The desk action needs write permission on the Loan Security Assignment named in the request, then runs the step that applies the borrower OTP to the requested lien (`apply_lien_otp`, described in [L-REST-1-221](/kb/rules/l-rest-1-2/#l-rest-1-221)) and returns its result.

**Evidence** [registry.py L279–280](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L279-L280) `confirm_lien`

---

<a id="l-rest-1-221"></a>

### L-REST-1-221 · Applying the lien OTP

`state` · trigger `confirm lien, portal` · applies to Loan Security Assignment, Pledge · confidence high

The lien status must be OTP Sent. On a successful answer each returned row gets its `lien_reference` and `lien_status` becomes Marked, written directly. A failed call changes nothing.

**Refused when**

- Confirming without a pending lien request is refused.

**Evidence** [registry.py L283–297](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L283-L297) `apply_lien_otp`; [secured.py L885–885](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/portal/secured.py#L885-L885) `<module>`

---

<a id="l-rest-1-222"></a>

### L-REST-1-222 · Lien must be marked before pledging

`validation` · trigger `direct pledge submit, application pledge` · applies to Loan Security Assignment · confidence high

When a registry is configured and the lien is not Marked, an assignment with any Statement of Account mutual fund row cannot be pledged.

**Refused when**

- An unmarked lien is refused, titled Lien Not Marked unless a title is given.

**Evidence** [registry.py L314–323](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L314-L323) `validate_lien_marked`

---

<a id="l-rest-1-223"></a>

### L-REST-1-223 · Revoking liens on a release

`integration` · trigger `whitelisted POST revoke_lien` · applies to Loan Security Release · confidence high

Only a submitted release with status Requested qualifies. Lines are mutual fund rows without a release reference whose security is held as Statement of Account for the loan; none is refused. The registry receives scheme code, units and the existing lien references, and each returned row gets its `release_reference`. The count of references is returned.

**Refused when**

- A release not submitted and Requested is refused.
- A release with no line awaiting revocation is refused.

**Evidence** [registry.py L330–363](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L330-L363) `revoke_lien`

---

<a id="l-rest-1-224"></a>

### L-REST-1-224 · Release approval requires revoked liens

`validation` · trigger `approval before update after submit` · applies to Loan Security Release · confidence high

When a registry is configured, every mutual fund row held as Statement of Account needs a release reference before the release can be approved.

**Refused when**

- A row without a release reference is refused.

**Evidence** [registry.py L366–376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L366-L376) `validate_lien_revoked`

---

<a id="l-rest-1-225"></a>

### L-REST-1-225 · Mutual fund rows of a child table

`calculation` · trigger `lien revoke, redemption checks` · applies to Loan Security · confidence high

Rows whose security is flagged mutual fund are returned with that security scheme code attached.

**Evidence** [registry.py L379–393](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L379-L393) `get_mutual_fund_rows`

---

<a id="l-rest-1-226"></a>

### L-REST-1-226 · Pledged lines, lien references and statement holding of a loan

`calculation` · trigger `revoke, redemption` · applies to Loan Security Assignment, Pledge · confidence high

The pledged lines of a loan and security are the pledge rows of submitted assignments with status Pledged for the loan. Lien references are the non empty ones among them. The security is a statement holding when any such line has holding mode Statement of Account.

**Evidence** [registry.py L396–405](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L396-L405) `get_pledged_lines`; [registry.py L408–409](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L408-L409) `get_lien_references`; [registry.py L412–413](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L412-L413) `is_statement_holding`

---

<a id="l-rest-1-227"></a>

### L-REST-1-227 · Requesting redemption for a security sale

`integration` · trigger `whitelisted POST request_redemption` · applies to Loan Security Sale · confidence high

Only a draft sale without a redemption reference qualifies. Items are Statement of Account mutual fund rows with positive quantity; none is refused. The registry is asked to redeem them. For each returned security, the item row sold quantity and sale price take the redeemed units and NAV, and exit load plus taxes are added to the sale `deductions`. The redemption reference is stored and the sale saved.

**Refused when**

- A non draft sale is refused.
- A repeated request is refused.
- A sale with no eligible item is refused.

**Edge cases**

- A failed adapter call leaves the sale unchanged.

**Evidence** [registry.py L420–464](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L420-L464) `request_redemption`

---

<a id="l-rest-1-228"></a>

### L-REST-1-228 · Sale submission requires redemption

`validation` · trigger `sale validation` · applies to Loan Security Sale · confidence high

With a registry configured and no redemption reference, a sale that sells units of a Statement of Account mutual fund cannot be submitted.

**Refused when**

- A missing redemption request is refused.

**Evidence** [registry.py L467–475](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/registry.py#L467-L475) `validate_redemption`; [loan_security_sale.py L91–91](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L91-L91) `<module>`

---

<a id="l-rest-1-229"></a>

### L-REST-1-229 · Sample adapter helpers

`integration` · trigger `developer mode only` · applies to Mutual Fund Holding · confidence high

Sample adapters derive numbers from a SHA-256 digest of their inputs; references are a prefix and 8 digits with a random part. Only OTP 123456 is accepted. The sample works from securities flagged mutual fund, not disabled and with a scheme code, ordered by name.

**Refused when**

- A wrong or expired OTP is refused.

**Porting notes**

- Test stand-in; not business logic to port.

**Evidence** [sample.py L27–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L27-L28) `digest`; [sample.py L31–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L31-L32) `reference`; [sample.py L35–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L35-L37) `check_otp`; [sample.py L40–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L40-L46) `get_mutual_fund_securities`; [sample.py L20–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L20-L24) `<module>`

---

<a id="l-rest-1-230"></a>

### L-REST-1-230 · Sample registry holdings

`integration` · trigger `developer mode only` · applies to Mutual Fund Holding · confidence high

After the OTP check the sample returns one folio derived from the tax id holding every sample security plus an unlisted scheme of 750 units bought 1 year ago. Units are 500 plus a digest remainder below 4500; a security with lock in has a 0.6 share of its units (rounded) bought 4 years ago and the rest 180 days ago, otherwise one lot 2 years old. Free units subtract units already pledged in that folio. All are Statement of Account, Single holdings.

**Porting notes**

- Test stand-in.

**Evidence** [sample.py L55–71](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L55-L71) `SampleRegistryAdapter.fetch_holdings`; [sample.py L73–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L73-L94) `SampleRegistryAdapter.get_holding`

---

<a id="l-rest-1-231"></a>

### L-REST-1-231 · Sample registry consent and lien operations

`integration` · trigger `developer mode only` · applies to Loan Security Assignment · confidence high

The sample issues request ids for consent and lien requests, checks the OTP when confirming a lien and returns a reference per row for lien and revocation.

**Porting notes**

- Test stand-in.

**Evidence** [sample.py L52–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L52-L53) `SampleRegistryAdapter.send_otp`; [sample.py L96–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L96-L97) `SampleRegistryAdapter.mark_lien`; [sample.py L99–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L99-L106) `SampleRegistryAdapter.confirm_lien`; [sample.py L108–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L108-L114) `SampleRegistryAdapter.revoke_lien`

---

<a id="l-rest-1-232"></a>

### L-REST-1-232 · Sample redemption pricing

`calculation` · trigger `developer mode only` · applies to Loan Security Sale · confidence high

The sample redeems at the current security price times 0.98 rounded to 4 decimals. Value is units times that NAV; exit load is 0.01 of value and taxes 0.00001 of value, each rounded to 2 decimals.

**Porting notes**

- Test stand-in.

**Evidence** [sample.py L116–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L116-L130) `SampleRegistryAdapter.invoke_lien`; [sample.py L22–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L22-L24) `<module>`

---

<a id="l-rest-1-233"></a>

### L-REST-1-233 · Sample NAV feed

`integration` · trigger `developer mode only` · applies to Loan Security Price Update · confidence high

The sample NAV is dated the last weekday on or before the requested date. Securities with a current price get that price moved by a digest based drift between minus and plus 100 basis points of 10000, rounded to 4 decimals.

**Porting notes**

- Test stand-in.

**Evidence** [sample.py L136–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L136-L148) `SampleNavAdapter.fetch_navs`; [sample.py L151–154](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L151-L154) `last_weekday`

---

<a id="l-rest-1-234"></a>

### L-REST-1-234 · Units already pledged in a sample folio

`calculation` · trigger `sample holdings` · applies to Pledge · confidence high

The quantities of pledge rows of the security and folio on submitted assignments with status Pledged are summed.

**Evidence** [sample.py L157–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/mutual_fund/sample.py#L157-L171) `get_pledged_units`

---

<a id="l-rest-1-235"></a>

### L-REST-1-235 · Journal Entry Account reference type gains Loan Interest Accrual

`automation` · trigger `after install` · applies to Journal Entry · confidence high

The option Loan Interest Accrual is appended to the reference type choices of Journal Entry Account, extending an existing property setter only if it lacks it, or creating one from the field options.

**Evidence** [install.py L310–337](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L310-L337) `make_property_setter_for_journal_entry`

---

<a id="l-rest-1-236"></a>

### L-REST-1-236 · Installation steps

`automation` · trigger `after install` · applies to Company · confidence high

Installing creates the loan custom fields without validating them, extends the journal reference types, adds the shipped rule scripts, adverse action reasons, roles and workflows, and ensures print formats.

**Evidence** [install.py L340–346](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L340-L346) `after_install`

---

<a id="l-rest-1-237"></a>

### L-REST-1-237 · Uninstall removes custom fields

`automation` · trigger `before uninstall` · applies to Company · confidence high

Before uninstall the custom fields added by the application are deleted.

**Evidence** [install.py L349–350](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L349-L350) `before_uninstall`

---

<a id="l-rest-1-238"></a>

### L-REST-1-238 · Server scripts are added only when missing

`automation` · trigger `install and patch` · applies to Server Script · confidence high

Each shipped rule script is created as a Workflow Task server script ignoring permissions; an existing script of that name is never overwritten, so site edits win.

**Evidence** [install.py L387–401](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L387-L401) `add_server_scripts`

---

<a id="l-rest-1-239"></a>

### L-REST-1-239 · Adverse action reasons are added only when missing

`automation` · trigger `install` · applies to Adverse Action Reason · confidence high

Each shipped reason code is inserted with its description unless a record of that code exists.

**Evidence** [install.py L418–426](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L418-L426) `add_adverse_action_reasons`

---

<a id="l-rest-1-240"></a>

### L-REST-1-240 · Roles, workflow actions, task sets and workflows created when missing

`automation` · trigger `install` · applies to Workflow, Role · confidence high

Missing roles, workflow action masters, transition task sets and workflows are created ignoring permissions; existing ones are left as they are. States are created before each new workflow.

**Evidence** [install.py L530–550](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L530-L550) `add_roles_and_workflows`; [install.py L553–558](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L553-L558) `add_workflow_states`

---
