---
title: "L-REST-2: rules 121 to 236"
description: "Rule catalogue for Loan security, collateral, origination, integrations and reports (part 2), part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [Loan security, collateral, origination, integrations and reports (part 2)](/kb/lending/l-rest-2/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-rest-2-121"></a>

### L-REST-2-121 · Statement of Account ordering and grouped view

`report` · trigger `report:Loan Statement of Account` · applies to Loan · confidence high

All lines are sorted by date and then by their type order. In the Grouped view lines with the same date, transaction type and loan are merged, adding debits and credits, with blank remarks and no linked transaction. The output is the opening row, the lines, the total row and the closing row.

**Evidence** [loan_statement_of_account.py L94–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L94-L111) `get_data`; [loan_statement_of_account.py L182–201](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L182-L201) `group_entries`

**Tests cited** `TestLoanStatementOfAccount.test_loan_statement_of_account_groups_entries`, `TestLoanStatementOfAccount.test_loan_statement_of_account_returns_expected_rows`

---

<a id="l-rest-2-122"></a>

### L-REST-2-122 · Statement of Account running balance

`calculation` · trigger `report:Loan Statement of Account` · applies to Loan · confidence high

Each row gets a running balance of debit less credit and the company currency. The balance restarts at 0 on every row without a posting date, which are the opening, total and closing rows, so the period lines accumulate on the opening balance, the total row shows the net period movement and the closing row the closing balance.

**Formula**

balance = balance + debit - credit

**Evidence** [loan_statement_of_account.py L167–179](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L167-L179) `get_result_as_list`; [loan_statement_of_account.py L103–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L103-L111) `get_data`

**Tests cited** `TestLoanStatementOfAccount.test_loan_statement_of_account_grouped_view_keeps_running_balance`

---

<a id="l-rest-2-123"></a>

### L-REST-2-123 · LTV by Loan: loan selection

`report` · trigger `report:LTV by Loan` · applies to Loan · confidence high

The report covers secured loans of the company whose status is Disbursed or Partially Disbursed, narrowed by applicant and loan product when given, and only those the user is permitted to list.

**Edge cases**

- A loan in status Active is not included.

