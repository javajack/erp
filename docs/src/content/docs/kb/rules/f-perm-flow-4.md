---
title: "F-PERM-FLOW: rules 366 to 486"
description: "Rule catalogue for Framework permissions, workflow, numeric helpers, trees and recurrence, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Framework permissions, workflow, numeric helpers, trees and recurrence](/kb/framework/f-perm-flow/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-perm-flow-366"></a>

### F-PERM-FLOW-366 · All permission rules of a role

`permission` · trigger `called-by:permission manager (get_permissions), User.get_perm_info, erpnext setup and patches` · applies to DocPerm, Custom DocPerm · confidence high

The result is every custom permission row of the role plus the standard rows of the role on types that have no custom row for any role. No filter on permission level or document status is applied.

**Evidence** [permissions.py L549–558](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L549-L558) `get_all_perms`

---

<a id="f-perm-flow-367"></a>

### F-PERM-FLOW-367 · Roles held by a user

`permission` · trigger `called-by:permission evaluation everywhere (frappe.get_roles)` · applies to User, Role · confidence high

Guest, or no user at all after falling back to the session user, has only the role Guest. Administrator has every role that exists. Any other user has the roles assigned on their user record, ignoring assignments of the automatic roles (Guest, All, Desk User, Administrator), plus All and Guest, plus Desk User when the account is a system user. The list is cached per user, and a caller may ask for the automatic roles to be removed from the result.

**Edge cases**

- For Guest the filter that removes automatic roles is not applied, so Guest is still returned.

**Evidence** [permissions.py L561–595](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L561-L595) `get_roles`; [permissions.py L33–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L33-L40) `<module>`; [permissions.py L933–934](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L933-L934) `is_system_user`; [permissions.py L569–587](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L569-L587) `get_roles.get`

**Tests cited** `TestPermissions.test_automatic_permissions`

---

<a id="f-perm-flow-368"></a>

### F-PERM-FLOW-368 · Roles that hold a right on a type

`permission` · trigger `called-by:ToDo permission query and ToDo permission hook` · applies to DocPerm · confidence high

The result lists the role of every permission rule of the type definition that grants the requested right (`read` by default), at any permission level and whether or not the rule is owner only. Custom permission rows replace the standard ones when the type is customised, and a role can appear more than once.

**Evidence** [permissions.py L598–601](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L598-L601) `get_doctype_roles`; [meta.py L638–651](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L638-L651) `Meta.set_custom_permissions`

---

<a id="f-perm-flow-369"></a>

### F-PERM-FLOW-369 · Adding a user permission programmatically

`permission` · trigger `called-by:User Type controller (apply user permission on) and erpnext Employee user linking` · applies to User Permission · confidence medium

Nothing happens when the user already has an entry for the same type, record and scope. Otherwise the target record must exist and a User Permission record is inserted with the given default mark and hide-descendants mark (both 0 by default) and scope; it applies to all document types when no scope is given. Permission checks on the insert are skipped only when the caller asks.

**Refused when**

- Refused as not found when the target record does not exist.

**Edge cases**

- The existence test uses the expanded permission map, so for a tree type a record already covered through an ancestor permission of the same scope is not added again.

**Evidence** [permissions.py L621–646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L621-L646) `add_user_permission`; [user_permission.py L155–163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L155-L163) `user_permission_exists`

---

<a id="f-perm-flow-370"></a>

### F-PERM-FLOW-370 · Removing one user permission

`permission` · trigger `called-by:erpnext Employee user unlinking` · applies to User Permission · confidence medium

One User Permission record matching user, restricted type and record, whatever its scope, is deleted by force. Permission checks are skipped only when the caller asks. When nothing matches, the deletion receives no name and does nothing.

**Edge cases**

- If several records match because they differ in scope, only one is removed.

**Evidence** [permissions.py L649–655](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L649-L655) `remove_user_permission`; [delete_doc.py L88–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L88-L92) `delete_doc`

**Tests cited** `TestPermissions.test_insert_if_owner_with_user_permissions`

---

<a id="f-perm-flow-371"></a>

### F-PERM-FLOW-371 · Removing all user permissions on a type

`permission` · trigger `called-by:programmatic use (no caller found in the searched sources)` · applies to all document types · confidence high

Every User Permission record whose restricted type is the given one is deleted by force, limited to one user when a user is given.

**Evidence** [permissions.py L658–664](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L658-L664) `clear_user_permissions_for_doctype`

**Tests cited** `TestPermissions.test_clear_user_permissions`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-372"></a>

### F-PERM-FLOW-372 · Right to import records of a type

`permission` · trigger `client and server code that guards data import` · applies to all documents · confidence high

Import is allowed for a session user holding the role System Manager or having the `import` right on the type; the System Manager role passes even for a type that does not allow import. Otherwise the answer is no, or a permission error when the caller asked for one.

**Refused when**

- A permission error naming the type is raised when the user may not import it and the caller asked for an exception.

**Open questions**

- No server caller of this function was found in the searched sources; the client has its own list-based test.

**Evidence** [permissions.py L667–673](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L667-L673) `can_import`

---

<a id="f-perm-flow-373"></a>

### F-PERM-FLOW-373 · Right to export records of a type

`permission` · trigger `called-by:Data Export (exporter) and Data Import template and error export` · applies to all documents · confidence medium

A session user holding System Manager may always export. Anyone else needs the `export` role right in the general map, or in the owner-only map of the type. The owner-only value is 1 only when the caller states that the user is the owner. The export tools therefore first ask without that statement; if that fails they ask again as owner, raising on failure, and then restrict the exported rows to records whose owner is the session user.

**Refused when**

- A permission error is raised when neither map grants export and the caller asked for an exception.

**Edge cases**

- An empty template download without data skips the export check in the data export tool.

