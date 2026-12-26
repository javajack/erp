---
title: "H-CLAIMS-LIFECYCLE: rules 601 to 653"
description: "Rule catalogue for Expense claims, advances, full and final settlement and employee lifecycle, part 6 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 6 for [Expense claims, advances, full and final settlement and employee lifecycle](/kb/hr/h-claims-lifecycle/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-claims-lifecycle-601"></a>

### H-CLAIMS-LIFECYCLE-601 · Resolve naming precedence

`naming` · trigger `before_naming` · applies to all package documents · confidence high

For these document types run the pre-naming event and clear a supplied name outside import. A generated amendment name returns immediately. Otherwise if unnamed apply enabled cached document naming rules for the type by descending priority, stopping on a name. If still unnamed try controller naming, then configured metadata naming and finally a generated hash. Validate the resulting ordinary identifier.

**Conditions**

- Otherwise if unnamed apply enabled cached document naming rules for the type by descending priority, stopping on a name.
- If still unnamed try controller naming, then configured metadata naming and finally a generated hash.

**Steps**

1. For these document types run the pre-naming event and clear a supplied name outside import.
2. A generated amendment name returns immediately.
3. Otherwise if unnamed apply enabled cached document naming rules for the type by descending priority, stopping on a name.
4. If still unnamed try controller naming, then configured metadata naming and finally a generated hash.
5. Validate the resulting ordinary identifier.

**Edge cases**

- Otherwise if unnamed apply enabled cached document naming rules for the type by descending priority, stopping on a name.

**Evidence** [employee_boarding_controller.py L20–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L20-L24) `EmployeeBoardingController.validate`; [employee_master.py L25–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L25-L26) `EmployeeMaster.autoname`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [naming.py L237–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L237-L258) `set_naming_from_document_naming_rule`

---

<a id="h-claims-lifecycle-602"></a>

### H-CLAIMS-LIFECYCLE-602 · Name a replacement amendment

`naming` · trigger `before_naming` · applies to Asset Request, Bank Details Change Request, Employee Advance, Employee Onboarding, Employee Promotion, Employee Separation, Employee Transfer, Exit Interview, Expense Claim, Full and Final Statement, Travel Request, Vehicle Log · confidence high

When `amended_from` is populated prefer the cached action for this document type, otherwise use the global amendment action. Default Naming continues ordinary name resolution. Otherwise append a hyphen and one to the previous name on the first amendment. If the previous document itself has an amendment link, replace its final hyphen-delimited part with the integer value of that part plus one.

**Conditions**

- When `amended_from` is populated prefer the cached action for this document type, otherwise use the global amendment action.
- Otherwise append a hyphen and one to the previous name on the first amendment.
- If the previous document itself has an amendment link, replace its final hyphen-delimited part with the integer value of that part plus one.

**Steps**

1. When `amended_from` is populated prefer the cached action for this document type, otherwise use the global amendment action.
2. Default Naming continues ordinary name resolution.
3. Otherwise append a hyphen and one to the previous name on the first amendment.
4. If the previous document itself has an amendment link, replace its final hyphen-delimited part with the integer value of that part plus one.

**Settings**

- Document Naming Settings `default_amend_naming` defaults to Amend Counter. Amended Document Naming Settings overrides by document type.

**Edge cases**

- When `amended_from` is populated prefer the cached action for this document type, otherwise use the global amendment action.
- Otherwise append a hyphen and one to the previous name on the first amendment.

**Evidence** [employee_boarding_controller.py L20–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L20-L24) `EmployeeBoardingController.validate`; [naming.py L178–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L181) `set_new_name`; [naming.py L564–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L581) `_set_amended_name`; [document_naming_settings.json L121–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L121-L128) `<module>`; [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L5-L5) `<module>`; [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L5-L5) `<module>`; [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L4-L4) `<module>`; [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L3-L3) `<module>`; [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L3-L3) `<module>`; [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L3-L3) `<module>`; [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L3-L3) `<module>`; [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L5-L5) `<module>`; [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L4-L4) `<module>`; [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L3-L3) `<module>`; [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L4-L4) `<module>`; [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L4-L4) `<module>`

---

<a id="h-claims-lifecycle-603"></a>

### H-CLAIMS-LIFECYCLE-603 · Select a series prefix

`naming` · trigger `autoname` · applies to Employee, Employee Advance, Expense Claim, Exit Interview, Vehicle Log · confidence high

For records using a selected series, retain a populated naming series. Otherwise take the first nonempty option in metadata order, splitting options at line boundaries. Append a dot and five counter positions before generating the identifier.

**Conditions**

- Otherwise take the first nonempty option in metadata order, splitting options at line boundaries.
- Append a dot and five counter positions before generating the identifier.

**Steps**

1. For records using a selected series, retain a populated naming series.
2. Otherwise take the first nonempty option in metadata order, splitting options at line boundaries.
3. Append a dot and five counter positions before generating the identifier.

**Refused when**

- When neither an explicit series nor a usable default exists require a naming series.

**Edge cases**

- Otherwise take the first nonempty option in metadata order, splitting options at line boundaries.