**Evidence** [ltv_by_loan.py L66–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/ltv_by_loan/ltv_by_loan.py#L66-L75) `get_loans`; [loan_security_shortfall.py L49–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L49-L62) `<module>`

---

<a id="l-rest-2-124"></a>

### L-REST-2-124 · LTV by Loan: collateral valuation

`calculation` · trigger `report:LTV by Loan` · applies to Loan, Loan Security · confidence high

Each loan is valued from its current pledged quantities, ignoring quantities of 0 or less. Value is quantity times the currently valid price (a security without one is valued at 0 and flags prices as missing). The allowed amount adds value times the loan to value ratio over 100, where the security own ratio is used and the security type ratio when that is zero. The sell amount adds value times the sell ratio (100 when none) over 100.

**Formula**

security_value = sum(price * qty); allowed_amount = sum(value * ltv / 100); sell_amount = sum(value * (sell_ltv or 100) / 100)

**Evidence** [ltv_by_loan.py L26–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/ltv_by_loan/ltv_by_loan.py#L26-L39) `get_data`; [loan_security_shortfall.py L65–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L65-L92) `CollateralValuation`; [loan_security_shortfall.py L95–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L95-L98) `get_current_price_map`; [loan_security_price.py L121–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L121-L130) `get_current_prices`; [loan_security_shortfall.py L321–341](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L321-L341) `get_ltv_ratio_map`; [loan_security_release.py L301–303](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L301-L303) `get_current_pledges_by_loan`

---

<a id="l-rest-2-125"></a>

### L-REST-2-125 · LTV by Loan: row figures and filter

`calculation` · trigger `report:LTV by Loan` · applies to Loan · confidence high

Outstanding is the pending principal of the loan. With `only_above_ltv`, a loan is skipped unless outstanding less allowed amount, rounded to 2 decimals, is above 0. Headroom is allowed amount less outstanding. Current LTV is outstanding over collateral value times 100, the LTV limit is allowed amount over value times 100, both 0 when the value is 0, and the sell LTV is shown only when some security has a sell level. Rows are sorted by current LTV, highest first.

**Formula**

headroom = allowed_amount - outstanding; current_ltv = outstanding / security_value * 100

**Evidence** [ltv_by_loan.py L21–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/ltv_by_loan/ltv_by_loan.py#L21-L23) `execute`; [ltv_by_loan.py L26–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/ltv_by_loan/ltv_by_loan.py#L26-L63) `get_data`; [loan_security_shortfall.py L109–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L109-L110) `get_current_ltv`; [loan_security_shortfall.py L101–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L101-L106) `get_outstanding_amount`; [loan_repayment.py L2907–2942](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2942) `get_pending_principal_amount`

**Tests cited** `TestLTVByLoan.test_loan_above_ltv`

---

<a id="l-rest-2-126"></a>

### L-REST-2-126 · LTV by Loan: open shortfall columns

`report` · trigger `report:LTV by Loan` · applies to Loan Security Shortfall · confidence high

Each row also shows the name and status of the loan shortfall record whose status is Pending, Notified, Escalated or Sale Triggered; when a loan has several, the last one returned wins.

**Evidence** [ltv_by_loan.py L78–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/ltv_by_loan/ltv_by_loan.py#L78-L86) `get_open_shortfall_map`; [ltv_by_loan.py L39–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/ltv_by_loan/ltv_by_loan.py#L39-L61) `get_data`; [loan_security_shortfall.py L49–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L49-L62) `<module>`

---

<a id="l-rest-2-127"></a>

### L-REST-2-127 · Past Cashflow Report requires a date

`validation` · trigger `report:Past Cashflow Report` · applies to Loan Repayment · confidence high

The Past Cashflow Report refuses to run when no `as_on_date` filter is supplied, and reads no repayments until a date is given.

**Refused when**

- No date is selected; the user is asked to select one.

**Evidence** [past_cashflow_report.py L6–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/past_cashflow_report/past_cashflow_report.py#L6-L10) `execute`; [past_cashflow_report.py L63–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/past_cashflow_report/past_cashflow_report.py#L63-L67) `get_data`

**Tests cited** `TestPastCashflowReport.test_past_cashflow_report_validates_required_filters`

---

<a id="l-rest-2-128"></a>

### L-REST-2-128 · Past Cashflow Report aggregation

`report` · trigger `report:Past Cashflow Report` · applies to Loan Repayment · confidence high

Submitted repayments posted on or before the date, excluding Interest Waiver, Penalty Waiver and Charges Waiver, are summed per loan: principal paid, interest paid, `unbooked_interest_paid` shown as additional interest, charges, penalty and excess amount, empty sums shown as 0. Rows are ordered by loan and may be narrowed by company, loan product, applicant and loan.

**Edge cases**

- The applicant type filter is not applied.

**Evidence** [past_cashflow_report.py L63–117](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/past_cashflow_report/past_cashflow_report.py#L63-L117) `get_data`

**Tests cited** `TestPastCashflowReport.test_past_cashflow_report_returns_expected_aggregated_row`

---

<a id="l-rest-2-129"></a>

### L-REST-2-129 · Pledged Collateral: loans covered

`report` · trigger `report:Pledged Collateral` · applies to Loan · confidence high

The report covers submitted secured loans of the company not in status Closed that the user may list, optionally one loan or one applicant.

**Evidence** [pledged_collateral.py L65–73](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/pledged_collateral/pledged_collateral.py#L65-L73) `get_loans`

---

<a id="l-rest-2-130"></a>

### L-REST-2-130 · Pledged Collateral rows

`calculation` · trigger `report:Pledged Collateral` · applies to Loan, Loan Security · confidence high

For each loan there is one row per security whose pledged quantity is above 0 and whose type matches the type filter when set. The row shows security name and type, quantity, the currently valid price and its validity, value (quantity times price, 0 without a price), the loan to value ratio (security own, else type) and the allowed amount (value times ratio over 100), in company currency.

**Formula**

value = qty * price; allowed_amount = value * ltv / 100

**Evidence** [pledged_collateral.py L19–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/pledged_collateral/pledged_collateral.py#L19-L21) `execute`; [pledged_collateral.py L24–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/pledged_collateral/pledged_collateral.py#L24-L62) `get_data`; [pledged_collateral.py L76–82](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/pledged_collateral/pledged_collateral.py#L76-L82) `get_security_map`; [loan_security_price.py L121–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L121-L130) `get_current_prices`; [loan_security_shortfall.py L321–341](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L321-L341) `get_ltv_ratio_map`; [loan_security_release.py L301–303](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L301-L303) `get_current_pledges_by_loan`

**Tests cited** `TestPledgedCollateral.test_shows_quantity_left_after_a_sale`, `TestPledgedCollateral.test_counting_many_loans_at_once_matches_counting_each`

---

<a id="l-rest-2-131"></a>

### L-REST-2-131 · Shortfall Ageing: shortfalls selected

`report` · trigger `report:Shortfall Ageing` · applies to Loan Security Shortfall · confidence high

Shortfalls with the chosen status, or else any open status (Pending, Notified, Escalated, Sale Triggered), are listed oldest creation first. They belong to the company through their loan, or, when they have no loan, through an applicant that has a Sanctioned Loan Amount record in the company. An applicant filter narrows further.

**Evidence** [shortfall_ageing.py L15–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L15-L17) `execute`; [shortfall_ageing.py L45–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L45-L84) `get_shortfalls`; [loan_security_shortfall.py L49–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L49-L62) `<module>`

**Tests cited** `TestShortfallAgeing.test_applicant_shortfall_shows_under_its_customers_company`

---

<a id="l-rest-2-132"></a>

### L-REST-2-132 · Shortfall Ageing: permission filtering

`permission` · trigger `report:Shortfall Ageing` · applies to Loan Security Shortfall · confidence high

A shortfall with a loan is shown only if the user may list that loan; one without a loan only if the user may read the applicant as a Customer.

**Evidence** [shortfall_ageing.py L87–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L87-L95) `filter_permitted`

**Tests cited** `TestShortfallAgeing.test_reader_restricted_to_another_company_sees_no_rows`

---

<a id="l-rest-2-133"></a>

### L-REST-2-133 · Shortfall Ageing: ages and linked sale

`calculation` · trigger `report:Shortfall Ageing` · applies to Loan Security Shortfall, Loan Security Sale · confidence high

Days open is today less the creation date. The ageing label is the first band whose upper limit is not exceeded (up to 7 days 0-7, up to 15 days 8-15, up to 30 days 16-30), otherwise 31+. Days past cure by is today less `cure_by`, negative before that date and empty without one. The linked sale is the latest created non-cancelled Loan Security Sale of the shortfall, with its status.

**Formula**

days_open = today - creation date; days_past_cure_by = today - cure_by

**Evidence** [shortfall_ageing.py L20–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L20-L42) `get_data`; [shortfall_ageing.py L110–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L110-L114) `get_bucket`; [shortfall_ageing.py L98–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L98-L107) `get_sale_map`; [shortfall_ageing.py L12–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L12-L12) `<module>`

**Tests cited** `TestShortfallAgeing.test_open_shortfall_with_its_age`, `TestShortfallAgeing.test_buckets`

---

<a id="l-rest-2-134"></a>

### L-REST-2-134 · Decision context: application inputs

`defaulting` · trigger `called-by:build_variable_context` · applies to Loan Lead, Loan Application, Loan Decision · confidence high

The engine builds a set of named variables from a Loan Lead or a Loan Application. `loan_amount` and `tenure` are included only when positive; tenure comes from `proposed_tenure` for a lead and `repayment_periods` for an application. An application also supplies `rate_of_interest` and `proposed_emi` (its `repayment_amount`) when positive, and `ltv_ratio`. `applicant_type` and `loan_product` are copied. A missing or empty value is simply left out of the set.

**Evidence** [decisioning.py L75–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L75-L101) `build_variable_context`; [decisioning.py L659–663](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L659-L663) `_put`; [decisioning.py L666–669](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L666-L669) `_positive`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestLoanDecisionValidate.test_the_variable_snapshot_is_valid_json_and_the_log_is_not_empty`

---

<a id="l-rest-2-135"></a>

### L-REST-2-135 · Decision context: facts from the originating lead

`defaulting` · trigger `called-by:build_variable_context` · applies to Loan Lead, Loan Application · confidence high

Income (`monthly_income`), `age` (both only when positive) and `employment_type` come from the lead. For a lead that is the record itself; for an application it is the lead named in its `loan_lead` field, read with name, PAN, lead source, income, age and employment type. An application without a lead has none of the three.

**Evidence** [decisioning.py L75–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L75-L101) `build_variable_context`; [decisioning.py L530–541](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L530-L541) `_originating_lead`

---

<a id="l-rest-2-136"></a>

### L-REST-2-136 · Decision context: bureau variables

`defaulting` · trigger `called-by:build_variable_context` · applies to Credit Bureau Report · confidence high

A named bureau report is used when given, otherwise the latest one found for the source. With none, no bureau variable is set. `bureau_score` is set only when the score is positive. `existing_obligations` is set to the report `total_emi` (0 when empty) only when `obligations_known` is on; otherwise it stays unknown.

**Evidence** [decisioning.py L544–555](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L544-L555) `_add_bureau_variables`; [decisioning.py L666–669](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L666-L669) `_positive`

---

<a id="l-rest-2-137"></a>

### L-REST-2-137 · Which bureau report is found automatically

`defaulting` · trigger `called-by:_add_bureau_variables` · applies to Credit Bureau Report, Loan Lead · confidence high

For a lead the latest report of the lead is used. For an application the latest report of its applicant type and applicant is used, and only when there is none, the latest report of the originating lead.

**Evidence** [decisioning.py L558–563](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L558-L563) `_report_for`

**Tests cited** `TestLoanDecisionValidate.test_a_blank_bureau_report_resolves_to_the_latest_submitted_one`

---

<a id="l-rest-2-138"></a>

### L-REST-2-138 · Latest bureau report by applicant or lead

`defaulting` · trigger `called-by:_report_for` · applies to Credit Bureau Report · India-specific · confidence high

An applicant search needs both applicant type and applicant. A lead search needs a PAN and matches reports with that `pan`; a lead whose source is Portal is further limited to reports pulled for that lead (`loan_lead`). Both take submitted reports only, newest `report_date` first, and return the first or nothing.

**Evidence** [decisioning.py L588–592](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L588-L592) `latest_bureau_report`; [decisioning.py L595–605](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L595-L605) `latest_bureau_report_for_lead`; [decisioning.py L608–618](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L608-L618) `_latest_report`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`; [loan_lead.py L13–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L13-L13) `<module>`

---

<a id="l-rest-2-139"></a>

### L-REST-2-139 · Explicitly chosen bureau report

`permission` · trigger `called-by:_add_bureau_variables` · applies to Credit Bureau Report · confidence high

A report named by the caller is used only if the user has read permission on it, which is enforced by refusal, and only if it is submitted; a draft or cancelled report yields no bureau variables.

**Evidence** [decisioning.py L566–571](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L566-L571) `_report_by_name`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

---

<a id="l-rest-2-140"></a>

### L-REST-2-140 · Ownership test of a bureau report

`validation` · trigger `called-by:loan decision validation` · applies to Credit Bureau Report, Loan Decision · confidence high

A report belongs to an applicant when a submitted report of that name carries the same applicant type and applicant.

**Evidence** [decisioning.py L574–585](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L574-L585) `report_belongs_to`

**Tests cited** `TestTheBureauReportIsScopedOnTheServer.test_a_report_for_somebody_else_is_refused`

---

<a id="l-rest-2-141"></a>

### L-REST-2-141 · Debt ratios derived from income

`calculation` · trigger `called-by:build_variable_context` · applies to Loan Lead, Loan Application · confidence high

Only when monthly income is non-zero and existing obligations are known, `dti_ratio` is obligations over income. When a proposed EMI is also present, `foir_ratio` is obligations plus proposed EMI over income. Both are fractions, not percentages, and are not rounded; otherwise the variables are absent.

**Formula**

dti_ratio = obligations / income; foir_ratio = (obligations + proposed_emi) / income

**Evidence** [decisioning.py L621–632](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L621-L632) `_add_derived_ratios`

---

<a id="l-rest-2-142"></a>

### L-REST-2-142 · Loan to value variable

`calculation` · trigger `called-by:build_variable_context` · applies to Loan Application · confidence high

`ltv_ratio` exists only for a secured loan (`is_secured_loan`) whose `proposed_pledges` amounts add to a non-zero total. It is the loan amount divided by that sum, as an unrounded fraction.

**Formula**

ltv_ratio = loan_amount / sum(proposed_pledges.amount)

**Evidence** [decisioning.py L635–646](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L635-L646) `_loan_to_value`; [decisioning.py L75–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L75-L101) `build_variable_context`

---

<a id="l-rest-2-143"></a>

### L-REST-2-143 · Running a strategy on a record

`automation` · trigger `called-by:pre-qualification and knockout hooks` · applies to Loan Lead, Loan Application · confidence high

Running rules requires write permission on the record. The strategy of the requested type for the loan product is selected; with none, a comment records that no rule was checked and nothing else happens, so no knockout refusal can arise. Otherwise it is evaluated, knockout enforcement is applied for the Knockout type, a comment with the verdict and log is added, and for Pre-Qualification the result is stored on the record. `run_pre_qualification_rules` and `run_knockout_rules` call this with their type.

**Evidence** [decisioning.py L104–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L104-L125) `run_strategy`; [decisioning.py L146–147](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L146-L147) `run_pre_qualification_rules`; [decisioning.py L150–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L150-L151) `run_knockout_rules`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

---

<a id="l-rest-2-144"></a>

### L-REST-2-144 · Knockout enforcement

`validation` · trigger `called-by:run_strategy` · applies to Loan Application, Loan Lead · confidence high

After a Knockout evaluation the action is refused when the decision is Decline, naming the reason codes. It is also refused when any rule with outcome Decline could not be checked because its variable was not collected, naming those variables once each in sorted order. Refer or no match lets the action continue.

**Refused when**

- The knockout rules decline the applicant; the reason codes are reported.
- A declining rule could not be checked for lack of data; the missing variables are named.

**Evidence** [decisioning.py L128–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L128-L143) `_enforce_knockout`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

---

<a id="l-rest-2-145"></a>

### L-REST-2-145 · Comments recording a rule run

`automation` · trigger `called-by:run_strategy` · applies to Loan Lead, Loan Application · confidence high

A run adds a comment headed by the strategy and its decision (or that no rule matched) followed by the rule log. When no strategy applies the comment says so, naming the strategy type and the loan product.

**Evidence** [decisioning.py L212–217](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L212-L217) `_record_run`; [decisioning.py L220–227](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L220-L227) `_record_no_strategy`

---

<a id="l-rest-2-146"></a>

### L-REST-2-146 · Pre-qualification result stored on the record

`state` · trigger `called-by:run_strategy` · applies to Loan Lead · confidence high

The record is written directly with `prequalification_status` (Pre-Qualified, Referred or Not Pre-Qualified by decision, empty with no decision), `prequalified_on` as now, the reason codes one per line, and the indicative amount, rate and tenure from the recommended terms (0 when none).

**Evidence** [decisioning.py L230–240](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L230-L240) `_record_pre_qualification`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

---

<a id="l-rest-2-147"></a>

### L-REST-2-147 · Strategy selection for a loan product

`defaulting` · trigger `called-by:run_strategy and loan decision` · applies to Decision Strategy · confidence high

Only enabled strategies of the requested type are considered (any type when none is given). One written for the loan product is preferred over a product-agnostic one, whatever their priorities. Within a group the highest `priority`, then the latest modified, wins. Without a loan product only product-agnostic strategies qualify.

**Evidence** [decisioning.py L154–162](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L154-L162) `select_strategy`; [decisioning.py L194–209](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L194-L209) `_for_loan_product`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestDecisionStrategySelection.test_a_disabled_strategy_is_never_selected`

---

<a id="l-rest-2-148"></a>

### L-REST-2-148 · Scorecard selection for a loan product

`defaulting` · trigger `called-by:loan decision` · applies to Scorecard · confidence high

The scorecard for the loan product is preferred, else a product-agnostic one, and within a group the latest modified wins.

**Evidence** [decisioning.py L165–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L165-L166) `select_scorecard`; [decisioning.py L194–209](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L194-L209) `_for_loan_product`

---

<a id="l-rest-2-149"></a>

### L-REST-2-149 · Applicability test for a supplied strategy or scorecard

`validation` · trigger `called-by:loan decision validation` · applies to Decision Strategy, Scorecard · confidence high

A supplied strategy applies when it is enabled, of the required type and written for the loan product or for none. A supplied scorecard applies when written for the loan product or for none.

**Evidence** [decisioning.py L169–180](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L169-L180) `strategy_applies_to`; [decisioning.py L183–186](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L183-L186) `scorecard_applies_to`; [decisioning.py L189–191](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L189-L191) `applies_to`

**Tests cited** `TestTheSuppliedPoliciesAreScopedOnTheServer.test_a_disabled_strategy_is_refused`, `TestTheSuppliedPoliciesAreScopedOnTheServer.test_a_scorecard_for_another_loan_product_is_refused`

---

<a id="l-rest-2-150"></a>

### L-REST-2-150 · Scorecard points

`calculation` · trigger `called-by:loan decision` · applies to Scorecard, Scorecard Attribute · confidence high

The score starts at the scorecard `base_score`. Attribute bands are read by attribute then lower limit. A band adds its points when the applicant value is numeric and lies between `min_range` and `max_range`, both included, so overlapping bands all add. Attributes of the card without a numeric value are listed as uncollected, once each, and logged as scoring nothing.

**Formula**

score = base_score + sum(points of bands containing the value)

**Evidence** [decisioning.py L243–275](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L243-L275) `score_application`; [decisioning.py L278–284](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L278-L284) `_attribute_bands_of`; [decisioning.py L649–656](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L649-L656) `_numeric`

---

<a id="l-rest-2-151"></a>

### L-REST-2-151 · Grade from score bands

`calculation` · trigger `called-by:score_application` · applies to Scorecard Grade Band · confidence high

The grade is that of the first band, in ascending `min_score` order, with minimum not above the score and maximum not below it; no matching band leaves the grade empty.

**Evidence** [decisioning.py L287–299](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L287-L299) `_grade_for`

---

<a id="l-rest-2-152"></a>

### L-REST-2-152 · Strategy rule evaluation order and skipping

`calculation` · trigger `called-by:evaluate_strategy` · applies to Decision Rule · confidence high

Rules are taken by `sequence` and then row position. A rule whose variable was not collected is skipped and logged, and remembered as unverified when its outcome is Decline. A rule that does not match is logged. A matching rule is applied, and evaluation ends there if `stop_on_match` is on; otherwise later rules are still evaluated. With no match there is no decision.

**Evidence** [decisioning.py L302–347](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L302-L347) `evaluate_strategy`; [decisioning.py L509–527](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L509-L527) `_rules_of`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestDecisionStrategyEvaluation.test_the_first_matching_rule_wins_and_later_rules_do_not_run`, `TestDecisionStrategyEvaluation.test_sequence_orders_the_rules_not_row_position`

---

<a id="l-rest-2-153"></a>

### L-REST-2-153 · Approval downgraded when a rule could not be checked

`calculation` · trigger `called-by:evaluate_strategy` · applies to Decision Strategy, Loan Decision · confidence high

If the final decision is Approve and any rule was skipped for a missing variable, whatever that rule outcome, the decision becomes Refer and the missing variables are logged. Decline and Refer are unchanged.

**Evidence** [decisioning.py L358–367](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L358-L367) `_downgrade_unverified_approval`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

---

<a id="l-rest-2-154"></a>

### L-REST-2-154 · Approval downgraded when a score attribute is missing

`calculation` · trigger `called-by:loan decision` · applies to Loan Decision · confidence high

When the decision is Approve and some scorecard attribute was not collected, the decision becomes Refer and the attributes are logged.

**Evidence** [decisioning.py L350–355](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L350-L355) `downgrade_for_unscored`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestAnUnscoredAttributeIsNotAnApproval.test_an_approve_over_an_unscored_attribute_becomes_refer`, `TestAnUnscoredAttributeIsNotAnApproval.test_a_decline_is_not_promoted_by_an_unscored_attribute`

---

<a id="l-rest-2-155"></a>

### L-REST-2-155 · Applying a matched rule

`calculation` · trigger `called-by:evaluate_strategy` · applies to Decision Rule · confidence high

A matched rule sets the decision and the matched rule. If its outcome differs from the current decision, the earlier reason codes and recommended terms are dropped first; rules that agree accumulate reason codes. The rule rate, amount cap and tenure cap are then offered as recommended terms.

**Evidence** [decisioning.py L370–409](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L370-L409) `_apply_match`

**Tests cited** `TestASupersedingRuleReplacesWhatCameBefore.test_a_decline_does_not_keep_an_earlier_approves_terms`, `TestASupersedingRuleReplacesWhatCameBefore.test_rules_that_agree_still_stack_their_reason_codes`

---

<a id="l-rest-2-156"></a>

### L-REST-2-156 · Combining recommended terms

`calculation` · trigger `called-by:_apply_match` · applies to Loan Decision · confidence high

A zero or empty term is ignored. Between agreeing rules the higher rate of interest is kept, and the lower amount cap and lower tenure cap are kept; each change or rejected looser value is logged.

**Formula**

roi = max; amount = min; tenure = min

**Evidence** [decisioning.py L412–425](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L412-L425) `_recommend`; [decisioning.py L370–409](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L370-L409) `_apply_match`

**Tests cited** `TestDecisionStrategyEvaluation.test_a_matched_rule_carries_its_recommended_terms`

---

<a id="l-rest-2-157"></a>

### L-REST-2-157 · Operator dispatch of a decision rule

`calculation` · trigger `called-by:evaluate_strategy` · applies to Decision Rule · confidence high

An operator outside the allowed set is refused. `between` tests that the applicant value, read as a number (0 if unreadable), lies between the two bounds inclusive. `in` and `not in` test list membership, `==` and `!=` equality, and the four ordering operators compare the two sides.

**Refused when**

- The rule uses an unsupported operator.

**Evidence** [decisioning.py L428–444](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L428-L444) `_cmp`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestDecisionStrategyEvaluation.test_between_includes_both_bounds`, `TestRulesThatCouldNeverMatchAreRejected.test_a_rule_that_got_past_validation_still_refuses_at_run_time`

---

<a id="l-rest-2-158"></a>

### L-REST-2-158 · Between bounds and list splitting

`validation` · trigger `called-by:_cmp` · applies to Decision Rule · confidence high

A rule value is split at commas, trimming spaces and dropping empty parts. A between rule must yield exactly two parts, which are read as numbers for the lower and upper bound; otherwise it is refused.

**Refused when**

- A between value does not have exactly two comma separated parts.

**Evidence** [decisioning.py L447–457](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L447-L457) `parse_bounds`; [decisioning.py L460–461](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L460-L461) `split_values`

**Tests cited** `TestDecisionStrategyValidation.test_a_between_rule_needs_two_values`

---

<a id="l-rest-2-159"></a>

### L-REST-2-159 · Membership and equality matching

`calculation` · trigger `called-by:_cmp` · applies to Decision Rule · confidence high

For membership a value matches a list item when both are numbers and equal, or when the trimmed texts are identical. For equality two numeric sides are compared as numbers, otherwise as trimmed text, so text comparison is case sensitive.

**Evidence** [decisioning.py L464–475](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L464-L475) `_member_of`; [decisioning.py L478–485](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L478-L485) `_equal`

**Tests cited** `TestMembershipMatchesOnValueNotSpelling.test_a_numeric_in_list_matches_the_number`, `TestDecisionStrategyEvaluation.test_in_and_not_in_match_against_a_comma_separated_list`

---

<a id="l-rest-2-160"></a>

### L-REST-2-160 · Ordering comparison operands

`validation` · trigger `called-by:_cmp` · applies to Decision Rule · confidence high

For ordering operators two numeric sides are compared as numbers. A numeric applicant value against a non-numeric rule value is refused, telling the writer not to use thousands separators. When the applicant value is not numeric both sides are compared as text.

**Refused when**

- The applicant value is a number but the rule value is not.
- The rule uses an unsupported operator.

**Evidence** [decisioning.py L488–502](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L488-L502) `_comparable`; [decisioning.py L428–444](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L428-L444) `_cmp`

---

<a id="l-rest-2-161"></a>

### L-REST-2-161 · What counts as a number in rules

`calculation` · trigger `called-by:decision comparisons` · applies to Decision Rule, Scorecard Attribute · confidence high

Empty values and true or false values are never numbers; anything else is a number when it can be converted to a decimal value. `is_number` exposes this test.

**Evidence** [decisioning.py L649–656](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L649-L656) `_numeric`; [decisioning.py L505–506](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L505-L506) `is_number`

---

<a id="l-rest-2-162"></a>

### L-REST-2-162 · Permissions for a strategy comparison

`permission` · trigger `called-by:compare_strategies` · applies to Loan Application, Loan Decision, Decision Strategy, Scorecard · confidence high

The caller needs read permission on the loan application, create permission on Loan Decision and, when supplied, read permission on the strategy and the scorecard. Each missing right is a refusal.

**Evidence** [decisioning.py L685–694](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L685-L694) `_check_dry_run_permission`

**Tests cited** `TestLoanDecisionSandbox.test_comparing_an_application_the_caller_cannot_read_is_refused`

---

<a id="l-rest-2-163"></a>

### L-REST-2-163 · Dry run of a loan decision

`automation` · trigger `called-by:compare_strategies` · applies to Loan Decision · confidence high

A new unsaved Loan Decision is filled with the application, strategy, scorecard and bureau report and its validation is run; nothing is inserted.

**Evidence** [decisioning.py L697–705](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L697-L705) `_dry_run`

**Tests cited** `TestLoanDecisionSandbox.test_comparing_strategies_creates_no_loan_decision`

---

<a id="l-rest-2-164"></a>

### L-REST-2-164 · Comparing strategies for an application

`report` · trigger `api:lending.loan_origination.decisioning.compare_strategies` · applies to Loan Decision, Loan Application · confidence high

The POST method `compare_strategies` checks permissions, performs a dry run and takes its variable snapshot and uncollected scorecard attributes. It returns the application, its loan product, the strategy the dry run selected, one comparison row for each candidate strategy of the product evaluated on the same facts, and the applicant facts of `APPLICANT_FIELDS`.

**Evidence** [decisioning.py L708–732](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L708-L732) `compare_strategies`; [decisioning.py L681–682](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L681-L682) `_summary`; [decisioning.py L672–679](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L672-L679) `<module>`

**Tests cited** `TestLoanDecisionSandbox.test_the_strategy_that_would_run_is_the_one_marked_selected`

---

<a id="l-rest-2-165"></a>

### L-REST-2-165 · Candidate underwriting strategies for comparison

`report` · trigger `called-by:compare_strategies` · applies to Decision Strategy · confidence high

The comparison covers every enabled Underwriting strategy written for the loan product or for no product, ordered by `priority` highest first and then latest modified.

**Evidence** [decisioning.py L735–745](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L735-L745) `_candidate_strategies`; [decisioning.py L189–191](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L189-L191) `applies_to`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestLoanDecisionSandbox.test_a_strategy_that_could_never_run_is_left_out`, `TestLoanDecisionSandbox.test_a_disabled_strategy_is_left_out`

---

<a id="l-rest-2-166"></a>

### L-REST-2-166 · One comparison row per strategy

`calculation` · trigger `called-by:compare_strategies` · applies to Loan Decision · confidence high

Each candidate is evaluated on the same facts and then has the unscored attribute downgrade applied. The row carries strategy, product, priority, whether it is the selected one, decision, reason codes, the joined decision log and the recommended rate, amount and tenure.

**Evidence** [decisioning.py L748–761](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L748-L761) `_comparison_row`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestTheComparisonHonoursTheForm.test_every_row_reports_its_own_verdict`

---

<a id="l-rest-2-167"></a>

### L-REST-2-167 · Borrower KYC verified flags

`state` · trigger `called-by:portal and loan checks` · applies to Borrower KYC · confidence high

The tax ID counts as verified once `tax_id_verified_on` is filled. KYC counts as verified only when `kyc_status` is Verified.

**Evidence** [borrower_kyc.py L31–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.py#L31-L33) `BorrowerKYC.tax_id_verified`; [borrower_kyc.py L35–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.py#L35-L37) `BorrowerKYC.kyc_verified`

---

<a id="l-rest-2-168"></a>

### L-REST-2-168 · Bureau report date may not be in the future

`validation` · trigger `validate` · applies to Credit Bureau Report · confidence high

A report whose `report_date` is later than the current date and time is refused; an empty date is not checked here.

**Refused when**

- The report date is in the future.

**Evidence** [credit_bureau_report.py L34–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.py#L34-L35) `CreditBureauReport.validate`; [credit_bureau_report.py L37–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.py#L37-L39) `CreditBureauReport.validate_report_date`

---

<a id="l-rest-2-169"></a>

### L-REST-2-169 · Decision strategy rule checks run per row

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

On save every rule row is checked in this order: unique sequence, known variable, operator and value, applicant type values, and a reason code for declines. The first failure refuses the save.

**Evidence** [decision_strategy.py L39–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L39-L47) `DecisionStrategy.validate`

---

<a id="l-rest-2-170"></a>

### L-REST-2-170 · Rule sequences must be unique

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

Two rules of a strategy may not share a `sequence`, because the first match wins and their order would be undefined.

**Refused when**

- A sequence number is already used by an earlier row.

**Evidence** [decision_strategy.py L49–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L49-L57) `DecisionStrategy.validate_sequence`

**Tests cited** `TestDecisionStrategyValidation.test_two_rules_cannot_share_a_sequence`

---

<a id="l-rest-2-171"></a>

### L-REST-2-171 · Rule variable must be one the engine produces

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

A rule `variable` outside `KNOWN_VARIABLES` is refused because it could never match; the allowed names are listed.

**Refused when**

- The variable is not produced by the engine.

**Evidence** [decision_strategy.py L59–65](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L59-L65) `DecisionStrategy.validate_variable`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestRulesThatCouldNeverMatchAreRejected.test_a_variable_the_engine_does_not_produce_is_rejected`

---

<a id="l-rest-2-172"></a>

### L-REST-2-172 · Rule operator must be supported

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

An operator outside `ALLOWED_OPERATORS` is refused. A between rule then has its bounds checked and an ordering operator has its value checked; equality and membership values are not checked for being numbers.

**Refused when**

- The operator is not supported.

**Evidence** [decision_strategy.py L67–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L67-L76) `DecisionStrategy.validate_operator`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

**Tests cited** `TestDecisionStrategyValidation.test_an_unsupported_operator_is_rejected_on_save`

---

<a id="l-rest-2-173"></a>

### L-REST-2-173 · Between rule bounds

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

A between value must split at commas into exactly two parts, each a number written without thousands separators, with the first not greater than the second.

**Refused when**

- The value does not have exactly two parts.
- A bound is not a number.
- The lower bound is above the upper bound.

**Evidence** [decision_strategy.py L78–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L78-L103) `DecisionStrategy.validate_between_bounds`; [decisioning.py L460–461](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L460-L461) `split_values`; [decisioning.py L649–656](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L649-L656) `_numeric`

**Tests cited** `TestDecisionStrategyValidation.test_a_between_rule_needs_two_values`, `TestDecisionStrategyValidation.test_a_between_rule_needs_numbers_for_its_bounds`, `TestDecisionStrategyValidation.test_a_between_rule_needs_its_bounds_the_right_way_round`

---

<a id="l-rest-2-174"></a>

### L-REST-2-174 · Ordering operators need a numeric value

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

For the ordering operators &gt;, &gt;=, &lt; and &lt;= the value of a Decision Rule must be readable as a number, otherwise saving the strategy is refused.

**Refused when**

- The value of an ordering rule is not a number.
- The operator is not supported.

**Evidence** [decision_strategy.py L105–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L105-L111) `DecisionStrategy.validate_scalar_value`; [decision_strategy.py L67–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L67-L76) `DecisionStrategy.validate_operator`; [decisioning.py L28–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L28-L35) `<module>`

**Tests cited** `TestRulesThatCouldNeverMatchAreRejected.test_a_size_comparison_against_a_non_number_is_rejected`

---

<a id="l-rest-2-175"></a>

### L-REST-2-175 · Applicant type values must fit the strategy stage

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

For a rule on `applicant_type`, every comma separated value must be an applicant type of the strategy type: Individual or Business for Pre-Qualification and Knockout, Customer or Employee for Underwriting. Other variables and unknown strategy types are not checked.

**Refused when**

- A value belongs to the applicant types of another stage.

**Evidence** [decision_strategy.py L113–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L113-L125) `DecisionStrategy.validate_applicant_type`; [decisioning.py L43–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L43-L47) `<module>`

**Tests cited** `TestRulesThatCouldNeverMatchAreRejected.test_an_applicant_type_from_the_other_stage_is_rejected`, `TestRulesThatCouldNeverMatchAreRejected.test_each_value_of_an_in_list_is_checked`

---

<a id="l-rest-2-176"></a>

### L-REST-2-176 · Decline rules need a reason code

`validation` · trigger `validate` · applies to Decision Strategy · confidence high

A Decision Rule whose outcome is Decline must name a `reason_code`; other outcomes may leave it empty. The check runs on every save of the strategy.

**Refused when**

- A Decline rule has no reason code.

**Evidence** [decision_strategy.py L127–133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L127-L133) `DecisionStrategy.validate_decline_reason`

**Tests cited** `TestDecisionStrategyValidation.test_a_decline_rule_without_a_reason_code_is_rejected`

---

<a id="l-rest-2-177"></a>

### L-REST-2-177 · Loan decision is computed while draft

`automation` · trigger `validate` · applies to Loan Decision · confidence high

Only a draft decision is recomputed on save. It loads the application with read permission, resolves the bureau report, strategy and scorecard, builds the variables, copies the bureau score (0 when unknown), scores, evaluates, downgrades an approval with unscored attributes, and stores the variables as JSON and the log. Submitted and cancelled decisions are left unchanged.

**Evidence** [loan_decision.py L55–74](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L55-L74) `LoanDecision.validate`; [loan_decision.py L118–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L118-L119) `LoanDecision.get_application`

**Tests cited** `TestLoanDecisionValidate.test_the_decision_records_the_score_the_grade_and_the_outcome`, `TestLoanDecisionReadsTheApplicationOnPermission.test_deciding_on_an_application_the_caller_cannot_read_is_refused`

---

<a id="l-rest-2-178"></a>

### L-REST-2-178 · Bureau report of a loan decision

`defaulting` · trigger `validate` · applies to Loan Decision · confidence high

A chosen report must be a submitted report of the application applicant type and applicant. When none is chosen the latest submitted report of that applicant is filled in; if there is none the field stays empty.

**Refused when**

- The chosen report is not a submitted report for this applicant.

**Edge cases**

- With the field empty, building the variables may still use a report found through the originating lead (see the variable context rules), without it being recorded here.

**Evidence** [loan_decision.py L200–208](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L200-L208) `LoanDecision.resolve_bureau_report`; [loan_decision.py L210–219](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L210-L219) `LoanDecision.validate_bureau_report`; [decisioning.py L574–585](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L574-L585) `report_belongs_to`; [decisioning.py L588–592](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L588-L592) `latest_bureau_report`

**Tests cited** `TestTheBureauReportIsScopedOnTheServer.test_a_draft_report_is_refused`

---

<a id="l-rest-2-179"></a>

### L-REST-2-179 · Strategy of a loan decision

`defaulting` · trigger `validate` · applies to Loan Decision · confidence high

A chosen strategy must be an enabled Underwriting strategy for the loan product or for no product. When none is chosen the Underwriting strategy selected for the product is filled in.

**Refused when**

- The chosen strategy is disabled, of another type or for another product.

**Evidence** [loan_decision.py L221–226](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L221-L226) `LoanDecision.resolve_strategy`; [loan_decision.py L228–237](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L228-L237) `LoanDecision.validate_strategy`; [decisioning.py L169–180](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L169-L180) `strategy_applies_to`; [decisioning.py L154–162](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L154-L162) `select_strategy`

**Tests cited** `TestTheSuppliedPoliciesAreScopedOnTheServer.test_a_strategy_of_another_stage_is_refused`, `TestTheSuppliedPoliciesAreScopedOnTheServer.test_a_strategy_for_another_loan_product_is_refused`

---

<a id="l-rest-2-180"></a>

### L-REST-2-180 · Scorecard of a loan decision

`defaulting` · trigger `validate` · applies to Loan Decision · confidence high

A chosen scorecard must be for the loan product or for no product. When none is chosen the scorecard selected for the product is filled in.

**Refused when**

- The chosen scorecard is for another loan product.

**Evidence** [loan_decision.py L239–244](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L239-L244) `LoanDecision.resolve_scorecard`; [loan_decision.py L246–255](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L246-L255) `LoanDecision.validate_scorecard`; [decisioning.py L183–186](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L183-L186) `scorecard_applies_to`; [decisioning.py L165–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L165-L166) `select_scorecard`

---

<a id="l-rest-2-181"></a>

### L-REST-2-181 · Applying the scorecard to a decision

`calculation` · trigger `validate` · applies to Loan Decision · confidence high

Without a scorecard the score is 0, the grade empty, nothing is listed as uncollected (so no downgrade) and the log says nothing was scored. Otherwise score and grade are stored, the uncollected attributes are kept for the downgrade and the scoring log and summary are appended.

**Evidence** [loan_decision.py L257–274](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L257-L274) `LoanDecision.apply_scorecard`

---

<a id="l-rest-2-182"></a>

### L-REST-2-182 · Applying the strategy to a decision

`calculation` · trigger `validate` · applies to Loan Decision · confidence high

Without a strategy the decision is empty and the log says no underwriting strategy applies; earlier reason codes and recommended terms are not cleared by this branch. Otherwise the decision, reason codes (one per line) and recommended rate, amount and tenure are taken from the evaluation.

**Evidence** [loan_decision.py L276–287](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L276-L287) `LoanDecision.apply_strategy`; [decisioning.py L72–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L72-L72) `<module>`

---

<a id="l-rest-2-183"></a>

### L-REST-2-183 · Submission checks of a loan decision

`validation` · trigger `before_submit` · applies to Loan Decision · confidence high

Submitting needs a reached decision. The variables are then rebuilt from the current application and must equal the stored snapshot, and the application must still be a draft.

**Refused when**

- No rule matched, so there is no decision to submit.

**Evidence** [loan_decision.py L82–91](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L82-L91) `LoanDecision.before_submit`

**Tests cited** `TestLoanDecisionSubmit.test_a_decision_that_decided_nothing_cannot_be_submitted`

---

<a id="l-rest-2-184"></a>

### L-REST-2-184 · Application must be unchanged and open

`validation` · trigger `before_submit` · applies to Loan Decision, Loan Application · confidence high

The submit is refused when the variables of the application differ from the saved snapshot, asking for the decision to be saved again, or when the application `docstatus` is not 0.

**Refused when**

- The application changed since the decision was drafted.
- The application is no longer a draft.

**Evidence** [loan_decision.py L108–116](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L108-L116) `LoanDecision.assert_application_unchanged`; [loan_decision.py L93–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L93-L106) `LoanDecision.assert_application_is_open`; [loan_decision.py L118–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L118-L119) `LoanDecision.get_application`

**Tests cited** `TestASubmittedDecisionIsTheOneThatWasReviewed.test_an_application_that_moved_since_drafting_cannot_be_submitted`, `TestADecisionOnlyGovernsAnOpenApplication.test_a_submitted_application_can_no_longer_be_decided`

---

<a id="l-rest-2-185"></a>

### L-REST-2-185 · Submit writes the decision to the application

`state` · trigger `on_submit` · applies to Loan Decision, Loan Application · confidence high

The application is written directly with `decision` set to this record and `recommended_roi`, `recommended_amount` and `recommended_tenure` (0 when none). Its own rate, amount and tenure are not changed. A comment is added to the application.

**Evidence** [loan_decision.py L76–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L76-L77) `LoanDecision.on_submit`; [loan_decision.py L121–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L121-L131) `LoanDecision.write_back_to_application`; [loan_decision.py L133–138](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L133-L138) `LoanDecision.recommended_terms_for_application`

**Tests cited** `TestLoanDecisionSubmit.test_submitting_links_the_decision_to_the_application`, `TestLoanDecisionSubmit.test_submitting_leaves_the_rate_of_interest_alone`

---

<a id="l-rest-2-186"></a>

### L-REST-2-186 · Decision summary comment

`automation` · trigger `on_submit` · applies to Loan Decision, Loan Application · confidence high

The comment states the decision, any earlier decision record it supersedes, the reason codes, and each non-zero recommended term beside the application current rate of interest, loan amount or tenure, asking for them to be applied on the application so the schedule is rebuilt.

**Evidence** [loan_decision.py L140–158](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L140-L158) `LoanDecision.write_back_summary`; [loan_decision.py L160–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L160-L171) `LoanDecision.recommended_terms`

**Tests cited** `TestLoanDecisionSubmit.test_the_recommended_terms_are_surfaced_in_a_comment`

---

<a id="l-rest-2-187"></a>

### L-REST-2-187 · Cancelling a loan decision

`state` · trigger `on_cancel` · applies to Loan Decision, Loan Application · confidence high

Nothing happens when the application records a different decision. If the application is no longer a draft, only a comment says the recorded decision stands. Otherwise `decision` is emptied, the three recommended terms are set to 0 and a comment is added.

**Evidence** [loan_decision.py L79–80](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L79-L80) `LoanDecision.on_cancel`; [loan_decision.py L173–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L173-L198) `LoanDecision.detach_from_application`

**Tests cited** `TestLoanDecisionSubmit.test_cancelling_detaches_the_decision_from_the_application`, `TestLoanDecisionSubmit.test_cancelling_clears_the_recommended_terms_from_the_application`

---

<a id="l-rest-2-188"></a>

### L-REST-2-188 · Live loan limit workflow task

`automation` · trigger `called-by:workflow task Validate Live Loan Limit` · applies to Loan Lead · confidence high

The workflow task calls the live loan limit check with the server constant maximum, which is 0, so through this task the limit is switched off.

**Evidence** [applicant_exposure.py L37–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L37-L38) `run_live_loan_limit_task`; [applicant_exposure.py L19–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L19-L19) `<module>`; [hooks.py L377–380](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L377-L380) `<module>`

---

<a id="l-rest-2-189"></a>

### L-REST-2-189 · Live loan limit check

`validation` · trigger `api:lending.loan_origination.doctype.loan_lead.applicant_exposure.validate_live_loan_limit` · applies to Loan Lead, Loan · confidence high

The check can only run as a rule (not as a direct request), needs write permission on the lead and read permission on Loan, and does nothing when the maximum is 0 or less. Otherwise it refuses when the applicant live loan count is equal to or above the maximum; the message states the maximum, not the applicant count.

**Refused when**

- The applicant already holds the maximum number of live loans.

**Evidence** [applicant_exposure.py L41–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L41-L62) `validate_live_loan_limit`

**Tests cited** `TestApplicantExposureLiveLoanLimit.test_an_applicant_at_the_limit_is_refused`, `TestApplicantExposureLiveLoanLimit.test_an_applicant_under_the_limit_is_let_through`

---

<a id="l-rest-2-190"></a>

### L-REST-2-190 · Permission to read the loan book

`permission` · trigger `called-by:validate_live_loan_limit` · applies to Loan · confidence high

Without read permission on Loan the check is refused as not permitted.

**Refused when**

- The user may not read Loan.

**Evidence** [applicant_exposure.py L65–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L65-L67) `check_loan_book_permission`

---

<a id="l-rest-2-191"></a>

### L-REST-2-191 · Counting live loans of an applicant

`calculation` · trigger `called-by:validate_live_loan_limit` · applies to Loan · confidence high

With read permission on the lead, the customers matching the applicant are found; with none the count is 0. Otherwise submitted loans with `applicant_type` Customer of those customers in status Sanctioned, Partially Disbursed, Disbursed, Active or Loan Closure Requested are counted.

**Evidence** [applicant_exposure.py L72–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L72-L90) `get_live_loan_count`; [applicant_exposure.py L22–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L22-L28) `<module>`

**Tests cited** `TestApplicantExposureWhichLoansCount.test_every_committed_status_is_live`, `TestApplicantExposureWhichLoansCount.test_an_employee_loan_is_not_counted`

---

<a id="l-rest-2-192"></a>

### L-REST-2-192 · Matching customers for a lead

`defaulting` · trigger `called-by:get_live_loan_count` · applies to Customer, Loan Lead · India-specific · confidence high

The lead identity (PAN when present, otherwise email and mobile) is translated to Customer fields, dropping empty values and fields Customer does not have. If nothing remains from that, the contact identity is used. Customers matching any one of the values are returned without permission filtering; with no identity none are.

**Evidence** [applicant_exposure.py L93–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L93-L99) `get_matching_customers`; [applicant_exposure.py L102–109](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L102-L109) `get_customer_identity`; [applicant_exposure.py L112–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L112-L119) `translate_identity_to_customer`; [applicant_exposure.py L30–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L30-L34) `<module>`

**Tests cited** `TestApplicantExposureIdentity.test_an_indian_applicant_is_matched_by_pan_alone`, `TestApplicantExposureIdentity.test_loans_are_counted_across_every_matching_customer`

---

<a id="l-rest-2-193"></a>

### L-REST-2-193 · Loan lead save sequence

`automation` · trigger `validate` · applies to Loan Lead · confidence high

Each save computes the age, resets or keeps verification statuses, stamps the rejection time, stamps bureau consent and copies the latest bureau score.

**Evidence** [loan_lead.py L90–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L90-L95) `LoanLead.validate`

---

<a id="l-rest-2-194"></a>

### L-REST-2-194 · Lead age

`calculation` · trigger `validate` · applies to Loan Lead · confidence high

For applicant types other than Individual the age is 0. For an Individual it is the number of completed years from `date_of_birth` to today.

**Formula**

age = year difference - 1 if the birthday has not yet come this year

**Evidence** [loan_lead.py L97–112](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L97-L112) `LoanLead.set_age`

---

<a id="l-rest-2-195"></a>

### L-REST-2-195 · Bureau consent stamp

`defaulting` · trigger `validate` · applies to Loan Lead · confidence high

Without `bureau_consent` the consent time and version are cleared. With it, an already stored time and version are kept; otherwise the current time and the version configured in Loan Origination Settings are stamped, so client supplied values are overwritten.

**Settings**

- Loan Origination Settings `bureau_consent_version` is recorded on new consents.

**Evidence** [loan_lead.py L114–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L114-L130) `LoanLead.set_bureau_consent`; [loan_lead.py L132–138](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L132-L138) `LoanLead.stored_bureau_consent`; [loan_lead.py L324–325](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L324-L325) `get_bureau_consent_version`

---

<a id="l-rest-2-196"></a>

### L-REST-2-196 · Latest bureau score copied to the lead

`defaulting` · trigger `validate` · applies to Loan Lead, Credit Bureau Report · confidence high

`bureau_score` and `bureau_report` are set from the latest submitted report for the lead on every save, or to 0 and empty when there is none.

**Evidence** [loan_lead.py L140–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L140-L148) `LoanLead.set_bureau_snapshot`

---

<a id="l-rest-2-197"></a>

### L-REST-2-197 · Rejection time of a lead

`state` · trigger `validate` · applies to Loan Lead · confidence high

Only when a workflow with a state field exists: entering the state Rejected stamps `rejected_on` once, and any other state clears it. Without a workflow the field is left alone.

**Evidence** [loan_lead.py L150–163](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L150-L163) `LoanLead.set_rejected_on`; [loan_lead.py L12–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L12-L12) `<module>`

---

<a id="l-rest-2-198"></a>

### L-REST-2-198 · Verification statuses cannot be set by the client

`state` · trigger `validate` · applies to Loan Lead · confidence high

For email and for mobile, the stored verification status is kept while the address or number is unchanged. For a new lead, a changed recipient or no stored status, it is set to Pending.

**Evidence** [loan_lead.py L165–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L165-L174) `LoanLead.set_verification_statuses`; [loan_lead.py L26–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L26-L41) `<module>`

---

<a id="l-rest-2-199"></a>

### L-REST-2-199 · Sending a one-time password

`integration` · trigger `api:lending.loan_origination.doctype.loan_lead.loan_lead.send_otp` · applies to Loan Lead · confidence high

The POST method `send_otp` is rate limited to 30 calls per 60 * 60 seconds. It resolves the request, refuses a medium already Verified, asks the telephony app to send the code with a purpose naming the lead, marks the medium Initiated and returns the provider result.

**Refused when**

- The medium is already verified for this lead.

**Evidence** [loan_lead.py L177–180](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L177-L180) `send_otp`; [loan_lead.py L184–193](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L184-L193) `send_otp_for_lead`; [loan_lead.py L328–329](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L328-L329) `get_otp_purpose`; [loan_lead.py L19–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L19-L23) `<module>`

---

<a id="l-rest-2-200"></a>

### L-REST-2-200 · Verifying a one-time password

`integration` · trigger `api:lending.loan_origination.doctype.loan_lead.loan_lead.verify_otp` · applies to Loan Lead · confidence high

The POST method `verify_otp` is rate limited to 60 calls per 60 * 60 seconds. After the same request checks it asks the telephony app to verify the code; only a `verified` result marks the medium Verified. The provider result is returned either way.

**Evidence** [loan_lead.py L196–208](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L196-L208) `verify_otp`; [loan_lead.py L19–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L19-L23) `<module>`

---

<a id="l-rest-2-201"></a>

### L-REST-2-201 · Recording a verification status

`state` · trigger `called-by:send_otp_for_lead and verify_otp` · applies to Loan Lead · confidence high

The status is written directly, only on the lead whose email or number is still the one the code was sent to. If it did not take, the operation is refused asking to try again.

**Refused when**

- The recipient changed while the code was in flight.

**Porting notes**

- The conditional update then re-read guards against a concurrent change of the recipient.

**Evidence** [loan_lead.py L211–233](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L211-L233) `mark_otp_status`

---

<a id="l-rest-2-202"></a>

### L-REST-2-202 · Bulk one-time passwords

`integration` · trigger `api:lending.loan_origination.doctype.loan_lead.loan_lead.bulk_send_otp` · applies to Loan Lead · confidence high

The POST method takes lead names as a list or JSON text, rate limited to 5 calls per 60 * 60 seconds. More than 50 names (counted before removing duplicates) is refused. Each distinct name is processed inside its own savepoint; a failure rolls back that one and is listed with its error. It returns the sent and failed lists.

**Refused when**

- The input is not a list of lead names.
- More than 50 leads are passed.

**Evidence** [loan_lead.py L236–270](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L236-L270) `bulk_send_otp`; [loan_lead.py L19–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L19-L23) `<module>`; [loan_lead.py L19–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L19-L19) `<module>`

---

<a id="l-rest-2-203"></a>

### L-REST-2-203 · Enabled one-time password media

`report` · trigger `api:lending.loan_origination.doctype.loan_lead.loan_lead.get_enabled_otp_mediums` · applies to Loan Lead, Loan Origination Settings · confidence high

With permission on Loan Lead, returns those of Email and SMS whose switch is on in Loan Origination Settings.

**Evidence** [loan_lead.py L273–283](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L273-L283) `get_enabled_otp_mediums`; [loan_lead.py L26–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L26-L41) `<module>`

**Tests cited** `TestLoanLeadOTP.test_only_enabled_mediums_are_reported`

---

<a id="l-rest-2-204"></a>

### L-REST-2-204 · Checks before a one-time password request

`validation` · trigger `called-by:send_otp_for_lead and verify_otp` · applies to Loan Lead · confidence high

The medium must be Email or SMS. The lead must exist and be writable by the user (a missing lead is reported like a forbidden one), be a draft, have the medium enabled in settings and have the recipient value filled.

**Refused when**

- The medium is not one of the known ones.
- The user may not write the lead, or it does not exist.
- The lead is not a draft.
- The medium is not enabled in Loan Origination Settings.
- The email or mobile number is empty.

**Evidence** [loan_lead.py L286–321](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L286-L321) `resolve_otp_request`; [loan_lead.py L26–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L26-L41) `<module>`

---

<a id="l-rest-2-205"></a>

### L-REST-2-205 · Telephony app requirement

`integration` · trigger `called-by:send_otp_for_lead and verify_otp` · applies to Loan Lead · confidence high

Sending and verifying codes need the telephony app to be installed.

**Refused when**

- The telephony app is not installed.

**Evidence** [loan_lead.py L332–338](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L332-L338) `get_telephony_otp`; [loan_lead.py L11–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L11-L11) `<module>`

---

<a id="l-rest-2-206"></a>

### L-REST-2-206 · Mandatory verification before conversion

`validation` · trigger `called-by:convert_to_loan_application` · applies to Loan Lead · confidence high

When `otp_verification_mandatory` is on, the stored status of every enabled medium must be Verified; the unverified ones are named. Otherwise nothing is checked.

**Refused when**

- An enabled medium is not verified.

**Evidence** [loan_lead.py L341–366](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L341-L366) `validate_otp_verification`; [loan_lead.py L26–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L26-L41) `<module>`

---

<a id="l-rest-2-207"></a>

### L-REST-2-207 · Permission check when a rule names a lead

`permission` · trigger `called-by:lead rules` · applies to Loan Lead · confidence high

A lead given by name is loaded, and the caller must hold the stated permission on it, because the rules read other applicants records without permission checks.

**Evidence** [loan_lead.py L369–380](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L369-L380) `resolve_lead`

---

<a id="l-rest-2-208"></a>

### L-REST-2-208 · Lead rules cannot be called directly over HTTP

`permission` · trigger `called-by:whitelisted lead rules` · applies to Loan Lead · confidence high

A web request that is not running inside safe script execution is refused, so these rules run only as workflow tasks or server scripts.

**Refused when**

- The rule was called directly by a request.

**Evidence** [loan_lead.py L383–388](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L383-L388) `assert_called_from_a_rule`

**Tests cited** `TestTheLiveLoanRuleIsNotAPlainEndpoint.test_a_direct_api_call_is_refused`

---

<a id="l-rest-2-209"></a>

### L-REST-2-209 · Cooling period workflow task

`automation` · trigger `called-by:workflow task Validate Cooling Period` · applies to Loan Lead · confidence high

The workflow task applies the cooling period check with the default of 30 days.

**Evidence** [loan_lead.py L391–392](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L391-L392) `run_cooling_period_task`; [loan_lead.py L17–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L17-L17) `<module>`; [hooks.py L373–376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L373-L376) `<module>`

---

<a id="l-rest-2-210"></a>

### L-REST-2-210 · Cooling period after rejection

`validation` · trigger `api:lending.loan_origination.doctype.loan_lead.loan_lead.validate_cooling_period` · applies to Loan Lead · confidence high

Run as a rule with write permission on the lead. The number of days is the loan product `cooling_period_days` when non-zero, otherwise the value passed by the caller. When it is 0 or less nothing is checked; otherwise a rejection of the same applicant within that window refuses the lead.

**Settings**

- Loan Product `cooling_period_days` overrides the caller value.

**Refused when**

- The applicant was rejected within the cooling period.

**Evidence** [loan_lead.py L398–420](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L398-L420) `validate_cooling_period`; [loan_lead.py L423–429](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L423-L429) `get_product_cooling_period`

---

<a id="l-rest-2-211"></a>

### L-REST-2-211 · Identity of a lead applicant

`defaulting` · trigger `called-by:applicant matching` · applies to Loan Lead · India-specific · confidence high

A lead with a `pan` is identified by the PAN alone. Without one it is identified by whichever of `email` and `mobile_number` is filled.

**Evidence** [loan_lead.py L440–449](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L440-L449) `get_applicant_identity`; [loan_lead.py L432–437](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L432-L437) `get_contact_identity`; [loan_lead.py L15–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L15-L16) `<module>`

**Tests cited** `TestApplicantExposureIdentity.test_contact_details_are_not_consulted_once_a_pan_identifies_the_applicant`

---

<a id="l-rest-2-212"></a>

### L-REST-2-212 · Finding the latest rejection

`calculation` · trigger `called-by:validate_cooling_period` · applies to Loan Lead · confidence high

Among leads not cancelled, other than this one, matching any identity value and with `rejected_on` later than now less the cooling days, the latest rejection is returned. A lead with no identity matches nothing.

**Evidence** [loan_lead.py L452–481](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L452-L481) `get_last_rejection`

---

<a id="l-rest-2-213"></a>

### L-REST-2-213 · Converting a lead into a loan application

`automation` · trigger `called-by:workflow task Convert to Loan Application` · applies to Loan Lead, Loan Application · confidence high

Needs read permission on the lead and create permission on Loan Application, then the mandatory verification check. A new application gets the lead link, email, name, phone, loan product, amount and `proposed_tenure` as repayment periods; when the lead names a customer the applicant is that Customer. It is saved with normal validation.

**Edge cases**

- The function itself does not check the lead document status or an earlier conversion.

**Evidence** [loan_lead.py L486–504](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L486-L504) `convert_to_loan_application`; [hooks.py L369–372](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L369-L372) `<module>`

---

<a id="l-rest-2-214"></a>

### L-REST-2-214 · Origination settings validation

`validation` · trigger `validate` · applies to Loan Origination Settings · confidence high

Saving validates the one-time password media first and the bureau adapter second.

**Evidence** [loan_origination_settings.py L40–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L40-L42) `LoanOriginationSettings.validate`

---

<a id="l-rest-2-215"></a>

### L-REST-2-215 · Credit bureau adapter must be registered

`validation` · trigger `validate` · applies to Loan Origination Settings · confidence high

Only when `credit_bureau_adapter` is non-empty and changed, it must be one of the registered credit bureau adapter keys.

**Refused when**

- The adapter is not registered; the registered ones are listed.

**Evidence** [loan_origination_settings.py L44–60](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L44-L60) `LoanOriginationSettings.validate_credit_bureau_adapter`

---

<a id="l-rest-2-216"></a>

### L-REST-2-216 · Enabling a one-time password medium

`validation` · trigger `validate` · applies to Loan Origination Settings · confidence high

Only media newly switched on are checked: the telephony app must be installed and TP OTP Settings must have the matching option enabled.

**Refused when**

- The telephony app is not installed.
- The matching option is off in TP OTP Settings.

**Evidence** [loan_origination_settings.py L62–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L62-L85) `LoanOriginationSettings.validate_otp_mediums`; [loan_lead.py L26–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L26-L41) `<module>`

---

<a id="l-rest-2-217"></a>

### L-REST-2-217 · Unique customer switch applied on save

`automation` · trigger `before_save` · applies to Loan Origination Settings, Customer · confidence high

Every save adds the unique constraints when `unique_customer` is on and removes them when it is off.

**Evidence** [loan_origination_settings.py L87–91](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L87-L91) `LoanOriginationSettings.before_save`

---

<a id="l-rest-2-218"></a>

### L-REST-2-218 · Adding unique constraints on Customer

`automation` · trigger `called-by:settings before_save` · applies to Customer · confidence high

For each of `mobile_no` and `email_id` not yet unique, a unique constraint is added to Customer. If adding one fails, for instance because of duplicates, all such constraints are removed again and no error is raised.

**Porting notes**

- The settings value can stay on while no constraint exists.

**Evidence** [loan_origination_settings.py L94–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L94-L106) `add_unique_constraints`; [loan_origination_settings.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L14-L14) `<module>`

---

<a id="l-rest-2-219"></a>

### L-REST-2-219 · Removing and detecting unique constraints

`automation` · trigger `called-by:settings before_save` · applies to Customer · confidence medium

The constrained fields are found in the database catalogue as the candidate columns of the Customer table that have a unique index; removal drops the index named unique_ followed by the field for each.

**Porting notes**

- This relies on MariaDB catalogue tables and schema changing statements, which commit outside the document transaction.

**Evidence** [loan_origination_settings.py L109–112](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L109-L112) `remove_unique_constraints`; [loan_origination_settings.py L115–127](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L115-L127) `get_fields_with_unique_constraints`; [loan_origination_settings.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L14-L14) `<module>`

---

<a id="l-rest-2-220"></a>

### L-REST-2-220 · Scorecard validation

`validation` · trigger `validate` · applies to Scorecard · confidence high

On save every attribute row is checked, then the value ranges of each attribute, then the grade bands.

**Evidence** [scorecard.py L37–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L37-L44) `Scorecard.validate`; [scorecard.py L60–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L60-L66) `Scorecard.bands_by_attribute`

---

<a id="l-rest-2-221"></a>

### L-REST-2-221 · Scorecard attributes must be engine variables

`validation` · trigger `validate` · applies to Scorecard · confidence high

An `attribute` outside `KNOWN_VARIABLES` is refused because it would never score and would turn approvals into referrals.

**Refused when**

- The attribute is not a variable the engine produces.

**Evidence** [scorecard.py L46–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L46-L58) `Scorecard.validate_attribute`; [decisioning.py L12–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L72) `<module>`

---

<a id="l-rest-2-222"></a>

### L-REST-2-222 · Ranges may not be inverted or overlap

`validation` · trigger `validate` · applies to Scorecard · confidence high

For the bands of one attribute (`min_range`, `max_range`) and for the grade bands (`min_score`, `max_score`), no row may have its low above its high, and after sorting by low no row may start at or below the previous row end, so touching ranges also count as overlapping.

**Refused when**

- A range has its low end above its high end.
- Two ranges overlap.

**Evidence** [scorecard.py L69–71](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L69-L71) `validate_ranges`; [scorecard.py L74–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L74-L85) `reject_inverted`; [scorecard.py L88–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L88-L97) `reject_overlap`; [scorecard.py L37–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L37-L44) `Scorecard.validate`

---

<a id="l-rest-2-223"></a>

### L-REST-2-223 · Company loan table duplicates

`validation` · trigger `validate` · applies to Company · confidence high

On Company save the consolidation date check runs, then no `classification_code` with the same written off flag may repeat in the classification ranges, and no code with the same security type may repeat in the provisioning configuration.

**Refused when**

- A classification is listed twice with the same written off flag.
- A classification and security type pair is listed twice.

**Evidence** [company.py L7–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/company.py#L7-L27) `validate_loan_tables`; [hooks.py L158–161](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L158-L161) `<module>`

---

<a id="l-rest-2-224"></a>

### L-REST-2-224 · Loan GL consolidation start date

`validation` · trigger `validate` · applies to Company · confidence high

Checked only when consolidation is on and a start date is set, and skipped when both were already so with the same date. The date must be later than the last posted loan GL and later than today.

**Refused when**

- The start date is not after the last posted loan GL.
- The start date is today or earlier.

**Evidence** [company.py L30–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/company.py#L30-L66) `validate_gl_consolidation_start_date`

---

<a id="l-rest-2-225"></a>

### L-REST-2-225 · Last posted loan GL date

`calculation` · trigger `called-by:validate_gl_consolidation_start_date` · applies to GL Entry · confidence high

It is the latest posting date among non-cancelled GL Entries of the company with voucher type Loan Interest Accrual or Loan Demand, or nothing.

**Evidence** [company.py L69–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/company.py#L69-L84) `last_posted_loan_gl_date`

---

<a id="l-rest-2-226"></a>

### L-REST-2-226 · Accounting dimension fields fetch from the loan

`defaulting` · trigger `called-by:Custom Field before_insert` · applies to Custom Field · confidence high

When a custom field being created is an accounting dimension on one of the listed lending related document types, its fetch source is set to the same field of the linked loan, through `loan` if the type has it, else `against_loan`; without either link nothing changes.

**Evidence** [custom_field.py L10–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/custom_field.py#L10-L18) `update_dimensions`; [custom_field.py L21–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/custom_field.py#L21-L22) `update_fetch_from`; [hooks.py L172–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L172-L174) `<module>`; [hooks.py L222–231](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L222-L231) `<module>`

---

<a id="l-rest-2-227"></a>

### L-REST-2-227 · Value date on GL entries

`defaulting` · trigger `called-by:GL dictionary building` · applies to GL Entry · confidence high

The GL row `value_date` is the document `value_date` when set; else the `disbursement_date` of a Loan Disbursement; else the `posting_date` of a Loan Interest Accrual; else the `demand_date` when the document has one; else not set.

**Evidence** [gl_entry.py L1–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/gl_entry.py#L1-L9) `update_value_date_in_gl_dict`; [hooks.py L294–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L294-L294) `<module>`

---

<a id="l-rest-2-228"></a>

### L-REST-2-228 · Journal Entry cancellation ignores loan links

`automation` · trigger `on_cancel` · applies to Journal Entry · confidence high

Cancelling a Journal Entry adds Loan, Loan Transfer, Loan Interest Accrual and Journal Entry to the linked document types ignored by the link check.

**Evidence** [journal_entry.py L1–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/journal_entry.py#L1-L7) `add_ignore_linked_doctypes_for_jv`; [hooks.py L175–177](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L175-L177) `<module>`

---

<a id="l-rest-2-229"></a>

### L-REST-2-229 · Charge demands from a loan Sales Invoice

`automation` · trigger `on_submit` · applies to Sales Invoice, Loan Demand · confidence high

When the company has loan accounting on and the invoice names a loan, no disbursement and is not a return, a Charges demand is raised per item with the item code as subtype, dated `value_date` and linked to the invoice. The amount is the item `base_net_amount` plus its item-wise tax, rounded to 2 decimals. On the last item the difference between `rounded_total` and the running total is added when its absolute value is below 1 and the result stays positive.

**Edge cases**

- The rounding difference compares the document currency total with company currency amounts, so it is skipped when they differ by 1 or more.

**Formula**

demand_amount = base_net_amount + tax; last item += rounded_total - total when abs &lt; 1

**Evidence** [sales_invoice.py L15–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L15-L38) `generate_demand`; [sales_invoice.py L193–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L193-L198) `get_item_wise_tax_amounts`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`; [hooks.py L162–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L162-L168) `<module>`

---

<a id="l-rest-2-230"></a>

### L-REST-2-230 · Item tax totals of an invoice

`calculation` · trigger `called-by:generate_demand and update_waived_amount_in_demand` · applies to Sales Invoice · confidence high

The tax of an item row is the sum of the amounts of its item-wise tax detail rows.

**Evidence** [sales_invoice.py L193–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L193-L198) `get_item_wise_tax_amounts`

---

<a id="l-rest-2-231"></a>

### L-REST-2-231 · Credit note waives charge demands

`posting` · trigger `on_submit` · applies to Sales Invoice, Loan Demand · confidence high

Only for a loan in status Active or Disbursed and a return invoice without `loan_repayment`. Per item the waived amount is the absolute net plus tax rounded to the currency precision (2 when unset). The submitted demand of the loan with that item code on the `return_against` invoice is located. If the outstanding less waived is -1 or lower the submit is refused; if the difference is strictly between -1 and 1 it is added to the waived amount. The demand `waived_amount` is increased and `outstanding_amount` reduced by it in the database; items without a demand are skipped.

**Refused when**

- The waived amount exceeds the outstanding amount by 1 or more.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| loan | none | demand outstanding reduced | waived amount per item | no reversal in this function |

**Evidence** [sales_invoice.py L41–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L41-L89) `update_waived_amount_in_demand`

---

<a id="l-rest-2-232"></a>

### L-REST-2-232 · Partner share of loan charges

`posting` · trigger `on_submit` · applies to Sales Invoice, Loan Partner · confidence high

When the invoice names a `loan_partner` with `enable_partner_accounting` on, each item whose item code is among the partner shareable types yields base amount times `partner_collection_percentage` over 100, and each item-wise tax row the same share of the tax. Each positive share is posted as a pair of GL rows. The rows are posted only when loan accounting is on for the company.

**Open questions**

- How these rows are reversed on invoice cancel depends on the Sales Invoice cancellation code outside this function.

**Formula**

share = amount * partner_collection_percentage / 100

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | item income account, or the tax account for a tax share | loan partner payable account | partner share of base item amount or tax | not handled by this function |

**Evidence** [sales_invoice.py L92–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L92-L135) `make_partner_charge_gl_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-rest-2-233"></a>

### L-REST-2-233 · GL row pair for a partner share

`posting` · trigger `called-by:make_partner_charge_gl_entries` · applies to Sales Invoice · confidence high

The pair debits the given income or tax account and credits the partner payable account with the same amount, both against the customer, with the item cost center and the item project or else the invoice project.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | income or tax account | partner payable account | share amount | follows the voucher |

**Evidence** [sales_invoice.py L148–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L148-L178) `make_partner_gl_entries`

---

<a id="l-rest-2-234"></a>

### L-REST-2-234 · Charges of a non-performing loan go to suspense

`posting` · trigger `on_submit` · applies to Sales Invoice, Loan · confidence high

When the invoice loan is flagged `is_npa`, the receivable charges of the invoice are moved to the suspense ledger for that loan with the invoice posting and value dates.

**Evidence** [sales_invoice.py L138–145](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L138-L145) `make_suspense_gl_entry_for_charges`

---

<a id="l-rest-2-235"></a>

### L-REST-2-235 · Cancelling an invoice cancels its demand

`automation` · trigger `on_cancel` · applies to Sales Invoice, Loan Demand · confidence high

With loan accounting on and a loan on the invoice, one Loan Demand linked to the invoice is looked up and cancelled, ignoring link checks.

**Edge cases**

- Only one demand is cancelled, although one is raised per item at submit.

**Evidence** [sales_invoice.py L181–190](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L181-L190) `cancel_demand`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`; [hooks.py L169–169](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L169-L169) `<module>`

---

<a id="l-rest-2-236"></a>

### L-REST-2-236 · Loan invoice posts against the loan

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

An invoice naming a loan gets `against_voucher_type` Loan and `against_voucher` set to that loan.

**Evidence** [sales_invoice.py L201–204](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/overrides/sales_invoice.py#L201-L204) `validate`; [hooks.py L170–170](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L170-L170) `<module>`

---
