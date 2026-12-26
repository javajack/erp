---
title: "F-PERM-FLOW: rules 361 to 480"
description: "Rule catalogue for Framework permissions, workflow, numeric helpers, trees and recurrence, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Framework permissions, workflow, numeric helpers, trees and recurrence](/kb/framework/f-perm-flow/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-perm-flow-361"></a>

### F-PERM-FLOW-361 · Roles with a right on a type

`report` · trigger `called-by:ToDo permission rules and others` · applies to DocPerm · confidence high

Lists the role of each permission rule of the type definition, at any level, that grants the access type (read by default).

**Evidence** [permissions.py L598–601](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L598-L601) `get_doctype_roles`

---

<a id="f-perm-flow-362"></a>

### F-PERM-FLOW-362 · Adding a user permission programmatically

`permission` · trigger `called-by:User Type setup` · applies to User Permission · confidence high

Nothing happens if an equal permission already exists. Otherwise the target record must exist, and a record is inserted that applies to all types unless a scope is given.

**Refused when**

- The target record does not exist.

**Evidence** [permissions.py L621–646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L621-L646) `add_user_permission`

---

<a id="f-perm-flow-363"></a>

### F-PERM-FLOW-363 · Removing user permissions programmatically

`data-model` · trigger `called-by:programmatic removal` · applies to User Permission · confidence high

One helper deletes a single permission found by user, type and value, whatever its scope. Another deletes every permission for a type, optionally of one user. Both force the deletion.

**Evidence** [permissions.py L649–655](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L649-L655) `remove_user_permission`; [permissions.py L658–664](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L658-L664) `clear_user_permissions_for_doctype`

---

<a id="f-perm-flow-364"></a>

### F-PERM-FLOW-364 · Right to import

`permission` · trigger `called-by:data import and onboarding` · applies to all documents · confidence high

Allowed for System Manager or anyone with the import right on the type; optionally raises instead of returning false.

**Refused when**

- The user may not import the type and the caller asked for an exception.

**Evidence** [permissions.py L667–673](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L667-L673) `can_import`

---

<a id="f-perm-flow-365"></a>

### F-PERM-FLOW-365 · Right to export

`permission` · trigger `called-by:data export and report views` · applies to all documents · confidence high

System Manager may always export. Others need the export role right, generally or through owner only rules; optionally a refusal is raised.

**Refused when**

- The user may not export the type and the caller asked for an exception.

**Evidence** [permissions.py L676–684](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L676-L684) `can_export`

---

<a id="f-perm-flow-366"></a>

### F-PERM-FLOW-366 · Changing one permission property

`permission` · trigger `called-by:permission manager` · applies to Custom DocPerm · confidence high

Custom rules are created from the standard ones if absent, the row for type, role and level is updated (ownership flag not used to select it), the permission set of the type is validated unless disabled, and whether the copy was made is returned.

**Evidence** [permissions.py L687–711](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L687-L711) `update_permission_property`

---

<a id="f-perm-flow-367"></a>

### F-PERM-FLOW-367 · Creating custom permissions from standard ones

`permission` · trigger `called-by:permission changes` · applies to Custom DocPerm, DocPerm · confidence high

If a type has no custom permission rows, every standard row is copied as a custom row, ignoring permissions.

**Evidence** [permissions.py L714–718](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L714-L718) `setup_custom_perms`; [permissions.py L761–766](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L761-L766) `copy_perms`

---

<a id="f-perm-flow-368"></a>

### F-PERM-FLOW-368 · Adding a permission rule

`permission` · trigger `called-by:permission manager and User Type` · applies to Custom DocPerm · confidence high

After ensuring custom rows exist, an existing rule for role and level without ownership restriction only triggers a notice. Otherwise a rule granting the given right (read by default) is saved and the type permissions are validated.

**Evidence** [permissions.py L721–758](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L721-L758) `add_permission`

---

<a id="f-perm-flow-369"></a>

### F-PERM-FLOW-369 · Resetting permissions of a type

`permission` · trigger `called-by:permission manager and reset command` · applies to Custom DocPerm · confidence high

Cached notification counts of the type are removed and every custom permission row of it is deleted, restoring the standard rules.

**Evidence** [permissions.py L769–775](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L769-L775) `reset_perms`

---

<a id="f-perm-flow-370"></a>

### F-PERM-FLOW-370 · Link targets of a type

`report` · trigger `called-by:permission copying and listings` · applies to all documents · confidence high

The type itself and the distinct targets of its link fields that respect user permissions.

**Evidence** [permissions.py L778–788](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L778-L788) `get_linked_doctypes`

---

<a id="f-perm-flow-371"></a>

### F-PERM-FLOW-371 · Document name from a document or name

`data-model` · trigger `called-by:sharing check` · applies to all documents · confidence high

Nothing for an empty input, the text itself for a name, otherwise the name of the document as text.

**Evidence** [permissions.py L791–794](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L791-L794) `get_doc_name`

---

<a id="f-perm-flow-372"></a>

### F-PERM-FLOW-372 · Set of rights

`data-model` · trigger `called-by:permission evaluation` · applies to Permission Type · confidence high

The rights of a type are the standard ones (select, read, write, create, delete, submit, cancel, amend, print, email, report, import, export, share) followed by its custom permission types.