**Evidence** [permissions.py L676–684](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L676-L684) `can_export`; [exporter.py L365–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_export/exporter.py#L365-L374) `DataExporter.add_data`; [exporter.py L13–21](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/exporter.py#L13-L21) `get_export_filters`

---

<a id="f-perm-flow-374"></a>

### F-PERM-FLOW-374 · Changing one property of a permission rule

`permission` · trigger `api:frappe.core.page.permission_manager.permission_manager.update (System Manager only); setup and regional code in erpnext and hrms` · applies to Custom DocPerm · confidence high

Custom permission rows are first created from the standard ones if the type has none. One custom row is then looked up by type, role and level, without regard to its owner-only mark, and the named property is set to the given value and saved ignoring permissions; if no row matches, nothing is changed. Unless the caller turns validation off, the permission set of the whole type is validated afterwards. The function reports that a refresh is needed only when this call created the custom rows.

**Refused when**

- The validation of the permission set can refuse the change (its rules belong to the DocType validation).

**Edge cases**

- The `if_owner` argument is accepted but does not select the row.
- A missing value is written as empty, which switches the property off.

**Evidence** [permissions.py L687–711](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L687-L711) `update_permission_property`; [custom_docperm.py L47–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L47-L50) `update_custom_docperm`

---

<a id="f-perm-flow-375"></a>

### F-PERM-FLOW-375 · Guards of the permission manager update

`permission` · trigger `api:frappe.core.page.permission_manager.permission_manager.update` · applies to Custom DocPerm · confidence high

Only a System Manager may call it. Setting `report` to 1 while the owner-only argument is 1 is refused. After switching `if_owner` on, the `report` property of the same type, role and level is set to 0. The cache of the type is cleared after the database commit, and the caller is told to refresh when custom rows were created.

**Refused when**

- Refused when the `report` right would be granted on an owner-only rule.

**Evidence** [permission_manager.py L121–158](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/page/permission_manager/permission_manager.py#L121-L158) `update`; [permissions.py L700–711](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L700-L711) `update_permission_property`

---

<a id="f-perm-flow-376"></a>

### F-PERM-FLOW-376 · Creating custom permission rows from the standard ones

`permission` · trigger `called-by:update_permission_property, add_permission, permission manager remove, Role disabling code` · applies to Custom DocPerm, DocPerm · confidence high

When a type has no custom permission row at all, every standard permission row of the type is copied into a new custom row, inserted ignoring permissions, and the function reports that a copy was made. When any custom row exists nothing is done and nothing is reported.

**Edge cases**

- A type without standard rows stays without custom rows but is still reported as copied.

**Evidence** [permissions.py L714–718](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L714-L718) `setup_custom_perms`; [permissions.py L761–766](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L761-L766) `copy_perms`

---

<a id="f-perm-flow-377"></a>

### F-PERM-FLOW-377 · Adding a permission rule for a role

`permission` · trigger `api:frappe.core.page.permission_manager.permission_manager.add (System Manager only); User Type controller; setup and regional code in erpnext and hrms` · applies to Custom DocPerm · confidence medium

Custom rows are first created from the standard ones if the type has none. If a custom row for the type, role and level without the owner-only mark already exists, only a notice is shown and nothing is returned. Otherwise a new custom row is saved with the given right set to 1 (`read` when none is given), the permission set of the type is validated, and the name of the new row is returned. The level defaults to 0. Because the row definition defaults `read` and `export` to 1, the new rule also grants those two.

**Refused when**

- The save or the validation of the permission set can refuse the new rule.

**Edge cases**

- The save does not skip permission checks, so the caller needs the right to create custom permission rows.

**Evidence** [permissions.py L721–758](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L721-L758) `add_permission`; [custom_docperm.json L83–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L83-L84) `<module>`; [custom_docperm.json L182–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L182-L183) `<module>`

---

<a id="f-perm-flow-378"></a>

### F-PERM-FLOW-378 · Restoring the standard permissions of a type

`permission` · trigger `api:frappe.core.page.permission_manager.permission_manager.reset (System Manager only); reset permissions command` · applies to Custom DocPerm · confidence high

The cached notification counts of the type are removed and every custom permission row of the type is deleted by force and ignoring permissions, so the standard rows take effect again.

**Edge cases**

- Rules that exist only as custom rows are lost.

**Evidence** [permissions.py L769–775](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L769-L775) `reset_perms`

---

<a id="f-perm-flow-379"></a>

### F-PERM-FLOW-379 · Link targets of a type that respect user permissions

`permission` · trigger `called-by:permission manager listing (get_permissions)` · applies to all documents · confidence high

The result is the type itself together with the targets of its link fields that are not marked to ignore user permissions and whose target is not the placeholder `[Select]`, each listed once in no particular order.

**Evidence** [permissions.py L778–788](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L778-L788) `get_linked_doctypes`

---

<a id="f-perm-flow-380"></a>

### F-PERM-FLOW-380 · Document name from a document or a name

`data-model` · trigger `called-by:has_permission when looking up shares` · applies to all documents · confidence medium

An empty input gives nothing, a text value is taken as the name itself, and any other value is treated as a document whose name is returned as text.

**Edge cases**

- A numeric name passed directly is not text, so it is treated as a document and fails for lack of a name.

**Evidence** [permissions.py L791–794](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L791-L794) `get_doc_name`

---

<a id="f-perm-flow-381"></a>

### F-PERM-FLOW-381 · The set of rights of a type

`permission` · trigger `called-by:get_role_permissions, allow_everything, user permission boot data, Permitted Documents For User report` · applies to Permission Type · confidence high

Without a type the set is the standard rights: `select`, `read`, `write`, `create`, `delete`, `submit`, `cancel`, `amend`, `print`, `email`, `report`, `import`, `export` and `share`. With a type its custom permission types are appended, ordered by name and without duplicates.

**Porting notes**

- The map of custom permission types is cached for the whole site.

**Evidence** [permissions.py L797–801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L797-L801) `get_rights`; [permissions.py L13–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L13-L28) `<module>`; [permission_type.py L153–163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/permission_type/permission_type.py#L153-L163) `get_doctype_ptype_map`

---

<a id="f-perm-flow-382"></a>

### F-PERM-FLOW-382 · Granting every right

`permission` · trigger `called-by:get_role_permissions for Administrator` · applies to all document types · confidence high

The result grants 1 for every right of the given type, standard and custom. It contains no owner-only information.

**Evidence** [permissions.py L804–806](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L804-L806) `allow_everything`

---

<a id="f-perm-flow-383"></a>

### F-PERM-FLOW-383 · Allowed records of a user permission list within a scope

`permission` · trigger `called-by:has_user_permission, share visibility check, default values for new documents, client link filtering counterparts and erpnext reports` · applies to User Permission · confidence high

From the permissions a user holds on one type, those that are unscoped or scoped to the given type (`applicable_for`) give the allowed records. When the default is also asked for, it is the record of an applicable permission marked default (the last such wins), or the record of an applicable permission when the whole list has exactly one entry. The plain variant returns only the allowed records.

**Edge cases**

- An empty list of allowed records means that no restriction applies in this scope, not that nothing is allowed; callers test it that way.

**Evidence** [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="f-perm-flow-384"></a>

### F-PERM-FLOW-384 · Validating the parent for a child table permission check

`permission` · trigger `called-by:has_permission for child table types` · applies to all documents · confidence high

A child row given by name is read for its parent, parent type and parent field. When a child row is available its parent type replaces whatever the caller passed. A parent type is required, must not itself be a child type and must have at least one table field (computed ones included) holding the child type. For a specific row the parent field must be present and be one of those fields. Each failure denies the permission and records the reason.

**Refused when**

- Denied when no parent type is known.
- Denied when the parent type is a child type or has no table field of the child type.
- Denied when the row has no parent field.
- Denied when the parent field of the row is not a table field of the child type.

**Edge cases**

- A row name that does not exist is treated like no row, so only the type-level check on the passed parent type remains.

**Evidence** [permissions.py L846–900](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L846-L900) `has_child_permission`

**Tests cited** `TestPermissions.test_child_permission_error_reports_parent_doctype`

---

<a id="f-perm-flow-385"></a>

### F-PERM-FLOW-385 · Permission level of a child table and delegation to the parent

`permission` · trigger `called-by:has_permission for child table types` · applies to all documents · confidence high

For a specific row whose table field has a permission level above 0, the user must hold that level on the parent type for the requested right (`read` is used when `select` is asked); otherwise the permission is denied. The same right is then checked on the parent type and parent document, or on the parent type alone when no row was given.

**Refused when**

- Denied when the user lacks the permission level of the table field.

**Edge cases**

- The request to ignore shares made to the outer check is not passed on to the parent check.

**Evidence** [permissions.py L902–930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L902-L930) `has_child_permission`; [meta.py L746–754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L746-L754) `Meta.get_permlevel_access`

**Tests cited** `TestPermissions.test_child_permissions`

---

<a id="f-perm-flow-386"></a>

### F-PERM-FLOW-386 · System user test and access to the framework app

`permission` · trigger `called-by:get_roles, request and e-mail code; has_permission hook of the framework app screen entry` · applies to User · confidence high

A system user is one whose `user_type` is System User; without a user the session user is tested. Access to the app is granted only when the session user holds the role System Manager and is a system user.

**Evidence** [permissions.py L933–934](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L933-L934) `is_system_user`; [permissions.py L981–985](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L981-L985) `check_app_permission`

---

<a id="f-perm-flow-387"></a>

### F-PERM-FLOW-387 · Permission check that hides whether a document exists

`permission` · trigger `called-by:Document permission failure handling, form loading of a missing document, web forms, frappe.has_permission on a refused document, missing-document error masking` · applies to all documents · confidence high

The type-level right (`read` by default) is required, ignoring shares. When it is refused, the permission error is passed on with tracebacks disabled and only the messages produced by this check remain. When it succeeds, the messages collected before the check are restored.

**Refused when**

- A permission error is raised when the user lacks the right on the type.

**Evidence** [permissions.py L937–951](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L937-L951) `check_doctype_permission`

---

<a id="f-perm-flow-388"></a>

### F-PERM-FLOW-388 · Missing document errors are masked from unauthorised users

`permission` · trigger `request error handler (app.handle_exception) and website error handler` · applies to all documents · confidence high

Before an error is handled, a missing-document error that names a document type is tested against the user's read right on that type. If the user has none, the handler receives the permission error instead of the missing-document error; in every other case it receives the original error.

**Evidence** [permissions.py L954–970](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L954-L970) `handle_does_not_exist_error`; [permissions.py L961–968](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L961-L968) `handle_does_not_exist_error.wrapper`; [app.py L363–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/app.py#L363-L364) `handle_exception`; [serve.py L26–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/serve.py#L26-L27) `handle_exception`

---

<a id="f-perm-flow-389"></a>

### F-PERM-FLOW-389 · Sharing a document from the client

`permission` · trigger `api:frappe.share.add (form sidebar share dialog)` · applies to DocShare · confidence high

The target user must first be visible to the caller under the caller's own user permissions. The share is then created or updated with read on, and write, submit, share and everyone off unless given, and without notification unless asked. Further keyword values are passed on as custom rights.

**Refused when**

- Refused as user not found when the target is hidden from the caller.

**Edge cases**

- The remote call layer removes any `flags` or `ignore_permissions` argument before the call, so a client cannot switch off the sharer check.

**Evidence** [share.py L21–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L21-L47) `add`; [__init__.py L1210–1214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1210-L1214) `get_newargs`

**Tests cited** `TestDocShare.test_share_respects_user_permissions_on_target`

---

<a id="f-perm-flow-390"></a>

### F-PERM-FLOW-390 · Users hidden by user permissions are reported as missing

`permission` · trigger `called-by:share add, share set_permission when granting, assignment creation` · applies to DocShare, User Permission · confidence high

When the caller has user permissions on User that are unscoped or scoped to User, and a target user is given that is not among them, the request fails with the same error as for a user that does not exist. With no such permissions, or with no target user, the check passes.

**Refused when**

- Refused as not found when the target user is outside the caller's user permissions.

**Evidence** [share.py L50–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L50-L57) `validate_user_access`

**Tests cited** `TestDocShare.test_share_respects_user_permissions_on_target`, `TestDocShare.test_share_can_be_revoked_for_user_hidden_by_user_permissions`

---

<a id="f-perm-flow-391"></a>

### F-PERM-FLOW-391 · Creating or updating a share

`permission` · trigger `api:frappe.share.add and frappe.share.set_permission; server callers such as assignment, User creation, flow sessions, hrms, lending and erpnext` · applies to DocShare · confidence high

The user defaults to the session user. Read is always set to 1; write, submit and share are taken as whole numbers from the arguments, and each custom permission type of the document type is set only when it is passed. Unless the caller flags the sharer check off (`ignore_share_permission`), the sharer's rights are verified. The existing share for the user, or the everyone share when everyone is set, is updated, otherwise a new one is made, and it is saved ignoring permissions.

**Edge cases**

- Updating an existing share overwrites read, write, submit and share, so a right that is not passed again is switched off; custom rights not passed keep their value.

**Evidence** [share.py L60–93](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L60-L93) `add_docshare`

**Tests cited** `TestDocShare.test_add`, `TestDocShare.test_share_with_everyone`

---

<a id="f-perm-flow-393"></a>

### F-PERM-FLOW-393 · Notification and following after sharing

`automation` · trigger `called-by:add_docshare` · applies to DocShare · confidence high

After saving, a share notification is requested for the target user; whether one is actually sent is decided by [F-PERM-FLOW-394](/kb/rules/f-perm-flow-4/#f-perm-flow-394). The target then starts following the document if their user setting `follow_shared_documents` is on, except when a user record is being shared with that same user.

**Edge cases**

- For an everyone share the follow step still runs for the passed user, or for the session user when none was passed.

**Evidence** [share.py L94–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L94-L101) `add_docshare`

---

<a id="f-perm-flow-394"></a>

### F-PERM-FLOW-394 · When a share notification is sent

`automation` · trigger `called-by:add_docshare` · applies to DocShare, Notification Log · confidence high

A notification of type Share, naming the sharing session user, the document type and the document title, is queued for the target user. It is sent only when the target user, type and document name are all present, the share is not for everyone and notification was requested. Creating the log then skips a target who is disabled, is Guest or has switched notifications off, and no log is created when the target is the sharing user, because Share is not a type delivered to the actor.

**Porting notes**

- The notification is created through the notification queue helper, not in the sharing call itself.

**Evidence** [share.py L281–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L281-L302) `notify_assignment`; [notification_log.py L170–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/notification_log/notification_log.py#L170-L178) `make_notification_logs`; [notification_log.py L195–201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/notification_log/notification_log.py#L195-L201) `_get_user_ids`; [hooks.py L109–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L109-L109) `<module>`

---

<a id="f-perm-flow-395"></a>

### F-PERM-FLOW-395 · Removing a share

`permission` · trigger `called-by:hrms approver changes, erpnext Project member removal, a data patch and other server code` · applies to DocShare · confidence high

The share of the given user for the document is looked up and deleted if found; nothing happens otherwise. Flags passed by the caller go to the deletion.

**Edge cases**

- Deleting a share requires the share right on the document unless the caller flags the check off, and adds an unshared comment to the document.

**Open questions**

- Whether passing an empty user would match the share with everyone depends on the database filter layer and was not established.

**Evidence** [share.py L104–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L104-L108) `remove`; [docshare.py L83–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L83-L92) `DocShare.on_trash`

**Tests cited** `TestDocShare.test_remove_share`

---

<a id="f-perm-flow-396"></a>

### F-PERM-FLOW-396 · Changing one shared right from the client

`permission` · trigger `api:frappe.share.set_permission (share dialog checkboxes)` · applies to DocShare · confidence high

The visibility of the target user to the caller is checked only when the value is truthy as a whole number, so a right can still be revoked from a hidden user. The single right of the share is then changed.

**Refused when**

- Refused as user not found when granting to a user hidden from the caller.

**Evidence** [share.py L111–123](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L111-L123) `set_permission`

**Tests cited** `TestDocShare.test_share_can_be_revoked_for_user_hidden_by_user_permissions`

---

<a id="f-perm-flow-397"></a>

### F-PERM-FLOW-397 · Changing one right of a share

`permission` · trigger `called-by:set_permission and flow session unsharing` · applies to DocShare · confidence high

Unless flagged off, the caller must be able to share the document and, when granting, must pass the check for the granted right. If no share exists for the user (or for everyone), granting creates one with that right through the normal share creation, which also gives read and sends no notification, and revoking does nothing. If a share exists, the right is set and saved ignoring permissions; revoking read also revokes write, submit and share. A share left without any of read, write, submit and share is deleted.

**Edge cases**

- A share that holds only a custom right is deleted by this cleanup.
- Revoking write while submit stays on has no lasting effect, because saving the share switches write on again.

**Evidence** [share.py L126–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L126-L160) `set_docshare_permission`; [docshare.py L41–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L41-L45) `DocShare.cascade_permissions_downwards`

**Tests cited** `TestDocShare.test_set_permission`, `TestDocShare.test_share_with_submit_perm`

---

<a id="f-perm-flow-398"></a>

### F-PERM-FLOW-398 · Listing the users a document is shared with

`permission` · trigger `api:frappe.share.get_users (share dialog, erpnext Project); desk form loading (get_docinfo)` · applies to DocShare · confidence high

The document is loaded, and every share row of it is returned, with all columns, when the session user may read the document; otherwise an empty list is returned without any message.

**Evidence** [share.py L163–167](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L163-L167) `get_users`; [share.py L170–180](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L170-L180) `_get_users`

---

<a id="f-perm-flow-399"></a>

### F-PERM-FLOW-399 · Documents of a type shared with a user

`permission` · trigger `called-by:has_permission, list and report queries, link permission check, File, Event and activity code` · applies to DocShare · confidence high

The names returned are those of shares of the given document type that have every requested right set (`read` by default) and that belong to the user (the session user by default) or are shared with everyone. Guest does not receive everyone shares. Extra filters and a row limit are applied when given, and no ordering is applied.

**Evidence** [share.py L183–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L183-L214) `get_shared`

**Tests cited** `TestDocShare.test_list_permission`, `TestDocShare.test_doc_permission`

---

<a id="f-perm-flow-400"></a>

### F-PERM-FLOW-400 · Types with shared documents

`permission` · trigger `called-by:user permission boot data (utils.user)` · applies to DocShare · confidence high

The result is each document type once for which some share belongs to the user (the session user by default) or is shared with everyone, whatever rights it grants. Unlike the document lookup, Guest is not excluded from everyone shares here.

**Evidence** [share.py L217–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L217-L228) `get_shared_doctypes`

---

<a id="f-perm-flow-401"></a>

### F-PERM-FLOW-401 · Finding the existing share of a document

`data-model` · trigger `called-by:add_docshare, set_docshare_permission and flow session sharing` · applies to all document types · confidence high

When everyone is set, the share looked up is the everyone share of the document, whatever user was passed; otherwise it is the share of the given user. Only one matching record name is returned.

**Evidence** [share.py L231–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L231-L241) `get_share_name`

---

<a id="f-perm-flow-402"></a>

### F-PERM-FLOW-402 · A sharer cannot give more than they hold

`permission` · trigger `called-by:add_docshare and set_docshare_permission` · applies to DocShare · confidence high

Sharing requires the `share` right on the document. When rights are being granted, each of read, write, submit and the custom permission types of the type that is granted must also be held by the sharer on that document. The `share` right itself needs no second test, and with no rights given only the first check is made.

**Refused when**

- Refused with a permission error when the sharer has no share right on the document.
- Refused with a permission error when granting a right the sharer does not hold on the document.

**Edge cases**

- A share creation always grants read, so the sharer must be able to read.
- When document sharing is disabled globally the share right itself is denied to everyone but Administrator.

**Evidence** [share.py L244–278](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L244-L278) `check_share_permission`; [permissions.py L108–114](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L108-L114) `has_permission`

**Tests cited** `TestDocShare.test_permission_to_share`, `TestDocShare.test_cannot_share_without_permission`

---

<a id="f-perm-flow-403"></a>

### F-PERM-FLOW-403 · Which day starts the week

`defaulting` · trigger `called-by:week start and end calculations` · applies to all documents · confidence high

The first day of the week is taken from the Language record of the current user language, failing that from the site default of the same name, and failing that is Sunday. Its index counts Sunday as 0 through Saturday as 6.

**Settings**

- System Settings and Language `first_day_of_the_week` (default Sunday).

**Porting notes**

- The answer depends on the language of the requesting user, so two users can get different week boundaries.

**Evidence** [data.py L107–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L107-L108) `get_start_of_week_index`; [data.py L97–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L97-L104) `<module>`; [locale.py L33–39](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L33-L39) `get_first_day_of_the_week`; [locale.py L42–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L42-L52) `get_locale_value`

---

<a id="f-perm-flow-404"></a>

### F-PERM-FLOW-404 · What counts as an invalid date value

`validation` · trigger `called-by:getdate and get_datetime; server scripts` · applies to all documents · confidence high

A value is invalid when it is not text, is empty, or starts with 0001-01-01 or 0000-00-00.

**Evidence** [data.py L111–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L111-L116) `is_invalid_date_string`

---

<a id="f-perm-flow-405"></a>

### F-PERM-FLOW-405 · Converting a value to a date

`calculation` · trigger `called-by:date handling across the framework and applications; server scripts` · applies to all documents · confidence high

A missing or empty value gives today in the system time zone. A date and time value is cut to its date and a date value is returned unchanged. Other invalid values (non-text, or text starting with a zero date) give nothing. Text is read as ISO format first and otherwise by a tolerant parser, which reads the day first only when the caller asks.

**Refused when**

- Refused with an invalid date message when the tolerant parser cannot read the text.

**Edge cases**

- Zero or other empty non-date values give today, not nothing.
- The day-first option has no effect on text in ISO format.

**Evidence** [data.py L119–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L148) `getdate`; [safe_exec.py L1044–1068](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L1044-L1068) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-406"></a>

### F-PERM-FLOW-406 · Converting a value to a date and time

`calculation` · trigger `called-by:date handling across the framework and applications; server scripts` · applies to all documents · confidence high

A missing value (nothing at all) gives the current time of the system time zone. A date and time or a duration is returned unchanged and a date becomes midnight. Invalid values, including empty text and zero dates, give nothing. Text is read as ISO format first and otherwise by a tolerant parser.

**Edge cases**

- Empty text gives nothing here but today in the date conversion.
- Unreadable text raises the parser error unchanged, without a user message.
- A list or tuple is handed as one argument to the constructor, which cannot succeed.

**Evidence** [data.py L151–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L185) `get_datetime`

**Tests cited** `TestDateUtils.test_get_datetime`, `TestDateUtils.test_get_datetime_tz_aware`

---

<a id="f-perm-flow-407"></a>

### F-PERM-FLOW-407 · Converting a value to a time of day duration

`calculation` · trigger `called-by:time handling; server scripts` · applies to all documents · confidence high

A duration is returned unchanged and an empty value counts as `0:0:0`. A time value or text parsed as a time gives the duration since midnight from its hours, minutes, seconds and microseconds, so a date in the text is ignored. When the parser complains about a day or about the hour being out of range, the text is read as a duration instead, optionally with a number of days. Any failure gives nothing.

**Refused when**

- A parser error unrelated to days or hours is re-raised inside the function and caught at once, so the caller only receives nothing.

**Evidence** [data.py L188–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L188-L218) `get_timedelta`; [data.py L2882–2889](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2882-L2889) `parse_timedelta`

**Tests cited** `TestDateUtils.test_get_timedelta`, `TestTimeDeltaUtils.test_parse_timedelta`

---

<a id="f-perm-flow-408"></a>

### F-PERM-FLOW-408 · Time text to duration

`calculation` · trigger `called-by:time formatting code; server scripts` · applies to all documents · confidence high

A time value or time text is turned into the duration since midnight from its hours, minutes, seconds and microseconds, ignoring any date part; any other value is returned unchanged. Unlike the sibling conversion, unreadable text raises an error.

**Evidence** [data.py L221–235](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L221-L235) `to_timedelta`

**Tests cited** `TestDateUtils.test_to_timedelta`

---

<a id="f-perm-flow-409"></a>

### F-PERM-FLOW-409 · Adding a period to a date

`calculation` · trigger `called-by:add_days, add_months, add_years, scheduling and period code across applications; server scripts` · applies to all documents · confidence high

A missing date (nothing at all) means the current date and time of the system time zone. The given years, months, weeks, days, hours, minutes and seconds (each 0 by default, possibly negative) are added together by calendar arithmetic (relativedelta). A text input gives a text result, and the caller can also ask for text. Text output is `%Y-%m-%d`, or `%Y-%m-%d %H:%M:%S.%f` when the input text contains a space, hours are non-zero or the caller asks for date and time.

**Refused when**

- Refused with an invalid date message when the text cannot be parsed.

**Edge cases**

- For a date-only text input, added minutes or seconds are dropped from the result because only hours switch on the time part.
- Month and year additions that overshoot the end of a month land on its last day (behaviour of relativedelta).
- Empty text converts to nothing and the addition then fails without a user message.

**Evidence** [data.py L283–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L283-L322) `add_to_date`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`

**Tests cited** `TestDateUtils.test_add_date_utils`

---

<a id="f-perm-flow-410"></a>

### F-PERM-FLOW-410 · Adding days, months or years

`calculation` · trigger `called-by:date arithmetic across applications; server scripts` · applies to all documents · confidence high

Each helper adds its single unit, which may be negative, through the general period addition, with the same input and output conventions.

**Evidence** [data.py L325–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L327) `add_days`; [data.py L330–332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L330-L332) `add_months`; [data.py L335–337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L335-L337) `add_years`

**Tests cited** `TestDateUtils.test_add_date_utils`

---

<a id="f-perm-flow-411"></a>

### F-PERM-FLOW-411 · Difference in days

`calculation` · trigger `called-by:date arithmetic across applications; server scripts` · applies to all documents · confidence high

Both values are converted to dates and the result is the first minus the second in whole days, negative when the first is earlier. Times of day are ignored.

**Edge cases**

- A missing value counts as today, because of the date conversion.
- A zero date converts to nothing and the subtraction fails.

**Evidence** [data.py L340–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L342) `date_diff`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L126–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L135) `getdate`

---

<a id="f-perm-flow-412"></a>

### F-PERM-FLOW-412 · Difference in months counted inclusively

`calculation` · trigger `called-by:auto repeat scheduling, recurring event expansion, reports; server scripts` · applies to all documents · confidence high

Both values are converted to dates and the result is the year difference times 12 plus the month difference plus 1. Days of the month are ignored, so two dates in the same month give 1.

**Edge cases**

- A missing value counts as today.
- An end month before the start month gives zero or a negative number.

**Formula**

(year of end - year of start) * 12 + month of end - month of start + 1

**Evidence** [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

---

<a id="f-perm-flow-413"></a>

### F-PERM-FLOW-413 · Differences between moments

`calculation` · trigger `called-by:duration calculations across applications; server scripts` · applies to all documents · confidence high

Both values are converted to date and time and subtracted, first minus second, giving a duration. The other forms express it in seconds, or in hours as seconds divided by 3600 and rounded to 6 decimals.

**Edge cases**

- A missing value counts as now; empty text converts to nothing and the subtraction fails.

**Formula**

hours = round(seconds / 3600, 6)

**Evidence** [data.py L357–359](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L357-L359) `time_diff`; [data.py L362–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L362-L364) `time_diff_in_seconds`; [data.py L367–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L367-L369) `time_diff_in_hours`; [data.py L165–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L165-L178) `get_datetime`

---

<a id="f-perm-flow-414"></a>

### F-PERM-FLOW-414 · System time zone and current time

`defaulting` · trigger `called-by:every current date and time read; server scripts` · applies to all documents · confidence high

The current time is the wall clock of the system time zone, returned without zone information. The zone is the system setting `time_zone`, and Asia/Kolkata when that is empty.

**Settings**

- System Settings `time_zone`; fallback Asia/Kolkata.

**Porting notes**

- Stored date and time values are naive local times of this zone.

**Evidence** [data.py L372–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L372-L374) `now_datetime`; [data.py L389–391](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L389-L391) `get_system_timezone`

---

<a id="f-perm-flow-415"></a>

### F-PERM-FLOW-415 · Timestamp of the start of a day

`calculation` · trigger `called-by:utilities and server scripts` · applies to all documents · confidence high

The value is converted to a date (today when missing) and the Unix timestamp of the start of that day is returned, computed in the local time of the server process, not in the system time zone setting.

**Edge cases**

- A time of day in the input is discarded.

**Evidence** [data.py L377–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L377-L381) `get_timestamp`

---

<a id="f-perm-flow-416"></a>

### F-PERM-FLOW-416 · Estimated time remaining

`calculation` · trigger `called-by:server scripts (exposed utility)` · applies to all document types · confidence high

The elapsed seconds from the start time to now are multiplied by (100 minus the percent complete) divided by the percent complete, and returned as duration text.

**Edge cases**

- A percent of 0 is not guarded and raises a division error.
- A percent above 100 gives a negative duration.

**Formula**

remaining seconds = (100 - percent) / percent * elapsed seconds

**Evidence** [data.py L384–386](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L384-L386) `get_eta`; [safe_exec.py L1044–1068](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L1044-L1068) `<module>`

---

<a id="f-perm-flow-417"></a>

### F-PERM-FLOW-417 · Converting from UTC to a time zone

`calculation` · trigger `called-by:time zone display, the current time in a given zone, and UTC to system time conversion; server scripts` · applies to all documents · confidence high

A value without zone information is taken to be UTC and converted to the requested zone, and the result keeps the zone information. When the zone name is unknown, the value is returned in its original zone. One variant converts the current moment to a given zone and another converts a value to the system time zone.

**Edge cases**

- A value that already carries a zone is converted from that zone.

**Evidence** [data.py L394–401](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L394-L401) `convert_utc_to_timezone`; [data.py L404–407](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L404-L407) `get_datetime_in_timezone`; [data.py L410–413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L410-L413) `convert_utc_to_system_timezone`

---

<a id="f-perm-flow-418"></a>

### F-PERM-FLOW-418 · Now and today as text

`defaulting` · trigger `called-by:timestamps and date defaults across applications; server scripts` · applies to all documents · confidence high

The current moment is returned as `%Y-%m-%d %H:%M:%S.%f` text in the system time zone. When the flag `current_date` is set, only this function replaces the date part with that date, keeping the real clock time. The today and date helpers give `%Y-%m-%d` of the real system clock and the time helper gives `%H:%M:%S.%f`, including microseconds.

**Edge cases**

- The override flag does not affect the date-only helpers.

**Evidence** [data.py L416–425](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L416-L425) `now`; [data.py L428–430](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L428-L430) `nowdate`; [data.py L433–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L433-L435) `today`; [data.py L457–459](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L457-L459) `nowtime`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`

---

<a id="f-perm-flow-419"></a>

### F-PERM-FLOW-419 · Abbreviation of a name

`naming` · trigger `called-by:print template emitter and avatar or label code` · applies to User · confidence high

The name is split on single spaces and the first letter of each non-empty word is collected until the maximum length, 2 by default, is reached. When nothing is collected the result is a question mark.

**Evidence** [data.py L438–454](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L438-L454) `get_abbr`

---

<a id="f-perm-flow-420"></a>

### F-PERM-FLOW-420 · First day of a month with offsets

`calculation` · trigger `called-by:period calculations across applications; server scripts` · applies to all documents · confidence high

The value is converted to a date (today when missing). The month offset is added to its month, carrying whole years in either direction, and the year offset is added to the year; day 1 of that month is returned, as `%Y-%m-%d` text when asked.

**Formula**

carry, m = divmod(month + d_months - 1, 12); result = date(year + d_years + carry, m + 1, 1)

**Evidence** [data.py L471–486](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L471-L486) `get_first_day`

---

<a id="f-perm-flow-421"></a>

### F-PERM-FLOW-421 · Start of a calendar quarter

`calculation` · trigger `called-by:period calculations, auto e-mail report date ranges and timespan filters` · applies to all documents · confidence high

The value is converted to a date (today when missing) and the first day of its calendar quarter (January, April, July or October, day 1) is returned, as text when asked.

**Edge cases**

- Quarters follow the calendar year, not a fiscal year.

**Evidence** [data.py L499–507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L499-L507) `get_quarter_start`

---

<a id="f-perm-flow-422"></a>

### F-PERM-FLOW-422 · Start of a calendar year

`calculation` · trigger `called-by:period calculations and timespan filters` · applies to all document types · confidence high

The value is converted to a date and 1 January of its year is returned, as `%Y-%m-%d` text when asked.

**Edge cases**

- This is the calendar year, not a fiscal year.

**Evidence** [data.py L551–555](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L551-L555) `get_year_start`; [data.py L67–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L67) `<module>`

---

<a id="f-perm-flow-423"></a>

### F-PERM-FLOW-423 · Start and end of a week

`calculation` · trigger `called-by:period calculations, auto e-mail report date ranges and timespan filters; server scripts` · applies to all documents · confidence high

The value is converted to a date and its weekday index is taken with Sunday as 0. The week start is found by moving back by that index minus the index of the configured first day, adding 7 when the difference is negative. The week ends 6 days after its start. Both can be returned as text.

**Formula**

offset = (day index - index of first day), plus 7 if negative; start = date - offset; end = start + 6

**Evidence** [data.py L518–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L518-L525) `get_first_day_of_week`; [data.py L528–535](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L528-L535) `get_week_start_offset_days`; [data.py L538–540](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L538-L540) `get_normalized_weekday_index`; [data.py L566–573](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L566-L573) `get_last_day_of_week`

**Tests cited** `TestDateUtils.test_first_day_of_week`, `TestDateUtils.test_last_day_of_week`

---

<a id="f-perm-flow-424"></a>

### F-PERM-FLOW-424 · Last day of a month and month end test

`calculation` · trigger `called-by:period calculations across the framework and applications; server scripts` · applies to all documents · confidence high

The last day of a month is the first day of the following month minus one day. A date is the month end when, compared as dates, it equals the last day of its own month.

**Edge cases**

- A missing value counts as today, through the first day calculation.

**Evidence** [data.py L576–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L576-L581) `get_last_day`; [data.py L584–587](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L584-L587) `is_last_day_of_the_month`; [data.py L476–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L476-L481) `get_first_day`

**Tests cited** `TestDateUtils.test_is_last_day_of_the_month`

---

<a id="f-perm-flow-425"></a>

### F-PERM-FLOW-425 · End of a calendar quarter and year

`calculation` · trigger `called-by:period calculations and timespan filters` · applies to all documents · confidence high

The value is converted to a date (today when missing). The quarter end is the last day of the first of the months 3, 6, 9 and 12 of that year whose month end is on or after the date. The year end is 1 January of the next year minus one day. Both can be returned as `%Y-%m-%d` text.

**Edge cases**

- These are calendar quarters and years, not fiscal ones.

**Evidence** [data.py L600–617](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L600-L617) `get_quarter_ending`; [data.py L630–639](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L630-L639) `get_year_ending`; [data.py L67–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L67) `<module>`

---

<a id="f-perm-flow-426"></a>

### F-PERM-FLOW-426 · Converting a value to a time of day

`calculation` · trigger `called-by:time formatting, list query conversion, backups and applications` · applies to all documents · confidence high

A date and time gives its time part, a time is returned unchanged, and a duration is added to the earliest representable moment so that only the clock part remains (whole days are dropped). Text is read as ISO time first and then by the tolerant parser. When that parser complains about a day or about the hour being out of range, the text is read as a duration and reduced to its clock part.

**Refused when**

- Any other parser error is raised to the caller unchanged, without a user message.

**Edge cases**

- A missing value is not handled and fails.

**Evidence** [data.py L642–665](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L642-L665) `get_time`; [data.py L2882–2889](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2882-L2889) `parse_timedelta`

**Tests cited** `TestDateUtils.test_get_time`

---

<a id="f-perm-flow-427"></a>

### F-PERM-FLOW-427 · Standard text forms of date and time

`calculation` · trigger `called-by:applications and a data patch` · applies to all documents · confidence high

Text input is first converted to a date and time; other values are formatted as they are. One helper returns `%Y-%m-%d %H:%M:%S.%f` and the other `%Y-%m-%d`.

**Edge cases**

- A date without a time is written with a zero time by the date and time form.
- A missing value, or text that converts to nothing, fails.

**Evidence** [data.py L668–672](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L668-L672) `get_datetime_str`; [data.py L675–679](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L675-L679) `get_date_str`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`

---

<a id="f-perm-flow-428"></a>

### F-PERM-FLOW-428 · Duration as clock text

`calculation` · trigger `no caller found in the searched sources` · applies to all documents · confidence high

Text input is first turned into a duration. Hours, minutes and seconds are derived from the seconds component of the duration and joined with colons without zero padding.

**Edge cases**

- Whole days and fractions of a second are dropped.
- A negative duration is shown through its non-negative seconds component.

**Evidence** [data.py L682–689](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L682-L689) `get_time_str`

---

<a id="f-perm-flow-429"></a>

### F-PERM-FLOW-429 · User date and time formats

`defaulting` · trigger `called-by:date and time formatting` · applies to all documents · confidence high

The date format and the time format of the current user language are looked up once per request and then reused. They come from the Language record, failing that the site default, and failing that `yyyy-mm-dd` and `HH:mm:ss`.

**Porting notes**

- The cached value is not refreshed if the language changes within the request.

**Evidence** [data.py L692–697](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L692-L697) `get_user_date_format`; [data.py L703–708](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L703-L708) `get_user_time_format`; [locale.py L15–21](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L15-L21) `get_date_format`; [locale.py L24–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L24-L30) `get_time_format`; [locale.py L48–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L48-L52) `get_locale_value`

---

<a id="f-perm-flow-430"></a>

### F-PERM-FLOW-430 · Formatting a date for display

`report` · trigger `called-by:list and query formatting, dashboard charts, help pages, applications and server scripts` · applies to all documents · confidence high

An empty value gives empty text. The value is converted to a date (day first only when asked), and the given format or the user date format is applied in the user language, with `mm` read as month and `Y` as year. When the locale is unknown or the format invalid, the date is written by replacing the month, day and four-digit year tokens with their plain equivalents.

**Refused when**

- Unreadable date text is refused by the date conversion.

**Open questions**

- A zero date converts to nothing before formatting; what the formatting library then prints was not established.

**Evidence** [data.py L711–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L739) `format_date`

---

<a id="f-perm-flow-431"></a>

### F-PERM-FLOW-431 · Formatting a time for display

`report` · trigger `called-by:form value formatting, list queries, auto e-mail reports, applications and server scripts` · applies to all documents · confidence high

An empty value gives empty text. The value is converted to a time of day and the given format or the user time format is applied in the user language. When the locale is unknown or the format invalid, the time is written as hours, minutes and seconds with `%H:%M:%S`.

**Edge cases**

- A zero duration or an empty text counts as empty and gives empty text.

**Evidence** [data.py L745–770](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L745-L770) `format_time`

---

<a id="f-perm-flow-432"></a>

### F-PERM-FLOW-432 · Formatting a date and time for display

`report` · trigger `called-by:data export, value formatters, print, activity and event code, applications and server scripts` · applies to all documents · confidence high

An empty value returns nothing at all (not empty text). The value is converted to a date and time. Without a format, the user date format (with `mm` read as month) and the user time format are joined by a space. The result is written in the user language; when the locale is unknown or the format invalid it falls back to `%Y-%m-%d %H:%M:%S`.

**Evidence** [data.py L773–798](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L773-L798) `format_datetime`

---

<a id="f-perm-flow-433"></a>

### F-PERM-FLOW-433 · Formatting a duration

`report` · trigger `called-by:value formatters, data import and export templates, query reports and list views, hrms` · applies to all documents · confidence high

The value is cut to a whole number of seconds (unreadable values count as 0) and split into days, hours, minutes and seconds, written as parts such as a number followed by d, h, m or s, separated by spaces, with zero parts left out. With `hide_days` no days are split off and hours may exceed 24. A negative value gets one leading minus.

**Edge cases**

- Zero gives empty text.

**Evidence** [data.py L801–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L801-L833) `format_duration`; [data.py L1183–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1183-L1192) `cint`

**Tests cited** `TestDateUtils.test_format_duration`

---

<a id="f-perm-flow-434"></a>

### F-PERM-FLOW-434 · Reading a duration text back to seconds

`calculation` · trigger `called-by:data import of Duration fields` · applies to all documents · confidence high

After the format check, the text is cut successively at `d`, `h`, `m` and `s`, and the number before each mark is added as days of 24 hours, hours of 60 minutes of 60 seconds, minutes of 60 seconds and seconds.

**Refused when**

- Text that does not match the duration form of days, hours, minutes and seconds is refused by the format check, naming the value.

**Edge cases**

- Empty text passes the check and gives 0.
- Negative text produced by the duration formatter is rejected by the check.

**Formula**

total = d*24*60*60 + h*60*60 + m*60 + s

**Evidence** [data.py L836–863](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L836-L863) `duration_to_seconds`; [data.py L866–870](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L866-L870) `validate_duration_format`

**Tests cited** `TestDateUtils.test_duration_to_sec`

---

<a id="f-perm-flow-435"></a>

### F-PERM-FLOW-435 · Accepted duration format

`validation` · trigger `called-by:duration_to_seconds` · applies to all documents · confidence high

A duration text must consist of optional day, hour, minute and second parts in that order, each a number followed by its letter. The hour, minute and second parts must be preceded by a space unless they start the text.

**Refused when**

- Refused when the text does not match the pattern, naming the value and the expected format.

**Edge cases**

- The day part is not separated by a space rule; negative values do not match.

**Evidence** [data.py L866–870](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L866-L870) `validate_duration_format`; [data.py L83–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L83-L83) `<module>`

---

<a id="f-perm-flow-436"></a>

### F-PERM-FLOW-436 · Weekday names

`data-model` · trigger `called-by:get_weekday, Google Calendar integration and applications` · applies to all documents · confidence high

The seven English weekday names are listed from Monday to Sunday.

**Evidence** [data.py L873–878](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L873-L878) `get_weekdays`

---

<a id="f-perm-flow-437"></a>

### F-PERM-FLOW-437 · Weekday of a date

`calculation` · trigger `called-by:assignment rules, flow assistant code, hrms and erpnext` · applies to all documents · confidence high

The English weekday name of the given value is returned; a missing value means the current moment of the system time zone, and text is converted to a date and time first. The list used starts on Monday regardless of the configured first day of the week.

**Evidence** [data.py L881–893](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L881-L893) `get_weekday`

---

<a id="f-perm-flow-438"></a>

### F-PERM-FLOW-438 · Month name of a date

`calculation` · trigger `no caller found in the searched sources` · applies to all documents · confidence high

The month name of the given value is taken from the standard calendar table; a missing value means the current moment, and text is converted to a date and time first. The user language is not applied.

**Evidence** [data.py L896–907](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L896-L907) `get_month`

---

<a id="f-perm-flow-439"></a>

### F-PERM-FLOW-439 · Past date ranges for named periods

`calculation` · trigger `called-by:Timespan, Previous and Next list filters (db_query and database query), erpnext lost quotations report, server scripts` · applies to all documents · confidence high

All ranges are pairs of dates relative to today in the system time zone and are matched by exact lower-case name. Last 7, 14, 30 and 90 days run from that many days before today up to and including today, so they cover one day more than the name says. Last week, month, quarter and year are the whole previous calendar period. Last 6 months runs from the start of the quarter holding the day 6 months ago to the end of the quarter holding the day 3 months ago.

**Edge cases**

- The last week follows the configured first day of the week.

**Evidence** [data.py L910–949](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L910-L949) `get_timespan_date_range`; [operator_map.py L134–134](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L134-L134) `func_timespan`

**Tests cited** `TestDateUtils.test_get_timespan_date_range`

---

<a id="f-perm-flow-440"></a>

### F-PERM-FLOW-440 · Current and future date ranges

`calculation` · trigger `called-by:Timespan and Next list filters` · applies to all documents · confidence high

Yesterday, today and tomorrow are single-day ranges. This week, month, quarter and year are whole calendar periods. Next 7, 14 and 30 days run from today to that many days ahead. Next week, month, quarter and year are the whole following periods. Next 6 months runs from the start of the quarter holding the day 3 months ahead to the end of the quarter holding the day 6 months ahead. An unknown name gives nothing.

**Edge cases**

- An unrecognised name, including a differently cased one, returns no range and callers that unpack it fail.

**Evidence** [data.py L950–1006](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L950-L1006) `get_timespan_date_range`

**Tests cited** `TestDateUtils.test_get_timespan_date_range`

---

<a id="f-perm-flow-441"></a>

### F-PERM-FLOW-441 · Turning Previous and Next filters into a period name

`data-model` · trigger `called-by:list query condition building (db_query)` · applies to all document types · confidence medium

For the operators other than Timespan, the period name is built from a direction word (`previous` becomes last, `next` stays next) followed by the unit translated from the filter value, and the matching date range is taken. A Timespan filter uses its value as the period name directly.

**Evidence** [data.py L910–915](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L910-L915) `get_timespan_date_range`; [db_query.py L1468–1482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1468-L1482) `get_date_range`

---

<a id="f-perm-flow-442"></a>

### F-PERM-FLOW-442 · Long date in the user language

`report` · trigger `called-by:auto e-mail reports and applications` · applies to all documents · confidence high

The value is converted to a date and written in the long form (or the requested form) in the current user language, English when none is set.

**Edge cases**

- A missing value means today.

**Evidence** [data.py L1009–1014](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1009-L1014) `global_date_format`

---

<a id="f-perm-flow-443"></a>

### F-PERM-FLOW-443 · Common members of two lists

`data-model` · trigger `called-by:report, page, desktop and chart role checks and applications` · applies to all documents · confidence high

The set of members present in both inputs is returned; it is empty, and therefore false, when there is none.

**Evidence** [data.py L1017–1019](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1017-L1019) `has_common`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-444"></a>

### F-PERM-FLOW-444 · Deprecated type casting by field type

`calculation` · trigger `called-by:Document.cast (used by Document.get_value, Document.validate_value and Document._sync_autoname_field)` · applies to all documents · confidence high

Currency, Float and Percent are converted to decimal numbers; Int and Check to whole numbers; Data, the text types, Select, Link and Dynamic Link to text; Date to a date; Datetime to a date and time; Time to a duration; other types are unchanged. A deprecation notice is printed unless the caller switches it off.

**Edge cases**

- An empty Date means today and a missing Datetime means now, while empty Datetime text gives nothing.
- A missing Time value stays missing.

**Evidence** [data.py L1022–1059](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1022-L1059) `cast_fieldtype`; [document.py L3705–3706](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3705-L3706) `Document.cast`; [document.py L3699–3703](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3699-L3703) `Document.get_value`; [document.py L2022–2025](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2022-L2025) `Document.validate_value`; [document.py L3414–3415](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3414-L3415) `Document._sync_autoname_field`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="f-perm-flow-445"></a>

### F-PERM-FLOW-445 · Casting a value by field type

`calculation` · trigger `called-by:database single value reads, list query and filter comparison code, print view, notifications, integrations and applications` · applies to all documents · confidence high

Currency, Float and Percent become decimal numbers (0 when unreadable). Int and Check first read the words true and false as booleans and then become whole numbers (0 when unreadable). Text types become text, with a missing value as empty text. An empty Date becomes 1 January of year 1 and an empty Datetime the start of that day. Time becomes a duration, and other types are unchanged. Database reads of single-type values use this function too, although the database module imports it under the name `cast_fieldtype`: reading one single value always converts it, while reading all values of a single type, or selected fields through the general value reader, converts them as described when conversion applies to the field.

**Edge cases**

- A zero date text is not empty, so it goes to the date conversion and gives nothing.
- A missing Time gives a zero duration; unreadable Time text gives nothing.
- A single value with no stored row is converted from a missing value, so reading it alone gives 0 for numbers and checks and 1 January of year 1 for a date; reading all values of a single type converts only stored rows.

**Evidence** [data.py L1062–1108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1062-L1108) `cast`; [database.py L50–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L50-L50) `<module>`; [database.py L760–768](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L760-L768) `Database.get_values_from_single`; [database.py L826–843](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L826-L843) `Database.get_singles_dict`; [database.py L936–947](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L936-L947) `Database.get_single_value`

**Tests cited** `TestFieldCasting.test_str_types`, `TestFieldCasting.test_date_types`, `TestFieldCasting.test_time_types`

---

<a id="f-perm-flow-446"></a>

### F-PERM-FLOW-446 · Converting to a decimal number

`calculation` · trigger `called-by:numeric handling everywhere in the framework and applications` · applies to all documents · confidence high

A missing value gives 0.0. Text has every comma removed and the value is converted to a floating point number. When a precision is given (including 0) the number is rounded to it with `rounded` and the optional rounding method; without one no rounding is applied. Any failure in conversion or rounding gives 0.0, except an unknown rounding method, which is raised to the caller.

**Refused when**

- An unknown rounding method name is raised to the caller instead of being turned into 0.0.

**Edge cases**

- Commas are always removed, so text using a comma as decimal separator is read wrongly.

**Evidence** [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`

**Tests cited** `TestRounding.test_normal_rounding`

---

<a id="f-perm-flow-447"></a>

### F-PERM-FLOW-447 · Converting to a whole number

`calculation` · trigger `called-by:numeric handling everywhere in the framework and applications` · applies to all documents · confidence high

A missing value gives the default (0 unless given). Otherwise the value is read as an integer, or failing that as a decimal number and cut toward zero. When both fail the default is returned.

**Evidence** [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestRounding.test_cint`

---

<a id="f-perm-flow-448"></a>

### F-PERM-FLOW-448 · Floor and ceiling

`calculation` · trigger `called-by:applications and framework code` · applies to all documents · confidence high

The value is converted to a decimal number (zero when unreadable) and rounded down or up to a whole number. Any failure gives 0.

**Evidence** [data.py L1195–1201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1195-L1201) `floor`; [data.py L1204–1210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1204-L1210) `ceil`

**Tests cited** `TestMathUtils.test_floor`

---

<a id="f-perm-flow-449"></a>

### F-PERM-FLOW-449 · Converting to text

`calculation` · trigger `called-by:text handling everywhere` · applies to all documents · confidence high

Text is returned unchanged, a missing value becomes empty text, bytes are decoded with the given encoding (utf-8 by default) and anything else is converted to its text form.

**Evidence** [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `cstr`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`

---

<a id="f-perm-flow-450"></a>

### F-PERM-FLOW-450 · Reading boolean words

`calculation` · trigger `called-by:request parameters, filter and query code and field casting` · applies to all documents · confidence high

Text equal to true or 1 gives true and text equal to false or 0 gives false, ignoring case. Anything else, including non-text values, is returned unchanged.

**Evidence** [data.py L1218–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1218-L1239) `sbool`

---

<a id="f-perm-flow-451"></a>

### F-PERM-FLOW-451 · Choosing the rounding method

`calculation` · trigger `called-by:flt, smallest currency fraction rounding and document field rounding` · applies to all documents · confidence high

The precision is converted to a whole number, 0 when missing. The method is the one passed in, otherwise the system setting `rounding_method`, otherwise the legacy bankers method. The three accepted methods are Bankers, legacy Bankers and Commercial rounding.

**Settings**

- System Settings `rounding_method` (code fallback: legacy bankers).

**Refused when**

- Refused when the method name is not one of the three.

**Evidence** [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Tests cited** `TestRounding.test_default_rounding`

---

<a id="f-perm-flow-452"></a>

### F-PERM-FLOW-452 · Legacy bankers rounding

`calculation` · trigger `called-by:rounded` · applies to all documents · confidence high

The number, multiplied by ten to the power of the precision when the precision is not 0, is first rounded to 8 decimals and split into its floor and fractional part. With precision 0 an exact half goes to the even neighbour. With any other precision an exact half always goes up, toward positive infinity. All other values are rounded normally and the result is scaled back.

**Edge cases**

- A negative exact half with a precision moves toward zero.
- Negative precision rounds to tens or hundreds.

**Formula**

scaled = round(value * 10^precision, 8); result = rounded scaled / 10^precision

**Evidence** [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`

---

<a id="f-perm-flow-453"></a>

### F-PERM-FLOW-453 · Commercial rounding

`calculation` · trigger `called-by:rounded` · applies to all documents · confidence high

Zero stays 0.0. Otherwise ties go away from zero: the unit in the last place of the number is added with the sign of the number before rounding to the precision. When that unit is finite-valued and at least a quarter of the rounding step, the exact binary value is instead rounded half up in decimal arithmetic.

**Evidence** [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

**Tests cited** `TestRounding.test_commercial_rounding_breaks_representable_ties_away_from_zero`

---

<a id="f-perm-flow-454"></a>

### F-PERM-FLOW-454 · Bankers rounding

`calculation` · trigger `called-by:rounded` · applies to all documents · confidence high

Zero gives 0.0. The absolute value is scaled by ten to the power of the precision and cleaned to 12 decimals, and a result of 0 gives 0.0. A value whose fraction is within a tolerance of one half (2 to the power of its base-2 logarithm minus 52, and only while that is below 0.5) goes to the even neighbour; others round normally. The sign is restored and the value scaled back.

**Evidence** [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

**Tests cited** `TestRounding.test_bankers_rounding`

---

<a id="f-perm-flow-455"></a>

### F-PERM-FLOW-455 · Remainder with precision

`calculation` · trigger `called-by:round_based_on_smallest_currency_fraction` · applies to all documents · confidence high

With a non-zero precision (2 by default) both numbers are multiplied by ten to that power, the remainder is taken and divided back; with precision 0 the plain remainder is taken. The result is rounded to the precision with the system rounding method. The sign follows the divisor, so a negative amount with a positive divisor gives a non-negative remainder.

**Edge cases**

- A zero divisor is not guarded and fails.

**Evidence** [data.py L1340–1350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1340-L1350) `remainder`

---

<a id="f-perm-flow-456"></a>

### F-PERM-FLOW-456 · Division that tolerates zero

`calculation` · trigger `called-by:erpnext code` · applies to all documents · confidence high

When the divisor equals 0 the result is 0; otherwise the numerator, as a decimal, is divided by the divisor. The result is rounded to the precision, 2 by default, with the system rounding method.

**Edge cases**

- A missing divisor is not treated as zero and fails.

**Evidence** [data.py L1353–1364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1353-L1364) `safe_div`

---

<a id="f-perm-flow-457"></a>

### F-PERM-FLOW-457 · Rounding to the smallest currency fraction

`calculation` · trigger `called-by:erpnext rounded total calculation and UAE regional totals` · applies to Currency · confidence high

The smallest fraction value of the currency is read from the Currency record. When it is non-zero, the remainder of the amount by it is taken: above half of the fraction the amount is raised to the next multiple, otherwise (including exactly half) it is lowered. When there is none, the amount is rounded to a whole number with the system rounding method. The result is finally rounded to the precision, 2 by default.

**Formula**

r = remainder(value, fraction, precision); result = value + fraction - r when r &gt; fraction / 2, else value - r

**Evidence** [data.py L1367–1381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1367-L1381) `round_based_on_smallest_currency_fraction`; [data.py L1340–1350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1340-L1350) `remainder`; [data.py L1244–1248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1244-L1248) `rounded`

---

<a id="f-perm-flow-458"></a>

### F-PERM-FLOW-458 · Byte encoding

`data-model` · trigger `called-by:file, password, response and web code` · applies to all documents · confidence high

Text is encoded to bytes (utf-8 by default); in a list each text member is encoded and other members are kept. Any other value is returned unchanged.

**Evidence** [data.py L1384–1396](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1384-L1396) `encode`

---

<a id="f-perm-flow-459"></a>

### F-PERM-FLOW-459 · Simplifying a value read from a query

`data-model` · trigger `no caller found in the searched sources` · applies to all document types · confidence high

A date or date and time becomes its text form, a duration becomes the text before its second colon (hours and minutes), an integer subtype becomes a plain integer, and other values are unchanged.

**Evidence** [data.py L1399–1407](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1399-L1407) `parse_val`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-460"></a>

### F-PERM-FLOW-460 · Configured currency precision

`defaulting` · trigger `called-by:fmt_money, meta field precision, spreadsheet export and erpnext` · applies to all documents · confidence high

The default `currency_precision` is returned as a whole number, or nothing when it is unset or empty.

**Settings**

- Default `currency_precision`.

**Evidence** [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`

---

<a id="f-perm-flow-461"></a>

### F-PERM-FLOW-461 · Number of decimals used to print money

`calculation` · trigger `called-by:value formatters, print templates and applications` · applies to Currency · confidence medium

The number format is the one given, otherwise that of the user language. The precision is the argument, otherwise the configured currency precision, otherwise that of the number format. Text is converted and rounded to that precision first, and a missing amount counts as 0. When the format has a decimal separator and the precision is above 2: if the fraction of the amount shows fewer than 3 decimals, the precision becomes the number of digits in the currency fraction units minus 1 (units 100 when unset), or the format precision without a currency; otherwise it shrinks to the number of decimals actually present.

**Settings**

- Default `currency_precision`; the Language or default `number_format`.

**Edge cases**

- The final rounding here uses the plain language rounding, not the system rounding method.
- An unknown format string fails.

**Evidence** [data.py L1416–1456](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1416-L1456) `fmt_money`; [locale.py L5–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L5-L12) `get_number_format`; [number_format.py L26–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/number_format.py#L26-L37) `NumberFormat.from_string`

---

<a id="f-perm-flow-462"></a>

### F-PERM-FLOW-462 · Grouping, sign and symbol of money

`report` · trigger `called-by:fmt_money` · applies to Currency · confidence medium

The integer part is grouped from the right: the last 3 digits, then groups of 2 for the format `#,##,###.##` and of 3 for any other, joined with the thousands separator. Decimals are appended only when the precision is non-zero and the format has a decimal separator. A negative amount gets a leading minus unless the text is exactly 0. When a currency is given and the global default `hide_currency_symbol` is neither 1 nor Yes, the translated currency symbol (or the currency code) is placed after the amount if the currency puts it on the right, otherwise before it.

**Settings**

- Global default `hide_currency_symbol`.

**Edge cases**

- With a format without decimal separator and a non-zero precision, the decimals are cut off the text, not rounded into the integer.
- Very large amounts whose text form is in exponent notation are not grouped correctly.

**Evidence** [data.py L1458–1500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1458-L1500) `fmt_money`

---

<a id="f-perm-flow-463"></a>

### F-PERM-FLOW-463 · Deprecated module attribute

`data-model` · trigger `called-by:attribute access on the data module` · applies to all documents · confidence high

Reading the old name `number_format_info` through the module fallback only issues a deprecation warning and yields nothing. Another name that the module does not define raises the usual attribute error.

**Refused when**

- An attribute error is raised for a name the module does not define.

**Evidence** [data.py L1506–1520](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1506-L1520) `__getattr__`

---

<a id="f-perm-flow-464"></a>

### F-PERM-FLOW-464 · Amount in words: inputs and defaults

`calculation` · trigger `called-by:erpnext and hrms documents and print formats` · applies to Currency · confidence high

A value that cannot be read as a number, or a negative number, gives empty text. The main currency defaults to the `currency` default and then INR, and the fraction name to the fraction of that currency. The number of decimals is the base-10 logarithm, rounded up, of the currency fraction units, and 0 without units. The number is formatted to that many decimals and split into whole and fraction parts, the fraction being padded with zeros, or 00 when there is no decimal point.

**Edge cases**

- A missing number is not caught and fails.
- The formatting uses the plain language rounding, not the system rounding method.

**Evidence** [data.py L1526–1568](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1526-L1568) `money_in_words`

**Tests cited** `TestMoney.test_money_in_words_without_fraction`

---

<a id="f-perm-flow-465"></a>

### F-PERM-FLOW-465 · Amount in words: composing the text

`report` · trigger `called-by:erpnext and hrms documents and print formats` · applies to Currency · confidence high

When the whole part is 0 and the fraction is 0, 00 or 000, the text is the currency and Zero. When only the whole part is 0, it is the fraction in words followed by the fraction name. Otherwise it is the currency followed by the whole part in words, except for DZD where the words are followed by Dinars; a non-zero fraction is appended with and, its words and the fraction name. The fraction words come from the fraction digits multiplied by the fraction units. The text ends with only, except for DZD, which ends with a full stop. Grouping is in lakhs when the number format is `#,##,###.##`.

**Edge cases**

- Words are title-cased and translated.

**Evidence** [data.py L1570–1601](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1570-L1601) `money_in_words`; [data.py L1574–1575](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1574-L1575) `money_in_words.fraction_in_words`

**Tests cited** `TestMoney.test_money_in_words`

---

<a id="f-perm-flow-466"></a>

### F-PERM-FLOW-466 · Whole number in words

`report` · trigger `called-by:money_in_words and hrms` · applies to all documents · confidence high

The value is cut to a whole number and spelled out, in Indian English when lakh grouping is wanted and otherwise in the user language. English is used when the language is not supported or the number is too large for it. In Spanish the words for one before thousand or billion are shortened, and hyphens are replaced by spaces.

**Evidence** [data.py L1607–1621](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1607-L1621) `in_words`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-467"></a>

### F-PERM-FLOW-467 · Detecting HTML and image paths

`validation` · trigger `called-by:translation, setup wizard, print templates, letter head and print field code` · applies to all documents · confidence high

Text counts as HTML when it contains anything between angle brackets, and a non-text value never does. A path counts as an image when, after removing the query part, its guessed media type starts with image; a missing path does not.

**Evidence** [data.py L1624–1628](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1624-L1628) `is_html`; [data.py L1631–1637](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1631-L1637) `is_image`; [data.py L84–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L84-L84) `<module>`

---

<a id="f-perm-flow-468"></a>

### F-PERM-FLOW-468 · Outgoing address guard

`validation` · trigger `called-by:File download from a web address and print thumbnails` · applies to all documents · confidence high

Only http and https addresses that have a host name that resolves are accepted. Every resolved address is checked and any private, loopback, link-local or reserved one is refused. Resolution results that cannot be read as an address are skipped.

**Refused when**

- The scheme is neither http nor https.
- The address has no host name.
- The host name cannot be resolved.
- A resolved address is internal.

**Porting notes**

- The check resolves the name separately from the later fetch.

**Evidence** [data.py L1640–1669](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1640-L1669) `validate_egress_url`

---

<a id="f-perm-flow-469"></a>

### F-PERM-FLOW-469 · Which images are thumbnailed for print

`report` · trigger `called-by:table print template (get_image_thumbnail_uri)` · applies to all documents · confidence high

A missing or non-text value, and an address that does not start with http, https or a slash, is returned unchanged. Results are cached for the request by address, size and quality. An address not starting with a slash must pass the outgoing address guard. A slash path is resolved, following links, inside the public folder of the site and is returned unchanged when it leaves that folder or is not a file.

**Edge cases**

- A protocol-relative address starts with a slash and is treated as a local path.

**Evidence** [data.py L1672–1712](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1672-L1712) `get_image_thumbnail_uri`

**Tests cited** `TestImage.test_image_thumbnail_does_not_read_outside_public_or_private`

---

<a id="f-perm-flow-470"></a>

### F-PERM-FLOW-470 · Downloading and encoding a thumbnail

`report` · trigger `called-by:get_image_thumbnail_uri` · applies to all documents · confidence high

An external image is fetched through the guarded request session with no retries, no redirects and a 5 second timeout, and abandoned when it exceeds 20 MB. The image is reduced to fit a square of the given size (400 pixels by default), saved as PNG for modes with transparency or a palette and otherwise as JPEG at quality 80 by default, and returned as a data address. Any failure returns the original address.

**Edge cases**

- Only successful results are cached, so a failing address is retried for each row.

**Evidence** [data.py L1713–1750](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1713-L1750) `get_image_thumbnail_uri`; [data.py L1672–1672](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1672-L1672) `get_image_thumbnail_uri`; [safe_exec.py L500–507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L500-L507) `get_safe_request_session`

**Tests cited** `TestImage.test_image_thumbnail_fetch_rechecks_resolved_address`

---

<a id="f-perm-flow-471"></a>

### F-PERM-FLOW-471 · Placeholder thumbnail of a stored image

`report` · trigger `called-by:blurred image web template` · applies to all documents · confidence medium

A source that does not start with `/files` or contains two dots, and one ending in `.svg`, gives nothing. Otherwise the result, cached by source, holds a thumbnail within 50 by 50 pixels as a data address together with the original width and height. A file that does not exist in the public folder gives nothing.

**Refused when**

- Refused when the source is empty.
- An existing file that cannot be read as an image raises a user error from the image loader, which the caller's handler for file system errors does not catch.

**Evidence** [data.py L1753–1801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1753-L1801) `get_thumbnail_base64_for_image`; [data.py L1780–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1780-L1799) `get_thumbnail_base64_for_image._get_base64`; [utils.py L95–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/file/utils.py#L95-L98) `get_local_image`

---

<a id="f-perm-flow-472"></a>

### F-PERM-FLOW-472 · Image and PDF as base64

`report` · trigger `called-by:thumbnail generation and server scripts` · applies to all documents · confidence high

An image is written in the format named by its extension (jpg and jpe meaning JPEG) and base64 encoded. A PDF is encoded only when the name holds no parent-folder step and its last extension is pdf or PDF; its path is looked up from the File records, and nothing is returned when the lookup gives no path.

**Refused when**

- A file address outside the public and private file folders is refused by the path lookup.

**Edge cases**

- A missing file is not detected beforehand and opening it fails.

**Evidence** [data.py L1804–1812](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1804-L1812) `image_to_base64`; [data.py L1815–1831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1815-L1831) `pdf_to_base64`; [file_manager.py L350–389](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/file_manager.py#L350-L389) `get_file_path`

---

<a id="f-perm-flow-473"></a>

### F-PERM-FLOW-473 · Removing and escaping markup

`calculation` · trigger `called-by:document, communication, print and template code` · applies to all documents · confidence high

Stripping removes every HTML comment and every tag between angle brackets from the text. Escaping replaces ampersand, double quote, single quote, greater-than and less-than with their entities, and returns non-text values unchanged.

**Edge cases**

- Stripping requires text; a missing value fails.

**Evidence** [data.py L1838–1840](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1838-L1840) `strip_html`; [data.py L1843–1859](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1843-L1859) `escape_html`; [data.py L1835–1835](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1835-L1835) `<module>`

---

<a id="f-perm-flow-474"></a>

### F-PERM-FLOW-474 · Relative time text

`report` · trigger `called-by:comment, discussion and diff templates and applications` · applies to all documents · confidence high

An empty value gives empty text. Text is converted to a date and time, and its difference from the current system time is worded in the user language, long with a direction by default, or narrow without direction when the short form is asked.

**Evidence** [data.py L1862–1881](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1862-L1881) `pretty_date`

**Tests cited** `TestDateUtils.test_pretty_date`

---

<a id="f-perm-flow-475"></a>

### F-PERM-FLOW-475 · Lists joined with or and and

`report` · trigger `called-by:validation messages across the framework and applications` · applies to all documents · confidence high

The list pattern of the user language for two items or for the last item is used, or a translated fallback. A value that is not a list or tuple is returned unchanged and an empty list gives empty text. A single item is returned as its text, without quotes. Otherwise items are quoted unless asked not to, all but the last are translated and joined with commas, and the last is placed by the pattern, untranslated.

**Evidence** [data.py L1884–1899](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1884-L1899) `comma_or`; [data.py L1902–1917](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1902-L1917) `comma_and`; [data.py L1920–1940](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1920-L1940) `comma_sep`

**Tests cited** `TestDataUtils.test_comma_or`, `TestDataUtils.test_comma_and`

---

<a id="f-perm-flow-476"></a>

### F-PERM-FLOW-476 · Joining items into lines or a stripped string

`calculation` · trigger `called-by:erpnext code` · applies to all documents · confidence high

One helper joins the items of a list or tuple with a line break followed by a space; a single item is returned alone, an empty list gives empty text and any other value is returned unchanged. A second helper drops false values, trims each remaining item and joins them with the given separator.

**Evidence** [data.py L1943–1959](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1943-L1959) `new_line_sep`; [data.py L1962–1964](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1962-L1964) `filter_strip_join`

---

<a id="f-perm-flow-477"></a>

### F-PERM-FLOW-477 · Choosing the host of a site address

`defaulting` · trigger `called-by:links in e-mails, notifications, sitemaps, login and file code, applications` · applies to all documents · confidence high

An address starting with http or https is returned unchanged. The configured host name (`host_name`, else `hostname`) wins. Without it, the request host is used when there is a request and overrides are allowed; else the site name, with https when a certificate, or a wildcard certificate for a matching domain, is configured; else the Website Settings `subdomain`; else the local loopback address. A host without a scheme gets http.

**Settings**

- Site configuration `host_name`, `ssl_certificate`, `wildcard`; Website Settings `subdomain`.

**Porting notes**

- Without a configured host name and with overrides allowed, the address follows the request headers.

**Evidence** [data.py L1967–2008](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1967-L2008) `get_url`

---

<a id="f-perm-flow-478"></a>

### F-PERM-FLOW-478 · Path and port of a site address

`defaulting` · trigger `called-by:get_url` · applies to all documents · confidence high

When no path is given and a full address is asked, the request path is taken. The port is `http_port`, or the webserver port in developer mode. It is appended when neither restart-on-update setting is on (used as the sign of a non-production site) and the host has no port yet, detected as more than one colon. The path is then resolved against the host.

**Edge cases**

- A path starting with a slash replaces any path that the host name carries.

**Evidence** [data.py L2010–2027](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2010-L2027) `get_url`; [data.py L2045–2051](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2045-L2051) `url_contains_port`

---

<a id="f-perm-flow-479"></a>

### F-PERM-FLOW-479 · Host taken from the request

`defaulting` · trigger `called-by:get_url, the request dispatcher and login page` · applies to all documents · confidence high

The request host, or the Host header, is prefixed with https only when the forwarded protocol header says https, otherwise http. Without a request or a host nothing is returned.

**Evidence** [data.py L2030–2031](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2030-L2031) `get_request_host`; [data.py L2034–2042](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2034-L2042) `get_host_name_from_request`

---

<a id="f-perm-flow-480"></a>

### F-PERM-FLOW-480 · Bare host name of the site and address helpers

`data-model` · trigger `called-by:PDF generation, MCP protocol code, error notification templates and server scripts` · applies to all documents · confidence high

The full site address is built and everything up to and including the last double slash is removed, leaving the host name with any port. Two helpers of that address building (see [F-PERM-FLOW-477](/kb/rules/f-perm-flow-4/#f-perm-flow-477) to [F-PERM-FLOW-479](/kb/rules/f-perm-flow-4/#f-perm-flow-479)) work as follows: the host taken from a request gets https only when the forwarded protocol header says https, and an address counts as already carrying a port when it splits at colons into more than two parts.

**Evidence** [data.py L2054–2059](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2054-L2059) `get_host_name`; [data.py L2034–2042](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2034-L2042) `get_host_name_from_request`; [data.py L2045–2051](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2045-L2051) `url_contains_port`

---

<a id="f-perm-flow-481"></a>

### F-PERM-FLOW-481 · Links to forms, lists and workspaces

`report` · trigger `called-by:messages, notifications, e-mails and search results across the framework and applications; server scripts` · applies to all documents · confidence high

A form address is the site address plus `/desk/`, the percent-encoded slug of the type and, when a name is given, the fully encoded name; a list address stops at the slug. A form link is labelled with the given label, else the name, else the translated type, and neither label nor address is HTML escaped. A workspace address is a path without host, under `/desk/` when public and `/desk/private/` otherwise, and one helper gives the form path of a document without host.

**Evidence** [data.py L2141–2152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2141-L2152) `get_url_to_form`; [data.py L2062–2073](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2062-L2073) `get_link_to_form`; [data.py L2155–2161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2155-L2161) `get_url_to_list`; [data.py L2076–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2076-L2080) `get_url_to_workspace`; [data.py L2133–2138](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2133-L2138) `get_absolute_url`

---

<a id="f-perm-flow-482"></a>

### F-PERM-FLOW-482 · Report links and their filters

`report` · trigger `called-by:prepared report, auto e-mail report, erpnext and server scripts` · applies to all documents · confidence high

Report Builder reports are addressed under their reference type and other reports under the query report path with the encoded report name. In a link with filters, a plain value is written as the key and its URL-encoded value; a list value is read as a list of conditions, each written as operator and value pairs, with two bounds for between, without URL encoding; all are joined with ampersands. The link label defaults to the translated report name.

**Edge cases**

- A filtered Report Builder address does not contain the report name.
- Empty filters give the plain report link.

**Evidence** [data.py L2083–2130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2083-L2130) `get_link_to_report`; [data.py L2164–2177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2164-L2177) `get_url_to_report`; [data.py L2180–2185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2180-L2185) `get_url_to_report_with_filters`

---

<a id="f-perm-flow-483"></a>

### F-PERM-FLOW-483 · Link to a filtered list

`report` · trigger `called-by:erpnext messages` · applies to all documents · confidence high

Without document names the plain list address is returned. With names, a `name` query parameter holding the JSON pair of the word in and the names is added, URL encoded. The link label defaults to the translated type.

**Evidence** [data.py L2188–2202](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2188-L2202) `get_filtered_list_url`; [data.py L2205–2220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2205-L2220) `get_filtered_list_link`

---

<a id="f-perm-flow-484"></a>

### F-PERM-FLOW-484 · In-memory like matching

`calculation` · trigger `called-by:in-memory filter comparison (like and not like)` · applies to all documents · confidence high

Unless both the value and the pattern are text, there is no match. A pattern that starts and ends with a percent sign matches when the rest occurs anywhere; one that only starts with it matches a suffix; one that only ends with it matches a prefix; one with neither is also treated as contains. Matching is case sensitive and inner percent signs and underscores are taken literally.

**Edge cases**

- A missing value never matches like, so it does match not like.

**Evidence** [data.py L2223–2234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2223-L2234) `sql_like`

**Tests cited** `TestFilters.test_filter_evaluation`

---

<a id="f-perm-flow-485"></a>

### F-PERM-FLOW-485 · Set and not set operator

`calculation` · trigger `called-by:in-memory filter comparison (is)` · applies to all documents · confidence high

The pattern is read ignoring case. A missing value and empty text count as not set; every other value, including 0, counts as set.

**Refused when**

- Refused when the pattern is neither set nor not set.

**Evidence** [data.py L2237–2253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2237-L2253) `filter_operator_is`; [data.py L2241–2246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2241-L2246) `filter_operator_is.is_set`

**Tests cited** `TestFilters.test_is_operator`

---

<a id="f-perm-flow-486"></a>

### F-PERM-FLOW-486 · Timespan and between operators

`calculation` · trigger `called-by:in-memory filter comparison (Timespan, between)` · applies to all documents · confidence high

A timespan match requires a non-empty value whose date lies within the named date range, both ends included. Between requires a value that is not missing and lies between the two bounds, both inclusive.

**Edge cases**

- An unknown timespan name yields no range and the comparison fails with an error.

**Evidence** [data.py L2256–2261](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2256-L2261) `filter_operator_timespan`; [data.py L2280–2285](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2280-L2285) `filter_operator_between`

**Tests cited** `TestFilters.test_timespan`, `TestFilters.test_between_operator`

---
