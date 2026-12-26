---
title: "H-CLAIMS-LIFECYCLE: rules 601 to 614"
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
