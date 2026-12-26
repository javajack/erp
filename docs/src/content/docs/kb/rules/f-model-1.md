---
title: "F-MODEL: rules 001 to 120"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-001"></a>

### F-MODEL-001 · Field types that hold a stored value

`data-model` · trigger `called-by:Meta._valid_columns` · applies to all document types · confidence high

A document type's columns are the standard columns plus every non-virtual field whose type is in the data field type list: Currency, Int, Long Int, Float, Percent, Check, Small Text, Long Text, Code, Text Editor, Markdown Editor, HTML Editor, Date, Datetime, Time, Text, Data, Link, Dynamic Link, Password, Select, Rating, Read Only, Attach, Attach Image, Signature, Color, Barcode, Geolocation, Duration, Icon, Phone, Autocomplete and JSON. Fields of any other type get no column.

**Edge cases**

- The special metadata document types take their columns from the database table instead when it exists.

**Evidence** [__init__.py L8–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L8-L43) `<module>`; [meta.py L264–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L264-L269) `Meta._valid_columns`; [meta.py L260–263](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L260-L263) `Meta._valid_columns`

---

<a id="f-model-002"></a>

### F-MODEL-002 · Field types without a value, layout types and table types

`data-model` · trigger `called-by:Meta.get_global_search_fields; called-by:Document.reset_values_if_no_permlevel_access` · applies to all document types · confidence high

The no-value types are Section Break, Column Break, Tab Break, Attachment Gallery, HTML, Table, Table MultiSelect, Button, Image, Fold, Heading and Vue Component. The display-only types are the same list without Table and Table MultiSelect, and the table types are exactly Table and Table MultiSelect. No-value fields are never global-search fields and never fetch a value from a link; display-only fields are never reset for lack of field-level permission.

