---
title: "F-PERM-FLOW: rules 244 to 365"
description: "Rule catalogue for Framework permissions, workflow, numeric helpers, trees and recurrence, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Framework permissions, workflow, numeric helpers, trees and recurrence](/kb/framework/f-perm-flow/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-perm-flow-244"></a>

### F-PERM-FLOW-244 · Condition fields must exist

`validation` · trigger `validate` · applies to Document Naming Rule · confidence high

Only when `document_type` changed, every condition field must be one of the fields in the definition of that type.

**Refused when**

- A condition names a field that the type does not have.

**Edge cases**

- Editing conditions without changing the type is not checked, and standard columns that are not defined fields are rejected.

**Evidence** [document_naming_rule.py L45–54](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L45-L54) `DocumentNamingRule.validate_fields_in_conditions`

---

<a id="f-perm-flow-245"></a>

### F-PERM-FLOW-245 · No duplicate naming rules

`validation` · trigger `validate` · applies to Document Naming Rule · confidence high

For an enabled rule (skipped while loading fixtures), no other enabled rule of the same type and same integer `priority` may have exactly the same set of conditions (field, operator, value). Two rules without conditions count as identical.

**Refused when**

- Another rule has the same priority and conditions; the user is given its link.

**Evidence** [document_naming_rule.py L56–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L56-L89) `DocumentNamingRule.validate_duplicate`

---

<a id="f-perm-flow-246"></a>

### F-PERM-FLOW-246 · Selecting the naming rule for a new document

`naming` · trigger `called-by:set_new_name` · applies to all documents · confidence high

When a new document has no name yet, the enabled naming rules of its type are tried in descending `priority` until one sets the name. Log types, type definition records, DefaultValue and Patch Log are never named this way.

**Evidence** [naming.py L237–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L237-L258) `set_naming_from_document_naming_rule`; [naming.py L180–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L180-L193) `set_new_name`; [document_naming_rule.py L91–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L91-L102) `DocumentNamingRule.apply`

---

<a id="f-perm-flow-247"></a>

### F-PERM-FLOW-247 · Applying a naming rule

`naming` · trigger `called-by:set_naming_from_document_naming_rule` · applies to Document Naming Rule · confidence high

If the rule has conditions and the document does not satisfy all of them, the rule does nothing. Otherwise the `prefix` is expanded as a naming series pattern against the document and the name is that prefix followed by the next counter of the prefix, padded to `prefix_digits`.

**Evidence** [document_naming_rule.py L91–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L91-L102) `DocumentNamingRule.apply`; [data.py L2312–2329](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2312-L2329) `evaluate_filters`; [naming.py L411–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L411-L435) `getseries`

---

<a id="f-perm-flow-248"></a>

### F-PERM-FLOW-248 · Types and prefixes offered for series settings

`report` · trigger `api:DocumentNamingSettings.get_transactions_and_prefixes` · applies to Document Naming Settings · confidence high

The transaction types are those the user can read that have a `naming_series` field, standard or custom, sorted. The prefixes are gathered for those types.

**Evidence** [document_naming_settings.py L41–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L41-L45) `DocumentNamingSettings.get_transactions_and_prefixes`; [document_naming_settings.py L47–53](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L47-L53) `DocumentNamingSettings._get_transactions`; [permissions.py L516–517](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L516-L517) `get_doctypes_with_read`

---

<a id="f-perm-flow-249"></a>

### F-PERM-FLOW-249 · Where series templates come from

`report` · trigger `called-by:get_transactions_and_prefixes` · applies to Document Naming Settings · confidence high

Templates are the series options of each type (a missing type is reported and skipped) plus the automatic naming patterns containing a numeric placeholder of other types outside the Core module, without their last dotted part.

**Evidence** [document_naming_settings.py L55–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L55-L82) `DocumentNamingSettings._get_prefixes`

---

<a id="f-perm-flow-250"></a>

### F-PERM-FLOW-250 · Evaluating templates to prefixes

`calculation` · trigger `called-by:DocumentNamingSettings._get_prefixes` · applies to Document Naming Settings · confidence high

The result holds every prefix already stored in the Series counter table plus each template evaluated for today. Templates that still contain a field placeholder are left to the stored data, invalid ones are logged, and the list is sorted.

**Evidence** [document_naming_settings.py L84–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L84-L102) `DocumentNamingSettings._evaluate_and_clean_templates`; [naming.py L88–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L88-L110) `NamingSeries.get_prefix`

---

<a id="f-perm-flow-251"></a>

### F-PERM-FLOW-251 · Reading a list of series options

`defaulting` · trigger `called-by:series settings` · applies to Document Naming Settings · confidence high

A series option text is split into lines, trimmed, and blank lines are dropped.

**Evidence** [document_naming_settings.py L104–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L104-L105) `DocumentNamingSettings.get_options_list`

---

<a id="f-perm-flow-252"></a>

### F-PERM-FLOW-252 · Updating the series list of a type

`automation` · trigger `api:DocumentNamingSettings.update_series` · applies to Document Naming Settings · confidence high

The method requires options when a type is selected, checks that no series is already used elsewhere, and writes the new options to the type.

**Refused when**

- A transaction type is selected but no series is given (raised by the check it calls).

**Evidence** [document_naming_settings.py L108–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L108-L116) `DocumentNamingSettings.update_series`; [document_naming_settings.py L118–120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L118-L120) `DocumentNamingSettings.validate_set_series`

---

<a id="f-perm-flow-253"></a>

### F-PERM-FLOW-253 · Series text is required

`validation` · trigger `called-by:DocumentNamingSettings.update_series` · applies to Document Naming Settings · confidence high

With a `transaction_type` chosen, an empty `naming_series_options` is refused.

**Refused when**

- No series is entered for the chosen type.

**Evidence** [document_naming_settings.py L118–120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L118-L120) `DocumentNamingSettings.validate_set_series`

---

<a id="f-perm-flow-254"></a>

### F-PERM-FLOW-254 · Writing series options as property setters

`posting` · trigger `called-by:DocumentNamingSettings.update_series` · applies to Document Naming Settings · confidence high

Every option is validated. With `user_must_always_select` a blank option is put first. The default is the first option, so it is blank in that case. The field default is cleared, then the options and the default are stored as property setters of the `naming_series` field, the cleaned text is kept, and the type cache is cleared.

**Evidence** [document_naming_settings.py L122–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L122-L143) `DocumentNamingSettings.set_series_options_in_meta`; [document_naming_settings.py L145–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L145-L148) `DocumentNamingSettings.update_naming_series_property_setter`

---

<a id="f-perm-flow-255"></a>

### F-PERM-FLOW-255 · A series may not be used by two types

`validation` · trigger `called-by:DocumentNamingSettings.update_series` · applies to Document Naming Settings · confidence high

All series of other types that have a naming series field are compared after trimming spaces and trailing # characters, and a clash is refused. Each new series is also passed to the general series validation of the selected type: a series that is a plain pattern (not starting with `field:`, `eval:`, `naming_series:` or `format:` and not prompt or hash) is refused when another document type already has an automatic naming pattern that starts with the same text before the first dot followed by a dot.

**Refused when**

- A series is already used by another type; the user is told which.
- The part of the series before the first dot is already used by the automatic naming of another document type; the user is told which.

**Edge cases**

- The selected type is removed from the set of types with a naming series and the removal fails if it is not in that set.
- Series within the new list are not compared with each other.

**Evidence** [document_naming_settings.py L150–171](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L150-L171) `DocumentNamingSettings.check_duplicate`; [doctype.py L1172–1224](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L1172-L1224) `validate_series`

---

<a id="f-perm-flow-256"></a>

### F-PERM-FLOW-256 · Format of a series name

`validation` · trigger `called-by:series validation` · applies to Document Naming Settings · confidence high

A series without a # gets a five digit placeholder appended. It must contain a dot, may contain only the allowed characters, and any # placeholder must be preceded by a dot.

**Refused when**

- The series has no dot.
- The series contains a disallowed character.
- The numeric placeholder is not preceded by a dot.

**Evidence** [document_naming_settings.py L173–174](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L173-L174) `DocumentNamingSettings.validate_series_name`; [naming.py L51–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L51-L56) `NamingSeries.__init__`; [naming.py L58–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L58-L79) `NamingSeries.validate`

---

<a id="f-perm-flow-257"></a>

### F-PERM-FLOW-257 · Current series options of a type

`report` · trigger `api:DocumentNamingSettings.get_options` · applies to Document Naming Settings · confidence high

For the given type, or the selected `transaction_type`, the options of its `naming_series` field are returned; nothing when there is no type or field.

