---
title: "F-MODEL: rules 001 to 123"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-001"></a>

### F-MODEL-001 · Attachment field types raise the attachment limit

`validation` · trigger `validate` · applies to DocType · confidence high

The attachment field types are Attach and Attach Image (`attachment_fieldtypes`). When a document type definition is saved with a non-empty attachment limit (`max_attachments`) that is smaller than the number of its own fields of these two types, the limit is raised to that number and the user is shown a short notice. When the limit is zero or empty, or is equal to or larger than the number of attachment fields, it is left unchanged. The save is never refused for this reason.

**Conditions**

- `max_attachments` is non-zero.
- The count of attachment fields in `fields` is strictly greater than `max_attachments`.

**Evidence** [__init__.py L48–51](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L48-L51) `<module>`; [doctype.py L467–478](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L467-L478) `DocType.ensure_minimum_max_attachment_limit`; [doctype.py L248–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L248-L248) `DocType.validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-002"></a>

### F-MODEL-002 · Definitions of standard fields for tools that list fields

`data-model` · trigger `called-by: data export, list filter validation, automation flow and studio field listing` · applies to all document types · confidence high

A fixed catalogue (`std_fields`) describes standard fields for code that lists fields. In order it holds: `name` (Link, label ID), `owner` (Link to User, Created By), `idx` (Int, Index), `creation` (Datetime, Created On), `modified` (Datetime, Last Updated On), `modified_by` (Link to User, Last Updated By), `_user_tags` (Data, Tags), `_liked_by` (Data, Liked By), `_assign` (Text, Assigned To) and `docstatus` (Int, Document Status). Saved list filters may refer to any of these names in addition to the fields of the document type and `status_field`.

**Edge cases**

- The catalogue has no entry for `_seen`, `_comments` or the child table columns.

**Evidence** [__init__.py L144–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L144-L160) `<module>`; [list_filter.py L210–215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/list_filter/list_filter.py#L210-L215) `_get_valid_filter_fields`

---

<a id="f-model-003"></a>

### F-MODEL-003 · Creation time and owner can only be set once

`validation` · trigger `validate` · applies to all document types · confidence high

The fields of a document type that may only be set once are those marked `set_only_once`, plus the standard fields `creation` (Datetime) and `owner` (Data), which are added when the type does not already list a field of that name among them. The comparison that refuses a change on an existing document is described by rule [F-MODEL-174](/kb/rules/f-model-2/#f-model-174).

**Evidence** [meta.py L140–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L140-L143) `Meta`; [meta.py L233–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L233-L242) `Meta._set_only_once_fields`; [meta.py L235–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L235-L242) `Meta._set_only_once_fields`; [meta.py L231–231](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L231-L231) `Meta.get_set_only_once_fields`

---

<a id="f-model-004"></a>

### F-MODEL-004 · Document status values

`state` · trigger `called-by:DocStatus` · applies to all document types · confidence high

The document status (`docstatus`) is a whole number with three named values: DRAFT 0, SUBMITTED 1 and CANCELLED 2. The status object answers whether it is draft, submitted or cancelled by equality with these values, so any other number answers no to all three. The names are also available as the `draft`, `submitted` and `cancelled` helpers, and older static accessors return the same constants.

**Edge cases**

- The type is a plain integer subclass, so constructing it with another number does not fail.
- The status type is a plain integer subclass, so constructing it with another number does not fail.

**Evidence** [docstatus.py L30–32](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L30-L32) `<module>`; [docstatus.py L5–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L5-L27) `DocStatus`; [docstatus.py L6–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L6-L13) `DocStatus.is_draft`; [docstatus.py L17–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L17-L27) `DocStatus.draft`

---

<a id="f-model-005"></a>

### F-MODEL-005 · Workflow error categories

`validation` · trigger `called-by: get_transitions, run_workflow_transition, validate_workflow` · applies to Workflow · confidence high

Workflow refusals use three error categories, each a kind of validation error. `WorkflowStateError` is raised when a document has an empty workflow state while its transitions are requested. `WorkflowTransitionError` is raised when the requested action is not among the allowed transitions. `WorkflowPermissionError` is raised when a save changes the state and no allowed transition leads there, including a new document with no earlier saved version (`_doc_before_save`) whose state differs from the one assumed for it. A refused self approval is a plain validation error, not one of these three.

**Refused when**

- Transitions are requested for a document with an empty state field and the caller asked for a bare exception (`raise_exception`): the state error is raised without a message.
- Transitions are requested for a document with an empty state field otherwise: the user is told the workflow state is not set.
- An action is applied that is not among the allowed transitions.
- A document without an earlier saved version has a state other than the first one.
- A saved state change matches no transition allowed to the user.
- The user owns the document and the transition does not allow self approval.

**Evidence** [workflow.py L23–32](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L23-L32) `<module>`; [workflow.py L63–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L63-L69) `get_transitions`; [workflow.py L139–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L139-L143) `run_workflow_transition`; [workflow.py L283–299](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L283-L299) `validate_workflow`

---

<a id="f-model-006"></a>

### F-MODEL-006 · Cached parsing of a query field

`integration` · trigger `called-by:sanitize_fields` · applies to all document types queried through the legacy query builder · confidence high

A field expression is parsed with the SQL parsing library and the first statement is returned. Nothing is returned when parsing yields no statement. Results are cached for up to 128 distinct inputs.

**Evidence** [db_query.py L43–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L43-L55) `_parse_sql`

---

<a id="f-model-007"></a>

### F-MODEL-007 · Adding a comment to a document

`automation` · trigger `api: run_doc_method of the whitelisted Document.add_comment; called-by: server code that records a note on a document` · applies to all documents · confidence high

A Comment record is created that points to the document through `reference_doctype` and `reference_name`. Its `comment_type` defaults to Comment, `comment_email` and `comment_by` are stored as passed (empty by default), and its content is the given text or, when the text is empty, the comment type. It is inserted ignoring permissions and returned; the commented document itself is not saved or validated again. A browser call of this method goes through the generic document method runner, which requires read permission on the document before the method runs.

**Refused when**

- A browser caller has no read permission on the document.

**Edge cases**

- Because the insert ignores permissions, any caller allowed to invoke the method on the document can comment without create permission on `Comment`.
- Because the insert ignores permissions, a caller allowed to run the method on the document can comment without create permission on `Comment`.

**Evidence** [document.py L2086–2108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2086-L2108) `Document.add_comment`; [handler.py L319–334](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L319-L334) `run_doc_method`

---

<a id="f-model-008"></a>

### F-MODEL-008 · Parent of a child row object

`data-model` · trigger `called-by: permission-level value reset and controller code (parent_doc)` · applies to all documents · confidence high

A child row gives access to its parent document through `parent_doc`: a weak reference is dereferenced, a direct document reference is returned as is, and otherwise the result is empty. The property can be assigned, and deleting it sets the reference to empty. A collected parent, or a row never attached to a parent object, therefore yields nothing. No database read is made.

**Evidence** [document.py L2524–2539](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2524-L2539) `Document.parent_doc`; [document.py L2525–2531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2525-L2531) `Document.parent_doc`

---

<a id="f-model-009"></a>

### F-MODEL-009 · Whether a type is virtual or Single

`data-model` · trigger `called-by: loading and linking` · applies to all documents · confidence high

Two lookups tell whether a document type is virtual (`is_virtual`) and whether it is a single-record type (`issingle`). Both answers are cached per site. During installation or migration they are read directly from the DocType table, and the virtual lookup answers no when that table has no `is_virtual` column yet; otherwise they come from the type metadata and default to no. The single lookup always answers no for DocType and for the row types of its own definition tables; the virtual lookup has no such shortcut.

**Porting notes**

- A cached answer stays until the site cache is cleared.

**Evidence** [__init__.py L140–149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L140-L149) `is_virtual_doctype`; [__init__.py L152–162](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L152-L162) `is_single_doctype`; [document.py L106–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L106-L106) `<module>`

---

<a id="f-model-010"></a>

### F-MODEL-010 · Core document types

`permission` · trigger `called-by:CustomizeForm.validate_doctype; called-by:get_permitted_fields` · applies to DocType, Custom Field, Customize Form, Data Import · confidence high

DefaultValue, DocType, DocField, DocPerm, DocType Action, DocType Link, User, Role, Has Role, Page, Module Def, Print Format, Report, Customize Form, Customize Form Field, Property Setter, Custom Field and Client Script are core document types. They cannot be customised or given custom fields, data import is blocked for all of them except User, Role and Print Format, and field-level read restrictions are not applied to their column list, except for User.

**Refused when**

- A core document type is opened for customisation.

**Edge cases**

- Asking for the field list of a core document type for a custom field only shows a message.

**Evidence** [__init__.py L105–125](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L105-L125) `<module>`; [customize_form.py L130–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/customize_form/customize_form.py#L130-L131) `CustomizeForm.validate_doctype`; [custom_field.py L285–286](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L285-L286) `get_fields_label`; [data_import.py L25–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L25-L25) `<module>`; [__init__.py L231–232](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L231-L232) `get_permitted_fields`

---

<a id="f-model-011"></a>

### F-MODEL-011 · Removing fields from a document type definition

`automation` · trigger `called-by:delete_fields` · applies to all document types · confidence high

For each document type passed in (`args_dict`, a map of type to field names), the listed field definitions are deleted from the DocField records; Custom Field records are not touched by these statements. Stored data is removed only when the caller passes a true `delete` flag, which is off by default. A type with an empty field list is skipped.

**Steps**

1. Delete the DocField rows of the type whose fieldname is in the list.
2. Stop here for that type unless data deletion was requested.

**Porting notes**

- The callers found are data patches in Frappe, ERPNext and Lending.

**Evidence** [__init__.py L173–188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L173-L188) `delete_fields`

---

<a id="f-model-012"></a>

### F-MODEL-012 · Dropping stored data of deleted fields

`automation` · trigger `called-by:delete_fields` · applies to all document types · confidence high

When data deletion is requested, a single-record type has the entries for those fields removed from Singles. For any other type only the listed columns that really exist in its table are dropped, in one schema change statement; when none exists, processing moves to the next type at once. The schema change is irreversible: on mariadb the open transaction is committed just before it, and on postgres the work of the type is committed after it.

**Conditions**

- Data deletion was requested by the caller.

**Steps**

1. On mariadb commit before altering the table.
2. On postgres commit after processing the type.

**Edge cases**

- On mariadb, earlier uncommitted work of the same transaction is committed before the columns are dropped.
- No commit is made for a single-record type on mariadb.
- On postgres the commit is also skipped for a type that had no matching column.

**Evidence** [__init__.py L190–216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L190-L216) `delete_fields`

---

<a id="f-model-013"></a>

### F-MODEL-013 · Core and structural types expose every column

`permission` · trigger `called-by:get_permitted_fields` · applies to all document types · confidence high

For a core document type other than User, every valid column is returned without a field-level permission check. The same applies when the valid columns are all standard default fields.

**Porting notes**

- The source notes that the same logic is duplicated in the newer query builder and both must change together.

**Evidence** [__init__.py L227–236](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L227-L236) `get_permitted_fields`

---

<a id="f-model-014"></a>

### F-MODEL-014 · Fields a user may read in a list query

`permission` · trigger `called-by:get_permitted_fields` · applies to all document types · confidence high

The permission type defaults to select when the user holds only select permission and to read otherwise; a caller may pass another one. The permitted fieldnames come from the type metadata: none for a child type queried without a parent type; the select fields under select; every value field when the type defines no permissions; otherwise the value fields whose permission level the user holds, where a user without level 0 gets it for read when at least one document of the type (the parent type for a child table) is shared for read. Under select the result is the default fields plus the permitted ones. Under any other type it is the default fields, then the optional fields present in the table, then, only when something is permitted, the child table fields (for a child type) and the permitted fieldnames.

**Steps**

1. Ask the metadata for permitted fieldnames, leaving out virtual fields when `ignore_virtual` is set.
2. Under select, return the default fields and the permitted names.
3. Otherwise start from the default fields and present optional fields.
4. If nothing is permitted, return that list; else add child table fields for a child type and then the permitted names.

**Edge cases**

- A user with no permitted data fields still gets the default fields.
- A child type queried without a parent type yields no permitted data fields.

**Evidence** [__init__.py L238–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L238-L265) `get_permitted_fields`; [meta.py L702–730](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L702-L730) `Meta.get_permitted_fieldnames`

**Tests cited** `TestDBQuery.test_permlevel_fields`

---

<a id="f-model-015"></a>

### F-MODEL-015 · Test for a standard default field

`data-model` · trigger `called-by: list view code that checks a requested fieldname` · applies to all document types · confidence high

A fieldname counts as a default field when it is in the standard default field list (`default_fields`). No other condition is applied. The list view code accepts a field that the type does not define only when this test passes, and otherwise refuses the request.

**Refused when**

- A requested list view field is neither defined on the type nor a default field.

**Evidence** [__init__.py L268–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L268-L269) `is_default_field`; [listview.py L66–68](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/listview.py#L66-L68) `get_group_by_count`

---

<a id="f-model-016"></a>

### F-MODEL-016 · New document template and as-dictionary option

`defaulting` · trigger `called-by: new_doc and code that asks for the defaults of a type, for example HRMS payroll` · applies to all document types · confidence high

Each new document starts as a deep copy of a per-type template that is built once and cached in the request-local `new_doc_templates`; switching the session user empties that cache. Dynamic defaults are then applied to the copy, using the parent document and parent field when given. The caller receives the plain dictionary when `as_dict` is set, otherwise a document object built from it.

**Edge cases**

- Values passed as keyword arguments to new_doc overwrite the defaults.

**Evidence** [create_new.py L18–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L18-L31) `get_new_doc`; [document.py L4103–4107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4103-L4107) `new_doc`; [__init__.py L393–393](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L393-L393) `set_user`

**Tests cited** `TestDocument.test_new_doc_with_fields`

---

<a id="f-model-017"></a>

### F-MODEL-017 · Initial state of a new document

`state` · trigger `called-by:get_new_doc` · applies to all document types · confidence high

A new document is marked local, owned by the session user and in docstatus 0, which is draft. User and static defaults are set, numeric types are normalised and only valid fields are kept. Documents that are not of a single type are also marked unsaved.

**Evidence** [create_new.py L34–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L34-L47) `make_new_doc`

---

<a id="f-model-018"></a>

### F-MODEL-018 · Order of user and static defaults

`defaulting` · trigger `called-by:make_new_doc` · applies to all document types · confidence high

For every field of a stored data type, a user default is tried first. It is applied to a Link field only when the linked record exists. When there is no user default, the static default of the field is used, except for the title field of the document type.

**Steps**

1. Collect the user permission records for the link target of the field and the records allowed for this document type.
2. Apply the user default if one is returned; a Link value that does not exist is silently left blank.
3. Otherwise apply the static default when the field is not the title field.

**Edge cases**

- A rejected Link user default does not fall back to the static default.

**Evidence** [create_new.py L54–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L54-L77) `set_user_and_static_default_values`

**Tests cited** `TestDefaults.test_user_permission_defaults`

---

<a id="f-model-019"></a>

### F-MODEL-019 · Loading of user permissions and defaults for a new document

`defaulting` · trigger `called-by:make_new_doc` · applies to all document types · confidence high

The user permissions of the session user are read once before the fields are processed, together with the stored defaults, which are the global defaults overlaid with the user defaults. For each field, the allowed records are filtered for the document type that owns the field, and a default record is derived from the same pass.

**Steps**

1. Keep permission records that have no `applicable_for` or whose `applicable_for` is the document type that owns the field.
2. Among those, take as default record one flagged `is_default` (the last such one wins), or the record when the user has exactly one permission record for the link target.

**Evidence** [create_new.py L51–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L51-L61) `set_user_and_static_default_values`; [permissions.py L814–824](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L824) `filter_allowed_docs_for_doctype`; [defaults.py L109–120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L109-L120) `get_defaults`

---

<a id="f-model-020"></a>

### F-MODEL-020 · User permission and user default values for links

`defaulting` · trigger `called-by:set_user_and_static_default_values` · applies to all document types · confidence high

Only Link fields that do not point to User receive a user default. The default record from user permissions wins unless the field ignores user permissions. Otherwise the stored default under the fieldname is used if user permissions allow it.

**Conditions**

- Field is a Link and its target is not User.

**Edge cases**

- Fields that are not Link fields, and Link fields pointing to User, never take a stored user default here.
- An empty stored default is ignored.

**Evidence** [create_new.py L80–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L80-L96) `get_user_default_value`

**Tests cited** `TestDefaults.test_user_permission_on_defaults`

---

<a id="f-model-021"></a>

### F-MODEL-021 · Static field defaults

`defaulting` · trigger `called-by:set_user_and_static_default_values` · applies to all document types · confidence high

For a field that has a `default`, the value __user becomes the session user and Today becomes the current date, without any permission check. A default starting with a colon gets no static value. Any other literal is used unless the field is a Link to a type other than User and the user permission check rejects it. A literal Link default is not checked for the existence of the linked record.

**Edge cases**

- A field with a colon default gets no value here and no Select fallback either.

**Evidence** [create_new.py L99–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L99-L115) `get_static_default_value`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-022"></a>

### F-MODEL-022 · First option as default of a Select field

`defaulting` · trigger `called-by:set_user_and_static_default_values` · applies to all document types · confidence high

A Select field with no default takes the first line of its options. This does not happen when the options are empty or are one of the two placeholder values [Select] and Loading....

**Conditions**

- The field has no default value.

**Edge cases**

- A blank first option line gives an empty string default.

**Evidence** [create_new.py L101–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L101-L118) `get_static_default_value`

---

<a id="f-model-023"></a>

### F-MODEL-023 · User permission check on a candidate default

`permission` · trigger `called-by:get_static_default_value` · applies to all document types · confidence high

A candidate value is rejected only when the field is a Link that honours user permissions, the user has permission records for its target, the list of allowed records is not empty, and the value is not in that list. The candidate is the stored user default when given, else the field default.

**Edge cases**

- When permission records exist but none applies to this document type, every value is accepted.

**Evidence** [create_new.py L121–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L121-L132) `validate_value_via_user_permissions`; [create_new.py L160–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L160-L165) `user_permissions_exist`

---

<a id="f-model-024"></a>

### F-MODEL-024 · Dynamic defaults applied on each new document

`defaulting` · trigger `called-by:get_new_doc` · applies to all document types · confidence high

Defaults that depend on the moment or on another record are computed on every new document, for every field with a `default`, and are not cached in the template. A default starting with a colon is looked up from another record; the result is written only when it is not empty (not None) and the field has no value yet. A default equal to now in any letter case sets a Datetime field to the current date and time and a Time field to the current time, replacing any value already there.

**Edge cases**

- A now default overwrites any value already in the template.

**Evidence** [create_new.py L135–150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L135-L150) `set_dynamic_default_values`

**Tests cited** `TestDocument.test_new_doc_with_fields`

---

<a id="f-model-025"></a>

### F-MODEL-025 · Parent linkage of a new child row

`defaulting` · trigger `called-by:get_new_doc` · applies to all child document types · confidence high

When a parent document is given, the new row records its name and document type. When a parent field is given, the row records that field name.

**Evidence** [create_new.py L152–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L152-L157) `set_dynamic_default_values`

---

<a id="f-model-026"></a>

### F-MODEL-026 · Default fetched from a linked record

`defaulting` · trigger `called-by:set_dynamic_default_values` · applies to all document types · confidence high

The text after the colon names a document type. The record name is read from the parent document field named after that type, or, when there is no parent document, from the stored default of that name. The value of the field with the same fieldname on that record becomes the default, unless the field is a Link that honours user permissions, the user has permission records for its target and the value is not among the records allowed for this document type.

**Steps**

1. Turn the type name into a lower case field name with spaces replaced by underscores.
2. Read the record name from the parent document, or from the stored default when there is no parent.
3. Read the value of the current fieldname from that record.
4. Return nothing when the user permission test rejects it.

**Edge cases**

- When permission records exist for the target but none applies to this document type, the allowed list is empty and the value is rejected, unlike the check of rule [F-MODEL-023](/kb/rules/f-model-1/#f-model-023).
- With a parent document that lacks the named field, the stored default is not used as a fallback.

**Open questions**

- What the database lookup returns when no record name is found is not established by these lines.

**Evidence** [create_new.py L170–182](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L170-L182) `get_default_based_on_another_field`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="f-model-027"></a>

### F-MODEL-027 · The legacy query builder is deprecated

`integration` · trigger `called-by:DatabaseQuery` · applies to all document types queried through the legacy query builder · confidence high

Creating this query builder raises a deprecation warning dated 2026-11-20 that announces removal in v17 and points to get_list, get_all or the newer query builder. It starts with the given user or the session user, no tables, no shared records and an empty permission cache.

**Porting notes**

- Do not port this class as the list API; port its permission and filter semantics only where the newer builder agrees.
- Found users are a sales payment summary report and tests.

**Open questions**

- Whether each behaviour here is identical in the newer query builder is not established by this chunk.

**Evidence** [db_query.py L76–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L76-L98) `DatabaseQuery.__init__`

---

<a id="f-model-028"></a>

### F-MODEL-028 · Metadata cached per query object

`data-model` · trigger `called-by:DatabaseQuery.doctype_meta` · applies to all document types queried through the legacy query builder · confidence high

Metadata of each document type involved in a query is read once and kept on the query object. The metadata of the queried type and the list of all tables including link table aliases are derived from that state.

**Evidence** [db_query.py L104–107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L104-L107) `DatabaseQuery.get_meta`; [db_query.py L101–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L101-L102) `DatabaseQuery.doctype_meta`; [db_query.py L110–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L110-L111) `DatabaseQuery.query_tables`

---

<a id="f-model-029"></a>

### F-MODEL-029 · Permission check and argument normalisation of a list query

`permission` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

Unless permissions are ignored, the user must hold select or read permission on the queried type before anything else. Filters and fields passed in the wrong order are swapped. Without fields, the query selects the plucked column or the document name.

**Steps**

1. Swap when fields is a dictionary or a list of lists, or when filters is a list of more than one item starting with a string.
2. Take start over limit_start, then page_length and finally limit over limit_page_length.

**Edge cases**

- When both limit and page_length are given, limit wins.

**Evidence** [db_query.py L147–171](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L147-L171) `DatabaseQuery.execute`

**Tests cited** `TestDBQuery.test_basic`

---

<a id="f-model-030"></a>

### F-MODEL-030 · Filter parsing and query options

`validation` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

A request for list rows (`as_list`) is refused when the fields value is neither a sequence nor a string and has more than one entry. String filters and or-filters are decoded from JSON and normalised against the queried type. The start offset is coerced to an integer, and an empty or zero page length means no page length. The reference type used for contextual user permissions defaults to the queried type, and passed `user_settings` are decoded from JSON.

**Refused when**

- Fields must be a list or tuple when list rows are requested.

**Evidence** [db_query.py L173–212](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L173-L212) `DatabaseQuery.execute`

---

<a id="f-model-031"></a>

### F-MODEL-031 · Virtual document types delegate listing to their controller

`integration` · trigger `called-by:DatabaseQuery.execute` · applies to virtual document types · confidence high

For a virtual document type no database query is built. The controller get_list receives the parsed arguments. A controller without get_list yields an empty result.

**Edge cases**

- Comment counts, masking and saved settings are left to the controller.

**Evidence** [db_query.py L214–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L214-L230) `DatabaseQuery.execute`

**Tests cited** `TestDBQuery.test_virtual_doctype`

---

<a id="f-model-032"></a>

### F-MODEL-032 · Post-processing of list results

`report` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

A type without table columns returns an empty result. Comment counts are added only when requested and rows are not returned as lists. The list view settings are saved when asked, a plucked column is returned as a flat list, and otherwise non-empty results are masked.

**Edge cases**

- A plucked result returns before the masking step, so this legacy class does not mask it; the newer query builder masks plucked results (rule [F-MODEL-062](/kb/rules/f-model-1/#f-model-062)).

**Evidence** [db_query.py L232–254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L232-L254) `DatabaseQuery.execute`

**Tests cited** `TestDBQuery.test_pluck_any_field`, `TestDBQuery.test_pluck_name`

---

<a id="f-model-033"></a>

### F-MODEL-033 · Masking of restricted field values in results

`permission` · trigger `called-by:DatabaseQuery.execute` · applies to document types with masked fields · confidence high

Fields flagged for masking whose permission level the user does not hold for mask are masked in the returned rows; Administrator sees everything unmasked. The list of masked fields is cached per type, parent type and user. Dictionary rows are matched by fieldname. List rows are matched by position: a selected expression containing a lower or upper case as is indexed by its alias, and any other by the last part of its name with backticks removed.

**Conditions**

- The session user is not Administrator.
- The field is flagged for mask and its permission level is not granted for mask.

**Edge cases**

- A dictionary row key renamed by an alias is not matched by fieldname.
- For list rows, an expression written with an upper case AS passes the lower case test but cannot be split on the lower case separator, so the query fails with an index error.
- An alias quoted with backticks keeps them in the position map, so the column is not matched by fieldname and is returned unmasked.

**Porting notes**

- The cached list of masked fields is not refreshed by these lines when permissions change.

**Evidence** [db_query.py L256–279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L256-L279) `DatabaseQuery.mask_fields`; [db_query.py L281–286](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L281-L286) `DatabaseQuery.get_masked_fields`; [meta.py L198–211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L198-L211) `Meta.get_masked_fields`; [meta.py L195–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L195-L214) `Meta.get_masked_fields`

---

<a id="f-model-034"></a>

### F-MODEL-034 · Assembly and execution of the SQL statement

`report` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

When field permissions remove every requested field the result is empty and no query runs. Conditions are prefixed with where, and distinct is applied to the field list. On postgres a distinct query drops its ordering, and an ordered grouped query is adjusted before running. Rows are returned as dictionaries unless list rows are requested.

**Edge cases**

- Distinct queries on postgres return rows in no defined order.
- The run option is passed to the database layer, so a caller can turn execution off.

**Evidence** [db_query.py L288–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L288-L324) `DatabaseQuery.build_and_run`

---

<a id="f-model-035"></a>

### F-MODEL-035 · Extra columns and table joins of a list query

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

Comment data is selected only to count comments, when the table has it and the query is not grouped. A distinct query that does not select the document name gets no comment counts at all. When child names are requested, the name of every joined table other than the main one is added under an alias made of the type name and `:name`. Child tables are joined on `parenttype` equal to the queried type and `parent` equal to the document name, and link tables on the link field value, using the join type of the query.

**Steps**

1. Parse and sanitise the fields, find tables, drop missing optional columns, build conditions and apply field permissions.
2. When child names are requested, add the name of each joined table under an alias.

**Evidence** [db_query.py L327–359](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L327-L359) `DatabaseQuery.prepare_args`

**Tests cited** `TestDBQuery.test_comment_count_keeps_distinct`, `TestDBQuery.test_child_table_join`

---

<a id="f-model-036"></a>

### F-MODEL-036 · Combination of conditions, quoting and clause checks

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

All filter and permission conditions are joined with and, with the caller or-filters forming one bracketed or-group among them. A removed field position is written as NULL. A field starting with a quote or star, or containing a bracket or the word distinct, is left as written; a plain field with an as alias has its column wrapped in backticks; any other field is wrapped in backticks. The order by and group by texts are validated before they are appended.

**Edge cases**

- A field with an as alias must consist of exactly three space-separated parts.

**Evidence** [db_query.py L361–405](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L361-L405) `DatabaseQuery.prepare_args`

---

<a id="f-model-037"></a>

### F-MODEL-037 · Postgres ordering column in grouped queries

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

On postgres, when a query has both an ordering and a grouping, the order by keywords and the ascending or descending words are stripped from the ordering text. If the remaining text does not occur in the selected field list, the maximum of the column (the part after the table prefix) is added to the selection under the full ordering name as alias, and the ordering then refers to that alias.

**Edge cases**

- An ordering on several columns is treated as one text and is not split.

**Evidence** [db_query.py L407–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L407-L418) `DatabaseQuery.prepare_select_args`; [db_query.py L305–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L305-L308) `DatabaseQuery.build_and_run`; [db_query.py L62–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L62-L62) `<module>`

---

<a id="f-model-038"></a>

### F-MODEL-038 · Parsing of requested fields

`report` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A field string is a star, a JSON list or a comma separated list, and empty entries are removed. A dotted name whose first part is a field of the queried type is redirected to the linked or child table. A Link field creates a joined link table and any other such field is treated as a child table.

**Edge cases**

- A dotted name whose first part is not a field, such as a table qualified name, is left unchanged.
- An alias written with a lower case as is preserved.

**Evidence** [db_query.py L420–454](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L420-L454) `DatabaseQuery.parse_args`

**Tests cited** `TestDBQuery.test_link_field_syntax`, `TestDBQuery.test_child_table_field_syntax`

---

<a id="f-model-039"></a>

### F-MODEL-039 · Rejection of subqueries, blocked functions and keywords

`validation` · trigger `called-by:DatabaseQuery.sanitize_fields` · applies to all document types queried through the legacy query builder · confidence high

A field containing a comma, bracket, semicolon or at sign is parsed, and refused if the parsed statement holds a subquery, a blocked function or a blocked keyword. Blocked keywords are select, create, insert, delete, drop, update, case and show. Blocked functions are concat, concat_ws, if, coalesce, connection_id, current_user, database, last_insert_id, session_user, system_user, user, version, global and sleep.

**Steps**

1. Search every bracketed group, at any depth, for a data manipulation token.
2. Check function names, keyword tokens and names not wrapped in backticks, recursing into groups.

**Refused when**

- Use of a subquery or function is restricted.

**Porting notes**

- The check runs only for fields matching the pattern for commas, brackets, semicolons or at signs.
- Only the first parsed statement is inspected (`parsed[0]`), so text in a later statement is screened only by the other patterns.

**Evidence** [db_query.py L466–482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L466-L482) `DatabaseQuery.sanitize_fields`; [db_query.py L484–505](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L484-L505) `DatabaseQuery.sanitize_fields._find_subqueries`; [db_query.py L507–528](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L507-L528) `DatabaseQuery.sanitize_fields._check_sql_token`; [db_query.py L530–531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L530-L531) `DatabaseQuery.sanitize_fields._raise_exception`; [db_query.py L53–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L53-L55) `_parse_sql`

**Tests cited** `TestDBQuery.test_query_fields_sanitizer`

---

<a id="f-model-040"></a>

### F-MODEL-040 · Refusals based on field text patterns

`validation` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

Every requested field is screened, also when permissions are ignored. A field that reaches the parse check and contains an at sign is refused. A field is refused when it begins with a word followed by a quote, or with a word followed by a comma. It is refused when it begins with select, delete, update, drop or create followed by white space, or when its leading word is followed by a from, group by, order by, where or join clause surrounded by spaces. In strict mode (`strict`, on by default) a field containing a block comment opener, or a union clause in any letter case, is also refused.

**Conditions**

- The comment opener and union checks apply only when `strict` is on.

**Refused when**

- A field with an at sign, a quote or comma after its first word, a leading data statement word or a leading clause is refused with a data error saying sub-queries and functions are restricted.
- In strict mode, a field contains a block comment opener; the SQL query is called illegal.
- In strict mode, a field contains a union; the SQL query is called illegal.

**Edge cases**

- The statement-word and clause patterns are matched case-sensitively against lower case text, so upper case SELECT or FROM are not caught by these two patterns.

**Evidence** [db_query.py L533–538](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L533-L538) `DatabaseQuery.sanitize_fields._is_query`; [db_query.py L540–564](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L540-L564) `DatabaseQuery.sanitize_fields`; [db_query.py L63–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L63-L69) `<module>`; [db_query.py L466–467](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L466-L467) `DatabaseQuery.sanitize_fields`; [db_query.py L141–141](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L141-L141) `DatabaseQuery.execute`

---

<a id="f-model-041"></a>

### F-MODEL-041 · Tables implied by qualified field names

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A qualified field adds its table to the query, and each added table requires select or read permission on that document type. Fields using certain SQL functions are not inspected. Link table aliases are resolved and leading group_concat or distinct text is stripped.

**Edge cases**

- The uninspected functions are dayofyear, extract, locate, strpos, count, sum and avg.

**Evidence** [db_query.py L568–602](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L568-L602) `DatabaseQuery.extract_tables`; [db_query.py L604–607](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L604-L607) `DatabaseQuery.append_table`

**Tests cited** `TestDBQuery.test_extract_tables`

---

<a id="f-model-042"></a>

### F-MODEL-042 · Joined link tables with numbered aliases

`permission` · trigger `called-by:DatabaseQuery.parse_args` · applies to all document types queried through the legacy query builder · confidence high

Each distinct pair of link target and link field is joined once. Joining requires permission on the target type, and the alias is the target table name with a running number per type so the same type can be joined twice.

**Evidence** [db_query.py L609–624](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L609-L624) `DatabaseQuery.append_link_table`

**Tests cited** `TestDBQuery.test_ambiguous_linked_tables`

---

<a id="f-model-043"></a>

### F-MODEL-043 · Read permission required for every queried type

`permission` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

Reading each table of a query needs select permission when the session user holds only select permission on it, and read permission otherwise. The check is made for the query user against the parent type given by the caller, or else the queried type, and a failure raises an error. The result is cached per type, and nothing is checked when permissions are ignored.

**Refused when**

- The user lacks permission on the document type.

**Edge cases**

- Each check that runs resets the join type to left join, overriding a join supplied by the caller.
- The choice between select and read looks at the session user even when the query runs for another user.

**Evidence** [db_query.py L626–635](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L626-L635) `DatabaseQuery.check_read_permission`; [db_query.py L637–646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L637-L646) `DatabaseQuery._set_permission_map`; [__init__.py L617–620](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L617-L620) `only_has_select_perm`

---

<a id="f-model-044"></a>

### F-MODEL-044 · Qualification of bare field names in joins

`report` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

When more than one table is involved, a field without a table prefix is assigned to the main table, except expressions starting with count, avg, sum, extract or dayofyear. On postgres every field is then rewritten so that the document name column is cast to text; on other databases it is left unchanged.

**Evidence** [db_query.py L648–659](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L648-L659) `DatabaseQuery.set_field_tables`; [db_query.py L661–664](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L661-L664) `DatabaseQuery.cast_name_fields`; [db_query.py L1365–1380](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1365-L1380) `cast_name`

---

<a id="f-model-045"></a>

### F-MODEL-045 · Missing table and missing optional columns

`validation` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

When the table of the queried type does not exist the database error is raised, unless schema errors are ignored (`ignore_ddl`), in which case the query returns an empty result. The optional columns `_user_tags`, `_assign`, `_liked_by` and `_seen` that the table does not have are silently dropped from the requested fields and from the filters.

**Refused when**

- The table of the document type is missing.

**Edge cases**

- A dropped filter widens the result instead of failing.

**Evidence** [db_query.py L666–673](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L666-L673) `DatabaseQuery.get_table_columns`; [db_query.py L675–681](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L675-L681) `DatabaseQuery.set_optional_columns`; [__init__.py L100–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L100-L101) `<module>`; [db_query.py L233–237](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L233-L237) `DatabaseQuery.execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-046"></a>