**Evidence** [employee_master.py L30–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L30-L31) `EmployeeMaster.autoname`; [naming.py L227–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L227-L228) `set_name_from_naming_options`; [naming.py L261–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L261-L269) `set_name_by_naming_series`; [naming.py L493–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L493-L501) `get_default_naming_series`; [meta.py L399–406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L399-L406) `Meta.get_naming_series_options`; [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L4-L4) `<module>`; [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L5-L5) `<module>`; [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L4-L4) `<module>`; [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L4-L4) `<module>`

---

<a id="h-claims-lifecycle-604"></a>

### H-CLAIMS-LIFECYCLE-604 · Check the series structure

`naming` · trigger `autoname` · applies to Employee, Asset Request, Bank Details Change Request, Employee Advance, Employee Onboarding, Employee Onboarding Template, Employee Promotion, Employee Separation, Employee Separation Template, Employee Transfer, Exit Interview, Expense Claim, Full and Final Statement, Travel Request, Vehicle Log · confidence high

For a fixed or selected pattern without a counter add five counter positions after a dot. Validate the pattern before splitting. Permit Unicode word characters, spaces, hyphen, slash, dot, hash and braces. Require at least one dot and a dot immediately before a counter marker.

**Conditions**

- For a fixed or selected pattern without a counter add five counter positions after a dot.
- Validate the pattern before splitting.
- Require at least one dot and a dot immediately before a counter marker.

**Steps**

1. For a fixed or selected pattern without a counter add five counter positions after a dot.
2. Validate the pattern before splitting.
3. Permit Unicode word characters, spaces, hyphen, slash, dot, hash and braces.
4. Require at least one dot and a dot immediately before a counter marker.

**Refused when**

- For a pattern with no dot report the missing separator.
- Reject characters outside the supported set as invalid in a series.
- For counter markers without a preceding dot require that separator.