**Evidence** [permissions.py L797–801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L797-L801) `get_rights`; [permissions.py L13–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L13-L30) `<module>`; [permission_type.py L154–163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/permission_type/permission_type.py#L154-L163) `get_doctype_ptype_map`

---

<a id="f-perm-flow-373"></a>

### F-PERM-FLOW-373 · Allowed values within a scope

`permission` · trigger `called-by:share and permission checks` · applies to User Permission · confidence high

Permissions that are unscoped or scoped to the type give the allowed values. When asked for a default, it is the one marked default, or the only permission if there is just one in total.

**Evidence** [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="f-perm-flow-374"></a>

### F-PERM-FLOW-374 · Parent validation for child table checks

`permission` · trigger `called-by:has_permission for child types` · applies to all documents · confidence high

A child row given by name is loaded for its parent information. A parent type is required and must be a non child type having a table field of the child type; for a specific row the parent field must be present and be one of those fields. Each failure refuses with a reason.

**Evidence** [permissions.py L846–900](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L846-L900) `has_child_permission`

---

<a id="f-perm-flow-375"></a>

### F-PERM-FLOW-375 · Permission level and delegation to the parent

`permission` · trigger `called-by:has_permission for child types` · applies to all documents · confidence high

For a specific row whose table field has a level above 0, the user needs that level for the right (read for select). The check is then repeated on the parent type and document.

**Evidence** [permissions.py L902–930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L902-L930) `has_child_permission`; [meta.py L746–754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L746-L754) `Meta.get_permlevel_access`

---

<a id="f-perm-flow-376"></a>

### F-PERM-FLOW-376 · System user test and app access

`permission` · trigger `called-by:check_app_permission and get_roles` · applies to User · confidence high

A system user is one whose `user_type` is System User. Access to the app requires being a system user with the role System Manager.

**Evidence** [permissions.py L933–934](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L933-L934) `is_system_user`; [permissions.py L981–985](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L981-L985) `check_app_permission`

---

<a id="f-perm-flow-377"></a>

### F-PERM-FLOW-377 · Permission check that hides missing documents

`permission` · trigger `called-by:request handling before loading a document` · applies to all documents · confidence high

The type level right is required, ignoring shares, and raised as a permission error with tracebacks disabled. On success the earlier messages are restored.

**Evidence** [permissions.py L937–951](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L937-L951) `check_doctype_permission`

---

<a id="f-perm-flow-378"></a>

### F-PERM-FLOW-378 · Missing document errors are masked

`permission` · trigger `called-by:request and website error handling` · applies to all documents · confidence high

When a missing document error names a type the user has no permission for, the handler receives a permission error instead.

**Evidence** [permissions.py L954–970](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L954-L970) `handle_does_not_exist_error`; [app.py L363–363](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/app.py#L363-L363) `<module>`; [permissions.py L961–968](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L961-L968) `handle_does_not_exist_error.wrapper`

---

<a id="f-perm-flow-379"></a>

### F-PERM-FLOW-379 · Sharing from the client

`permission` · trigger `api:frappe.share.add` · applies to DocShare · confidence high

The target user must be visible to the caller before the share is added with read on by default.

**Evidence** [share.py L22–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L22-L47) `add`

---

<a id="f-perm-flow-380"></a>

### F-PERM-FLOW-380 · Hidden users are reported as missing

`validation` · trigger `called-by:sharing and assignment endpoints` · applies to DocShare, User Permission · confidence high

If the caller has user permissions on User and the target is not among them, the request fails as if the user did not exist.

**Refused when**

- The target user is outside the caller user permissions; reported as not found.

**Evidence** [share.py L50–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L50-L57) `validate_user_access`

---

<a id="f-perm-flow-381"></a>

### F-PERM-FLOW-381 · Creating or updating a share

`state` · trigger `api:frappe.share.add, frappe.share.set_permission and server callers` · applies to DocShare · confidence high

The user defaults to the session user. Read is always granted, with write, submit, share and custom rights as given. Unless the check is disabled, the sharer rights are verified. An existing share for the user (or the everyone share) is updated, else a new one created, and saved ignoring permissions.

**Evidence** [share.py L60–93](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L60-L93) `add_docshare`; [share.py L231–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L231-L241) `get_share_name`

---

<a id="f-perm-flow-382"></a>

### F-PERM-FLOW-382 · Notification and following after sharing

`automation` · trigger `called-by:add_docshare` · applies to DocShare · confidence high

A notification is requested, and users who follow shared documents start following it, except when a user record is shared with that same user.

**Evidence** [share.py L94–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L94-L101) `add_docshare`

---

<a id="f-perm-flow-383"></a>

### F-PERM-FLOW-383 · When a share notification is sent

`automation` · trigger `called-by:add_docshare` · applies to DocShare, Notification Log · confidence high

A Share notification naming the sharer and document is queued for the target only when notification was requested, the share is not for everyone, and user, type and name are present.

**Evidence** [share.py L281–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L281-L302) `notify_assignment`

---

<a id="f-perm-flow-384"></a>

### F-PERM-FLOW-384 · Removing a share

`state` · trigger `called-by:server code` · applies to DocShare · confidence high

The share of a named user for the document is deleted if it exists, passing on the flags; everyone shares are not matched by this.

**Evidence** [share.py L104–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L104-L108) `remove`

---

<a id="f-perm-flow-385"></a>

### F-PERM-FLOW-385 · Changing one shared right from the client

`permission` · trigger `api:frappe.share.set_permission` · applies to DocShare · confidence high

User visibility is checked only when granting, then the single right is changed.

**Evidence** [share.py L112–123](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L112-L123) `set_permission`

---

<a id="f-perm-flow-386"></a>

### F-PERM-FLOW-386 · Changing one right of a share

`state` · trigger `called-by:set_permission` · applies to DocShare · confidence high

The sharer must be able to share, and when granting must hold the right. Without an existing share, granting creates one (which also gives read) and revoking does nothing. With one, the right is set; revoking read also revokes write, submit and share. A share left with none of read, write, submit or share is deleted.

**Evidence** [share.py L126–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L126-L160) `set_docshare_permission`

---

<a id="f-perm-flow-387"></a>

### F-PERM-FLOW-387 · Who a document is shared with

`report` · trigger `api:frappe.share.get_users` · applies to DocShare · confidence high

All share rows of the document are returned to a caller who may read it, otherwise an empty list.

**Evidence** [share.py L164–167](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L164-L167) `get_users`; [share.py L170–180](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L170-L180) `_get_users`

---

<a id="f-perm-flow-388"></a>

### F-PERM-FLOW-388 · Documents shared with a user

`report` · trigger `called-by:has_permission and list queries` · applies to DocShare · confidence high

Names of documents of a type whose share has all requested rights (read by default) and belongs to the user or, except for Guest, to everyone, with optional extra filters and limit.

**Evidence** [share.py L183–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L183-L214) `get_shared`

---

<a id="f-perm-flow-389"></a>

### F-PERM-FLOW-389 · Types with shared documents

`report` · trigger `called-by:user boot data` · applies to DocShare · confidence high

The distinct types having a share to the user or to everyone, whatever rights it grants.

**Evidence** [share.py L217–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L217-L228) `get_shared_doctypes`

---

<a id="f-perm-flow-390"></a>

### F-PERM-FLOW-390 · A sharer cannot give more than they have

`permission` · trigger `called-by:add_docshare and set_docshare_permission` · applies to DocShare · confidence high

Sharing requires the share right on the document. Each granted read, write, submit or custom right must also be held by the sharer on that document.

**Refused when**

- No share permission on the document.
- Trying to grant a right the sharer does not hold.

**Evidence** [share.py L244–278](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/share.py#L244-L278) `check_share_permission`

---

<a id="f-perm-flow-391"></a>

### F-PERM-FLOW-391 · First day of the week index

`calculation` · trigger `called-by:week calculations` · applies to all documents · confidence high

The index (Sunday 0 to Saturday 6) of the configured first day of the week.

**Evidence** [data.py L107–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L107-L108) `get_start_of_week_index`; [data.py L97–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L97-L105) `<module>`

---

<a id="f-perm-flow-392"></a>

### F-PERM-FLOW-392 · What counts as an invalid date value

`validation` · trigger `called-by:getdate and get_datetime` · applies to all documents · confidence high

A value that is not text, is empty, or starts with 0001-01-01 or 0000-00-00 is invalid.

**Evidence** [data.py L111–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L111-L116) `is_invalid_date_string`

---

<a id="f-perm-flow-393"></a>

### F-PERM-FLOW-393 · Converting a value to a date

`calculation` · trigger `called-by:date handling everywhere` · applies to all documents · confidence high

An empty input gives today. A date and time is cut to its date and a date is returned unchanged. Invalid values give nothing. Text is read as ISO first, then by a tolerant parser with optional day first order; unreadable text is refused.

**Refused when**

- The text cannot be read as a date.

**Evidence** [data.py L119–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L148) `getdate`

---

<a id="f-perm-flow-394"></a>

### F-PERM-FLOW-394 · Converting a value to date and time

`calculation` · trigger `called-by:date handling everywhere` · applies to all documents · confidence high

None gives the current time; date and time or duration values are returned unchanged; a date becomes midnight; invalid values give nothing; text is read as ISO, then by the tolerant parser. A list or tuple is passed as a single argument to the constructor.

**Edge cases**

- The list or tuple branch cannot succeed with a single argument.

**Evidence** [data.py L151–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L185) `get_datetime`

---

<a id="f-perm-flow-395"></a>

### F-PERM-FLOW-395 · Converting a value to a duration

`calculation` · trigger `called-by:time handling` · applies to all documents · confidence high

A duration is returned unchanged and an empty value counts as zero. Text is parsed as a time of day; when the parser reports a day problem or an hour out of range, the text is parsed as a duration instead; anything unreadable gives nothing.

**Refused when**

- A parser failure unrelated to days or hours is raised internally, caught at once, and turns into an empty result, so the caller sees no error.

**Evidence** [data.py L188–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L188-L218) `get_timedelta`; [data.py L2882–2889](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2882-L2889) `parse_timedelta`

---

<a id="f-perm-flow-396"></a>

### F-PERM-FLOW-396 · Time text to duration

`calculation` · trigger `called-by:get_time_str and others` · applies to all documents · confidence high

A time object or time text becomes a duration from midnight, ignoring any date part; other values are returned unchanged.

**Evidence** [data.py L221–235](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L221-L235) `to_timedelta`

---

<a id="f-perm-flow-397"></a>

### F-PERM-FLOW-397 · Adding a period to a date

`calculation` · trigger `called-by:add_days, add_months, add_years and callers` · applies to all documents · confidence high

A missing date means now. Text input gives text output, as date and time when it contains a space or hours are added. Years, months, weeks, days, hours, minutes and seconds are added by calendar arithmetic, so month ends are shortened. Unreadable text is refused.

**Refused when**

- The text date cannot be parsed.

**Evidence** [data.py L283–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L283-L322) `add_to_date`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`

---

<a id="f-perm-flow-398"></a>

### F-PERM-FLOW-398 · Declared result types of date addition

`calculation` · trigger `called-by:type checkers only` · applies to all documents · confidence high

Three declarations only state that the result is a date, a date and time or text depending on the flags; they carry no behaviour.

**Evidence** [data.py L238–250](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L238-L250) `add_to_date`; [data.py L253–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L253-L265) `add_to_date`; [data.py L268–280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L268-L280) `add_to_date`

---

<a id="f-perm-flow-399"></a>

### F-PERM-FLOW-399 · Adding days, months or years

`calculation` · trigger `called-by:date arithmetic` · applies to all documents · confidence high

Each adds the single named unit through the general period addition.

**Evidence** [data.py L325–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L327) `add_days`; [data.py L330–332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L330-L332) `add_months`; [data.py L335–337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L335-L337) `add_years`

---

<a id="f-perm-flow-400"></a>

### F-PERM-FLOW-400 · Difference in days

`calculation` · trigger `called-by:date arithmetic` · applies to all documents · confidence high

The first date minus the second in whole days, after converting both to dates; negative when the first is earlier.

**Evidence** [data.py L340–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L342) `date_diff`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`

---

<a id="f-perm-flow-401"></a>

### F-PERM-FLOW-401 · Difference in months counted inclusively

`calculation` · trigger `called-by:auto repeat and reports` · applies to all documents · confidence high

Year difference times 12 plus month difference plus 1; days are ignored.

**Formula**

months = (end year - start year) * 12 + end month - start month + 1

**Evidence** [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`

---

<a id="f-perm-flow-402"></a>

### F-PERM-FLOW-402 · Differences between moments

`calculation` · trigger `called-by:duration calculations` · applies to all documents · confidence high

The difference of two moments as a duration, in seconds, or in hours rounded to 6 decimals.

**Evidence** [data.py L357–359](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L357-L359) `time_diff`; [data.py L362–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L362-L364) `time_diff_in_seconds`; [data.py L367–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L367-L369) `time_diff_in_hours`

---

<a id="f-perm-flow-403"></a>

### F-PERM-FLOW-403 · System time zone and current time

`defaulting` · trigger `called-by:every current time read` · applies to all documents · confidence high

The current time is the wall clock of the system time zone without zone information; when `time_zone` is not set, Asia/Kolkata is used.

**Settings**

- System Settings `time_zone`.

**Evidence** [data.py L372–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L372-L374) `now_datetime`; [data.py L389–391](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L389-L391) `get_system_timezone`

---

<a id="f-perm-flow-404"></a>

### F-PERM-FLOW-404 · Timestamp of a date and estimated remaining time

`calculation` · trigger `called-by:utilities` · applies to all documents · confidence high

A timestamp is that of the start of the given day in server local time. The remaining time is (100 minus percent) divided by percent, times the elapsed seconds; a percent of 0 is not guarded.

**Formula**

remaining = (100 - p) / p * elapsed

**Evidence** [data.py L377–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L377-L381) `get_timestamp`; [data.py L384–386](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L384-L386) `get_eta`

---

<a id="f-perm-flow-405"></a>

### F-PERM-FLOW-405 · Converting from UTC

`calculation` · trigger `called-by:time zone display` · applies to all documents · confidence high

A value without zone is taken as UTC and converted to the requested zone; an unknown zone leaves it unchanged. Variants convert the current moment or a value into the system zone.

**Evidence** [data.py L394–401](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L394-L401) `convert_utc_to_timezone`; [data.py L404–407](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L404-L407) `get_datetime_in_timezone`; [data.py L410–413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L410-L413) `convert_utc_to_system_timezone`

---

<a id="f-perm-flow-406"></a>

### F-PERM-FLOW-406 · Now and today as text

`defaulting` · trigger `called-by:timestamps and date defaults` · applies to all documents · confidence high

Now is date and time text; when the flag `current_date` is set its date replaces today while the clock time stays real. Today and the current time are formatted from the system zone clock.

**Evidence** [data.py L416–425](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L416-L425) `now`; [data.py L428–430](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L428-L430) `nowdate`; [data.py L433–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L433-L435) `today`; [data.py L457–459](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L457-L459) `nowtime`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`

---

<a id="f-perm-flow-407"></a>

### F-PERM-FLOW-407 · Abbreviation of a name

`calculation` · trigger `called-by:avatar and labels` · applies to User · confidence high

First letters of the space separated words up to the maximum length, 2 by default; a question mark when there is none.

**Evidence** [data.py L438–454](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L438-L454) `get_abbr`

---

<a id="f-perm-flow-408"></a>

### F-PERM-FLOW-408 · First day of a month with offsets

`calculation` · trigger `called-by:period calculations` · applies to all documents · confidence high

The month and year offsets are applied to the month of the date, carrying over years, and day 1 is returned, optionally as text.

**Evidence** [data.py L471–486](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L471-L486) `get_first_day`

---

<a id="f-perm-flow-409"></a>

### F-PERM-FLOW-409 · Last day of a month and month end test

`calculation` · trigger `called-by:period calculations` · applies to all documents · confidence high

The last day is the first day of the next month minus one day; a date is a month end when it equals it.

**Evidence** [data.py L576–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L576-L581) `get_last_day`; [data.py L584–587](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L584-L587) `is_last_day_of_the_month`

---

<a id="f-perm-flow-410"></a>

### F-PERM-FLOW-410 · Start of a calendar quarter and year

`calculation` · trigger `called-by:period calculations` · applies to all documents · confidence high

Quarters start in January, April, July and October; the year starts on 1 January. A missing date means today for the quarter.

**Evidence** [data.py L499–507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L499-L507) `get_quarter_start`; [data.py L551–555](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L551-L555) `get_year_start`

---

<a id="f-perm-flow-411"></a>

### F-PERM-FLOW-411 · Start and end of a week

`calculation` · trigger `called-by:period calculations` · applies to all documents · confidence high

The week starts on the configured first day (Sunday by default): the date is moved back by its Sunday based weekday index minus the start index, plus 7 if negative. The week ends 6 days later.

**Settings**

- The configured first day of the week, read by the locale helper.

**Evidence** [data.py L518–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L518-L525) `get_first_day_of_week`; [data.py L528–535](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L528-L535) `get_week_start_offset_days`; [data.py L538–540](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L538-L540) `get_normalized_weekday_index`; [data.py L566–573](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L566-L573) `get_last_day_of_week`; [locale.py L33–39](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L33-L39) `get_first_day_of_the_week`

---

<a id="f-perm-flow-412"></a>

### F-PERM-FLOW-412 · End of a quarter and year

`calculation` · trigger `called-by:period calculations` · applies to all documents · confidence high

The quarter end is the first of the March, June, September and December month ends not before the date; the year end is the day before 1 January of the next year.

**Evidence** [data.py L600–617](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L600-L617) `get_quarter_ending`; [data.py L630–639](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L630-L639) `get_year_ending`

---

<a id="f-perm-flow-413"></a>

### F-PERM-FLOW-413 · Converting a value to a time of day

`calculation` · trigger `called-by:time handling` · applies to all documents · confidence high

The time part of a date and time or duration is taken. Text is read as ISO, then by the tolerant parser, with long hour or day forms read as durations.

**Refused when**

- Text that cannot be parsed and does not look like a long hour or day duration raises the parser error to the caller.

**Evidence** [data.py L642–665](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L642-L665) `get_time`; [data.py L2882–2889](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2882-L2889) `parse_timedelta`

---

<a id="f-perm-flow-414"></a>

### F-PERM-FLOW-414 · Standard text forms of date and time

`calculation` · trigger `called-by:formatting` · applies to all documents · confidence high

Text input is parsed first; results are year-month-day, optionally followed by the time with microseconds.

**Evidence** [data.py L668–672](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L668-L672) `get_datetime_str`; [data.py L675–679](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L675-L679) `get_date_str`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`

---

<a id="f-perm-flow-415"></a>

### F-PERM-FLOW-415 · Duration as clock text

`calculation` · trigger `called-by:formatting` · applies to all documents · confidence high

Hours, minutes and seconds are derived from the seconds part of a duration without zero padding; whole days are dropped.

**Evidence** [data.py L682–689](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L682-L689) `get_time_str`

---

<a id="f-perm-flow-416"></a>

### F-PERM-FLOW-416 · User date and time formats

`defaulting` · trigger `called-by:formatting` · applies to all documents · confidence high

The preferred formats are looked up once per request and cached.

**Evidence** [data.py L692–697](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L692-L697) `get_user_date_format`; [data.py L703–708](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L703-L708) `get_user_time_format`

---

<a id="f-perm-flow-417"></a>

### F-PERM-FLOW-417 · Formatting a date for display

`report` · trigger `called-by:display of dates` · applies to all documents · confidence high

An empty value gives empty text. The given or user format is applied in the user language; if the locale is unknown or the format invalid, a plain conversion of the common day, month and year tokens is used.

**Evidence** [data.py L711–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L739) `format_date`

---

<a id="f-perm-flow-418"></a>

### F-PERM-FLOW-418 · Formatting a time for display

`report` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

An empty value gives empty text. The given or user time format is applied in the user language; an unknown locale or bad format falls back to hours, minutes and seconds.

**Evidence** [data.py L745–770](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L745-L770) `format_time`

---

<a id="f-perm-flow-419"></a>

### F-PERM-FLOW-419 · Formatting a date and time for display

`report` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

An empty value gives no result at all, not empty text. Without a format the user date and time formats are joined; an unknown locale or bad format falls back to year-month-day with the time.

**Evidence** [data.py L773–798](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L773-L798) `format_datetime`

---

<a id="f-perm-flow-420"></a>

### F-PERM-FLOW-420 · Formatting a duration

`report` · trigger `called-by:formatters, exporters and query reports` · applies to all documents · confidence high

Seconds are cut to a whole number and written as days, hours, minutes and seconds, leaving out zero parts; zero gives empty text. With `hide_days` the hours are not capped at a day. A negative value gets a leading minus.

**Evidence** [data.py L801–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L801-L833) `format_duration`

---

<a id="f-perm-flow-421"></a>

### F-PERM-FLOW-421 · Reading a duration text back to seconds

`calculation` · trigger `called-by:data import` · applies to all documents · confidence high

After format validation the day, hour, minute and second parts are converted in that order with 24 hours per day and added. Text without any part counts as 0.

**Formula**

seconds = d*24*60*60 + h*60*60 + m*60 + s

**Evidence** [data.py L836–863](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L836-L863) `duration_to_seconds`

---

<a id="f-perm-flow-422"></a>

### F-PERM-FLOW-422 · Accepted duration format

`validation` · trigger `called-by:duration_to_seconds` · applies to all documents · confidence high

A duration text must be made of optional day, hour, minute and second parts in that order, with the hour, minute and second parts separated from earlier text by a space; negative values do not match.

**Refused when**

- The text does not match the duration pattern.

**Evidence** [data.py L866–870](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L866-L870) `validate_duration_format`; [data.py L83–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L83-L83) `<module>`

---

<a id="f-perm-flow-423"></a>

### F-PERM-FLOW-423 · Weekday names

`data-model` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The seven weekdays are named in Monday to Sunday order, which is the order used to look up the name of a date.

**Evidence** [data.py L873–878](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L873-L878) `get_weekdays`

---

<a id="f-perm-flow-424"></a>

### F-PERM-FLOW-424 · Weekday of a date

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The name of the weekday of the given value, or of the current system time when none is given.

**Evidence** [data.py L881–893](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L881-L893) `get_weekday`; [data.py L873–878](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L873-L878) `get_weekdays`

---

<a id="f-perm-flow-425"></a>

### F-PERM-FLOW-425 · Month name of a date

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The calendar month name of the given value, or of the current time when none is given.

**Evidence** [data.py L896–907](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L896-L907) `get_month`

---

<a id="f-perm-flow-426"></a>

### F-PERM-FLOW-426 · Past date ranges for named periods

`calculation` · trigger `called-by:Timespan filters in list queries` · applies to all documents · confidence high

Relative to today: last 7, 14, 30 or 90 days run from that many days back to today. Last week, month, quarter and year are the whole previous calendar period. Last 6 months runs from the start of the quarter containing the day 6 months ago to the end of the quarter containing the day 3 months ago.

**Evidence** [data.py L910–949](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L910-L949) `get_timespan_date_range`

---

<a id="f-perm-flow-427"></a>

### F-PERM-FLOW-427 · Current and future date ranges

`calculation` · trigger `called-by:Timespan filters in list queries` · applies to all documents · confidence high

Yesterday, today and tomorrow are single days; this week, month, quarter and year are whole calendar periods. Next 7, 14 or 30 days start today. Next week, month, quarter and year are whole following periods, and next 6 months runs from the quarter of 3 months ahead to the end of the quarter of 6 months ahead. An unknown name gives nothing.

**Evidence** [data.py L950–1006](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L950-L1006) `get_timespan_date_range`

---

<a id="f-perm-flow-428"></a>

### F-PERM-FLOW-428 · Long date in the site language

`report` · trigger `called-by:email reports and templates` · applies to all documents · confidence high

The date is written in long form (or the requested format) in the user language, English when none is set; an empty date means today.

**Evidence** [data.py L1009–1014](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1009-L1014) `global_date_format`; [data.py L119–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L148) `getdate`

---

<a id="f-perm-flow-429"></a>

### F-PERM-FLOW-429 · Common members of two lists

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Returns the set of members present in both inputs, which is empty when there is none.

**Evidence** [data.py L1017–1019](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1017-L1019) `has_common`

---

<a id="f-perm-flow-430"></a>

### F-PERM-FLOW-430 · Deprecated type casting used by documents

`calculation` · trigger `called-by:Document.cast` · applies to all documents · confidence high

Currency, Float and Percent become decimals, Int and Check whole numbers, text like types text, Date a date (an empty value means today), Datetime a date and time, Time a duration; other types are unchanged. A deprecation notice is printed unless switched off.

**Evidence** [data.py L1022–1059](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1022-L1059) `cast_fieldtype`

---

<a id="f-perm-flow-431"></a>

### F-PERM-FLOW-431 · Casting a value by field type

`calculation` · trigger `called-by:database value reads, filter comparison` · applies to all documents · confidence high

Numbers default to 0 and Check accepts the words true and false; text types become text with nothing as empty text. An empty Date or Datetime becomes the first day of year 1 (midnight for Datetime), Time becomes a duration, and other types are unchanged.

**Evidence** [data.py L1062–1108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1062-L1108) `cast`

---

<a id="f-perm-flow-432"></a>

### F-PERM-FLOW-432 · Declared result types of number conversion

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Three declarations only describe result types (whole number when the precision is 0, otherwise a decimal, and zero for nothing); they carry no behaviour.

**Evidence** [data.py L1111–1112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1111-L1112) `flt`; [data.py L1115–1116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1115-L1116) `flt`; [data.py L1119–1120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1119-L1120) `flt`

---

<a id="f-perm-flow-433"></a>

### F-PERM-FLOW-433 · Converting to a decimal number

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The decimal conversion helper `flt` returns 0.0 for None. For text it first removes every comma, then converts the value to a floating point number. When a `precision` is given (including 0) the number is rounded to it by the helper `rounded` with the optional `rounding_method`. Any failure during conversion or rounding yields 0.0, except an invalid rounding method name, which is passed on to the caller as an error. Without a `precision` no rounding is applied.

**Refused when**

- An invalid rounding method name (`InvalidRoundingMethod`) is raised to the caller instead of being turned into 0.0.

**Edge cases**

- Text that is not a number, and objects that cannot be converted, give 0.0.

**Evidence** [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`

---

<a id="f-perm-flow-434"></a>

### F-PERM-FLOW-434 · Converting to a whole number

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Nothing or an unreadable value gives the default (0). Otherwise the value is read as an integer, or as a decimal and cut toward zero.

**Evidence** [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="f-perm-flow-435"></a>

### F-PERM-FLOW-435 · Floor and ceiling

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The value is converted to a decimal and rounded down or up to a whole number; any failure gives 0.

**Evidence** [data.py L1195–1201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1195-L1201) `floor`; [data.py L1204–1210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1204-L1210) `ceil`

---

<a id="f-perm-flow-436"></a>

### F-PERM-FLOW-436 · Converting to text

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Any value is converted to text with the given encoding, nothing becoming empty text.

**Evidence** [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `cstr`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`

---

<a id="f-perm-flow-437"></a>

### F-PERM-FLOW-437 · Reading boolean words

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The text true or 1 gives true and false or 0 gives false, ignoring case; anything else, including non text, is returned unchanged.

**Evidence** [data.py L1218–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1218-L1239) `sbool`

---

<a id="f-perm-flow-438"></a>

### F-PERM-FLOW-438 · Choosing the rounding method

`calculation` · trigger `called-by:flt and document field rounding` · applies to all documents · confidence high

The precision is made a whole number. The method is the one passed in, else the system setting `rounding_method`, else the legacy bankers method; the three methods are bankers, legacy bankers and commercial, and any other name is refused.

**Settings**

- System Settings `rounding_method`.

**Refused when**

- The rounding method name is unknown.

**Evidence** [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="f-perm-flow-439"></a>

### F-PERM-FLOW-439 · Legacy bankers rounding

`calculation` · trigger `called-by:rounded` · applies to all documents · confidence high

The scaled number is first rounded to 8 decimals. With precision 0 an exact half goes to the even neighbour; with a precision an exact half always goes up toward positive infinity; other values round normally.

**Evidence** [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`

---

<a id="f-perm-flow-440"></a>

### F-PERM-FLOW-440 · Commercial rounding

`calculation` · trigger `called-by:rounded` · applies to all documents · confidence high

Zero stays 0.0. Ties go away from zero: a correction of one unit in the last place is added with the sign of the number before rounding. When that unit is at least a quarter of the rounding step, the exact decimal value is rounded half up instead.

**Evidence** [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

---

<a id="f-perm-flow-441"></a>

### F-PERM-FLOW-441 · Bankers rounding

`calculation` · trigger `called-by:rounded` · applies to all documents · confidence high

Zero gives 0.0. The absolute value is scaled and cleaned to 12 decimals; a value within a tiny relative tolerance of a half goes to the even neighbour, others round normally, and the sign is restored.

**Evidence** [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="f-perm-flow-442"></a>

### F-PERM-FLOW-442 · Remainder with precision

`calculation` · trigger `called-by:round_based_on_smallest_currency_fraction` · applies to all documents · confidence high

Both numbers are scaled by the precision (2 by default) before taking the remainder, which is scaled back and rounded. A zero divisor is not guarded and fails.

**Evidence** [data.py L1340–1350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1340-L1350) `remainder`

---

<a id="f-perm-flow-443"></a>

### F-PERM-FLOW-443 · Division that tolerates zero

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

A zero divisor gives 0; otherwise the quotient is rounded to the precision, 2 by default.

**Evidence** [data.py L1353–1364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1353-L1364) `safe_div`

---

<a id="f-perm-flow-444"></a>

### F-PERM-FLOW-444 · Rounding to the smallest currency fraction

`calculation` · trigger `called-by:ERPNext rounded total and UAE regional totals` · applies to Currency · confidence high

When the currency has a smallest fraction value, a remainder above half of it rounds up to the next multiple and otherwise (including exactly half) down. Without one the value is rounded to a whole number. The result is then held to the precision, 2 by default.

**Settings**

- Currency `smallest_currency_fraction_value`.

**Evidence** [data.py L1367–1381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1367-L1381) `round_based_on_smallest_currency_fraction`; [data.py L1340–1350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1340-L1350) `remainder`

---

<a id="f-perm-flow-445"></a>

### F-PERM-FLOW-445 · Byte encoding and query value normalising

`data-model` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Text, or each text in a list, is encoded to bytes and other values are unchanged. Query values that are dates become text and durations become hours and minutes without seconds.

**Evidence** [data.py L1384–1396](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1384-L1396) `encode`; [data.py L1399–1407](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1399-L1407) `parse_val`

---

<a id="f-perm-flow-446"></a>

### F-PERM-FLOW-446 · Configured currency precision

`defaulting` · trigger `called-by:fmt_money` · applies to all documents · confidence high

The default `currency_precision` as a whole number, or nothing when unset or empty.

**Settings**

- Default `currency_precision`.

**Evidence** [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`

---

<a id="f-perm-flow-447"></a>

### F-PERM-FLOW-447 · Precision used to print money

`calculation` · trigger `called-by:formatters and templates` · applies to Currency · confidence high

The number format is the given one or the user locale format. Precision is the argument, else the configured currency precision, else that of the format. Above 2, a value with fewer than 3 decimals gets the decimals implied by the currency fraction units (100 if unset) or by the format, and otherwise the precision shrinks to the number of decimals present. Text is converted first and nothing is 0.

**Evidence** [data.py L1416–1461](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1416-L1461) `fmt_money`

---

<a id="f-perm-flow-448"></a>

### F-PERM-FLOW-448 · Grouping, sign and symbol of money

`report` · trigger `called-by:formatters and templates` · applies to Currency · India-specific · confidence high

The last 3 integer digits form the first group, then groups of 2 for the format `#,##,###.##` and of 3 otherwise, joined with the thousands separator; a minus is prefixed unless the text is exactly 0. Unless the global default `hide_currency_symbol` is on, the currency symbol (or code) is added before or after according to the currency.

**Settings**

- Global default `hide_currency_symbol`.

**Evidence** [data.py L1463–1500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1463-L1500) `fmt_money`

---

<a id="f-perm-flow-449"></a>

### F-PERM-FLOW-449 · Deprecated module attribute

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Reading the old `number_format_info` name only issues a deprecation warning and yields nothing; other missing names raise the usual attribute error.

**Refused when**

- A name that does not exist is requested.

**Evidence** [data.py L1506–1520](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1506-L1520) `__getattr__`

---

<a id="f-perm-flow-450"></a>

### F-PERM-FLOW-450 · Amount in words: inputs and defaults

`report` · trigger `called-by:ERPNext and HRMS documents` · applies to Currency · India-specific · confidence high

A value that cannot be read as a number, or a negative one, gives empty text. The currency defaults to the `currency` default and then to INR, the fraction name and fraction units come from the currency, and the number of decimals is taken from the fraction units (none without them).

**Evidence** [data.py L1526–1568](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1526-L1568) `money_in_words`

---

<a id="f-perm-flow-451"></a>

### F-PERM-FLOW-451 · Amount in words: composing the text

`report` · trigger `called-by:ERPNext and HRMS documents` · applies to Currency · India-specific · confidence high

A zero amount reads as currency and Zero; an amount below 1 as the fraction words and fraction name. Otherwise currency precedes the words, except DZD, which follows with Dinars; a non zero fraction is added with and. The text ends with only, except for DZD which ends with a full stop. Digits are grouped by lakhs when the number format is `#,##,###.##`.

**Evidence** [data.py L1570–1601](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1570-L1601) `money_in_words`; [data.py L1574–1575](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1574-L1575) `money_in_words.fraction_in_words`

---

<a id="f-perm-flow-452"></a>

### F-PERM-FLOW-452 · Whole number in words

`report` · trigger `called-by:money_in_words` · applies to all documents · India-specific · confidence high

The number is cut to a whole number and written in words, using Indian English grouping when millions are not wanted, else the user language, falling back to English. Spanish forms are adjusted and hyphens become spaces.

**Evidence** [data.py L1607–1621](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1607-L1621) `in_words`

---

<a id="f-perm-flow-453"></a>

### F-PERM-FLOW-453 · Detecting HTML and image paths

`validation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Text containing any tag counts as HTML and non text never does. A path, without its query part, is an image when its guessed media type is an image type.

**Evidence** [data.py L1624–1628](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1624-L1628) `is_html`; [data.py L1631–1637](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1631-L1637) `is_image`; [data.py L84–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L84-L84) `<module>`

---

<a id="f-perm-flow-454"></a>

### F-PERM-FLOW-454 · Outgoing address guard

`permission` · trigger `called-by:file downloads and print thumbnails` · applies to all documents · confidence high

Only http and https addresses with a resolvable host are accepted, and any resolved private, loopback, link local or reserved address is refused.

**Refused when**

- The scheme is not allowed.
- The address has no host.
- The host cannot be resolved.
- The host resolves to an internal address.

**Evidence** [data.py L1640–1669](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1640-L1669) `validate_egress_url`

---

<a id="f-perm-flow-455"></a>

### F-PERM-FLOW-455 · Which images are thumbnailed for print

`report` · trigger `called-by:table print template` · applies to all documents · confidence high

Only http, https and root relative addresses are processed; other values are returned as is. Results are cached for the request by address, size and quality. A relative path must resolve to a file inside the public folder; an external address must pass the outgoing address guard.

**Evidence** [data.py L1672–1712](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1672-L1712) `get_image_thumbnail_uri`

---

<a id="f-perm-flow-456"></a>

### F-PERM-FLOW-456 · Downloading and encoding a thumbnail

`report` · trigger `called-by:table print template` · applies to all documents · confidence high

External images are fetched without retries or redirects, with a 5 second timeout, and abandoned above 20 MB. The image is fitted in a box of 400 pixels by default and saved as PNG when it has transparency or a palette, else JPEG at quality 80. Any failure returns the original address.

**Evidence** [data.py L1713–1750](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1713-L1750) `get_image_thumbnail_uri`; [data.py L1672–1673](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1672-L1673) `get_image_thumbnail_uri`

---

<a id="f-perm-flow-457"></a>

### F-PERM-FLOW-457 · Placeholder thumbnail of a stored image

`report` · trigger `called-by:blurred image template` · applies to all documents · confidence high

A source outside `/files`, containing two dots, or an SVG gives nothing, and an empty source is refused. Otherwise a 50 pixel thumbnail with the original width and height is produced and cached by source; a missing or unreadable file gives nothing.

**Refused when**

- The image source is empty.

**Evidence** [data.py L1753–1801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1753-L1801) `get_thumbnail_base64_for_image`; [data.py L1780–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1780-L1799) `get_thumbnail_base64_for_image._get_base64`

---

<a id="f-perm-flow-458"></a>

### F-PERM-FLOW-458 · Image and PDF as base64

`report` · trigger `called-by:thumbnails and server scripts` · applies to all documents · confidence high

An image is encoded in the format of its extension, jpg counting as JPEG. A PDF is encoded only when the name has no parent folder step, ends in pdf or PDF and the file exists.

**Evidence** [data.py L1804–1812](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1804-L1812) `image_to_base64`; [data.py L1815–1831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1815-L1831) `pdf_to_base64`

---

<a id="f-perm-flow-459"></a>

### F-PERM-FLOW-459 · Removing and escaping markup

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Stripping removes everything between angle brackets; escaping replaces the five special characters and leaves non text unchanged.

**Evidence** [data.py L1838–1840](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1838-L1840) `strip_html`; [data.py L1843–1859](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1843-L1859) `escape_html`

---

<a id="f-perm-flow-460"></a>

### F-PERM-FLOW-460 · Relative time text

`report` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

An empty value gives empty text. Otherwise the difference from the current system time is worded in the user language, with a direction in long form, or briefly without it.

**Evidence** [data.py L1862–1881](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1862-L1881) `pretty_date`

---

<a id="f-perm-flow-461"></a>

### F-PERM-FLOW-461 · Lists joined with or and and

`report` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The localised list pattern for two or for the last item is used, else a translated fallback; the items are then joined with commas, the last with the pattern, and quoted unless asked otherwise. One item is returned alone and an empty list gives empty text.

**Evidence** [data.py L1884–1899](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1884-L1899) `comma_or`; [data.py L1902–1917](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1902-L1917) `comma_and`; [data.py L1920–1940](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1920-L1940) `comma_sep`

---

<a id="f-perm-flow-462"></a>

### F-PERM-FLOW-462 · Lines and stripped joins

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

A list is joined one item per line, a single item stays alone and a non list is returned unchanged; another helper joins the non empty items after trimming them.

**Evidence** [data.py L1943–1959](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1943-L1959) `new_line_sep`; [data.py L1962–1964](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1962-L1964) `filter_strip_join`

---

<a id="f-perm-flow-463"></a>

### F-PERM-FLOW-463 · Choosing the host of a site address

`integration` · trigger `called-by:links in emails, notifications and documents` · applies to all documents · confidence high

A full http or https address is returned unchanged. The configured host name wins; without it the request host (unless overrides are disallowed), then the site name (https when a certificate or a matching wildcard certificate is configured), then the Website Settings subdomain, then the local loopback address.

**Settings**

- Site configuration `host_name` and `ssl_certificate`; Website Settings `subdomain`.

**Evidence** [data.py L1967–2008](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1967-L2008) `get_url`

---

<a id="f-perm-flow-464"></a>

### F-PERM-FLOW-464 · Path and port of a site address

`integration` · trigger `called-by:links in emails, notifications and documents` · applies to all documents · confidence high

For a full address without a path the request path is used. Outside production restarts, a missing port is appended from `http_port`, or the webserver port in developer mode; the path is then joined to the host.

**Evidence** [data.py L2010–2027](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2010-L2027) `get_url`; [data.py L2045–2051](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2045-L2051) `url_contains_port`

---

<a id="f-perm-flow-465"></a>

### F-PERM-FLOW-465 · Host taken from the request

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The request host or Host header is used, with https only when the forwarded protocol header says so; without a request nothing is returned.

**Evidence** [data.py L2030–2031](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2030-L2031) `get_request_host`; [data.py L2034–2042](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2034-L2042) `get_host_name_from_request`

---

<a id="f-perm-flow-466"></a>

### F-PERM-FLOW-466 · Bare host name of the site

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The value is returned as the bare host name of the site: the site address with its scheme part removed.

**Evidence** [data.py L2054–2059](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2054-L2059) `get_host_name`

---

<a id="f-perm-flow-467"></a>

### F-PERM-FLOW-467 · Links to forms, lists and workspaces

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

A form address is the desk path of the type slug and the encoded name (the type alone without a name); a list address is the type slug. A form link is labelled by the given label, else the name, else the translated type; the label is not escaped. Private workspaces have their own prefix, and one variant gives a path without host.

**Evidence** [data.py L2141–2152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2141-L2152) `get_url_to_form`; [data.py L2062–2073](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2062-L2073) `get_link_to_form`; [data.py L2155–2161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2155-L2161) `get_url_to_list`; [data.py L2076–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2076-L2080) `get_url_to_workspace`; [data.py L2133–2138](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2133-L2138) `get_absolute_url`

---

<a id="f-perm-flow-468"></a>

### F-PERM-FLOW-468 · Report links and their filters

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Report Builder reports open under their type and others as query reports. Filters are written into the address: plain values are URL encoded, list conditions are written as operator and value pairs, with two bounds for between, and the pairs are joined.

**Evidence** [data.py L2083–2130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2083-L2130) `get_link_to_report`; [data.py L2164–2177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2164-L2177) `get_url_to_report`; [data.py L2180–2185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2180-L2185) `get_url_to_report_with_filters`

---

<a id="f-perm-flow-469"></a>

### F-PERM-FLOW-469 · Link to a filtered list

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The list address is extended with a name is in list filter when names are given; the link label defaults to the translated type.

**Evidence** [data.py L2188–2202](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2188-L2202) `get_filtered_list_url`; [data.py L2205–2220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2205-L2220) `get_filtered_list_link`

---

<a id="f-perm-flow-470"></a>

### F-PERM-FLOW-470 · In memory like matching

`calculation` · trigger `called-by:in memory filter comparison` · applies to all documents · confidence high

Non text never matches. A pattern wrapped in percent signs means contains, a leading one ends with, a trailing one starts with, and a pattern without any also means contains. Matching is case sensitive and inner wildcards are literal.

**Evidence** [data.py L2223–2234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2223-L2234) `sql_like`

---

<a id="f-perm-flow-471"></a>

### F-PERM-FLOW-471 · Set and not set operator

`calculation` · trigger `called-by:in memory filter comparison` · applies to all documents · confidence high

Nothing and empty text are not set; every other value, including 0, is set. The pattern must be set or not set, in any case.

**Refused when**

- The pattern is neither set nor not set.

**Evidence** [data.py L2237–2253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2237-L2253) `filter_operator_is`; [data.py L2241–2246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2241-L2246) `filter_operator_is.is_set`

---

<a id="f-perm-flow-472"></a>

### F-PERM-FLOW-472 · Timespan and between operators

`calculation` · trigger `called-by:in memory filter comparison` · applies to all documents · confidence high

A timespan match requires a non empty value whose date lies inside the named range, bounds included. Between requires a value that exists and lies within both bounds, inclusive.

**Edge cases**

- An unknown timespan name has no range and the comparison fails with an error.

**Evidence** [data.py L2256–2261](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2256-L2261) `filter_operator_timespan`; [data.py L2280–2285](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2280-L2285) `filter_operator_between`

---

<a id="f-perm-flow-473"></a>

### F-PERM-FLOW-473 · Day bounds for datetime between

`calculation` · trigger `called-by:compare` · applies to all documents · confidence high

Text containing a space is read as date and time, other text as a date. A date is given the supplied clock time, and existing date and time values stay.

**Evidence** [data.py L2264–2277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2264-L2277) `convert_type_for_between_filters`

---

<a id="f-perm-flow-474"></a>

### F-PERM-FLOW-474 · Matching a document against filters

`calculation` · trigger `called-by:document naming rules, automation conditions and others` · applies to all documents · confidence high

Filters are normalised for the document type; each one must pass, the first failure ending the check. Tree operators are first turned into an in or not in list of related records.

**Evidence** [data.py L2312–2329](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2312-L2329) `evaluate_filters`

---

<a id="f-perm-flow-475"></a>

### F-PERM-FLOW-475 · Casting before comparison

`calculation` · trigger `called-by:filters and document conditions` · applies to all documents · confidence high

With a field type, is and Timespan keep the values, in and not in cast only the left value when it exists, between casts the value and both bounds (date only datetime bounds become start and end of day), and all other operators cast both sides. An unknown operator is simply false.

**Edge cases**

- The operator table is case sensitive, so lowercase timespan, previous and next, which filter parsing accepts, compare as false here.

**Evidence** [data.py L2332–2378](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2332-L2378) `compare`; [data.py L2288–2311](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2288-L2311) `<module>`

---

<a id="f-perm-flow-476"></a>

### F-PERM-FLOW-476 · Reading one filter

`validation` · trigger `called-by:list queries and filter evaluation` · applies to all documents · confidence high

The field name is sanitised and the operator must be a known one (or one supplied by extra filter configuration), compared without case. A field missing from the type is assigned to the first child table that has it, and the field type is looked up, staying empty for a missing type.

**Refused when**

- The operator is not in the allowed set.

**Evidence** [data.py L2381–2450](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2381-L2450) `get_filter`

---

<a id="f-perm-flow-477"></a>

### F-PERM-FLOW-477 · Filter shapes

`data-model` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

A key and value becomes a type, field, operator, value row, a plain value meaning equals; a list of rows becomes a map from field to operator and value, later rows replacing earlier ones.

**Evidence** [data.py L2453–2458](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2453-L2458) `make_filter_tuple`; [data.py L2461–2469](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2461-L2469) `make_filter_dict`

---

<a id="f-perm-flow-478"></a>

### F-PERM-FLOW-478 · Sanitising a column name

`validation` · trigger `called-by:get_filter` · applies to all documents · confidence high

Comments are removed and keywords lowercased (on MariaDB also hash comments). A name with a comma, quote, bracket, semicolon or newline is refused; if it mentions `ifnull` it is refused only when it also contains a forbidden word such as select, delete, drop, update, case, and or or. Results are cached.

**Refused when**

- The column name contains disallowed characters or words.

**Evidence** [data.py L2472–2473](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2472-L2473) `sanitize_column`; [data.py L2477–2521](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2477-L2521) `_sanitize_column`; [data.py L2499–2500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2499-L2500) `_sanitize_column._raise_exception`; [data.py L85–85](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L85-L85) `<module>`

---

<a id="f-perm-flow-479"></a>

### F-PERM-FLOW-479 · Making relative links absolute

`integration` · trigger `called-by:emails, printing and PDF generation` · applies to all documents · confidence high

Relative href, src and style url references get the site address in front, adding a slash when missing; mail, data and telephone links are left alone, and a style url also gets an important flag for print.

**Evidence** [data.py L2524–2530](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2524-L2530) `scrub_urls`; [data.py L2533–2560](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2533-L2560) `expand_relative_urls`; [data.py L2544–2556](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2544-L2556) `expand_relative_urls._expand_relative_urls`; [data.py L77–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L77-L82) `<module>`

---

<a id="f-perm-flow-480"></a>

### F-PERM-FLOW-480 · Encoding addresses in markup

`integration` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

The address is percent encoded, keeping the usual reserved characters; inside markup only absolute http links in href and src are encoded.

**Evidence** [data.py L2563–2568](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2563-L2568) `quoted`; [data.py L2571–2577](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2571-L2577) `quote_urls`; [data.py L2572–2575](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2572-L2575) `quote_urls._quote_url`; [data.py L74–76](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L74-L76) `<module>`

---