### F-MODEL-046 · Sources of query conditions

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

Conditions come from the filters, from the or-filters kept as a separate group, and, unless permissions are ignored, from the permission match conditions of the user, added in brackets when not empty. A caller of the filter builder may pass `ignore_permissions`, which overwrites the query flag used by later steps.

**Evidence** [db_query.py L683–693](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L683-L693) `DatabaseQuery.build_conditions`; [db_query.py L695–701](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L695-L701) `DatabaseQuery.build_filter_conditions`

---

<a id="f-model-047"></a>

### F-MODEL-047 · Removal of a disallowed field from the selection

`permission` · trigger `called-by:DatabaseQuery.apply_fieldlevel_read_permissions` · applies to all document types queried through the legacy query builder · confidence high

A refused field is removed from the selection. When rows are returned as lists it is replaced by an empty value so that positions stay the same.

**Edge cases**

- An empty position is selected as NULL in the statement.

**Evidence** [db_query.py L703–707](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L703-L707) `DatabaseQuery.remove_field`

---

<a id="f-model-048"></a>

### F-MODEL-048 · Field level read permission on the selection

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

Unless permissions are ignored, the selection is limited to fields the user may read on the queried type, using the permission type found by the read check and leaving out virtual fields. The fields are walked from last to first and the first column name found in each decides the treatment. A star outside a function is replaced by the permitted fields; empty, numeric and quoted pseudo columns pass without a check.