**Evidence** [__init__.py L53–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L53-L80) `<module>`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`; [meta.py L247–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L247-L253) `Meta.get_global_search_fields`; [meta.py L1069–1074](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1069-L1074) `_get_fetch_from_link_fieldname`; [document.py L3655–3663](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3655-L3663) `Document.reset_values_if_no_permlevel_access`

---

<a id="f-model-003"></a>

### F-MODEL-003 · Numeric field types and their coercion before saving

`defaulting` · trigger `called-by:Document._fix_numeric_types` · applies to all document types · confidence high

The numeric types are Currency, Int, Long Int, Float, Percent and Check. When numeric values are normalised, a Check field is always converted to a whole number (so an empty one becomes 0), while the other numeric types are converted only when a value is present.

**Porting notes**

- The conversion of the other numeric types follows in the same function.

**Evidence** [__init__.py L82–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L82-L82) `<module>`; [document.py L3078–3083](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3078-L3083) `Document._fix_numeric_types`

---

<a id="f-model-004"></a>

### F-MODEL-004 · Value coercion for decimal, date and unique fields

`defaulting` · trigger `called-by:Document.get_valid_dict` · applies to all document types · confidence high

When a row's values are prepared for the database, Float, Currency and Percent values that are not already decimals are converted to numbers. An empty text in a Date, Datetime or Time field, and a blank value in a field marked `unique`, is stored as no value.

**Porting notes**

- Storing blank unique values as empty keeps the database uniqueness constraint from treating blanks as duplicates.

**Evidence** [__init__.py L45–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L45-L46) `<module>`; [document.py L2681–2690](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2681-L2690) `Document.get_valid_dict`

---

<a id="f-model-005"></a>

### F-MODEL-005 · Attachment field types raise the attachment limit

`validation` · trigger `validate` · applies to DocType · confidence high

Attach and Attach Image are the attachment field types. When a document type sets `max_attachments` below the number of its attachment fields, the limit is raised to that number and the user is told.

**Conditions**

- `max_attachments` is set.

**Evidence** [__init__.py L48–51](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L48-L51) `<module>`; [doctype.py L467–478](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L467-L478) `DocType.ensure_minimum_max_attachment_limit`

---

<a id="f-model-006"></a>

### F-MODEL-006 · Format options of Data fields

`validation` · trigger `validate` · applies to all document types · confidence high

A Data field may declare one of the formats Email, Name, Phone, URL, Barcode or IBAN. On validation, non-empty values are checked for Email (each address in the list, except when both the owner and the value are standard users), Name, Phone, URL and IBAN; a field converted from another field type is skipped.

**Refused when**

- An e-mail address is invalid.
- A name, phone number, URL or IBAN fails its format check.

**Edge cases**

- No check is made here for the Barcode format.

**Evidence** [__init__.py L84–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L84-L84) `<module>`; [document.py L3307–3336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3307-L3336) `Document._validate_data_fields`

---

<a id="f-model-007"></a>

### F-MODEL-007 · Standard columns of every record

`data-model` · trigger `called-by:Meta._valid_columns; called-by:Document.as_dict` · applies to all document types · confidence high

Every record has the standard fields `doctype`, `name`, `owner`, `creation`, `modified`, `modified_by`, `docstatus` and `idx`; the metadata keeps the same list without `doctype` as its columns. Child table rows also have `parent`, `parentfield` and `parenttype`. When a document is exported as data, the caller can ask to remove the standard fields or the child-table fields.

**Evidence** [__init__.py L86–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L86-L98) `<module>`; [meta.py L128–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L128-L128) `Meta`; [document.py L2810–2818](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2810-L2818) `Document.as_dict`; [meta.py L270–272](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L270-L272) `Meta._valid_columns`

---

<a id="f-model-008"></a>

### F-MODEL-008 · Optional columns are dropped from queries when the table lacks them

`report` · trigger `called-by:DatabaseQuery.execute` · applies to all document types · confidence high

The optional columns are `_user_tags`, `_assign`, `_liked_by` and `_seen`. A list query that asks for or filters on one of them when the table has no such column silently drops that field or filter instead of failing.

**Evidence** [__init__.py L100–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L100-L101) `<module>`; [db_query.py L675–681](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L675-L681) `DatabaseQuery.set_optional_columns`

---

<a id="f-model-009"></a>

### F-MODEL-009 · Labels of standard fields

`data-model` · trigger `called-by:Meta.get_label` · applies to all document types · confidence high

Standard fields carry fixed labels: `name` is ID, `creation` Created On, `modified` Last Updated On, `modified_by` Last Updated By, `owner` Created By, `docstatus` Document Status, `idx` Index, `_user_tags` Tags, `_liked_by` Liked By and `_assign` Assigned To. A declared field's own label wins in the plain label lookup, the standard label wins in the translated lookup, and an unknown field is labelled No Label.

**Evidence** [meta.py L48–59](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L48-L59) `<module>`; [meta.py L303–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L303-L309) `Meta.get_label`; [meta.py L313–316](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L313-L316) `Meta.get_translated_label`

---

<a id="f-model-010"></a>

### F-MODEL-010 · Definitions of standard fields for tools that list fields

`data-model` · trigger `called-by:data export and list filters` · applies to all document types · confidence high

A fixed catalogue describes the standard fields for screens and exports: `name`, `owner` and `modified_by` as links (the last two to User), `idx` and `docstatus` as whole numbers, `creation` and `modified` as date-times, `_user_tags` and `_liked_by` as Data, and `_assign` as Text.

**Evidence** [__init__.py L144–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L144-L160) `<module>`

---

<a id="f-model-011"></a>

### F-MODEL-011 · Core document types

`permission` · trigger `called-by:CustomizeForm.validate_doctype; called-by:get_permitted_fields` · applies to DocType, Custom Field, Customize Form, Data Import · confidence high

DefaultValue, DocType, DocField, DocPerm, DocType Action, DocType Link, User, Role, Has Role, Page, Module Def, Print Format, Report, Customize Form, Customize Form Field, Property Setter, Custom Field and Client Script are core document types. They cannot be customised or given custom fields, data import is blocked for all of them except User, Role and Print Format, and field-level read restrictions are not applied to their column list, except for User.

**Refused when**

- A core document type is opened for customisation.

**Edge cases**

- Asking for the field list of a core document type for a custom field only shows a message.

**Evidence** [__init__.py L105–125](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L105-L125) `<module>`; [customize_form.py L130–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/customize_form/customize_form.py#L130-L131) `CustomizeForm.validate_doctype`; [custom_field.py L285–286](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/custom/doctype/custom_field/custom_field.py#L285-L286) `get_fields_label`; [data_import.py L25–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/data_import/data_import.py#L25-L25) `<module>`; [__init__.py L231–232](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L231-L232) `get_permitted_fields`

---

<a id="f-model-012"></a>

### F-MODEL-012 · Log-like document types are left out of automation

`automation` · trigger `called-by:set_new_name; on_update` · applies to all document types · confidence high

Version, Error Log, Scheduled Job Log, Event Sync Log, Event Update Log, Access Log, View Log, Activity Log, Energy Point Log, Notification Log, Email Queue, DocShare, Document Follow and Console Log are log types. Assignment rules are not applied to them, they cannot be followed, and Document Naming Rules are not applied to them (nor to metadata types, DefaultValue or Patch Log).

**Evidence** [__init__.py L127–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L127-L142) `<module>`; [naming.py L243–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L243-L246) `set_naming_from_document_naming_rule`; [assignment_rule.py L281–289](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L281-L289) `apply`; [document_follow.py L44–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/document_follow.py#L44-L52) `_follow_document`

---

<a id="f-model-013"></a>

### F-MODEL-013 · Child tables of a document type definition

`data-model` · trigger `called-by:Document._table_fieldnames` · applies to DocType · confidence high

A document type definition has the child tables `fields` (DocField), `permissions` (DocPerm), `actions` (DocType Action), `links` (DocType Link) and `states` (DocType State). These definitions are fixed in code rather than read from metadata. The five child types themselves have no child tables, and child rows never have their own child tables.

**Evidence** [document.py L91–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L91-L106) `<module>`; [document.py L2590–2598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2590-L2598) `Document._table_fieldnames`; [document.py L2572–2573](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2572-L2573) `Document._init_child`

---

<a id="f-model-014"></a>

### F-MODEL-014 · Bootstrapping the metadata of metadata

`data-model` · trigger `called-by:Meta.load_from_db; called-by:Meta.process` · applies to DocType · confidence high

DocField, DocPerm, DocType, Module Def, DocType Action, DocType Link and DocType State are special. If the definition of one of them is missing from the database it is loaded from its file instead of failing. Their metadata is not post-processed (only DocPerm receives custom fields), which avoids circular dependencies.

**Evidence** [meta.py L129–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L129-L139) `Meta`; [meta.py L155–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L155-L160) `Meta.load_from_db`; [meta.py L162–169](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L162-L169) `Meta.process`

---

<a id="f-model-015"></a>

### F-MODEL-015 · Creation time and owner can only be set once

`validation` · trigger `validate` · applies to all document types · confidence high

Besides the fields a document type marks `set_only_once`, the standard fields `creation` (Datetime) and `owner` (Data) are always treated as set-once.

**Evidence** [meta.py L140–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L140-L143) `Meta`; [meta.py L233–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L233-L242) `Meta._set_only_once_fields`

---

<a id="f-model-016"></a>

### F-MODEL-016 · When a table counts as large

`calculation` · trigger `called-by:Meta.check_if_large_table` · applies to all document types · confidence high

A non-child table is marked large when its estimated row count is greater than 100,000 and its newest record, by `creation`, was created within the last 30 days. Child tables and missing tables are never large.

**Evidence** [meta.py L64–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L64-L65) `<module>`; [meta.py L500–512](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L500-L512) `Meta.check_if_large_table`

---

<a id="f-model-017"></a>

### F-MODEL-017 · Largest value of whole-number columns

`validation` · trigger `validate` · applies to all document types · confidence high

A whole-number column accepts an absolute value up to 2^15 - 1 for small, 2^31 - 1 for int and 2^63 - 1 for big integer columns. A declared length above 11 switches the column to big integer. A larger value refuses the save.

**Refused when**

- A value exceeds the range of its integer column.

**Formula**

refuse when abs(value) &gt; limit

**Evidence** [document.py L91–91](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L91-L91) `<module>`; [document.py L3388–3395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3388-L3395) `Document._validate_length`

---

<a id="f-model-018"></a>

### F-MODEL-018 · Document locks expire

`state` · trigger `called-by:Document.is_locked; called-by:Document.lock` · applies to all document types · confidence high

A file lock on a document older than 3 hours (3 * 60 * 60 seconds) no longer counts, and a new lock attempt deletes it. When a locked document refuses a change and the lock is older than 30 minutes (30 * 60 seconds), the user is offered a button to force the unlock.

**Conditions**

- The offer applies to documents that already exist.

**Porting notes**

- Locks are files shared by the processes of one server.

**Evidence** [document.py L275–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L275-L276) `<module>`; [document.py L495–503](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L495-L503) `Document.is_locked`; [document.py L2249–2254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2249-L2254) `Document.lock`; [document.py L781–792](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L781-L792) `Document.check_if_locked`

---

<a id="f-model-019"></a>

### F-MODEL-019 · Reserved attribute names

`validation` · trigger `validate` · applies to DocType · confidence high

The names `doctype`, `flags`, `_parent_doc`, `_doc_before_save`, `_action`, `dont_update_if_missing` and the names of the computed cached attributes of a document are reserved. Setting such a key on a document is silently ignored, and a document type cannot define a field with a reserved name.

**Refused when**

- A field name is a reserved name.

**Evidence** [document.py L3756–3777](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3756-L3777) `<module>`; [document.py L2469–2471](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2469-L2471) `Document.set`; [document.py L2410–2413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2410-L2413) `Document.update`; [doctype.py L1400–1406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L1400-L1406) `validate_fields.check_invalid_fieldnames`

---

<a id="f-model-020"></a>

### F-MODEL-020 · State that is not serialised with a document

`data-model` · trigger `called-by:Document.remove_unpicklable_values` · applies to all document types · confidence high

When a document is serialised, for example for caching or queuing, the parent back-reference (`_parent_doc`) and all computed cached attributes are left out.

**Evidence** [document.py L3756–3765](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3756-L3765) `<module>`; [document.py L2391–2396](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2391-L2396) `Document.remove_unpicklable_values`

---

<a id="f-model-021"></a>

### F-MODEL-021 · When child rows are inserted in bulk

`data-model` · trigger `called-by:db_insert_in_bulk` · applies to all document types · confidence high

A controller may be inserted in bulk only when it sets `insert_in_bulk` (off by default) and does not override `db_insert`. With fewer than 5 rows, or when the database commits automatically on many writes, rows are inserted one by one. Otherwise all are inserted in one statement under a savepoint; a duplicate primary or unique key rolls back to it and the rows are inserted one by one, while other errors are raised.

**Evidence** [document.py L437–437](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L437-L437) `Document`; [document.py L3853–3854](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3853-L3854) `<module>`; [document.py L3869–3871](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3869-L3871) `_can_insert_in_bulk`; [document.py L3874–3898](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3874-L3898) `db_insert_in_bulk`

---

<a id="f-model-022"></a>

### F-MODEL-022 · Lazy loading of child tables

`data-model` · trigger `called-by:get_lazy_controller` · applies to all document types · confidence high

A document can be loaded with a variant of its controller whose child tables are read only when first accessed, one lazy property per table field. Virtual document types do not support this and use the ordinary controller, with a warning. The variant is cached per site and document type.

**Evidence** [document.py L3941–3957](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3941-L3957) `get_lazy_controller`

---

<a id="f-model-023"></a>

### F-MODEL-023 · Document status values

`state` · trigger `called-by:DocStatus` · applies to all document types · confidence high

The document status (`docstatus`) is a whole number with three named values: DRAFT 0, SUBMITTED 1 and CANCELLED 2.

**Evidence** [docstatus.py L30–32](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L30-L32) `<module>`; [docstatus.py L5–5](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L5-L5) `DocStatus`

---

<a id="f-model-024"></a>

### F-MODEL-024 · Naming series characters and placeholders

`naming` · trigger `called-by:NamingSeries.validate; called-by:_format_autoname` · applies to all document types · confidence high

A naming series may contain only letters, digits and underscore, hyphen, space, slash, dot, hash and curly braces. In a format-style naming rule each braced placeholder of word characters, spaces, bars or hashes is replaced by its parsed value and the rest is kept. When series parts are assembled, text is added as it is, a whole decimal number without decimals, and other numbers, dates, times and durations as trimmed text.

**Refused when**

- A naming series contains a character outside the allowed set.

**Evidence** [naming.py L24–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L24-L37) `<module>`; [naming.py L65–71](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L65-L71) `NamingSeries.validate`; [naming.py L611–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L611-L619) `_format_autoname`; [naming.py L383–388](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L383-L388) `parse_naming_series`

---

<a id="f-model-025"></a>

### F-MODEL-025 · Screening of requested list fields

`permission` · trigger `called-by:DatabaseQuery.sanitize_fields` · applies to all document types · confidence high

Requested list fields are screened against injection. A field beginning with select, delete, update, drop or create followed by a space, or containing a from, group by, order by, where or join clause, is refused; so is a letter or digit followed by a quote or a word followed by a comma. Fields containing a comma, parenthesis, semicolon or at sign are parsed for sub-queries, and an at sign is refused. In strict mode a block comment opener or a union clause is also refused.

**Refused when**

- A field looks like a query or contains a query clause.
- A field has a quote after a word or a trailing comma form.
- A field refers to a global variable with an at sign.
- In strict mode, a field contains a comment opener.
- In strict mode, a field contains a union.

**Evidence** [db_query.py L63–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L63-L69) `<module>`; [db_query.py L530–564](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L530-L564) `DatabaseQuery.sanitize_fields`

---

<a id="f-model-026"></a>

### F-MODEL-026 · Screening of order and group clauses

`permission` · trigger `called-by:DatabaseQuery.validate_order_by_and_group_by` · applies to all document types · confidence high

An order-by or group-by text is lower-cased and refused when it contains any character other than letters, digits, hyphen, underscore, space, comma, quote marks, backtick, dot and parentheses.

**Conditions**

- The clause is not empty.

**Refused when**

- The clause contains a character outside the allowed set.

**Evidence** [db_query.py L70–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L70-L70) `<module>`; [db_query.py L1256–1262](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1256-L1262) `DatabaseQuery.validate_order_by_and_group_by`

---

<a id="f-model-027"></a>

### F-MODEL-027 · Sort column is aggregated in grouped list queries

`report` · trigger `called-by:DatabaseQuery.prepare_select_args` · applies to all document types · confidence high

For the query that needs it, the direction and order-by words are stripped from the sort text; when the sort column is not among the selected fields, its maximum is selected under the column name and the query sorts by that alias.

**Evidence** [db_query.py L62–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L62-L62) `<module>`; [db_query.py L407–416](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L407-L416) `DatabaseQuery.prepare_select_args`

---

<a id="f-model-028"></a>

### F-MODEL-028 · Text comparison of record names on PostgreSQL

`data-model` · trigger `called-by:cast_name` · applies to all document types · confidence high

Only on PostgreSQL, and only when a column expression has no explicit cast, references to the record `name` are cast to text: inside a locate search, as the first argument of strpos, ifnull or coalesce, or else as a table-qualified name column.

**Evidence** [db_query.py L58–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L58-L61) `<module>`; [db_query.py L1365–1377](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1365-L1377) `cast_name`

---

<a id="f-model-029"></a>

### F-MODEL-029 · What counts as a plain field name

`data-model` · trigger `called-by:is_plain_field` · applies to all document types · confidence high

A requested field is a plain column name when it has no parenthesis, backtick, dot, quote or asterisk.

**Evidence** [db_query.py L71–71](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L71-L71) `<module>`; [db_query.py L1511–1515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1511-L1515) `is_plain_field`

---

<a id="f-model-030"></a>

### F-MODEL-030 · Discovering dynamic link fields

`data-model` · trigger `called-by:get_dynamic_links` · applies to all document types · confidence high

The fields of type Dynamic Link are collected from declared fields (excluding virtual document types and virtual fields) and from Custom Fields, each giving the parent type, field name and the option field, ordered by whether the parent type is read only and then whether it is created only by the system (`in_create`).

**Porting notes**

- The result order puts user-editable types first, which affects which blocking link is reported first.

**Evidence** [dynamic_links.py L10–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L10-L25) `<module>`; [dynamic_links.py L55–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L55-L61) `get_dynamic_links`

---

<a id="f-model-031"></a>

### F-MODEL-031 · Which link targets are counted for popularity

`automation` · trigger `called-by:notify_link_count` · applies to all document types · confidence high

Link usage is not counted for DocType, Print Format, Role, Module Def, Communication, ToDo, Version, the log and queue types, DocShare, Document Follow, Console Log or User, nor outside a web request. Only about one call in ten is sampled. At most 256 distinct records are held in the shared buffer; counts for further new records are discarded until it is flushed.

**Evidence** [link_count.py L9–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L9-L33) `<module>`; [link_count.py L39–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L39-L46) `notify_link_count`; [link_count.py L55–68](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/link_count.py#L55-L68) `flush_local_link_count`

---

<a id="f-model-032"></a>

### F-MODEL-032 · Saved view filters are tuples of fixed positions

`data-model` · trigger `called-by:update_user_settings_data` · applies to __UserSettings · confidence high

A saved view filter is a list whose positions are `doctype` 0, `docfield` 1, `operator` 2 and `value` 3. When a name is replaced, the List, Gantt, Kanban, Calendar, Image, Inbox and Report views are checked, filters matching the old value (and the optional condition) get the new one, and a changed record is written back and its cache entry cleared.

**Evidence** [user_settings.py L10–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L10-L10) `<module>`; [user_settings.py L92–116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L92-L116) `update_user_settings_data`

---

<a id="f-model-033"></a>

### F-MODEL-033 · Built-in workflow tasks

`automation` · trigger `called-by:run_workflow_transition` · applies to Workflow · confidence high

Two workflow transition tasks are built in: Webhook, which runs the linked Webhook for the document, and Server Script, which runs the linked Server Script. Any other task name is an application-defined task.

**Evidence** [workflow.py L20–20](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L20-L20) `<module>`; [workflow.py L180–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L180-L192) `run_workflow_transition`

---

<a id="f-model-034"></a>

### F-MODEL-034 · Workflow error categories

`validation` · trigger `called-by:get_transitions` · applies to Workflow · confidence high

Workflow refusals are validation errors of three kinds: a missing workflow state, an invalid action and a transition that is not permitted.

**Evidence** [workflow.py L23–32](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L23-L32) `<module>`

---

<a id="f-model-035"></a>

### F-MODEL-035 · Include directives in client files

`data-model` · trigger `called-by:render_include` · applies to all document types · confidence high

Include directives in a client script are expanded for up to 5 levels. If the text still announces an include that cannot be parsed, or the included path resolves outside its application folder, the expansion fails.

**Refused when**

- An include directive cannot be parsed.
- An included file lies outside the application folder.

**Evidence** [__init__.py L23–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L23-L23) `<module>`; [__init__.py L63–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L63-L77) `render_include`

---

<a id="f-model-036"></a>

### F-MODEL-036 · Removing fields from a document type definition

`automation` · trigger `called-by:delete_fields` · applies to all document types · confidence high

For each document type passed in, the named field definitions are deleted from the DocField records. Stored data is removed only when the caller asks for it. A type with an empty field list is skipped.

**Steps**

1. Delete the DocField rows of the type whose fieldname is in the list.
2. Stop here for that type unless data deletion was requested.

**Porting notes**

- The only caller found is a data patch.

**Evidence** [__init__.py L173–188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L173-L188) `delete_fields`

---

<a id="f-model-037"></a>

### F-MODEL-037 · Dropping stored data of deleted fields

`automation` · trigger `called-by:delete_fields` · applies to all document types · confidence high

When data deletion is requested, a single document type has the field entries removed from Singles. Any other type has only those columns that really exist in its table dropped, and nothing happens when none exists. The schema change is irreversible and is bracketed by explicit database commits.

**Conditions**

- Data deletion was requested by the caller.

**Steps**

1. On mariadb commit before altering the table.
2. On postgres commit after processing the type.

**Edge cases**

- On mariadb work done earlier in the same transaction is committed before the columns are dropped.
- On mariadb no commit is made for a single type.

**Evidence** [__init__.py L190–216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L190-L216) `delete_fields`

---

<a id="f-model-038"></a>

### F-MODEL-038 · Core and structural types expose every column

`permission` · trigger `called-by:get_permitted_fields` · applies to all document types · confidence high

For a core document type other than User, every valid column is returned without a field-level permission check. The same applies when the valid columns are all standard default fields.

**Porting notes**

- The source notes that the same logic is duplicated in the newer query builder and both must change together.

**Evidence** [__init__.py L227–236](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L227-L236) `get_permitted_fields`

---

<a id="f-model-039"></a>

### F-MODEL-039 · Fields a user may read in a list query

`permission` · trigger `called-by:get_permitted_fields` · applies to all document types · confidence high

The permission type defaults to select when the user holds only select permission and to read otherwise. Under select the result is the default fields plus the permitted fieldnames. Under other types it is the default fields, the optional fields present in the table, and then the permitted fieldnames, with child table fields added for child types.

**Steps**

1. Ask the document type metadata for permitted fieldnames, leaving out virtual fields when requested.
2. If nothing is permitted, return only the default fields and present optional fields.
3. For a child type, add the child table fields before the permitted ones.

**Edge cases**

- A user with no permitted data fields can still read the default fields.

**Evidence** [__init__.py L238–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L238-L265) `get_permitted_fields`

**Tests cited** `TestDBQuery.test_permlevel_fields`

---

<a id="f-model-040"></a>

### F-MODEL-040 · Test for a standard default field

`data-model` · trigger `called-by:is_default_field` · applies to all document types · confidence high

A fieldname counts as a default field when it is in the standard default field list. No other condition is applied.

**Porting notes**

- No caller was found in the Python sources.

**Evidence** [__init__.py L268–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L268-L269) `is_default_field`

---

<a id="f-model-041"></a>

### F-MODEL-041 · New document template and as-dictionary option

`defaulting` · trigger `called-by:new_doc` · applies to all document types · confidence high

Each new document starts as a deep copy of a per-type template that is built once and cached on the request. Dynamic defaults are then applied to the copy. The caller receives either the plain dictionary or a document object built from it.

**Edge cases**

- Values passed as keyword arguments to new_doc overwrite the defaults.

**Evidence** [create_new.py L18–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L18-L31) `get_new_doc`; [document.py L4103–4107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4103-L4107) `new_doc`

**Tests cited** `TestDocument.test_new_doc_with_fields`

---

<a id="f-model-042"></a>

### F-MODEL-042 · Initial state of a new document

`state` · trigger `called-by:get_new_doc` · applies to all document types · confidence high

A new document is marked local, owned by the session user and in docstatus 0, which is draft. User and static defaults are set, numeric types are normalised and only valid fields are kept. Documents that are not of a single type are also marked unsaved.

**Evidence** [create_new.py L34–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L34-L47) `make_new_doc`

---

<a id="f-model-043"></a>

### F-MODEL-043 · Order of user and static defaults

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

<a id="f-model-044"></a>

### F-MODEL-044 · Loading of user permissions and defaults for a new document

`defaulting` · trigger `called-by:make_new_doc` · applies to all document types · confidence high

The user permissions of the session user and the stored user and global defaults are read once before the fields are processed. Allowed records are filtered for the document type that owns the field, and a default record is also derived from them.

**Steps**

1. Keep permission records that have no applicable type or whose applicable type is this document type.
2. Take as default record one flagged as default, or the only permission record when there is exactly one.

**Evidence** [create_new.py L51–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L51-L61) `set_user_and_static_default_values`; [permissions.py L814–824](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L824) `filter_allowed_docs_for_doctype`

---

<a id="f-model-045"></a>

### F-MODEL-045 · User permission and user default values for links

`defaulting` · trigger `called-by:set_user_and_static_default_values` · applies to all document types · confidence high

Only Link fields that do not point to User receive a user default. The default record from user permissions wins unless the field ignores user permissions. Otherwise the stored default under the fieldname is used if user permissions allow it.

**Conditions**

- Field is a Link and its target is not User.

**Edge cases**

- Non-Link fields never take a stored user default here.

**Evidence** [create_new.py L80–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L80-L96) `get_user_default_value`

**Tests cited** `TestDefaults.test_user_permission_on_defaults`

---

<a id="f-model-046"></a>

### F-MODEL-046 · Static field defaults

`defaulting` · trigger `called-by:set_user_and_static_default_values` · applies to all document types · confidence high

A default of __user becomes the session user and a default of Today becomes the current date. Another literal default is used unless it is a Link to a type other than User that user permissions disallow. A default starting with a colon is left for the dynamic step.

**Edge cases**

- A field with a default that starts with a colon gets no static value.

**Evidence** [create_new.py L99–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L99-L115) `get_static_default_value`

---

<a id="f-model-047"></a>

### F-MODEL-047 · First option as default of a Select field

`defaulting` · trigger `called-by:set_user_and_static_default_values` · applies to all document types · confidence high

A Select field with no default takes the first line of its options. This does not happen when the options are empty or are one of the two placeholder values [Select] and Loading....

**Conditions**

- The field has no default value.

**Edge cases**

- A blank first option line gives an empty string default.

**Evidence** [create_new.py L101–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L101-L118) `get_static_default_value`

---

<a id="f-model-048"></a>

### F-MODEL-048 · User permission check on a candidate default

`permission` · trigger `called-by:get_static_default_value` · applies to all document types · confidence high

A candidate value is rejected only when the field is a Link that honours user permissions, the user has permission records for its target, the list of allowed records is not empty, and the value is not in that list. The candidate is the stored user default when given, else the field default.

**Edge cases**

- When permission records exist but none applies to this document type, every value is accepted.

**Evidence** [create_new.py L121–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L121-L132) `validate_value_via_user_permissions`; [create_new.py L160–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L160-L165) `user_permissions_exist`

---

<a id="f-model-049"></a>

### F-MODEL-049 · Dynamic defaults applied on each new document

`defaulting` · trigger `called-by:get_new_doc` · applies to all document types · confidence high

Defaults that depend on the moment or on another record are computed each time and are not cached in the template. A default starting with a colon is looked up from another record and fills only an empty field. A now default on a Datetime or Time field takes the current date-time or time.

**Edge cases**

- A now default overwrites any value already in the template.

**Evidence** [create_new.py L135–150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L135-L150) `set_dynamic_default_values`

**Tests cited** `TestDocument.test_new_doc_with_fields`

---

<a id="f-model-050"></a>

### F-MODEL-050 · Parent linkage of a new child row

`defaulting` · trigger `called-by:get_new_doc` · applies to all child document types · confidence high

When a parent document is given, the new row records its name and document type. When a parent field is given, the row records that field name.

**Evidence** [create_new.py L152–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L152-L157) `set_dynamic_default_values`

---

<a id="f-model-051"></a>

### F-MODEL-051 · Default fetched from a linked record

`defaulting` · trigger `called-by:set_dynamic_default_values` · applies to all document types · confidence high

The text after the colon names a document type. The record name is taken from the parent document field named after that type, or without a parent from the stored default of that name. The value of the same fieldname on that record becomes the default if user permissions allow it.

**Steps**

1. Turn the type name into a lower case field name with spaces replaced by underscores.
2. Read the value of the current fieldname from the referenced record.
3. Return nothing when user permissions exist for the link target and the value is not allowed.

**Evidence** [create_new.py L170–182](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L170-L182) `get_default_based_on_another_field`

---

<a id="f-model-052"></a>

### F-MODEL-052 · Cached parsing of a query field

`integration` · trigger `called-by:sanitize_fields` · applies to all document types queried through the legacy query builder · confidence high

A field expression is parsed with the SQL parsing library and the first statement is returned. Nothing is returned when parsing yields no statement. Results are cached for up to 128 distinct inputs.

**Evidence** [db_query.py L43–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L43-L55) `_parse_sql`

---

<a id="f-model-053"></a>

### F-MODEL-053 · The legacy query builder is deprecated

`integration` · trigger `called-by:DatabaseQuery` · applies to all document types queried through the legacy query builder · confidence high

Creating this query builder raises a deprecation warning dated 2026-11-20 that announces removal in v17 and points to get_list, get_all or the newer query builder. It starts with the given user or the session user, no tables, no shared records and an empty permission cache.

**Porting notes**

- Do not port this class as the list API; port its permission and filter semantics only where the newer builder agrees.
- Found users are a sales payment summary report and tests.

**Open questions**

- Whether each behaviour here is identical in the newer query builder is not established by this chunk.

**Evidence** [db_query.py L76–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L76-L98) `DatabaseQuery.__init__`

---

<a id="f-model-054"></a>

### F-MODEL-054 · Metadata cached per query object

`data-model` · trigger `called-by:DatabaseQuery.doctype_meta` · applies to all document types queried through the legacy query builder · confidence high

Metadata of each document type involved in a query is read once and kept on the query object. The metadata of the queried type and the list of all tables including link table aliases are derived from that state.

**Evidence** [db_query.py L104–107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L104-L107) `DatabaseQuery.get_meta`; [db_query.py L101–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L101-L102) `DatabaseQuery.doctype_meta`; [db_query.py L110–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L110-L111) `DatabaseQuery.query_tables`

---

<a id="f-model-055"></a>

### F-MODEL-055 · Permission check and argument normalisation of a list query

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

<a id="f-model-056"></a>

### F-MODEL-056 · Filter parsing and query options

`validation` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

Requesting list rows with a field value that is neither a sequence nor a string and has more than one item is refused. String filters are decoded from JSON and all filters are normalised against the queried type. The reference type used for contextual user permissions defaults to the queried type. Passed view settings are decoded from JSON.

**Refused when**

- Fields must be a list or tuple when list rows are requested.

**Evidence** [db_query.py L173–212](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L173-L212) `DatabaseQuery.execute`

---

<a id="f-model-057"></a>

### F-MODEL-057 · Virtual document types delegate listing to their controller

`integration` · trigger `called-by:DatabaseQuery.execute` · applies to virtual document types · confidence high

For a virtual document type no database query is built. The controller get_list receives the parsed arguments. A controller without get_list yields an empty result.

**Edge cases**

- Comment counts, masking and saved settings are left to the controller.

**Evidence** [db_query.py L214–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L214-L230) `DatabaseQuery.execute`

**Tests cited** `TestDBQuery.test_virtual_doctype`

---

<a id="f-model-058"></a>

### F-MODEL-058 · Post-processing of list results

`report` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

A type without table columns returns an empty result. Comment counts are added only when requested and rows are not returned as lists. The list view settings are saved when asked, a plucked column is returned as a flat list, and otherwise non-empty results are masked.

**Edge cases**

- A plucked result returns before the masking step, so this class does not mask it.

**Open questions**

- The tests mention masking of plucked values; whether that path goes through the newer builder instead is not established here.

**Evidence** [db_query.py L232–254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L232-L254) `DatabaseQuery.execute`

**Tests cited** `TestDBQuery.test_pluck_any_field`, `TestDBQuery.test_pluck_name`

---

<a id="f-model-059"></a>

### F-MODEL-059 · Masking of restricted field values in results

`permission` · trigger `called-by:DatabaseQuery.execute` · applies to document types with masked fields · confidence high

Fields marked for masking that the user may not see are masked in the returned rows. Dictionary rows are matched by fieldname. List rows are matched by position, using the alias of a selected expression or the last part of its name.

**Conditions**

- The session user is not Administrator.
- The field is flagged for mask and its permission level is not granted for mask.

**Edge cases**

- A dictionary row key that was renamed by an alias is not matched by fieldname.

**Open questions**

- The list row alias detection tests the lower case text but splits on a lower case separator, so an upper case AS would appear to fail.

**Evidence** [db_query.py L256–279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L256-L279) `DatabaseQuery.mask_fields`; [db_query.py L281–286](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L281-L286) `DatabaseQuery.get_masked_fields`; [meta.py L198–211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L198-L211) `Meta.get_masked_fields`

---

<a id="f-model-060"></a>

### F-MODEL-060 · Assembly and execution of the SQL statement

`report` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

When field permissions remove every requested field the result is empty and no query runs. Conditions are prefixed with where, and distinct is applied to the field list. On postgres a distinct query drops its ordering, and an ordered grouped query is adjusted before running. Rows are returned as dictionaries unless list rows are requested.

**Edge cases**

- Distinct queries on postgres return rows in no defined order.
- The run option is passed to the database layer, so a caller can turn execution off.

**Evidence** [db_query.py L288–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L288-L324) `DatabaseQuery.build_and_run`

---

<a id="f-model-061"></a>

### F-MODEL-061 · Extra columns and table joins of a list query

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

Comment data is selected only for counting, when the table has it and the query is not grouped. A distinct query that lacks the document name gets no comment counts. Child tables are joined on parent type and parent name, and link tables on the link value.

**Steps**

1. Parse and sanitise the fields, find tables, drop missing optional columns, build conditions and apply field permissions.
2. When child names are requested, add the name of each joined table under an alias.

**Evidence** [db_query.py L327–359](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L327-L359) `DatabaseQuery.prepare_args`

**Tests cited** `TestDBQuery.test_comment_count_keeps_distinct`, `TestDBQuery.test_child_table_join`

---

<a id="f-model-062"></a>

### F-MODEL-062 · Combination of conditions, quoting and clause checks

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

All filter and permission conditions are joined with and, user or-filters forming one bracketed group inside them. Plain field names are wrapped in backticks while expressions are left as written. The order by and group by texts are validated before they are appended.

**Evidence** [db_query.py L361–405](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L361-L405) `DatabaseQuery.prepare_args`

---

<a id="f-model-063"></a>

### F-MODEL-063 · Postgres ordering column in grouped queries

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

On postgres a grouped query must select what it orders by. When the ordering column is missing from the field list it is added as a maximum of that column under its own alias, and the ordering refers to the alias.

**Evidence** [db_query.py L407–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L407-L418) `DatabaseQuery.prepare_select_args`; [db_query.py L305–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L305-L308) `DatabaseQuery.build_and_run`

---

<a id="f-model-064"></a>

### F-MODEL-064 · Parsing of requested fields

`report` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A field string is a star, a JSON list or a comma separated list, and empty entries are removed. A dotted name whose first part is a field of the queried type is redirected to the linked or child table. A Link field creates a joined link table and any other such field is treated as a child table.

**Edge cases**

- A dotted name whose first part is not a field, such as a table qualified name, is left unchanged.
- An alias written with a lower case as is preserved.

**Evidence** [db_query.py L420–454](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L420-L454) `DatabaseQuery.parse_args`

**Tests cited** `TestDBQuery.test_link_field_syntax`, `TestDBQuery.test_child_table_field_syntax`

---

<a id="f-model-065"></a>

### F-MODEL-065 · Rejection of subqueries, blocked functions and keywords

`validation` · trigger `called-by:DatabaseQuery.sanitize_fields` · applies to all document types queried through the legacy query builder · confidence high

A field containing a comma, bracket, semicolon or at sign is parsed and refused if it holds a subquery, a blocked function or a blocked keyword. Blocked keywords are select, create, insert, delete, drop, update, case and show. Blocked functions are concat, concat_ws, if, coalesce, connection_id, current_user, database, last_insert_id, session_user, system_user, user, version, global and sleep.

**Steps**

1. Search every bracketed group, at any depth, for a data manipulation token.
2. Check function names, keyword tokens and names not wrapped in backticks, recursing into groups.

**Refused when**

- Use of a subquery or function is restricted.

**Porting notes**

- The subquery check runs only for fields matching the pattern for commas, brackets, semicolons or at signs.

**Evidence** [db_query.py L466–482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L466-L482) `DatabaseQuery.sanitize_fields`; [db_query.py L484–505](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L484-L505) `DatabaseQuery.sanitize_fields._find_subqueries`; [db_query.py L507–528](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L507-L528) `DatabaseQuery.sanitize_fields._check_sql_token`; [db_query.py L530–531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L530-L531) `DatabaseQuery.sanitize_fields._raise_exception`

**Tests cited** `TestDBQuery.test_query_fields_sanitizer`

---

<a id="f-model-066"></a>

### F-MODEL-066 · Refusals based on field text patterns

`validation` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A field that reaches the subquery check and contains an at sign is refused. So is a word followed by a quote or a comma, a field starting with a data statement word, or one containing clause words. In strict mode comment markers and union are also refused.

**Conditions**

- Comment marker and union checks apply only when strict is on, which is the default.

**Refused when**

- Use of a subquery or function is restricted.
- The SQL query is illegal.

**Edge cases**

- Clause words are from, group by, order by, where and join surrounded by spaces.

**Evidence** [db_query.py L533–538](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L533-L538) `DatabaseQuery.sanitize_fields._is_query`; [db_query.py L540–564](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L540-L564) `DatabaseQuery.sanitize_fields`; [db_query.py L63–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L63-L69) `<module>`

---

<a id="f-model-067"></a>

### F-MODEL-067 · Tables implied by qualified field names

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A qualified field adds its table to the query, and each added table requires select or read permission on that document type. Fields using certain SQL functions are not inspected. Link table aliases are resolved and leading group_concat or distinct text is stripped.

**Edge cases**

- The uninspected functions are dayofyear, extract, locate, strpos, count, sum and avg.

**Evidence** [db_query.py L568–602](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L568-L602) `DatabaseQuery.extract_tables`; [db_query.py L604–607](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L604-L607) `DatabaseQuery.append_table`

**Tests cited** `TestDBQuery.test_extract_tables`

---

<a id="f-model-068"></a>

### F-MODEL-068 · Joined link tables with numbered aliases

`permission` · trigger `called-by:DatabaseQuery.parse_args` · applies to all document types queried through the legacy query builder · confidence high

Each distinct pair of link target and link field is joined once. Joining requires permission on the target type, and the alias is the target table name with a running number per type so the same type can be joined twice.

**Evidence** [db_query.py L609–624](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L609-L624) `DatabaseQuery.append_link_table`

**Tests cited** `TestDBQuery.test_ambiguous_linked_tables`

---

<a id="f-model-069"></a>

### F-MODEL-069 · Read permission required for every queried type

`permission` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

The permission asked for is select when the user holds only select permission and read otherwise. It is checked against the parent type given by the caller, or else the queried type, and a failure raises an error. The result is cached per type and the check is skipped when permissions are ignored.

**Refused when**

- The user lacks permission on the document type.

**Edge cases**

- Running the check resets the join type to left join, overriding a caller supplied join.

**Evidence** [db_query.py L626–635](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L626-L635) `DatabaseQuery.check_read_permission`; [db_query.py L637–646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L637-L646) `DatabaseQuery._set_permission_map`

---

<a id="f-model-070"></a>

### F-MODEL-070 · Qualification of bare field names in joins

`report` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

When more than one table is involved, a field without a table prefix is assigned to the main table, except expressions starting with count, avg, sum, extract or dayofyear. Every field is then passed through the name column casting.

**Evidence** [db_query.py L648–659](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L648-L659) `DatabaseQuery.set_field_tables`; [db_query.py L661–664](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L661-L664) `DatabaseQuery.cast_name_fields`

---

<a id="f-model-071"></a>

### F-MODEL-071 · Missing table and missing optional columns

`validation` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

When the table of the queried type does not exist the error is raised, unless schema errors are ignored, in which case there are no columns. Optional system columns absent from the table are dropped from both fields and filters.

**Refused when**

- The table of the document type is missing.

**Evidence** [db_query.py L666–673](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L666-L673) `DatabaseQuery.get_table_columns`; [db_query.py L675–681](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L675-L681) `DatabaseQuery.set_optional_columns`

---

<a id="f-model-072"></a>

### F-MODEL-072 · Sources of query conditions

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

Conditions come from the filters, from the or-filters kept as a separate group, and, unless permissions are ignored, from the permission match conditions of the user. A non-empty permission condition is added in brackets.

**Evidence** [db_query.py L683–693](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L683-L693) `DatabaseQuery.build_conditions`; [db_query.py L695–701](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L695-L701) `DatabaseQuery.build_filter_conditions`

---

<a id="f-model-073"></a>

### F-MODEL-073 · Removal of a disallowed field from the selection

`permission` · trigger `called-by:DatabaseQuery.apply_fieldlevel_read_permissions` · applies to all document types queried through the legacy query builder · confidence high

A refused field is removed from the selection. When rows are returned as lists it is replaced by an empty value so that positions stay the same.

**Edge cases**

- An empty position is selected as NULL in the statement.

**Evidence** [db_query.py L703–707](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L703-L707) `DatabaseQuery.remove_field`

---

<a id="f-model-074"></a>

### F-MODEL-074 · Field level read permission on the selection

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

Unless permissions are ignored, the selection is limited to fields the user may read. A star is expanded into the permitted fields unless it sits inside a function. Numbers and quoted labels pass without a check.

**Steps**

1. Walk the fields from last to first and take the first column name found in each.
2. Skip a field in which no column name is found.

**Edge cases**

- Only the first column of an expression decides the branch taken.

**Evidence** [db_query.py L724–763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L724-L763) `DatabaseQuery.apply_fieldlevel_read_permissions`

**Tests cited** `TestDBQuery.test_permlevel_fields`

---

<a id="f-model-075"></a>

### F-MODEL-075 · Field permission on joined and computed columns

`permission` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A column of another type is refused with a permission error when its table is not part of the query, and removed when the user may not read it on that child or linked type. Optional system columns are always allowed. A function expression without a star is removed if any column it uses is not permitted.

**Refused when**

- A referenced table is not part of the query.

**Edge cases**

- A function expression containing a star is kept.

**Evidence** [db_query.py L765–807](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L765-L807) `DatabaseQuery.apply_fieldlevel_read_permissions`

---

<a id="f-model-076"></a>

### F-MODEL-076 · Filter target and operator extensions

`report` · trigger `called-by:DatabaseQuery.build_filter_conditions` · applies to all document types queried through the legacy query builder · confidence high

Each filter is resolved to a document type, field, operator and value, using operators added by installed apps through hooks. A filter on another type joins its table after a permission check. An operator defined by an app is translated by the field getter that app provides.

**Edge cases**

- A fieldname that already contains an ifnull call is used as the column expression unchanged.

**Porting notes**

- Operator names outside the accepted list are rejected when the filter is parsed.

**Evidence** [db_query.py L817–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L817-L833) `DatabaseQuery.prepare_filter_condition`; [data.py L2400–2425](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2400-L2425) `get_filter`

---

<a id="f-model-077"></a>

### F-MODEL-077 · Membership filters on assignment and like fields

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

The assigned users and liked-by columns hold a list of users as text. Equality and inequality on them are turned into like and not like with the value wrapped in percent signs. The columns name, modified and creation are treated as never empty.

**Edge cases**

- A user id that is contained in another id also matches.

**Evidence** [db_query.py L835–843](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L835-L843) `DatabaseQuery.prepare_filter_condition`

---

<a id="f-model-078"></a>

### F-MODEL-078 · Tree relation filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to tree document types · confidence high

Ancestor and descendant operators are resolved through the left and right positions of the tree, on the link target of the field or on the queried type itself. The matching names replace the value and the operator becomes in or not in. The inclusive descendant form also matches the node itself.

**Steps**

1. Read the positions of the named node, using zero for both when it is not found.
2. Descendants are names positioned inside the node, ascending; ancestors are names enclosing it, descending.
3. An empty result is compared with a list holding one empty string.

**Edge cases**

- An empty filter value leaves both positions blank.

**Evidence** [db_query.py L848–892](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L848-L892) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_of_not_of_descendant_ancestors`