**Evidence** [employee_master.py L30–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L30-L31) `EmployeeMaster.autoname`; [naming.py L24–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L24-L24) `<module>`; [naming.py L51–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L51-L56) `NamingSeries.__init__`; [naming.py L58–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L58-L79) `NamingSeries.validate`; [naming.py L81–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L81-L86) `NamingSeries.generate_next_name`; [naming.py L233–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L233-L234) `set_name_from_naming_options`; [naming.py L293–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L293-L294) `make_autoname`; [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L5-L5) `<module>`; [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L5-L5) `<module>`; [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L4-L4) `<module>`; [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L3-L3) `<module>`; [employee_onboarding_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.py#L8-L8) `<module>`; [employee_onboarding_template.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L4-L4) `<module>`; [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L3-L3) `<module>`; [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L3-L3) `<module>`; [employee_separation_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.py#L8-L8) `<module>`; [employee_separation_template.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L4-L4) `<module>`; [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L3-L3) `<module>`; [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L5-L5) `<module>`; [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L4-L4) `<module>`; [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L3-L3) `<module>`; [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L4-L4) `<module>`; [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L4-L4) `<module>`

---

<a id="h-claims-lifecycle-605"></a>

### H-CLAIMS-LIFECYCLE-605 · Expand dated series and increment the counter

`naming` · trigger `autoname` · applies to Employee, Asset Request, Bank Details Change Request, Employee Advance, Employee Onboarding, Employee Onboarding Template, Employee Promotion, Employee Separation, Employee Separation Template, Employee Transfer, Exit Interview, Expense Claim, Full and Final Statement, Travel Request, Vehicle Log · confidence high

Read dot-separated parts, ignoring empty parts and preserving literal separators inside parts. In the package patterns YY and YYYY mean two- and four-digit current year and MM means two-digit current month at naming time, subject to registered parser overrides. At the first counter part use the accumulated prefix as the series key and zero-pad to at least the part length. Ignore further counter parts. Initialize a new key at one and increment existing counters before formatting.

**Conditions**

- Initialize a new key at one and increment existing counters before formatting.

**Steps**

1. Read dot-separated parts, ignoring empty parts and preserving literal separators inside parts.
2. In the package patterns YY and YYYY mean two- and four-digit current year and MM means two-digit current month at naming time, subject to registered parser overrides.
3. At the first counter part use the accumulated prefix as the series key and zero-pad to at least the part length.
4. Ignore further counter parts.
5. Initialize a new key at one and increment existing counters before formatting.

**Edge cases**

- Read dot-separated parts, ignoring empty parts and preserving literal separators inside parts.
- At the first counter part use the accumulated prefix as the series key and zero-pad to at least the part length.

**Porting notes**

- SQLite uses an atomic insert with conflict update. The other path reads the counter for update then inserts or increments.

**Evidence** [employee_master.py L30–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L30-L31) `EmployeeMaster.autoname`; [naming.py L81–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L81-L86) `NamingSeries.generate_next_name`; [naming.py L327–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L327-L390) `parse_naming_series`; [naming.py L393–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L393-L395) `has_custom_parser`; [naming.py L411–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L411-L435) `getseries`; [asset_request.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L13-L13) `<module>`; [asset_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.json#L5-L5) `<module>`; [bank_details_change_request.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L12-L12) `<module>`; [bank_details_change_request.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.json#L5-L5) `<module>`; [employee_advance.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L22-L22) `<module>`; [employee_advance.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.json#L4-L4) `<module>`; [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L3-L3) `<module>`; [employee_onboarding_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.py#L8-L8) `<module>`; [employee_onboarding_template.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L4-L4) `<module>`; [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L3-L3) `<module>`; [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L3-L3) `<module>`; [employee_separation_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.py#L8-L8) `<module>`; [employee_separation_template.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L4-L4) `<module>`; [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L3-L3) `<module>`; [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L5-L5) `<module>`; [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L4-L4) `<module>`; [full_and_final_statement.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L15-L15) `<module>`; [full_and_final_statement.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.json#L3-L3) `<module>`; [travel_request.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.py#L10-L10) `<module>`; [travel_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/travel_request/travel_request.json#L4-L4) `<module>`; [vehicle_log.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.py#L11-L11) `<module>`; [vehicle_log.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_log/vehicle_log.json#L4-L4) `<module>`

---

<a id="h-claims-lifecycle-606"></a>

### H-CLAIMS-LIFECYCLE-606 · Use a field as the name

`naming` · trigger `autoname` · applies to Employee Skill Map, Expense Claim Type, Vehicle Service Item · confidence high

For field-based naming read the configured source property, convert to text and trim surrounding whitespace. Use this result directly for the employee skill map, expense classification or service item identified by its configured field.

**Refused when**

- If no usable name remains require the field by its label.

**Evidence** [naming.py L192–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L192-L199) `set_new_name`; [naming.py L218–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L218-L225) `set_name_from_naming_options`; [naming.py L584–590](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L584-L590) `_field_autoname`; [employee_skill_map.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.py#L9-L9) `<module>`; [employee_skill_map.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L3-L3) `<module>`; [expense_claim_type.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.py#L10-L10) `<module>`; [expense_claim_type.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim_type/expense_claim_type.json#L5-L5) `<module>`; [vehicle_service_item.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.py#L8-L8) `<module>`; [vehicle_service_item.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/vehicle_service_item/vehicle_service_item.json#L5-L5) `<module>`

---

<a id="h-claims-lifecycle-607"></a>

### H-CLAIMS-LIFECYCLE-607 · Generate the fallback identifier

`naming` · trigger `autoname` · applies to Expense Taxes and Charges, all package documents without another identifier · confidence high

If earlier naming choices leave a document unnamed use the final character of the request trace identifier when available, then the final three lower-case base32hex digits of decisecond time modulo 32 raised to the fourth power encoded from five big-endian bytes. Append the first seven lower-case base32hex characters from seven random bytes and truncate the combined value to ten characters.

**Conditions**

- If earlier naming choices leave a document unnamed use the final character of the request trace identifier when available, then the final three lower-case base32hex digits of decisecond time modulo 32 raised to the fourth power encoded from five big-endian bytes.

**Evidence** [naming.py L195–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L195-L199) `set_new_name`; [naming.py L290–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L290-L294) `make_autoname`; [naming.py L297–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L297-L308) `_get_timestamp_prefix`; [naming.py L311–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L311-L324) `_generate_random_string`; [expense_taxes_and_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.py#L9-L9) `<module>`; [expense_taxes_and_charges.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_taxes_and_charges/expense_taxes_and_charges.json#L3-L3) `<module>`

---

<a id="h-claims-lifecycle-608"></a>

### H-CLAIMS-LIFECYCLE-608 · Validate ordinary string names

`validation` · trigger `autoname` · applies to all package documents · confidence high

For ordinary string identifiers reject empty input, integers and the temporary prefix formed from New, a space and the document type. Then trim whitespace and reject a name equal to the nonsingle type itself or containing either angle bracket. Return the trimmed name otherwise.

**Conditions**

- The ordinary naming path has reached final identifier validation.

**Steps**

1. For ordinary string identifiers reject empty input, integers and the temporary prefix formed from New, a space and the document type.
2. Then trim whitespace and reject a name equal to the nonsingle type itself or containing either angle bracket.
3. Return the trimmed name otherwise.

**Refused when**

- For absent input require an identifier.
- For integer input require a string identifier.
- For a temporary name report a naming failure and advise contacting the administrator.
- For a name identical to the type require a different name.
- For an angle bracket reject the offending character.

**Edge cases**

- For ordinary string identifiers reject empty input, integers and the temporary prefix formed from New, a space and the document type.
- Return the trimmed name otherwise.

**Evidence** [employee_master.py L25–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L25-L26) `EmployeeMaster.autoname`; [naming.py L195–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L195-L199) `set_new_name`; [naming.py L504–531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L504-L531) `validate_name`; [employee_master.py L30–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L30-L38) `EmployeeMaster.autoname`

---

<a id="h-claims-lifecycle-609"></a>

### H-CLAIMS-LIFECYCLE-609 · Validate allocated references

`validation` · trigger `validate` · applies to Payment Entry · confidence high

After refreshing reference details and exchange rates require positive numeric paid and received amounts and source and target rates in that order. If no type list is returned, skip the reference checks. Otherwise skip unallocated rows and check each allocated type against the party list even without a reference name. For a supplied name require an existing submitted document. For nonjournals require the field derived from the normalized party type to match the payment party, while journals follow the separate unmatched-entry check.

**Conditions**

- After refreshing reference details and exchange rates require positive numeric paid and received amounts and source and target rates in that order.
- If no type list is returned, skip the reference checks.
- Otherwise skip unallocated rows and check each allocated type against the party list even without a reference name.
- For nonjournals require the field derived from the normalized party type to match the payment party, while journals follow the separate unmatched-entry check.

**Steps**

1. After refreshing reference details and exchange rates require positive numeric paid and received amounts and source and target rates in that order.
2. If no type list is returned, skip the reference checks.
3. Otherwise skip unallocated rows and check each allocated type against the party list even without a reference name.
4. For a supplied name require an existing submitted document.
5. For nonjournals require the field derived from the normalized party type to match the payment party, while journals follow the separate unmatched-entry check.

**Refused when**

- When a required amount or rate coerces to zero identify the mandatory field.
- For a negative amount or rate require a positive value.
- For an incompatible reference type list valid alternatives.
- Report a named reference that does not exist.
- If the party differs identify the voucher and intended party.
- If a named reference is not submitted require submission first.

**Edge cases**

- If no type list is returned, skip the reference checks.
- Otherwise skip unallocated rows and check each allocated type against the party list even without a reference name.

**Evidence** [employee_payment_entry.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L22-L30) `EmployeePaymentEntry.get_valid_reference_doctypes`; [payment_entry.py L178–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L178-L190) `PaymentEntry.validate`; [payment_entry.py L783–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L783-L789) `PaymentEntry.validate_mandatory`; [payment_entry.py L791–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L821) `PaymentEntry.validate_reference_documents`; [payment_entry.py L853–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L853-L856) `PaymentEntry.validate_reference_documents`

**Tests cited** `TestEmployeeAdvance.test_payment_entry_against_advance`, `TestExpenseClaim.test_expense_claim_status_as_payment_from_payment_entry`

---

<a id="h-claims-lifecycle-610"></a>

### H-CLAIMS-LIFECYCLE-610 · Compare the claim payable with the party account

`validation` · trigger `validate` · applies to Payment Entry · confidence high

For an allocated, named Expense Claim on an employee payment compare the claim payable account with the party account. Skip mismatch enforcement when advances are booked in a separate party account. The same invoice check uses the discounting account or debit account for customers and the credit account for suppliers.

**Conditions**

- Skip mismatch enforcement when advances are booked in a separate party account.

**Steps**

1. For an allocated, named Expense Claim on an employee payment compare the claim payable account with the party account.
2. Skip mismatch enforcement when advances are booked in a separate party account.
3. The same invoice check uses the discounting account or debit account for customers and the credit account for suppliers.

**Settings**

- Payment Entry `book_advance_payments_in_separate_party_account` bypasses this mismatch check.

**Refused when**

- When different without the exception report both accounts and the invoice reference.

**Edge cases**

- Skip mismatch enforcement when advances are booked in a separate party account.

**Evidence** [employee_payment_entry.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L22-L30) `EmployeePaymentEntry.get_valid_reference_doctypes`; [hooks.py L290–290](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L290-L290) `<module>`; [payment_entry.py L797–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L797-L800) `PaymentEntry.validate_reference_documents`; [payment_entry.py L807–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L807-L808) `PaymentEntry.validate_reference_documents`; [payment_entry.py L823–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L823-L845) `PaymentEntry.validate_reference_documents`

**Tests cited** `TestExpenseClaim.test_expense_claim_status_as_payment_from_payment_entry`

---

<a id="h-claims-lifecycle-611"></a>

### H-CLAIMS-LIFECYCLE-611 · Require an unmatched journal side

`validation` · trigger `validate` · applies to Payment Entry · confidence high

When a named journal is checked, inspect all allocated Journal Entry references. Find submitted journal lines for the given parent, party and party account with reference type null, blank, Sales Order or Purchase Order. Receive requires any positive numeric debit, while all other directions require any positive numeric credit. No sum or account-currency comparison is made here.

**Conditions**

- When a named journal is checked, inspect all allocated Journal Entry references.
- Receive requires any positive numeric debit, while all other directions require any positive numeric credit.

**Steps**

1. When a named journal is checked, inspect all allocated Journal Entry references.
2. Find submitted journal lines for the given parent, party and party account with reference type null, blank, Sales Order or Purchase Order.
3. Receive requires any positive numeric debit, while all other directions require any positive numeric credit.
4. No sum or account-currency comparison is made here.

**Refused when**

- If no rows qualify report the row, journal and missing or previously matched account.
- If none has a positive amount on the required side report the journal and missing side.

**Edge cases**

- No sum or account-currency comparison is made here.

**Evidence** [employee_payment_entry.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L22-L30) `EmployeePaymentEntry.get_valid_reference_doctypes`; [payment_entry.py L813–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L813-L813) `PaymentEntry.validate_reference_documents`; [payment_entry.py L820–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L820-L821) `PaymentEntry.validate_reference_documents`; [payment_entry.py L897–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L897-L926) `PaymentEntry.validate_journal_entry`

---

<a id="h-claims-lifecycle-612"></a>

### H-CLAIMS-LIFECYCLE-612 · Price a journal reference

`calculation` · trigger `called-by:get_payment_reference_details` · applies to Payment Entry · confidence high

For a submitted journal return the sum of linked payment ledger account-currency amounts by party type and party with voucher number equal to the journal for total and against number equal to it for outstanding. Neither sum filters by voucher type, and absent sums become zero. Use rate one for single currency. For multiple currencies require journal read access and select all journal lines for this parent, party type, party and account currency with unset reference type or a registered advance type. The HRMS dispatcher supplies no party account filter. Other journal states use a posting-date currency quote with zero amounts.

**Conditions**

- The reference is a readable Journal Entry.
- Only submitted journals use payment ledger balances. Only multi-currency submitted journals use the ratio of journal sums.

**Steps**

1. For a submitted journal return the sum of linked payment ledger account-currency amounts by party type and party with voucher number equal to the journal for total and against number equal to it for outstanding.
2. Neither sum filters by voucher type, and absent sums become zero.
3. Use rate one for single currency.
4. For multiple currencies require journal read access and select all journal lines for this parent, party type, party and account currency with unset reference type or a registered advance type.
5. The HRMS dispatcher supplies no party account filter.
6. Other journal states use a posting-date currency quote with zero amounts.

**Refused when**

- Deny an unreadable journal when deriving its rate.

**Edge cases**

- Neither sum filters by voucher type, and absent sums become zero.
- The HRMS dispatcher supplies no party account filter.
- Other journal states use a posting-date currency quote with zero amounts.

**Formula**

Rate = sum of base debits less credits divided by sum of account-currency debits less credits, or one if the denominator is zero.

**Evidence** [employee_payment_entry.py L248–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L248-L262) `get_payment_reference_details`; [payment_entry.py L3018–3040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3018-L3040) `get_journal_entry_exchange_rate`; [payment_entry.py L3043–3072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3043-L3072) `get_outstanding_on_journal_entry`; [payment_entry.py L3093–3100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3093-L3100) `get_reference_details`; [payment_entry.py L3153–3167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3153-L3167) `get_reference_details`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`

---

<a id="h-claims-lifecycle-613"></a>

### H-CLAIMS-LIFECYCLE-613 · Price other standard references

`defaulting` · trigger `called-by:get_payment_reference_details` · applies to Payment Entry · confidence medium

Require read access and use the document company currency or company default. Dunning returns its amount as both total and outstanding at rate one. A Payment Entry returns zero amounts, the referenced party type’s account type, payment type and source rate for Receive or target otherwise, defaulting to one. For remaining nonjournal references in company currency use the first truthy base rounded, rounded, base grand or grand total at unit rate. In other currencies use rounded or grand total with conversion rate or a posting-date party-to-company quote. Sales and purchase invoices return stored outstanding and debit or credit account respectively, while others subtract numeric advances from total and sales or purchase orders also resolve the customer or supplier account.

**Conditions**

- A Payment Entry returns zero amounts, the referenced party type’s account type, payment type and source rate for Receive or target otherwise, defaulting to one.
- Sales and purchase invoices return stored outstanding and debit or credit account respectively, while others subtract numeric advances from total and sales or purchase orders also resolve the customer or supplier account.

**Steps**

1. Require read access and use the document company currency or company default.
2. Dunning returns its amount as both total and outstanding at rate one.
3. A Payment Entry returns zero amounts, the referenced party type’s account type, payment type and source rate for Receive or target otherwise, defaulting to one.
4. For remaining nonjournal references in company currency use the first truthy base rounded, rounded, base grand or grand total at unit rate.
5. In other currencies use rounded or grand total with conversion rate or a posting-date party-to-company quote.
6. Sales and purchase invoices return stored outstanding and debit or credit account respectively, while others subtract numeric advances from total and sales or purchase orders also resolve the customer or supplier account.

**Refused when**

- Without read permission on the document refuse reference details.

**Edge cases**

- A Payment Entry returns zero amounts, the referenced party type’s account type, payment type and source rate for Receive or target otherwise, defaulting to one.

**Open questions**

- What account will the separate party accounting service select for sales and purchase orders under site-specific defaults?

**Evidence** [employee_payment_entry.py L248–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L248-L262) `get_payment_reference_details`; [payment_entry.py L3076–3091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3091) `get_reference_details`; [payment_entry.py L3102–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3102-L3170) `get_reference_details`

---

<a id="h-claims-lifecycle-614"></a>

### H-CLAIMS-LIFECYCLE-614 · Time the billing status calculation

`calculation` · trigger `validate` · applies to Timesheet · confidence high

Validation calls the status override before recalculating totals and billed percentage. Cancellation calls it before checking time log edits. Removing a sales invoice clears that invoice from all matching logs and recalculates totals and percentage before setting status. Sum billable hours and amounts only on billable rows, counting the invoiced subset as billed. Use amounts when both totals are positive, otherwise hours when both hour totals are positive, otherwise zero. This percentage is unrounded until status comparison.

**Conditions**

- Validation calls the status override before recalculating totals and billed percentage.
- Cancellation calls it before checking time log edits.
- Removing a sales invoice clears that invoice from all matching logs and recalculates totals and percentage before setting status.
- Sum billable hours and amounts only on billable rows, counting the invoiced subset as billed.
- Use amounts when both totals are positive, otherwise hours when both hour totals are positive, otherwise zero.
- This percentage is unrounded until status comparison.

**Steps**

1. Validation calls the status override before recalculating totals and billed percentage.
2. Cancellation calls it before checking time log edits.
3. Removing a sales invoice clears that invoice from all matching logs and recalculates totals and percentage before setting status.
4. Sum billable hours and amounts only on billable rows, counting the invoiced subset as billed.
5. Use amounts when both totals are positive, otherwise hours when both hour totals are positive, otherwise zero.
6. This percentage is unrounded until status comparison.

**Edge cases**

- Use amounts when both totals are positive, otherwise hours when both hour totals are positive, otherwise zero.

**Formula**

Percentage billed = 100 × billed / billable using the selected pair of totals.

**Evidence** [employee_timesheet.py L9–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_timesheet.py#L9-L23) `EmployeeTimesheet.set_status`; [timesheet.py L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L71-L84) `Timesheet.validate`; [timesheet.py L150–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L150-L171) `Timesheet.calculate_total_amounts`; [timesheet.py L173–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L173-L178) `Timesheet.calculate_percentage_billed`; [timesheet.py L208–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L208-L209) `Timesheet.before_cancel`; [timesheet.py L426–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L426-L434) `Timesheet.unlink_sales_invoice`

---

<a id="h-claims-lifecycle-615"></a>

### H-CLAIMS-LIFECYCLE-615 · Expense claim list carries company

`defaulting` · trigger `client` · applies to Expense Claim · confidence high

The Expense Claim list view additionally loads `company` with each listed row, through `add_fields`, even when it is not a visible column.

**Evidence** [expense_claim_list.js L1–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim_list.js#L1-L3) `<module>`

---

<a id="h-claims-lifecycle-616"></a>

### H-CLAIMS-LIFECYCLE-616 · Refusals while generating boarding tasks

`validation` · trigger `called-by:create_task_and_notify_user` · applies to Employee Onboarding, Employee Separation · confidence high

Each generated boarding task is validated by the Task document itself, and a refusal aborts the whole submission or save. The expected end date must not be earlier than the expected start date, which a negative `duration` can cause. Outside test runs, neither task date may be before the Project's `expected_start_date`, which is the joining date for onboarding or the resignation letter date for separation, and neither may be after the Project's `expected_end_date` when one is set.

**Conditions**

- A boarding task is being inserted with a project link.
- A date check is skipped when the date it compares is empty.

**Refused when**

- The save is refused when the task's expected end date is before its expected start date.
- The save is refused, outside test runs, when a task date is before the project's expected start date, for example when `boarding_begins_on` precedes the joining date or resignation letter date.
- The save is refused, outside test runs, when a task date is after the project's expected end date.

**Porting notes**

- The automated tests run with the project date check switched off, so they do not show this refusal.

**Evidence** [employee_boarding_controller.py L59–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L59-L73) `EmployeeBoardingController.create_task_and_notify_user`; [employee_boarding_controller.py L38–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L38-L40) `EmployeeBoardingController.on_submit`; [task.py L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L115-L120) `Task.validate_dates`; [task.py L169–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L169-L203) `Task.validate_parent_project_dates`; [document.py L2272–2279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2279) `Document.validate_from_to_dates`; [employee_boarding_controller.py L117–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L117-L123) `EmployeeBoardingController.get_task_dates`

---

<a id="h-claims-lifecycle-617"></a>

### H-CLAIMS-LIFECYCLE-617 · Effects of assigning a boarding task

`automation` · trigger `called-by:assign_task_to_users` · applies to Employee Onboarding, Employee Separation · confidence high

Each boarding assignment goes through the framework assignment service with the session user's permissions. The session user must be able to read the Task. If the assignee already has an open ToDo on the Task, nothing new is created and a message says so. Otherwise a ToDo is inserted with status Open, priority Medium, today's date and the session user as assigner. An assignee without access to the Task is given a document share, the assignee follows the Task if their user setting asks for it, and an assignment notification is raised. The boarding document's `notify_users_by_email` value is sent as `notify`, which this service does not read.

**Conditions**

- The recipient list for a new boarding task is not empty.

**Refused when**

- Assignment fails, and with it the save, when the session user may not access the Task.
- Assignment fails when the assignee lacks access to the Task and document sharing is disabled in System Settings.

**Edge cases**

- No assignment notification is raised when the assigner assigns themself or the assignee is disabled.

**Porting notes**

- A re-implementation must decide whether `notify_users_by_email` should suppress notifications; here the controller path does not apply it.

**Evidence** [employee_boarding_controller.py L132–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L132-L141) `EmployeeBoardingController.assign_task_to_users`; [assign_to.py L45–60](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L45-L60) `add`; [assign_to.py L79–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L79-L115) `_add`; [assign_to.py L123–149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L123-L149) `_add`; [assign_to.py L311–318](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L311-L318) `notify_assignment`

---

<a id="h-claims-lifecycle-620"></a>

### H-CLAIMS-LIFECYCLE-620 · Publishing a planning change and listing assignees

`integration` · trigger `called-by:publish_change` · applies to Employee Onboarding · confidence medium

Planning changes that do not recalculate state (assigning on a draft, setting a due date, reordering) refresh the onboarding's modification timestamp and notify listeners of the document. A separate helper returns display information for the distinct users named on activity rows.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L197–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L197-L199) `OnboardingActivities.publish_change`; [onboarding_activities.py L212–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L212-L215) `OnboardingActivities.get_assignee_info`; [onboarding_activities.py L320–323](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L320-L323) `OnboardingActivities.assign_activity`; [onboarding_activities.py L335–336](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L335-L336) `OnboardingActivities.set_activity_due_date`; [onboarding_activities.py L370–375](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L370-L375) `OnboardingActivities.reorder_activities`

---

<a id="h-claims-lifecycle-633"></a>

### H-CLAIMS-LIFECYCLE-633 · Other actions keep the supplied reference type

`defaulting` · trigger `called-by:set_activity_defaults` · applies to Employee Onboarding · confidence medium

Beyond [H-CLAIMS-LIFECYCLE-073](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-073), `set_action_defaults` changes `reference_doctype` only for actions with a fixed target and for Manual. For any other action, such as `Assign`, the supplied value is kept unchanged and is not validated.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L538–543](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L538-L543) `set_action_defaults`; [onboarding_activities.py L54–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L54-L60) `make_assign_activity`

---

<a id="h-claims-lifecycle-637"></a>

### H-CLAIMS-LIFECYCLE-637 · Row defaults fail without an account mapping

`validation` · trigger `api:hrms.hr.doctype.expense_claim.expense_claim.get_expense_claim_account_and_cost_center` · applies to Expense Claim · confidence high

Beyond [H-CLAIMS-LIFECYCLE-168](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-168), `get_expense_claim_account_and_cost_center` resolves the account first through `get_expense_claim_account`. When the claim type has no `default_account` for the company, the whole request is refused and no cost center is returned.

**Refused when**

- Ask to set the default account on the Expense Claim Type.

**Evidence** [expense_claim.py L693–700](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L693-L700) `get_expense_claim_account_and_cost_center`; [expense_claim.py L703–715](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L703-L715) `get_expense_claim_account`

---

<a id="h-claims-lifecycle-638"></a>

### H-CLAIMS-LIFECYCLE-638 · Record submission telemetry

`integration` · trigger `on_submit` · applies to Expense Claim · confidence high

A document hook on Expense Claim submission calls `on_expense_claim_submit`, which records a usage event with the number of expense rows and whether the claim is paid and has advances and taxes, then records a first-claim milestone. Amounts and employee data are not among the properties. Nothing is recorded in install, migrate, patch, test or import contexts or when telemetry is not enabled.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `ExpenseClaim`; [hooks.py L238–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L238-L238) `<module>`; [telemetry.py L171–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/telemetry.py#L171-L181) `on_expense_claim_submit`; [telemetry.py L43–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/telemetry.py#L43-L51) `_skip_context`; [telemetry.py L54–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/telemetry.py#L54-L55) `_should_skip`

---

<a id="h-claims-lifecycle-639"></a>

### H-CLAIMS-LIFECYCLE-639 · Deliver claim notifications

`integration` · trigger `called-by:notify_approver` · applies to Expense Claim, PWA Notification · confidence high

Each PWA Notification created for a claim, by `notify_approver` or `notify_approval_status`, also attempts a push message to `to_user` after insert when the `hrms` push service is enabled, linking to the claim page. A missing push module is ignored and other push errors are only logged, so delivery never blocks the claim. Updating a notification refreshes the recipient's notification list.

**Evidence** [pwa_notification.py L16–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L16-L33) `PWANotification.send_push_notification`; [pwa_notification.py L35–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L35-L43) `PWANotification.get_notification_link`; [pwa_notification.py L10–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L10-L14) `PWANotification.on_update`; [pwa_notifications.py L10–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L10-L31) `PWANotificationsMixin.notify_approval_status`; [pwa_notifications.py L33–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L33-L50) `PWANotificationsMixin.notify_approver`; [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `ExpenseClaim`

---

<a id="h-claims-lifecycle-641"></a>

### H-CLAIMS-LIFECYCLE-641 · Offer an expense claim from a delivery trip

`integration` · trigger `client` · applies to Delivery Trip, Expense Claim · confidence high

The Delivery Trip form offers a button to create an Expense Claim only when the trip is submitted and has an `employee`. The button calls the mapping method of [H-CLAIMS-LIFECYCLE-199](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-199) and opens the result. The server method itself does not impose these two conditions. The method needs no other input than the trip name (and an optional target) and maps that name into `delivery_trip`.

**Evidence** [delivery_trip.js L4–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/delivery_trip.js#L4-L18) `<module>`; [expense_claim.py L982–989](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L982-L989) `make_expense_claim_for_delivery_trip`

---

<a id="h-claims-lifecycle-642"></a>

### H-CLAIMS-LIFECYCLE-642 · Statement cancellation keeps its status and waits for journals

`state` · trigger `on_cancel` · applies to Full and Final Statement · confidence high

The cancel handler of a statement does not change `status`, so a cancelled statement keeps the value Paid or Unpaid; only discarding a draft writes Cancelled ([H-CLAIMS-LIFECYCLE-240](/kb/rules/h-claims-lifecycle-2/#h-claims-lifecycle-240)). After the handler, the framework refuses the cancellation while a submitted document, such as a settlement Journal Entry that references the statement, still links to it; only GL Entry links are excluded. The journal must therefore be cancelled first.

**Refused when**

- A submitted document still references the statement: cancellation is refused and the linking document is named.

**Evidence** [full_and_final_statement.py L34–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/full_and_final_statement/full_and_final_statement.py#L34-L36) `FullandFinalStatement.on_cancel`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [delete_doc.py L479–498](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L479-L498) `get_dynamic_linked_docs`; [journal_entry_account.json L192–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_account/journal_entry_account.json#L192-L200) `<module>`

---

<a id="h-claims-lifecycle-646"></a>

### H-CLAIMS-LIFECYCLE-646 · Show an empty overview without activity

`automation` · trigger `client:hrms/public/js/erpnext/employee_overview.js check_activity` · applies to Employee · confidence high

The overview tab first asks whether the employee has any activity ([H-CLAIMS-LIFECYCLE-298](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-298)). If not, it shows the no-activity state and loads neither the overview figures nor the transaction list; if so, it loads both. If the check fails it marks the tab for another refresh and shows an activity error. Answers that arrive after the form moved to another employee are ignored.

**Conditions**

- The check covers no date range or company.

**Evidence** [employee_overview.js L162–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee_overview.js#L162-L186) `check_activity`; [employee_overview.py L379–385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_overview.py#L379-L385) `has_activity`

**Tests cited** `TestEmployeeOverview.test_activity_and_transactions`

---

<a id="h-claims-lifecycle-648"></a>

### H-CLAIMS-LIFECYCLE-648 · Offer assignment actions on the Employee form

`permission` · trigger `client` · applies to Employee · confidence high

On a saved Employee whose `status` is Active the form asks which gated masters exist for the company ([H-CLAIMS-LIFECYCLE-281](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-281)) and offers each assignment action only when its master, if it has one, is available and the user may create the action's document type. The answer is cached per company in the browser; a failed request is dropped from the cache and treated as no master available.

**Conditions**

- The Employee is not new and its `status` is Active.

**Edge cases**

- Actions without a master are offered on create permission alone.

**Evidence** [employee.js L254–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L254-L269) `add_assignment_actions`; [employee.js L62–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L62-L73) `get_assignable_masters`; [employee_master.py L229–241](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L229-L241) `get_assignable_masters`

---

<a id="h-claims-lifecycle-649"></a>

### H-CLAIMS-LIFECYCLE-649 · Fill retirement date when birth date changes

`defaulting` · trigger `client` · applies to Employee · confidence high

When `date_of_birth` changes on the Employee form, the suggested date from [H-CLAIMS-LIFECYCLE-282](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-282) is written to `date_of_retirement` only if a value is returned. When the birth date is changed through the employee profile page, `date_of_retirement` is overwritten with the result of the same function.

**Edge cases**

- Clearing the birth date on the form leaves the earlier retirement date in place.

**Evidence** [employee.js L271–280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/employee.js#L271-L280) `date_of_birth`; [employee_profile.py L587–592](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/page/employee_profile/employee_profile.py#L587-L592) `clean_value`; [employee_master.py L245–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L245-L253) `get_retirement_date`

---

<a id="h-claims-lifecycle-650"></a>

### H-CLAIMS-LIFECYCLE-650 · Allocate a picked reference in the payment form

`defaulting` · trigger `validate:references.reference_name` · applies to Payment Entry · confidence high

When a reference name is chosen on a Payment Entry row, the form requests its details with the paid-from account currency for Receive and the paid-to account currency otherwise, copies every returned field to the row, then allocates the smaller of the document's `unallocated_amount` and the row's `outstanding_amount`.

**Conditions**

- The row has both a reference type and a reference name.

**Edge cases**

- The lookup is used for every party type; no party account is sent (see [H-CLAIMS-LIFECYCLE-310](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-310)).

**Formula**

allocated_amount = minimum of unallocated_amount and outstanding_amount.

**Evidence** [payment_entry.js L73–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L73-L107) `reference_name`; [employee_payment_entry.py L249–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L249-L262) `get_payment_reference_details`

---

<a id="h-claims-lifecycle-652"></a>

### H-CLAIMS-LIFECYCLE-652 · Advance rate write-back is not wired to events

`integration` · trigger `api:hrms.overrides.employee_payment_entry.set_exchange_rate_in_advance` · applies to Payment Entry, Employee Advance · confidence high

The write-back of [H-CLAIMS-LIFECYCLE-313](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-313) is exposed only as a POST method. The Payment Entry document events registered by HRMS call the expense claim payment update and not this function, so submitting or cancelling a payment does not itself run it.

**Conditions**

- An API caller supplies a payment document with references.

**Refused when**

- A user without write permission on a referenced Employee Advance is refused.

**Porting notes**

- Do not assume the advance `exchange_rate` follows the payment rate automatically.

**Open questions**

- No caller of this method was found in the HRMS or ERPNext sources; external clients may call it.

**Evidence** [employee_payment_entry.py L341–353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L341-L353) `set_exchange_rate_in_advance`; [hooks.py L196–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L196-L200) `<module>`

---

<a id="h-claims-lifecycle-653"></a>

### H-CLAIMS-LIFECYCLE-653 · Filter payment reference pickers for employees

`validation` · trigger `refresh` · applies to Payment Entry · confidence high

For an Employee party the form offers only Expense Claim, Employee Advance, Leave Encashment and Journal Entry as reference types; Gratuity is accepted by the server list but not offered. Reference names are limited to submitted documents of the payment company; Expense Claims and Leave Encashments also to the chosen party, Expense Claims to `is_paid` 0, Leave Encashments to status Unpaid, and Employee Advances to status Unpaid or Partially Paid. The order and invoice type lists used by the form both include Expense Claim.

**Edge cases**

- Employee Advances are not filtered by the chosen employee in the picker; the server party check rejects a mismatch when allocated.

**Evidence** [payment_entry.js L5–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/erpnext/payment_entry.js#L5-L70) `refresh`; [employee_payment_entry.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L29-L30) `EmployeePaymentEntry.get_valid_reference_doctypes`; [payment_entry.py L813–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L813-L819) `PaymentEntry.validate_reference_documents`

---