**Steps**

1. Walk the fields from last to first and take the first column name found in each.
2. Skip a field in which no column name is found.

**Edge cases**

- A star expands from an unordered set, so the column order is not defined.
- Only the selected fields are restricted here; filters and ordering on fields the user cannot read are not removed by this step.

**Evidence** [db_query.py L724–763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L724-L763) `DatabaseQuery.apply_fieldlevel_read_permissions`; [reportview.py L284–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L284-L294) `extract_fieldnames`

**Tests cited** `TestDBQuery.test_permlevel_fields`

---

<a id="f-model-049"></a>

### F-MODEL-049 · Field permission on joined and computed columns

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A column qualified with another document type is refused with a permission error when its table is not among the query tables, and removed when the user may not read it on that type, which is evaluated as a child of the queried type. Optional system columns are always allowed. On the queried type an unpermitted plain column is removed; an expression containing a bracket is kept if it contains a star, and otherwise removed if any column it uses is not permitted.

**Refused when**

- A referenced table is not part of the query.

**Edge cases**

- For a column of another type only the first column of the expression is checked.

**Evidence** [db_query.py L765–807](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L765-L807) `DatabaseQuery.apply_fieldlevel_read_permissions`

---

<a id="f-model-050"></a>

### F-MODEL-050 · Application filter operators and table joins