**Evidence** [document_naming_settings.py L177–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L177-L183) `DocumentNamingSettings.get_options`

---

<a id="f-perm-flow-258"></a>

### F-PERM-FLOW-258 · Current counter of a prefix

`report` · trigger `api:DocumentNamingSettings.get_current` · applies to Document Naming Settings · confidence high

When a `prefix` is given, `current_value` is set to the stored counter of its evaluated prefix, read with a row lock, 0 if none.

**Evidence** [document_naming_settings.py L186–190](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L186-L190) `DocumentNamingSettings.get_current`; [naming.py L137–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L137-L139) `NamingSeries.get_current_value`

---

<a id="f-perm-flow-259"></a>

### F-PERM-FLOW-259 · Saving amendment naming rules

`automation` · trigger `api:DocumentNamingSettings.update_amendment_rule` · applies to Document Naming Settings · confidence high

The default amendment naming (`default_amend_naming`) is saved, override records not present in the table are deleted, each row is saved, and a message confirms.

**Evidence** [document_naming_settings.py L193–207](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L193-L207) `DocumentNamingSettings.update_amendment_rule`

---

<a id="f-perm-flow-260"></a>

### F-PERM-FLOW-260 · Resetting a series counter

`posting` · trigger `api:DocumentNamingSettings.update_series_start` · applies to Document Naming Settings · confidence high

A System Manager sets the counter of the chosen `prefix` to `current_value`, creating the counter row if missing, and the old and new values are logged.

**Refused when**

- No prefix is selected.

**Porting notes**

- Setting a counter below issued numbers makes later names collide.

**Evidence** [document_naming_settings.py L210–226](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L210-L226) `DocumentNamingSettings.update_series_start`; [naming.py L126–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L126-L135) `NamingSeries.update_counter`

---

<a id="f-perm-flow-261"></a>

### F-PERM-FLOW-261 · Audit record of a counter change

`data-model` · trigger `called-by:update_series_start` · applies to Document Naming Settings · confidence high

A Version record is inserted against the pseudo type Series, named by the prefix (or a placeholder when empty), holding the old and new counter, ignoring links and permissions.

**Evidence** [document_naming_settings.py L228–235](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L228-L235) `DocumentNamingSettings.create_version_log_for_change`

---

<a id="f-perm-flow-262"></a>

### F-PERM-FLOW-262 · Preview of generated names

`report` · trigger `api:DocumentNamingSettings.preview_series` · applies to Document Naming Settings · confidence high

For the series being tried, three sample names with counters 1 to 3 are generated without touching counters, using the latest document of the selected type for field values. An empty series gives empty text and an error is returned as text.

**Evidence** [document_naming_settings.py L238–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L238-L249) `DocumentNamingSettings.preview_series`; [naming.py L112–124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L112-L124) `NamingSeries.get_preview`; [document_naming_settings.py L251–256](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L251-L256) `DocumentNamingSettings._fetch_last_doc_if_available`

---

<a id="f-perm-flow-263"></a>

### F-PERM-FLOW-263 · Sample document for previews

`defaulting` · trigger `called-by:preview_series` · applies to Document Naming Settings · confidence high

The last created document of the selected `transaction_type` is used; any failure yields none.

**Evidence** [document_naming_settings.py L251–256](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L251-L256) `DocumentNamingSettings._fetch_last_doc_if_available`

---

<a id="f-perm-flow-264"></a>

### F-PERM-FLOW-264 · Standard roles cannot be renamed

`validation` · trigger `before_rename` · applies to Role · confidence high

Administrator, System Manager, Script Manager, All and Guest cannot be renamed.

**Refused when**

- A standard role is being renamed.

**Evidence** [role.py L32–34](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L32-L34) `Role.before_rename`; [role.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L11-L11) `<module>`

---

<a id="f-perm-flow-265"></a>

### F-PERM-FLOW-265 · New role refreshes the Administrator role cache

`automation` · trigger `after_insert` · applies to Role · confidence high

Creating a role removes the cached role list of Administrator.

**Evidence** [role.py L36–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L36-L37) `Role.after_insert`

---

<a id="f-perm-flow-266"></a>

### F-PERM-FLOW-266 · Role validation

`validation` · trigger `validate` · applies to Role · confidence high

