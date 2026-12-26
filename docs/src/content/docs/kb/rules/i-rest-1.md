---
title: "I-REST: rules 001 to 120"
description: "Rule catalogue for Income tax, audit trail, VAT and remaining India compliance modules, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Income tax, audit trail, VAT and remaining India compliance modules](/kb/india-gst/i-rest/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-rest-001"></a>

### I-REST-001 · Show the application on the desk

`permission` · trigger `called-by:check_app_permission` · applies to User · India-specific · confidence high

The application link opens the GST India desk. Administrator always qualifies. Reject other sessions whose cached user type is Website User. For everyone else take the installed apps’ cached Module Def names, subtract the current user's blocked modules and require at least one of GST India, Income Tax India, VAT India or Audit Trail to remain. VAT India and Audit Trail share GST India navigation.

**Conditions**

- The application screen evaluates access for the current session.

**Porting notes**

- Module visibility alone grants no document role.

**Evidence** [__init__.py L8–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/__init__.py#L8-L18) `check_app_permission`; [hooks.py L9–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L9-L26) `<module>`; [user.py L430–431](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L430-L431) `is_website_user`; [modules.py L120–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/modules.py#L120-L132) `get_modules_from_all_apps_for_user`; [modules.py L147–149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/modules.py#L147-L149) `get_modules_from_app`; [modules.py L60–64](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/modules.py#L60-L64) `get_visible_modules`; [modules.py L41–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/modules.py#L41-L42) `get_blocked_modules`; [modules.txt L1–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/modules.txt#L1-L4) `<module>`

---

<a id="i-rest-002"></a>

### I-REST-002 · Protected document set

`permission` · trigger `api:india_compliance.audit_trail.utils.get_audit_trail_doctypes` · applies to Accounts Settings, Version, Property Setter · India-specific · confidence high

Return the distinct names contributed to the audit hook, even when tracking protection is off. This app contributes Accounts Settings, Dunning, Invoice Discounting, Journal Entry, Payment Entry, Period Closing Voucher, Process Deferred Accounting, Purchase Invoice, Sales Invoice, Asset, Asset Capitalization, Asset Movement, Asset Repair, Delivery Note, Landed Cost Voucher, Purchase Receipt, Stock Entry, Stock Reconciliation, Subcontracting Receipt, Asset Depreciation Schedule, POS Invoice, Cost Center Allocation, Exchange Rate Revaluation, Asset Value Adjustment, Bill of Entry, ISD Distribution Invoice and ISD Recipient Invoice.

**Edge cases**

- The endpoint is open to remote calls and performs no permission check of its own.

**Porting notes**

- Set iteration has no prescribed order.

**Evidence** [utils.py L9–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L9-L11) `get_audit_trail_doctypes`; [hooks.py L469–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L469-L502) `<module>`

---

<a id="i-rest-003"></a>

### I-REST-003 · One-way audit activation

`state` · trigger `validate` · applies to Accounts Settings · India-specific · confidence high

Place the audit checkbox (`enable_audit_trail`) after a collapsible section following the invoice and billing tab. Collapse eligibility depends on the option being off. During validation, do nothing in the change handler if the value is unchanged. When changed to on, clear linked ledger deletion to zero and put versioning setup at the front of the short queue before checking the pair of settings.

**Conditions**

- The change handler acts only when the document detects a different checkbox value.

**Settings**

- Accounts Settings supplies `enable_audit_trail` with no explicit custom default.

**Refused when**

- If the changed value is false, reject saving because audit activation is permanent.

**Porting notes**

- The enqueue call has no explicit after-commit guard.

**Evidence** [custom_fields.py L1–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/constants/custom_fields.py#L1-L25) `<module>`; [accounts_settings.py L7–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/accounts_settings.py#L7-L9) `validate`; [accounts_settings.py L12–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/accounts_settings.py#L12-L21) `validate_change_in_enable_audit_trail`; [hooks.py L353–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L353-L353) `<module>`

**Tests cited** `TestAccountsSettings.test_validate_change_in_enable_audit_trail_and_validate_delete_linked_ledger_entries`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-004"></a>

### I-REST-004 · Prevent linked ledger deletion

`validation` · trigger `validate` · applies to Accounts Settings · India-specific · confidence high

After handling activation, check the resulting pair of options on every validation. If either option is off the pair passes. This guard makes no ledger writes.

**Conditions**

- Both `enable_audit_trail` and `delete_linked_ledger_entries` are truthy.

**Settings**

- Accounts Settings disallows linked ledger deletion during audit protection.

**Refused when**

- Reject the combination and identify the deletion setting by its label as incompatible with audit protection.

**Evidence** [accounts_settings.py L7–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/accounts_settings.py#L7-L9) `validate`; [accounts_settings.py L24–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/accounts_settings.py#L24-L30) `validate_delete_linked_ledger_entries`; [hooks.py L353–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L353-L353) `<module>`

**Tests cited** `TestAccountsSettings.test_validate_change_in_enable_audit_trail_and_validate_delete_linked_ledger_entries`

---

<a id="i-rest-005"></a>

### I-REST-005 · Audit controls on the settings form

`state` · trigger `client` · applies to Accounts Settings · India-specific · confidence high

On refresh with auditing on, lock the audit option, clear any linked deletion flag and lock that field with an explanation. A refresh with auditing off does nothing. On a checkbox change always synchronize the deletion field's lock and description to the new state, clearing the explanation when off. Turning on warns about permanence and, if deletion was selected, names that option and clears it.

**Conditions**

- Refresh acts only when `enable_audit_trail` is set. The warning requires a change to on.

**Evidence** [accounts_settings.js L1–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/client_scripts/accounts_settings.js#L1-L53) `<module>`; [hooks.py L116–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L116-L116) `<module>`

---

<a id="i-rest-006"></a>

### I-REST-006 · Populate tracking metadata

`automation` · trigger `called-by:create_property_setters_for_versioning` · applies to Property Setter · India-specific · confidence high

For every protected type in [I-REST-002](/kb/rules/i-rest-1/#i-rest-002), look for a system-generated document-level Property Setter with property `track_changes`, value string one and type Check. Skip exact matches. Insert each missing combination with permissions ignored. Fixture setup creates the audit custom fields first and invokes this unconditionally. The migration hook runs it only if auditing is enabled, and activation queues it separately.

**Conditions**

- The caller requests fixture setup, the activation job runs or migration finishes with the singleton flag true.

**Settings**

- Accounts Settings `enable_audit_trail` gates migration repair.

**Porting notes**

- The existence test and insert are separate. Concurrent runs may compete.

**Evidence** [setup.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/setup.py#L16-L18) `setup_fixtures`; [setup.py L25–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/setup.py#L25-L42) `create_property_setters_for_versioning`; [setup.py L45–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/setup.py#L45-L47) `after_migrate`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [accounts_settings.py L19–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/accounts_settings.py#L19-L21) `validate_change_in_enable_audit_trail`; [hooks.py L37–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L37-L37) `<module>`

---

<a id="i-rest-007"></a>

### I-REST-007 · Expose audit protection during customization

`integration` · trigger `api:india_compliance.audit_trail.overrides.customize_form.CustomizeForm.fetch_to_customize` · applies to Customize Form · India-specific · confidence high

Before returning the standard customization fetch result, set the on-load value `audit_trail_enabled` to the conjunction of a selected type, enabled auditing and membership in [I-REST-002](/kb/rules/i-rest-1/#i-rest-002). A missing selection yields a false-like value.

**Conditions**

- The Customize Form override handles a fetch.

**Settings**

- Accounts Settings `enable_audit_trail` activates the lock.

**Evidence** [customize_form.py L14–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/customize_form.py#L14-L21) `CustomizeForm.fetch_to_customize`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [utils.py L10–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L10-L11) `get_audit_trail_doctypes`; [hooks.py L449–451](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L449-L451) `<module>`

---

<a id="i-rest-008"></a>

### I-REST-008 · Block removal of change tracking

`validation` · trigger `api:india_compliance.audit_trail.overrides.customize_form.CustomizeForm.save_customization` · applies to Customize Form · India-specific · confidence high

Before the standard customization save, check the selected document type against [I-REST-002](/kb/rules/i-rest-1/#i-rest-002). Delegate and return the standard result if the selection is empty, tracking remains on, auditing is off or the type is outside the set.

**Conditions**

- A protected type is selected, `track_changes` is false and auditing is active.

**Settings**

- Accounts Settings `enable_audit_trail` activates this check.

**Refused when**

- Refuse removal of tracking on a protected type and name the type whose history must be retained.

**Evidence** [customize_form.py L23–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/customize_form.py#L23-L26) `CustomizeForm.save_customization`; [customize_form.py L28–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/customize_form.py#L28-L41) `CustomizeForm.validate_audit_trail_integrity`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [utils.py L10–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L10-L11) `get_audit_trail_doctypes`; [hooks.py L449–451](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L449-L451) `<module>`

**Tests cited** `TestCustomizeFormAuditTrail.test_validate_customize_form`

---

<a id="i-rest-009"></a>

### I-REST-009 · Repair tracking control on refresh

`state` · trigger `client` · applies to Customize Form · India-specific · confidence high

With a selected type and truthy on-load audit protection, reset an unchecked `track_changes` to one, make it read-only and explain the restriction. Otherwise remove the lock and explanation without changing its value.

**Conditions**

- The browser refreshes Customize Form.

**Evidence** [customize_form.js L1–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/client_scripts/customize_form.js#L1-L17) `<module>`; [hooks.py L117–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L117-L117) `<module>`

---

<a id="i-rest-010"></a>

### I-REST-010 · Protect current and previous tracking setters

`validation` · trigger `validate` · applies to Property Setter · India-specific · confidence high

Skip installation, migration and inactive auditing. Protection means document scope (`doctype_or_field` equals DocType), property `track_changes` and a type in [I-REST-002](/kb/rules/i-rest-1/#i-rest-002). Allow new unprotected setters and new protected setters whose value produces one by integer conversion, retrying through floating point and truncating towards zero, defaulting to zero on failure. For existing records check the proposed setter first, then the before-save setter even if the proposed one no longer qualifies.

**Conditions**

- Neither `in_install` nor `in_migrate` is set and auditing is enabled.

**Settings**

- Accounts Settings `enable_audit_trail` controls protection.

**Refused when**

- Reject a protected new setter whose integer value differs from one or any existing protected proposed setter, explaining that tracking is protected for the named type.
- Reject a change away from a previously protected setter with the same explanation for its old type.

**Evidence** [property_setter.py L11–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/property_setter.py#L11-L26) `validate`; [property_setter.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/property_setter.py#L43-L49) `throw_cannot_change_property_error`; [property_setter.py L52–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/property_setter.py#L52-L57) `is_protected_property_setter`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [hooks.py L354–357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L354-L357) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestPropertySetter.test_validate_property_setter_where_audit_trail_enabled_and_doc_is_protected`

---

<a id="i-rest-011"></a>

### I-REST-011 · Protect tracking setters against deletion

`validation` · trigger `on_trash` · applies to Property Setter · India-specific · confidence high

Outside installation and migration, active auditing protects document-level `track_changes` setters for [I-REST-002](/kb/rules/i-rest-1/#i-rest-002) against deletion irrespective of their value. Other setters pass this guard.

**Conditions**

- Auditing is enabled, both installation and migration flags are false, and the deleted setter matches the protected scope, property and type.

**Settings**

- Accounts Settings `enable_audit_trail` activates protection.

**Refused when**

- Reject deletion and explain that the identified type's change tracking is protected.

**Evidence** [property_setter.py L29–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/property_setter.py#L29-L40) `on_trash`; [property_setter.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/property_setter.py#L43-L49) `throw_cannot_change_property_error`; [property_setter.py L52–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/property_setter.py#L52-L57) `is_protected_property_setter`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [hooks.py L354–357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L354-L357) `<module>`

**Tests cited** `TestPropertySetter.test_validate_property_setter_where_audit_trail_enabled_and_doc_is_protected`

---

<a id="i-rest-012"></a>

### I-REST-012 · Prevent editing or moving history

`validation` · trigger `validate` · applies to Version · India-specific · confidence high

Allow new Version records and skip this restriction while auditing is off. Otherwise check the new reference type first and then, if present, the before-save reference. Only records outside the protected set on both sides pass.

**Conditions**

- An existing Version is being saved under active auditing.

**Settings**

- Accounts Settings `enable_audit_trail` activates protection.

**Refused when**

- If either `ref_doctype` belongs to [I-REST-002](/kb/rules/i-rest-1/#i-rest-002), identify that type and refuse alteration of its audit history.

**Evidence** [version.py L10–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/version.py#L10-L16) `validate`; [version.py L26–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/version.py#L26-L32) `validate_protected_version`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [hooks.py L358–361](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L358-L361) `<module>`

**Tests cited** `TestVersion.test_validate_version_where_audit_trail_enabled`, `TestVersion.test_validate_version_where_audit_trail_disabled`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-013"></a>

### I-REST-013 · Retain protected history

`validation` · trigger `on_trash` · applies to Version · India-specific · confidence high

Deletion checks the Version's reference only while audit protection is active. History of unrelated types passes this check.

**Conditions**

- Auditing is enabled and `ref_doctype` belongs to [I-REST-002](/kb/rules/i-rest-1/#i-rest-002).

**Settings**

- Accounts Settings `enable_audit_trail` activates protection.

**Refused when**

- Refuse deletion because the named type requires its audit history.

**Evidence** [version.py L19–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/version.py#L19-L23) `on_trash`; [version.py L26–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/version.py#L26-L32) `validate_protected_version`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [hooks.py L358–361](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L358-L361) `<module>`

**Tests cited** `TestVersion.test_validate_version_where_audit_trail_enabled`, `TestVersion.test_validate_version_where_audit_trail_disabled`

---

<a id="i-rest-014"></a>

### I-REST-014 · Activate from the notification

`state` · trigger `api:india_compliance.audit_trail.utils.enable_audit_trail` · applies to Accounts Settings · India-specific · confidence high

Load the singleton Accounts Settings, set `enable_audit_trail` to one and save through normal validation including [I-REST-003](/kb/rules/i-rest-1/#i-rest-003) and [I-REST-004](/kb/rules/i-rest-1/#i-rest-004). The endpoint supplies no permission bypass.

**Conditions**

- The endpoint accepts POST.

**Evidence** [utils.py L26–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L26-L30) `enable_audit_trail`; [accounts_settings.py L7–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/overrides/accounts_settings.py#L7-L9) `validate`

**Tests cited** `TestAccountsSettings.test_validate_change_in_enable_audit_trail_and_validate_delete_linked_ledger_entries`

---

<a id="i-rest-015"></a>

### I-REST-015 · Dismiss the audit prompt

`state` · trigger `api:india_compliance.audit_trail.utils.disable_audit_trail_notification` · applies to User · India-specific · confidence high

Clear the executing session user's default `needs_audit_trail_notification`. The same operation can run on the short background queue. It does not change audit protection.

**Conditions**

- The caller invokes the POST endpoint or the queued task executes.

**Evidence** [utils.py L14–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L14-L18) `enqueue_disable_audit_trail_notification`; [utils.py L21–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L21-L23) `disable_audit_trail_notification`; [defaults.py L125–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L125-L126) `clear_user_default`

---

<a id="i-rest-016"></a>

### I-REST-016 · Reportable audit types

`report` · trigger `api:india_compliance.audit_trail.report.audit_trail.audit_trail.get_reportable_doctypes` · applies to Version · India-specific · confidence high

Start with the hook set in [I-REST-002](/kb/rules/i-rest-1/#i-rest-002). Always remove Accounts Settings. Also remove Process Deferred Accounting when automatic deferred processing is enabled. Return the remaining set without sorting.

**Conditions**

- The client requests suggestions or the report needs the default type list.

**Settings**

- The cached Accounts Settings option `automatically_process_deferred_accounting_entry` defaults to one.

**Edge cases**

- Removal assumes the excluded entries exist.

**Evidence** [audit_trail.py L402–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L402-L414) `get_reportable_doctypes`; [utils.py L10–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L10-L11) `get_audit_trail_doctypes`; [accounts_settings.json L231–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L231-L236) `<module>`

---

<a id="i-rest-017"></a>

### I-REST-017 · Audit report controls

`report` · trigger `client` · applies to Version · India-specific · confidence high

The Version script report lists System Manager and Administrator roles. Require company, view and period, defaulting to the user's company, Detailed and This Week. Offer summaries by DocType or User, today, yesterday, current or previous week, month, quarter or year and a custom range. The custom range appears only for Custom, starts at the beginning of this month and ends today. Changing period marks the custom range mandatory if selected and always refreshes, with no explicit reset of required status. User and document type are optional, with type suggestions from [I-REST-016](/kb/rules/i-rest-1/#i-rest-016).

**Conditions**

- The browser loads or changes Audit Trail filters.

**Evidence** [audit_trail.js L4–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.js#L4-L79) `<module>`; [utils.js L610–612](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L612) `<module>`; [audit_trail.json L16–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.json#L16-L27) `<module>`

---

<a id="i-rest-018"></a>

### I-REST-018 · Select audit dates and mode

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

Remove the report selector and dispatch Detailed, Summary by DocType or Summary by User, returning columns and data. Consume both date inputs. For Custom use the supplied range as a between filter. Otherwise lowercase the option and use both endpoints of the named period. Today and yesterday repeat one date. Current and previous periods span whole weeks, months, calendar quarters or calendar years.

**Conditions**

- The caller supplies a recognized report and a date option.

**Settings**

- System Settings determines the first weekday with Sunday as fallback. The week ends six days later.

**Edge cases**

- The server has no fallback for a missing view or date option.

**Evidence** [audit_trail.py L63–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L63-L65) `execute`; [audit_trail.py L89–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L89-L96) `BaseAuditTrail.get_date`; [audit_trail.py L417–421](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L417-L421) `<module>`; [data.py L910–964](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L910-L964) `get_timespan_date_range`; [data.py L499–507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L499-L507) `get_quarter_start`; [data.py L518–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L518-L525) `get_first_day_of_week`; [data.py L551–555](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L551-L555) `get_year_start`; [data.py L566–573](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L566-L573) `get_last_day_of_week`

---

<a id="i-rest-019"></a>

### I-REST-019 · Select current documents for detail

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

Filter each type's current documents on company, modification time within [I-REST-018](/kb/rules/i-rest-1/#i-rest-018) and owner equal to the chosen user. If no user is chosen, require membership in all User names without an enabled filter. Use the single supplied type directly or traverse [I-REST-016](/kb/rules/i-rest-1/#i-rest-016). Append all matches per type with no explicit sort, status restriction, limit or Version join.

**Conditions**

- Detailed mode is selected.

**Porting notes**

- Each type causes a separate unrestricted get-all query. Client type suggestions do not constrain an explicit type on the server.

**Evidence** [audit_trail.py L81–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L81-L87) `BaseAuditTrail.get_conditions`; [audit_trail.py L98–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L98-L104) `BaseAuditTrail.get_user`; [audit_trail.py L106–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L106-L108) `BaseAuditTrail.get_doctypes`; [audit_trail.py L215–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L215-L229) `DetailedReport.get_data`

---

<a id="i-rest-020"></a>

### I-REST-020 · Audit amount selection

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

Display an integer amount column. For Payment Entry use `total_allocated_amount`, for Subcontracting Receipt use `total` and for Bill of Entry use `total_amount_payable`. Dunning, Purchase Invoice, Sales Invoice, Delivery Note, Purchase Receipt and POS Invoice use `grand_total`. Stock Entry, Invoice Discounting and Journal Entry use `total_amount`. Other types supply no amount field here. The query makes no conversion or rounding.

**Conditions**

- Detailed mode projects a matching document.

**Evidence** [audit_trail.py L37–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L37-L49) `<module>`; [audit_trail.py L231–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L231-L255) `DetailedReport.get_fields`; [audit_trail.py L185–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L185-L190) `DetailedReport.get_columns`

---

<a id="i-rest-021"></a>

### I-REST-021 · Audit parties and remarks

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

For Purchase Invoice, Purchase Receipt, Stock Entry and Subcontracting Receipt use the supplier name and Supplier type. For POS Invoice, Dunning, Sales Invoice and Delivery Note use the customer name and Customer type. Payment Entry supplies its own party fields. Blank the party name for Bill of Entry and blank both name and amount for Account Settings (singular), Period Closing Voucher, Process Deferred Accounting, Asset, Asset Repair and Landed Cost Voucher. Use Journal Entry's `user_remark`, or ordinary remarks for the supplier group, Payment Entry, Sales Invoice, POS Invoice and Period Closing Voucher. Leave other projections absent.

**Conditions**

- Detailed mode builds each document row.

**Evidence** [audit_trail.py L16–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L16-L36) `<module>`; [audit_trail.py L50–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L50-L60) `<module>`; [audit_trail.py L240–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L240-L241) `DetailedReport.get_fields`; [audit_trail.py L256–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L256-L270) `DetailedReport.get_fields`; [audit_trail.py L278–291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L278-L291) `DetailedReport.append_rows`

---

<a id="i-rest-022"></a>

### I-REST-022 · Audit timestamps and links

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

For each detail row include company in the data, tag the document type, link its name by type and link party name by party type. Show owner as creator and the stored modifier as modifier. Format the modification timestamp for display and derive the displayed creation date by formatting that timestamp again in user date format and parsing it as a date. There is no creation timestamp in the projection. The columns shown are Date and Time, DocType, Document Name, Creation Date, Party Type, Party Name, Amount, Created By, Modified By and Remarks; company is selected but has no column of its own.

**Conditions**

- Detailed mode has a matching record.

**Porting notes**

- The date round trip depends on the framework's ability to parse localized text.

**Evidence** [audit_trail.py L145–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L145-L213) `DetailedReport.get_columns`; [audit_trail.py L231–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L231-L238) `DetailedReport.get_fields`; [audit_trail.py L272–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L272-L276) `DetailedReport.append_rows`

---

<a id="i-rest-023"></a>

### I-REST-023 · Count creations and edits separately

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

Use the period in [I-REST-018](/kb/rules/i-rest-1/#i-rest-018) against creation time for both queries. Pop the optional type, iterating that type alone or [I-REST-016](/kb/rules/i-rest-1/#i-rest-016), and replace a truthy user filter with owner. For each type count document names using remaining filters including company. Separately count Version names with the same remaining filters except company and with reference type set to this type. Select owner as user in both queries and group according to the mode. Each edit version counts individually across all companies.

**Conditions**

- A summary mode runs with the company key present.

**Edge cases**

- The company key is deleted from a copy without a missing-key guard. No explicit ordering or limit is supplied.

**Formula**

New count = count of matching document names. Modified count = count of matching Version names.

**Evidence** [audit_trail.py L110–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L110-L141) `BaseAuditTrail.update_count`; [audit_trail.py L106–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L106-L108) `BaseAuditTrail.get_doctypes`

---

<a id="i-rest-024"></a>

### I-REST-024 · Summarize by type

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

Request [I-REST-023](/kb/rules/i-rest-1/#i-rest-023) with an empty grouping expression. Sum each result's counts separately from zero. Omit a type if both totals are zero and retain only the first row per type. Return type, new count and modified count in insertion order.

**Conditions**

- Summary by DocType is selected.

**Porting notes**

- Selecting an owner alongside ungrouped counts can depend on database grouping rules.

**Formula**

Each type total is the sum of matching counts for that query.

**Evidence** [audit_trail.py L295–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L295-L317) `DocTypeReport.get_columns`; [audit_trail.py L319–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L319-L324) `DocTypeReport.get_data`; [audit_trail.py L326–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L326-L338) `DocTypeReport.append_rows`

---

<a id="i-rest-025"></a>

### I-REST-025 · Summarize by author

`report` · trigger `report:Audit Trail` · applies to Version · India-specific · confidence high

Group each query in [I-REST-023](/kb/rules/i-rest-1/#i-rest-023) by owner. For each type process new groups then version groups. Initialize each newly encountered user with both counts zero, adding counts to the corresponding side across types. Return a User link and both totals in first encounter order, including users present on only one side.

**Conditions**

- Summary by User is selected.

**Formula**

For each owner sum the creation groups and the Version groups independently.

**Evidence** [audit_trail.py L342–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L342-L365) `UserReport.get_columns`; [audit_trail.py L367–372](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L367-L372) `UserReport.get_data`; [audit_trail.py L374–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/report/audit_trail/audit_trail.py#L374-L399) `UserReport.append_rows`

---

<a id="i-rest-026"></a>

### I-REST-026 · Supply session dictionaries

`defaulting` · trigger `boot_session` · applies to User · India-specific · confidence high

Publish sales types Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, and purchase types Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Supply Customer, Supplier and Company as GST parties, Overseas and SEZ as import categories and tax types cgst, sgst, igst, cess and `cess_non_advol` by stripping the account suffix. Publish the Indian state names in mapping order and reverse their two-character codes to names, excluding Other Countries but retaining Other Territory.

**Evidence** [boot.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L18-L23) `set_bootinfo`; [boot.py L35–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L35-L38) `set_bootinfo`; [hooks.py L41–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L41-L41) `<module>`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`; [__init__.py L15–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L31) `<module>`; [__init__.py L92–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L93) `<module>`; [__init__.py L101–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L142) `<module>`

---

<a id="i-rest-027"></a>

### I-REST-027 · Protect session configuration

`integration` · trigger `boot_session` · applies to GST Settings · India-specific · confidence high

Expose the cached GST Settings dictionary after replacing a present API secret with three asterisks and a false one with an empty string. Remove `gst_accounts`, `credentials` and `e_waybill_threshold_for_intrastate` if present. Separately expose the truth value of site configuration `ic_api_secret`. Populate companies then audit, item-template and category prompts in that order. The desk bundle loads transaction, account notification, reconciliation and return helpers.

**Settings**

- A configured site secret sets `ic_api_enabled_from_conf` independently of the masked document secret.

**Evidence** [boot.py L25–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L25-L43) `set_bootinfo`; [hooks.py L41–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L41-L41) `<module>`; [hooks.py L47–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L47-L47) `<module>`; [india_compliance.bundle.js L1–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/india_compliance.bundle.js#L1-L14) `<module>`

---

<a id="i-rest-028"></a>

### I-REST-028 · Identify registered companies

`defaulting` · trigger `boot_session` · applies to Company · India-specific · confidence high

Publish all Company names where country equals India and GST category differs from Unregistered in `indian_registered_companies`. The query adds no user filter, order, limit or requirement for a registration number.

**Conditions**

- The company must meet both database predicates.

**Evidence** [boot.py L40–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L40-L43) `set_bootinfo`; [boot.py L46–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L46-L56) `set_indian_registered_companies`

---

<a id="i-rest-029"></a>

### I-REST-029 · Gate the audit reminder

`automation` · trigger `boot_session` · applies to User · India-specific · confidence high

Leave the prompt unset if session defaults are absent or the audit reminder defaults to zero or converts to zero. Otherwise queue [I-REST-015](/kb/rules/i-rest-1/#i-rest-015) on the short queue when auditing is already on, leaving the prompt unset. When auditing is off publish a true reminder flag.

**Conditions**

- Session defaults contain nonzero `needs_audit_trail_notification` after integer conversion, retrying through floating point with truncation and falling back to zero.

**Settings**

- Accounts Settings `enable_audit_trail` switches prompting to background dismissal.

**Evidence** [boot.py L59–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L59-L67) `set_trigger_for_audit_trail_notification`; [utils.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L5-L6) `is_audit_trail_enabled`; [utils.py L14–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/utils.py#L14-L18) `enqueue_disable_audit_trail_notification`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="i-rest-030"></a>

### I-REST-030 · Offer audit activation

`automation` · trigger `client` · applies to User · India-specific · confidence high

After app readiness wait 700 milliseconds if the boot audit reminder is set. Warn that activation is permanent and precludes linked ledger deletion. The primary action requests activation and hides immediately, showing success only for a callback without an exception. The secondary action navigates to Accounts Settings and hides. Every hide requests dismissal, even without activation.

**Conditions**

- The boot value `needs_audit_trail_notification` is true.

**Evidence** [audit_trail_notification.js L1–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/audit_trail_notification.js#L1-L67) `<module>`

---

<a id="i-rest-031"></a>

### I-REST-031 · Gate template migration prompt

`automation` · trigger `boot_session` · applies to User · India-specific · confidence high

Publish a true item tax template prompt only for a nonzero session default. With no defaults or a missing, invalid or zero value leave the flag unset.

**Conditions**

- The default `needs_item_tax_template_notification` converts to a nonzero integer directly or through truncation of a floating value.

**Evidence** [boot.py L70–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L70-L76) `set_trigger_for_item_tax_template_notification`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="i-rest-032"></a>

### I-REST-032 · Gate distributor prompt

`automation` · trigger `boot_session` · applies to User · India-specific · confidence high

Publish a true GST category prompt only for a nonzero session default. With no defaults or a missing, invalid or zero value leave the flag unset.

**Conditions**

- The default `needs_new_gst_category_notification` converts to a nonzero integer directly or through truncation of a floating value.

**Evidence** [boot.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L79-L85) `set_trigger_for_new_gst_category_notification`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-033"></a>

### I-REST-033 · Explain changed classifications

`automation` · trigger `client` · applies to User · India-specific · confidence high

On app readiness each enabled notice waits 700 milliseconds independently. The template notice explains the split of nil-rated and exempt treatment, the nil-rated migration assumption and the need to review templates. The category notice asks users to reclassify distributors previously treated as regular registrants. Hiding either clears only its own user default through its POST endpoint. Neither prompt reclassifies data.

**Conditions**

- Each notice requires its corresponding boot flag from [I-REST-031](/kb/rules/i-rest-1/#i-rest-031) or [I-REST-032](/kb/rules/i-rest-1/#i-rest-032).

**Evidence** [item_tax_template_notification.js L1–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/item_tax_template_notification.js#L1-L43) `<module>`; [new_gst_category_notification.js L1–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/new_gst_category_notification.js#L1-L29) `<module>`; [__init__.py L1235–1237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1235-L1237) `disable_item_tax_template_notification`; [__init__.py L1240–1242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1240-L1242) `disable_new_gst_category_notification`; [defaults.py L125–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L125-L126) `clear_user_default`

---

<a id="i-rest-034"></a>

### I-REST-034 · Distinguish gateway failures

`integration` · trigger `called-by:GST API clients` · applies to GST API · India-specific · confidence high

Represent provider downtime as a validation failure, with limit and timeout specializations returning HTTP 429 and 504 respectively. Requested and invalid one-time password exceptions retain the optional response separately, defaulting to null. Invalid authentication token is a separate exception. Inapplicable and already generated electronic documents have separate validation exception types. The two one-time password exceptions and the token exception derive from the plain exception base, not from the validation failure type, unlike the downtime family and the electronic document types.

**Evidence** [exceptions.py L1–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/exceptions.py#L1-L49) `<module>`

---

<a id="i-rest-035"></a>

### I-REST-035 · Series and header requirements

`naming` · trigger `called-by:document metadata` · applies to C-Form · India-specific · confidence high

C-Form supports import and submission with up to three attachments. Use the required, set-once series `naming_series` with sole choice `ACC-CF-.YYYY.-` to generate the document name. Separately require a data value `c_form_no`, receipt date `received_date` and Customer link. These three appear in list view.

**Evidence** [c_form.py L11–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L11-L17) `<module>`; [c_form.json L1–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.json#L1-L53) `<module>`; [c_form.json L116–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.json#L116-L125) `<module>`

---

<a id="i-rest-036"></a>

### I-REST-036 · Amounts and amendment fields

`data-model` · trigger `called-by:document metadata` · applies to C-Form · India-specific · confidence high

Remember the optional Company link and offer it and quarter as standard filters. Quarter accepts blank or I through IV. Require the declared currency amount `total_amount` and state text. The invoice table is optional in metadata and its computed total is read-only. Both amounts reference company default currency. The optional predecessor link `amended_from` points to C-Form, ignores user permissions, is read-only, hidden in print and excluded from copying. Sort newest creation first and use customer for the timeline.

**Edge cases**

- There are no conditional mandatory or visibility expressions.

**Evidence** [c_form.py L83–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L83-L85) `CForm.set_total_invoiced_amount`; [c_form.json L54–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.json#L54-L114) `<module>`; [c_form.json L155–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.json#L155-L159) `<module>`

---

<a id="i-rest-037"></a>

### I-REST-037 · Base C-Form rights

`permission` · trigger `called-by:permission lookup` · applies to C-Form, C-Form Invoice Detail · India-specific · confidence medium

Accounts User and Accounts Manager each receive create, read, write, report, print, email and share rights on the parent. All receives read and report at permission level one only. The listed parent roles have no explicit submit, cancel, amend or delete grants despite the submittable flag. The child declares no independent grants.

**Edge cases**

- No parent or child field is assigned to the first permission level, so the read and report grant held by every user at that level covers no field.

**Open questions**

- Which deployed roles or overrides supply submission and cancellation rights?

**Evidence** [c_form_invoice_detail.py L5–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form_invoice_detail/c_form_invoice_detail.py#L5-L9) `<module>`; [c_form.json L118–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.json#L118-L154) `<module>`; [c_form_invoice_detail.json L65–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form_invoice_detail/c_form_invoice_detail.json#L65-L75) `<module>`

---

<a id="i-rest-038"></a>

### I-REST-038 · Invoice grid metadata

`data-model` · trigger `called-by:document metadata` · applies to C-Form Invoice Detail · India-specific · confidence high

Use an editable child grid, newest creation first. The Sales Invoice link `invoice_no` is editable. Its date, Territory link, net and grand totals are read-only, with currency taken from the company default. All fields appear in the grid and none is mandatory or conditionally displayed. There is no independent submission flow.

**Evidence** [c_form_invoice_detail.py L5–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form_invoice_detail/c_form_invoice_detail.py#L5-L9) `<module>`; [c_form_invoice_detail.json L1–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form_invoice_detail/c_form_invoice_detail.json#L1-L76) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-039"></a>

### I-REST-039 · Constrain invoice choices

`defaulting` · trigger `client` · applies to C-Form, C-Form Invoice Detail · India-specific · confidence medium

During setup restrict invoice choices to submitted records matching the current customer and company, with `c_form_applicable` equal to Yes and `c_form_no` equal to empty text. Attach a country-equals-India query to state even though it is a Data field.

**Conditions**

- The invoice or state selector requests suggestions.

**Open questions**

- Does the state data control actually consume a link query?

**Evidence** [c_form.js L7–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.js#L7-L29) `<module>`; [c_form.json L83–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.json#L83-L86) `<module>`

---

<a id="i-rest-040"></a>

### I-REST-040 · Fill a selected invoice row

`defaulting` · trigger `client` · applies to C-Form Invoice Detail · India-specific · confidence high

On changing the invoice link, request `get_invoice_details` for a nonempty value and assign the response fields to that child row. Clearing the link does not clear its amounts or date in this handler.

**Conditions**

- The changed row has a truthy `invoice_no`.

**Porting notes**

- A slower earlier response can overwrite later selections.

**Evidence** [c_form.js L31–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.js#L31-L43) `<module>`

---

<a id="i-rest-041"></a>

### I-REST-041 · Read company-currency amounts

`permission` · trigger `api:india_compliance.vat_india.doctype.c_form.c_form.CForm.get_invoice_details` · applies to C-Form, Sales Invoice · India-specific · confidence high

Return nothing for an empty invoice number. Otherwise load the named Sales Invoice, check read access and return posting date as invoice date, territory and `base_net_total` and `base_grand_total` as the row's net and grand totals. Do not filter by status, customer or company in this lookup.

**Conditions**

- The caller supplies a nonempty invoice identifier.

**Refused when**

- Deny access if the caller may not read the loaded invoice. A missing invoice fails during document loading.

**Evidence** [c_form.py L87–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L87-L102) `CForm.get_invoice_details`; [document.py L650–654](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L650-L654) `Document.check_permission`

---

<a id="i-rest-042"></a>

### I-REST-042 · Check submitted invoice eligibility

`validation` · trigger `validate` · applies to C-Form, Sales Invoice · India-specific · confidence medium

Walk child rows in table order and skip blank invoice numbers. For each other row read applicability and current tag by Sales Invoice name with `docstatus` equal to one. A returned row must have `c_form_applicable` exactly Yes. There is no server comparison here to customer, company, quarter or invoice amount.

**Conditions**

- The invoice number is nonempty and the submitted query finds a row.
- The check runs on every save of the C-Form, including the save made at submission.

**Refused when**

- Reject any other applicability value and identify the ineligible invoice.

**Edge cases**

- No definition of the Sales Invoice fields `c_form_applicable` or `c_form_no` was found in this application or in ERPNext apart from this module; on a site without those columns the query fails for any row that names an invoice.

**Open questions**

- Where are the required Sales Invoice columns `c_form_applicable` and `c_form_no` provisioned in this deployment?

**Evidence** [c_form.py L12–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L12-L25) `CForm.validate`

---

<a id="i-rest-043"></a>

### I-REST-043 · Prevent conflicting tags

`validation` · trigger `validate` · applies to C-Form, Sales Invoice · India-specific · confidence high

For a nonblank invoice passing [I-REST-042](/kb/rules/i-rest-1/#i-rest-042), compare its stored tag to the current document name, independently of the printed form number. Empty and matching tags pass. Repeated references within the same form are not rejected here.

**Conditions**

- The submitted invoice exists and passed the eligibility check.

**Refused when**

- If the tag is truthy and differs from the form name, identify the invoice and previous form and require detachment there first.

**Porting notes**

- The query does not lock the invoice through submission.

**Evidence** [c_form.py L16–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L16-L22) `CForm.validate`; [c_form.py L27–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L27-L32) `CForm.validate`

---

<a id="i-rest-044"></a>

### I-REST-044 · Require a submitted match

`validation` · trigger `validate` · applies to C-Form, Sales Invoice · India-specific · confidence high

A supplied invoice number must resolve to a Sales Invoice of status one. A blank row bypasses this lookup and a draft, cancelled or missing record yields no submitted match.

**Conditions**

- A nonempty invoice link returns no submitted row.

**Refused when**

- Reject the row, identifying its index and invoice and asking for a valid replacement.

**Evidence** [c_form.py L16–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L16-L22) `CForm.validate`; [c_form.py L34–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L34-L38) `CForm.validate`

---

<a id="i-rest-045"></a>

### I-REST-045 · Sum child grand totals

`calculation` · trigger `on_update` · applies to C-Form · India-specific · confidence medium

On update compute `total_invoiced_amount` in company currency from every row's `grand_total`. Strip commas in strings and parse as floating point, using zero for null or conversion failure. Include negative, duplicate and unlinked rows and use zero for an empty table. Request a database write without an explicit rounding precision or a comparison to the declared amount. No definition of a method named `set` was found on the framework database class of this version, nor an alias for it; if none exists at run time the call raises, the save that triggered it fails and is rolled back, and no total is stored.

**Porting notes**

- Compute and store the total as part of the save; the intended behaviour is the sum, while the call as written appears unable to run.

**Open questions**

- The controller calls the database method `set`. Is it available at runtime in this framework version?

**Formula**

Total invoiced amount = sum of all parsed child grand totals.

**Evidence** [c_form.py L41–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L41-L43) `CForm.on_update`; [c_form.py L83–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L83-L85) `CForm.set_total_invoiced_amount`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [c_form.json L98–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.json#L98-L104) `<module>`; [c_form_invoice_detail.json L53–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form_invoice_detail/c_form_invoice_detail.json#L53-L62) `<module>`; [database.py L958–970](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L958-L970) `Database.set_value`

---

<a id="i-rest-046"></a>

### I-REST-046 · Require a row at submission

`validation` · trigger `on_submit` · applies to C-Form · India-specific · confidence high

Build the invoice list from every child row. The submission check tests list length only, so even one row with no invoice number passes it.

**Conditions**

- Submission calls the linking routine with an empty child table.

**Refused when**

- Stop submission and require an invoice row.

**Evidence** [c_form.py L45–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L45-L46) `CForm.on_submit`; [c_form.py L59–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L59-L61) `CForm.set_cform_in_sales_invoices`; [c_form.py L80–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L80-L81) `CForm.set_cform_in_sales_invoices`

---

<a id="i-rest-047"></a>

### I-REST-047 · Attach and release invoice references

`state` · trigger `on_submit` · applies to C-Form, Sales Invoice · India-specific · confidence high

With a nonempty child list, directly set `c_form_no` to this form's internal name and `modified` to its modification time for every Sales Invoice whose name occurs in the list. Then clear the reference to null and copy the same timestamp on invoices outside the list whose tag, treating null as empty, equals this name. Neither update repeats status or ownership checks.

**Conditions**

- The submitted form has at least one child row.

**Porting notes**

- The two set updates bypass individual saves. Null members of a SQL exclusion list can suppress cleanup.

**Evidence** [c_form.py L45–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L45-L46) `CForm.on_submit`; [c_form.py L59–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L59-L79) `CForm.set_cform_in_sales_invoices`

---

<a id="i-rest-048"></a>

### I-REST-048 · Release all matching tags

`state` · trigger `before_cancel` · applies to C-Form, Sales Invoice · India-specific · confidence high

Before cancellation clear `c_form_no` to null on every Sales Invoice tagged with this form name. Ignore child membership and status, and leave the modification timestamp untouched. Other tags remain unchanged.

**Conditions**

- The stored tag equals the cancelling document name.

**Evidence** [c_form.py L48–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/vat_india/doctype/c_form/c_form.py#L48-L57) `CForm.before_cancel`

---

<a id="i-rest-049"></a>

### I-REST-049 · Reject unsupported bulk fields

`validation` · trigger `called-by:update_docs` · applies to all documents · confidence high

Return an empty list immediately on empty input. Otherwise collect the union of proposed field names across the entire batch before checking permissions or document existence. Require each to resolve to a metadata field even when permission checks are disabled. This excludes standard columns that have no field definition.

**Conditions**

- The document mapping is nonempty.
- In this application the caller is the purchase reconciliation copy action, which writes the reported values onto linked purchase documents through `update_docs`.

**Refused when**

- If any keys fail, abort the whole batch naming the invalid keys in sorted order and the target type.

**Evidence** [change_log_utils.py L89–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L89-L96) `update_docs`; [change_log_utils.py L115–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L115-L129) `update_docs`; [purchase_reconciliation_utils.py L247–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L247-L268) `_apply_changes`

**Tests cited** `TestUpdateDocs.test_is_blocked_for_a_field_that_is_not_the_callers_to_set`

---

<a id="i-rest-050"></a>

### I-REST-050 · Check batch write rights

`permission` · trigger `called-by:validate_update_access` · applies to all documents · confidence high

When `check_permission` is true, as by default, first require write access to the document type. Administrator then bypasses the field check. For others subtract metadata fields permitted for writing from the requested set. An empty difference passes. There is no check of individual document permissions in this helper.

**Conditions**

- A nonempty batch has valid metadata fields and permission checking is enabled, or a caller invokes the guard directly.
- The purchase reconciliation copy action also calls `validate_update_access` directly for every document type before it reads or writes anything further.

**Refused when**

- Reject a user without type write permission with an access denial.
- Reject restricted fields with a permission error naming their labels in sorted field-name order and the type.

**Evidence** [change_log_utils.py L65–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L65-L86) `validate_update_access`; [change_log_utils.py L89–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L89-L96) `update_docs`; [change_log_utils.py L128–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L128-L129) `update_docs`; [purchase_reconciliation_utils.py L161–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L161-L167) `<module>`

**Tests cited** `TestUpdateDocs.test_is_blocked_without_write_access`

---

<a id="i-rest-051"></a>

### I-REST-051 · Compare stored and proposed values

`calculation` · trigger `called-by:update_docs` · applies to all documents · confidence high

Fetch all named rows with name and union fields, keyed by name. In input order skip missing records. Compare each stored and proposed value after the same type cast. Retain only differing fields with their original proposed values. Ignore records with no differences and return an empty list if none remain.

**Conditions**

- A nonempty batch has passed [I-REST-049](/kb/rules/i-rest-1/#i-rest-049) and any required access check.

**Steps**

1. Currency, Float and Percent remove string commas and parse as floats without rounding, defaulting to zero.
2. Int and Check recognize case-insensitive true or one and false or zero, otherwise convert to integer directly or through a truncated float, defaulting to zero.
3. Data, Text, Small Text, Long Text, Text Editor, Select, Link and Dynamic Link use Unicode strings, and a missing value becomes empty text. A stored missing value and a proposed empty string therefore compare equal, so nothing is written and no history is recorded for that field.
4. Date and Datetime parse truthy inputs and otherwise use the first day of year one at midnight where applicable. Time compares elapsed time including microseconds, with false input at midnight and parsing failures returning null. Other values pass through.

**Formula**

Retain a field when its two normalized values differ.

**Evidence** [change_log_utils.py L131–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L131-L162) `update_docs`; [data.py L1062–1108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1062-L1108) `cast`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1213–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1239) `cstr`; [data.py L202–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L202-L218) `get_timedelta`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`

**Tests cited** `TestUpdateDocs.test_updates_documents_and_records_a_version_each`, `TestUpdateDocs.test_writes_nothing_where_the_value_already_matches`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-rest-052"></a>

### I-REST-052 · Write a batch with shared attribution

`state` · trigger `called-by:update_docs` · applies to all documents · confidence high

Capture the session user and current time once after reading. Bulk-write only changed fields from [I-REST-051](/kb/rules/i-rest-1/#i-rest-051) with the shared modifier and timestamp. Clear each changed document's cache, then unless `ignore_version` is true send old rows and changed values with the optional updater reference and the same attribution to [I-REST-053](/kb/rules/i-rest-1/#i-rest-053). Return changed names in input order.

**Conditions**

- There is at least one changed document. History is enabled by default.
- The purchase reconciliation caller first leaves out documents that fail its own purchase invoice validation, then calls once per document type with `updater_reference` naming its tool when a tool is given.

**Porting notes**

- The read and write are separate without explicit locking. Callers must supply document-specific validation, lifecycle checks and any additional access policy.

**Evidence** [change_log_utils.py L89–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L89-L113) `update_docs`; [change_log_utils.py L131–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L131-L173) `update_docs`; [purchase_reconciliation_utils.py L247–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L247-L268) `_apply_changes`

**Tests cited** `TestUpdateDocs.test_updates_documents_and_records_a_version_each`, `TestUpdateDocs.test_writes_nothing_where_the_value_already_matches`, `TestUpdateDocs.test_writes_no_version_when_it_is_ignored`, `TestUpdateDocs.test_writes_no_version_for_a_doctype_that_does_not_track_changes`

---

<a id="i-rest-053"></a>

### I-REST-053 · Reconstruct bulk history

`state` · trigger `called-by:add_versions_in_bulk` · applies to Version · confidence high

Default a false user to the session user and a false timestamp to now. For each type, name, old map and new map skip untracked types. Reconstruct both records from type, name and old values, overlaying the new values only on the second and attaching `updater_reference` there. Skip an empty difference. For every other difference record reference type, name and compact JSON with any session impersonator and audit user, generate a string UUID version seven, assign matching creation and modification times and owner and modifier. Bulk insert only if records remain, ignoring duplicates.

**Conditions**

- A type tracks changes and [I-REST-054](/kb/rules/i-rest-1/#i-rest-054) finds a difference. Callers can supply writes already made outside the document API.

**Settings**

- Document metadata `track_changes` gates history independently of audit protection.

**Evidence** [change_log_utils.py L10–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L10-L62) `add_versions_in_bulk`; [version.py L37–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L37-L57) `Version.set_diff`

**Tests cited** `TestUpdateDocs.test_updates_documents_and_records_a_version_each`, `TestUpdateDocs.test_writes_no_version_for_a_doctype_that_does_not_track_changes`, `TestUpdateDocs.test_records_a_version_for_a_write_made_elsewhere`

---

<a id="i-rest-054"></a>

### I-REST-054 · Determine a recordable difference

`calculation` · trigger `called-by:add_versions_in_bulk` · applies to Version · confidence high

Compare metadata fields excluding virtual and non-value fields except tables. Normalize links as strings and a new empty date/time string against a null old value to null. For unequal scalars format truthy values using field display formats except Markdown Editor, Text Editor, Code and HTML Editor. Keep differences surviving formatting, substituting stored title values for links configured to show a distinct title, with empty fallback for missing matches. Include changed parent name and status, plus import and updater context. Return no difference if no scalar, addition, removal or row change remains.

**Conditions**

- Tracking is on and the caller has supplied old and updated records.

**Steps**

1. Index old child rows by name. Match new children by name, or by `_amended_from` when the parent amends the old record.
2. Record unmatched new rows as additions, matching child changes recursively with zero-based position and new name, and unmatched old rows as removals.

**Formula**

Record history if any of the four difference lists is nonempty.

**Evidence** [change_log_utils.py L36–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L36-L46) `add_versions_in_bulk`; [version.py L8–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L8-L12) `<module>`; [version.py L102–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L102-L225) `get_diff`

**Tests cited** `TestUpdateDocs.test_updates_documents_and_records_a_version_each`, `TestUpdateDocs.test_records_a_version_for_a_write_made_elsewhere`

---

<a id="i-rest-055"></a>

### I-REST-055 · Compose an optional change comment

`integration` · trigger `called-by:update_vehicle_info` · applies to all documents · confidence high

Compare the union of old and new keys, restricting it to supplied label keys only if the label map is nonempty. Missing values count as null. Convert truthy designated dates to year-month-day strings before skipping equal pairs. Return null if none differ. Otherwise return HTML with the supplied prefix or a localized update attribution containing the bold supplied user or current full name, a period and two breaks, followed by a bordered table of field, old and new values.

**Conditions**

- The caller is the e-Waybill vehicle information update, which restricts the comparison to vehicle number, LR number, LR date, mode of transport, GST vehicle type, place of change and state, formats `lr_date` as a date and supplies its own heading.

**Steps**

1. Use supplied labels or title-case the field name with underscores replaced by spaces. Translate and bold labels.
2. Render null with an empty-value marker and stringify other values, escaping both display values as HTML.

**Edge cases**

- The caller sets the old values of `place_of_change` and `state` to a hyphen, so any entered value for them is reported as a change.
- Values other than the listed date fields are compared as they are, so a missing value and an empty text count as a change.
- A custom heading that contains the user placeholder has it replaced by the bold user name.

**Porting notes**

- Union traversal gives no stable row order. Prefix and labels do not use the value escaping path.

**Evidence** [change_log_utils.py L176–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L176-L261) `create_change_log_comment`; [data.py L675–679](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L675-L679) `get_date_str`; [e_waybill.py L448–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L448-L456) `update_vehicle_info`; [e_waybill.py L475–493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L475-L493) `update_vehicle_info`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-056"></a>

### I-REST-056 · Synchronize field definitions

`automation` · trigger `called-by:make_custom_fields` · applies to Custom Field · confidence high

Bind a module when constructing a field creator and overwrite the module in every supplied definition in place. Forward all arguments. Normalize a single field mapping or type string to one element. Index existing custom fields for all target types by type and name. Create missing fields as Administrator, tolerating duplicates, and by default save existing fields only if applying the definition changes them. Refresh the index after writes, clear caches and synchronize schema per changed type, and clear the creation flag even on failure. A field that does not exist yet is inserted through the single-field routine, which starts from permission level 0, field type Data, not hidden and system generated before applying the definition, and derives a missing field name from the label.

**Conditions**

- Field creators are bound for the modules GST India, Income Tax India and Audit Trail; no creator in these sites is bound for VAT India.

**Settings**

- Validation is normally active. The wizard forces `ignore_validate` and callers may request it. Disabling `update` leaves existing fields alone.

**Evidence** [custom_fields.py L80–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L80-L88) `make_custom_fields`; [custom_fields.py L91–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L91-L92) `get_custom_fields_creator`; [custom_field.py L326–392](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L326-L392) `create_custom_fields`; [custom_field.py L395–405](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L395-L405) `get_existing_custom_fields`; [custom_field.py L305–323](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L305-L323) `create_custom_field`; [__init__.py L31–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L31-L31) `<module>`; [setup.py L4–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/setup.py#L4-L4) `<module>`; [setup.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/setup.py#L10-L10) `<module>`

---

<a id="i-rest-057"></a>

### I-REST-057 · Toggle metadata visibility

`state` · trigger `called-by:GSTSettings.update_custom_fields, after_install, called-by:post-install patches` · applies to Custom Field · confidence high

Normalize each single type string and field dictionary to collections. For each target type directly set `hidden` to zero for show and one otherwise on matching field names, then clear that type's cache even if no match exists. The write goes straight to the database (no save hooks) and by default also updates the modification timestamp.

**Conditions**

- GST Settings calls it when `enable_e_waybill`, `enable_e_invoice` or `enable_reverse_charge_in_sales` changes, showing the matching field set when the option is on and hiding it when off. Installation hides the e-Invoice and sales reverse charge fields. Post-install patches show the sales reverse charge fields or the e-Invoice fields when existing data or old settings call for them.

**Evidence** [custom_fields.py L7–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L7-L35) `toggle_custom_fields`; [gst_settings.py L255–262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L255-L262) `GSTSettings.update_custom_fields`; [__init__.py L258–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L258-L259) `set_default_gst_settings`; [set_default_gst_settings.py L52–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/set_default_gst_settings.py#L52-L53) `<module>`; [migrate_e_invoice_settings_to_gst_settings.py L39–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/migrate_e_invoice_settings_to_gst_settings.py#L39-L40) `<module>`; [database.py L958–970](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L958-L970) `Database.set_value`

---

<a id="i-rest-058"></a>

### I-REST-058 · Remove obsolete field combinations

`state` · trigger `called-by:post-install and version migration patches` · applies to Custom Field · confidence high

Treat individual field and type strings as singleton collections. Delete every Custom Field whose field name and target type are both in their respective sets. This routine does not explicitly clear metadata caches. The deletion is a direct delete query that runs no document hooks, so the call itself does not drop the database column or its stored values.

**Conditions**

- Patches call it to remove fields that were retired or renamed.

**Evidence** [custom_fields.py L38–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L38-L51) `delete_old_fields`; [remove_old_fields.py L4–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/remove_old_fields.py#L4-L20) `execute`; [database.py L1505–1519](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1505-L1519) `Database.delete`

---

<a id="i-rest-059"></a>

### I-REST-059 · Delete mapped fields

`state` · trigger `called-by:before_uninstall, called-by:before_app_uninstall, called-by:post-install patches` · applies to Custom Field · confidence high

For each mapping entry normalize a single field dictionary or type name into a collection. For each selected type delete the named Custom Field records and clear the type cache. No module predicate restricts deletion. The deletion is a direct delete query that runs no document hooks.

**Conditions**

- Used by GST and Income Tax uninstall, by removal of the fields of a departing companion app and of accounting dimension fields, and by patches that retire fields.

**Evidence** [custom_fields.py L54–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L54-L77) `delete_custom_fields`; [uninstall.py L14–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L14-L21) `before_uninstall`; [uninstall.py L52–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L52-L59) `delete_accounting_dimension_fields`; [uninstall.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/uninstall.py#L5-L6) `before_uninstall`; [improve_item_tax_template.py L65–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/improve_item_tax_template.py#L65-L65) `<module>`; [database.py L1505–1519](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1505-L1519) `Database.delete`

---

<a id="i-rest-060"></a>

### I-REST-060 · Initialize the application

`automation` · trigger `after_install` · applies to Installed Application · India-specific · confidence high

Run audit fixtures first including [I-REST-006](/kb/rules/i-rest-1/#i-rest-006), then create Income Tax India fields with validation bypassed, then initialize GST. Only after GST setup apply the account-page rule and run the post-install sequence. Report success only after all steps complete.

**Refused when**

- On any exception stop, advise retry or issue reporting and rethrow the exception.

**Porting notes**

- There is no compensating cleanup in this hook.

**Evidence** [hooks.py L29–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L29-L37) `<module>`; [install.py L1–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L1-L12) `<module>`; [install.py L58–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L58-L83) `after_install`; [setup.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/audit_trail/setup.py#L16-L18) `setup_fixtures`; [setup.py L4–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/setup.py#L4-L12) `<module>`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-061"></a>

### I-REST-061 · Initialize GST integration defaults

`defaulting` · trigger `after_install` · applies to GST Settings · India-specific · confidence high

Create GST fields without validation and apply every accounting dimension to Bill of Entry, its Item, ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item and ISD Tax Item. Hide dimension sections when Accounts Settings disables them. Include default property setters and insert a default India address template and purchase reconciliation email if missing. Write GST defaults, hide electronic invoice and sales reverse charge fields, map units, apply account and print defaults, load HSN codes only into an empty table and append the HSN field to item variant settings if absent before saving.

**Steps**

1. Enable HSN breakup, supplier invoice number requirement, HSN validation with minimum six digits, waybills with threshold 50000 and API use. Disable sales reverse charge.
2. Enable waybill fetching, print attachment, automatic waybill and invoice generation, joint generation, invoice detail fetching and retries. Use today for invoice applicability, suppress nil/exempt generation and set reporting limit to 30 days.
3. Enable party autofill with seven archive days, turn status validation off with 30 day refresh, enable automatic reconciliation Tuesday and Friday with inward period two, and retain login through API access expiry.
4. Enable outward return API, unfiled comparison, transaction freeze, ISD expense distribution and automatic recipient invoices.
5. For unit mapping, every entry of `GST_UOMS` whose UOM exists and is not yet in `gst_uom_map` is appended with its GST unit, and each map row is then written directly to the database.

**Settings**

- Developer mode forces `sandbox_mode` on. Accounts Settings `enable_accounting_dimensions` controls dimension visibility.

**Evidence** [install.py L65–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L65-L67) `after_install`; [__init__.py L30–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L30-L88) `<module>`; [__init__.py L100–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L100-L113) `<module>`; [__init__.py L130–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L130-L134) `<module>`; [__init__.py L156–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L156-L160) `<module>`; [__init__.py L201–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L201-L261) `<module>`; [hooks.py L460–467](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L460-L467) `<module>`; [__init__.py L361–374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L361-L374) `map_default_uoms`

---

<a id="i-rest-062"></a>

### I-REST-062 · Set account and print defaults

`defaulting` · trigger `after_install` · applies to Accounts Settings, Print Settings · India-specific · confidence high

Warn when the address tax category source is set and differs from Billing Address. Write zero for `add_taxes_from_item_tax_template` both in Accounts Settings and defaults. If Sales Invoice already has a default print format leave printing alone. Otherwise select Modern style and set GST Tax Invoice as the default via a non-system-generated document property without field validation.

**Conditions**

- The account defaults run during GST installation. Printing changes only if the existing format is false.

**Edge cases**

- The printed warning says the address tax category source is being overridden to Billing Address, but this routine does not write `determine_address_tax_category_from`; the setting stays as it was.

**Evidence** [install.py L65–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L65-L66) `after_install`; [__init__.py L264–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L264-L300) `<module>`; [__init__.py L313–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L313-L333) `<module>`; [__init__.py L264–278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L264-L278) `set_default_accounts_settings`

---

<a id="i-rest-063"></a>

### I-REST-063 · Restrict the account page

`permission` · trigger `called-by:disable_ic_account_page` · applies to Custom Role · India-specific · confidence high

After GST setup insert a Custom Role referencing the india-compliance-account page without assigning roles if a site secret is configured and the page has no such record. Otherwise do not touch the page's roles.

**Conditions**

- Site configuration `ic_api_secret` is truthy and no matching page record exists.

**Settings**

- The site secret enables this installation step.

**Evidence** [install.py L65–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L65-L67) `after_install`; [install.py L100–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L100-L108) `disable_ic_account_page`

---

<a id="i-rest-064"></a>

### I-REST-064 · Run the ordered company patches

`automation` · trigger `called-by:run_post_install_patches` · applies to Company · India-specific · confidence high

Skip the entire sequence unless at least one Company has country India. Set `in_patch` true, invoke each named post-install module's `execute` in order and always reset the flag to false even on failure. A failing module prevents subsequent calls.

**Conditions**

- An Indian company exists after installation setup.

**Steps**

1. Invoke `setup_custom_fields_for_gst`, `set_gst_category`, `update_gst_category`, `add_einvoice_status_field`, `update_tax_category_for_rcm`, `add_company_link_to_einvoice_settings`, `update_state_code_for_daman_and_diu`, `update_gst_accounts`, `set_gst_tax_type`, `update_state_name_to_puducherry`, `rename_import_of_capital_goods`, `update_hsn_code`, `update_company_fixtures`, `set_india_compliance_default_tax_category`, `merge_utgst_account_into_sgst_account`, `remove_consumer_gst_category`, `migrate_e_invoice_settings_to_gst_settings`, `update_reverse_charge_and_export_type`, `update_gstin_and_gst_category`, `update_e_invoice_fields_and_logs`, `set_default_gst_settings`, `update_e_waybill_status`, `remove_deprecated_docs`, `remove_old_fields`, `remove_tax_category_gst_state`, `update_custom_role_for_e_invoice_summary`, `update_company_gstin`, `update_payment_entry_fields`, `update_itc_classification_field`, `update_default_gstr3b_status`, `improve_item_tax_template`, `update_reconciliation_status`, `update_vehicle_no_field_in_purchase_receipt`, `update_gst_treatment_for_taxable_nil_transaction_item`, `update_gst_treatment_for_import_transactions`, `migrate_fields_for_gstr3b`, `set_out_of_scope_of_gst`.

**Porting notes**

- The migration bodies belong to the patches package. Resetting the flag does not restore a previous true value.

**Evidence** [install.py L15–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L15-L55) `<module>`; [install.py L69–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L69-L70) `after_install`; [install.py L86–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L86-L97) `run_post_install_patches`

---

<a id="i-rest-065"></a>

### I-REST-065 · Install companion fields

`automation` · trigger `after_app_install` · applies to Custom Field · India-specific · confidence high

For an app named hrms, education or healthcare create that app's GST India field definitions using [I-REST-056](/kb/rules/i-rest-1/#i-rest-056) with validation disabled. Ignore other names. GST setup also provisions each of these apps already installed.

**Conditions**

- The installed app is one of the three recognized companions.

**Evidence** [hooks.py L33–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L33-L34) `<module>`; [install.py L111–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L111-L119) `after_app_install`; [__init__.py L47–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L47-L73) `<module>`

---

<a id="i-rest-066"></a>

### I-REST-066 · Remove customizations in order

`automation` · trigger `before_uninstall` · applies to Custom Field, Property Setter · India-specific · confidence high

Remove Income Tax India fields via [I-REST-059](/kb/rules/i-rest-1/#i-rest-059), then GST fields including all three companion sets. Delete matching GST property setters including defaults after mapping type and field keys to their stored names. Remove every accounting dimension field from the six hooked types in [I-REST-061](/kb/rules/i-rest-1/#i-rest-061) and save Item Variant Settings without the GST HSN field. No audit teardown is called here.

**Refused when**

- If removal raises, stop, advise retry or reporting and propagate that failure.

**Evidence** [hooks.py L31–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L31-L34) `<module>`; [uninstall.py L3–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/uninstall.py#L3-L32) `before_uninstall`; [uninstall.py L5–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/uninstall.py#L5-L6) `before_uninstall`; [uninstall.py L14–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L14-L65) `<module>`; [__init__.py L30–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L30-L31) `<module>`; [hooks.py L460–467](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L460-L467) `<module>`

---

<a id="i-rest-067"></a>

### I-REST-067 · Remove companion fields

`automation` · trigger `before_app_uninstall` · applies to Custom Field · India-specific · confidence high

Before removal of hrms, education or healthcare delete just the respective custom field map using [I-REST-059](/kb/rules/i-rest-1/#i-rest-059). Unrecognized app names leave fields unchanged.

**Conditions**

- The departing app is one of the three companions.

**Evidence** [hooks.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L34-L34) `<module>`; [uninstall.py L35–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/uninstall.py#L35-L43) `before_app_uninstall`; [uninstall.py L24–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L24-L33) `<module>`

---

<a id="i-rest-068"></a>

### I-REST-068 · Mark setup complete

`permission` · trigger `api:india_compliance.setup_wizard.enable_setup_wizard_complete` · applies to Installed Application · India-specific · confidence high

Require System Manager with the framework's Administrator exemption. Set `is_setup_complete` to one for the installed application identified by `app_name` equal to `india_compliance`, then clear cache.

**Conditions**

- An authorized user calls the endpoint.

**Refused when**

- Other users receive a permission denial before any write.

**Evidence** [setup_wizard.py L19–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L19-L29) `enable_setup_wizard_complete`; [__init__.py L571–586](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L571-L586) `only_for`

---

<a id="i-rest-069"></a>

### I-REST-069 · Skip repeated wizard or augment slides

`defaulting` · trigger `client` · applies to Company · India-specific · confidence high

Load quick entry support. Before loading the wizard, if completed apps include erpnext request [I-REST-068](/kb/rules/i-rest-1/#i-rest-068), clear the toolbar cache on callback and stop. Otherwise retain the first slide load handler then listen for country changes. On the last setup slide preserve the old load handler, apply visibility and bind company GSTIN changes. Show company GSTIN, default rate and audit checkbox only for India ignoring case. A blank country leaves visibility unchanged.

**Conditions**

- The last slide must exist to augment it. Visibility updates only touch matching controls on existing forms.

**Evidence** [hooks.py L43–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L43-L45) `<module>`; [setup_wizard.js L1–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/setup_wizard.js#L1-L59) `<module>`; [setup_wizard.js L102–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/setup_wizard.js#L102-L112) `<module>`

---

<a id="i-rest-070"></a>

### I-REST-070 · Wizard choices and lookup

`defaulting` · trigger `client` · applies to Company · India-specific · confidence high

Insert company GSTIN at zero-based position zero if a live lookup is possible, otherwise at three. Insert the default GST rate at four, offering 0.0, 0.1, 0.25, 1.0, 1.5, 3.0, 5.0, 6.0, 7.5, 12.0, 18.0, 28.0 and 40.0 with 18.0 selected. Append the audit checkbox with a permanence warning. On GSTIN change remove prior highlighting, highlight red and stop on browser validation failure. If live lookup is available request details without throwing and when a business name is returned set company name and fire its input event.

**Conditions**

- The wizard is augmented per [I-REST-069](/kb/rules/i-rest-1/#i-rest-069). Lookup requires valid GSTIN, API enabled with a settings or site secret and sandbox off.

**Settings**

- GST Settings `enable_api` and `sandbox_mode` gate lookup.

**Refused when**

- A missing or wrong-length registration prompts for 15 characters. A pattern or check-digit failure reports invalid registration.

**Evidence** [setup_wizard.js L55–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/setup_wizard.js#L55-L137) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [utils.js L417–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L417-L441) `<module>`

---

<a id="i-rest-071"></a>

### I-REST-071 · Plan first-company setup

`automation` · trigger `setup_wizard_stages` · applies to Company · India-specific · confidence high

If any Company already exists, return no stages. Otherwise return two ordered closing stages with the same parameters and distinct failure notices. First request [I-REST-014](/kb/rules/i-rest-1/#i-rest-014) only when `enable_audit_trail` is truthy, with no country check. Next run company tax setup.

**Conditions**

- There are no companies when constructing the stages.

**Settings**

- The wizard audit checkbox controls only the first task.

**Evidence** [hooks.py L43–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L43-L45) `<module>`; [setup_wizard.py L32–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L32-L61) `get_setup_wizard_stages`; [setup_wizard.py L65–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L65-L67) `configure_audit_trail`

---

<a id="i-rest-072"></a>

### I-REST-072 · Create company tax templates

`defaulting` · trigger `called-by:setup_company_taxes, called-by:create_company_fixtures, api:india_compliance.gst_india.overrides.company.make_default_tax_templates` · applies to Company · India-specific · confidence high

Stop unless country is exactly India and a named Company exists. Before testing GSTIN replace a false `default_gst_rate` with string 18.0. Require Company write access, load the tax defaults and parse the rate to three decimals under [I-REST-073](/kb/rules/i-rest-1/#i-rest-073). Keep the default templates for 18. Otherwise replace each sales and purchase template account rate whose absolute old value equals 18 with the new rate and every other rate with half the new rate rounded again to three decimals. Import adjusted defaults, populate GST accounts and directly store the original chosen or fallback rate on Company.

**Conditions**

- From the setup wizard the tax stage has an existing named Indian company. The GST company fixtures routine also calls `make_default_tax_templates` with the company rate when `in_setup_wizard` is not set, and the method is callable from the browser.

**Steps**

1. Index all enabled India Compliance default Tax Categories by interstate and reverse charge flags, treating absent proposed flags as zero. Reuse matches for proposed defaults by title replacement, retaining other categories for creation.
2. For sales and purchase separately keep only templates whose remapped category is absent from that company's enabled templates with a set category.

**Refused when**

- Deny creation to callers without write rights to that company.

**Edge cases**

- The text zero rate survives the false-value check while numeric zero defaults to 18.0. Failed float parsing yields zero.
- Only the sales and purchase templates are rescaled; the item tax templates keep their shipped rates.
- A tax template whose title already exists for the company is left untouched.
- An existing company account with the same name (or account number) and root type is reused as it is, so its own stored rate is not changed.

**Formula**

Replacement rate = rounded input for full-rate rows, otherwise rounded half of the rounded input.

**Evidence** [setup_wizard.py L70–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L70-L80) `setup_company_taxes`; [setup_wizard.py L127–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L127-L132) `setup_tax_template`; [company.py L145–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L145-L209) `<module>`; [company.py L212–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L212-L235) `<module>`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [company.py L97–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L97-L103) `<module>`; [taxes_setup.py L88–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L88-L131) `from_detailed_data`; [taxes_setup.py L134–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L134-L139) `make_taxes_and_charges_template`; [taxes_setup.py L210–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L210-L232) `get_or_create_account`

---

<a id="i-rest-073"></a>

### I-REST-073 · Apply configured precision

`calculation` · trigger `called-by:setup_tax_template` · applies to Company · India-specific · confidence high

Use the System Settings rounding method when requesting precision. Legacy banker's rounding scales the signed value, rounds to eight decimal places then takes the nearest integer, sending exact halves to even at zero precision and toward positive infinity otherwise, then rescales. Modern banker's rounding scales the absolute value, rounds to 12 places and returns zero for zero. For epsilon below half, treat deviations from half strictly below epsilon as ties to even, otherwise round to nearest even and restore scale and sign. Commercial rounding returns zero for zero and otherwise offsets by one floating spacing away from zero before rounding, except that finite values with spacing at least a quarter step use exact decimal quantization with half away from zero.

**Settings**

- System Settings `rounding_method` falls back to legacy banker's when unset.

**Refused when**

- An unknown rounding method raises an invalid-method error.

**Formula**

Scale = 10 raised to precision. Modern epsilon = 2 raised to (base two logarithm of scaled magnitude minus 52.0).

**Evidence** [setup_wizard.py L127–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L127-L132) `setup_tax_template`; [company.py L212–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L212-L235) `<module>`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="i-rest-074"></a>

### I-REST-074 · Populate GST account groups

`state` · trigger `called-by:setup_tax_template` · applies to GST Settings · India-specific · confidence high

Collect existing central, state and integrated account links across all settings rows. Fetch company accounts by Input Tax and Output Tax names for CGST, SGST and IGST, also considering names suffixed RCM. If none exist warn and skip this settings write. Otherwise process Input, Output, Purchase Reverse Charge and Sales Reverse Charge in that order, using input names for purchases and output names for sales. Append a company row with the three links and type only for complete triples with none already linked. Save even if all groups were skipped, ignoring mandatory fields during installation.

**Conditions**

- Template creation reaches account setup and some default accounts exist. Each triple is tested against the original settings list.

**Evidence** [setup_wizard.py L127–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L127-L132) `setup_tax_template`; [company.py L145–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L145-L151) `<module>`; [company.py L238–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L238-L346) `<module>`

---

<a id="i-rest-075"></a>

### I-REST-075 · Check registration without failing setup

`validation` · trigger `called-by:setup_company_taxes` · applies to Company · India-specific · confidence high

After [I-REST-072](/kb/rules/i-rest-1/#i-rest-072) stop on an initially absent GSTIN. Otherwise validate a trimmed uppercase copy of length 15. Map digits followed by uppercase letters to consecutive indices starting at zero, with unknown symbols at minus one. Over all but the final character multiply alternating by one and two starting at one, and sum each product's floor quotient and nonnegative remainder by alphabet size. Compare the last character to the alphabet element at the modular negative of that sum. Discard the validator's normalized return. Catch validation errors by clearing the parameter and continue to company update, skipping lookup.

**Conditions**

- An existing Indian company and an initially nonempty `company_gstin` reach this step.

**Refused when**

- The validator rejects a length other than 15 and the wizard catches the error.
- A mismatched check character likewise raises a caught validation error.

**Formula**

Expected final index = negative accumulated sum modulo alphabet size.

**Evidence** [setup_wizard.py L70–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L70-L92) `setup_company_taxes`; [__init__.py L379–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L406) `validate_gstin`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `validate_gstin_check_digit`

---

<a id="i-rest-076"></a>

### I-REST-076 · Fetch live or archived registration data

`integration` · trigger `called-by:setup_company_taxes` · applies to Company · India-specific · confidence high

Only after [I-REST-075](/kb/rules/i-rest-1/#i-rest-075) with a remaining GSTIN and live access, request details with `throw_error` false. Require desk access and revalidate the number. If archive days are truthy read one completed Integration Request for the public search URL whose data contains the number and modification is strictly newer than now minus those days. Use the decoded result when available. Missing or malformed output falls through. On a miss return empty while the server-error cache flag is set, otherwise fetch and enqueue a long-queue registration status upsert. Within that fetch block cache provider failures for 60 seconds and log exceptions, clear the last message and return empty.

**Conditions**

- There is a surviving registration, enabled API, a settings or site secret and no sandbox mode.

**Settings**

- GST Settings `enable_api` defaults off in metadata but installation sets it on. Either `api_secret` or site `ic_api_secret` is required. Developer installation sets `sandbox_mode` on, otherwise metadata defaults off. `archive_party_info_days` defaults to seven.

**Refused when**

- A user without desk access is denied before the suppressed-error block.

**Porting notes**

- The archive lookup specifies no explicit ordering.

**Evidence** [setup_wizard.py L82–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L82-L92) `setup_company_taxes`; [setup_wizard.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L123-L124) `can_fetch_gstin_info`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`; [gstin_info.py L52–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L52-L59) `get_gstin_info`; [gstin_info.py L62–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L62-L111) `_get_gstin_info`; [gstin_info.py L114–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L114-L144) `get_archived_gstin_info`; [gst_settings.json L201–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L201-L206) `<module>`; [gst_settings.json L322–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L322-L327) `<module>`; [gst_settings.json L368–375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L368-L375) `<module>`; [__init__.py L211–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L211-L255) `<module>`

---

<a id="i-rest-077"></a>

### I-REST-077 · Derive category and PAN

`state` · trigger `called-by:update_company_info` · applies to Company · India-specific · confidence high

For a company reaching [I-REST-075](/kb/rules/i-rest-1/#i-rest-075)'s update path, prefer the returned GST category. Portal regular and composition become their registered categories, distributor, deductor and collector become corresponding categories, both SEZ variants become SEZ, UN and diplomatic bodies become UIN Holders, nonresident online providers become Overseas and URP becomes Unregistered. On a missing category use Unregistered for no Indian registration. Otherwise test deductor, collector, registered, UIN, online overseas and other overseas formats in order, defaulting to Registered Regular. Assign the parameter GSTIN and category on the cached Company, derive PAN and save.

**Conditions**

- An initially supplied registration went through validation even if it was then cleared.

**Steps**

1. With GSTIN, extract characters at zero-based offsets two through eleven and retain only five uppercase letters, four digits and an uppercase letter, clearing PAN on mismatch.
2. Without GSTIN, leave an absent PAN alone, otherwise uppercase and trim it and require the same shape.

**Refused when**

- Refuse an existing malformed PAN when there is no GSTIN to replace it.

**Evidence** [setup_wizard.py L87–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L87-L92) `setup_company_taxes`; [party.py L67–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L67-L82) `validate_pan`; [__init__.py L453–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L453-L462) `<module>`; [__init__.py L513–551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L513-L551) `guess_gst_category`; [__init__.py L1449–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1449-L1478) `<module>`; [gstin_info.py L27–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L27-L42) `<module>`; [gstin_info.py L92–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L92-L111) `_get_gstin_info`; [setup_wizard.py L95–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L95-L104) `update_company_info`

---

<a id="i-rest-078"></a>

### I-REST-078 · Create a linked permanent address

`state` · trigger `called-by:create_address` · applies to Address · India-specific · confidence high

After saving Company, skip if no permanent address was returned. Otherwise append a Company link to a new Address, assign all permanent address fields and then the returned GSTIN and category, and insert. Only the first address, designated permanent, is used. Set India, title-cased district and state and supplied postal code.

**Conditions**

- Lookup supplied a permanent address and company saving succeeded.

**Steps**

1. Trim whitespace and commas from district, state, postcode, building number, floor, building name, street, location, city, landmark and locality in order. Suppress exact repeats among district, building name, street, location, city, landmark and locality.
2. Join nonempty title-cased building number, floor and building name for the first line and location and city for the second with comma-space separators. Put street first on the second line if the initial first line is longer, else last on the first.
3. Before the second line's location and city, try landmark then locality. Omit empty or already used comma-separated parts ignoring case, adding each candidate group only if the resulting line fits the metadata length or database text limit. Preserve configured abbreviations and uppercase words ending IDC in title casing.

**Evidence** [setup_wizard.py L87–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L87-L92) `setup_company_taxes`; [setup_wizard.py L107–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L107-L120) `create_address`; [gstin_info.py L105–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L105-L111) `_get_gstin_info`; [gstin_info.py L147–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L147-L159) `_get_address`; [gstin_info.py L44–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L44-L47) `<module>`; [gstin_info.py L162–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L162-L214) `_extract_address_lines`; [__init__.py L973–989](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L973-L989) `<module>`; [__init__.py L13–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L13-L13) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-079"></a>

### I-REST-079 · Add identity and finance book fields

`data-model` · trigger `after_install` · applies to Company, Customer, Supplier, Finance Book · India-specific · confidence high

Add nontranslatable PAN data immediately after GSTIN on Company, Customer and Supplier. Make PAN read-only whenever GSTIN is present. Add the `for_income_tax` checkbox after Finance Book name with no explicit default. Its help describes fewer than 180 days, while the actual comparison includes equality as explained in [I-REST-093](/kb/rules/i-rest-1/#i-rest-093).

**Evidence** [custom_fields.py L24–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/custom_fields.py#L24-L50) `<module>`; [setup.py L4–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/setup.py#L4-L12) `<module>`

---

<a id="i-rest-080"></a>

### I-REST-080 · Build withholding options

`defaulting` · trigger `after_install` · applies to Tax Withholding Category · India-specific · confidence high

For each current option in declared order, use the section name followed by a spaced hyphen and code when both are truthy. Otherwise use the name or failing that the code, with absent keys defaulting to empty text. Serialize options as JSON with identical label and stored value and a separate description defaulting to empty text. Legacy sections and entity choices are independently sorted as text, separated by newlines with a leading blank option.

**Evidence** [__init__.py L608–613](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/__init__.py#L608-L613) `get_tds_section_value`; [custom_fields.py L10–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/custom_fields.py#L10-L22) `<module>`; [__init__.py L1–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/__init__.py#L1-L41) `<module>`; [__init__.py L605–605](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/__init__.py#L605-L605) `<module>`

**Tests cited** `TestTaxWithholdingCategory.test_tds_section_options_are_available_in_field_meta`

---

<a id="i-rest-081"></a>

### I-REST-081 · Pair section and entity

`validation` · trigger `after_install` · applies to Tax Withholding Category · India-specific · confidence high

After the transaction threshold switch insert the income tax section, current autocomplete, read-only old autocomplete, column break and entity selector. These value fields are nontranslatable. Entity options after blank are Company, Company Assessee, Individual and No PAN / Invalid PAN. Both current section and entity may be blank together.

**Conditions**

- A populated `entity_type` requires `tds_section` and vice versa.

**Refused when**

- A missing current section when entity is set or missing entity when section is set violates the corresponding mandatory condition.

**Evidence** [custom_fields.py L51–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/custom_fields.py#L51-L92) `<module>`; [__init__.py L605–605](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/__init__.py#L605-L605) `<module>`; [custom_fields.py L10–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/custom_fields.py#L10-L22) `<module>`

**Tests cited** `TestTaxWithholdingCategory.test_tds_section_options_are_available_in_field_meta`

---

<a id="i-rest-082"></a>

### I-REST-082 · Provision Indian company accounts

`automation` · trigger `on_update` · applies to Company, Account · India-specific · confidence high

Run income-tax setup before the GST update hook only with `country_change` set and country exactly India. The company controller resets that flag, sets it for changed country on an existing company and can also set it when no account below cancelled status exists and chart creation is allowed. Resolve an empty direct fixture argument from Global Defaults. Look up one company group named Duties and Taxes. If present insert a non-group Tax account named TDS Payable under it, ignoring permissions, root-company validation, mandatory checks and duplicates. Proceed to category setup even when no parent was found.

**Conditions**

- The update hook requires the country flag and India. The lower-level fixture routine also accepts direct calls.

**Settings**

- Global Defaults `default_company` supplies the fallback. The `ignore_chart_of_accounts` flag prevents the chart-driven activation.

**Evidence** [hooks.py L177–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L177-L184) `<module>`; [company.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L6-L6) `<module>`; [company.py L9–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L9-L13) `make_company_fixtures`; [company.py L16–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L16-L21) `create_company_fixtures`; [company.py L24–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L24-L25) `create_tds_account`; [company.py L699–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L699-L703) `Company.check_country_change`; [company.py L441–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L441-L453) `Company.on_update`; [company.py L349–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L349-L382) `create_default_company_account`

**Tests cited** `TestCompanyOverride.test_tds_payable_account_is_linked_in_tax_withholding_category`

---

<a id="i-rest-083"></a>

### I-REST-083 · Filter prospective rate rows

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

Read the current `tds_details` JSON in file order. For each rule keep every rate whose parsed end date is today or later, including future starts, preserving input order. A false date value resolves to today, while the key is accessed directly. Drop categories with no remaining rate. Construct a category containing the supplied accounts, retained rates, name, category name, current section, entity, rounding and excess-tax flags. Only a missing deduction basis defaults to Net Total. The old section is not copied.

**Conditions**

- A source category has at least one `to_date` on or after the current date.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`

**Tests cited** `TestCompanyOverride.test_tds_payable_account_is_linked_in_tax_withholding_category`

---

<a id="i-rest-084"></a>

### I-REST-084 · Match shared withholding categories

`automation` · trigger `called-by:create_or_update_tax_withholding_category` · applies to Tax Withholding Category · India-specific · confidence high

Fetch one non-group TDS Payable account by company and account name. Supply a single company/account row if both exist, otherwise an empty list. For each prepared category in [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) fetch all category names matching current section and entity, without company, status, explicit order or limit. If none exist insert the prepared document ignoring duplicate and mandatory failures. Otherwise update every match.

**Conditions**

- Fixture setup supplies prospective categories.

**Porting notes**

- Concurrent inserts rely on duplicate handling and do not retry linking after a duplicate.

**Evidence** [company.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L6-L6) `<module>`; [company.py L16–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L16-L21) `create_company_fixtures`; [company.py L28–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L28-L56) `create_or_update_tax_withholding_category`

**Tests cited** `TestCompanyOverride.test_tds_payable_account_is_linked_in_tax_withholding_category`

---

<a id="i-rest-085"></a>

### I-REST-085 · Extend company links without replacement

`state` · trigger `called-by:update_existing_tax_withholding_category` · applies to Tax Withholding Category · India-specific · confidence high

Load each matching category by name. If any account row already belongs to the company, preserve it even if the account differs. Otherwise extend the existing collection with the proposed rows only if available. Keep all other companies' rows.

**Conditions**

- A shared section and entity match exists. Appending requires both a missing company and available proposed links.

**Evidence** [company.py L54–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L54-L56) `create_or_update_tax_withholding_category`; [company.py L59–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L59-L71) `update_existing_tax_withholding_category`

**Tests cited** `TestCompanyOverride.test_tds_payable_account_is_linked_in_tax_withholding_category`

---

<a id="i-rest-086"></a>

### I-REST-086 · Append later rates and isolate save failures

`state` · trigger `called-by:update_existing_tax_withholding_category` · applies to Tax Withholding Category · India-specific · confidence high

Find the latest parsed end date across existing rates, treating a false date as today. Append proposed rows in order unless their start is strictly earlier than that maximum. Accept equality and accept all rows when there is no existing maximum. Never advance the comparison date during this batch. Save even without changes and ignore mandatory fields.

**Conditions**

- A category already matches [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) and the proposed rates survived [I-REST-083](/kb/rules/i-rest-1/#i-rest-083).

**Refused when**

- If saving fails validation, log the traceback against the category and continue. Other failures propagate.

**Edge cases**

- An equal start and end boundary can reach downstream overlap checks. This routine does not replace existing header values.

**Evidence** [company.py L59–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L59-L60) `update_existing_tax_withholding_category`; [company.py L72–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L72-L99) `update_existing_tax_withholding_category`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`

**Tests cited** `TestCompanyOverride.test_tds_payable_account_is_linked_in_tax_withholding_category`

---

<a id="i-rest-087"></a>

### I-REST-087 · Dispatch the three regional overrides

`integration` · trigger `called-by:allow_regional` · applies to Asset, Tax Withholding Category · India-specific · confidence high

When ERPNext dispatches depreciation amount, disposal cancellation or withholding party identification, look up the region using the flagged company's cached country if present, else the country flag then System Settings country. Resolve the original module and function name against the region hooks. Invoke the final matching override with the same arguments, or retain the original function when absent.

**Conditions**

- These India replacements require India as the selected region and precedence over any competing override.

**Settings**

- System Settings `country` supplies the last fallback.

**Evidence** [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L407–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L407-L417) `<module>`; [__init__.py L121–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L134) `get_region`; [__init__.py L136–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L136-L155) `allow_regional`

---

<a id="i-rest-088"></a>

### I-REST-088 · Use PAN for withholding

`defaulting` · trigger `called-by:get_tax_id_for_party` · applies to Supplier, Customer, Tax Withholding Entry · India-specific · confidence high

Under India dispatch read `pan` directly by party type and name only for Supplier and Customer. Return that lookup result unchanged, including an absent value. For every other type return an empty string. The withholding category context uses the result as `tax_id`.

**Conditions**

- [I-REST-087](/kb/rules/i-rest-1/#i-rest-087) selects the regional function.

**Evidence** [tax_withholding_category.py L4–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/tax_withholding_category.py#L4-L9) `get_tax_id_for_party`; [hooks.py L413–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L413-L415) `<module>`; [tax_withholding_category.py L124–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L124-L130) `TaxWithholdingDetails.__init__`; [tax_withholding_category.py L142–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L142-L165) `TaxWithholdingDetails.get`

**Tests cited** `TestTaxWithholdingCategory.test_returns_pan_for_supplier`, `TestTaxWithholdingCategory.test_returns_pan_for_customer`, `TestTaxWithholdingCategory.test_returns_none_for_party_other_than_customer_or_supplier`, `TestTaxWithholdingCategory.test_tds_deducted_and_tax_id_set_as_pan`

---

<a id="i-rest-089"></a>

### I-REST-089 · Share threshold history by identity

`calculation` · trigger `called-by:TaxWithholdingController._is_threshold_crossed_for_category` · applies to Tax Withholding Entry · India-specific · confidence high

Manual threshold override passes immediately. With cumulative checking disabled compare current taxable amount against the single threshold inclusively. Otherwise a zero cumulative threshold or excess-only mode passes immediately. For remaining cases sum submitted taxable amounts by Settled and Under Withheld status for the same company, category, party type and inclusive taxable date interval, matching PAN from [I-REST-088](/kb/rules/i-rest-1/#i-rest-088) if truthy, else party. Positive settled history passes, otherwise compare current amount inclusively against the remaining threshold.

**Conditions**

- The standard historical check requires no override, cumulative checks enabled, nonzero cumulative limit and excess-only off.

**Edge cases**

- Retrieval of individual historical rows still matches party, taking under-withheld rows in the interval and over-withheld rows regardless of date.

**Formula**

Remaining = cumulative limit minus under-withheld sum (default zero), capped by the single threshold unless transaction threshold checking is disabled.

**Evidence** [tax_withholding_category.py L4–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/tax_withholding_category.py#L4-L9) `get_tax_id_for_party`; [tax_withholding_entry.py L652–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L652-L691) `TaxWithholdingController._is_threshold_crossed_for_category`; [tax_withholding_entry.py L707–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L707-L749) `TaxWithholdingController._base_threshold_query`

**Tests cited** `TestTaxWithholdingCategory.test_threshold_considers_entries_for_parties_with_same_pan`

---

<a id="i-rest-090"></a>

### I-REST-090 · Share lower deduction certificates

`calculation` · trigger `called-by:TaxWithholdingDetails.get_ldc_details` · applies to Lower Deduction Certificate, Supplier · India-specific · confidence high

For suppliers with requested categories query certificates for the company and those categories valid on the posting date inclusive. Match PAN from [I-REST-088](/kb/rules/i-rest-1/#i-rest-088) if available, otherwise supplier. For those certificates sum submitted taxable amounts by certificate across Settled and Over Withheld entries for the same company, party type, categories and PAN or fallback party without a date restriction. Overlay certificate name, unused amount and rate onto the category for each nonzero remainder. Other parties and absent certificates supply no overlay.

**Conditions**

- The category set is nonempty, the party is Supplier and a matching certificate has a nonzero remainder.

**Edge cases**

- Negative remainders qualify. Later records replace earlier ones for a category without an explicit sort.

**Formula**

Unused amount = certificate limit minus grouped utilization, defaulting missing utilization to zero.

**Evidence** [tax_withholding_category.py L4–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/tax_withholding_category.py#L4-L9) `get_tax_id_for_party`; [tax_withholding_category.py L136–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L136-L144) `TaxWithholdingDetails.get`; [tax_withholding_category.py L167–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L167-L249) `TaxWithholdingDetails.get_ldc_details`

**Tests cited** `TestTaxWithholdingCategory.test_ldc_applies_for_party_with_same_pan`

---

<a id="i-rest-091"></a>

### I-REST-091 · Select declining balance method

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

The schedule routes Straight Line and Manual elsewhere. For other methods under [I-REST-087](/kb/rules/i-rest-1/#i-rest-087), a missing or unmarked book retains standard depreciation. At each fiscal start change, remember pending depreciation times the book rate divided by 100 as annual amount. Without daily proration multiply by frequency divided by 12 and reuse the previous amount inside the year. With daily proration divide annual amount by inclusive fiscal days and multiply by inclusive scheduled period days. A marked book takes the income-tax path instead.

**Conditions**

- India dispatch applies to a declining method. Standard handling requires a blank book or false income-tax lookup.

**Steps**

1. For standard daily periods move the start date by index minus one frequencies, then add a frequency for the end. For a month-end start advance the lower month end by one day and use the upper month end.
2. Use the company's schedule-date fiscal year, or project the current company year start by the floor of the noninclusive month difference divided by 12 and end one day before its next anniversary.

**Settings**

- Finance Book `for_income_tax` selects regional handling. The row's `daily_prorata_based` selects day weighting.

**Formula**

Standard amount = pending value at fiscal change × rate / 100 × period share.

**Evidence** [asset_depreciation_schedule.py L23–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L23-L32) `get_wdv_or_dd_depr_amount`; [hooks.py L407–409](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L407-L409) `<module>`; [depreciation_methods.py L83–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/depreciation_methods.py#L83-L127) `<module>`; [deppreciation_schedule_controller.py L508–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L508-L543) `<module>`; [deppreciation_schedule_controller.py L355–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L355-L361) `<module>`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_act_rate_is_not_applied_without_an_income_tax_finance_book`, `TestAssetDepreciationByIncomeTaxAct.test_act_rate_is_not_applied_without_an_income_tax_finance_book`

---

<a id="i-rest-092"></a>

### I-REST-092 · Resolve fiscal boundaries for tax

`defaulting` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

For the available-for-use date and separately for disposal, resolve a fiscal year without a company argument. Query enabled years ordered by start descending on a cache miss. Use the first inclusive date match. The first tax-year cutoff is the day following the matched end, while disposal cancellation starts at the matched start.

**Conditions**

- The regional calculation has a tax book, or regional disposal is invoked.

**Refused when**

- A supplied date outside active fiscal years raises a fiscal-year error identifying the date.

**Porting notes**

- The cache is keyed by company. This unscoped lookup can differ from the controller's company-specific year.

**Evidence** [asset_depreciation_schedule.py L35–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L35-L43) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L120–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L120-L125) `cancel_depreciation_entries`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `get_fiscal_year`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`

---

<a id="i-rest-093"></a>

### I-REST-093 · Apply the inclusive half-rate boundary

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

For a marked finance book set `wdv_it_act_applied` true. Count days from availability through the end of that fiscal year inclusive. Use half the row rate for at most 180 days and the full rate for more. This adjustment is local to the first-year amount and does not overwrite the row rate. The flag suppresses ordinary first-row proration for assets without opening accumulated depreciation, leaving the existing-asset branch available.

**Conditions**

- A finance book is supplied and its `for_income_tax` flag is truthy under [I-REST-091](/kb/rules/i-rest-1/#i-rest-091).

**Formula**

Days used = next fiscal start minus available-for-use date. First-year rate = original rate / 2 when days used ≤ 180, otherwise original rate.

**Evidence** [asset_depreciation_schedule.py L23–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L23-L45) `get_wdv_or_dd_depr_amount`; [custom_fields.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/constants/custom_fields.py#L39-L49) `<module>`; [deppreciation_schedule_controller.py L401–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L401-L423) `<module>`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_full_rate_when_put_to_use_for_more_than_180_days`, `TestAssetDepreciationByIncomeTaxAct.test_half_rate_when_put_to_use_for_less_than_180_days`, `TestAssetDepreciationByIncomeTaxAct.test_full_rate_when_put_to_use_for_more_than_180_days`, `TestAssetDepreciationByIncomeTaxAct.test_half_rate_when_put_to_use_for_less_than_180_days`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-094"></a>

### I-REST-094 · Rebuild schedule boundaries

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

Add zero-based row index times integer frequency in months to the finance row depreciation start. If that start ends a month use the target month's last date. For row zero take the day before availability as the previous date. For other rows subtract one frequency from the computed date and reapply month end only for a month-end start. Integer conversion retries through a truncated float and defaults to zero.

**Conditions**

- [I-REST-091](/kb/rules/i-rest-1/#i-rest-091) selects the marked book.

**Formula**

Period days = scheduled date minus previous date.

**Evidence** [asset_depreciation_schedule.py L47–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L47-L66) `get_wdv_or_dd_depr_amount`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_monthly_depreciation_totals_the_annual_rate`

---

<a id="i-rest-095"></a>

### I-REST-095 · Compute annual income-tax depreciation

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

At frequency 12, for a schedule date strictly before the next fiscal start use the asset's net purchase amount and [I-REST-093](/kb/rules/i-rest-1/#i-rest-093)'s rate. On and after the boundary use yearly opening written-down value and the original rate. Only on this latter branch with daily proration multiply by 366 then divide by 365 when the schedule year is divisible by four except centuries not divisible by 400. Parse basis and effective rate as floats after removing commas, defaulting invalid or null inputs to zero at conversion. Do not round within the override.

**Conditions**

- The book qualifies under [I-REST-091](/kb/rules/i-rest-1/#i-rest-091) and frequency equals 12. Leap scaling also requires `daily_prorata_based` and a later-year row.

**Edge cases**

- The earlier halving step operates on the original rate before float coercion.

**Formula**

Annual amount = basis × (applicable percentage / 100) × applicable leap factor.

**Evidence** [asset_depreciation_schedule.py L32–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L32-L45) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L68–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L68-L82) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L113–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L113-L113) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L116–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L116-L117) `is_leap_year`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_full_rate_when_put_to_use_for_more_than_180_days`, `TestAssetDepreciationByIncomeTaxAct.test_half_rate_when_put_to_use_for_less_than_180_days`, `TestAssetDepreciationByIncomeTaxAct.test_yearly_daily_prorata_uses_366_days_in_a_leap_year`, `TestAssetDepreciationByIncomeTaxAct.test_yearly_daily_prorata_uses_366_days_in_a_leap_year`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-096"></a>

### I-REST-096 · Allocate monthly depreciation by days

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

For a monthly marked book with daily proration use [I-REST-094](/kb/rules/i-rest-1/#i-rest-094)'s elapsed days divided by first-year days in use before the cutoff and by 365 from the cutoff onward, even for leap years. Apply this fraction to net purchase amount at the adjusted percentage before the cutoff or yearly opening written-down value at the original percentage thereafter. Strip commas and treat missing or unparseable basis and rate as zero at float conversion. No intermediate rounding is requested.

**Conditions**

- [I-REST-091](/kb/rules/i-rest-1/#i-rest-091) selects the tax book, frequency equals one and `daily_prorata_based` is true.

**Formula**

Amount = basis × (percentage / 100) × (elapsed days / applicable day denominator).

**Evidence** [asset_depreciation_schedule.py L35–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L35-L45) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L83–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L83-L87) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L98–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L98-L109) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L113–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L113-L113) `get_wdv_or_dd_depr_amount`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_monthly_depreciation_totals_the_annual_rate`

---

<a id="i-rest-097"></a>

### I-REST-097 · Allocate monthly depreciation evenly

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

With monthly frequency and no daily proration, count calendar months from availability through its fiscal year end inclusive. Before the cutoff take that count's reciprocal times net purchase amount at [I-REST-093](/kb/rules/i-rest-1/#i-rest-093)'s percentage. Thereafter take one twelfth of the yearly opening written-down value at the original percentage. Basis and rate conversions strip commas and default null or failed conversions to zero. No intermediate rounding is requested.

**Conditions**

- [I-REST-091](/kb/rules/i-rest-1/#i-rest-091) selects the tax book, frequency equals one and daily proration is false.

**Formula**

First month count = 12 × year difference + end month − start month + 1. Amount = basis × (rate / 100) × (1 / applicable month count).

**Evidence** [asset_depreciation_schedule.py L35–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L35-L45) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L83–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L83-L84) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L88–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L88-L109) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L113–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L113-L113) `get_wdv_or_dd_depr_amount`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_monthly_depreciation_totals_the_annual_rate`, `TestAssetDepreciationByIncomeTaxAct.test_monthly_depreciation_totals_the_annual_rate`

---

<a id="i-rest-098"></a>

### I-REST-098 · Reject other tax-book frequencies

`validation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

Compare the original book frequency directly with one and 12 after date preparation. The integer used for date shifting does not replace the tested field. Other frequencies produce no depreciation result on this path.

**Conditions**

- A marked finance book reaches the frequency dispatch and neither numeric comparison matches.

**Refused when**

- Reject the schedule explaining that tax depreciation supports monthly or annual intervals only.

**Evidence** [asset_depreciation_schedule.py L23–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L23-L32) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L68–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L68-L68) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L83–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L83-L83) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L110–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L110-L113) `get_wdv_or_dd_depr_amount`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_only_monthly_and_yearly_frequency_is_supported`, `TestAssetDepreciationByIncomeTaxAct.test_only_monthly_and_yearly_frequency_is_supported`

---

<a id="i-rest-099"></a>

### I-REST-099 · Carry annual opening value and round schedule rows

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

Start pending and annual opening value at the book's post-depreciation value. Retain consecutive booked rows, resume at the first unbooked row, reuse later booked rows by date and merge unmatched booked rows in date order. Set opening value to pending on the first iteration and whenever the computed month end exceeds the remembered fiscal end, advancing that end by one year. After ordinary first or last row handling round the charge and then pending less that rounded charge to asset net purchase precision under [I-REST-073](/kb/rules/i-rest-1/#i-rest-073). A zero rounded charge ends generation.

**Conditions**

- The controller is generating unskipped rows below the final count. Booked matches bypass calculation and reaching a disposal date uses [I-REST-100](/kb/rules/i-rest-1/#i-rest-100) instead.

**Steps**

1. On a final row off salvage or any row below salvage add pending less expected end value to the charge, round at post-depreciation value precision and skip subsequent generated rows.
2. Append only charges positive at net purchase precision. Accumulate from opening accumulated depreciation and write each running total at its child field precision.

**Formula**

Updated pending = round(previous pending − rounded charge). Salvage correction = updated pending − expected residual.

**Evidence** [asset_depreciation_schedule.py L74–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L74-L76) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L105–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L105-L109) `get_wdv_or_dd_depr_amount`; [deppreciation_schedule_controller.py L39–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L39-L138) `<module>`; [deppreciation_schedule_controller.py L339–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L339-L353) `<module>`; [deppreciation_schedule_controller.py L447–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L447-L461) `<module>`; [deppreciation_schedule_controller.py L500–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L500-L506) `<module>`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_full_rate_when_put_to_use_for_more_than_180_days`, `TestAssetDepreciationByIncomeTaxAct.test_half_rate_when_put_to_use_for_less_than_180_days`, `TestAssetDepreciationByIncomeTaxAct.test_yearly_daily_prorata_uses_366_days_in_a_leap_year`, `TestAssetDepreciationByIncomeTaxAct.test_monthly_depreciation_totals_the_annual_rate`

---

<a id="i-rest-100"></a>

### I-REST-100 · Prorate the disposal row

`calculation` · trigger `called-by:get_wdv_or_dd_depr_amount` · applies to Asset Depreciation Schedule · India-specific · confidence high

After the regional calculation, stop at the first generated schedule date on or after disposal. Start the interval the day after the preceding row, or the day after the theoretical prior schedule date if opening periods exist, else availability. For the final prorated row first apply the final date adjustment, then scale remaining depreciable value by inclusive elapsed days capped at the adjusted period length divided by that length. Otherwise scale the calculated amount by inclusive elapsed days divided by days from one frequency before the original date to that date, preserving month ends. Cap at remaining depreciable value and round to asset net purchase precision. Add a positive row dated on disposal only.

**Conditions**

- The asset calculates depreciation, a disposal date is supplied and the generated date reaches it.

**Formula**

Remaining depreciable value = pending amount − expected residual. Disposal charge = rounded minimum of remaining and prorated amount.

**Evidence** [asset_depreciation_schedule.py L120–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L120-L125) `cancel_depreciation_entries`; [depreciation.py L504–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L504-L514) `depreciate_asset`; [deppreciation_schedule_controller.py L67–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L67-L73) `<module>`; [deppreciation_schedule_controller.py L217–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L217-L240) `<module>`; [deppreciation_schedule_controller.py L372–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L372-L399) `<module>`; [deppreciation_schedule_controller.py L425–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L425-L445) `<module>`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_depreciation_of_the_financial_year_of_disposal_is_cancelled`

---

<a id="i-rest-101"></a>

### I-REST-101 · Book depreciation before disposal reversal

`posting` · trigger `called-by:depreciate_asset` · applies to Asset, Journal Entry · India-specific · confidence high

For a depreciating asset reschedule for disposal, then process each finance book's active schedule through the disposal date. Skip linked or later rows. Use category accounts for the company, falling back on company accumulated and expense accounts for depreciable categories. Save a Depreciation Entry ignoring permissions, dated on the schedule row with company, finance book, optional company series, asset references and asset cost center or company depreciation center. Credit then debit the row amount in account currency. Submit automatically only without a workflow.

**Conditions**

- The asset calculates depreciation, the schedule row is due and there is no journal link.

**Steps**

1. Use asset dimensions on both sides when present, otherwise use the company's mandatory balance sheet defaults on the credit and profit and loss defaults on the debit.
2. Continue through row exceptions, reload the asset and set its status. On success mark posting successful and reload the schedule. Otherwise raise the last posting failure.

**Refused when**

- Missing fixed asset account rejects setup for that category.
- Missing accumulated or expense account after fallback rejects a depreciable category.
- A depreciation account outside Income and Expense is refused.
- A row posting exception is rethrown after processing that schedule.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Depreciation expense for an Expense root, accumulated depreciation for Income | Accumulated depreciation for Expense, depreciation income for Income | Scheduled charge in each account currency | Journal cancellation swaps both sides under I-REST-103. |

**Evidence** [asset_depreciation_schedule.py L120–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L120-L141) `cancel_depreciation_entries`; [depreciation.py L504–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L504-L514) `depreciate_asset`; [depreciation.py L138–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L138-L160) `<module>`; [depreciation.py L195–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L195-L238) `_make_depreciation_entry`; [depreciation.py L241–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L241-L329) `<module>`; [depreciation.py L796–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L796-L839) `get_depreciation_accounts`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_depreciation_of_the_financial_year_of_disposal_is_cancelled`

---

<a id="i-rest-102"></a>

### I-REST-102 · Cancel tax-book entries from disposal year onward

`state` · trigger `called-by:cancel_depreciation_entries` · applies to Asset, Journal Entry · India-specific · confidence high

After disposal rescheduling and booking, reload the depreciating asset. Under India dispatch obtain the disposal fiscal start as in [I-REST-092](/kb/rules/i-rest-1/#i-rest-092) and index all Finance Books by name and income-tax flag. Skip blank and unmarked book rows. For each remaining book load one Active schedule matching asset, finance book and status number below two, with limit one and no explicit order. Traverse its rows and call normal Journal Entry cancellation for each linked row dated on or after the fiscal start. Leave earlier rows, unlinked rows and ordinary books alone.

**Conditions**

- The asset calculates depreciation, the override is selected under [I-REST-087](/kb/rules/i-rest-1/#i-rest-087), the book is marked and the linked row meets the lower date bound.

**Settings**

- Finance Book `for_income_tax` selects books for reversal.

**Edge cases**

- There is no upper date limit, deduplication or journal status check. Missing named book keys and missing schedules have no local fallback.

**Evidence** [hooks.py L410–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L410-L412) `<module>`; [asset_depreciation_schedule.py L120–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L120-L141) `cancel_depreciation_entries`; [depreciation.py L504–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L504-L522) `depreciate_asset`; [asset_depreciation_schedule.py L372–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L372-L380) `get_asset_depr_schedule_doc`; [asset_depreciation_schedule.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L383-L403) `get_asset_depr_schedule_name`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_depreciation_of_the_financial_year_of_disposal_is_cancelled`, `TestAssetDepreciationByIncomeTaxAct.test_depreciation_of_the_financial_year_of_disposal_is_cancelled`

---

<a id="i-rest-103"></a>

### I-REST-103 · Reverse the journal and restore the book

`posting` · trigger `on_cancel` · applies to Journal Entry, Asset · India-specific · confidence high

Normal journal cancellation sends the nonempty ledger map to reversal with outstanding updates for depreciation. Reverse payment-ledger handling and run period, freeze and closing guards. Swap debit and credit separately in company, account and transaction currency. Emit reversals for nonzero company or account amounts. With immutable ledger use cancellation day and active reversal rows. Otherwise mark originals cancelled by names or voucher and mark reversals cancelled on the original posting date.

**Conditions**

- [I-REST-102](/kb/rules/i-rest-1/#i-rest-102) cancels a linked journal. Asset restoration here requires a Depreciation Entry line with an Asset reference, name, Expense root and nonzero debit.

**Steps**

1. Cancel withholding handling and unlink advances. For a depreciating asset clear the first matching active schedule journal link across books and add back the debit to that book, persisting its value.
2. If absent use the journal's matching book or first book. Synchronize asset value. Without depreciation add the debit directly to the asset. Refresh status and booked counts.

**Settings**

- Accounts Settings `enable_immutable_ledger` defaults off.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit account | Original debit account | Original opposite-side amount in each currency | This is the reversal of the linked depreciation journal. |

**Evidence** [asset_depreciation_schedule.py L136–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L136-L141) `cancel_depreciation_entries`; [journal_entry.py L309–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L336) `JournalEntry.on_cancel`; [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L742–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L742-L775) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L485–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L485-L489) `<module>`; [journal_entry.py L549–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L549-L594) `JournalEntry.unlink_asset_reference`

**Tests cited** `TestAssetDepreciationByIncomeTaxAct.test_depreciation_of_the_financial_year_of_disposal_is_cancelled`

---

<a id="i-rest-104"></a>

### I-REST-104 · Withholding report filters

`report` · trigger `client` · applies to Tax Withholding Entry · India-specific · confidence high

Both India reports reuse the corresponding standard filters. Default company from defaults, require dates from one month before today through today, and clear party when changing type. Details allows blank, Supplier or Customer and starts blank. Summary requires Supplier or Customer and starts at Supplier. Restrict dynamic party suggestions to a nonempty withholding category. Both reports request totals and list Purchase User, Accounts Manager, Accounts User and Auditor on Purchase Invoice.

**Conditions**

- The India detail or summary report is opened.

**Refused when**

- If party has a value but type is blank during option lookup, require selection of type first.

**Evidence** [tax_withholding_details_india.js L5–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.js#L5-L7) `<module>`; [tds_computation_summary_india.js L5–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tds_computation_summary_india/tds_computation_summary_india.js#L5-L7) `<module>`; [tax_withholding_details.js L4–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.js#L4-L60) `<module>`; [tds_computation_summary.js L4–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.js#L4-L61) `<module>`; [tax_withholding_details_india.json L1–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.json#L1-L37) `<module>`; [tds_computation_summary_india.json L1–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tds_computation_summary_india/tds_computation_summary_india.json#L1-L37) `<module>`

---

<a id="i-rest-105"></a>

### I-REST-105 · Validate report periods

`validation` · trigger `report:Tax Withholding Details-India` · applies to Tax Withholding Entry · India-specific · confidence high

Both withholding reports require start and end and compare them as datetimes, allowing equality. The summary additionally resolves both dates using [I-REST-092](/kb/rules/i-rest-1/#i-rest-092) and stores the shared fiscal year on the filters. Details has no same-year restriction.

**Conditions**

- The report runs before retrieving data.

**Refused when**

- Reject missing dates and require both bounds.
- Reject a later start than end with a date ordering error.
- In summary reject different fiscal years and explain the mismatch.

**Evidence** [tax_withholding_details_india.py L11–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L11-L17) `<module>`; [tds_computation_summary_india.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tds_computation_summary_india/tds_computation_summary_india.py#L13-L20) `<module>`; [tax_withholding_details.py L21–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L21-L30) `<module>`; [utils.py L23–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L23-L43) `<module>`; [tds_computation_summary.py L24–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L24-L32) `<module>`; [utils.py L86–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L96) `get_fiscal_year`

---

<a id="i-rest-106"></a>

### I-REST-106 · Select withholding events and Indian attributes

`report` · trigger `report:Tax Withholding Details-India` · applies to Tax Withholding Entry · India-specific · confidence high

After date validation query all submitted Tax Withholding Entry rows with withholding date between the bounds inclusively, a nonempty withholding document name after null replacement and status unequal to Duplicate. Add equality filters only for truthy company, party type and party. Left join Tax Withholding Category by name, retaining unmatched entries, selecting its current section, old section and entity. Map taxable amount, tax rate and withheld amount directly to total amount, rate and tax amount. Use taxable document type, name and date for reference and withholding date for transaction date. Treat null tax ID and document types and names as empty strings.

**Conditions**

- The detail or summary report passes [I-REST-105](/kb/rules/i-rest-1/#i-rest-105).

**Evidence** [tax_withholding_details_india.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L12-L17) `TaxWithholdingDetailsIndiaReport.get_entries_query`; [tax_withholding_details_india.py L20–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L20-L40) `TaxWithholdingDetailsIndiaReport.get_india_columns`; [tax_withholding_details.py L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L32-L40) `<module>`; [tax_withholding_details.py L80–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L80-L113) `TaxWithholdingDetailsReport.get_entries_query`; [tds_computation_summary_india.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tds_computation_summary_india/tds_computation_summary_india.py#L13-L20) `<module>`

**Tests cited** `TestTaxWithholdingDetailsIndia.test_additional_column_and_data_in_row`, `TestTdsComputationSummaryIndia.test_additional_column_and_data_in_row`

---

<a id="i-rest-107"></a>

### I-REST-107 · Limit report data to permitted parties

`permission` · trigger `report:Tax Withholding Details-India` · applies to Tax Withholding Entry · India-specific · confidence high

Collect distinct nonempty party names by type from selected entries. For types with read access request a permission-filtered list of matching names. Keep partyless entries and only those named pairs returned. If empty after filtering, return no data without subsequent enrichment.

**Conditions**

- The underlying report has executed its event query.

**Porting notes**

- Party permissions are evaluated separately from the direct event query. No explicit page length is supplied.

**Evidence** [tax_withholding_details_india.py L11–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L11-L17) `<module>`; [tax_withholding_details.py L32–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L32-L60) `<module>`; [tds_computation_summary_india.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tds_computation_summary_india/tds_computation_summary_india.py#L13-L20) `<module>`

---

<a id="i-rest-108"></a>

### I-REST-108 · Enrich and order details

`report` · trigger `report:Tax Withholding Details-India` · applies to Tax Withholding Entry · India-specific · confidence high

Fetch only distinct referenced names per supported type. Merge the event, then taxable document details, then party data, skipping missing lookups. Supplier and Customer supply their respective type and display name. Purchase and Sales Invoices supply transaction grand total and company base total, with bill number and date added for purchases. Payment Entry uses paid amount after tax and base paid amount respectively. Journal Entry uses total debit for both. Sort by category, transaction date then withholding name ascending with false keys treated as empty text.

**Conditions**

- The permission pass leaves entries. Unrecognized reference or party types add no fields.

**Evidence** [tax_withholding_details_india.py L11–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L11-L17) `<module>`; [tax_withholding_details.py L11–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L11-L13) `<module>`; [tax_withholding_details.py L62–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L62-L78) `<module>`; [tax_withholding_details.py L115–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L115-L212) `<module>`

**Tests cited** `TestTaxWithholdingDetailsIndia.test_additional_column_and_data_in_row`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-109"></a>

### I-REST-109 · Insert India detail columns

`report` · trigger `report:Tax Withholding Details-India` · applies to Tax Withholding Entry · India-specific · confidence high

Immediately after category insert Data columns `tds_section`, `old_income_tax_section` and `entity_type` in that order, also exposing these field names as a tuple for summary reuse. Follow with tax ID, party name, party link and party classification, supplier bill number and date, percentage, taxable amount, tax, company total, transaction grand total, reference date, type and number, transaction date and withholding link. Use selected party type for party labels, falling back to Party if the key is absent.

**Evidence** [tax_withholding_details_india.py L20–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L20-L40) `TaxWithholdingDetailsIndiaReport.get_india_columns`; [tax_withholding_details_india.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L43-L44) `TaxWithholdingDetailsIndiaReport.get_india_fieldnames`; [tax_withholding_details_india.py L46–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L46-L49) `TaxWithholdingDetailsIndiaReport.get_columns`; [tax_withholding_details_india.py L52–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L52-L52) `<module>`; [tax_withholding_details.py L214–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L214-L304) `TaxWithholdingDetailsReport.get_columns`

**Tests cited** `TestTaxWithholdingDetailsIndia.test_additional_column_and_data_in_row`

---

<a id="i-rest-110"></a>

### I-REST-110 · Aggregate withholding by party and rate

`report` · trigger `report:TDS Computation Summary-India` · applies to Tax Withholding Entry · India-specific · confidence high

Group enriched ordered detail rows by party type, party, withholding category and rate. Keep first encounter order and first values of tax ID, party identifiers, name, category, party classification, rate and all three India fields. Sum taxable and withheld amounts independently from floating zero, treating false values as zero without further rounding or currency conversion. Display tax ID first, the India columns from [I-REST-109](/kb/rules/i-rest-1/#i-rest-109), then party link and name, category, party classification, percentage and both floating totals.

**Conditions**

- The summary date checks and event selection in [I-REST-105](/kb/rules/i-rest-1/#i-rest-105) through [I-REST-108](/kb/rules/i-rest-1/#i-rest-108) apply.

**Edge cases**

- Neither company nor tax ID is a grouping key.

**Formula**

Group taxable = sum of `total_amount`. Group tax = sum of `tax_amount`.

**Evidence** [tds_computation_summary_india.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tds_computation_summary_india/tds_computation_summary_india.py#L13-L20) `<module>`; [tax_withholding_details_india.py L20–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L20-L40) `TaxWithholdingDetailsIndiaReport.get_india_columns`; [tax_withholding_details_india.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L43-L44) `TaxWithholdingDetailsIndiaReport.get_india_fieldnames`; [tax_withholding_details_india.py L46–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L46-L49) `TaxWithholdingDetailsIndiaReport.get_columns`; [tds_computation_summary.py L10–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L10-L22) `<module>`; [tds_computation_summary.py L34–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L34-L92) `<module>`

**Tests cited** `TestTdsComputationSummaryIndia.test_additional_column_and_data_in_row`

---

<a id="i-rest-111"></a>

### I-REST-111 · Withholding defaults for Premature EPF Withdrawal

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Premature EPF Withdrawal` use section `392(7) - 1004` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L2–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L2-L19) `<module>`; [tds_details.json L20–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L20-L37) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rest-112"></a>

### I-REST-112 · Withholding defaults for Insurance Commission

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Insurance Commission` use section `393(1) [Table: Sl. No. 1(i)] - 1005` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 10 percent. For `Company Assessee` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 20000 and cumulative threshold to 20000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L38–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L38-L55) `<module>`; [tds_details.json L56–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L56-L73) `<module>`; [tds_details.json L74–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L74-L91) `<module>`; [tds_details.json L92–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L92-L109) `<module>`

---

<a id="i-rest-113"></a>

### I-REST-113 · Withholding defaults for Commission / Brokerage

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Commission / Brokerage` use section `393(1) [Table: Sl. No. 1(ii)] - 1006` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 20000 and cumulative threshold to 20000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L110–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L110-L127) `<module>`; [tds_details.json L128–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L128-L145) `<module>`; [tds_details.json L146–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L146-L163) `<module>`

---

<a id="i-rest-114"></a>

### I-REST-114 · Withholding defaults for Rent on Plant / Machinery

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Rent on Plant / Machinery` use section `393(1) [Table: Sl. No. 2(ii).D(a)] - 1008` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 2 percent. For `Company` use 2 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 50000 and cumulative threshold to 600000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L164–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L164-L181) `<module>`; [tds_details.json L182–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L182-L199) `<module>`; [tds_details.json L200–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L200-L217) `<module>`

---

<a id="i-rest-115"></a>

### I-REST-115 · Withholding defaults for Rent on Land / Building / Furniture / Fitting

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Rent on Land / Building / Furniture / Fitting` use section `393(1) [Table: Sl. No. 2(ii).D(b)] - 1009` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 50000 and cumulative threshold to 600000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L218–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L218-L235) `<module>`; [tds_details.json L236–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L236-L253) `<module>`; [tds_details.json L254–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L254-L271) `<module>`

---

<a id="i-rest-116"></a>

### I-REST-116 · Withholding defaults for Payments Under Specified Agreement

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Payments Under Specified Agreement` use section `393(1) [Table: Sl. No. 3(ii)] - 1011` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L272–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L272-L289) `<module>`; [tds_details.json L290–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L290-L307) `<module>`; [tds_details.json L308–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L308-L325) `<module>`

---

<a id="i-rest-117"></a>

### I-REST-117 · Withholding defaults for Compensation on Acquiring Immovable Property

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Compensation on Acquiring Immovable Property` use section `393(1) [Table: Sl. No. 3(iii)] - 1012` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 500000 and cumulative threshold to 500000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L326–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L326-L343) `<module>`; [tds_details.json L344–361](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L344-L361) `<module>`; [tds_details.json L362–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L362-L379) `<module>`

---

<a id="i-rest-118"></a>

### I-REST-118 · Withholding defaults for Income from Mutual Fund Units

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Income from Mutual Fund Units` use section `393(1) [Table: Sl. No. 4(i)] - 1013` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 10000 and cumulative threshold to 10000.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L380–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L380-L397) `<module>`; [tds_details.json L398–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L398-L415) `<module>`; [tds_details.json L416–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L416-L433) `<module>`

---

<a id="i-rest-119"></a>

### I-REST-119 · Withholding defaults for Business Trust - Interest

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Business Trust - Interest` use section `393(1) [Table: Sl. No. 4(ii)] - 1014` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L434–451](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L434-L451) `<module>`; [tds_details.json L452–469](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L452-L469) `<module>`; [tds_details.json L470–487](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L470-L487) `<module>`

---

<a id="i-rest-120"></a>

### I-REST-120 · Withholding defaults for Business Trust - Dividend

`defaulting` · trigger `called-by:get_tds_category_details` · applies to Tax Withholding Category · India-specific · confidence high

For `Business Trust - Dividend` use section `393(1) [Table: Sl. No. 4(ii)] - 1015` with one category per listed entity, naming each by joining the category name and entity with a spaced hyphen. Apply the following rates from 2026-04-01 through 2027-03-31 on Net Total with tax rounding off and excess-only treatment disabled. For `Individual` use 10 percent. For `Company` use 10 percent. For `No PAN / Invalid PAN` use 20 percent. Set the single threshold to 0 and cumulative threshold to 0.

**Conditions**

- [I-REST-083](/kb/rules/i-rest-1/#i-rest-083) retains these rows through the stated end date. [I-REST-084](/kb/rules/i-rest-1/#i-rest-084) through [I-REST-086](/kb/rules/i-rest-1/#i-rest-086) govern existing categories.

**Evidence** [company.py L102–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L102-L126) `get_tds_category_details`; [company.py L129–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/company.py#L129-L139) `get_prospective_tds_rates`; [tds_details.json L488–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L488-L505) `<module>`; [tds_details.json L506–523](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L506-L523) `<module>`; [tds_details.json L524–541](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/data/tds_details.json#L524-L541) `<module>`

**Audit** round 3 (after the re-read): faithful

---