`report` · trigger `called-by:DatabaseQuery.build_filter_conditions` · applies to all document types queried through the legacy query builder · confidence high

Installed apps may add filter operators through hooks. For such an operator the app field getter returns a replacement field description that overrides the parsed filter, and when the description asks for a query value the option matching the given value supplies it. The filtered document type is joined to the query, after a permission check, when it is not already there. A fieldname that already contains an ifnull call is used as the column expression unchanged.

**Edge cases**

- A fieldname that already contains an ifnull call is used as the column expression unchanged.

**Porting notes**

- The parsing and the accepted operator list are covered by rule [F-MODEL-063](/kb/rules/f-model-1/#f-model-063).

**Evidence** [db_query.py L817–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L817-L833) `DatabaseQuery.prepare_filter_condition`; [data.py L2400–2425](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2400-L2425) `get_filter`; [db_query.py L1453–1461](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1453-L1461) `get_additional_filter_field`

---

<a id="f-model-051"></a>

### F-MODEL-051 · Membership filters on assignment and like fields

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

The assigned users and liked-by columns hold a list of users as text. Equality and inequality on them are turned into like and not like with the value wrapped in percent signs. The columns name, modified and creation are treated as never empty.

**Edge cases**

- A user id that is contained in another id also matches.

**Evidence** [db_query.py L835–843](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L835-L843) `DatabaseQuery.prepare_filter_condition`

---

<a id="f-model-052"></a>

### F-MODEL-052 · Tree relation filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to tree document types · confidence high

Ancestor and descendant operators are resolved through the left and right positions of the tree, on the link target of the field or on the queried type itself. The matching names replace the value and the operator becomes in or not in. The inclusive descendant form also matches the node itself. The tree query ignores user permissions.

**Steps**

1. Read the positions of the named node, using zero for both when it is not found.
2. Descendants are names positioned inside the node, ascending; ancestors are names enclosing it, descending.
3. An empty result is compared with a list holding one empty string.

**Edge cases**

- An empty filter value leaves both positions blank.

**Evidence** [db_query.py L848–892](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L848-L892) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_of_not_of_descendant_ancestors`

---

<a id="f-model-053"></a>

### F-MODEL-053 · List membership filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

A text value for in or not in is read as a JSON list or single JSON value, and otherwise split on commas. Each item is trimmed and escaped, and an empty list matches only an empty string. Empty-column handling is skipped for an in filter whose values contain no blank.

**Edge cases**

- When the value arrives as text, the blank test looks at single characters, so a blank item between commas gets no missing-value handling.
- A column that cannot be null never gets missing-value handling.

**Evidence** [db_query.py L894–916](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L894-L916) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_in_not_in_filters`, `TestDBQuery.test_in_filter_json_encoded_values`

---

<a id="f-model-054"></a>

### F-MODEL-054 · Empty value handling and relative periods

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

Fields of type Check, Float, Int, Currency or Percent and non-nullable fields need no missing-value handling, nor do greater-than filters on Date and Datetime fields or on `creation` and `modified`. The previous, next and timespan operators become a between filter over a computed range: previous and next combine last or next with a span, where 1 week, 1 month, 3 months, 6 months and 1 year mean week, month, quarter, 6 months and year, and timespan uses its value as written. Ordering comparisons on `creation` or `modified` use the value as text without missing-value handling. The first of these exemptions does not govern `in` and `not in` ([F-MODEL-053](/kb/rules/f-model-1/#f-model-053)), and `is` with `not set` turns missing-value handling back on unless the field is non-nullable ([F-MODEL-055](/kb/rules/f-model-1/#f-model-055)).

**Evidence** [db_query.py L921–943](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L921-L943) `DatabaseQuery.prepare_filter_condition`; [db_query.py L1464–1482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1464-L1482) `get_date_range`; [db_query.py L894–900](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L894-L900) `DatabaseQuery.prepare_filter_condition`; [db_query.py L964–972](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L964-L972) `DatabaseQuery.prepare_filter_condition`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="f-model-055"></a>

### F-MODEL-055 · Between and set or not set filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

A between filter on `creation`, `modified` or a Date or Datetime field becomes a lower and an upper bound joined by and, with no missing-value handling. A bound that is not supplied is today. For Datetime columns (and `creation` and `modified`) a date without a time starts the lower bound at the beginning of the day and ends the upper bound at the last microsecond of the day (23, 59, 59 and 999999 microseconds); Date columns use dates. The is operator with the value set means not equal to the empty string, and with not set means equal to it, also matching missing values unless the field is non-nullable.

**Edge cases**

- On any other field type the two-value list is not turned into bounds but coerced as one value, which does not form a valid between condition.
- The values set and not set are compared case-sensitively.

**Evidence** [db_query.py L945–972](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L945-L972) `DatabaseQuery.prepare_filter_condition`; [db_query.py L1428–1448](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1428-L1448) `get_between_date_filter`; [data.py L2266–2277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2266-L2277) `convert_type_for_between_filters`

**Tests cited** `TestDBQuery.test_between_filters`, `TestDBQuery.test_is_set_is_not_set`

---

<a id="f-model-056"></a>

### F-MODEL-056 · Value formatting by field type

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

Date, Datetime and Time values are formatted for the database, and a missing column value is replaced by 0001-01-01, the minimum date-time or 00:00:00 respectively. Like patterns have backslashes and percent signs doubled. For other fields, every `like` and `not like` filter, whatever the column type including numeric ones, compares as text with an empty-text replacement, as does a text value given for a column that is not Float, Int, Currency, Percent or Check. Of the remaining cases, `name`, text-typed columns and the columns `owner`, `modified_by`, `parent`, `parentfield` and `parenttype` compare as text, and everything else is converted to a number with a replacement of 0.

**Edge cases**

- A numeric field given a non-numeric string value compares against zero.
- A value for name is used as given, with empty text when missing.

**Evidence** [db_query.py L974–1015](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L974-L1015) `DatabaseQuery.prepare_filter_condition`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="f-model-057"></a>

### F-MODEL-057 · Column references and value escaping

`validation` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

A value that refers to another column is written as a quoted column of the same table and gets no empty value handling. All other text values are escaped before they enter the statement, except the date bounds already built for between.

**Evidence** [db_query.py L1017–1024](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1017-L1024) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_field_comparison`, `TestDBQuery.test_filter_sanitizer`

---

<a id="f-model-058"></a>

### F-MODEL-058 · Comparison with missing values

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

The column is compared directly when empty handling is off or unnecessary, when a non-empty value is matched with equals or like, or when the column is already wrapped. Otherwise a missing value is replaced by the type fallback, with equality to the fallback written as null or equal. Like becomes ilike on postgres in the direct form.

**Edge cases**

- Inequality against the fallback excludes rows with a missing value.

**Evidence** [db_query.py L1026–1046](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1026-L1046) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_ifnull_none`, `TestDBQuery.test_ifnull_fallback_types`

---

<a id="f-model-059"></a>

### F-MODEL-059 · Access through sharing only

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

A non-child type on which the user has neither select nor read, and no applicable user permission, is limited to documents shared with the user. If nothing is shared the query is refused.

**Conditions**

- The type is not a child table, and permissions are not ignored.

**Refused when**

- The user has no permission to read the document type.

**Edge cases**

- The share condition is added to the query conditions and not to the returned condition string, so a direct caller of the match conditions does not receive it.
- A user permission counts here when it has no `applicable_for` or it equals the reference type.

**Evidence** [db_query.py L1059–1072](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1059-L1072) `DatabaseQuery.build_match_conditions`; [db_query.py L1406–1414](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1406-L1414) `has_any_user_permission_for_doctype`

**Tests cited** `TestDBQuery.test_build_match_conditions`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-060"></a>

### F-MODEL-060 · Owner restriction or user permission restriction

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

When neither select nor read is granted outside the owner-only rule of the role permissions (`if_owner`), rows are limited to those owned by the user and user permissions are not added. Otherwise user permissions are applied if the user has read or select. Documents shared with the user are fetched whenever such a restriction was added.

**Evidence** [db_query.py L1074–1094](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1074-L1094) `DatabaseQuery.build_match_conditions`; [db_query.py L1488–1502](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1488-L1502) `requires_owner_constraint`

**Tests cited** `TestDBQuery.test_build_match_conditions`

---

<a id="f-model-061"></a>

### F-MODEL-061 · Combination of permission conditions

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

Alternative match conditions are combined with or, then permission hook conditions are added with and. Documents shared with the user are allowed as a further alternative on top of the result. When a condition string is not requested only the match filters are returned.

**Edge cases**

- When there are no other conditions, shared names are not added as an alternative, so they do not narrow the result.

**Evidence** [db_query.py L1096–1113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1096-L1113) `DatabaseQuery.build_match_conditions`; [db_query.py L1115–1119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1115-L1119) `DatabaseQuery.get_share_condition`

---

<a id="f-model-062"></a>

### F-MODEL-062 · When query results are masked

`permission` · trigger `called-by: query builder execution and legacy list query` · applies to all document types · confidence high

The newer query builder returns results of core types unmasked. For other types it applies the masked fields of the type, evaluated with the parent type: plucked results are masked as a flat list, list rows are matched by the alias or name of each selected field, and dictionary rows by fieldname. The legacy list query applies no core-type exception and matches list rows by parsing the field text (rule [F-MODEL-033](/kb/rules/f-model-1/#f-model-033)).

**Evidence** [utils.py L94–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/query_builder/utils.py#L94-L142) `mask_fields`; [db_query.py L256–279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L256-L279) `DatabaseQuery.mask_fields`

---

<a id="f-model-063"></a>

### F-MODEL-063 · Accepted filter operators and fields of child tables

`validation` · trigger `called-by: DatabaseQuery.prepare_filter_condition and other filter parsing` · applies to all document types queried through the legacy query builder · confidence high

A filter is read as document type, fieldname, operator and value, and the fieldname is sanitised. The operator, compared without regard to letter case, must be one of =, !=, &gt;, &lt;, &gt;=, &lt;=, like, not like, in, not in, is, between, timespan, previous, next, a tree operator, or an operator added by an app; anything else is refused. When the fieldname is not a standard column and the named type has no such field, the first child table of that type that has it becomes the filtered type.

**Refused when**

- The operator is not in the accepted list; the user is told which operators are allowed.
- A missing-record error is raised when the fieldname is not a standard column and the filtered type does not exist.

**Edge cases**

- For a standard column, a type that does not exist leaves the field without a field type. For any other fieldname the type metadata is loaded unguarded first, so a type that does not exist raises a missing-record error.

**Evidence** [data.py L2403–2450](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2403-L2450) `get_filter`; [utils.py L21–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L21-L27) `<module>`; [db_query.py L819–820](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L819-L820) `DatabaseQuery.prepare_filter_condition`

---

<a id="f-model-064"></a>

### F-MODEL-064 · Document locks expire

`state` · trigger `called-by:Document.is_locked; called-by:Document.lock` · applies to all document types · confidence high

A document is locked when a lock file exists for its signature and the file is not older than 3 hours (`DOCUMENT_LOCK_EXPIRY`); an older file is treated as absent. A new lock attempt deletes such an expired file. Changing a locked document is refused only for documents that already have a `creation` value, and when the lock is older than 30 minutes (`DOCUMENT_LOCK_SOFT_EXPIRY`) the user is offered a button that forces the unlock. The refusal itself belongs to the rules on locking.

**Conditions**

- The force-unlock button is offered only for a lock older than 30 minutes on a document that already exists.

**Porting notes**

- Locks are files shared by the processes of one server.

**Evidence** [document.py L275–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L275-L276) `<module>`; [document.py L495–503](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L495-L503) `Document.is_locked`; [document.py L2249–2254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2249-L2254) `Document.lock`; [document.py L781–792](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L781-L792) `Document.check_if_locked`

---

<a id="f-model-065"></a>

### F-MODEL-065 · User permissions on link fields and the document itself

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

When a list query is filtered by a user's record restrictions, the fields examined are every `Link` field of the queried type (except those whose options is `[Select]`) plus the record `name`, treated as a link to the queried type itself. A field marked `ignore_user_permissions` is skipped, and so is a field for whose target type the user has no permission records. For each other field, the permitted records are those of permission records with no `applicable_for`, plus those applicable to the queried type; for the `name` column the test is instead against the reference type (`reference_doctype`, which defaults to the queried type). If that list is not empty, the field's value must be one of the listed records, and unless the system setting `apply_strict_user_permissions` is on, an empty or null value also passes. The restrictions of all fields are joined with and into one match condition, and the permitted names are also recorded per target type for callers that ask for filters instead of text.

**Conditions**

- The caller runs this only for a user with read or select permission who is not restricted to own records (see the callers of the match conditions).

**Steps**

1. Collect the link fields of the queried type and append the record name as a link to the queried type.
2. Skip fields that ignore user permissions and fields whose target type has no permission records for the user.
3. Keep each permitted record whose permission has no `applicable_for`, or whose `applicable_for` equals the reference type (for the name column) or the queried type (for other fields).
4. Add no restriction when no record is kept; otherwise require the column to be in the kept list.
5. Join all restrictions with and, record the names per target type, and ask for shared documents to be added.

**Settings**

- apply_strict_user_permissions

**Edge cases**

- If every permission record for a target is applicable to some other type, the field is not restricted at all.
- The per-type record of permitted names is keyed by target type, so when two fields link to the same type the later field's list replaces the earlier one.
- Adding any restriction also makes the query fetch documents shared with the user.

**Evidence** [db_query.py L1122–1178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1122-L1178) `DatabaseQuery.add_user_permissions`; [meta.py L183–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L183-L184) `Meta.get_link_fields`; [db_query.py L1083–1086](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1083-L1086) `DatabaseQuery.build_match_conditions`

**Tests cited** `TestDBQuery.test_nested_permission`

---

<a id="f-model-066"></a>

### F-MODEL-066 · Additional conditions from apps and server scripts

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

Extra row conditions come from two places. First, every function registered in the `permission_query_conditions` hook for the queried type, followed by those registered under `*`, is called with the user and the document type; an empty result is ignored, and a query-builder term is rendered to text inside parentheses. Second, if an enabled permission-query server script exists for the type, it is run with the user and the names of the other tables joined into the query, and the text it leaves in `conditions` is added. All collected pieces are joined with and; with none, the result is an empty string.

**Settings**

- permission_query_conditions hook

**Edge cases**

- A condition returned as plain text is not wrapped in parentheses before joining, so an or inside it combines wrongly with the other conditions unless the author adds parentheses.
- The list of other tables is empty when the query reads only the main table.
- Only one permission-query script per type is used; when several are enabled, the last one read wins.

**Porting notes**

- The script map is cached and server scripts run in the framework's restricted interpreter.

**Evidence** [db_query.py L1181–1208](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1181-L1208) `DatabaseQuery.get_permission_query_conditions`; [db_query.py L1210–1212](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1210-L1212) `DatabaseQuery._render_permission_criterion`; [server_script.py L223–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/server_script/server_script.py#L223-L230) `ServerScript.get_permission_query_conditions`; [server_script_utils.py L70–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/server_script/server_script_utils.py#L70-L82) `get_server_script_map`

**Tests cited** `TestDBQuery.test_permission_query_condition`, `TestDBQuery.test_permission_query_condition_supports_pypika`

---

<a id="f-model-067"></a>

### F-MODEL-067 · Default sort order of a list

`defaulting` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

When the caller's order is non-empty and differs from the built-in default marker `DefaultOrderBy`, it is used as written. Otherwise no order is applied to a query that asks for exactly one field starting with `count(`, `min(`, `max(`, `sum(` or `avg(` and has no grouping. For other queries the document type decides: a `sort_field` containing a comma is turned into one table-qualified term per item using the item's field and direction, and is applied even when the caller passed an empty order; a single sort field (or `creation` when none is set, with direction `sort_order` or `desc`, and always `desc` when there is no sort field) is applied only when the caller's order is the default marker, so an empty order then gives no ordering.

**Edge cases**

- An item of a comma separated sort configuration that lacks a direction makes the query fail.
- The single-aggregate test lower-cases the field but does not strip leading spaces.

**Evidence** [db_query.py L1215–1252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1215-L1252) `DatabaseQuery.set_order_by`

---

<a id="f-model-068"></a>

### F-MODEL-068 · Validation of order by and group by

`validation` · trigger `called-by:DatabaseQuery.prepare_args (once for the order clause, including a default one, and once for the group clause)` · applies to all document types queried through the legacy query builder · confidence high

The order-by text and the group-by text of a query are each checked; an empty value passes. The lower-cased text is refused if it contains any character other than letters, digits, hyphen, underscore, space, comma, quote marks, backtick, dot and parentheses (`ORDER_GROUP_PATTERN`). It is then refused if, after backtick-quoted table names are blanked out, it contains `union`, `intersect` or a `select` followed by `from`. Each comma separated item is then checked: an item that starts with a backtick-quoted table name and a dot must name a table that is part of the query, and no item may call `sleep`, `benchmark`, `extractvalue`, `database`, `user`, `current_user`, `version`, `substr`, `substring`, `updatexml`, `load_file`, `session_user` or `system_user`.

**Refused when**

- The clause contains a character outside the allowed set; the user is told the query is illegal.
- The clause contains a sub-query, union or intersect; the user is told sub-queries cannot be used.
- A table-qualified item names a table that is not in the query; the user is told to select at least one column of that table to sort or group by it.
- An item calls a blocked function; the user is told it cannot be used in order by or group by.

**Edge cases**

- A function is detected when its name, as a whole word, is followed by an opening parenthesis with only non-word characters in between.

**Evidence** [db_query.py L1256–1308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1256-L1308) `DatabaseQuery.validate_order_by_and_group_by`; [db_query.py L70–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L70-L70) `<module>`; [db_query.py L397–403](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L397-L403) `DatabaseQuery.prepare_args`

**Tests cited** `TestDBQuery.test_order_by_group_by_sanitizer`

---

<a id="f-model-069"></a>

### F-MODEL-069 · Paging clause

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

A paging clause with the limit `limit_page_length` and the offset `limit_start` is added only when the page length is set and not zero. Both values are converted to integers beforehand, and a missing or empty page length stays unset. Without a page length, the offset is ignored too and all matching rows are returned.

**Evidence** [db_query.py L1310–1314](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1310-L1314) `DatabaseQuery.add_limit`; [db_query.py L191–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L191-L192) `DatabaseQuery.execute`

---

<a id="f-model-070"></a>

### F-MODEL-070 · Comment count of listed documents

`report` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

Comment counts are produced only when the caller asks for them, the result is not a list of lists and a type is given; the stored `_comments` column is then selected only if the query has no grouping and the table has that column. A distinct query that does not select the document's own `name` turns counting off, because one row can stand for several documents. A query carries the own name when some requested field, ignoring any alias, is `*`, `name` or the table-qualified form of either. Each returned row has `_comments` removed; a row gets `_comment_count` when the query carries the own name or the row has a non-empty `name`, and the count is the number of times the text `"name"` occurs in the stored comment data, or zero when there is none.

**Evidence** [db_query.py L1316–1324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1316-L1324) `DatabaseQuery.add_comment_count`; [db_query.py L1326–1332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1326-L1332) `DatabaseQuery.selects_own_name`; [db_query.py L232–232](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L232-L232) `DatabaseQuery.execute`; [db_query.py L334–340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L334-L340) `DatabaseQuery.prepare_args`; [db_query.py L241–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L241-L242) `DatabaseQuery.execute`

**Tests cited** `TestDBQuery.test_comment_count_skips_self_link_name`, `TestDBQuery.test_comments_blob_not_readable`

---

<a id="f-model-071"></a>

### F-MODEL-071 · Saving list view settings after a query

`state` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

After the rows are read, a query whose caller asked to save list settings updates the current user's settings for the type. Nothing is done when no field saving was requested and no settings were passed. Otherwise the stored settings are read (from the cache, or from `__UserSettings`, or empty), overlaid with the passed `user_settings`, and, when field saving is requested, `fields` is set to a copy of the fields as the caller requested them before the query rewrote them. The result is merged into the cached settings for that type and session user.

**Edge cases**

- The write goes to the cache only; a separate synchronisation copies the cache to the database table.

**Evidence** [db_query.py L1334–1348](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1334-L1348) `DatabaseQuery.update_user_settings`; [user_settings.py L30–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L30-L43) `update_user_settings`; [db_query.py L201–201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L201-L201) `DatabaseQuery.execute`; [db_query.py L244–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L244-L246) `DatabaseQuery.execute`; [user_settings.py L14–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L14-L27) `get_user_settings`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-072"></a>

### F-MODEL-072 · Casting of the name column on postgres

`integration` · trigger `called-by:cast_name` · applies to all document types on postgres · confidence high

Record names may be numeric, so on PostgreSQL only, a column expression that contains no `cast(` and no `::` has its `name` references converted to `varchar`. If it contains a locate call with `name` as second argument, only that argument is cast. Otherwise, if `name` (without a table) is the first argument of `strpos`, `ifnull` or `coalesce`, that argument is cast. Otherwise every table-qualified `name` column is cast. On other databases, and for expressions that already cast, the text is returned unchanged.

**Edge cases**

- Only one of the three rewrites is applied to an expression.

**Evidence** [db_query.py L1365–1379](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1365-L1379) `cast_name`; [db_query.py L58–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L58-L61) `<module>`

**Tests cited** `TestDBQuery.test_cast_name`

---

<a id="f-model-073"></a>

### F-MODEL-073 · Sort text for link search

`defaulting` · trigger `called-by:get_order_by` · applies to all document types · confidence high

The order text of a document type is built from its `sort_field` and `sort_order`: a `sort_field` containing a comma is used item by item, each item giving its own field and direction; otherwise the sort field, or `creation` when none is set, is followed by `sort_order`, with `desc` when no sort field or no order is set. The link search orders results by the usage counter `idx` descending first, then this text, then the record name ascending, so that pages neither repeat nor skip rows.

**Edge cases**

- A comma separated sort configuration yields field and direction pairs without a table name; an item without a direction makes the call fail.

**Evidence** [db_query.py L1383–1403](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1383-L1403) `get_order_by`; [search.py L298–301](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L298-L301) `search_widget`

---

<a id="f-model-075"></a>

### F-MODEL-075 · Bounds of a between filter

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition (between filter on creation, modified, or a Date or Datetime field)` · applies to all document types · confidence high

The bounds of a between filter are taken from the first and second items of a list or tuple value; each missing bound is today's date, and a value that is not a list or tuple (including an empty one) leaves both bounds as today. The field type is that of the field definition, or `Datetime` when there is none. For `Datetime`, a text bound containing a space is read as a date and time and kept, and a date-only bound is extended to the start of the day for the lower bound and to 23, 59 and 59 (hour, minute, second) with 999999 microseconds for the upper bound. For other field types both bounds are formatted as plain dates.

**Edge cases**

- A bound that already carries a time is not changed.

**Porting notes**

- The result is a ready-made text fragment of two quoted values joined with AND, inserted without further escaping.

**Formula**

bounds = first value or today, second value or today

**Evidence** [db_query.py L1428–1450](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1428-L1450) `get_between_date_filter`; [data.py L2266–2277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2266-L2277) `convert_type_for_between_filters`; [db_query.py L945–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L945-L961) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_between_filters_date_bounds`, `TestDBQuery.test_between_filters`

---

<a id="f-model-076"></a>

### F-MODEL-076 · Translation of app defined filter operators

`integration` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types · confidence high

Apps register extra filter operators through the `filters_config` hook; the configurations of all hooks are merged, later ones overriding earlier ones. When a filter's lower-cased operator is one of these, the function named by `get_field` is called to describe the replacement filter. If that description has a truthy `query_value`, every entry of its `options` whose `value` equals the filter's value sets the description's value to that entry's `query_value`. The description is then merged over the original filter.

**Settings**

- filters_config hook

**Edge cases**

- When no option matches, the description sets no replacement value by this step, so any value not present in the description stays as the caller gave it.

**Porting notes**

- The newer query builder imports the same helper.

**Evidence** [db_query.py L1453–1461](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1453-L1461) `get_additional_filter_field`; [boot.py L519–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/boot.py#L519-L525) `get_additional_filters_from_hooks`; [db_query.py L828–829](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L828-L829) `DatabaseQuery.prepare_filter_condition`

---

<a id="f-model-077"></a>

### F-MODEL-077 · Relative period filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types · confidence high

The filter operators `previous`, `next` and `timespan` are turned into a between filter. For `previous` and `next`, the values `1 week`, `1 month`, `3 months`, `6 months` and `1 year` map to `week`, `month`, `quarter`, `6 months` and `year`, prefixed with `last` or `next`. For `timespan` the value is used as given. The named period is then converted to a start and end date (see the period table rule [F-MODEL-133](/kb/rules/f-model-2/#f-model-133)).

**Refused when**

- A previous or next filter with any other value fails with a lookup error.

**Edge cases**

- An unrecognised timespan yields no range, and the between filter then falls back to today for both bounds.

**Porting notes**

- The newer query builder imports the same helper.

**Evidence** [db_query.py L1464–1482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1464-L1482) `get_date_range`; [db_query.py L927–930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L927-L930) `DatabaseQuery.prepare_filter_condition`

---

<a id="f-model-078"></a>

### F-MODEL-078 · When rows are limited to their creator

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types · confidence high

The creator restriction applies when the type has creator-only rules for the user and neither select nor read is granted without that condition.

**Edge cases**

- The helper returns no value rather than false when it does not apply.
- When neither select nor read is granted at all but some creator-only right exists, the helper still returns true.

**Porting notes**

- File attachment permission code uses the same test.

**Evidence** [db_query.py L1486–1502](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1486-L1502) `requires_owner_constraint`; [permissions.py L325–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L325-L342) `get_role_permissions`

---

<a id="f-model-079"></a>

### F-MODEL-079 · Text helpers for table and field expressions

`naming` · trigger `called-by:DatabaseQuery.apply_fieldlevel_read_permissions` · applies to all document types · confidence high

Four small helpers classify field expressions. A requested field is a plain column name when it contains none of an opening parenthesis, backtick, dot, single quote, double quote or asterisk (`SPECIAL_FIELD_CHARS`). A table name that does not start with a backtick is wrapped in backticks. A substring counts as inside a function call when it occurs in the field and its first occurrence lies between the first opening and the first closing parenthesis; a field without parentheses gives false. Alias removal, applied when the text contains ` as ` in any letter case, splits on the lower-case ` as ` only and keeps the first part.

**Edge cases**

- An alias written with upper-case AS is not removed.

**Porting notes**

- No caller was found in the Python sources for the plain field and alias helpers.

**Evidence** [db_query.py L1505–1508](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1505-L1508) `wrap_grave_quotes`; [db_query.py L1518–1522](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1518-L1522) `in_function`; [db_query.py L1511–1515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1511-L1515) `is_plain_field`; [db_query.py L1525–1529](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1525-L1529) `strip_alias`; [db_query.py L71–71](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L71-L71) `<module>`

---

<a id="f-model-080"></a>

### F-MODEL-080 · Field types that may be translated

`validation` · trigger `validate` · applies to all document types · confidence high

Only fields of type `Data`, `Select`, `Text`, `Small Text` and `Text Editor` support translation. The validation of document type fields, custom fields and form customisation uses this list to reject or block the translatable option on other field types (the refusals themselves belong to those validations).

**Evidence** [docfield.py L9–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docfield.py#L9-L10) `supports_translation`; [custom_field.py L210–210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L210-L210) `CustomField.validate`; [customize_form.py L416–416](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/customize_form/customize_form.py#L416-L416) `CustomizeForm.allow_property_change`

---

<a id="f-model-082"></a>

### F-MODEL-082 · Controller class per site

`data-model` · trigger `called-by:get_controller` · applies to all document types · confidence high

The controller class of a document type is resolved once per site and cached.

**Evidence** [document.py L132–136](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L132-L136) `get_controller`

---

<a id="f-model-083"></a>

### F-MODEL-083 · Resolution of the controller class

`data-model` · trigger `called-by:get_controller` · applies to all document types · confidence high

For a type outside the `DocType` family (`DocType`, `DocField`, `DocPerm`, `DocType Action`, `DocType Link`, `DocType State`), its `module`, `custom` and `is_tree` values are read. A custom type uses the generic `Document` class, or `NestedSet` when it is a tree, and returns at once, so hook overrides, extensions and computed child tables do not apply to it. Any other type, including one with no definition row or of the `DocType` family (module `Core`), loads the class named after the type with spaces and hyphens removed from its module. The class, after any hook override, must exist and derive from `Document`; extensions and computed child-table properties are then added.

**Refused when**

- An override class is not a subclass of the original class; loading is refused with an invalid override message.
- No class of the expected name exists; an import error is raised.
- The class does not derive from `Document`; an import error is raised.

**Evidence** [document.py L142–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L142-L181) `import_controller`; [document.py L106–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L106-L106) `<module>`

**Tests cited** `TestDocument.test_get_extended_class_with_no_extensions`

---

<a id="f-model-084"></a>

### F-MODEL-084 · Replacing a controller through hooks

`integration` · trigger `called-by:import_controller` · applies to all document types · confidence high

Apps may override the controller of a type, and the last registered override wins. The override must be a subclass of the original class, otherwise loading is refused.

**Settings**

- override_doctype_class hook

**Refused when**

- The override class is not a subclass of the original class.

**Evidence** [document.py L151–168](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L151-L168) `import_controller`

**Tests cited** `TestHooks.test_override_doctype_class`

---

<a id="f-model-085"></a>

### F-MODEL-085 · Extending a controller with mixins

`integration` · trigger `called-by:import_controller` · applies to all document types · confidence high

Apps may add extension classes to a controller. They are combined with the controller class so that later registered extensions take priority over earlier ones and all take priority over the base class. A path that cannot be loaded raises an import error.

**Settings**

- extend_doctype_class hook

**Refused when**

- An extension class cannot be retrieved from its path.

**Evidence** [document.py L231–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L231-L249) `_get_extended_class`; [document.py L254–272](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L254-L272) `_create_extended_class`

**Tests cited** `TestDocument.test_get_extended_class_with_extensions`, `TestDocument.test_extension_overrides_todo_method`

---

<a id="f-model-086"></a>

### F-MODEL-086 · Copying extended documents between processes

`data-model` · trigger `called-by:_create_extended_class` · applies to extended document types · confidence high

Extended classes are created at run time, so their instances are serialised as the list of base classes plus the state, and the class is rebuilt when loaded.

**Evidence** [document.py L109–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L109-L115) `_reduce_extended_instance`; [document.py L118–121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L118-L121) `_reconstruct_extended_instance`

**Tests cited** `TestDocument.test_extended_class_is_pickleable`

---

<a id="f-model-087"></a>

### F-MODEL-087 · Virtual child tables computed on access

`data-model` · trigger `called-by:import_controller` · applies to document types with virtual table fields · confidence medium

When a controller class is loaded for a type outside the `DocType` family, each virtual table field of the type is replaced, once per class, by a computed property. Every attribute access runs it again: it takes the value of a property the controller already defined under that name, else evaluates the field's `options` text as a restricted expression with `doc` bound to the document, else uses an empty list. The value is then stored on the document through `set`, which turns rows into child documents.

**Conditions**

- The type is not one of the DocType family.
- The class is not already marked as processed.

**Edge cases**

- Reading the raw stored values before the attribute was first accessed does not show the computed rows, except for lazy documents, whose `get` triggers the access first.

**Evidence** [document.py L185–194](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L185-L194) `_update_computed_ct_props`; [document.py L198–217](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L198-L217) `_update_computed_ct_prop`; [document.py L201–215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L201-L215) `_update_computed_ct_prop.computed_ct_prop`; [document.py L2623–2629](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2623-L2629) `Document._evaluate_virtual_field_options`; [document.py L2473–2480](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2473-L2480) `Document.set`; [document.py L3995–3997](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3995-L3997) `LazyDocument.get`

---

<a id="f-model-088"></a>

### F-MODEL-088 · Ways of obtaining a document

`data-model` · trigger `called-by:get_doc` · applies to all document types · confidence high

A document can be requested by type and optional name, or built from a dictionary or keyword values that must contain the type. Any other first argument is refused. A name omitted for a type means its single document.

**Refused when**

- The first non-keyword argument is not a string or dictionary.
- The doctype key is missing from the dictionary.
- No controller is available for a type requested by name.
- No controller is available for the type in the dictionary.

**Edge cases**

- When a type is requested by name, the controller is always given two arguments, so for a single type the name passed on is empty and is resolved by the loading step.
- A document object passed as the first argument is refused like any other unsupported value.

**Evidence** [document.py L333–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L333-L364) `get_doc`; [document.py L368–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L368-L374) `get_doc_str`; [document.py L383–389](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L383-L389) `get_doc_from_dict`; [document.py L377–379](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L377-L379) `get_doc_from_mapping_proxy`

---

<a id="f-model-089"></a>

### F-MODEL-089 · Lazy loading and optional permission check

`permission` · trigger `called-by:get_lazy_doc` · applies to all document types · confidence high

A lazy document can be requested for any type except DocType, which is loaded in full with a warning. A requested permission is checked after loading, using read when the request is merely truthy. No permission check happens unless requested.

**Refused when**

- The user lacks the requested permission.
- No controller is available for the type.

**Edge cases**

- Attaching a file to a saved document checks write permission through this path.

**Evidence** [document.py L395–402](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L395-L402) `get_lazy_doc`; [document.py L413–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L413-L418) `get_doc_permission_check`

**Tests cited** `TestLazyDocument.test_lazy_documents`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-090"></a>

### F-MODEL-090 · Deprecated base initialiser

`integration` · trigger `called-by:_DocumentBase.__init__` · applies to all document types · confidence high

Controllers that call the old parent initialiser with a dictionary still work but get a deprecation warning dated 2026-10-19 with removal in v17.

**Evidence** [document.py L423–431](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L423-L431) `_DocumentBase.__init__`

---

<a id="f-model-091"></a>

### F-MODEL-091 · Constructing a document from the database or from values

`data-model` · trigger `called-by:get_doc` · applies to all document types · confidence high

With a type name, the document is loaded from the database, the name defaulting to the type for single documents, and the row can be locked for update. With a dictionary or keywords it is filled without loading and child tables and valid columns are initialised. Other arguments are refused.

**Refused when**

- The constructor arguments are illegal.

**Evidence** [document.py L457–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L457-L481) `Document.__init__`

---

<a id="f-model-092"></a>

### F-MODEL-092 · Filling a document from a dictionary

`data-model` · trigger `called-by:Document.__init__` · applies to all document types · confidence high

The type is taken from the dictionary when present, the values are applied, the list of values not to update when missing is reset, and the controller setup method runs if defined.

**Evidence** [document.py L485–492](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L485-L492) `Document.init_from_dict`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-094"></a>

### F-MODEL-094 · Arguments and batch handling of delete

`data-model` · trigger `called-by: frappe.delete_doc, Document.delete, bulk and linked-document deletion, REST and client API, framework and application code` · applies to all documents · confidence high

The delete routine takes a document type and either one name (text or integer) or a list of names, plus the switches `force`, `for_reload`, `ignore_permissions`, `ignore_on_trash`, `delete_permanently` (all off by default), `ignore_missing` (on by default), `ignore_doctypes` (child types to leave alone, empty by default) and extra document `flags`. A single name is wrapped into a list and the names are processed one after another in the given order; an empty or missing name does nothing. When no document type is passed, both the type and the name are taken from the request parameters `dt` and `dn`, replacing any name the caller gave.

**Edge cases**

- An exception on one name stops the loop; the routine itself does not roll back names already processed.

**Evidence** [delete_doc.py L24–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L24-L35) `delete_doc`; [delete_doc.py L78–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L78-L92) `delete_doc`

---

<a id="f-model-095"></a>

### F-MODEL-095 · Virtual document types delete through their own method

`state` · trigger `called-by: delete_doc` · applies to all documents · confidence high

For a virtual document type, each name is loaded, the caller's flags are applied, and the delete permission and submitted-state checks run. The request is refused unless the type's class replaces the standard `delete` method; otherwise that method is called and the routine moves to the next name. None of the other steps run here: no existence check, no `on_trash` or link checks, no child-row, attachment, search, tag, password or recycle-bin handling, and `force`, `for_reload` and `ignore_on_trash` have no effect.

**Refused when**

- Refused when a virtual type has not implemented its own delete method.

**Evidence** [delete_doc.py L86–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L86-L106) `delete_doc`; [__init__.py L141–149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L141-L149) `is_virtual_doctype`; [delete_doc.py L180–188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L188) `delete_doc`

---

<a id="f-model-096"></a>

### F-MODEL-096 · Deleting a document that is already gone

`validation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

For a non-virtual type the routine first checks that the record exists. If it does not and `ignore_missing` is on (the default), the whole call returns false immediately, so any names still waiting in the list are not processed. If `ignore_missing` is off, a does-not-exist error is raised.

**Refused when**

- Refused with a does-not-exist error when the record is missing and `ignore_missing` is off.

**Evidence** [delete_doc.py L92–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L92-L113) `delete_doc`

---

<a id="f-model-097"></a>

### F-MODEL-097 · Standard document types are protected

`permission` · trigger `called-by: delete_doc` · applies to DocType · confidence high

When a document type definition (`DocType`) is deleted outside a reload, deletion is refused unless the type is custom, or developer mode is on, or a patch is running, or `force` is set. After that the caller's flags are applied and the delete permission and submitted-state checks run.

**Conditions**

- The type being deleted is `DocType` and `for_reload` is off.

**Settings**

- Site configuration `developer_mode` allows deleting standard types.

**Refused when**

- Refused when a standard document type is deleted without developer mode, a running patch or `force`.

**Evidence** [delete_doc.py L115–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L115-L132) `delete_doc`

---

<a id="f-model-098"></a>

### F-MODEL-098 · Reload deletion of a type definition

`automation` · trigger `called-by: delete_doc` · applies to DocType · confidence high

When a `DocType` is deleted for reload, the existing definition is loaded and its `before_reload` method is run; if loading reports that it does not exist, this is silently skipped. No standard-type guard, permission check or submitted check is made, and custom table fields and global search rows of the type are left in place.

**Conditions**

- `for_reload` is on.

**Edge cases**

- If the definition could not be loaded during a reload, the later steps that read from the loaded document fail.

**Open questions**

- If a reload finds that the definition cannot be loaded although the existence check passed, the later cache clearing is called on no document and would fail; whether this can occur was not established.

**Evidence** [delete_doc.py L115–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L115-L142) `delete_doc`

---

<a id="f-model-099"></a>

### F-MODEL-099 · Custom table fields and search rows of a deleted type are removed

`data-model` · trigger `called-by: delete_doc` · applies to DocType, Custom Field · confidence high

Outside a reload, before a document type's own records are removed, the parent types of all custom fields of kind Table or Table MultiSelect that point at the deleted type are noted, those custom field rows are deleted directly in the database (without running their hooks), and all global search rows for the deleted type are removed. At the end the cache of the deleted type is cleared, then the cache of every noted parent type. On a reload no parent types are collected, but the cache of the deleted type is still cleared.

**Conditions**

- The deletion is of a `DocType`; the custom field, search row and parent cache steps run only when `for_reload` is off.

**Evidence** [delete_doc.py L133–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L133-L142) `delete_doc`; [delete_doc.py L162–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L162-L164) `delete_doc`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`; [delete_doc.py L118–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L118-L118) `delete_doc`; [delete_doc.py L116–125](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L116-L125) `delete_doc`

---

<a id="f-model-100"></a>

### F-MODEL-100 · Type definitions skip the document delete lifecycle

`state` · trigger `called-by: delete_doc` · applies to DocType · confidence high

Deleting a `DocType` removes its definition record and child rows straight from the database. The `on_trash`, `on_change` and `after_delete` methods are not run, no link checks are made, the naming counter is not reverted, attachments are not removed and dynamic-link cleanup is not queued. The common tail steps still run: password, cache, global search, tag, recycle bin and notification (the notification is subject to the reload and patch exceptions of [F-MODEL-131](/kb/rules/f-model-2/#f-model-131)).

**Open questions**

- The DocType class defines an `after_delete` method, which this path does not call; no other caller was established.

**Evidence** [delete_doc.py L116–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L116-L145) `delete_doc`; [delete_doc.py L166–206](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L166-L206) `delete_doc`; [delete_doc.py L227–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L227-L249) `delete_doc`; [doctype.py L737–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L737-L739) `DocType.after_delete`

---

<a id="f-model-101"></a>

### F-MODEL-101 · Controller folder removal in developer mode

`automation` · trigger `called-by: delete_doc` · applies to DocType · confidence high

In developer mode, deleting a standard (not custom) document type also deletes that type's whole folder under its module's `doctype` directory, including all code files, unless the call is a reload or a migration, installation or uninstallation is running. An `OSError` or `KeyError` raised while doing so (for example no folder or unknown module or app) is ignored.

**Settings**

- Site configuration `developer_mode`.

**Edge cases**

- The custom flag is read from the loaded definition; folder removal is only attempted in developer mode.

**Porting notes**

- The files are removed immediately and are not restored if the database transaction is later rolled back.

**Evidence** [delete_doc.py L146–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L146-L161) `delete_doc`; [delete_doc.py L617–624](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L617-L624) `delete_controllers`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-102"></a>

### F-MODEL-102 · Row lock before deleting a document

`validation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Before an ordinary document is deleted, its row is locked for update without waiting. If the lock times out or deadlocks, deletion is refused with a message that another user is modifying the document, keeping the original error class (a deadlock has already rolled the transaction back). The document is then loaded. The lock is also taken for reload deletions.

**Refused when**

- Refused when the row cannot be locked at once because someone else is changing the document.

**Evidence** [delete_doc.py L166–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L166-L178) `delete_doc`

**Tests cited** `TestConcurrency.test_delete_race_condition`

---

<a id="f-model-103"></a>

### F-MODEL-103 · Delete permission check

`permission` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Unless the document carries the `ignore_permissions` flag or the session user is `Administrator`, the user must have delete permission on the document. For a standard (not custom) `DocType` record the refusal is absolute: only the Administrator may delete it, whatever role permissions say.

**Refused when**

- Refused when a non-Administrator deletes a standard document type.
- Refused by the permission system when the user lacks delete permission on the document.

**Evidence** [delete_doc.py L306–312](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L306-L312) `check_permission_and_not_submitted`

---

<a id="f-model-104"></a>

### F-MODEL-104 · Submitted documents cannot be deleted

`state` · trigger `called-by: delete_doc` · applies to submittable documents · confidence high

If the document's type is submittable and the document is submitted, deletion is refused and the user is told to cancel it first, with a help link. This holds for the Administrator and even when permissions are ignored or `force` is used. Drafts and cancelled documents pass.

**Conditions**

- The type is submittable and the document status is submitted.

**Refused when**

- Refused when the document is submitted.

**Evidence** [delete_doc.py L314–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L314-L324) `check_permission_and_not_submitted`; [delete_doc.py L180–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L183) `delete_doc`

---

<a id="f-model-105"></a>

### F-MODEL-105 · Caller flags applied to the document

`defaulting` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Before the delete checks, any `flags` passed by the caller are merged into the document's flags, overriding same-named ones. When `ignore_permissions` is on, it is added to those flags (into the caller's own dictionary when one was passed, which therefore changes). When it is off, nothing is added, so an existing flag on the document stays as it was.

**Evidence** [delete_doc.py L296–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L296-L303) `update_flags`

---

<a id="f-model-106"></a>

### F-MODEL-106 · Trash hooks run before the link checks

`automation` · trigger `on_trash` · applies to all documents · confidence high

Outside a reload, after the permission checks the document's `force_delete` flag is set to the value of `force`. Unless `ignore_on_trash` is on, the `on_trash` method and its hooks run, then the `in_delete` flag is set and the `on_change` method and hooks run. This happens before links are checked, so a hook may remove or clear blocking links, and a later refusal depends on the transaction being rolled back to undo the hooks' writes. With `ignore_on_trash` or on reload neither method runs.

**Porting notes**

- Hooks registered for all types on `on_trash` include clearing notification counts, workflow action processing, search index removal, attachment queue unlinking and flow triggers.

**Evidence** [delete_doc.py L180–194](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L194) `delete_doc`; [hooks.py L239–252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L239-L252) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-107"></a>

### F-MODEL-107 · Link checks and the force switch

`validation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Outside a reload and when `force` is off, deletion first checks static links and then dynamic links to the document, and is refused at the first blocker found. If the document's type has a field named `enabled` or `disabled`, the refusal keeps the link-exists error type but the message suggests disabling the record instead of deleting it; otherwise the detailed blocker message is passed on. With `force` on, or during a reload, no link check is made and links are left pointing at the deleted name.

**Refused when**

- Refused with a suggestion to disable the record when it is linked and the type has an enabled or disabled field.
- Refused with the blocker message when it is linked and the type has neither field.

**Evidence** [delete_doc.py L180–202](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L180-L202) `delete_doc`

**Tests cited** `TestDynamicLinks.test_delete_normal`

---

<a id="f-model-108"></a>

### F-MODEL-108 · Which static link fields are searched

`data-model` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

Static links to a type are the non-virtual Link fields of non-virtual types whose options is that type, plus non-virtual custom Link fields and property setters that set a field's options to it (the latter two only if their type record or table exists). A field is skipped if its type cannot be loaded any more (the message raised by that attempt is cleared). Custom-field entries also require a non-virtual linking type, while property-setter entries have no test of field type or virtual field. A custom or property-setter entry is kept only when the Single flag of its type is known (the type record exists) or its table exists, checked without cache. The result of the field lookup is cached for the request, and renaming uses the same lookup.

**Evidence** [delete_doc.py L336–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L336-L357) `get_linked_docs`; [rename_doc.py L460–515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L460-L515) `get_link_fields`; [rename_doc.py L522–526](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L522-L526) `skip_dropped_doctypes`; [rename_doc.py L458–515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L458-L515) `get_link_fields`

---

<a id="f-model-109"></a>

### F-MODEL-109 · Linking types that are ignored

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

When checking before deletion, link fields of types listed in the `ignore_links_on_delete` hook of any installed application are skipped, and so are child rows whose parent type is listed; the document's own `ignore_linked_doctypes` is not used. When checking before cancellation, the hook is not used; instead the types in the document's `ignore_linked_doctypes` are skipped, and every field named `amended_from` is skipped.

**Porting notes**

- The framework lists, among others, `Communication`, `ToDo`, `File`, `Comment`, `Version`, `DocShare`, `Workspace` and sidebar types; other applications add their own log and bookkeeping types.

**Evidence** [delete_doc.py L336–349](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L336-L349) `get_linked_docs`; [delete_doc.py L386–392](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L386-L392) `get_linked_docs`; [hooks.py L500–531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L500-L531) `<module>`

---

<a id="f-model-110"></a>

### F-MODEL-110 · Static links held in single settings records

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

For a linking field on a single (one-record) type, the stored value of that field is compared with the document's name; if equal, the single type itself is reported as the blocker. No document status is considered, so this blocks both deletion and cancellation.

**Evidence** [delete_doc.py L359–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L359-L364) `get_linked_docs`

---

<a id="f-model-111"></a>

### F-MODEL-111 · Which linking rows block deletion or cancellation

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

For other linking types, all rows whose link field equals the document's name are read, unordered. A child-table row is attributed to its parent document and parent type. On deletion every such row blocks, whatever its document status, including rows of cancelled documents. On cancellation only rows that are themselves submitted block; with any other method value nothing is reported. A row is not counted when the linking type is the document's own type and the row's parent name (or own name) equals the document's name.

**Edge cases**

- The self-link exclusion compares the type holding the field, so a document's own child-table row pointing back at it is not excluded, because the child type differs from the parent type.

**Evidence** [delete_doc.py L366–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L366-L409) `get_linked_docs`

---

<a id="f-model-112"></a>

### F-MODEL-112 · Bounded static link lookup overflows

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

A caller may pass a `limit`. Before querying a further linking type, if the collected blockers already number at least `limit`, or when one query returns at least `limit` rows (before any filtering), the lookup raises `LinkedDocumentsOverflow` instead of returning a partial set. The single-type branch is not subject to this test. Without a limit, all rows are read.

**Refused when**

- Abandoned with an overflow error when the blockers already collected reach the limit before another type is queried.
- Abandoned with an overflow error when one query returns as many rows as the limit.

**Evidence** [delete_doc.py L371–385](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L371-L385) `get_linked_docs`; [delete_doc.py L359–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L359-L364) `get_linked_docs`

---

<a id="f-model-113"></a>

### F-MODEL-113 · Refusing on the first static blocker

`validation` · trigger `called-by:delete_doc; called-by:Document.check_no_back_links_exist (before cancellation)` · applies to all documents · confidence high

The static link check gathers all blockers without a limit and, if there is any, raises the link-exists refusal naming the first one found. It is used before deletion (the default method) and, unless the document's `ignore_links` flag is set, before cancellation.

**Refused when**

- Refused with a link-exists error naming the first blocking document.

**Evidence** [delete_doc.py L414–421](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L414-L421) `check_if_doc_is_linked`; [document.py L1924–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1924-L1930) `Document.check_no_back_links_exist`

---

<a id="f-model-114"></a>

### F-MODEL-114 · Which dynamic link fields are searched

`data-model` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

Candidate dynamic links are Dynamic Link fields, standard and custom, ordered by the holding type's read-only and create-only flags so that user-facing types are reported first (standard fields before custom fields). A field on a single type is always checked; a field on another type is checked only if the target type occurs among the distinct values of its companion type column, a list cached for 12 hours (missing tables are skipped). The map is kept for the current request and rebuilt each time in tests. Standard fields are taken only from types that are not virtual and only when the field itself is not virtual; the custom field query has no such test.

**Porting notes**

- The cached list of target types can be stale when rows are written by raw queries, which could let a blocker go unnoticed.
- The cached distinct values of a type column are queried once and kept for 12 hours.

**Evidence** [delete_doc.py L429–429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L429) `get_dynamic_linked_docs`; [dynamic_links.py L10–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L10-L25) `<module>`; [dynamic_links.py L28–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L28-L52) `get_dynamic_link_map`; [dynamic_links.py L55–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L55-L61) `get_dynamic_links`; [dynamic_links.py L68–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L68-L84) `fetch_distinct_link_doctypes`; [dynamic_links.py L77–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L77-L84) `fetch_distinct_link_doctypes`; [dynamic_links.py L65–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L65-L65) `_dynamic_link_map_key`

**Tests cited** `TestDynamicLinks.test_custom_fields`

---

<a id="f-model-115"></a>

### F-MODEL-115 · Ignored types in the dynamic link check

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

A dynamic link field is skipped when the type holding it is listed in the `ignore_links_on_delete` hook (for both deletion and cancellation), or, on cancellation only, when that type is in the document's `ignore_linked_doctypes`. For rows found in a table, the same two tests are applied again to the parent type of a child row (or the holding type otherwise), and such rows are not counted.

**Evidence** [delete_doc.py L429–438](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L438) `get_dynamic_linked_docs`; [delete_doc.py L493–500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L493-L500) `get_dynamic_linked_docs`

---

<a id="f-model-116"></a>

### F-MODEL-116 · Dynamic links held in single settings records

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence medium

For a single type, its stored values are read; it blocks when the companion type field equals the document's type and the dynamic link field equals its name, and additionally, on deletion, the single record is not cancelled, or, on cancellation, it is submitted. The blocker is reported as the single type itself with no row position.

**Open questions**

- The status is read from the single record's stored `docstatus` value; behaviour when no such value is stored could not be established.

**Evidence** [delete_doc.py L440–461](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L440-L461) `get_dynamic_linked_docs`

---

<a id="f-model-117"></a>

### F-MODEL-117 · Querying dynamic-link rows

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

For other holding types, rows are selected whose companion type column equals the document's type and whose link column equals its name. On deletion only rows that are not cancelled are selected (drafts and submitted), and for `Submission Queue` additionally only rows with status `Queued`. On cancellation only submitted rows are selected. The status filters are applied before any `limit`; no ordering is set.

**Edge cases**

- Unlike static links, a cancelled document holding a dynamic link does not block deletion.

**Evidence** [delete_doc.py L462–483](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L462-L483) `get_dynamic_linked_docs`

---

<a id="f-model-118"></a>

### F-MODEL-118 · Dynamic blockers and their reporting

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

Each matching row that is not cancelled (deletion) or is submitted (cancellation) is reported as a blocker: a child-table row as its parent document and parent type with its row number, any other row as itself with no position. There is no exclusion of the document's own rows, so a self-reference through a dynamic link is reported. Rows whose reference type is ignored are not counted ([F-MODEL-115](/kb/rules/f-model-1/#f-model-115)).

**Evidence** [delete_doc.py L487–513](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L487-L513) `get_dynamic_linked_docs`

---

<a id="f-model-119"></a>

### F-MODEL-119 · Bounded dynamic link lookup overflows

`validation` · trigger `called-by:get_dynamic_linked_docs; api: the linked-documents lookups in frappe.desk.form.linked_with pass a limit` · applies to all documents · confidence high

When a `limit` is given, the lookup raises `LinkedDocumentsOverflow` if, before examining the next field, the blockers already number at least `limit`, or if a table query returns at least `limit` rows. Single types are not subject to the row test.

**Refused when**

- Abandoned with an overflow error when the blockers already collected reach the limit before another field is examined.
- Abandoned with an overflow error when one table query returns as many rows as the limit.

**Evidence** [delete_doc.py L429–431](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L431) `get_dynamic_linked_docs`; [delete_doc.py L481–486](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L481-L486) `get_dynamic_linked_docs`

---

<a id="f-model-120"></a>

### F-MODEL-120 · Refusing on the first dynamic blocker

`validation` · trigger `called-by: delete_doc, Document.check_no_back_links_exist` · applies to all documents · confidence high

The dynamic link check gathers all blockers without a limit and, if any exist, raises the link-exists refusal for the first one, including its row position. It runs after the static check before deletion and, unless the `ignore_links` flag is set, before cancellation.

**Refused when**

- Refused with a link-exists error naming the first dynamically linked document.

**Evidence** [delete_doc.py L516–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L516-L523) `check_if_doc_is_dynamically_linked`; [document.py L1924–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1924-L1930) `Document.check_no_back_links_exist`; [delete_doc.py L192–194](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L192-L194) `delete_doc`

**Tests cited** `TestDynamicLinks.test_delete_normal`

---

<a id="f-model-121"></a>

### F-MODEL-121 · Content of the link refusal message

`validation` · trigger `called-by: check_if_doc_is_linked, check_if_doc_is_dynamically_linked` · applies to all documents · confidence high

The link refusal, worded for both deletion and cancellation, names the document's type and name and the blocking type and name, both names as links to their forms, followed by the row position when there is one. When the blocker's type and name are identical (a single settings record), the type is left out so it is not shown twice. The error class is the link-exists error.

**Refused when**

- Always raises the link-exists refusal.

**Evidence** [delete_doc.py L526–539](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L526-L539) `raise_link_exists_exception`

---

<a id="f-model-122"></a>

### F-MODEL-122 · Naming counter is rolled back for the latest document

`naming` · trigger `called-by: delete_doc` · applies to all documents · confidence high

When an ordinary document is deleted (including for reload), its type's naming rule decides whether a counter is reverted. A rule starting with `naming_series:` reverts the series stored on the document in `naming_series`, if it has one. Any other non-empty rule reverts using the rule itself as the series pattern, except when the part before the first colon is `Prompt`, `field`, `hash` or `autoincrement`. Types with no naming rule revert nothing.

**Edge cases**

- A `naming_series:` rule on a document without a series value falls through to the second branch, which calls the revert with the rule text itself as the pattern.

**Evidence** [delete_doc.py L264–270](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L264-L270) `update_naming_series`; [delete_doc.py L204–205](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L204-L205) `delete_doc`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-123"></a>

### F-MODEL-123 · Removing the document row

`data-model` · trigger `called-by: delete_doc` · applies to all documents · confidence high

The document's main record is deleted with a direct database delete. For a single type (the name equals the type name, and the type is not `DocType`), all its rows in `Singles` are deleted instead.

**Evidence** [delete_doc.py L273–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L273-L277) `delete_from_table`

---