A disabled role goes through the disabling steps, otherwise desk properties are adjusted; the home page is validated in both cases. The disabling steps refuse a standard role ([F-PERM-FLOW-267](/kb/rules/f-perm-flow-3/#f-perm-flow-267)).

**Evidence** [role.py L39–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L39-L44) `Role.validate`

---

<a id="f-perm-flow-267"></a>

### F-PERM-FLOW-267 · Disabling a role removes it from all holders

`state` · trigger `validate` · applies to Role, User · confidence high

A standard role cannot be disabled. Disabling any other role deletes every role assignment row of it and clears all caches.

**Refused when**

- A standard role is being disabled.

**Edge cases**

- Enabling the role again does not restore the removed assignments.
- The deletion covers every role assignment row naming the role, whatever record type holds it, and it runs on each save of a disabled role, not only on the save that disables it.

**Evidence** [role.py L46–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L46-L50) `Role.disable_role`; [role.py L64–66](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L64-L66) `Role.remove_roles`; [role.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L11-L11) `<module>`

---

<a id="f-perm-flow-268"></a>

### F-PERM-FLOW-268 · Role home page

`validation` · trigger `validate` · applies to Role · confidence high

During a web request a `home_page` must be a valid path, and a change of it clears the routing cache.

**Refused when**

- During a web request the `home_page` is not a valid path; the user is told the path is not valid.

**Evidence** [role.py L52–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L52-L57) `Role.validate_homepage`; [path_resolver.py L247–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/path_resolver.py#L247-L249) `validate_path`

---

<a id="f-perm-flow-269"></a>

### F-PERM-FLOW-269 · Guest has no desk access

`defaulting` · trigger `validate` · applies to Role · confidence high

For the role named Guest, saving the role forces `desk_access` to 0, so Guest never grants access to the desk.

**Evidence** [role.py L59–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L59-L62) `Role.set_desk_properties`

---

<a id="f-perm-flow-270"></a>

### F-PERM-FLOW-270 · Desk access changes re-evaluate users

`automation` · trigger `on_update` · applies to Role, User · confidence high

Except during installation, when `desk_access` changes, each user holding the role who is not already of the user type implied by the role (System User if desk access, else Website User) has the user type recalculated and is saved if it changed.

**Evidence** [role.py L68–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L68-L73) `Role.on_update`; [role.py L75–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L75-L89) `Role.update_user_type_on_change`; [role.py L155–159](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L155-L159) `get_users`

---

<a id="f-perm-flow-271"></a>

### F-PERM-FLOW-271 · Recalculating a user type

`calculation` · trigger `called-by:Role.update_user_type_on_change` · applies to User · confidence high

A user with a non standard user type keeps it (Administrator and Guest are forced to fixed types, others get that type roles). Otherwise the user is a System User if any held role has desk access, else a Website User.

**Evidence** [user.py L468–479](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user/user.py#L468-L479) `User.set_system_user`; [user.py L496–505](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user/user.py#L496-L505) `User.has_desk_access`; [role.py L75–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L75-L89) `Role.update_user_type_on_change`

---

<a id="f-perm-flow-272"></a>

### F-PERM-FLOW-272 · Copying a role

`permission` · trigger `api:Role.replicate_role` · applies to Role, Custom DocPerm · confidence high

A System Manager can create a new role with the permissions of another. If the name exists, a message is printed and nothing is done. Otherwise the role is created and each effective permission rule of the source role is inserted as a Custom DocPerm for the new role, after custom permissions are set up for that type. Which rules of the source role are effective is decided by [F-PERM-FLOW-366](/kb/rules/f-perm-flow-4/#f-perm-flow-366).

**Refused when**

- The caller does not have the System Manager role; the request is refused.

**Evidence** [role.py L92–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L92-L116) `Role.replicate_role`; [permission_manager.py L80–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/page/permission_manager/permission_manager.py#L80-L112) `get_permissions`; [permissions.py L549–558](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L549-L558) `get_all_perms`; [permissions.py L714–718](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L714-L718) `setup_custom_perms`

---

<a id="f-perm-flow-273"></a>

### F-PERM-FLOW-273 · Users of a role for notifications

`report` · trigger `called-by:Notification recipients` · applies to Role, User · confidence high

When the role is Administrator, the account named Administrator is read directly: the requested field (`email` by default) is returned as a one-item list, or an empty list when the value is blank, and no enabled check is made. For any other role the user records holding the role are listed, with the caller permissions unless these are ignored, and their details are then fetched by the helper that keeps only enabled users other than Guest ([F-PERM-FLOW-274](/kb/rules/f-perm-flow-3/#f-perm-flow-274)).

**Evidence** [role.py L119–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L119-L135) `get_info_based_on_role`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="f-perm-flow-274"></a>

### F-PERM-FLOW-274 · Only enabled users are contacted

`report` · trigger `called-by:get_info_based_on_role` · applies to User · confidence high

From a list of user names, the requested field (email by default) of enabled users other than Guest is returned; an empty list returns nothing.

**Evidence** [role.py L138–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L138-L152) `get_user_info`

---

<a id="f-perm-flow-275"></a>

### F-PERM-FLOW-275 · All holders of a role

`report` · trigger `called-by:Role.update_user_type_on_change and other modules` · applies to Role · confidence high

Returns every user that has a role assignment row for the role, enabled or not.

**Evidence** [role.py L155–159](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L155-L159) `get_users`

---

<a id="f-perm-flow-276"></a>

### F-PERM-FLOW-276 · Role picker

`report` · trigger `api:frappe.core.doctype.role.role.role_query` · applies to Role · confidence high

The search lists roles whose name contains the text, excluding custom roles and the role All, with paging.

**Edge cases**

- Disabled roles are not filtered out. The document type editor uses this search for its role pickers.

**Evidence** [role.py L165–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L165-L178) `role_query`; [doctype.js L39–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.js#L39-L43) `<module>`

---

<a id="f-perm-flow-277"></a>

### F-PERM-FLOW-277 · Derived fields of a queued submission

`data-model` · trigger `called-by:queue processing` · applies to Submission Queue · confidence high

The creation time of the queue record is its `creation` and the requester is its `owner`.

**Evidence** [submission_queue.py L37–38](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L37-L38) `SubmissionQueue.created_at`; [submission_queue.py L41–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L41-L42) `SubmissionQueue.enqueued_by`

---

<a id="f-perm-flow-278"></a>

### F-PERM-FLOW-278 · Referenced document of a queue record

`data-model` · trigger `called-by:queue processing` · applies to Submission Queue · confidence high

The queued document is the object stashed at insert when present, otherwise the document named by `ref_doctype` and `ref_docname`.

**Porting notes**

- The fallback load is evaluated on every access, even when the stashed object exists.

**Evidence** [submission_queue.py L45–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L45-L46) `SubmissionQueue.queued_doc`

---

<a id="f-perm-flow-279"></a>

### F-PERM-FLOW-279 · Purging old queue records

`automation` · trigger `scheduler:log clean up` · applies to Submission Queue · confidence high

Queue records older than the retention days are deleted. The method default is 30 days, while the default registered for Log Settings is 7 days.

**Evidence** [submission_queue.py L49–54](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L49-L54) `SubmissionQueue.clear_old_logs`; [hooks.py L599–606](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L599-L606) `<module>`; [log_settings.py L82–97](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/log_settings/log_settings.py#L82-L97) `LogSettings.clear_logs`; [log_settings.py L66–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/log_settings/log_settings.py#L66-L80) `LogSettings.add_default_logtypes`

---

<a id="f-perm-flow-280"></a>

### F-PERM-FLOW-280 · Inserting a queue record

`state` · trigger `called-by:queue_submission` · applies to Submission Queue · confidence high

A new record gets status Queued, remembers the document and action, and is inserted ignoring permissions.

**Evidence** [submission_queue.py L56–60](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L56-L60) `SubmissionQueue.insert`

---

<a id="f-perm-flow-281"></a>

### F-PERM-FLOW-281 · Locking follows the referenced document

`state` · trigger `called-by:queueing and execution` · applies to Submission Queue · confidence high

Locking or unlocking a queue record locks or unlocks the referenced document.

**Evidence** [submission_queue.py L62–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L62-L63) `SubmissionQueue.lock`; [submission_queue.py L65–66](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L65-L66) `SubmissionQueue.unlock`

---

<a id="f-perm-flow-282"></a>

### F-PERM-FLOW-282 · Queueing the background action

`automation` · trigger `after_insert` · applies to Submission Queue · confidence high

After insert the background submission is queued to run after commit, with a timeout from the system setting `submission_queue_timeout`, 600 seconds if unset.

**Settings**

- System Settings `submission_queue_timeout`: job timeout.

**Evidence** [submission_queue.py L77–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L77-L84) `SubmissionQueue.after_insert`

---

<a id="f-perm-flow-283"></a>

### F-PERM-FLOW-283 · Locking while queued

`automation` · trigger `called-by:SubmissionQueue.after_insert` · applies to Submission Queue · confidence high

Queueing refuses a locked record, then locks the referenced document; the lock is released if the transaction rolls back, and the worker releases it just before running the action. A lock older than three hours is treated as expired.

**Porting notes**

- Uses lock files, not database locks.

**Evidence** [document.py L2215–2242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2215-L2242) `Document.queue_action`; [document.py L2244–2264](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2244-L2264) `Document.lock`; [document.py L3785–3801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3785-L3801) `execute_action`; [submission_queue.py L62–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L62-L63) `SubmissionQueue.lock`; [document.py L275–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L275-L276) `<module>`

---

<a id="f-perm-flow-284"></a>

### F-PERM-FLOW-284 · Recording the job id

`data-model` · trigger `called-by:background_submission` · applies to Submission Queue · confidence high

The background job identifier is stored on the queue record without changing its modification stamp and committed at once.

**Evidence** [submission_queue.py L68–75](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L68-L75) `SubmissionQueue.update_job_id`

---

<a id="f-perm-flow-285"></a>

### F-PERM-FLOW-285 · Running a queued action

`state` · trigger `called-by:background job` · applies to Submission Queue · confidence high

The job records its id, takes the action name in lower case (Update is treated as submit) and calls it on the document. Success gives status Finished and a monitoring entry. An error gives status Failed with the traceback, after which the changes are rolled back. The end time and status are stored and the requester notified.

**Evidence** [submission_queue.py L86–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L86-L110) `SubmissionQueue.background_submission`

---

<a id="f-perm-flow-286"></a>

### F-PERM-FLOW-286 · Notifying the requester

`integration` · trigger `called-by:background_submission` · applies to Submission Queue · confidence high

A failure message links to the queue record, a success message to the document. If at most 60 seconds have passed since queueing, a realtime toast is sent to the requester (red for failure, green for success); otherwise an alert notification is queued to the requester email. The queued alert is recorded only for an enabled user other than Guest, matched by the address as user name or email, who has not switched notifications off; a user without notification settings counts as having them on.

**Evidence** [submission_queue.py L112–151](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L112-L151) `SubmissionQueue.notify`; [notification_log.py L195–201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/notification_log/notification_log.py#L195-L201) `_get_user_ids`; [notification_settings.py L42–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/notification_settings/notification_settings.py#L42-L45) `is_notifications_enabled`

---

<a id="f-perm-flow-287"></a>

### F-PERM-FLOW-287 · Manual unlock

`permission` · trigger `api:SubmissionQueue.unlock_doc` · applies to Submission Queue · confidence high

Only while the record is Queued, the referenced document is unlocked and a message shown; otherwise nothing happens.

**Edge cases**

- Unlocking does not change the `status`, so the record stays Queued and a new queueing request for the same document is still turned down.

**Porting notes**

- The method itself checks no role; unlocking may release a lock taken by another queued action of the same document.

**Evidence** [submission_queue.py L154–163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L154-L163) `SubmissionQueue.unlock_doc`; [submission_queue.py L166–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L166-L177) `queue_submission`

---

<a id="f-perm-flow-288"></a>

### F-PERM-FLOW-288 · Queueing a submission or cancellation

`automation` · trigger `called-by:desk save, desk cancel, bulk update and workflow actions` · applies to all submittable documents · confidence high

If a queue record with status Queued already exists for the document, only an orange notice is shown. Otherwise a queue record is created for the action and, when alerts are on, a green notice links to it.

**Edge cases**

- The one queued record blocks queueing any other action for the document.

**Evidence** [submission_queue.py L166–191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L166-L191) `queue_submission`

---

<a id="f-perm-flow-289"></a>

### F-PERM-FLOW-289 · When submission goes to the background

`automation` · trigger `called-by:desk save and cancel` · applies to all submittable documents · confidence high

Desk submit and cancel are queued instead of run when the type has `queue_in_background` set and the scheduler is active.

**Evidence** [save.py L40–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/save.py#L40-L46) `<module>`; [save.py L70–78](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/save.py#L70-L78) `<module>`; [submission_queue.py L166–191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L166-L191) `queue_submission`

---

<a id="f-perm-flow-290"></a>

### F-PERM-FLOW-290 · Latest queue record of a document

`report` · trigger `api:frappe.core.doctype.submission_queue.submission_queue.get_latest_submissions` · applies to Submission Queue · confidence high

A user with read permission on the document gets the name, status and last traceback line of one queue record for it, or nothing.

**Refused when**

- The user has no read permission on the document; the framework permission error is raised.

**Edge cases**

- The record returned relies on the default ordering of the lookup.

**Evidence** [submission_queue.py L195–215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L195-L215) `get_latest_submissions`

---

<a id="f-perm-flow-291"></a>

### F-PERM-FLOW-291 · Shortening a traceback

`report` · trigger `called-by:get_latest_submissions` · applies to Submission Queue · confidence high

Only the last line of a traceback is shown; an empty one gives nothing.

**Evidence** [submission_queue.py L218–222](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L218-L222) `format_tb`

---

<a id="f-perm-flow-292"></a>

### F-PERM-FLOW-292 · User permission validation order

`validation` · trigger `validate` · applies to User Permission · confidence high

Saving a user permission checks for an identical record and then for a conflicting default.

**Evidence** [user_permission.py L34–36](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L34-L36) `UserPermission.validate`

---

<a id="f-perm-flow-293"></a>

### F-PERM-FLOW-293 · User permission changes reach the user

`automation` · trigger `on_update, on_trash` · applies to User Permission · confidence high

Saving or deleting a record drops the cached permissions of the `user` and, after commit, tells that user clients to reload them.

**Edge cases**

- Only the cache of the current `user` of the record is dropped, so when the user of an existing record is changed, this code leaves the cached permissions of the previous user in place.

**Evidence** [user_permission.py L38–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L38-L40) `UserPermission.on_update`; [user_permission.py L42–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L42-L44) `UserPermission.on_trash`

---

<a id="f-perm-flow-294"></a>

### F-PERM-FLOW-294 · No duplicate user permission

`validation` · trigger `validate` · applies to User Permission · confidence high

A record with the same `allow`, `for_value`, `user`, `applicable_for` and `apply_to_all_doctypes` as another is refused.

**Refused when**

- The same user permission already exists.

**Evidence** [user_permission.py L46–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L46-L62) `UserPermission.validate_user_permission`

---

<a id="f-perm-flow-295"></a>

### F-PERM-FLOW-295 · One default per type and scope

`validation` · trigger `validate` · applies to User Permission · confidence high

When `is_default` is set, no other default of the same `allow` type and user may exist that has the same `applicable_for` or applies to all types.

**Refused when**

- Another record already provides the default for this type; the user is given its link.

**Edge cases**

- A new default applying to all types does not collide with existing defaults scoped to particular types.

**Evidence** [user_permission.py L64–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L64-L79) `UserPermission.validate_default_permission`

---

<a id="f-perm-flow-296"></a>

### F-PERM-FLOW-296 · No permission log options

`data-model` · trigger `called-by:permission logging` · applies to User Permission · confidence high

The hook that supplies extra options for the permission log does nothing for User Permission, so no options are returned.

**Evidence** [user_permission.py L81–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L81-L82) `UserPermission.get_permission_log_options`

---

<a id="f-perm-flow-297"></a>

### F-PERM-FLOW-297 · Sending permissions to the client

`integration` · trigger `called-by:boot session; api:frappe.core.doctype.user_permission.user_permission.get_current_user_permissions` · applies to User Permission · confidence high

The permissions of the session user are added to the boot data and can also be requested.

**Evidence** [user_permission.py L85–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L85-L86) `send_user_permissions`; [user_permission.py L90–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L90-L92) `get_current_user_permissions`; [hooks.py L570–573](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L570-L573) `<module>`

---

<a id="f-perm-flow-299"></a>

### F-PERM-FLOW-299 · Permissions on tree types include descendants

`permission` · trigger `called-by:get_user_permissions` · applies to User Permission · confidence high

When the allowed type exists, is a tree and `hide_descendants` is not set, every descendant of the allowed value is added with the same scope, not marked as default.

**Evidence** [user_permission.py L95–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L95-L152) `get_user_permissions`

---

<a id="f-perm-flow-300"></a>

### F-PERM-FLOW-300 · Finding an existing permission

`validation` · trigger `called-by:add_user_permission` · applies to User Permission · confidence high

A permission is treated as existing when the effective permission list of the user (`get_user_permissions`) for the type (`allow`) contains an entry with the same value and the same `applicable_for`. The effective list also holds the descendants of a permitted record when the type is a tree and `hide_descendants` is not set, so a value derived from a tree parent counts as existing. An empty list for the type means no permission exists.

**Evidence** [user_permission.py L155–163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L155-L163) `user_permission_exists`; [user_permission.py L95–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L95-L152) `get_user_permissions`

---

<a id="f-perm-flow-301"></a>

### F-PERM-FLOW-301 · Types a permission can be limited to

`report` · trigger `api:frappe.core.doctype.user_permission.user_permission.get_applicable_for_doctype_list` · applies to User Permission · confidence high

The list holds the types linked to the allowed type (ignoring links that bypass user permissions), their child tables and the type itself, filtered by text without case, sorted and cut from the start position to the page length used as end position.

**Evidence** [user_permission.py L168–188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L168-L188) `get_applicable_for_doctype_list`

---

<a id="f-perm-flow-302"></a>

### F-PERM-FLOW-302 · Permitted values with the default first

`defaulting` · trigger `called-by:server code (no caller found in the framework)` · applies to User Permission · confidence high

The values of one type permitted to the session user are returned with default ones first and empty values left out. The permissions come from [F-PERM-FLOW-356](/kb/rules/f-perm-flow-3/#f-perm-flow-356), so Administrator and Guest get an empty list.

**Evidence** [user_permission.py L191–198](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L191-L198) `get_permitted_documents`; [user_permission.py L100–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L100-L101) `get_user_permissions`

---

<a id="f-perm-flow-303"></a>

### F-PERM-FLOW-303 · Scopes already covered

`report` · trigger `api:frappe.core.doctype.user_permission.user_permission.check_applicable_doc_perm` · applies to User Permission · confidence high

For a System Manager: if a record for the user and value applies to all types, the linked types of that type are returned; otherwise the `applicable_for` of each record.

**Refused when**

- The caller does not have the System Manager role; the request is refused.

**Evidence** [user_permission.py L202–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L202-L230) `check_applicable_doc_perm`

---

<a id="f-perm-flow-304"></a>

### F-PERM-FLOW-304 · Clearing all permissions of a user for a type

`automation` · trigger `api:frappe.core.doctype.user_permission.user_permission.clear_user_permissions` · applies to User Permission · confidence high

A System Manager deletes all records of the user for the type directly, clears all caches when there was at least one, and gets the count.

**Refused when**

- The caller does not have the System Manager role; the request is refused.

**Porting notes**

- Direct deletion bypasses document events.

**Evidence** [user_permission.py L234–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L234-L248) `clear_user_permissions`

---

<a id="f-perm-flow-305"></a>

### F-PERM-FLOW-305 · Listing permissions of a type

`report` · trigger `api:frappe.core.doctype.user_permission.user_permission.get_user_permission_list` · applies to User Permission · confidence high

A System Manager gets one page (50 by default) of permissions for the allowed type joined with user name, email and image, newest modification first then by name descending, optionally filtered by text over user, email, name, value and scope.

**Refused when**

- The caller does not have the System Manager role; the request is refused.

**Evidence** [user_permission.py L252–288](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L252-L288) `get_user_permission_list`

---

<a id="f-perm-flow-306"></a>

### F-PERM-FLOW-306 · Bulk permission: apply to all types

`automation` · trigger `api:frappe.core.doctype.user_permission.user_permission.add_user_permissions` · applies to User Permission · confidence high

A System Manager call with apply to all set, when no apply to all record exists, removes the scoped records listed as covered and inserts one unscoped record, returning 1. The covered types are those returned by [F-PERM-FLOW-303](/kb/rules/f-perm-flow-3/#f-perm-flow-303).

**Refused when**

- The caller does not have the System Manager role; the request is refused.

**Evidence** [user_permission.py L291–315](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L291-L315) `add_user_permissions`; [user_permission.py L359–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L359-L369) `remove_applicable`; [user_permission.py L342–356](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L342-L356) `insert_user_perm`

---

<a id="f-perm-flow-307"></a>

### F-PERM-FLOW-307 · Bulk permission: selected types

`automation` · trigger `api:frappe.core.doctype.user_permission.user_permission.add_user_permissions` · applies to User Permission · confidence high

Otherwise, when types are selected and apply to all is not set, the unscoped record is removed, scoped records no longer selected are deleted, and records are inserted for selected types not yet covered, or for all selected ones if an unscoped record had existed; 1 is returned. In every other case nothing changes and 0 is returned. The covered types are those returned by [F-PERM-FLOW-303](/kb/rules/f-perm-flow-3/#f-perm-flow-303).

**Refused when**

- The caller does not have the System Manager role; the request is refused.

**Edge cases**

- Changing only the default or descendant options of an existing record has no effect.
- Each new record is saved with the normal checks, so a duplicate or default conflict refuses the request.
- The request data must carry `applicable_doctypes` whenever the first branch is not taken, because its length is read directly.

**Porting notes**

- Removals are direct deletes that do not clear the permission cache; only a following insert does.

**Evidence** [user_permission.py L299–339](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L299-L339) `add_user_permissions`; [user_permission.py L372–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L372-L381) `remove_apply_to_all`; [user_permission.py L384–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L384-L395) `update_applicable`; [user_permission.py L292–297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L292-L297) `add_user_permissions`; [user_permission.py L356–356](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L356-L356) `insert_user_perm`

---

<a id="f-perm-flow-308"></a>

### F-PERM-FLOW-308 · Creating one permission record

`data-model` · trigger `called-by:add_user_permissions` · applies to User Permission · confidence high

A record gets the user, type, value, default and hide descendants flags; with a scope it is limited to it, otherwise it applies to all types.

**Evidence** [user_permission.py L342–356](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L342-L356) `insert_user_perm`

---

<a id="f-perm-flow-309"></a>

### F-PERM-FLOW-309 · Removing scoped records

`automation` · trigger `called-by:add_user_permissions` · applies to User Permission · confidence high

Records of the user and value limited to the listed types are deleted directly.

**Evidence** [user_permission.py L359–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L359-L369) `remove_applicable`

---

<a id="f-perm-flow-310"></a>

### F-PERM-FLOW-310 · Removing the unscoped record

`automation` · trigger `called-by:add_user_permissions` · applies to User Permission · confidence high

The record of the user and value that applies to all types is deleted directly.

**Evidence** [user_permission.py L372–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L372-L381) `remove_apply_to_all`

---

<a id="f-perm-flow-311"></a>

### F-PERM-FLOW-311 · Removing deselected scopes

`automation` · trigger `called-by:add_user_permissions` · applies to User Permission · confidence high

Each previously covered type that is not selected any more has its record deleted directly.

**Evidence** [user_permission.py L384–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L384-L395) `update_applicable`

---

<a id="f-perm-flow-312"></a>

### F-PERM-FLOW-312 · When a version is recorded

`automation` · trigger `called-by:Document.save_version` · applies to all documents with change tracking · confidence high

No version is kept when the type does not track changes, for Version itself, when versioning is ignored, during installation, or for a first save during a patch. The comparison is with the state before saving, or with the amended document. A version is inserted, ignoring permissions, only when useful data exists.

**Evidence** [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `Document.save_version`; [version.py L29–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L29-L35) `Version.update_version_info`

---

<a id="f-perm-flow-313"></a>

### F-PERM-FLOW-313 · Change record or creation record

`data-model` · trigger `called-by:Document.save_version` · applies to Version · confidence high

With an earlier state the differences are recorded; without one only information about the source of creation is recorded.

**Evidence** [version.py L29–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L29-L35) `Version.update_version_info`

---

<a id="f-perm-flow-314"></a>

### F-PERM-FLOW-314 · Impersonation and audit marks

`data-model` · trigger `called-by:Version writing` · applies to Version · confidence high

When a session exists, the `impersonated_by` and `audit_user` values of the session are added to the version data.

**Evidence** [version.py L38–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L38-L45) `Version.set_impersonator`

---

<a id="f-perm-flow-315"></a>

### F-PERM-FLOW-315 · Storing differences

`data-model` · trigger `called-by:Version.update_version_info` · applies to Version · confidence high

If the comparison of old and new document yields changes, they are stored compactly with type and name; otherwise no version results.

**Evidence** [version.py L47–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L47-L57) `Version.set_diff`

---

<a id="f-perm-flow-316"></a>

### F-PERM-FLOW-316 · Recording creation source

`data-model` · trigger `called-by:Version.update_version_info` · applies to Version · confidence high

Only a new document carrying `updater_reference` produces a record holding creation time, the reference and the creator.

**Evidence** [version.py L59–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L59-L73) `Version.for_insert`

---

<a id="f-perm-flow-317"></a>

### F-PERM-FLOW-317 · Reading version data

`data-model` · trigger `called-by:Version.onload` · applies to Version · confidence high

The helper that reads a Version decodes its stored `data` text from JSON into a structure each time it is called.

**Evidence** [version.py L75–76](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L75-L76) `Version.get_data`

---

<a id="f-perm-flow-318"></a>

### F-PERM-FLOW-318 · Readable differences for long texts

`report` · trigger `onload` · applies to Version · confidence high

On opening a version, each changed field whose old and new text are both non empty and are multi line or longer than 80 characters gets a side by side HTML comparison.

**Evidence** [version.py L78–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L78-L99) `Version.onload`; [version.py L249–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L249-L253) `_should_generate_html_diff`; [version.py L256–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L256-L258) `_as_string`; [version.py L232–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L232-L246) `_generate_html_diff`

---

<a id="f-perm-flow-319"></a>

### F-PERM-FLOW-319 · Document comparison result

`calculation` · trigger `called-by:Version.set_diff and other comparisons` · applies to all documents · confidence high

Comparing an old and a new document returns nothing when there is no new document or when no difference is found. Otherwise the result lists changed fields, added child rows, removed child rows and changed child rows, and carries the data import and `updater_reference` flags of the new document.

**Evidence** [version.py L102–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L102-L133) `get_diff`; [version.py L212–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L212-L225) `get_diff`

---

<a id="f-perm-flow-320"></a>

### F-PERM-FLOW-320 · Fields compared and value coercion

`calculation` · trigger `called-by:get_diff` · applies to all documents · confidence high

Every field of the new document definition is compared except ignored field types and virtual fields. Link and Dynamic Link values are compared as text, so an empty link equals a missing one. For date and time types a missing old value equals an empty new value.

**Evidence** [version.py L139–149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L139-L149) `get_diff`

---

<a id="f-perm-flow-321"></a>

### F-PERM-FLOW-321 · Matching child rows

`calculation` · trigger `called-by:get_diff` · applies to all documents · confidence high

For each table of the parent, rows are paired by row name; when the new document was amended from the old one, by the `_amended_from` value of the new row. With `compare_cancelled` and an amended document, rows are paired by position where an old row exists at that position. A paired row is reported only if a field changed, an unpaired new row is added, and an old row never paired is removed. Tables inside child rows are not compared. A changed row is reported as the table field, the row position, the name of the new row and its list of field changes. An added or removed row is reported as the table field and the whole row as a dictionary.

**Evidence** [version.py L135–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L135-L178) `get_diff`

---

<a id="f-perm-flow-322"></a>

### F-PERM-FLOW-322 · How changed values are reported

`calculation` · trigger `called-by:get_diff` · applies to all documents · confidence high

A differing value is formatted for display (only when the value is non empty), except for Markdown Editor, Text Editor, Code and HTML Editor fields, and is dropped if the formatted texts are equal. A link to a type that shows titles in links, with a title field other than the name, is reported by the old and new titles. All others are reported as field, old value, new value.

**Edge cases**

- In the title case, a value that matches no record, including an empty value, is reported as an empty title, and the two titles are not compared, so the change is listed even when both titles are equal or empty.

**Evidence** [version.py L120–121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L120-L121) `get_diff`; [version.py L180–210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L180-L210) `get_diff`

---

<a id="f-perm-flow-323"></a>

### F-PERM-FLOW-323 · Name and document status changes

`calculation` · trigger `called-by:get_diff` · applies to all documents · confidence high

For the parent document a change of `name` or `docstatus` is also listed among the changed fields; child rows are not checked for these.

**Evidence** [version.py L212–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L212-L219) `get_diff`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-324"></a>

### F-PERM-FLOW-324 · Index on versions

`data-model` · trigger `called-by:on_doctype_update` · applies to Version · confidence high

Versions are indexed on the referenced type and document name.

**Evidence** [version.py L228–229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L228-L229) `on_doctype_update`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-325"></a>

### F-PERM-FLOW-325 · Which values get a long text comparison

`report` · trigger `called-by:Version.onload` · applies to Version · confidence high

A comparison view is built only when both texts are non empty and either contains a line break or is longer than 80 characters. A missing value counts as empty text.

**Evidence** [version.py L249–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L249-L253) `_should_generate_html_diff`; [version.py L256–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L256-L258) `_as_string`

---

<a id="f-perm-flow-326"></a>

### F-PERM-FLOW-326 · Side by side comparison layout

`report` · trigger `called-by:Version.onload` · applies to Version · confidence high

The comparison is a two column table labelled Original and New, wrapped at 80 columns, showing only changed places with 3 lines of context.

**Evidence** [version.py L232–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L232-L246) `_generate_html_diff`

---

<a id="f-perm-flow-327"></a>

### F-PERM-FLOW-327 · Setting or adding a user default

`data-model` · trigger `called-by:user settings` · applies to DefaultValue · confidence high

Both helpers act for the given user or else the session user: one replaces the value of a key and the other adds a further value.

**Evidence** [defaults.py L12–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L12-L13) `set_user_default`; [defaults.py L16–17](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L16-L17) `add_user_default`

---

<a id="f-perm-flow-328"></a>

### F-PERM-FLOW-328 · Reading a default for a link type key

`defaulting` · trigger `called-by:get_user_default callers` · applies to all documents, User Permission · confidence high

A key that names a type (it has no colon and differs from its snake case form) is read as follows. A stored list with exactly one value is used. Otherwise the value under the snake case key is taken, and if it is missing or not permitted by user permissions, the user permission default replaces it.

**Edge cases**

- Only a list with one element counts as a single value here. A single value stored as plain text under the type-name key is not used at this step, and the value under the snake case key is read instead.

**Evidence** [defaults.py L20–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L20-L33) `get_user_default`; [defaults.py L82–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L82-L83) `is_a_user_permission_key`

---

<a id="f-perm-flow-329"></a>

### F-PERM-FLOW-329 · Reading other defaults and the final permission filter

`defaulting` · trigger `called-by:get_user_default callers` · applies to all documents · confidence high

For other keys, when the first stored value is missing or not permitted, the user permission default of the title cased key is used if there is one. In all cases only the first value of a list is returned, and nothing is returned when user permissions exclude it.

**Evidence** [defaults.py L34–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L34-L43) `get_user_default`

---

<a id="f-perm-flow-330"></a>

### F-PERM-FLOW-330 · Default taken from user permissions

`defaulting` · trigger `called-by:get_user_default` · applies to User Permission · confidence high

Among the user permissions of the key, a permitted value equal to the stored default is kept, but the first permission marked `is_default` overrides it. With neither, the result is empty text.

**Evidence** [defaults.py L46–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L46-L61) `get_user_permission_default`

---

<a id="f-perm-flow-331"></a>

### F-PERM-FLOW-331 · Reading a default as a list

`defaulting` · trigger `called-by:get_user_default_as_list callers` · applies to all documents · confidence high

For a type key, a single element list is used as is and otherwise the snake case key is read. The result is turned into a list, empty values are dropped, and only values allowed by user permissions are kept.

**Edge cases**

- The permission filter on the result is applied for the session user even when another `user` was passed in.

**Evidence** [defaults.py L64–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L64-L79) `get_user_default_as_list`

---

<a id="f-perm-flow-332"></a>

### F-PERM-FLOW-332 · When a default is blocked by user permissions

`permission` · trigger `called-by:default lookups` · applies to User Permission · confidence high

A value is blocked when the user has permissions for the title cased key and the value is not among them. With no permissions for the key nothing is blocked. The type a permission is limited to is not considered.

**Evidence** [defaults.py L86–97](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L86-L97) `not_in_user_permission`

---

<a id="f-perm-flow-333"></a>

### F-PERM-FLOW-333 · Compatibility reader of user permissions

`integration` · trigger `called-by:legacy callers` · applies to User Permission · confidence high

This function only forwards to the user permission reader of the User Permission type.

**Evidence** [defaults.py L100–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L100-L106) `get_user_permissions`

---

<a id="f-perm-flow-334"></a>

### F-PERM-FLOW-334 · Merged defaults of a user

`defaulting` · trigger `called-by:boot, new documents and default readers` · applies to DefaultValue · confidence high

Global defaults are taken first and the user own values replace them key by key; `user` and `owner` are added with the user name. Without a user the session user, or Guest when there is no session, is used.

**Evidence** [defaults.py L109–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L109-L122) `get_defaults`

---

<a id="f-perm-flow-335"></a>

### F-PERM-FLOW-335 · Clearing a user default and writing global defaults

`data-model` · trigger `called-by:user and global settings` · applies to DefaultValue · confidence high

Clearing removes the key for the given or session user. Global defaults are written with parent `__default`, either replacing or adding.

**Evidence** [defaults.py L125–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L125-L126) `clear_user_default`; [defaults.py L132–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L132-L133) `set_global_default`; [defaults.py L136–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L136-L137) `add_global_default`

---

<a id="f-perm-flow-336"></a>

### F-PERM-FLOW-336 · Reading a global default

`defaulting` · trigger `called-by:global setting readers` · applies to DefaultValue · confidence high

The value is read from the merged defaults of the session user (so a personal value takes precedence), the first of a list is taken, and nothing is returned if user permissions exclude it.

**Evidence** [defaults.py L140–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L140-L147) `get_global_default`

---

<a id="f-perm-flow-337"></a>

### F-PERM-FLOW-337 · Replacing a default value

`state` · trigger `called-by:set_user_default, set_global_default and others` · applies to DefaultValue · confidence high

The stored value for key and parent is read with a row lock. If it equals the new value as text, nothing happens. Otherwise all rows of that key and parent are deleted, a new row is added unless the value is empty (None), and caches are cleared. Deleting by setting None only happens when a row existed.

**Edge cases**

- Only the first stored row of the key is compared, so when a key holds several values and the first equals the new value, nothing is changed and the other values remain.

**Porting notes**

- The row lock serialises concurrent writers of an existing key; it cannot lock a key that has no row yet.

**Evidence** [defaults.py L153–182](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L153-L182) `set_default`

---

<a id="f-perm-flow-338"></a>

### F-PERM-FLOW-338 · Adding a default row

`data-model` · trigger `called-by:set_default, add_user_default, add_global_default` · applies to DefaultValue · confidence high

A DefaultValue row is inserted ignoring permissions, with parent type `__default` unless given and attached to `system_defaults`, then caches are cleared. Existing values of the key are kept.

**Evidence** [defaults.py L185–197](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L185-L197) `add_default`

---

<a id="f-perm-flow-339"></a>

### F-PERM-FLOW-339 · Deleting defaults by filter

`data-model` · trigger `called-by:clear_user_default and account handling` · applies to DefaultValue · confidence high

Rows are deleted by name when given; otherwise by any of key, value, parent and parent type. The cached defaults of the parent, or of both global parents when none is given, are dropped first. With no filter at all the call fails.

**Refused when**

- No name, key, value, parent or parent type is given.

**Edge cases**

- An empty `key`, `value`, `parent` or `parenttype` argument adds no filter, so passing an empty value widens what is deleted.

**Evidence** [defaults.py L200–238](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L200-L238) `clear_default`

---

<a id="f-perm-flow-340"></a>

### F-PERM-FLOW-340 · Loading the defaults of one parent

`calculation` · trigger `called-by:get_defaults` · applies to DefaultValue · confidence high

Rows are read in creation order and cached per parent. A key with several different values becomes a list without repeats; a single value stays a scalar, and an empty (None) first value is skipped.

**Evidence** [defaults.py L241–273](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L241-L273) `get_defaults_for`

---

<a id="f-perm-flow-341"></a>

### F-PERM-FLOW-341 · Cache invalidation after default changes

`automation` · trigger `called-by:default writes` · applies to DefaultValue · confidence high

Outside installation, changing a user default clears that user cache; changing a `__default` or `__global` value clears caches for everyone.

**Evidence** [defaults.py L276–279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L276-L279) `_clear_cache`; [cache_manager.py L9–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L9-L9) `<module>`

---

<a id="f-perm-flow-342"></a>

### F-PERM-FLOW-342 · Fixed messages and data carried by errors

`data-model` · trigger `called-by:raising code` · applies to all documents · confidence high

The missing site error has a fixed message asking for a site; the missing document error remembers its `doctype`; a redirect carries an HTTP status code, 301 unless given.

**Evidence** [exceptions.py L9–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L9-L11) `SiteNotSpecifiedError.__init__`; [exceptions.py L48–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L48-L50) `DoesNotExistError.__init__`; [exceptions.py L78–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L78-L79) `Redirect.__init__`

---

<a id="f-perm-flow-343"></a>

### F-PERM-FLOW-343 · Database configuration and command errors

`data-model` · trigger `called-by:raising code` · applies to all documents · confidence high

A database configuration error keeps a `reason` and defaults its message to say MariaDB is badly configured. A failed command error keeps the command output and error text.

**Evidence** [exceptions.py L101–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L101-L105) `ImproperDBConfigurationError.__init__`; [exceptions.py L325–328](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L325-L328) `CommandFailedError.__init__`

---

<a id="f-perm-flow-345"></a>

### F-PERM-FLOW-345 · Debug trace of permission checks

`report` · trigger `called-by:permission inspector` · applies to all documents · confidence high

With debugging on, each step is appended to a request level list; reading the list returns it and empties it.

**Evidence** [permissions.py L67–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L67-L70) `_debug_log`; [permissions.py L73–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L73-L77) `_pop_debug_log`

---

<a id="f-perm-flow-346"></a>

### F-PERM-FLOW-346 · Administrator, sharing switch and routing

`permission` · trigger `called-by:every permission check` · applies to all documents · confidence high

The session user is checked when no user is given; Administrator is always allowed. The share right is refused for others when `disable_document_sharing` is on. A document passed as the first argument is accepted. Child table types are checked through their parent, and a non virtual single type without a document is checked against itself.

**Settings**

- System Settings `disable_document_sharing`: refuses the share right.

**Evidence** [permissions.py L105–136](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L105-L136) `has_permission`

---

<a id="f-perm-flow-347"></a>

### F-PERM-FLOW-347 · Check against one document

`permission` · trigger `called-by:every permission check` · applies to all documents · confidence high

A document given by name is loaded lazily and the right is taken from the evaluated document permissions. When the right is missing and no earlier reason has been logged, a message says that the checked user has no access to the document. For a single type the type name is added. For other types the type and document name are added only when the current session user (not necessarily the user being checked) may read the type. The check then continues to the share fallback.

**Evidence** [permissions.py L138–155](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L138-L155) `has_permission`; [permissions.py L211–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L211-L228) `has_permission`

---

<a id="f-perm-flow-348"></a>

### F-PERM-FLOW-348 · Check against a type only

`permission` · trigger `called-by:every permission check` · applies to all documents · confidence high

Without a document, submit is refused for a type that is not submittable and import for a type that does not allow import, both ending the check at once. Otherwise the right comes from the role permissions of the type.

**Evidence** [permissions.py L156–179](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L156-L179) `has_permission`

---

<a id="f-perm-flow-349"></a>

### F-PERM-FLOW-349 · Sharing can grant what roles deny

`permission` · trigger `called-by:has_permission` · applies to all documents, DocShare · confidence high

If the right is not held and shares are not ignored, a share can grant read, write, share, submit, email, print and custom rights (email and print need a read share). With a document it must be shared with the user; without one, any shared document of the type suffices. This also overrides a denial from controller rules or user permissions.

**Evidence** [permissions.py L181–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L181-L213) `has_permission`; [permissions.py L181–209](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L181-L209) `has_permission.false_if_not_shared`

---

<a id="f-perm-flow-350"></a>

### F-PERM-FLOW-350 · Read implies select

`permission` · trigger `called-by:has_permission` · applies to all documents · confidence high

A refused `select` check is repeated as a `read` check with the same arguments.

**Evidence** [permissions.py L215–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L215-L228) `has_permission`

---

<a id="f-perm-flow-351"></a>

### F-PERM-FLOW-351 · Evaluating the rights on one document

`permission` · trigger `called-by:has_permission; desk form loading (get_docinfo); api:frappe.client.get_doc_permissions; Permitted Documents For User report; erpnext Employee permission check` · applies to all documents · confidence high

The evaluation returns a map from right to 0 or 1 for one document and one user (the session user when none is given). The controller permission hooks are asked first; when they deny, the result contains only the requested right with value 0 and nothing else is evaluated. Otherwise a private copy of the role permissions of the document type is taken, computed with the flag that says whether the user is the document owner (`owner` compared with the user id ignoring letter case). `submit` is then forced to 0 when the type is not submittable and `import` to 0 when the type does not allow import.

**Conditions**

- A missing `owner` is treated as empty text, so it never matches a real user.

**Edge cases**

- When the caller passes no right and the hooks deny, the single key of the result is the empty right, so every lookup of a right returns nothing.

**Evidence** [permissions.py L231–256](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L231-L256) `get_doc_permissions`

**Tests cited** `TestPermissions.test_overrides_work_as_expected`

---

<a id="f-perm-flow-352"></a>

### F-PERM-FLOW-352 · Owner-only values override the general rights of a document

`permission` · trigger `called-by:get_doc_permissions` · applies to all document types · confidence medium

When at least one applicable role rule is marked owner only (`has_if_owner_enabled`), the values of the owner-only map are written over the general rights, whoever the user is. The override is applied after `submit` and `import` have been cleared, and only afterwards are user permissions evaluated. For the owner the owner-only rights become 1; for any other user they become 0, which also removes the provisional read and select that the general map kept for list access.

**Edge cases**

- An owner-only `submit` or `import` rule on a type that does not allow it is written back over the forced 0 by this override.

**Evidence** [permissions.py L245–266](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L245-L266) `get_doc_permissions`; [permissions.py L325–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L325-L342) `get_role_permissions`

**Tests cited** `TestPermissions.test_if_owner_permission_overrides_properly`, `TestPermissions.test_if_owner_permission_on_getdoc`

---

<a id="f-perm-flow-353"></a>

### F-PERM-FLOW-353 · Effect of user permissions on the rights of a document

`permission` · trigger `called-by:get_doc_permissions` · applies to all documents, User Permission · confidence high

When the user permission check rejects the document, the rights are cut down instead of being returned as computed. If the user is the document owner, the result becomes the owner-only map alone, with `create` set to 0; a right that the user also holds through a rule that is not owner only is not in that map and is therefore lost. Any other user gets an empty map, so no right at all.

**Evidence** [permissions.py L268–283](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L268-L283) `get_doc_permissions`; [permissions.py L332–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L332-L342) `get_role_permissions`

**Tests cited** `TestPermissions.test_insert_if_owner_with_user_permissions`

---

<a id="f-perm-flow-354"></a>

### F-PERM-FLOW-354 · Role permissions of a document type

`permission` · trigger `called-by:has_permission, get_doc_permissions, can_export, frappe.only_has_select_perm, list query building (db_query, database query), query reports, File and Contact permission code` · applies to DocPerm, Custom DocPerm · confidence high

For Administrator every right of the type is granted without reading any rule, and that result has no owner-only map. For any other user the permission rules of the type are filtered to those at level 0 whose role is one of the user's roles, and a right is granted when any of those rules grants it. The result also records whether any applicable rule is owner only (`has_if_owner_enabled`). It is cached for the request under type, user and the ownership flag, and is recomputed when debugging is on.

**Conditions**

- The rules read are the permissions of the type definition; outside patching and installation, and except for child types and the types that define permissions themselves, custom permission rows of the type replace the standard rows entirely when any exist.

**Edge cases**

- The caller may pass the type definition or its name.
- Without the ownership flag the cache key uses false.

**Porting notes**

- The cache is local to one request; a permission change within the same request is not seen for a key already computed.

**Evidence** [permissions.py L286–346](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L286-L346) `get_role_permissions`; [permissions.py L804–806](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L804-L806) `allow_everything`; [meta.py L638–651](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L638-L651) `Meta.set_custom_permissions`

**Tests cited** `TestPermissions.test_basic_permission`

---

<a id="f-perm-flow-355"></a>

### F-PERM-FLOW-355 · Rights granted only to the owner of a document

`permission` · trigger `called-by:get_role_permissions` · applies to DocPerm, Custom DocPerm · confidence high

A right other than `create` that is granted only by rules marked owner only (`if_owner`) is recorded in a separate owner-only map, with value 1 when the caller says the user is the owner and 0 otherwise. In the general map such a right is set to 0, except `select` and `read`, which stay 1 so that the user can open the list, which is later filtered to own records. When any applicable rule without the owner-only mark grants the right, it stays 1 in the general map and is not listed in the owner-only map.

**Edge cases**

- `create` is never restricted to the owner: an owner-only rule that grants it gives it to everyone holding the role.

**Evidence** [permissions.py L324–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L324-L342) `get_role_permissions`

**Tests cited** `TestPermissions.test_if_owner_permission_on_get_list`, `TestPermissions.test_if_owner_permission_on_delete`

---

<a id="f-perm-flow-356"></a>

### F-PERM-FLOW-356 · Which user permissions apply to a user

`permission` · trigger `called-by:permission checks, has_user_permission, user_permission_exists and permission module users` · applies to User Permission · confidence high

The effective user permissions of a user are a map grouped by restricted document type (`allow`), each entry holding the allowed record, the type it is scoped to (`applicable_for`), the default mark (`is_default`) and the `hide_descendants` mark; the permission module hands this map on unchanged. When no user is given, the session user is taken. Administrator and Guest have none. A cached map is returned when one is present. Otherwise every User Permission record of the user is listed under its type and, for a tree type, a record that does not hide descendants also adds every descendant of the allowed record, carrying the same scope but no default mark. The map is then cached per user.

**Edge cases**

- A database error while collecting is swallowed (a missing table during a patch is the case it is written for, but no other database error is re-raised either), and whatever was collected up to then is returned without being cached.

**Porting notes**

- The cache entry of a user is cleared when one of their permission records is saved or deleted; this package relies on that.

**Evidence** [permissions.py L349–352](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L349-L352) `get_user_permissions`; [user_permission.py L95–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L95-L152) `get_user_permissions`; [user_permission.py L110–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L110-L126) `get_user_permissions.add_doc_to_perm`

---

<a id="f-perm-flow-357"></a>

### F-PERM-FLOW-357 · When strict user permissions apply

`permission` · trigger `called-by:get_doc_permissions; erpnext record-visibility helpers and reports` · applies to all documents, User Permission · confidence high

A user without any user permission passes the check for every document. Otherwise strict mode follows the system setting `apply_strict_user_permissions`, but it is never applied to single types. It is also switched off for an unsaved local document checked for `read` or `write` that has no name or whose name does not exist in the database.

**Settings**

- System Settings `apply_strict_user_permissions` (default off) makes empty link values count against restrictions.

**Edge cases**

- For `create` or any other right, an unsaved document is checked strictly.

**Evidence** [permissions.py L355–383](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L355-L383) `has_user_permission`

**Tests cited** `TestPermissions.test_strict_user_permissions`

---

<a id="f-perm-flow-358"></a>

### F-PERM-FLOW-358 · User permission restriction on the document itself

`permission` · trigger `called-by:has_user_permission` · applies to all documents, User Permission · confidence high

When the user has permissions on the document's own type that are unscoped or scoped to that type, the document name, compared as text, must be among the allowed records; a document without a name is refused. If none of the permissions on the type apply to this scope, no restriction is imposed here. A refusal records a message naming the type and record and ends the check before link fields are looked at.

**Evidence** [permissions.py L385–415](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L385-L415) `has_user_permission`; [permissions.py L817–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L817-L825) `filter_allowed_docs_for_doctype`

**Tests cited** `TestPermissions.test_user_permissions_if_applied_on_doc_being_evaluated`, `TestPermissions.test_user_permission_denial_is_explained`

---

<a id="f-perm-flow-359"></a>

### F-PERM-FLOW-359 · Creating a node in a restricted tree type

`permission` · trigger `called-by:has_user_permission` · applies to all document types · confidence medium

When the right being checked is `create`, the type is a tree and the user is restricted on that type, the name of the new record is not tested. Instead the parent node named in the parent field is tested together with all of its ancestors: creation passes when any of them is an allowed record whose permission does not hide descendants. With no parent value the creation is refused.

**Edge cases**

- A permission on the parent itself that hides descendants does not allow creating under it.
- When several permissions name the same record, the hide-descendants mark of the last one read wins.

**Evidence** [permissions.py L394–413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L394-L413) `has_user_permission`; [permissions.py L973–978](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L973-L978) `_get_parent_and_ancestors`

**Tests cited** `TestUserPermission.test_user_perm_for_nested_doctype`

---

<a id="f-perm-flow-360"></a>

### F-PERM-FLOW-360 · User permission restriction through link fields

`permission` · trigger `called-by:has_user_permission` · applies to all documents, User Permission · confidence high

After the document itself passes, each of its link fields is tested unless the field is marked to ignore user permissions. A field is tested when the user has permissions on its target type that are unscoped or scoped to the type of the top document; the field value, as text, must then be among the allowed records. An empty value is skipped, except in strict mode, where it counts as not allowed. The top document is tested first and then every row of every child table, computed tables included, and the first failure refuses the document.

**Edge cases**

- Link fields of child rows are scoped by the parent document type, not by the child type.
- Only fields of the fixed link field type are tested; dynamic links are not.

**Evidence** [permissions.py L420–445](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L420-L445) `has_user_permission`; [permissions.py L486–493](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L486-L493) `has_user_permission`; [meta.py L183–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L183-L184) `Meta.get_link_fields`

**Tests cited** `TestPermissions.test_user_link_match_doc`, `TestPermissions.test_contextual_user_permission`

---

<a id="f-perm-flow-361"></a>

### F-PERM-FLOW-361 · Explanation given for a restricted link value

`permission` · trigger `called-by:has_user_permission` · applies to all documents · confidence high

The recorded refusal names the field by its translated label, or by its field name when it has none, and adds the row number for a child row. For an empty value under strict mode it says that the field is required by the user's permissions; when the field is fetched from another field (and not only when empty) it asks the user to check that source field, otherwise to set an allowed record. For a filled value it states the target type and the value that is not allowed.

**Refused when**

- The document is refused when a link value is outside the user's allowed records, or empty under strict mode; the message identifies the field and, for child rows, the row.

**Evidence** [permissions.py L443–482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L443-L482) `has_user_permission.check_user_permission_on_link_fields`

**Tests cited** `TestPermissions.test_strict_user_permissions_message_for_empty_link`

---

<a id="f-perm-flow-362"></a>

### F-PERM-FLOW-362 · Controller permission hooks can only deny

`permission` · trigger `called-by:get_doc_permissions and Comment permission code` · applies to all documents · confidence high

The `has_permission` hooks registered for the document type and for all types (`*`) are joined in that order and called from the last to the first, so the hooks for all types run before the type-specific ones. The first hook that returns a false value, including returning nothing, denies with that result; if none does, the check passes. A hook can therefore never grant a right that role permissions do not give.

**Edge cases**

- The framework registers hooks for types such as ToDo, Note, File and Communication; a type without hooks always passes.

**Porting notes**

- A hook that returns nothing denies access.

**Evidence** [permissions.py L496–513](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L496-L513) `has_controller_permissions`

---

<a id="f-perm-flow-363"></a>

### F-PERM-FLOW-363 · Collecting the explanation of a denied permission check

`permission` · trigger `called-by:has_permission and every step of permission evaluation` · applies to all document types · confidence high

Each refusal reason is kept only while a log list has been opened for the current permission check; otherwise it is dropped (it still goes to the debug log when debugging). The list is opened when the check is asked to print explanations (`print_logs`, on by default). The collected reasons are shown to the user as one message, joined by line breaks, only when the result is a refusal and the check concerns the session user, which means that no `user` keyword argument was given or that it equals the session user. The list is discarded after the check.

**Conditions**

- Explanations are printed by default.
- A check naming another user in the `user` keyword argument never shows the reasons.

**Evidence** [permissions.py L828–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L828-L833) `push_perm_check_log`; [permissions.py L43–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L43-L62) `print_has_permission_check_logs`; [permissions.py L43–64](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L43-L64) `print_has_permission_check_logs`; [permissions.py L45–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L45-L62) `print_has_permission_check_logs.inner`

---

<a id="f-perm-flow-364"></a>

### F-PERM-FLOW-364 · Valid permission rules of a user

`permission` · trigger `called-by:get_doctypes_with_read, user permission boot data, User Doctype Permissions report, erpnext Contract and Call Log code` · applies to DocPerm, Custom DocPerm · confidence high

The rules of the given roles (by default the roles of the user), limited to level 0 and document status 0 and optionally to one type, are read from both the standard and the custom permission tables. A type that has any custom permission row, for any role, is represented only by its custom rows; every other type is represented by its standard rows. Rules marked owner only are included.

**Edge cases**

- A customised type on which the user's roles have no custom row yields nothing for that user even if standard rows would have matched.

**Evidence** [permissions.py L526–546](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L526-L546) `get_valid_perms`; [permissions.py L604–611](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L604-L611) `get_perms_for`; [permissions.py L614–618](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L614-L618) `get_doctypes_with_custom_docperms`

---

<a id="f-perm-flow-365"></a>

### F-PERM-FLOW-365 · Types a user can read

`permission` · trigger `called-by:attachment, comment, tag, address and contact, dashboard chart, number card and naming settings code` · applies to DocPerm, Custom DocPerm · confidence high

The list holds each document type once for which some valid permission rule of the user grants `read`. A second variant returns the same list computed once per request for each user, and its result must not be changed by the caller. Sharing is not considered.

**Evidence** [permissions.py L516–517](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L516-L517) `get_doctypes_with_read`; [permissions.py L520–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L520-L523) `get_cached_doctypes_with_read`

**Tests cited** `TestPermissions.test_get_doctypes_with_read`

---