---

<a id="f-model-079"></a>

### F-MODEL-079 · List membership filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

A text value for in or not in is read as a JSON list or single JSON value, and otherwise split on commas. Each item is trimmed and escaped, and an empty list matches only an empty string. Empty-column handling is skipped for an in filter whose values contain no blank.

**Evidence** [db_query.py L894–916](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L894-L916) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_in_not_in_filters`, `TestDBQuery.test_in_filter_json_encoded_values`

---

<a id="f-model-080"></a>

### F-MODEL-080 · Empty value handling and relative periods

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

Check, Float, Int, Currency, Percent and non-nullable fields need no empty value handling, nor do greater-than filters on dates and on creation or modified. The previous, next and timespan operators become a between filter over the computed date range. Ordering comparisons on creation or modified use the value as text without empty value handling.

**Evidence** [db_query.py L921–943](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L921-L943) `DatabaseQuery.prepare_filter_condition`

---

<a id="f-model-081"></a>

### F-MODEL-081 · Between and set or not set filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

A between filter on creation, modified or a Date or Datetime field is turned into two date bounds. The is operator with set means not equal to the empty string, and with not set means equal to it.

**Open questions**

- The between test is written as a substring test against the word between rather than a tuple membership test.
- A between filter on any other field type is handled by the later type branches; the resulting SQL for a two value list is not established here.

**Evidence** [db_query.py L945–972](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L945-L972) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_between_filters`, `TestDBQuery.test_is_set_is_not_set`

