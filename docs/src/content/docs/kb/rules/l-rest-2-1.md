---
title: "L-REST-2: rules 001 to 120"
description: "Rule catalogue for Loan security, collateral, origination, integrations and reports (part 2), part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [Loan security, collateral, origination, integrations and reports (part 2)](/kb/lending/l-rest-2/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-rest-2-001"></a>

### L-REST-2-001 · Adverse Action Reason master

`data-model` · trigger `validate` · applies to Adverse Action Reason · confidence high

An Adverse Action Reason has a mandatory, unique `reason_code` and a mandatory `description`, both shown in lists. The record is named from `reason_code`, uses it as its title and may be renamed (`allow_rename`).

**Evidence** [adverse_action_reason.json L13–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/adverse_action_reason/adverse_action_reason.json#L13-L27) `<module>`; [adverse_action_reason.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/adverse_action_reason/adverse_action_reason.json#L3-L3) `<module>`; [adverse_action_reason.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/adverse_action_reason/adverse_action_reason.json#L4-L4) `<module>`; [adverse_action_reason.json L78–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/adverse_action_reason/adverse_action_reason.json#L78-L78) `<module>`; [adverse_action_reason.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/adverse_action_reason/adverse_action_reason.py#L7-L7) `<module>`

---

<a id="l-rest-2-002"></a>

### L-REST-2-002 · Adverse Action Reason permissions

`permission` · trigger `validate` · applies to Adverse Action Reason · confidence high

System Manager and Loan Manager may create, read, write and delete Adverse Action Reasons and may report, export, email, print and share them. Loan Underwriter may read, report, export, email, print and share them but cannot create, change or delete.

**Evidence** [adverse_action_reason.json L38–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/adverse_action_reason/adverse_action_reason.json#L38-L72) `<module>`; [adverse_action_reason.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/adverse_action_reason/adverse_action_reason.py#L7-L7) `<module>`

---

<a id="l-rest-2-003"></a>

### L-REST-2-003 · Borrower KYC identity and tax ID fields

`data-model` · trigger `validate` · applies to Borrower KYC · confidence high

A Borrower KYC record holds what one borrower proved about themselves, kept once per customer so that a later loan can skip the checks. `customer` (link to Customer) is mandatory and unique and gives the record its name. `customer_name` is read-only and fetched from `customer.customer_name`, and is the title. `tax_id`, `name_on_record` (the name as the tax records give it), `tax_id_verified_on` and `tax_id_reference` are all read-only. Changes are tracked (`track_changes`).

**Evidence** [borrower_kyc.json L28–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.json#L28-L79) `<module>`; [borrower_kyc.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.json#L3-L3) `<module>`; [borrower_kyc.json L178–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.json#L178-L178) `<module>`; [borrower_kyc.json L179–179](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.json#L179-L179) `<module>`; [borrower_kyc.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.py#L7-L7) `<module>`

---

<a id="l-rest-2-004"></a>

### L-REST-2-004 · Borrower KYC document check fields

`data-model` · trigger `validate` · applies to Borrower KYC · confidence high

The KYC result fields are all read-only: `kyc_status` (blank, Pending, Verified or Rejected), `kyc_verified_on`, `kyc_reference` (the provider reference for the fetched documents), the hidden `kyc_request_id`, `name_as_per_kyc`, `date_of_birth` and `kyc_address`. No default status is declared.

**Evidence** [borrower_kyc.json L85–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.json#L85-L135) `<module>`; [borrower_kyc.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.py#L7-L7) `<module>`

---

<a id="l-rest-2-005"></a>

### L-REST-2-005 · Borrower KYC permissions

`permission` · trigger `validate` · applies to Borrower KYC · confidence high

Only System Manager may create, change or delete a Borrower KYC record through the permission table. Loan Manager may read, report, export, email, print and share it. Loan Underwriter may only read, print and report it.

**Evidence** [borrower_kyc.json L145–173](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.json#L145-L173) `<module>`; [borrower_kyc.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/borrower_kyc/borrower_kyc.py#L7-L7) `<module>`

---

<a id="l-rest-2-006"></a>

### L-REST-2-006 · Credit Bureau Report naming and applicant fields

`data-model` · trigger `validate` · applies to Credit Bureau Report · confidence high

A Credit Bureau Report is submittable (`is_submittable`) and is named by the pattern `LBR-.YYYY.-.#####`; it may be renamed. `applicant_type` is Customer (default) or Employee, and `applicant` is an indexed dynamic link of that type. `pan` is free text. `loan_lead` is a read-only, indexed link to the Loan Lead the report was pulled for; its description states that a lead from the Borrower Portal only uses reports pulled for it because its PAN is not verified. `amended_from` is a read-only, non-copied link.

**Evidence** [credit_bureau_report.json L27–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L27-L57) `<module>`; [credit_bureau_report.json L110–118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L110-L118) `<module>`; [credit_bureau_report.json L143–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L143-L143) `<module>`; [credit_bureau_report.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L4-L4) `<module>`; [credit_bureau_report.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L3-L3) `<module>`; [credit_bureau_report.py L10–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.py#L10-L10) `<module>`

---

<a id="l-rest-2-007"></a>

### L-REST-2-007 · Credit Bureau Report findings fields

`data-model` · trigger `validate` · applies to Credit Bureau Report · confidence high

`bureau` is mandatory and is one of CIBIL, Experian, Equifax, CRIF or Manual, where Manual means a score keyed in by an underwriter. `report_date` is a mandatory, indexed date-time. `score` is a whole number and `total_emi` is the currency amount of monthly obligations already reported against the applicant. `obligations_known` defaults to 1; its description says that clearing it makes total EMI read as unknown rather than zero so that affordability rules refer the application. `external_id` is the read-only provider reference of the pull.

**Evidence** [credit_bureau_report.json L62–96](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L62-L96) `<module>`; [credit_bureau_report.json L119–132](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L119-L132) `<module>`; [credit_bureau_report.py L10–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.py#L10-L10) `<module>`

---

<a id="l-rest-2-008"></a>

### L-REST-2-008 · Credit Bureau Report raw payload protection

`data-model` · trigger `validate` · applies to Credit Bureau Report · confidence high

The verbatim bureau response (`raw_payload`) and the attached `report_pdf` are at permission level 1, so only roles granted that level can see them. The attached `report_pdf` is also read-only.

**Evidence** [credit_bureau_report.json L103–109](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L103-L109) `<module>`; [credit_bureau_report.json L133–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L133-L139) `<module>`; [credit_bureau_report.py L10–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.py#L10-L10) `<module>`

---

<a id="l-rest-2-009"></a>

### L-REST-2-009 · Credit Bureau Report permissions

`permission` · trigger `validate` · applies to Credit Bureau Report · confidence high

System Manager and Loan Manager may create, read, write, delete, submit, cancel and amend Credit Bureau Reports. Loan Underwriter may create, read, write, submit and amend them but has no cancel or delete right. At permission level 1 only System Manager and Loan Manager have read and write access.

**Evidence** [credit_bureau_report.json L151–215](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.json#L151-L215) `<module>`; [credit_bureau_report.py L10–10](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/credit_bureau_report/credit_bureau_report.py#L10-L10) `<module>`

---

<a id="l-rest-2-010"></a>

### L-REST-2-010 · Decision Rule condition fields

`data-model` · trigger `validate` · applies to Decision Rule · confidence high

A Decision Rule is a child row (`istable`). `sequence` orders the rules; its description says the lowest is evaluated first and the first match wins. `variable` is a mandatory key of the decision context, offered from: age, applicant_type, bureau_score, dti_ratio, employment_type, existing_obligations, foir_ratio, loan_amount, loan_product, ltv_ratio, monthly_income, proposed_emi, rate_of_interest and tenure. `operator` is mandatory: &gt;, &gt;=, &lt;, &lt;=, ==, !=, in, not in or between. `value` is mandatory text; between takes two comma separated numbers and in and not in take a comma separated list.

**Evidence** [decision_rule.json L23–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_rule/decision_rule.json#L23-L58) `<module>`; [decision_rule.json L111–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_rule/decision_rule.json#L111-L111) `<module>`; [decision_rule.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_rule/decision_rule.py#L7-L7) `<module>`

---

<a id="l-rest-2-011"></a>

### L-REST-2-011 · Decision Rule outcome and term fields

`data-model` · trigger `validate` · applies to Decision Rule · confidence high

`outcome` is mandatory: Approve, Decline or Refer. `reason_code` links an Adverse Action Reason and is mandatory when the outcome is Decline. `stop_on_match` defaults to 1. The override fields `term_roi_override` (percent), `term_amount_cap` (currency) and `term_tenure_cap` (whole number) belong to a section shown only when the outcome is not Decline.

**Evidence** [decision_rule.json L59–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_rule/decision_rule.json#L59-L107) `<module>`; [decision_rule.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_rule/decision_rule.py#L7-L7) `<module>`

---

<a id="l-rest-2-012"></a>

### L-REST-2-012 · Decision Strategy definition

`data-model` · trigger `validate` · applies to Decision Strategy · confidence high

A Decision Strategy is named from its mandatory, unique `strategy_name`, which is also its title, and may be renamed. `strategy_type` is mandatory: Pre-Qualification, Knockout or Underwriting. `loan_product` is optional and a blank value means the strategy applies to every loan product. `priority` is a whole number; its description says the highest priority runs when several strategies match. `disabled` is a check, and the `rules` table of Decision Rule rows is mandatory.

**Evidence** [decision_strategy.json L19–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.json#L19-L70) `<module>`; [decision_strategy.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.json#L4-L4) `<module>`; [decision_strategy.json L121–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.json#L121-L121) `<module>`; [decision_strategy.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.json#L3-L3) `<module>`; [decision_strategy.py L20–20](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L20-L20) `<module>`

---

<a id="l-rest-2-013"></a>

### L-REST-2-013 · Decision Strategy permissions

`permission` · trigger `validate` · applies to Decision Strategy · confidence high

System Manager and Loan Manager may create, read, write and delete Decision Strategies. Loan Underwriter may read, report, export, email, print and share them only.

**Evidence** [decision_strategy.json L81–115](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.json#L81-L115) `<module>`; [decision_strategy.py L20–20](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/decision_strategy/decision_strategy.py#L20-L20) `<module>`

---

<a id="l-rest-2-014"></a>

### L-REST-2-014 · Loan Application Document row

`data-model` · trigger `validate` · applies to Loan Application Document · confidence high

A Loan Application Document is a child row (`istable`) with a mandatory attachment `file` and a mandatory `document_type` link to Loan Document Type.

**Evidence** [loan_application_document.json L13–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_application_document/loan_application_document.json#L13-L29) `<module>`; [loan_application_document.json L33–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_application_document/loan_application_document.json#L33-L33) `<module>`; [loan_application_document.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_application_document/loan_application_document.py#L8-L8) `<module>`

---

<a id="l-rest-2-015"></a>

### L-REST-2-015 · Loan Co-Applicants row

`data-model` · trigger `validate` · applies to Loan Co-Applicants · confidence high

A Loan Co-Applicants row is a child row (`istable`) holding `applicant_name`, `applicant_email` (email format) and `applicant_mobile` (phone format). The definition marks none of them mandatory.

**Evidence** [loan_co_applicants.json L14–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_co_applicants/loan_co_applicants.json#L14-L33) `<module>`; [loan_co_applicants.json L37–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_co_applicants/loan_co_applicants.json#L37-L37) `<module>`; [loan_co_applicants.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_co_applicants/loan_co_applicants.py#L8-L8) `<module>`

---

<a id="l-rest-2-016"></a>

### L-REST-2-016 · Loan Decision source fields

`data-model` · trigger `validate` · applies to Loan Decision · confidence high

A Loan Decision is submittable (`is_submittable`), named by the pattern `LDEC-.YYYY.-.#####`, titled by `loan_application` and cannot be renamed. `loan_application` is a mandatory, indexed link. `applicant_type` and `applicant` are read-only and fetched from the application. `strategy` may be left blank so the highest priority Underwriting strategy of the loan product is used, `scorecard` blank so the product scorecard is used, and `bureau_report` blank so the latest submitted report of the applicant is used. `bureau_score` is read-only and copied from the report so that a later pull cannot rewrite the decision.

**Evidence** [loan_decision.json L34–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L34-L92) `<module>`; [loan_decision.json L194–194](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L194-L194) `<module>`; [loan_decision.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L4-L4) `<module>`; [loan_decision.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L3-L3) `<module>`; [loan_decision.json L251–251](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L251-L251) `<module>`; [loan_decision.py L27–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L27-L27) `<module>`

---

<a id="l-rest-2-017"></a>

### L-REST-2-017 · Loan Decision outcome and recommended terms

`data-model` · trigger `validate` · applies to Loan Decision · confidence high

The outcome fields are read-only: `score`, `grade`, `decision` (blank, Approve, Decline or Refer) and `reason_codes`. `recommended_roi` (percent), `recommended_amount` (currency) and `recommended_tenure` (whole number) are read-only and each is shown only when it has a value; their section appears only when at least one of them has a value.

**Evidence** [loan_decision.json L98–161](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L98-L161) `<module>`; [loan_decision.py L27–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L27-L27) `<module>`

---

<a id="l-rest-2-018"></a>

### L-REST-2-018 · Loan Decision audit fields

`data-model` · trigger `validate` · applies to Loan Decision · confidence high

For audit a Loan Decision stores a read-only JSON `variable_snapshot` of everything the engine knew about the applicant at the moment of deciding, a read-only `decision_log` and a read-only, non-copied `amended_from` link.

**Evidence** [loan_decision.json L168–190](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L168-L190) `<module>`; [loan_decision.py L27–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L27-L27) `<module>`

---

<a id="l-rest-2-019"></a>

### L-REST-2-019 · Loan Decision permissions

`permission` · trigger `validate` · applies to Loan Decision · confidence high

System Manager and Loan Manager may create, read, write, delete, submit, cancel and amend Loan Decisions. Loan Underwriter may create, read, write and submit them but has no cancel, amend or delete right.

**Evidence** [loan_decision.json L202–245](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.json#L202-L245) `<module>`; [loan_decision.py L27–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.py#L27-L27) `<module>`

---

<a id="l-rest-2-020"></a>

### L-REST-2-020 · Loan Document Type master

`data-model` · trigger `validate` · applies to Loan Document Type · confidence high

A Loan Document Type is named from its unique `loan_document_type` value and may be renamed. The definition does not mark that field mandatory.

**Evidence** [loan_document_type.json L12–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_document_type/loan_document_type.json#L12-L17) `<module>`; [loan_document_type.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_document_type/loan_document_type.json#L4-L4) `<module>`; [loan_document_type.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_document_type/loan_document_type.json#L3-L3) `<module>`; [loan_document_type.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_document_type/loan_document_type.py#L8-L8) `<module>`

---

<a id="l-rest-2-021"></a>

### L-REST-2-021 · Loan Document Type permissions

`permission` · trigger `validate` · applies to Loan Document Type · confidence high

Only System Manager is listed for Loan Document Type, with create, read, write, delete, report, export, email, print and share rights.

**Evidence** [loan_document_type.json L28–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_document_type/loan_document_type.json#L28-L41) `<module>`; [loan_document_type.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_document_type/loan_document_type.py#L8-L8) `<module>`

---

<a id="l-rest-2-022"></a>

### L-REST-2-022 · Loan Lead naming and submission

`data-model` · trigger `validate` · applies to Loan Lead · confidence high

A Loan Lead is submittable (`is_submittable`), named by the pattern `LN-LEAD-.#####` and titled by `applicant_name`. `amended_from` is a read-only, non-copied, indexed link.

**Evidence** [loan_lead.json L60–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L60-L76) `<module>`; [loan_lead.json L362–362](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L362-L362) `<module>`; [loan_lead.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L3-L3) `<module>`; [loan_lead.json L390–390](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L390-L390) `<module>`; [loan_lead.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L44-L44) `<module>`

---

<a id="l-rest-2-023"></a>

### L-REST-2-023 · Loan Lead applicant identity fields

`data-model` · trigger `validate` · applies to Loan Lead · India-specific · confidence high

`applicant_name` is mandatory. `applicant_type` is mandatory: Individual or Business. `applicant_country` is an optional link; `pan` is shown only when the country is India. For an Individual, `employment_type` (Salaried or Self-employed), `date_of_birth`, `income` and `gender` are shown, and `date_of_birth` is also mandatory. `company_name` is shown only for a Business. `customer` is an indexed link set when an existing borrower raises the lead, so the application reuses that record. `lead_source` is free text and `age` is a hidden whole number.

**Evidence** [loan_lead.json L70–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L70-L125) `<module>`; [loan_lead.json L219–237](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L219-L237) `<module>`; [loan_lead.json L303–309](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L303-L309) `<module>`; [loan_lead.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L44-L44) `<module>`

---

<a id="l-rest-2-024"></a>

### L-REST-2-024 · Loan Lead contact and verification fields

`data-model` · trigger `validate` · applies to Loan Lead · confidence high

`mobile_number` (mandatory, indexed) and `email` (mandatory) identify how to reach the applicant; `address` and `contact` are optional links. `mobile_verification_status` and `email_verification_status` are read-only, not copied, default to Pending and take Pending, Initiated or Verified.

**Evidence** [loan_lead.json L141–147](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L141-L147) `<module>`; [loan_lead.json L168–218](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L168-L218) `<module>`; [loan_lead.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L44-L44) `<module>`

---

<a id="l-rest-2-025"></a>

### L-REST-2-025 · Loan Lead request and rejection fields

`data-model` · trigger `validate` · applies to Loan Lead · confidence high

`loan_product` and `loan_amount` are mandatory and `proposed_tenure` is an optional whole number. `status` is a read-only text. `rejected_on` is read-only, not copied and shown only when filled; its description says the applicant cooling period is counted from it.

**Evidence** [loan_lead.json L126–162](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L126-L162) `<module>`; [loan_lead.json L238–242](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L238-L242) `<module>`; [loan_lead.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L44-L44) `<module>`

---

<a id="l-rest-2-026"></a>

### L-REST-2-026 · Loan Lead pre-qualification result fields

`data-model` · trigger `validate` · applies to Loan Lead · confidence high

`prequalification_status` is read-only, not copied and takes blank, Pre-Qualified, Not Pre-Qualified or Referred; its description says it is only indicative and does not stop the lead becoming an application. `prequalified_on`, `prequalification_reason_codes`, `indicative_amount`, `indicative_roi` and `indicative_tenure` are read-only, not copied and each shown only when filled.

**Evidence** [loan_lead.json L248–302](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L248-L302) `<module>`; [loan_lead.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L44-L44) `<module>`

---

<a id="l-rest-2-027"></a>

### L-REST-2-027 · Loan Lead bureau consent and score fields

`data-model` · trigger `validate` · applies to Loan Lead · confidence high

`bureau_consent` is a non-copied check whose description says a bureau pull is refused without it. `bureau_consent_on` and `bureau_consent_version` (which wording was agreed) are read-only and not copied. `bureau_score` is read-only, not copied, shown when filled and described as coming from the most recent report on file for the PAN. `bureau_report` is a read-only, non-copied link shown when filled.

**Evidence** [loan_lead.json L315–358](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L315-L358) `<module>`; [loan_lead.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L44-L44) `<module>`

---

<a id="l-rest-2-028"></a>

### L-REST-2-028 · Loan Lead permissions

`permission` · trigger `validate` · applies to Loan Lead · confidence high

Only System Manager is listed in the Loan Lead permission table, with create, read, write, delete, submit, report, export, email, print and share rights; no cancel or amend right is listed.

**Evidence** [loan_lead.json L370–384](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.json#L370-L384) `<module>`; [loan_lead.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L44-L44) `<module>`

---

<a id="l-rest-2-029"></a>

### L-REST-2-029 · Origination settings: customer and employee switches

`data-model` · trigger `validate` · applies to Loan Origination Settings · confidence high

Loan Origination Settings is a single record (`issingle`). `unique_customer` (default 0) adds unique constraints to the email and phone number fields of Customer. `employee_loans` (default 0) adds the option to have employee loans.

**Settings**

- Loan Origination Settings `unique_customer` and `employee_loans`, both off by default.

**Evidence** [loan_origination_settings.json L28–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.json#L28-L41) `<module>`; [loan_origination_settings.json L140–140](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.json#L140-L140) `<module>`; [loan_origination_settings.py L17–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L17-L17) `<module>`

---

<a id="l-rest-2-030"></a>

### L-REST-2-030 · Origination settings: one-time password switches

`data-model` · trigger `validate` · applies to Loan Origination Settings · confidence high

`otp_for_email` and `otp_for_sms` (both default 0) switch on verification of a lead email address and mobile number; code length, validity and attempt limits are set elsewhere in TP OTP Settings. `otp_verification_mandatory` (default 0), shown only when either medium is on, means a lead cannot be converted to a Loan Application until every enabled medium is verified.

**Settings**

- `otp_for_email`, `otp_for_sms` and `otp_verification_mandatory` control lead verification.

**Evidence** [loan_origination_settings.json L42–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.json#L42-L78) `<module>`; [loan_origination_settings.py L17–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L17-L17) `<module>`

---

<a id="l-rest-2-031"></a>

### L-REST-2-031 · Origination settings: credit bureau and verification adapters

`data-model` · trigger `validate` · applies to Loan Origination Settings · confidence high

`credit_bureau_adapter` selects the adapter used for every bureau pull, and leaving it empty turns pulls off. `bureau_consent_version` (default 1.0) is recorded on each consenting lead and `bureau_consent_text` holds the wording. `tax_id_verification_adapter`, `kyc_adapter`, `bank_verification_adapter` and `esign_adapter` select the providers for the portal checks a borrower passes before a secured loan opens: tax ID, identity documents, bank account ownership and signing of the sanction letter. Credentials live in each adapter settings.

**Settings**

- Loan Origination Settings adapter fields; an empty `credit_bureau_adapter` disables bureau pulls.

**Evidence** [loan_origination_settings.json L84–136](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.json#L84-L136) `<module>`; [loan_origination_settings.py L17–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L17-L17) `<module>`

---

<a id="l-rest-2-032"></a>

### L-REST-2-032 · Loan Origination Settings permissions

`permission` · trigger `validate` · applies to Loan Origination Settings · confidence high

Only System Manager is listed for Loan Origination Settings, with create, read, write, delete, print, email and share rights.

**Evidence** [loan_origination_settings.json L147–158](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.json#L147-L158) `<module>`; [loan_origination_settings.py L17–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L17-L17) `<module>`

---

<a id="l-rest-2-033"></a>

### L-REST-2-033 · Loan Purpose master

`data-model` · trigger `validate` · applies to Loan Purpose · confidence high

A Loan Purpose is named from its unique `loan_purpose` value, which is also its title, and may be renamed. The definition does not mark the field mandatory.

**Evidence** [loan_purpose.json L18–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_purpose/loan_purpose.json#L18-L23) `<module>`; [loan_purpose.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_purpose/loan_purpose.json#L4-L4) `<module>`; [loan_purpose.json L53–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_purpose/loan_purpose.json#L53-L53) `<module>`; [loan_purpose.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_purpose/loan_purpose.json#L3-L3) `<module>`; [loan_purpose.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_purpose/loan_purpose.py#L8-L8) `<module>`

---

<a id="l-rest-2-034"></a>

### L-REST-2-034 · Loan Purpose permissions

`permission` · trigger `validate` · applies to Loan Purpose · confidence high

Only System Manager is listed for Loan Purpose, with create, read, write, delete, report, export, email, print and share rights.

**Evidence** [loan_purpose.json L34–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_purpose/loan_purpose.json#L34-L47) `<module>`; [loan_purpose.py L8–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_purpose/loan_purpose.py#L8-L8) `<module>`

---

<a id="l-rest-2-035"></a>

### L-REST-2-035 · Scorecard definition

`data-model` · trigger `validate` · applies to Scorecard · confidence high

A Scorecard is named from its mandatory, unique `scorecard_name`, which is also its title, and may be renamed. A blank `loan_product` means it applies to every product. `base_score` is the whole number every applicant starts from, with attribute points added on top. The `attributes` table of Scorecard Attribute rows and the `grade_bands` table of Scorecard Grade Band rows are both mandatory.

**Evidence** [scorecard.json L19–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.json#L19-L68) `<module>`; [scorecard.json L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.json#L4-L4) `<module>`; [scorecard.json L119–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.json#L119-L119) `<module>`; [scorecard.json L3–3](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.json#L3-L3) `<module>`; [scorecard.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L14-L14) `<module>`

---

<a id="l-rest-2-036"></a>

### L-REST-2-036 · Scorecard permissions

`permission` · trigger `validate` · applies to Scorecard · confidence high

System Manager and Loan Manager may create, read, write and delete Scorecards. Loan Underwriter may read, report, export, email, print and share them only.

**Evidence** [scorecard.json L79–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.json#L79-L113) `<module>`; [scorecard.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard/scorecard.py#L14-L14) `<module>`

---

<a id="l-rest-2-037"></a>

### L-REST-2-037 · Scorecard Attribute row

`data-model` · trigger `validate` · applies to Scorecard Attribute · confidence high

A Scorecard Attribute is a child row (`istable`) with mandatory `attribute`, `min_range`, `max_range` (decimal numbers) and `points` (whole number). `attribute` is a key of the decision context, offered from: age, applicant_type, bureau_score, dti_ratio, employment_type, existing_obligations, foir_ratio, loan_amount, loan_product, ltv_ratio, monthly_income, proposed_emi, rate_of_interest and tenure. Its description notes that bands compare numbers, so an attribute that never carries a number scores nothing.

**Evidence** [scorecard_attribute.json L15–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard_attribute/scorecard_attribute.json#L15-L48) `<module>`; [scorecard_attribute.json L52–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard_attribute/scorecard_attribute.json#L52-L52) `<module>`; [scorecard_attribute.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard_attribute/scorecard_attribute.py#L7-L7) `<module>`

---

<a id="l-rest-2-038"></a>

### L-REST-2-038 · Scorecard Grade Band row

`data-model` · trigger `validate` · applies to Scorecard Grade Band · confidence high

A Scorecard Grade Band is a child row (`istable`) with a mandatory `grade` text and mandatory whole numbers `min_score` and `max_score`.

**Evidence** [scorecard_grade_band.json L14–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard_grade_band/scorecard_grade_band.json#L14-L37) `<module>`; [scorecard_grade_band.json L41–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard_grade_band/scorecard_grade_band.json#L41-L41) `<module>`; [scorecard_grade_band.py L7–7](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/scorecard_grade_band/scorecard_grade_band.py#L7-L7) `<module>`

---

<a id="l-rest-2-039"></a>

### L-REST-2-039 · Lending setup collateral kinds

`data-model` · trigger `called-by:get_collateral_kinds` · applies to Lending Setup page · confidence high

The setup page offers four collateral kinds declared in `COLLATERAL_KINDS`: Mutual Funds, Gold, Shares and Vehicles, each with a description and an icon. Only Mutual Funds names an onboarding checklist (Mutual Fund Onboarding) and a workspace (Mutual Funds); the other three have neither.

**Evidence** [lending_setup.py L6–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/page/lending_setup/lending_setup.py#L6-L18) `<module>`

---

<a id="l-rest-2-040"></a>

### L-REST-2-040 · Lending setup page display

`report` · trigger `client` · applies to Lending Setup page · confidence high

The Lending Setup page asks what the lender lends against and, every time it is shown, reloads the kinds from `get_collateral_kinds`. A kind without a `workspace` in the reply is shown as a disabled button with no status. A kind with a workspace shows that it is set up when `done` equals `total`, otherwise how many of the steps are done, and clicking it opens that workspace.

**Evidence** [lending_setup.js L4–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/page/lending_setup/lending_setup.js#L4-L26) `<module>`; [lending_setup.js L28–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/page/lending_setup/lending_setup.js#L28-L56) `<module>`

---

<a id="l-rest-2-041"></a>

### L-REST-2-041 · Lending setup page roles

`permission` · trigger `client` · applies to Lending Setup page · confidence high

The Lending Setup page is declared for the roles System Manager and Loan Manager.

**Evidence** [lending_setup.json L1–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/page/lending_setup/lending_setup.json#L1-L27) `<module>`; [lending_setup.py L21–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/page/lending_setup/lending_setup.py#L21-L23) `<module>`

---

<a id="l-rest-2-042"></a>

### L-REST-2-042 · Decision values and strategy types

`data-model` · trigger `called-by:decisioning engine` · applies to Decision Strategy, Loan Decision, Loan Lead · confidence high

The decision engine uses three verdicts, `APPROVE`, `REFER` and `DECLINE`, and three strategy types, Pre-Qualification, Knockout and Underwriting. For pre-qualification the verdicts are translated to lead statuses through `PREQUALIFICATION_STATUS`: Approve becomes Pre-Qualified, Refer becomes Referred and Decline becomes Not Pre-Qualified.

**Evidence** [decisioning.py L12–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L12-L24) `<module>`

---

<a id="l-rest-2-043"></a>

### L-REST-2-043 · Allowed decision rule operators

`data-model` · trigger `called-by:decisioning engine` · applies to Decision Rule · confidence high

The engine groups rule operators into ordered comparisons (`COMPARISONS`: greater than, greater or equal, less than, less or equal, which are also the `SCALAR_OPERATORS`), equality tests (== and !=), membership tests (in and not in) and between. Their union is `ALLOWED_OPERATORS`.

**Evidence** [decisioning.py L28–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L28-L41) `<module>`

---

<a id="l-rest-2-044"></a>

### L-REST-2-044 · Applicant types accepted per strategy type

`data-model` · trigger `called-by:decisioning engine` · applies to Decision Strategy · confidence high

`APPLICANT_TYPES` declares which applicant types each strategy type works with: Pre-Qualification and Knockout use Individual and Business, which are lead types, while Underwriting uses Customer and Employee.

**Evidence** [decisioning.py L43–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L43-L47) `<module>`

---

<a id="l-rest-2-045"></a>

### L-REST-2-045 · Decision context variable names and engine lookups

`data-model` · trigger `called-by:decisioning engine` · applies to Decision Rule, Scorecard Attribute, Decision Strategy, Scorecard · confidence high

The known decision variables (`KNOWN_VARIABLES`) are age, applicant_type, bureau_score, dti_ratio, employment_type, existing_obligations, foir_ratio, loan_amount, loan_product, ltv_ratio, monthly_income, proposed_emi, rate_of_interest and tenure. A product-agnostic record is matched by a `loan_product` that is empty or missing (`PRODUCT_AGNOSTIC`). From a bureau report the engine reads `name`, `score`, `total_emi` and `obligations_known` (`BUREAU_FIELDS`), and the recommended terms it handles are `recommended_roi`, `recommended_amount` and `recommended_tenure`.

**Evidence** [decisioning.py L49–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L49-L72) `<module>`

---

<a id="l-rest-2-046"></a>

### L-REST-2-046 · Applicant facts shared across strategy test runs

`data-model` · trigger `called-by:compare_strategies` · applies to Loan Decision · confidence high

`APPLICANT_FIELDS` names the values that describe the applicant and not a particular strategy: `scorecard`, `bureau_report`, `bureau_score`, `score`, `grade` and `variable_snapshot`.

**Evidence** [decisioning.py L672–679](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/decisioning.py#L672-L679) `<module>`

---

<a id="l-rest-2-047"></a>

### L-REST-2-047 · Loan Lead identity, rejection and source constants

`data-model` · trigger `called-by:loan lead functions` · applies to Loan Lead · India-specific · confidence high

The lead logic identifies an applicant by `pan` (`PAN_IDENTITY_FIELDS`) and by `email` and `mobile_number` (`CONTACT_IDENTITY_FIELDS`). The PAN country is India, the rejected workflow state is Rejected, the portal lead source is Portal, the telephony application is named telephony and the default cooling period after rejection is 30 days (`DEFAULT_COOLING_PERIOD_DAYS`).

**Evidence** [loan_lead.py L11–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L11-L17) `<module>`

---

<a id="l-rest-2-048"></a>

### L-REST-2-048 · One-time password limits and media

`data-model` · trigger `called-by:lead verification functions` · applies to Loan Lead · confidence high

Lead verification is limited to 50 leads per bulk request (`MAX_BULK_OTP_LEADS`); the rate limit constants are 30 sends (`OTP_SEND_LIMIT`), 60 verifications (`OTP_VERIFY_LIMIT`) and 5 bulk sends (`BULK_OTP_SEND_LIMIT`) per window of 60 * 60 seconds. `OTP_MEDIUM_FIELD_MAP` ties Email to the lead `email`, `email_verification_status`, the switch `otp_for_email` and the telephony field `enable_email_otp`, and ties SMS to `mobile_number`, `mobile_verification_status`, `otp_for_sms` and the telephony field `enabled`.

**Evidence** [loan_lead.py L19–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/loan_lead.py#L19-L41) `<module>`

---

<a id="l-rest-2-049"></a>

### L-REST-2-049 · Applicant exposure constants

`data-model` · trigger `called-by:applicant exposure checks` · applies to Loan Lead, Loan · confidence high

The exposure check defaults the maximum number of live loans to 0 (`DEFAULT_MAXIMUM_LIVE_LOANS`). A loan counts as live in the statuses Sanctioned, Partially Disbursed, Disbursed, Active and Loan Closure Requested (`LIVE_LOAN_STATUSES`). Lead fields are matched to Customer fields through `CUSTOMER_FIELD_BY_LEAD_FIELD`: `pan` to `pan`, `email` to `email_id` and `mobile_number` to `mobile_no`.

**Evidence** [applicant_exposure.py L19–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_lead/applicant_exposure.py#L19-L34) `<module>`

---

<a id="l-rest-2-050"></a>

### L-REST-2-050 · Customer fields that can be made unique

`data-model` · trigger `called-by:settings controller` · applies to Loan Origination Settings, Customer · confidence high

The Customer fields that the unique customer setting can constrain are `mobile_no` and `email_id` (`fields_that_can_have_unique_constraints`).

**Evidence** [loan_origination_settings.py L14–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.py#L14-L14) `<module>`

---

<a id="l-rest-2-051"></a>

### L-REST-2-051 · Shortfall ageing bands

`report` · trigger `report:Shortfall Ageing` · applies to Loan Security Shortfall · confidence high

The shortfall ageing bands (`AGEING_BUCKETS`) are declared as upper limit and label pairs: 7 as 0-7, 15 as 8-15 and 30 as 16-30. How ages beyond the last limit are labelled is decided by the report function that reads the bands.

**Evidence** [shortfall_ageing.py L12–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.py#L12-L12) `<module>`

---

<a id="l-rest-2-052"></a>

### L-REST-2-052 · ALM Audit Report filters

`report` · trigger `client` · applies to ALM Audit Report · confidence high

The ALM Audit Report asks for `company` is mandatory and defaults to the user default company, and for a mandatory `as_on_date` that defaults to today.

**Evidence** [alm_audit_report.js L1–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.js#L1-L23) `<module>`

---

<a id="l-rest-2-053"></a>

### L-REST-2-053 · Company-only security exposure report filters

`report` · trigger `client` · applies to Applicant-Wise Loan Security Exposure, Loan Security Exposure · confidence high

The Applicant-Wise Loan Security Exposure and Loan Security Exposure reports each have a single filter: `company` is mandatory and defaults to the user default company.

**Evidence** [applicant_wise_loan_security_exposure.js L1–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.js#L1-L17) `<module>`; [loan_security_exposure.js L1–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_exposure/loan_security_exposure.js#L1-L17) `<module>`

---

<a id="l-rest-2-054"></a>

### L-REST-2-054 · Disbursement Analysis Report applicant filters

`report` · trigger `client` · applies to Disbursement Analysis Report · confidence high

The Disbursement Analysis Report asks for `company` is mandatory and defaults to the user default company. `applicant_type` is mandatory, Customer (default) or Employee. `applicant` is a dynamic link of the chosen type; choosing an applicant with no type is refused with a request to select the type first. When the type is Employee the applicant list is limited to the company; for Customer it is not limited. There is no date filter. Changing `applicant_type` clears applicant, loan product, loan and disbursement; changing `applicant` clears loan product and loan. Each such change refreshes the report.

**Refused when**

- Picking an applicant while no applicant type is selected is refused with a request to select the type first.

**Evidence** [disbursement_analysis_report.js L5–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/disbursement_analysis_report/disbursement_analysis_report.js#L5-L59) `<module>`

---

<a id="l-rest-2-055"></a>

### L-REST-2-055 · Disbursement Analysis Report loan filters

`report` · trigger `client` · applies to Disbursement Analysis Report · confidence high

In the Disbursement Analysis Report the `loan_product` list is limited to the company, and changing it clears `loan` and `loan_disbursement`. The `loan` list offers submitted loans (`docstatus` 1) of the company and of the chosen product if any; changing it clears the disbursement. The `loan_disbursement` list offers submitted disbursements of the company, narrowed by `against_loan` and `loan_product` when chosen.

**Evidence** [disbursement_analysis_report.js L60–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/disbursement_analysis_report/disbursement_analysis_report.js#L60-L119) `<module>`

---

<a id="l-rest-2-056"></a>

### L-REST-2-056 · Loan Outstanding Report applicant filters

`report` · trigger `client` · applies to Loan Outstanding Report · confidence high

The Loan Outstanding Report asks for `company` is mandatory and defaults to the user default company. `applicant_type` is mandatory, Customer (default) or Employee. `applicant` is a dynamic link of the chosen type; choosing an applicant with no type is refused with a request to select the type first. When the type is Employee the applicant list is limited to the company; for Customer it is not limited. It also has a mandatory `as_on_date` defaulting to today that refreshes the report on change. Changing `applicant_type` clears applicant, loan product, loan and disbursement; changing `applicant` clears loan product and loan. Each such change refreshes the report.

**Refused when**

- Picking an applicant while no applicant type is selected is refused with a request to select the type first.

**Evidence** [loan_outstanding_report.js L5–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.js#L5-L59) `<module>`

---

<a id="l-rest-2-057"></a>

### L-REST-2-057 · Loan Outstanding Report loan filters

`report` · trigger `client` · applies to Loan Outstanding Report · confidence high

In the Loan Outstanding Report the `loan_product` list is limited to the company, and changing it clears `loan` and `loan_disbursement`. The `loan` list offers submitted loans (`docstatus` 1) of the company and of the chosen product if any; changing it clears the disbursement. The `loan_disbursement` list offers submitted disbursements of the company, narrowed by `against_loan` and `loan_product` when chosen.

**Evidence** [loan_outstanding_report.js L70–129](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.js#L70-L129) `<module>`

---

<a id="l-rest-2-058"></a>

### L-REST-2-058 · Future Cashflow Report filters

`report` · trigger `client` · applies to Future Cashflow Report · confidence high

The Future Cashflow Report asks for `company` is mandatory and defaults to the user default company and a mandatory `as_on_date` defaulting to today. The `loan_product` list is limited to the company and changing it clears `loan`. The `loan` list offers submitted loans (`docstatus` 1) of the company and product, and `loan_disbursement` offers submitted disbursements of the company narrowed by `against_loan` and `loan_product` when chosen. Changing the loan does not clear an already chosen disbursement.

**Evidence** [future_cashflow_report.js L4–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/future_cashflow_report/future_cashflow_report.js#L4-L76) `<module>`

---

<a id="l-rest-2-059"></a>

### L-REST-2-059 · Past Cashflow Report filters

`report` · trigger `client` · applies to Past Cashflow Report · confidence high

The Past Cashflow Report asks for `company` is mandatory and defaults to the user default company and a mandatory `as_on_date` defaulting to today. `applicant_type` is mandatory, Customer (default) or Employee. `applicant` is a dynamic link of the chosen type; choosing an applicant with no type is refused with a request to select the type first. Employee applicants are limited to the company. The product list is limited to the company, and the loan list to submitted loans (`docstatus` 1) of the company and product. Changing the type clears applicant, product and loan; changing the applicant clears product and loan; changing the product clears the loan.

**Refused when**

- Picking an applicant while no applicant type is selected is refused with a request to select the type first.

**Evidence** [past_cashflow_report.js L4–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/past_cashflow_report/past_cashflow_report.js#L4-L101) `<module>`

---

<a id="l-rest-2-060"></a>

### L-REST-2-060 · Loan Repayment and Closure filters

`report` · trigger `client` · applies to Loan Repayment and Closure · confidence high

The Loan Repayment and Closure report asks for `company` is mandatory and defaults to the user default company, a mandatory `from_date` defaulting to one month ago and a mandatory `to_date` defaulting to today, and offers an optional `loan_product` and `loan`. `applicant_type` is mandatory, Customer (default) or Employee, and changing it clears `applicant`. Choosing an applicant with no type is refused.

**Refused when**

- Picking an applicant while no applicant type is selected is refused with a request to select the type first.

**Edge cases**

- The `loan_product` filter declares no options for its link.

**Evidence** [loan_repayment_and_closure.js L5–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_repayment_and_closure/loan_repayment_and_closure.js#L5-L66) `<module>`

---

<a id="l-rest-2-061"></a>

### L-REST-2-061 · Loan Security Status filters

`report` · trigger `client` · applies to Loan Security Status · confidence high

The Loan Security Status report asks for `company` is mandatory and defaults to the user default company. `applicant_type` is mandatory, Customer (default) or Employee, and changing it clears `applicant`; an applicant without a type is refused. `pledge_status` is blank, Pledge Requested, Pledged or Unpledged.

**Refused when**

- Picking an applicant while no applicant type is selected is refused with a request to select the type first.

**Evidence** [loan_security_status.js L5–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_status/loan_security_status.js#L5-L46) `<module>`

---

<a id="l-rest-2-062"></a>

### L-REST-2-062 · Loan Statement of Account filters

`report` · trigger `client` · applies to Loan Statement of Account · confidence high

The Loan Statement of Account asks for `company` is mandatory and defaults to the user default company, `applicant_type` (mandatory, Customer by default or Employee), an optional `applicant` of that type, an optional `loan` limited to the company and to the applicant when chosen, an optional `loan_product`, a mandatory `from_date` defaulting to 12 months ago, a mandatory `to_date` defaulting to today and a view (`group_by`) of Detailed (default) or Grouped. Changing the type clears applicant and loan, and an applicant without a type is refused.

**Refused when**

- Picking an applicant while no applicant type is selected is refused with a request to select the type first.

**Evidence** [loan_statement_of_account.js L4–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.js#L4-L83) `<module>`

---

<a id="l-rest-2-063"></a>

### L-REST-2-063 · Loan Security Ledger filters and quantity colours

`report` · trigger `client` · applies to Loan Security Ledger · confidence high

The Loan Security Ledger has optional filters for `loan`, `applicant` (a Customer) and `loan_security`, and no company or date filter in the browser. A quantity is shown in red when the third column of the row reads Loan Security Release and in green when it reads Loan Security Assignment; other rows are not coloured.

**Evidence** [loan_security_ledger.js L4–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_ledger/loan_security_ledger.js#L4-L35) `<module>`

---

<a id="l-rest-2-064"></a>

### L-REST-2-064 · LTV by Loan filters and headroom highlight

`report` · trigger `client` · applies to LTV by Loan · confidence high

LTV by Loan asks for `company` is mandatory and defaults to the user default company, with optional `applicant` (a Customer) and `loan_product`, and a check `only_above_ltv` to list only loans above their loan-to-value limit. A `headroom` value below 0 is shown in red.

**Evidence** [ltv_by_loan.js L4–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/ltv_by_loan/ltv_by_loan.js#L4-L40) `<module>`

---

<a id="l-rest-2-065"></a>

### L-REST-2-065 · Pledged Collateral filters and missing price marker

`report` · trigger `client` · applies to Pledged Collateral · confidence high

Pledged Collateral asks for `company` is mandatory and defaults to the user default company, with optional `loan`, `applicant` (a Customer) and `loan_security_type`. A row whose `price` is empty or zero shows a red note that there is no current price in place of the value.

**Evidence** [pledged_collateral.js L4–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/pledged_collateral/pledged_collateral.js#L4-L42) `<module>`

---

<a id="l-rest-2-066"></a>

### L-REST-2-066 · Shortfall Ageing filters and overdue highlight

`report` · trigger `client` · applies to Shortfall Ageing · confidence high

Shortfall Ageing asks for `company` is mandatory and defaults to the user default company, with optional `applicant` (a Customer) and `status` of Pending, Notified, Escalated or Sale Triggered, where blank shows every open shortfall. A `days_past_cure_by` above 0 is shown in red.

**Evidence** [shortfall_ageing.js L4–36](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/shortfall_ageing/shortfall_ageing.js#L4-L36) `<module>`

---

<a id="l-rest-2-067"></a>

### L-REST-2-067 · Loan Decision form pickers

`defaulting` · trigger `client` · applies to Loan Decision · confidence high

On a Loan Decision the `strategy` picker offers only enabled Underwriting strategies (`disabled` 0). The `bureau_report` picker offers only submitted reports (`docstatus` 1), further limited to the applicant type and applicant when both are known on the decision. The scorecard picker is not filtered by this script.

**Evidence** [loan_decision.js L4–20](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.js#L4-L20) `<module>`

---

<a id="l-rest-2-068"></a>

### L-REST-2-068 · Loan Decision test run

`automation` · trigger `client` · applies to Loan Decision · confidence high

Once a Loan Decision names a `loan_application`, the form offers a Test Run button. It calls `compare_strategies` with the application and the form values of `strategy`, `scorecard` and `bureau_report`, freezing the screen while it runs, and shows the reply in a dialog. The dialog states that nothing was saved, no Loan Decision was created and the application was not touched.

**Evidence** [loan_decision.js L22–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.js#L22-L43) `<module>`; [loan_decision.js L45–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.js#L45-L67) `<module>`

---

<a id="l-rest-2-069"></a>

### L-REST-2-069 · Test run dialog: applicant facts

`report` · trigger `client` · applies to Loan Decision · confidence high

The test run dialog first shows what the engine sees for every strategy: scorecard, bureau report, bureau score, score, grade and the variables of `variable_snapshot` sorted by name. A snapshot that cannot be parsed shows a dash, and an empty one shows that nothing was collected for the applicant.

**Evidence** [loan_decision.js L69–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.js#L69-L93) `<module>`; [loan_decision.js L95–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.js#L95-L113) `<module>`

---

<a id="l-rest-2-070"></a>

### L-REST-2-070 · Test run dialog: strategy comparison

`report` · trigger `client` · applies to Loan Decision · confidence high

The dialog then lists each returned strategy with its priority (0 when empty), verdict, reason codes, recommended terms and an expandable decision log, and marks the row flagged `selected` as the one that runs. A row without a verdict reads that no rule matched. Recommended rate, amount cap and tenure cap appear only when set. With no rows the dialog says no enabled Underwriting strategy applies to the loan product, so the application cannot be decided.

**Evidence** [loan_decision.js L115–150](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.js#L115-L150) `<module>`; [loan_decision.js L152–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_decision/loan_decision.js#L152-L198) `<module>`

---

<a id="l-rest-2-071"></a>

### L-REST-2-071 · Settings form adapter choices

`defaulting` · trigger `client` · applies to Loan Origination Settings · confidence high

Each time the settings form refreshes, the choices of the five adapter fields are loaded from `adapter_choices` for their provider type: Credit Bureau, Tax ID Verification, KYC, Bank Account Verification and eSign. A blank choice is always first, and a currently saved adapter that is no longer offered is kept in the list so it is not lost.

**Evidence** [loan_origination_settings.js L4–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_origination/doctype/loan_origination_settings/loan_origination_settings.js#L4-L37) `<module>`

---

<a id="l-rest-2-072"></a>

### L-REST-2-072 · Bank reconciliation: Loan Repayment voucher type

`integration` · trigger `client` · applies to Loan Repayment, Bank Transaction · confidence high

The bank reconciliation tool gets a Loan Repayment voucher type that applies only to bank transactions with a `deposit` above 0. When the user chooses to create such a voucher, `against_loan` and `repayment_type` are shown and mandatory. The repayment type is Normal Repayment (default), Advance Payment, Pre Payment, Loan Closure, Partial Settlement, Full Settlement or Write Off Recovery.

**Evidence** [bank_reconciliation_tool.js L3–6](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/bank_reconciliation_tool.js#L3-L6) `<module>`; [bank_reconciliation_tool.js L8–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/bank_reconciliation_tool.js#L8-L52) `<module>`

---

<a id="l-rest-2-073"></a>

### L-REST-2-073 · Bank reconciliation: loan and disbursement pickers

`integration` · trigger `client` · applies to Loan Repayment, Bank Transaction · confidence high

The loan picker offers submitted loans (`docstatus` 1) of the reconciliation company whose status is not Draft, Sanctioned, Closed or Settled, limited to the party when both `party_type` and `party` are entered. `loan_disbursement` appears once a loan is chosen and offers submitted disbursements of that loan; it is optional.

**Evidence** [bank_reconciliation_tool.js L19–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/bank_reconciliation_tool.js#L19-L34) `<module>`; [bank_reconciliation_tool.js L53–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/bank_reconciliation_tool.js#L53-L68) `<module>`

---

<a id="l-rest-2-074"></a>

### L-REST-2-074 · Bank reconciliation: creating the repayment

`integration` · trigger `client` · applies to Loan Repayment, Bank Transaction · confidence high

Creating the voucher calls `create_loan_repayment_bts` with the bank transaction name, `against_loan`, `repayment_type`, `loan_disbursement`, `reference_number`, `reference_date`, `posting_date`, `mode_of_payment`, `cost_center` and the `allow_edit` flag.

**Evidence** [bank_reconciliation_tool.js L72–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/bank_reconciliation_tool.js#L72-L89) `<module>`

---

<a id="l-rest-2-075"></a>

### L-REST-2-075 · Desk bundle loading

`integration` · trigger `client` · applies to all desk pages · confidence high

The application loads the `lending.bundle.js` bundle into the desk; it imports the shared loan form helpers, the Customer button, the bank reconciliation voucher type and the telemetry script.

**Evidence** [lending.bundle.js L1–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/lending.bundle.js#L1-L4) `<module>`; [hooks.py L44–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L44-L44) `<module>`

---

<a id="l-rest-2-076"></a>

### L-REST-2-076 · Loan Application button on Customer

`defaulting` · trigger `client` · applies to Customer, Loan Application · confidence high

A Customer form whose `is_npa` flag is not set offers Create, Loan Application, which opens a new application with `applicant_type` Customer and `applicant` set to that customer. A customer flagged as non-performing gets no button.

**Evidence** [custom_customer.js L1–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/custom_customer.js#L1-L15) `<module>`

---

<a id="l-rest-2-077"></a>

### L-REST-2-077 · Accounting Ledger button on loan documents

`report` · trigger `client` · applies to Loan Disbursement, Loan Repayment, Loan Interest Accrual, Loan Write Off, Loan Demand, Loan Refund · confidence high

Forms that register the shared helper (`setup_filters`) read `enable_loan_accounting` of their company on refresh. When it is on, the document is a Loan Disbursement, Loan Repayment, Loan Interest Accrual, Loan Write Off, Loan Demand or Loan Refund and its `docstatus` is above 0, a View, Accounting Ledger button opens General Ledger for that voucher, grouped by voucher and showing cancelled entries when `docstatus` is 2. Both report dates are the first of `accrual_date`, `posting_date` and `demand_date` that is filled.

**Edge cases**

- The helper also hides the company field on every refresh of a registered form, whatever the accounting setting.

**Evidence** [loan_common.js L6–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/loan_common.js#L6-L29) `<module>`; [loan_demand.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.js#L4-L4) `<module>`; [loan_application.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.js#L4-L4) `<module>`; [loan_repayment.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.js#L4-L4) `<module>`; [loan.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.js#L4-L4) `<module>`; [loan_refund.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_refund/loan_refund.js#L4-L4) `<module>`; [loan_interest_accrual.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.js#L4-L4) `<module>`; [loan_disbursement.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.js#L4-L4) `<module>`; [loan_write_off.js L4–4](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_write_off/loan_write_off.js#L4-L4) `<module>`

---

<a id="l-rest-2-078"></a>

### L-REST-2-078 · Applicant name fill on Loan

`defaulting` · trigger `client` · applies to Loan · confidence high

On a Loan form, changing `applicant` loads the applicant record and sets `applicant_name` to its `employee_name`, or else its `member_name`; clearing the applicant clears the name. Other registered document types are skipped.

**Edge cases**

- A record with neither of those two fields yields no name from this script.

**Evidence** [loan_common.js L31–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/loan_common.js#L31-L46) `<module>`

---

<a id="l-rest-2-079"></a>

### L-REST-2-079 · Telemetry: enabled gate and tracked scope

`integration` · trigger `client` · applies to desk usage analytics · confidence high

Usage telemetry runs only when the framework telemetry is enabled, and every event is sent under the lending category with capture errors swallowed. It tracks only the Lending workspace and fixed lists of loan document types (`LENDING_DOCTYPES`) and reports (`LENDING_REPORTS`). Values outside an allowed list of view or route types are reported as other.

**Evidence** [telemetry.js L1–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/utils/telemetry.js#L1-L54) `<module>`; [telemetry.js L58–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/utils/telemetry.js#L58-L100) `<module>`

---

<a id="l-rest-2-080"></a>

### L-REST-2-080 · Telemetry: route classification

`integration` · trigger `client` · applies to desk usage analytics · confidence high

Each route is classified: a Lending workspace gives a workspace viewed event; a list of a tracked document type gives a list viewed event with its view (List when none); a form of a tracked type gives started creating when its name begins with new- and form viewed otherwise; a tracked report gives a report viewed event. All other routes produce nothing. Only type, view, report or workspace names are sent, not record names.

**Evidence** [telemetry.js L103–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/utils/telemetry.js#L103-L130) `<module>`

---

<a id="l-rest-2-081"></a>

### L-REST-2-081 · Telemetry: abandoned drafts

`integration` · trigger `client` · applies to desk usage analytics · confidence high

When the user opens a new tracked form it is remembered as a pending draft. When the route then changes away from that form, or the page is hidden, and the unsaved record is still held locally, a creation abandoned event is sent with the document type and the number of filled value fields (or nothing when metadata is unavailable).

**Evidence** [telemetry.js L133–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/utils/telemetry.js#L133-L178) `<module>`; [telemetry.js L207–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/utils/telemetry.js#L207-L220) `<module>`

---

<a id="l-rest-2-082"></a>

### L-REST-2-082 · Telemetry: landing and route changes

`integration` · trigger `client` · applies to desk usage analytics · confidence high

After the desk is ready and initial requests finish, one landing event is sent per browser session (guarded by the `lending_landing_tracked` marker in session storage) with the route type and whether the user landed in a lending screen. The current route and every later route change are then tracked.

**Evidence** [telemetry.js L180–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/utils/telemetry.js#L180-L220) `<module>`

---

<a id="l-rest-2-083"></a>

### L-REST-2-083 · Collateral kind listing and its permission

`permission` · trigger `api:lending.loan_management.page.lending_setup.lending_setup.get_collateral_kinds` · applies to Lending Setup page · confidence high

`get_collateral_kinds` may be called only by users with the System Manager or Loan Manager role; others are refused. It returns one entry for each kind in `COLLATERAL_KINDS`, built by `get_kind`.

**Evidence** [lending_setup.py L21–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/page/lending_setup/lending_setup.py#L21-L24) `get_collateral_kinds`

---

<a id="l-rest-2-084"></a>

### L-REST-2-084 · Onboarding progress of a collateral kind

`report` · trigger `called-by:get_collateral_kinds` · applies to Lending Setup page · confidence high

Every entry carries the translated label and description and the icon. When the kind names no onboarding, or the named Module Onboarding does not exist, only those are returned. Otherwise the non-optional steps of the onboarding are loaded and the entry also gets the `workspace`, `total` (number of such steps) and `done`, which counts steps that are marked complete (`is_complete`) or whose work is found done (`is_work_done`).

**Evidence** [lending_setup.py L27–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/page/lending_setup/lending_setup.py#L27-L40) `get_kind`

---

<a id="l-rest-2-085"></a>

### L-REST-2-085 · ALM Audit Report rows: which loans appear

`report` · trigger `report:ALM Audit Report` · applies to Loan · confidence high

The report lists only submitted loans of the chosen company whose status is Disbursed, Partially Disbursed or Active. For each such loan it emits an Overdue row first when the overdue total is above 0, then one row per maturity bucket of its future instalments. A loan with neither gets no row; overdue demands of loans in any other status are not shown.

**Edge cases**

- A company filter object is also built in `get_data` but is not used to select anything.

**Evidence** [alm_audit_report.py L10–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L10-L13) `execute`; [alm_audit_report.py L81–142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L81-L142) `get_data`; [alm_audit_report.py L154–211](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L154-L211) `get_future_interest_details`

**Tests cited** `TestALMAuditReport.test_alm_audit_report_execute_returns_rows_for_active_loan`, `TestALMAuditReport.test_alm_audit_report_execute_includes_overdue_rows`

---

<a id="l-rest-2-086"></a>

### L-REST-2-086 · ALM Audit Report overdue row

`calculation` · trigger `report:ALM Audit Report` · applies to Loan Demand · confidence high

Overdue amounts are the sum of `outstanding_amount` of submitted Loan Demands of the company with `demand_date` on or before `as_on_date`, outstanding above 0 and `demand_type` other than Charges, grouped by loan, type and subtype. Subtype Interest adds to interest, Principal to principal, and Penalty or Additional Interest to penalty; other subtypes are ignored. The row is labelled Overdue, its total is principal plus interest plus penalty, and it is emitted only when that total is greater than 0.

**Formula**

total = total_pending_principal + total_pending_interest + total_pending_penalty

**Evidence** [alm_audit_report.py L214–258](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L214-L258) `get_overdue_details`; [alm_audit_report.py L97–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L97-L119) `get_data`

**Tests cited** `TestALMAuditReport.test_alm_audit_report_get_overdue_details_aggregates_principal_and_interest`, `TestALMAuditReport.test_alm_audit_report_get_overdue_details_aggregates_penalty_demand`

---

<a id="l-rest-2-087"></a>

### L-REST-2-087 · ALM Audit Report future instalments

`calculation` · trigger `report:ALM Audit Report` · applies to Loan Repayment Schedule · confidence high

For the listed loans the report takes their submitted schedules with status Active and every Repayment Schedule row of them with `payment_date` after `as_on_date`, in date order. `interest_amount` and `principal_amount` are summed per loan and maturity bucket. Each bucket row shows those sums, a penalty of 0, the loan product, and a total of principal plus interest plus penalty.

**Formula**

row total = accrued_principal + accrued_interest + penalty_amount

**Evidence** [alm_audit_report.py L154–211](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L154-L211) `get_future_interest_details`; [alm_audit_report.py L121–142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L121-L142) `get_data`

**Tests cited** `TestALMAuditReport.test_alm_audit_report_get_future_interest_details_returns_bucket_map`

---

<a id="l-rest-2-088"></a>

### L-REST-2-088 · ALM maturity buckets

`calculation` · trigger `called-by:get_future_interest_details` · applies to Loan Repayment Schedule · confidence high

The bucket of an instalment is chosen by the number of days from `as_on_date` to its payment date, taking the first range of the ageing map that contains it, both ends included: 0-0 Overdue; 0-31 one day to one month; 32-60 one to two months; 61-90 over two up to three months; 91-180 over three to six months; 181-365 over six months to one year; 365-1095 one to three years; 1096-1825 three to five years; 1826-100000 over five years.

**Edge cases**

- A day count of exactly 365 falls in the 181-365 range because it is checked first.
- A count beyond the last range gives no bucket label.

**Evidence** [alm_audit_report.py L65–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L65-L78) `get_ageing_map`; [alm_audit_report.py L145–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L145-L151) `get_ageing_bucket`; [alm_audit_report.py L192–211](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/alm_audit_report/alm_audit_report.py#L192-L211) `get_future_interest_details`

**Tests cited** `TestALMAuditReport.test_alm_audit_report_gets_ageing_bucket`, `TestALMAuditReport.test_alm_audit_report_gets_ageing_bucket_for_various_ranges`

---

<a id="l-rest-2-089"></a>

### L-REST-2-089 · Current pledged quantity netting used by exposure reports

`calculation` · trigger `called-by:get_current_pledges` · applies to Loan Security Assignment, Loan Security Release, Loan Security Sale · confidence high

Pledged quantities come from submitted Loan Security Assignments with status Pledged or Repossessed. From them are subtracted the quantities of submitted releases with status Approved and the `sold_qty` of submitted Loan Security Sales, matched by applicant type, applicant and security (and loan when asked by loan). Each matched remainder is floored at 0 before being added into the result. Optional restrictions on loan, applicant, securities and company apply to all three sources.

**Evidence** [loan_security_release.py L306–361](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L306-L361) `get_current_pledges`; [loan_security_release.py L362–429](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L362-L429) `get_current_pledges`; [applicant_wise_loan_security_exposure.py L184–197](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L184-L197) `get_applicant_wise_total_loan_security_qty`

---

<a id="l-rest-2-090"></a>

### L-REST-2-090 · Latest security price for exposure reports

`calculation` · trigger `report:Applicant-Wise Loan Security Exposure` · applies to Loan Security, Loan Security Price · confidence high

For every Loan Security, including disabled ones, the exposure reports take the price row with the greatest `valid_from` of that security, without checking that it is valid now; on a tie the first row returned is used. A security with no price gets `latest_price` 0 and an empty `valid_upto`. Each detail also carries code, name, haircut, type and disabled flag.

**Edge cases**

- An expired or future dated price is still used as the latest price.

**Evidence** [applicant_wise_loan_security_exposure.py L140–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L140-L181) `get_loan_security_details`

---

<a id="l-rest-2-091"></a>

### L-REST-2-091 · Applicant exposure totals

`calculation` · trigger `report:Applicant-Wise Loan Security Exposure` · applies to Loan Security Assignment · confidence high

The current pledges of the company are read per applicant type, applicant and security and then keyed by applicant and security. The portfolio value of an applicant is the sum over their securities of quantity times latest price.

**Edge cases**

- A customer and an employee with the same name share one key, so one quantity overwrites the other while both values are added to the total.

**Formula**

applicant portfolio = sum(qty * latest_price)

**Evidence** [applicant_wise_loan_security_exposure.py L184–197](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L184-L197) `get_applicant_wise_total_loan_security_qty`; [loan_security_release.py L306–361](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L306-L361) `get_current_pledges`; [loan_security_release.py L362–429](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L362-L429) `get_current_pledges`

**Tests cited** `TestApplicantWiseLoanSecurityExposure.test_applicant_wise_loan_security_exposure_aggregates_applicant_qty`

---

<a id="l-rest-2-092"></a>

### L-REST-2-092 · Applicant-Wise Loan Security Exposure rows

`report` · trigger `report:Applicant-Wise Loan Security Exposure` · applies to Loan Security · confidence high

One row is shown per applicant and security with a non-zero pledged quantity, holding the security details, applicant type and name, total quantity, current value (quantity times latest price), price validity, the share of the applicant portfolio in percent rounded to 2 decimals (0 when the portfolio value is 0) and the company currency.

**Formula**

portfolio_percent = round(current_value * 100 / applicant portfolio, 2)

**Evidence** [applicant_wise_loan_security_exposure.py L16–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L16-L19) `execute`; [applicant_wise_loan_security_exposure.py L105–137](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L105-L137) `get_data`

**Tests cited** `TestApplicantWiseLoanSecurityExposure.test_applicant_wise_loan_security_exposure_returns_expected_row`

---

<a id="l-rest-2-093"></a>

### L-REST-2-093 · Company security exposure totals

`calculation` · trigger `report:Loan Security Exposure` · applies to Loan Security · confidence high

Starting from the per applicant pledges, quantities are summed per security, and the applicant count of a security rises by one for each applicant with a non-zero quantity of it. The total portfolio value is the sum of quantity times latest price over all of them.

**Evidence** [loan_security_exposure.py L134–150](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_exposure/loan_security_exposure.py#L134-L150) `get_company_wise_loan_security_details`; [applicant_wise_loan_security_exposure.py L184–197](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L184-L197) `get_applicant_wise_total_loan_security_qty`

**Tests cited** `TestLoanSecurityExposure.test_loan_security_exposure_aggregates_company_wise_security_details`

---

<a id="l-rest-2-094"></a>

### L-REST-2-094 · Loan Security Exposure rows

`report` · trigger `report:Loan Security Exposure` · applies to Loan Security · confidence high

One row is shown per security with a non-zero total quantity: its details, total quantity, current value (quantity times latest price, as defined for the applicant exposure report), price validity, share of the total portfolio in percent rounded to 2 decimals (0 when the total is 0), the pledging applicant count and the company currency.

**Formula**

portfolio_percent = round(current_value * 100 / total_portfolio_value, 2)

**Evidence** [loan_security_exposure.py L16–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_exposure/loan_security_exposure.py#L16-L19) `execute`; [loan_security_exposure.py L98–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_exposure/loan_security_exposure.py#L98-L131) `get_data`; [applicant_wise_loan_security_exposure.py L140–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L140-L181) `get_loan_security_details`

**Tests cited** `TestLoanSecurityExposure.test_loan_security_exposure_returns_expected_row`

---

<a id="l-rest-2-095"></a>

### L-REST-2-095 · Disbursement Analysis Report data

`report` · trigger `report:Disbursement Analysis Report` · applies to Loan Disbursement · confidence high

The report lists submitted Loan Disbursements joined to their Loan and left joined to their charge rows, filtered by company, applicant type, applicant, loan product, loan and disbursement when given. Columns are loan, disbursement, applicant and type, tranche number, the loan `rate_of_interest`, maturity date, disbursement date, disbursed amount, charge type (empty string when none) and charge amount (0 when none). Rows are ordered by loan, disbursement date, tranche number and creation.

**Edge cases**

- A disbursement with several charges appears once per charge, repeating its disbursed amount.
- No date range is applied.

**Evidence** [disbursement_analysis_report.py L10–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/disbursement_analysis_report/disbursement_analysis_report.py#L10-L13) `execute`; [disbursement_analysis_report.py L90–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/disbursement_analysis_report/disbursement_analysis_report.py#L90-L148) `get_data`

**Tests cited** `TestDisbursementAnalysisReportRows.test_disbursement_analysis_report_returns_expected_rows`, `TestDisbursementAnalysisReportRows.test_disbursement_analysis_report_filters_by_applicant_type`

---

<a id="l-rest-2-096"></a>

### L-REST-2-096 · Disbursement Analysis Report maturity date

`calculation` · trigger `report:Disbursement Analysis Report` · applies to Loan Repayment Schedule · confidence high

The maturity date of a disbursement is taken from one submitted repayment schedule of that disbursement whose status is Active or Closed; no ordering decides which one when several qualify, and it is empty when none does.

**Evidence** [disbursement_analysis_report.py L97–104](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/disbursement_analysis_report/disbursement_analysis_report.py#L97-L104) `get_data`

---

<a id="l-rest-2-097"></a>

### L-REST-2-097 · Future Cashflow Report required filters

`validation` · trigger `report:Future Cashflow Report` · applies to Loan Repayment Schedule · confidence high

The report refuses to run without a `company` and without an `as_on_date`.

**Refused when**

- No company is selected; the user is asked to select it.
- No as-on date is selected; the user is asked to select it.

**Evidence** [future_cashflow_report.py L8–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/future_cashflow_report/future_cashflow_report.py#L8-L12) `execute`; [future_cashflow_report.py L65–69](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/future_cashflow_report/future_cashflow_report.py#L65-L69) `get_data`

**Tests cited** `TestFutureCashflowReport.test_future_cashflow_report_validates_required_filters`

---

<a id="l-rest-2-098"></a>

### L-REST-2-098 · Future Cashflow Report data

`report` · trigger `report:Future Cashflow Report` · applies to Loan Repayment Schedule · confidence high

The report lists the `repayment_schedule` rows of submitted schedules with status Active of the company whose `payment_date` is on or after `as_on_date` and whose `demand_generated` flag is 0. Each row shows loan, disbursement, product, payment date, principal, interest and total payment, ordered by payment date. Loan product, loan and disbursement filters narrow the list when given.

**Edge cases**

- Instalments already turned into demands are excluded even if unpaid.

**Evidence** [future_cashflow_report.py L65–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/future_cashflow_report/future_cashflow_report.py#L65-L108) `get_data`

**Tests cited** `TestFutureCashflowReport.test_future_cashflow_report_returns_expected_loan_rows`

---

<a id="l-rest-2-099"></a>

### L-REST-2-099 · Loan Outstanding Report requires an as-on date

`validation` · trigger `report:Loan Outstanding Report` · applies to Loan · confidence high

The report is refused when no `as_on_date` filter is given. Otherwise it returns its rows together with a chart.

**Refused when**

- No as-on date is given; the user is asked to select one.

**Evidence** [loan_outstanding_report.py L12–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L12-L21) `execute`

**Tests cited** `TestLoanOutstandingReport.test_loan_outstanding_report_requires_as_on_date`

---

<a id="l-rest-2-100"></a>

### L-REST-2-100 · Loan Outstanding Report row selection

`report` · trigger `report:Loan Outstanding Report` · applies to Loan, Loan Disbursement · confidence high

There is one row per submitted disbursement of a submitted loan with `disbursement_date` on or before `as_on_date`, narrowed by company, applicant type, loan product, applicant, loan and disbursement when given. With no matching disbursement the report is empty. Loan level values shown in the row, including `status`, `days_past_due`, rate and loan amount, are the current values on the Loan, not values as of the date.

**Evidence** [loan_outstanding_report.py L153–214](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L153-L214) `get_data`

**Tests cited** `TestLoanOutstandingReport.test_loan_outstanding_report_returns_expected_row_and_chart`, `TestLoanOutstandingReport.test_loan_outstanding_report_shows_loan_closed_after_as_on_date`

---

<a id="l-rest-2-101"></a>

### L-REST-2-101 · Outstanding principal as on date

`calculation` · trigger `report:Loan Outstanding Report` · applies to Loan, Loan Disbursement · confidence high

For a Line of Credit loan the principal outstanding of a row is that disbursement amount less the principal paid on it up to the date; balance adjustments are not applied. For other loans the disbursed amount is the sum of the loan disbursements dated up to `as_on_date`. If that is at least the `loan_amount` the current loan status is used, otherwise Partially Disbursed, and the pending principal helper is applied with the as-on principal paid and adjustments but the loan current `total_payment` and `total_interest_payable`.

**Edge cases**

- For a non Line of Credit loan with several disbursements the loan level figure repeats on every disbursement row.

**Formula**

LoC: disbursed_amount - principal_paid_as_on_date

**Evidence** [loan_outstanding_report.py L228–276](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L228-L276) `get_data`; [loan_repayment.py L2907–2942](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2942) `get_pending_principal_amount`

**Tests cited** `TestLoanOutstandingReport.test_loan_outstanding_report_uses_disbursed_status_as_on_date`, `TestLoanOutstandingReport.test_loan_outstanding_report_matches_live_calculation_for_today`

---

<a id="l-rest-2-102"></a>

### L-REST-2-102 · Pending principal formula by loan status

`calculation` · trigger `called-by:get_pending_principal_amount` · applies to Loan · confidence high

The pending principal is rounded to the currency precision (2 when unset or zero). A Cancelled loan has 0. For statuses Disbursed, Closed, Active, Written Off or Settled on a loan that is not Line of Credit it is total payment plus debit adjustments less credit adjustments, principal paid and total interest payable. In every other case it is disbursed amount plus debit adjustments less credit adjustments and principal paid. When a disbursement is named on a Line of Credit loan it is that disbursement amount less its principal paid.

**Formula**

total_payment + debit_adjustment_amount - credit_adjustment_amount - total_principal_paid - total_interest_payable ; else disbursed_amount + debit - credit - principal paid

**Evidence** [loan_repayment.py L2907–2942](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2942) `get_pending_principal_amount`; [loan_outstanding_report.py L216–218](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L216-L218) `get_data`

---

<a id="l-rest-2-103"></a>

### L-REST-2-103 · Repayments counted as on date

`calculation` · trigger `report:Loan Outstanding Report` · applies to Loan Repayment · confidence high

Principal, interest and total paid are sums of submitted Loan Repayments of the listed loans with `value_date` on or before the date, whatever their repayment type, grouped by loan and disbursement. A Line of Credit row takes only repayments naming its disbursement. Any other row takes those plus the loan repayments that name no disbursement.

**Edge cases**

- A loan level repayment is added to every disbursement row of a non Line of Credit loan.

**Formula**

row totals = disbursement totals + (loan level totals unless Line of Credit)

**Evidence** [loan_outstanding_report.py L279–343](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L279-L343) `get_bulk_repayment_details`

**Tests cited** `TestLoanOutstandingReport.test_loan_outstanding_report_reflects_as_on_date_snapshot`

---

<a id="l-rest-2-104"></a>

### L-REST-2-104 · Balance adjustments as on date

`calculation` · trigger `report:Loan Outstanding Report` · applies to Loan Balance Adjustment · confidence high

Submitted Loan Balance Adjustments of the loan with `posting_date` on or before the date are summed separately for Debit Adjustment and Credit Adjustment.

**Evidence** [loan_outstanding_report.py L346–375](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L346-L375) `get_bulk_balance_adjustments`

---

<a id="l-rest-2-105"></a>

### L-REST-2-105 · Disbursed amount as on date

`calculation` · trigger `report:Loan Outstanding Report` · applies to Loan Disbursement · confidence high

The disbursed amount of a loan as on the date is the sum of `disbursed_amount` of its submitted disbursements dated on or before it.

**Evidence** [loan_outstanding_report.py L378–392](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L378-L392) `get_disbursed_amount_as_on_date`

---

<a id="l-rest-2-106"></a>

### L-REST-2-106 · Instalment counts in the outstanding report

`calculation` · trigger `report:Loan Outstanding Report` · applies to Loan Repayment Schedule · confidence high

Instalments paid, raised, overdue and tenure (`repayment_periods`) are summed per disbursement from its submitted schedules with status Active. The as-on date does not restrict them, and a disbursement without such a schedule shows them empty.

**Evidence** [loan_outstanding_report.py L395–422](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L395-L422) `get_bulk_emi_details`; [loan_outstanding_report.py L228–276](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L228-L276) `get_data`

---

<a id="l-rest-2-107"></a>

### L-REST-2-107 · Overdue principal and interest as on date

`calculation` · trigger `report:Loan Outstanding Report` · applies to Loan Demand, Loan Repayment · confidence high

Submitted demands of the listed disbursements dated on or before the date are taken. If a demand has any repayment detail row, the paid part is the sum of `paid_amount` of details under submitted repayments with `value_date` up to the date, which may be 0. A demand with no detail row at all uses its own `paid_amount`. Demand amount less paid is added to principal overdue or interest overdue by `demand_subtype`, per loan and disbursement; other subtypes are not shown.

**Edge cases**

- Demands without a disbursement are not counted.
- A negative difference is not floored at 0.

**Formula**

overdue = demand_amount - paid

**Evidence** [loan_outstanding_report.py L425–498](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L425-L498) `get_overdues_for_loans`

**Tests cited** `TestLoanOutstandingReport.test_loan_outstanding_report_overdue_ignores_later_repayment`, `TestLoanOutstandingReport.test_loan_outstanding_report_ignores_demand_paid_at_creation`

---

<a id="l-rest-2-108"></a>

### L-REST-2-108 · Loan Outstanding Report chart

`report` · trigger `report:Loan Outstanding Report` · applies to Loan · confidence high

A donut chart shows three totals over all rows: principal outstanding, principal overdue and interest overdue.

**Edge cases**

- Because it adds row values, a loan level principal repeated on several disbursement rows is counted more than once.

**Evidence** [loan_outstanding_report.py L24–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_outstanding_report/loan_outstanding_report.py#L24-L42) `get_chart_data`

**Tests cited** `TestLoanOutstandingReport.test_loan_outstanding_report_calculates_chart_totals`

---

<a id="l-rest-2-109"></a>

### L-REST-2-109 · Loan Repayment and Closure data

`report` · trigger `report:Loan Repayment and Closure` · applies to Loan Repayment · confidence high

The report lists submitted Loan Repayments of the company, narrowed by applicant, loan and loan product when given. Each row shows posting and value date, repayment, loan, applicant, payment type, `payable_amount` under the Overdue Amount heading, principal, interest and penalty paid, `amount_paid` and the company currency. It reads without a permission filter and sets no ordering of its own.

**Edge cases**

- The from date, to date and applicant type filters shown on screen are not applied by this function.

**Evidence** [loan_repayment_and_closure.py L9–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_repayment_and_closure/loan_repayment_and_closure.py#L9-L12) `execute`; [loan_repayment_and_closure.py L80–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_repayment_and_closure/loan_repayment_and_closure.py#L80-L135) `get_data`

**Tests cited** `TestLoanRepaymentAndClosure.test_loan_repayment_and_closure_returns_expected_row`

---

<a id="l-rest-2-110"></a>

### L-REST-2-110 · Loan Security Ledger filter requirement and columns

`validation` · trigger `report:Loan Security Ledger` · applies to Loan Security · confidence high

The ledger is refused unless a `loan` or an `applicant` is chosen. Columns are date, transaction type, security, security type, loan and quantity; a balance quantity column is added only when a `loan_security` is chosen.

**Refused when**

- Neither a loan nor an applicant is selected; the user is asked to select at least one.

**Evidence** [loan_security_ledger.py L13–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_ledger/loan_security_ledger.py#L13-L17) `execute`; [loan_security_ledger.py L20–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_ledger/loan_security_ledger.py#L20-L67) `get_columns`; [loan_security_ledger.py L70–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_ledger/loan_security_ledger.py#L70-L76) `get_data`

**Tests cited** `TestLoanSecurityLedger.test_loan_security_ledger_requires_loan_or_applicant_filter`

---

<a id="l-rest-2-111"></a>

### L-REST-2-111 · Loan Security Ledger sources

`report` · trigger `report:Loan Security Ledger` · applies to Loan Security Release, Loan Security Assignment, Loan Security Sale · confidence high

Three movements are combined. Releases that are submitted and Approved contribute quantity summed per release and security, dated by `unpledge_time`. Assignments that are submitted and Pledged or Repossessed contribute per assignment and security, dated by `pledge_time`. Submitted sales contribute `sold_qty` above 0 per sale and security. The loan, applicant and security filters apply to all three.

**Evidence** [loan_security_ledger.py L80–136](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_ledger/loan_security_ledger.py#L80-L136) `get_data`

**Tests cited** `TestLoanSecurityLedger.test_loan_security_ledger_returns_expected_assignment_row`

---

<a id="l-rest-2-112"></a>

### L-REST-2-112 · Loan Security Ledger ordering and running balance

`calculation` · trigger `report:Loan Security Ledger` · applies to Loan Security Sale · confidence high

A sale is dated with its posting date combined with the time of day at which it was created. All movements are sorted by that date. When one security is filtered a running balance starting at 0 adds assignment quantities and subtracts release and sale quantities.

**Formula**

balance_qty = previous + qty for an assignment, previous - qty otherwise

**Evidence** [loan_security_ledger.py L137–153](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_ledger/loan_security_ledger.py#L137-L153) `get_data`

**Tests cited** `TestLoanSecurityLedger.test_sale_is_dated_by_its_posting_date`, `TestLoanSecurityLedger.test_ledger_with_a_sale_sorts_and_balances`

---

<a id="l-rest-2-113"></a>

### L-REST-2-113 · Loan Security Status data

`report` · trigger `report:Loan Security Status` · applies to Loan Security Assignment · confidence high

There is one row per pledged security line of each submitted Loan Security Assignment of the company, optionally narrowed by applicant and by status (`pledge_status`). It shows assignment, loan, applicant, status, pledge time, security, quantity, the price and value stored on the pledge line and the company currency; values are not revalued at current prices.

**Edge cases**

- The applicant type filter is not applied by the query.

**Evidence** [loan_security_status.py L9–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_status/loan_security_status.py#L9-L12) `execute`; [loan_security_status.py L63–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_security_status/loan_security_status.py#L63-L113) `get_data`

**Tests cited** `TestLoanSecurityStatus.test_loan_security_status_returns_expected_row`, `TestLoanSecurityStatus.test_loan_security_status_filters_by_applicant_and_status`

---

<a id="l-rest-2-114"></a>

### L-REST-2-114 · Statement of Account date validation and columns

`validation` · trigger `report:Loan Statement of Account` · applies to Loan · confidence high

The statement is refused when `from_date` is later than `to_date`. Columns are date, transaction type, loan, debit, credit and running balance in the company currency, and remarks; the linked transaction column is shown only when the view is not Grouped.

**Refused when**

- The from date is after the to date.

**Evidence** [loan_statement_of_account.py L9–13](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L9-L13) `execute`; [loan_statement_of_account.py L16–18](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L16-L18) `validate_filters`; [loan_statement_of_account.py L21–91](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L21-L91) `get_columns`

**Tests cited** `TestLoanStatementOfAccount.test_loan_statement_of_account_validates_date_filters`

---

<a id="l-rest-2-115"></a>

### L-REST-2-115 · Statement of Account common filters

`report` · trigger `called-by:statement of account queries` · applies to Loan Disbursement, Loan Repayment · confidence high

Disbursements and repayments are restricted to submitted records of the company, with applicant, applicant type and loan product when given; a chosen loan restricts `against_loan`. Disbursements are dated by `disbursement_date` and repayments by `posting_date`.

**Evidence** [loan_statement_of_account.py L204–216](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L204-L216) `get_filter_conditions`; [loan_statement_of_account.py L219–226](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L219-L226) `get_disbursement_conditions`; [loan_statement_of_account.py L260–267](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L260-L267) `get_repayment_conditions`

---

<a id="l-rest-2-116"></a>

### L-REST-2-116 · Statement of Account disbursement lines

`report` · trigger `report:Loan Statement of Account` · applies to Loan Disbursement · confidence high

Each disbursement dated from `from_date` to `to_date`, both included, is a debit of its `disbursed_amount` labelled Disbursement and sorts first within a day.

**Evidence** [loan_statement_of_account.py L229–257](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L229-L257) `get_disbursement_entries`; [loan_statement_of_account.py L94–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L94-L101) `get_data`

---

<a id="l-rest-2-117"></a>

### L-REST-2-117 · Statement of Account repayment lines

`report` · trigger `report:Loan Statement of Account` · applies to Loan Repayment · confidence high

Each repayment posted within the period is a credit of its `amount_paid`, labelled by its `repayment_type` (Repayment when empty) and sorted after disbursements and demands of the same day. The remarks give the type followed by any non-zero principal, interest, penalty and charges paid, each rounded to 2 decimals.

**Evidence** [loan_statement_of_account.py L270–317](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L270-L317) `get_repayment_entries`

---

<a id="l-rest-2-118"></a>

### L-REST-2-118 · Statement of Account demand lines

`report` · trigger `report:Loan Statement of Account` · applies to Loan Demand · confidence high

Submitted demands of the company dated in the period whose subtype is not Principal are debits of `demand_amount`, labelled with the demand type and, when present, the subtype. They are narrowed by applicant, applicant type, loan and loan product, and sort between disbursements and repayments of a day. Principal demands are left out because the disbursement already debits principal.

**Evidence** [loan_statement_of_account.py L320–339](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L320-L339) `get_demand_conditions`; [loan_statement_of_account.py L342–376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L342-L376) `get_demand_entries`

---

<a id="l-rest-2-119"></a>

### L-REST-2-119 · Statement of Account opening, total and closing

`calculation` · trigger `report:Loan Statement of Account` · applies to Loan · confidence high

The opening debit is disbursements plus non-principal demands dated before `from_date`, and the opening credit is repayments posted before it. The two are netted onto one side. Total sums the debits and credits of the period lines. Closing is the netted opening plus the period lines, without netting again.

**Formula**

net = opening debit - opening credit; a negative net goes to credit, otherwise debit

**Evidence** [loan_statement_of_account.py L151–159](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L151-L159) `get_opening_balance`; [loan_statement_of_account.py L162–164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L162-L164) `get_sum`; [loan_statement_of_account.py L122–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L122-L148) `get_totals`; [loan_statement_of_account.py L114–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L114-L119) `get_totals_dict`; [loan_statement_of_account.py L320–339](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L320-L339) `get_demand_conditions`

**Tests cited** `TestLoanStatementOfAccount.test_loan_statement_of_account_carries_opening_balance`

---

<a id="l-rest-2-120"></a>

### L-REST-2-120 · Statement of Account update of a total bucket

`calculation` · trigger `called-by:get_totals` · applies to Loan · confidence high

Adding an entry to a totals bucket adds its debit and credit, and when net values are requested the bucket is then replaced by the absolute difference on the larger side with 0 on the other. Net values are requested only for the opening entry.

**Evidence** [loan_statement_of_account.py L123–136](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L123-L136) `get_totals.update_value_in_dict`; [loan_statement_of_account.py L122–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/loan_statement_of_account/loan_statement_of_account.py#L122-L148) `get_totals`

---