---

<a id="f-model-082"></a>

### F-MODEL-082 · Value formatting by field type

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

Date, Datetime and Time values are formatted for the database, with empty fallbacks of 0001-01-01, the minimum date-time and 00:00:00. Like patterns have backslashes and percent signs doubled. Text-like columns compare as text and all other columns as numbers with fallback zero.

**Edge cases**

- A numeric field given a non-numeric string value compares against zero.
- A value for name is used as given, with empty text when missing.

**Evidence** [db_query.py L974–1015](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L974-L1015) `DatabaseQuery.prepare_filter_condition`

---

<a id="f-model-083"></a>

### F-MODEL-083 · Column references and value escaping

`validation` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

A value that refers to another column is written as a quoted column of the same table and gets no empty value handling. All other text values are escaped before they enter the statement, except the date bounds already built for between.

**Evidence** [db_query.py L1017–1024](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1017-L1024) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_field_comparison`, `TestDBQuery.test_filter_sanitizer`

---

<a id="f-model-084"></a>

### F-MODEL-084 · Comparison with missing values

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types queried through the legacy query builder · confidence high

The column is compared directly when empty handling is off or unnecessary, when a non-empty value is matched with equals or like, or when the column is already wrapped. Otherwise a missing value is replaced by the type fallback, with equality to the fallback written as null or equal. Like becomes ilike on postgres in the direct form.

**Edge cases**

- Inequality against the fallback excludes rows with a missing value.

**Evidence** [db_query.py L1026–1046](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1026-L1046) `DatabaseQuery.prepare_filter_condition`

**Tests cited** `TestDBQuery.test_ifnull_none`, `TestDBQuery.test_ifnull_fallback_types`

---

<a id="f-model-085"></a>

### F-MODEL-085 · Access through sharing only

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

A non-child type on which the user has neither select nor read, and no applicable user permission, is limited to documents shared with the user. If nothing is shared the query is refused.

**Conditions**

- The type is not a child table, and permissions are not ignored.

**Refused when**

- The user has no permission to read the document type.

**Edge cases**

- The share condition is added to the query conditions and not to the returned condition string, so a direct caller of the match conditions does not receive it.

**Evidence** [db_query.py L1059–1072](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1059-L1072) `DatabaseQuery.build_match_conditions`

**Tests cited** `TestDBQuery.test_build_match_conditions`

---

<a id="f-model-086"></a>

### F-MODEL-086 · Owner restriction or user permission restriction

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

When read or select is granted only to the creator, rows are limited to those owned by the user and user permissions are not added. Otherwise user permissions are applied if the user has read or select. Shared documents are fetched whenever such a restriction was added.

**Evidence** [db_query.py L1074–1094](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1074-L1094) `DatabaseQuery.build_match_conditions`

**Tests cited** `TestDBQuery.test_build_match_conditions`

---

<a id="f-model-087"></a>

### F-MODEL-087 · Combination of permission conditions

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

Alternative match conditions are combined with or, then permission hook conditions are added with and. Documents shared with the user are allowed as a further alternative on top of the result. When a condition string is not requested only the match filters are returned.

**Edge cases**

- When there are no other conditions, shared names are not added as an alternative, so they do not narrow the result.

**Evidence** [db_query.py L1096–1113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1096-L1113) `DatabaseQuery.build_match_conditions`; [db_query.py L1115–1119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1115-L1119) `DatabaseQuery.get_share_condition`

---

<a id="f-model-088"></a>

### F-MODEL-088 · User permissions on link fields and the document itself

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

For every link field that honours user permissions, and for the document name, rows are limited to the permitted records of that target. Restrictions from different fields are combined with and. Unless strict user permissions are enabled, an empty link value also passes.

**Steps**

1. Take permission records without an applicable type.
2. For the name column with a reference type, take records applicable to that reference type.
3. Otherwise take records applicable to the queried type.
4. Add no restriction for a field when no record applies.

**Settings**

- apply_strict_user_permissions

**Evidence** [db_query.py L1122–1178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1122-L1178) `DatabaseQuery.add_user_permissions`

**Tests cited** `TestDBQuery.test_nested_permission`

---

<a id="f-model-089"></a>

### F-MODEL-089 · Additional conditions from apps and server scripts

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types queried through the legacy query builder · confidence high

Functions registered for the document type or for all types under the permission query hook each may return a condition, as SQL text or a query builder term that is rendered. A permission query server script for the type adds one more. All conditions are joined with and.

**Settings**

- permission_query_conditions hook

**Edge cases**

- The hooks receive the user and the document type.

**Evidence** [db_query.py L1181–1208](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1181-L1208) `DatabaseQuery.get_permission_query_conditions`; [db_query.py L1210–1212](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1210-L1212) `DatabaseQuery._render_permission_criterion`

**Tests cited** `TestDBQuery.test_permission_query_condition`, `TestDBQuery.test_permission_query_condition_supports_pypika`

---

<a id="f-model-090"></a>

### F-MODEL-090 · Default sort order of a list

`defaulting` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

A caller supplied order is used as written. When the default is kept, no order is added to a single count, min, max, sum or avg field without grouping; otherwise the sort fields of the document type are used, creation descending when none is configured. An empty order given by the caller results in no order, except for a multi-field sort configuration.

**Edge cases**

- With a comma separated sort configuration the configured order is applied even if the caller passed an empty order.

**Evidence** [db_query.py L1215–1252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1215-L1252) `DatabaseQuery.set_order_by`

---

<a id="f-model-091"></a>

### F-MODEL-091 · Validation of order by and group by

`validation` · trigger `called-by:DatabaseQuery.prepare_args` · applies to all document types queried through the legacy query builder · confidence high

The text must contain only simple characters and no subquery, union or intersect, ignoring quoted table names. A qualified column must belong to a table of the query. A set of blocked functions, including sleep, benchmark, substr and load_file, may not be used.

**Refused when**

- The SQL query is illegal.
- Subqueries cannot be used here.
- At least one column of the table must be selected to sort or group by it.
- A blocked function is used in order by or group by.

**Edge cases**

- The other blocked functions are extractvalue, database, user, current_user, version, substring, updatexml, session_user and system_user.

**Evidence** [db_query.py L1256–1308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1256-L1308) `DatabaseQuery.validate_order_by_and_group_by`

**Tests cited** `TestDBQuery.test_order_by_group_by_sanitizer`

---

<a id="f-model-092"></a>

### F-MODEL-092 · Paging clause

`report` · trigger `called-by:DatabaseQuery.build_and_run` · applies to all document types queried through the legacy query builder · confidence high

A limit and offset are added only when a page length is set. Without it the offset is not applied and all rows are returned.

**Evidence** [db_query.py L1310–1314](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1310-L1314) `DatabaseQuery.add_limit`

---

<a id="f-model-093"></a>

### F-MODEL-093 · Comment count of listed documents

`report` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

The stored comment data is removed from each row and replaced by a count of the comment entries, zero when there is none. Rows that cannot be tied to one document are skipped. A query counts as carrying the document name when it selects a star or the name, aliased or not.

**Evidence** [db_query.py L1316–1324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1316-L1324) `DatabaseQuery.add_comment_count`; [db_query.py L1326–1332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1326-L1332) `DatabaseQuery.selects_own_name`

**Tests cited** `TestDBQuery.test_comment_count_skips_self_link_name`, `TestDBQuery.test_comments_blob_not_readable`

---

<a id="f-model-094"></a>

### F-MODEL-094 · Saving list view settings after a query

`state` · trigger `called-by:DatabaseQuery.execute` · applies to all document types queried through the legacy query builder · confidence high

When the caller asks to save settings, the stored settings of the user for the type are merged with any passed settings. The requested fields are stored when field saving is requested. Nothing is written when there is nothing to change.

**Edge cases**

- The update writes to the cache; this function does not write the database row.

**Evidence** [db_query.py L1334–1348](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1334-L1348) `DatabaseQuery.update_user_settings`; [user_settings.py L30–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/user_settings.py#L30-L43) `update_user_settings`

---

<a id="f-model-095"></a>

### F-MODEL-095 · Casting of the name column on postgres

`integration` · trigger `called-by:cast_name` · applies to all document types on postgres · confidence high

On other databases the expression is unchanged. On postgres the name column is cast to varchar, inside locate, strpos, ifnull or coalesce where present, and otherwise wherever a table qualified name column appears. Expressions that already cast are left alone.

**Evidence** [db_query.py L1365–1379](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1365-L1379) `cast_name`; [db_query.py L58–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L58-L61) `<module>`

**Tests cited** `TestDBQuery.test_cast_name`

---

<a id="f-model-096"></a>

### F-MODEL-096 · Sort text for link search

`defaulting` · trigger `called-by:get_order_by` · applies to all document types · confidence high

The configured sort field and order of a document type give the order text, with creation descending as the fallback. A comma separated configuration is used item by item. The link search puts usage frequency before it and the name after it.

**Evidence** [db_query.py L1383–1403](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1383-L1403) `get_order_by`; [search.py L298–301](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L298-L301) `search_widget`

---

<a id="f-model-097"></a>

### F-MODEL-097 · Presence of an applicable user permission

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types · confidence high

A user has an applicable user permission for a type when any record for it has no restriction to a referring type, or is restricted to the reference type of the query.

**Evidence** [db_query.py L1406–1414](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1406-L1414) `has_any_user_permission_for_doctype`

---

<a id="f-model-098"></a>

### F-MODEL-098 · Bounds of a between filter

`report` · trigger `called-by:get_between_date_filter` · applies to all document types · confidence high

Missing bounds default to the current date. The field type defaults to Datetime, where a date only lower bound starts the day and a date only upper bound ends it at the last moment of the day. Other field types use plain dates.

**Edge cases**

- A bound that already carries a time is not changed.

**Porting notes**

- The newer query builder imports the same helper.

**Formula**

bounds = first value or today, second value or today

**Evidence** [db_query.py L1428–1450](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1428-L1450) `get_between_date_filter`; [data.py L2266–2277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2266-L2277) `convert_type_for_between_filters`

**Tests cited** `TestDBQuery.test_between_filters_date_bounds`, `TestDBQuery.test_between_filters`

---

<a id="f-model-099"></a>

### F-MODEL-099 · Translation of app defined filter operators

`integration` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types · confidence high

The operator configuration names a function that returns the replacement field description. When that description asks for a query value, the value of the option matching the given value is substituted.

**Settings**

- filters_config hook

**Porting notes**

- The newer query builder imports the same helper.

**Evidence** [db_query.py L1453–1461](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1453-L1461) `get_additional_filter_field`; [boot.py L519–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/boot.py#L519-L525) `get_additional_filters_from_hooks`

---

<a id="f-model-100"></a>

### F-MODEL-100 · Relative period filters

`report` · trigger `called-by:DatabaseQuery.prepare_filter_condition` · applies to all document types · confidence high

For previous and next, the values 1 week, 1 month, 3 months, 6 months and 1 year map to week, month, quarter, 6 months and year, prefixed with last or next. A timespan value is used as given. The result is the corresponding date range.

**Refused when**

- An unknown period value has no mapping and fails.

**Porting notes**

- The newer query builder imports the same helper.

**Evidence** [db_query.py L1464–1482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1464-L1482) `get_date_range`

---

<a id="f-model-101"></a>

### F-MODEL-101 · When rows are limited to their creator

`permission` · trigger `called-by:DatabaseQuery.build_match_conditions` · applies to all document types · confidence high

The creator restriction applies when the type has creator-only rules for the user and neither select nor read is granted without that condition.

**Edge cases**

- The helper returns no value rather than false when it does not apply.

**Porting notes**

- File attachment permission code uses the same test.

**Evidence** [db_query.py L1486–1502](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1486-L1502) `requires_owner_constraint`; [permissions.py L325–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L325-L342) `get_role_permissions`

---

<a id="f-model-102"></a>

### F-MODEL-102 · Text helpers for table and field expressions

`naming` · trigger `called-by:DatabaseQuery.apply_fieldlevel_read_permissions` · applies to all document types · confidence high

A table name not starting with a backtick is wrapped in backticks. A substring counts as inside a function when it lies between the first opening and closing bracket. A plain field has none of the special characters, and alias stripping recognises only the as form.

**Edge cases**

- Alias stripping detects the separator without regard to case but splits only on the lower case form.

**Porting notes**

- No caller was found in the Python sources for the plain field and alias helpers.

**Evidence** [db_query.py L1505–1508](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1505-L1508) `wrap_grave_quotes`; [db_query.py L1518–1522](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1518-L1522) `in_function`; [db_query.py L1511–1515](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1511-L1515) `is_plain_field`; [db_query.py L1525–1529](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1525-L1529) `strip_alias`

---

<a id="f-model-103"></a>

### F-MODEL-103 · Field types that may be translated

`validation` · trigger `validate` · applies to all document types · confidence high

Only fields of type Data, Select, Text, Small Text and Text Editor support translation. Field, custom field and form customisation checks use this list.

**Evidence** [docfield.py L9–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docfield.py#L9-L10) `supports_translation`

---

<a id="f-model-104"></a>

### F-MODEL-104 · Docstatus values and tests

`state` · trigger `called-by:DocStatus` · applies to all submittable document types · confidence high

A document status is an integer with three values, draft as 0, submitted as 1 and cancelled as 2. Helpers test for each state, and older static accessors return the same constants.

**Evidence** [docstatus.py L30–32](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L30-L32) `<module>`; [docstatus.py L6–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L6-L13) `DocStatus.is_draft`; [docstatus.py L17–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/docstatus.py#L17-L27) `DocStatus.draft`

---

<a id="f-model-105"></a>

### F-MODEL-105 · Controller class per site

`data-model` · trigger `called-by:get_controller` · applies to all document types · confidence high

The controller class of a document type is resolved once per site and cached.

**Evidence** [document.py L132–136](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L132-L136) `get_controller`

---

<a id="f-model-106"></a>

### F-MODEL-106 · Resolution of the controller class

`data-model` · trigger `called-by:get_controller` · applies to all document types · confidence high

A custom document type uses the generic document class, or the nested set class when it is a tree. Other types load the class named after the type, without spaces and hyphens, from their module, the module being Core for the DocType family. The class must exist and derive from the generic document class.

**Refused when**

- The controller class does not exist in the module.
- The controller class is not a subclass of the document class.

**Evidence** [document.py L142–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L142-L181) `import_controller`

**Tests cited** `TestDocument.test_get_extended_class_with_no_extensions`

---

<a id="f-model-107"></a>

### F-MODEL-107 · Replacing a controller through hooks

`integration` · trigger `called-by:import_controller` · applies to all document types · confidence high

Apps may override the controller of a type, and the last registered override wins. The override must be a subclass of the original class, otherwise loading is refused.

**Settings**

- override_doctype_class hook

**Refused when**

- The override class is not a subclass of the original class.

**Evidence** [document.py L151–168](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L151-L168) `import_controller`

**Tests cited** `TestHooks.test_override_doctype_class`

---

<a id="f-model-108"></a>

### F-MODEL-108 · Extending a controller with mixins

`integration` · trigger `called-by:import_controller` · applies to all document types · confidence high

Apps may add extension classes to a controller. They are combined with the controller class so that later registered extensions take priority over earlier ones and all take priority over the base class. A path that cannot be loaded raises an import error.

**Settings**

- extend_doctype_class hook

**Refused when**

- An extension class cannot be retrieved from its path.

**Evidence** [document.py L231–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L231-L249) `_get_extended_class`; [document.py L254–272](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L254-L272) `_create_extended_class`

**Tests cited** `TestDocument.test_get_extended_class_with_extensions`, `TestDocument.test_extension_overrides_todo_method`

---

<a id="f-model-109"></a>

### F-MODEL-109 · Copying extended documents between processes

`data-model` · trigger `called-by:_create_extended_class` · applies to extended document types · confidence high

Extended classes are created at run time, so their instances are serialised as the list of base classes plus the state, and the class is rebuilt when loaded.

**Evidence** [document.py L109–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L109-L115) `_reduce_extended_instance`; [document.py L118–121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L118-L121) `_reconstruct_extended_instance`

**Tests cited** `TestDocument.test_extended_class_is_pickleable`

---

<a id="f-model-110"></a>

### F-MODEL-110 · Virtual child tables computed on access

`data-model` · trigger `called-by:import_controller` · applies to document types with virtual table fields · confidence high

Each virtual table field of a type gets a computed property, set up once per class. On first access it takes the existing property of the controller, else evaluates the field options expression, else an empty list. The value is stored on the document.

**Conditions**

- The type is not one of the DocType family.

**Evidence** [document.py L185–194](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L185-L194) `_update_computed_ct_props`; [document.py L198–217](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L198-L217) `_update_computed_ct_prop`; [document.py L201–215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L201-L215) `_update_computed_ct_prop.computed_ct_prop`

---

<a id="f-model-111"></a>

### F-MODEL-111 · Optional method argument of event handlers

`integration` · trigger `called-by:_accepts_method_argument` · applies to all document types · confidence high

A hooked event handler receives the event name only if its signature takes variable positional arguments or more than one positional parameter. Otherwise it is called with the document and keyword arguments only, provided no extra positional arguments exist.

**Evidence** [document.py L282–293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L282-L293) `_accepts_method_argument`; [document.py L1983–1987](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1983-L1987) `Document.hook.compose.runner`

**Tests cited** `TestDocEventHandlerDispatch.test_doc_method_default_handler_called_with_method`

---

<a id="f-model-112"></a>

### F-MODEL-112 · Ways of obtaining a document

`data-model` · trigger `called-by:get_doc` · applies to all document types · confidence high

A document can be requested by type and optional name, or built from a dictionary or keyword values that must contain the type. Any other first argument is refused. A name omitted for a type means its single document.

**Refused when**

- The first non-keyword argument is not a string or dictionary.
- The doctype key is missing from the dictionary.
- No controller is available for a type requested by name.
- No controller is available for the type in the dictionary.

**Evidence** [document.py L333–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L333-L364) `get_doc`; [document.py L368–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L368-L374) `get_doc_str`; [document.py L383–389](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L383-L389) `get_doc_from_dict`; [document.py L377–379](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L377-L379) `get_doc_from_mapping_proxy`

---

<a id="f-model-113"></a>

### F-MODEL-113 · Lazy loading and optional permission check

`permission` · trigger `called-by:get_lazy_doc` · applies to all document types · confidence high

A lazy document can be requested for any type except DocType, which is loaded in full with a warning. A requested permission is checked after loading, using read when the request is merely truthy. No permission check happens unless requested.

**Refused when**

- The user lacks the requested permission.
- No controller is available for the type.

**Edge cases**

- Attaching a file to a saved document checks write permission through this path.

**Evidence** [document.py L395–402](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L395-L402) `get_lazy_doc`; [document.py L413–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L413-L418) `get_doc_permission_check`

**Tests cited** `TestLazyDocument.test_lazy_documents`

---

<a id="f-model-114"></a>

### F-MODEL-114 · Deprecated base initialiser

`integration` · trigger `called-by:_DocumentBase.__init__` · applies to all document types · confidence high

Controllers that call the old parent initialiser with a dictionary still work but get a deprecation warning dated 2026-10-19 with removal in v17.

**Evidence** [document.py L423–431](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L423-L431) `_DocumentBase.__init__`

---

<a id="f-model-115"></a>

### F-MODEL-115 · Constructing a document from the database or from values

`data-model` · trigger `called-by:get_doc` · applies to all document types · confidence high

With a type name, the document is loaded from the database, the name defaulting to the type for single documents, and the row can be locked for update. With a dictionary or keywords it is filled without loading and child tables and valid columns are initialised. Other arguments are refused.

**Refused when**

- The constructor arguments are illegal.

**Evidence** [document.py L457–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L457-L481) `Document.__init__`

---

<a id="f-model-116"></a>

### F-MODEL-116 · Filling a document from a dictionary

`data-model` · trigger `called-by:Document.__init__` · applies to all document types · confidence high

The type is taken from the dictionary when present, the values are applied, the list of values not to update when missing is reset, and the controller setup method runs if defined.

**Evidence** [document.py L485–492](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L485-L492) `Document.init_from_dict`

---

<a id="f-model-117"></a>

### F-MODEL-117 · Document lock with expiry

`state` · trigger `called-by:Document.check_if_locked` · applies to all document types · confidence high

A document is locked when a lock file for it exists and is not older than three hours. A user may force an unlock after 30 minutes.

**Formula**

locked = lock file exists and age in seconds not above 3 * 60 * 60

**Evidence** [document.py L495–503](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L495-L503) `Document.is_locked`; [document.py L275–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L275-L276) `<module>`; [document.py L782–792](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L782-L792) `Document.check_if_locked`

---

<a id="f-model-118"></a>

### F-MODEL-118 · Load a Single document from stored values or defaults

`data-model` · trigger `called-by: Document.load_from_db (document fetch or reload)` · applies to Single document types other than DocType · confidence high

When a Single document (a type with one record, `issingle`) is loaded, its stored field values are read from the singles store, taking a row lock when the `for_update` flag is set. If nothing is stored yet, a fresh default document is built with `frappe.new_doc`, its name is set to the document type name and the unsaved marker `__islocal` is removed. The values are applied to the object, the valid columns are initialised and numeric fields are coerced to their numeric types. A missing Single is therefore never a not-found error.

**Conditions**

- The document type is not DocType and its metadata says `issingle`.

**Evidence** [document.py L509–521](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L509-L521) `Document.load_from_db`

---

<a id="f-model-119"></a>

### F-MODEL-119 · Load a normal document row and refuse a missing one

`data-model` · trigger `called-by: Document.load_from_db (document fetch or reload)` · applies to all non-Single documents · confidence high

For a non-Single document, the parent row is read by name and children are not processed yet (flag `ignore_children`). If the type is not DocType and the name is a string or integer, a direct select of all columns of the row with that `name` is run, with a `FOR UPDATE` row lock when the `for_update` flag is set and the database is not sqlite. In every other case (the DocType type, or a name that is a filter rather than a string or integer) the generic value query is used with all fields and the same `for_update` flag. If no row is found the load is refused.

**Steps**

1. Set `ignore_children`.
2. Read the row by the fast query or the generic query.
3. Refuse if empty, otherwise apply the row to the object.
4. Remove `ignore_children`.

**Refused when**

- No row matches the name: a does-not-exist error naming the document type and name is raised.

**Evidence** [document.py L511–554](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L511-L554) `Document.load_from_db`

---

<a id="f-model-120"></a>

### F-MODEL-120 · Load child tables and re-run setup after a document load

`data-model` · trigger `called-by: Document.load_from_db; api: Document.reload` · applies to all documents · confidence high

After the parent values are loaded, every table field is filled from the database and, if the controller defines a `__setup__` hook, that hook is run again so that it can depend on child rows. `reload` performs exactly this whole load again on the same object, replacing its field values and child rows.

**Evidence** [document.py L556–562](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L556-L562) `Document.load_from_db`; [document.py L640–642](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L640-L642) `Document.reload`

---
