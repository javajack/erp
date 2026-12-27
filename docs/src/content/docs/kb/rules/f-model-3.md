---
title: "F-MODEL: rules 249 to 372"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-249"></a>

### F-MODEL-249 · Appending a child row and numbering rows

`data-model` · trigger `called-by: controller, mapping and client data loading` · applies to all documents · confidence high

Appending adds a row (an empty one if no value) to a table. At the end (position -1) it keeps an existing non-zero `idx`, otherwise it is numbered with the new row count; inserted at a specific position, all rows are renumbered from 1. The row holds a weak reference to its parent. `extend` appends each item of an iterable.

**Refused when**

- `extend` is given something that is not iterable: a value error.

**Evidence** [document.py L2498–2522](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2498-L2522) `Document.append`; [document.py L2542–2548](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2542-L2548) `Document.extend`

---

<a id="f-model-250"></a>

### F-MODEL-250 · Removing a child row

`data-model` · trigger `called-by: controller code (remove)` · applies to all documents · confidence high

A row that has a `parentfield` is removed from that table and the remaining rows are renumbered from 1; a row without one is ignored. The database row is deleted only at the next save.

**Edge cases**

- A row that names a `parentfield` but is not in that table makes the removal fail.

**Evidence** [document.py L2554–2559](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2554-L2559) `Document.remove`

---

<a id="f-model-251"></a>

### F-MODEL-251 · Building a child row object

`data-model` · trigger `called-by: Document.append` · applies to all documents · confidence high

A dictionary value becomes a document of the table's child type using that type's controller, with no child tables of its own; a ready document object is used as is. The row's parent, parent type and table field are set from this document, a missing status becomes draft, and a row without a name is marked new and given a random temporary name of 10 characters.

**Refused when**

- The key is not a table field and the value is not a document: an attribute error.

**Edge cases**

- The dictionary passed in is changed: its `doctype` is set.
- A row that already carries a name is not marked new, so the next save updates by that name and does not insert it if no such stored row exists.

**Evidence** [document.py L2562–2588](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2562-L2588) `Document._init_child`; [document.py L2959–2961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2959-L2961) `Document.db_update`

---

<a id="f-model-252"></a>

### F-MODEL-252 · Which table fields a document has

`data-model` · trigger `called-by: document loading, saving and value assignment` · applies to all documents · confidence high

Which table fields a document has is fixed by code for the `DocType` family: a DocType definition has the tables `fields` (DocField), `permissions` (DocPerm), `actions` (DocType Action), `links` (DocType Link) and `states` (DocType State), and those five row types have none. Every other type takes its tables from its metadata, so child rows of ordinary types have no tables of their own. Lists that exclude computed tables, or optionally include them, are used by different steps.

**Evidence** [document.py L2592–2598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2592-L2598) `Document._table_fieldnames`; [document.py L2602–2605](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2602-L2605) `Document._non_computed_table_fieldnames`; [document.py L2613–2620](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2613-L2620) `Document._get_table_fields`; [document.py L93–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L93-L106) `<module>`; [document.py L2572–2573](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2572-L2573) `Document._init_child`

---

<a id="f-model-253"></a>

### F-MODEL-253 · Virtual field formulas are evaluated in a restricted sandbox

`calculation` · trigger `called-by: value serialisation of virtual fields` · applies to all documents · confidence high

A virtual field's formula is evaluated as a restricted expression with the document available as `doc`.

**Evidence** [document.py L2623–2629](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2623-L2629) `Document._evaluate_virtual_field_options`

---

<a id="f-model-254"></a>

### F-MODEL-254 · Which fields are written when a document is serialised

`data-model` · trigger `called-by: db_insert, db_update, as_dict, update_single, field validations (get_valid_dict)` · applies to all documents · confidence high

The serialised values of a document cover exactly the type's valid fields. A truthy value of a field marked as masked (flag `masked_fieldnames`) is passed through unchanged so the placeholder is not cast to zero. When `sanitize` is false, a None value is copied as None without any coercion.

**Evidence** [document.py L2639–2652](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2639-L2652) `Document.get_valid_dict`; [document.py L2637–2637](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2637-L2637) `Document.get_valid_dict`

---

<a id="f-model-255"></a>

### F-MODEL-255 · Virtual fields in serialised values

`calculation` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

When `sanitize` is off and no value is stored, a virtual field is given as None and nothing is computed ([F-MODEL-254](/kb/rules/f-model-3/#f-model-254)). In all other cases a virtual field is left out when the caller asks to ignore virtual fields or the user is not permitted to see it. Otherwise its value comes from a controller property of the same name if one exists, else from evaluating the formula in the field options, else from the stored attribute.

**Evidence** [document.py L2654–2666](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2654-L2666) `Document.get_valid_dict`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="f-model-256"></a>

### F-MODEL-256 · Value coercion by field type when serialising

`defaulting` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

Values are coerced by field type: Check becomes 1 or 0; a non-integer Int is converted to an integer (empty becomes 0); a dictionary in a JSON field is encoded compactly; a non-decimal Float, Currency or Percent value is converted to a decimal (empty becomes 0); a non-string, non-None Read Only value becomes a string. A list in a non-table field is refused.

**Refused when**

- A non-table field holds a list: refused, naming the field.

**Evidence** [document.py L2668–2685](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2668-L2685) `Document.get_valid_dict`; [__init__.py L45–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L45-L45) `<module>`

---

<a id="f-model-257"></a>

### F-MODEL-257 · Blank values stored as null, date strings and not-null defaults

`defaulting` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

An empty string in a Datetime, Date or Time field, or a blank (whitespace only) value in a unique field, becomes None. On sqlite, when dates are to be returned as strings, a string in a Datetime or Date field is parsed first, and date and time values are then turned into strings. With `ignore_nulls`, None values of non-virtual fields are omitted. A remaining None in a non-nullable field is replaced by the field default, or else by the empty value for its type.

**Edge cases**

- The blank-to-null and date-string steps apply only to values not already handled by the type coercions, so a unique Check, Int, JSON dictionary, decimal or Read Only field is not turned into None for being blank after coercion.

**Evidence** [document.py L2687–2716](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2687-L2716) `Document.get_valid_dict`; [defaults.py L10–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/defaults.py#L10-L30) `get_not_null_defaults`; [__init__.py L46–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L46-L46) `<module>`

---

<a id="f-model-258"></a>

### F-MODEL-258 · Child tables and standard columns are initialised

`defaulting` · trigger `called-by: document construction and Single loading` · applies to all documents · confidence high

Every non-computed table field that is unset becomes an empty list. A missing document status becomes draft, a missing `idx` becomes 0, and every valid column not yet present is created with value None.

**Evidence** [document.py L2724–2731](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2724-L2731) `Document.init_child_tables`; [document.py L2736–2744](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2736-L2744) `Document.init_valid_columns`

---

<a id="f-model-259"></a>

### F-MODEL-259 · Columns of a document type are cached per request

`data-model` · trigger `called-by: Document.init_valid_columns` · applies to all documents · confidence high

The column list of a type is cached for the request. For DocType and its row types it is read from the actual database table; for all others it comes from the metadata.

**Evidence** [document.py L2747–2759](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2747-L2759) `Document.get_valid_columns`

---

<a id="f-model-260"></a>

### F-MODEL-260 · Unsaved marker decides whether a document is new

`state` · trigger `called-by: all save logic` · applies to all documents · confidence high

A document is treated as new, not yet stored, exactly when its `__islocal` marker is truthy; otherwise it is treated as already saved.

**Evidence** [document.py L2761–2762](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2761-L2762) `Document.is_new`

---

<a id="f-model-261"></a>

### F-MODEL-261 · Document status is always one of the status values with draft default

`state` · trigger `called-by: any read or write of docstatus` · applies to all documents · confidence high

Reading or assigning the document status converts the value to the status type; a missing or empty value means 0 (draft). The conversion does not reject numbers other than the three known ones.

**Evidence** [document.py L2765–2779](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2765-L2779) `Document.docstatus`

---

<a id="f-model-262"></a>

### F-MODEL-262 · Dictionary form of a document

`data-model` · trigger `called-by: responses, comparisons, copying (as_dict, as_json)` · applies to all documents · confidence high

The dictionary form holds the valid field values, the `doctype` and each table field as a list of row dictionaries (computed tables can be excluded at the top level). Options remove the standard default fields, remove the parent linkage fields, or omit private properties. Otherwise non-empty `_user_tags`, `__islocal`, `__onload`, `_liked_by`, `__run_link_triggers` and `__unsaved` are added. `as_json` encodes this form.

**Evidence** [document.py L2791–2832](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2791-L2832) `Document.as_dict`; [document.py L2834–2835](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2834-L2835) `Document.as_json`

---

<a id="f-model-263"></a>

### F-MODEL-263 · Looking up table fields and child types

`data-model` · trigger `called-by: mapping and child handling` · applies to all documents · confidence high

The child type of a table field is looked up by field name, and the reverse lookup returns the first table field whose child type matches, or nothing.

**Evidence** [document.py L2837–2838](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2837-L2838) `Document.get_table_field_doctype`; [document.py L2841–2848](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2841-L2848) `Document.get_parentfield_of_doctype`

---

<a id="f-model-264"></a>

### F-MODEL-264 · Name and owner are assigned before an insert

`naming` · trigger `called-by: db_insert, bulk child insert` · applies to all documents · confidence high

A row without a name is named by the naming engine; a row without a creation time gets creation and modification set to now and owner and last modifier set to the session user.

**Evidence** [document.py L2859–2865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2859-L2865) `Document._set_name_and_owner_for_insert`

---

<a id="f-model-265"></a>

### F-MODEL-265 · Inserting a row and handling ignored duplicates per database

`data-model` · trigger `called-by: Document.insert, child inserts, db_update of new rows` · applies to all documents · confidence high

The insert writes the serialised non-virtual values (null values omitted only for DocType and its row types). On postgres, when duplicates are to be ignored or names are random hashes and fewer than 5 retries have happened, the statement skips conflicts: only on `name` for hash naming, otherwise on any unique index. On sqlite with `ignore_if_duplicate`, conflicts on `name` are skipped. After a successful insert the document is marked saved.

**Edge cases**

- A row skipped by the conflict clause still counts as inserted: the document is marked saved.

**Evidence** [document.py L2875–2917](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2875-L2917) `Document.db_insert`; [document.py L2956–2956](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2956-L2956) `Document.db_insert`

---

<a id="f-model-266"></a>

### F-MODEL-266 · Duplicate key errors on insert

`validation` · trigger `called-by: Document.db_insert` · applies to all documents · confidence high

A primary-key collision with hash naming leads to a new name and another try. Otherwise it is reported as a duplicate name unless `ignore_if_duplicate` is set. A unique-index violation is likewise ignored if requested; on sqlite, if a record with this name exists it is reported as a duplicate name, else as a uniqueness violation. A postgres hash insert that returns no name is treated as a collision. Other errors propagate.

**Refused when**

- Primary key already used: a duplicate-entry error saying the record exists.
- Unique index violated by an existing name on sqlite: a duplicate-entry error.
- Other unique violation: a unique-validation error.

**Evidence** [document.py L2918–2954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2918-L2954) `Document.db_insert`

---

<a id="f-model-267"></a>

### F-MODEL-267 · Hash name collisions are retried a limited number of times

`naming` · trigger `called-by: Document.db_insert` · applies to all documents · confidence high

Each collision increments a retry counter; on reaching 5 the error is raised, otherwise the name is cleared and the insert repeated.

**Refused when**

- The fifth collision: the failure is raised.

**Edge cases**

- On postgres, when the fifth collision is detected from a missing returned name (no error is being handled at that point), what surfaces is a generic runtime failure and not the database error.

**Evidence** [document.py L2852–2856](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2852-L2856) `Document._handle_hash_conflict`; [document.py L2918–2922](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2918-L2922) `Document.db_insert`

---

<a id="f-model-268"></a>

### F-MODEL-268 · Updating a stored row

`data-model` · trigger `called-by: Document._save, child synchronisation` · applies to all documents · confidence high

A new or unnamed row is inserted instead. Otherwise all serialised non-virtual values except `name` (so that a changed letter case is not written) are updated for the row with that name; a missing row is not detected.

**Evidence** [document.py L2959–2982](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2959-L2982) `Document.db_update`

---

<a id="f-model-269"></a>

### F-MODEL-269 · Too-long and non-unique values on update

`validation` · trigger `called-by: Document.db_update` · applies to all documents · confidence high

A database data-too-long error naming a column is turned into a message about the field's label suggesting a shorter value or a Long Text field. A unique-index violation raises the uniqueness error; other errors propagate. A too-long error whose column cannot be parsed, and that is not a unique violation, propagates too.

**Refused when**

- A value exceeds its column: refused naming the field.
- A unique index is violated: a unique-validation error.

**Evidence** [document.py L2984–3001](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2984-L3001) `Document.db_update`

---

<a id="f-model-270"></a>

### F-MODEL-270 · Unique violation message

`validation` · trigger `called-by: db_insert, db_update` · applies to all documents · confidence high

On mariadb the key name is taken from the error text, translated to its column through the table's unique indexes (kept as is when not found), and a message says the field label (or name) must be unique. On every database a unique-validation error is raised.

**Refused when**

- Unique constraint violated: the unique-validation error.

**Evidence** [document.py L3012–3027](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3012-L3027) `Document.show_unique_validation_message`; [document.py L3042–3055](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3042-L3055) `Document.get_field_name_by_key_name`; [document.py L3066–3068](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3066-L3068) `Document.get_label_from_fieldname`

---

<a id="f-model-271"></a>

### F-MODEL-271 · Raw update of parent and all rows

`data-model` · trigger `called-by: controller code (db_update_all)` · applies to all documents · confidence high

Updates the parent row and every row of every non-computed child table directly, without validation, events or deletion of removed rows. Lazily loaded documents only update tables that were actually loaded.

**Evidence** [document.py L3006–3009](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3006-L3009) `Document.db_update_all`; [document.py L4009–4015](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4009-L4015) `LazyDocument.db_update_all`

---

<a id="f-model-272"></a>

### F-MODEL-272 · Touching the modification time

`data-model` · trigger `called-by: controller code (update_modified)` · applies to all documents · confidence high

Sets `modified` to now on the object and stores only that value, in the singles store for Single types or on the row otherwise; the last modifier is left unchanged.

**Evidence** [document.py L3072–3076](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3072-L3076) `Document.update_modified`

---

<a id="f-model-273"></a>

### F-MODEL-273 · Numeric coercion of loaded Single values

`defaulting` · trigger `called-by: Document.load_from_db for Single types; called-by: the new-document builder (create_new)` · applies to all documents · confidence high

Numeric values are normalised on a document object: Check fields are always converted to integers (so an empty one becomes 0), while other numeric values are converted only when present: Int to integer, and Float, Currency and Percent to decimal (Long Int values are left as they are). The document status is normalised at the same time. This is applied to the loaded values of a Single document and to a newly built default document.

**Evidence** [document.py L3079–3091](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3079-L3091) `Document._fix_numeric_types`; [__init__.py L82–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L82-L82) `<module>`; [create_new.py L39–39](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L39-L39) `make_new_doc`

---

<a id="f-model-274"></a>

### F-MODEL-274 · Mandatory check per field and its messages

`validation` · trigger `called-by: Document._validate_mandatory` · applies to all documents · confidence high

For each field marked `reqd`, the value is missing when it is None or an empty list, or when it has no content. Content means text left after HTML markup is stripped; a `Text Editor` field, or a `Code` field whose options are `HTML`, also counts when it contains an image tag, and a `Check` field that has any value always counts. For child table types, empty `parent` or `parenttype` are also reported. The message differs for an empty table, a child row (with its number) and a plain field.

**Edge cases**

- A numeric zero counts as present.
- A Check field holding None is still reported as missing.

**Evidence** [document.py L3125–3137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3137) `Document._get_missing_mandatory_fields`; [document.py L3110–3123](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3110-L3123) `Document._get_missing_mandatory_fields.has_content`; [document.py L3096–3108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3096-L3108) `Document._get_missing_mandatory_fields.get_msg`; [data.py L2958–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2958-L2965) `as_unicode`

---

<a id="f-model-275"></a>

### F-MODEL-275 · Links to verify and link popularity counting

`validation` · trigger `called-by: Document._validate_links` · applies to all documents · confidence high

Every Link and Dynamic Link field with a value is examined; the value must be a string or integer (otherwise an assertion fails). For targets that are not child tables a usage count is noted. The document counts as submittable when its own type is or the caller says the parent is.

**Refused when**

- A link field holds another kind of value: an assertion error.

**Evidence** [document.py L3142–3164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3142-L3164) `Document.get_invalid_links`; [meta.py L361–362](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L361-L362) `Meta._link_fields_to_validate`

---

<a id="f-model-276"></a>

### F-MODEL-276 · Invalid and cancelled link detection with case correction

`validation` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

After looking up the target, a non-virtual link field is overwritten with the stored name (which preserves the target's letter case, or empties it if not found). A target that is not found is listed as invalid. A found target with status cancelled is listed as cancelled when both the linking and target types are submittable, except for `amended_from`. Row numbers are included for child rows.

**Evidence** [document.py L3169–3188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3169-L3188) `Document.get_invalid_links`; [document.py L3144–3149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3144-L3149) `Document.get_invalid_links.get_msg`

---

<a id="f-model-277"></a>

### F-MODEL-277 · Values fetched from a linked record on save

`defaulting` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

Fields whose `fetch_from` points through the link are read from the target, except those marked `fetch_if_empty` that already have a value. They are written when the document is new or not submitted, or when the field has `allow_on_submit`. The status column is also read when both types are submittable.

**Evidence** [document.py L3207–3216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3207-L3216) `Document._get_link_values_to_fetch`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [meta.py L345–346](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L345-L346) `Meta.get_fields_to_fetch`

---

<a id="f-model-278"></a>

### F-MODEL-278 · Link field target type and prerequisites

`validation` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

A Link field's target is its options; a Dynamic Link's target is the value of the field named in its options. Discovering a dynamic target type also refreshes the dynamic link cache if it is new.

**Refused when**

- A Link field has no options: refused.
- A Dynamic Link's type field is empty: the user is told to set it first.

**Evidence** [document.py L3191–3201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3191-L3201) `Document._get_link_doctype`

---

<a id="f-model-279"></a>

### F-MODEL-279 · How the link target row is read

`data-model` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

A virtual target type is read as a full document. Otherwise a prefetched row is used if present; else a cached value read is made and, if it finds nothing, repeated uncached because misses are cached. A missing target yields all requested values as None, and for a Single target the name is the type name.

**Evidence** [document.py L3219–3237](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3219-L3237) `Document._get_link_values`

---

<a id="f-model-282"></a>

### F-MODEL-282 · Background worker runs a queued document action

`automation` · trigger `called-by: background job execute_action enqueued by Document.queue_action` · applies to all documents · confidence high

The worker loads the document fresh, releases its lock, then calls the named action with the queued arguments. If the action raises, the transaction is rolled back and a comment saying the action failed is added to the document, containing the last user message or else the error traceback; the exception is not raised again. In both outcomes clients are then told the document changed.

**Conditions**

- `queue_action` refuses to queue a locked document, locks it, prefers the underscore-prefixed form of the action when the controller has one, and by default enqueues only after commit, unlocking on rollback.

**Edge cases**

- A failure while loading the document is outside the error handling.

**Porting notes**

- The lock is released before the action runs, so the action itself is not protected by the lock.

**Evidence** [document.py L3785–3801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3785-L3801) `execute_action`; [document.py L2215–2242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2215-L2242) `Document.queue_action`

---

<a id="f-model-283"></a>

### F-MODEL-283 · Reverting fields above the permission level

`permission` · trigger `called-by: Document.validate_higher_perm_levels (on insert and save)` · applies to all documents · confidence high

The fields to revert are the high-permission-level fields (`permlevel` above 0) whose `permlevel` the user cannot write, excluding display-only field types and names listed in the flag `ignore_permlevel_for_fields`, plus any masked fields passed in. A new record (including a new child row) takes the values of a fresh default document of its type. An existing record takes the values of the last saved version, found for a child row by matching its name in the saved parent; if the row is not found nothing is changed. A field marked `mask_readonly` on an existing record is instead restored from the database value and left as sent if the record is not found. Reverting is silent.

**Conditions**

- The caller skips the whole step when `ignore_permissions` is set, during installation, and for the user Administrator.
- Child rows are processed only when the parent document is not new.
- Write levels are the permission levels of the user roles that grant write.

**Edge cases**

- The framework callers pass no masked fields.
- On a new parent document child rows are not reverted.

**Porting notes**

- On insert, restricted fields in child rows are not reverted.

**Evidence** [document.py L3653–3697](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3653-L3697) `Document.reset_values_if_no_permlevel_access`; [document.py L1315–1338](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1315-L1338) `Document.validate_higher_perm_levels`; [document.py L1340–1345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1340-L1345) `Document.get_permlevel_access`; [document.py L644–648](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L644-L648) `Document.get_latest`; [document.py L1317–1338](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1317-L1338) `Document.validate_higher_perm_levels`

---

<a id="f-model-284"></a>

### F-MODEL-284 · Fields that may not change after submit

`validation` · trigger `called-by: Document.validate_update_after_submit (save of a submitted document, after the normal validations)` · applies to all documents · confidence high

For each key of the document that is a non-virtual field without `allow_on_submit` and that has a truthy value either now or in a freshly read stored copy, the current value must equal the stored value. The current value is converted to the field type first; for a table field only the number of rows is compared. When the current value is a time span and the stored one a clock time, the stored one is converted to a time span before comparing. Fields empty on both sides are not compared.

**Conditions**

- The save action is update-after-submit and the flag `ignore_validate_update_after_submit` is not set.
- Every child row is checked the same way, except a new row in a table that is itself `allow_on_submit`.

**Refused when**

- A protected field, or the row count of a protected table, differs: an update-after-submit error naming the field, the old and new values and, for a child row, its row number.

**Edge cases**

- Removing or adding rows in a protected table is refused through the row count.
- A change from empty to zero is not detected because neither side is truthy.

**Evidence** [document.py L3434–3469](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3434-L3469) `Document._validate_update_after_submit`; [document.py L1472–1482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1472-L1482) `Document.validate_update_after_submit`; [document.py L853–854](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L853-L854) `Document._save`; [document.py L1473–1482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1473-L1482) `Document.validate_update_after_submit`

---

<a id="f-model-285"></a>

### F-MODEL-285 · Filtering rows in memory

`calculation` · trigger `called-by: Document.get with a filter dictionary (over one table, or over all child rows when the key is a dictionary)` · applies to all documents · confidence high

A row filter is a set of field conditions that must all hold. A list or tuple gives an operator and a value; true means the value is present (not empty-null), false means it is null, a text starting with a caret means begins-with (an empty value counting as an empty string), and any other value means equality. No values are converted by field type. Matching rows are returned in their original order, stopping once a non-zero limit is reached. An empty row list gives an empty result, and with no filters every row matches.

**Edge cases**

- An operator that is not known never matches.

**Evidence** [document.py L3716–3753](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3716-L3753) `_filter`; [document.py L2448–2454](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2448-L2454) `Document.get`; [data.py L2288–2303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2288-L2303) `<module>`; [data.py L2375–2378](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2375-L2378) `compare`

---

<a id="f-model-286"></a>

### F-MODEL-286 · Writing a fetched value

`defaulting` · trigger `called-by: link validation of parent and child rows (Document.get_invalid_links)` · applies to all documents · confidence high

For each fetch mapping of a link field, the value of the source field (the part of `fetch_from` after the last dot) is taken from the values read for the linked record and written to the target field, replacing whatever it held, including with an empty value. When the target field is Small Text, Text or Data, the source field definition is looked up first (the standard definition for system fields, otherwise the linked type); when that source is a Text Editor and the value is not empty, markup is stripped and entities are unescaped. No other target field type is transformed.

**Conditions**

- The caller fetches only when the document is new, or is not submitted, or the target field is `allow_on_submit`.

**Refused when**

- The target is Small Text, Text or Data and no definition exists for the source field: the save is refused with a wrong-fetch-from message naming the target field.

**Edge cases**

- For other target types a missing source field is not diagnosed here.

**Evidence** [document.py L3239–3260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3239-L3260) `Document.set_fetch_from_value`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [meta.py L970–981](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L970-L981) `get_default_df`

---

<a id="f-model-287"></a>

### F-MODEL-287 · Select values must be one of the options

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

On validation of a document and of each child row, every Select field that is not `naming_series`, holds a truthy value and has options is converted to text, stripped of surrounding whitespace, written back, and must then equal one of the newline-separated options exactly. The options themselves are not stripped. The guard meant to skip option lists containing only blank lines never fires, because it tests a filter object that is always truthy, so such a field refuses any non-blank value. While the test suite runs, values beginning with `_T-` are accepted. The whole check is skipped while data is being imported.

**Conditions**

- The whole check is skipped while data is being imported (`in_import`).
- No data import is running (`in_import` is off).

**Refused when**

- The value is not among the options: the save is refused, naming the field label, the value and the allowed options (translated), prefixed with the row number for a child row.

**Edge cases**

- An empty or zero value is not checked.
- A value that is only whitespace passes the truthiness test, is stripped to an empty string and is then refused unless one option is empty.

**Evidence** [document.py L3262–3290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3262-L3290) `Document._validate_selects`; [document.py L1090–1103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1090-L1103) `Document._validate`

---

<a id="f-model-288"></a>

### F-MODEL-288 · Phone number fields need a valid international number

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

On validation of a document and of each child row, every Phone-type field with a non-empty value is parsed with the `phonenumbers` library without a default region and must be a valid number. An empty value is accepted. The check is not skipped for imports, and it applies before the Data field format checks.

**Refused when**

- The number cannot be parsed because its country code is missing or invalid: the save is refused asking for a country code for the field.
- The number is otherwise unparsable or not valid: the save is refused as an invalid phone number. Both use the invalid-phone-number error class.

**Evidence** [document.py L3303–3305](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3303-L3305) `Document._validate_data_fields`; [__init__.py L186–215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L186-L215) `validate_phone_number_with_country_code`; [document.py L1089–1102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1089-L1102) `Document._validate`

---

<a id="f-model-289"></a>

### F-MODEL-289 · Format validation of Data fields

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

On validation of a document and of each child row, a Data field with a non-empty value is checked according to its option (`Email`, `Name`, `Phone`, `URL` or `IBAN`); a field whose `oldfieldtype` is set to something other than Data is skipped. Email: the value is split at commas and newlines outside quotes (tabs and newlines are first turned into spaces) and each part must parse to well-formed addresses; the check is skipped when both the document owner and the whole value are standard users. Name: after trimming, words that start with a letter, digit or underscore and contain only those, apostrophes and hyphens, separated by single spaces. Phone: after trimming, 1 to 20 digits, spaces or the characters + _ - , . * # ( ). URL: a scheme with a host or path, or a value starting with a slash. IBAN: spaces removed and upper-cased, the first 4 characters moved to the end, each letter replaced by its alphabet position plus 9, and the resulting integer must leave remainder 1 when divided by 97.

**Conditions**

- The declared format list of the framework is `Email`, `Name`, `Phone`, `URL`, `Barcode` and `IBAN`; no check is made here for `Barcode`.

**Refused when**

- An e-mail part has no address or does not match the address pattern: invalid e-mail address.
- The person name does not match: invalid name.
- The phone number does not match: invalid phone number.
- The URL has neither form: invalid URL.
- The IBAN check fails: invalid IBAN.

**Edge cases**

- An address containing `undisclosed-recipient` is ignored.
- No URL scheme list is passed, so any scheme is accepted.

**Evidence** [document.py L3307–3336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3307-L3336) `Document._validate_data_fields`; [__init__.py L84–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L84-L84) `<module>`; [__init__.py L299–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L299-L309) `split_emails`; [__init__.py L48–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L48-L52) `<module>`; [__init__.py L260–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L260-L294) `validate_email_address`; [__init__.py L220–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L220-L234) `validate_phone_number`; [__init__.py L245–254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L245-L254) `validate_name`; [__init__.py L324–336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L324-L336) `validate_url`; [__init__.py L342–346](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L342-L346) `validate_iban`; [__init__.py L353–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L353-L374) `is_valid_iban`

---

<a id="f-model-290"></a>

### F-MODEL-290 · Stand-alone check of set-once fields against the database

`validation` · trigger `called-by: no caller found in the framework (_validate_constants)` · applies to all documents · confidence medium

This alternative set-once check reads the stored values of every field marked `set_only_once` for the document and refuses when the value held differs. For Date and Datetime fields the stored value is turned into text before comparing and the held value is not, so a held date object, or an empty field whose stored value is null, compares unequal. It is skipped during import, for a new document and when the flag `ignore_validate_constants` is set.

**Refused when**

- A set-once value differs from the stored one: cannot-change-constant error naming the field.

**Edge cases**

- With no set-once field no database read takes place.
- Only fields of the definition are read; `creation` and `owner` are not added here.

**Open questions**

- No caller exists in the framework application; the set-once enforcement used on save is a separate rule.

**Evidence** [document.py L3338–3360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3338-L3360) `Document._validate_constants`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-291"></a>

### F-MODEL-291 · Text length limits

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

On validation, each stored (non-virtual) value of a document or child row whose definition is not a Check field and whose column type is `varchar` may have at most `length` characters, or the default length of that column type when `length` is empty or zero. The value is measured after conversion to text. Fields without a definition (system columns) and column types other than text or integer are not limited.

**Conditions**

- Skipped during installation (`in_install`) and for Single types.
- Values are those returned by `get_valid_dict` with virtual fields excluded.

**Refused when**

- The text is longer than the limit: a length-exceeded error.

**Evidence** [document.py L3362–3386](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3362-L3386) `Document._validate_length`; [document.py L1099–1111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1099-L1111) `Document._validate`

---

<a id="f-model-292"></a>

### F-MODEL-292 · Integer range limits

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

For a field stored as `int`, `bigint` or `smallint`, the absolute value of the integer form of the value may not exceed 2^31 - 1, 2^63 - 1 or 2^15 - 1 respectively. A field whose `length` is above 11 is treated as `bigint`. A missing or non-numeric value counts as zero and passes.

**Conditions**

- Skipped during installation and for Single types; Check fields are not tested.

**Refused when**

- The value is out of range: a length-exceeded error quoting the maximum.

**Evidence** [document.py L3362–3395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3362-L3395) `Document._validate_length`; [document.py L91–91](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L91-L91) `<module>`

---

<a id="f-model-293"></a>

### F-MODEL-293 · Length error wording

`validation` · trigger `called-by: Document._validate_length` · applies to all documents · confidence high

The refusal names the type and document (or type and row number for child rows), the field label, the value and the maximum.

**Refused when**

- Raised whenever a limit is exceeded.

**Evidence** [document.py L3421–3432](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3421-L3432) `Document.throw_length_exceeded_error`

---

<a id="f-model-294"></a>

### F-MODEL-294 · Python code fields must compile

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence medium

On validation, a Code field with option `Python` is compiled as a script and one with option `PythonExpression` as a single expression; other languages are not checked and empty values pass. A syntax error refuses the save, showing the line number, the offending line (the whole text for an expression) and a caret under the column. Any other compilation exception only shows an orange warning and the save continues.

**Refused when**

- The code has a syntax error: the save is refused with the field label and line number.

**Edge cases**

- The compiler used is `compile_command`, the interactive-console compiler, which reports input that is merely incomplete without raising, so such code is likely accepted.

**Open questions**

- Acceptance of incomplete code rests on standard-library behaviour not contained in the repository.

**Evidence** [document.py L3397–3406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3397-L3406) `Document._validate_code_fields`; [data.py L2833–2853](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2833-L2853) `validate_python_code`

---

<a id="f-model-295"></a>

### F-MODEL-295 · Naming field stays equal to the name

`naming` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

On validation of a document and of each child row, when the naming rule starts with `field:` and the record has a name, the named field is overwritten with the name whenever the two differ. The name is first converted to the type of that field; if the definition has no such field the raw name is used. A user edit of that field is therefore undone silently.

**Evidence** [document.py L3408–3417](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3408-L3417) `Document._sync_autoname_field`; [document.py L1094–1107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1094-L1107) `Document._validate`

---

<a id="f-model-296"></a>

### F-MODEL-296 · Which values are sanitised against script injection

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Before saving, stored (non-virtual) values that are non-empty strings containing an angle bracket are candidates for cleaning; markdown-marked content without any HTML tag is skipped. A field is left as sent when it has `ignore_xss_filter`; is Data, Small Text or Text with option `Email`; is Attach, Attach Image, Barcode, Code or JSON; when the document is cancelled; when the action is update-after-submit, the field is not `allow_on_submit` and the record is not new; or when the field is `set_only_once` on an existing record of a type that is not a child table. Keys without a field definition are not exempted.

**Conditions**

- Skipped entirely during installation (`in_install`).
- Child rows are cleaned with the action of the parent document.

**Evidence** [document.py L3471–3508](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3471-L3508) `Document._sanitize_content`; [document.py L1096–1109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1096-L1109) `Document._validate`

---

<a id="f-model-297"></a>

### F-MODEL-297 · How unsafe markup is cleaned

`calculation` · trigger `called-by: Document._sanitize_content` · applies to all documents · confidence high

A candidate value that contains a complete HTML tag (a `<` followed by a letter, up to `>`) is sanitised against a list of allowed elements (HTML, SVG and MathML) and attributes, plus `data-` attributes and style properties; comments are kept and links are added automatically for Text Editor fields. URL schemes are the library defaults plus `cid` and `data`, and `data` URLs survive in link attributes only for raster images in an image source. A value with no complete tag in a Text Editor, HTML Editor or Markdown Editor field has each `<` that starts a tag name escaped. The result is written back to the field.

**Conditions**

- The value passed the exemptions of [F-MODEL-296](/kb/rules/f-model-3/#f-model-296).

**Edge cases**

- A Data field holding a lone angle bracket and no tag is stored unchanged.

**Evidence** [document.py L3510–3516](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3510-L3516) `Document._sanitize_content`; [html_utils.py L175–207](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/html_utils.py#L175-L207) `sanitize_html`; [html_utils.py L13–14](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/html_utils.py#L13-L14) `<module>`; [html_utils.py L220–233](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/html_utils.py#L220-L233) `_keep_safe_data_images`

---

<a id="f-model-298"></a>

### F-MODEL-298 · Passwords are stored separately and masked in the document

`data-model` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

On validation of a document and of each child row, each Password field is processed. An empty value deletes the stored secret of that type, record name and field. A value that is not made only of asterisks is encrypted and stored in the separate authentication table (replacing any earlier one) and the field on the document is replaced by as many asterisks as the secret is long. A value made only of asterisks changes nothing. Nothing is processed when the flag `ignore_save_passwords` is True, and a field named in that flag is skipped.

**Conditions**

- Nothing is done when the flag `ignore_save_passwords` is true; when it is a list, the listed fields are skipped.
- The flag `ignore_save_passwords` does not switch off the whole step or the field.

**Refused when**

- The secret is too long for the database column: the save is refused saying the password is probably too long.

**Edge cases**

- A password consisting only of asterisks cannot be set this way.

**Porting notes**

- Secrets are keyed by record name, so renaming must move them.

**Evidence** [document.py L3518–3538](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3518-L3538) `Document._save_passwords`; [document.py L3548–3549](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3548-L3549) `Document.is_dummy_password`; [password.py L79–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L79-L80) `remove_encrypted_password`; [password.py L51–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L51-L77) `set_encrypted_password`

---

<a id="f-model-299"></a>

### F-MODEL-299 · Reading a password

`data-model` · trigger `called-by: controller code (get_password)` · applies to all documents · confidence high

Reading a password (field `password` unless another is named) returns the value held on the object when it is non-empty and not made only of asterisks. Otherwise the encrypted secret stored for the type, record name and field is read (one row) and decrypted. When no secret exists, an error is raised unless the caller passed `raise_exception` as false, in which case nothing is returned.

**Refused when**

- No stored secret is found, or it cannot be decrypted, and `raise_exception` is true: refused.

**Evidence** [document.py L3540–3546](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3540-L3546) `Document.get_password`; [document.py L3548–3549](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3548-L3549) `Document.is_dummy_password`; [password.py L23–48](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L23-L48) `get_decrypted_password`

---

<a id="f-model-300"></a>

### F-MODEL-300 · Field precision

`calculation` · trigger `called-by: rounding and controller code (precision)` · applies to all documents · confidence high

Precision is defined only for Currency, Float and Percent fields, of the document or of the child type of a given table field (a child row object may be passed instead of the table field name); other or unknown fields give nothing. The field `precision`, converted to a whole number, wins. Otherwise a Currency field uses the default `currency_precision` when it is set (including zero) and else the decimals of the number format, which is that of the field currency when `use_number_format_from_currency` is on; Float and Percent use the default `float_precision`, or 3 when that is empty or zero. The answer is cached on the object per table and field.

**Settings**

- Default `currency_precision`: decimals for Currency fields.
- Default `float_precision`: decimals for Float and Percent fields.
- System Settings `use_number_format_from_currency`: take the number format from the currency.

**Edge cases**

- The cache is not cleared when the currency of the document changes.

**Formula**

precision = field precision, else (Currency: currency_precision, else number-format decimals) or (other: float_precision, else 3)

**Evidence** [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [meta.py L942–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L942-L954) `get_field_precision`; [meta.py L962–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L962-L967) `get_precision_from_currency_format`; [data.py L1412–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1412-L1413) `get_currency_precision`

---

<a id="f-model-301"></a>

### F-MODEL-301 · Formatting a field for display

`data-model` · trigger `called-by: print and controller code (get_formatted)` · applies to all documents · confidence high

The field definition (or the standard definition for a system field) drives formatting. For a Currency field with no currency supplied, the currency record named by the field named in `options` is looked up and used. The value is translated when asked. The context document defaults to the parent document, else the record itself. When absolute values are requested by the caller or by the context document `absolute_value`, and the value is an integer or decimal number, its magnitude (taken from the untranslated value) is formatted.

**Evidence** [document.py L3580–3611](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3580-L3611) `Document.get_formatted`

---

<a id="f-model-302"></a>

### F-MODEL-302 · Whether a field is hidden in print

`data-model` · trigger `called-by: print view rendering and print-format scripts (is_print_hide)` · applies to all documents · confidence high

A field whose definition carries `__print_hide` is hidden. Otherwise, on a document that is not a child table, a value equal to zero (including false; an empty value does not count) is hidden when `print_hide_if_no_value` is set on the passed definition or on the type definition. If that did not hide it, the `print_hide` of the passed definition is used when it is not null, else that of the type definition. The `for_print` argument has no effect.

**Evidence** [document.py L3613–3640](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3613-L3640) `Document.is_print_hide`

---

<a id="f-model-303"></a>

### F-MODEL-303 · Fields covered by a custom print layout

`data-model` · trigger `called-by: print format scripts (in_format_data)` · applies to all documents · confidence medium

The check reads the `format_data_map` of the parent document when the object has a parent attribute, and shows only fields listed in it; when there is no map every field is shown. Because the parent property exists on every document and is empty for a top-level one, the map of a top-level document is never consulted and all its fields are shown; only child rows with a parent that carries a map are filtered.

**Open questions**

- Whether ignoring the map for top-level documents is intended.

**Evidence** [document.py L3642–3651](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3642-L3651) `Document.in_format_data`; [document.py L2525–2531](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2525-L2531) `Document.parent_doc`

---

<a id="f-model-304"></a>

### F-MODEL-304 · Typed reading of a field value

`data-model` · trigger `called-by: update-after-submit comparison and naming-field synchronisation (get_value, cast)` · applies to all documents · confidence high

Reading a typed value converts it by the field type: Currency, Float and Percent become decimal numbers (empty is zero); Int and Check become whole numbers, with the texts true and false read as 1 and 0; text, Select and link types become text (empty is an empty string); an empty Date or Datetime becomes 1 January of year 1; Time becomes a time span. Other types are returned unchanged.

**Edge cases**

- The field name must have a definition.

**Evidence** [document.py L3699–3703](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3699-L3703) `Document.get_value`; [document.py L3705–3706](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3705-L3706) `Document.cast`; [data.py L1075–1108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1075-L1108) `cast`; [data.py L1233–1240](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1233-L1240) `sbool`

---

<a id="f-model-305"></a>

### F-MODEL-305 · Images pasted into text editors become files

`automation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

On validation of a document and of each child row, every Text Editor field is scanned for images embedded as data URLs and they are saved as files, private unless the type has `make_attachments_public`. The field is rewritten only when a data URL was found. Records of type `DocType` are skipped.

**Evidence** [document.py L3708–3713](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3708-L3713) `Document._extract_images_from_text_editor`; [utils.py L246–252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/file/utils.py#L246-L252) `extract_images_from_doc`; [document.py L1095–1108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1095-L1108) `Document._validate`

---

<a id="f-model-306"></a>

### F-MODEL-306 · Passing a document to get_doc returns it

`data-model` · trigger `called-by: get_doc with a document argument` · applies to all documents · confidence high

Asking the document factory for an object that already is a document returns that same object.

**Evidence** [document.py L3781–3782](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3781-L3782) `_identity`

---

<a id="f-model-307"></a>

### F-MODEL-307 · Bulk insert without any events

`data-model` · trigger `called-by: data loading code and patches (bulk_insert)` · applies to all documents · confidence high

A bulk insert writes documents of one type and their non-computed child tables straight to the database, without events, validation, permission checks or naming. Documents are taken in batches of 1000 by default. Each parent and child object has its creation and modification times set to now and its owner and modifier set to the session user, overwriting supplied values. The column list is the valid columns of each type, so a value that is missing is written as null and not left to the column default. Duplicate rows are ignored when `ignore_duplicates` is set, and each batch is committed when `commit_chunks` is set (both off by default).

**Edge cases**

- Names must already be set by the caller.
- Without `commit_chunks` all batches belong to the surrounding transaction.

**Evidence** [document.py L3804–3850](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3804-L3850) `bulk_insert`; [document.py L3911–3923](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3911-L3923) `_document_values_generator`

---

<a id="f-model-308"></a>

### F-MODEL-308 · Child inserts grouped by type

`automation` · trigger `called-by: Document.insert (db_insert_children)` · applies to all documents · confidence high

When the children of a new document are inserted, rows whose controller sets `insert_in_bulk` (off by default) and does not override `db_insert` are collected by child type and inserted group by group after all other rows, which are inserted immediately one at a time.

**Conditions**

- The document type is not virtual.

**Evidence** [document.py L3857–3866](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3857-L3866) `db_insert_children`; [document.py L3869–3871](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3869-L3871) `_can_insert_in_bulk`; [document.py L437–437](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L437-L437) `Document`; [document.py L753–754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L753-L754) `Document.insert`

---

<a id="f-model-309"></a>

### F-MODEL-309 · Bulk child insert with row-by-row fallback

`automation` · trigger `called-by: db_insert_children` · applies to all documents · confidence high

A group of fewer than 5 rows, or any group while the database is set to auto-commit on many writes, is inserted row by row. Otherwise each row first gets a name (if it has none) and creation and owner stamps (if it has no creation time), and all rows are inserted in one statement, using the columns of the first row, under a savepoint. On a primary-key or unique-key violation the savepoint is rolled back and released, the write counter restored, and the rows are inserted one at a time; any other error propagates. After a successful bulk insert each row is marked as no longer new.

**Porting notes**

- The one-by-one path regenerates colliding random names, which the bulk statement cannot.

**Evidence** [document.py L3874–3900](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3874-L3900) `db_insert_in_bulk`; [document.py L3903–3908](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3903-L3908) `_insert_rows`; [document.py L3853–3854](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3853-L3854) `<module>`; [document.py L2858–2865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2858-L2865) `Document._set_name_and_owner_for_insert`

---

<a id="f-model-310"></a>

### F-MODEL-310 · Unlock endpoint

`permission` · trigger `api: frappe.model.document.unlock_document (POST)` · applies to all documents · confidence high

The unlock endpoint loads the document, requires write permission on it, removes its lock by deleting the lock file and confirms to the user that it was unlocked. It does not check how old the lock is (the 30-minute limit only controls whether the button is offered) or whether the queued job is still running. The interface offers it as a Force Unlock button only when a locked document is saved or queued and the lock is older than `DOCUMENT_LOCK_SOFT_EXPIRY`.

**Refused when**

- The user has no write permission on the document: refused.

**Evidence** [document.py L3926–3931](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3926-L3931) `unlock_document`; [document.py L781–796](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L781-L796) `Document.check_if_locked`; [document.py L2266–2270](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2266-L2270) `Document.unlock`; [document.py L787–791](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L787-L791) `Document.check_if_locked`; [document.py L276–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L276-L276) `<module>`

---

<a id="f-model-311"></a>

### F-MODEL-311 · Lazy controller classes

`data-model` · trigger `called-by: frappe.get_lazy_doc (including the unlock endpoint) and unpickling` · applies to all documents · confidence high

A lazily loading variant of a controller is built once per site and type: a subclass in which every non-computed table field loads on first access. Virtual types are not supported: a warning is issued and the normal controller is used. Asking for a lazy `DocType` record also warns and loads it normally.

**Evidence** [document.py L3934–3957](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3934-L3957) `get_lazy_controller`; [document.py L392–402](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L392-L402) `get_lazy_doc`

---

<a id="f-model-312"></a>

### F-MODEL-312 · Pickling lazy documents

`data-model` · trigger `called-by: caching and queues` · applies to all documents · confidence high

A lazy document is pickled as its site, type, metadata, original controller and state, and rebuilt from them without database calls.

**Evidence** [document.py L3977–3982](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3977-L3982) `LazyDocument.__reduce__`; [document.py L3967–3968](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3967-L3968) `_reconstruct_lazy_doc`

---

<a id="f-model-313"></a>

### F-MODEL-313 · Lazy loading of child tables

`data-model` · trigger `called-by: lazy document access` · applies to all documents · confidence high

A lazy document creates no empty child tables at load, and reloading only discards the tables already loaded. The first read of a table by attribute, `get` or `append` queries the child rows whose parent name, parent type and table field match, ordered by `idx` ascending, locking them when the document was loaded for update (except on SQLite), and turns them into row objects.

**Evidence** [document.py L3985–3990](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3985-L3990) `LazyDocument.load_children_from_db`; [document.py L3993–3997](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3993-L3997) `LazyDocument.get`; [document.py L4000–4005](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4000-L4005) `LazyDocument.append`; [document.py L4018–4020](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4018-L4020) `LazyDocument.init_child_tables`; [document.py L4030–4039](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4030-L4039) `LazyChildTable.__get__`; [document.py L622–638](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L622-L638) `Document._load_child_table_from_db`

---

<a id="f-model-314"></a>

### F-MODEL-314 · Copying a document

`defaulting` · trigger `called-by: controller code and amendment or duplicate actions (copy_doc)` · applies to all documents · confidence high

A deep copy is made and marked new, with `name`, `owner`, `creation`, `modified`, `modified_by`, `amended_from` and `amendment_date` cleared; `docstatus` is cleared except in tests. Child rows are marked new and have the same identity fields cleared.

**Evidence** [document.py L4054–4083](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4054-L4083) `copy_doc`

---

<a id="f-model-315"></a>

### F-MODEL-315 · No-copy fields are cleared only on request

`defaulting` · trigger `called-by: copy_doc` · applies to all documents · confidence high

Fields whose `no_copy` is 1 are set to empty on the copy and on each of its child rows only when the caller passes `ignore_no_copy` as false; by default they are copied. A table field marked this way is emptied, so its rows are dropped before the rows are processed. Automatic repetition of documents passes false.

**Evidence** [document.py L4044–4083](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4044-L4083) `copy_doc`; [document.py L4049–4052](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4049-L4052) `copy_doc.remove_no_copy_fields`; [document.py L2473–2480](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2473-L2480) `Document.set`; [auto_repeat.py L277–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L277-L277) `AutoRepeat.make_new_document`

---

<a id="f-model-316"></a>

### F-MODEL-316 · Creating a new document with defaults

`defaulting` · trigger `called-by: frappe.new_doc` · applies to all documents · confidence high

A new document with type defaults is built (optionally attached to a parent field or returned as a dictionary), then the given keyword values overwrite them.

**Evidence** [document.py L4105–4107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4105-L4107) `new_doc`

---

<a id="f-model-317"></a>

### F-MODEL-317 · Cached document reading

`data-model` · trigger `called-by: get_cached_doc` · applies to all documents · confidence high

Cached reading builds a key from the positional type and name (the type itself when no name or a null name is given) only when both are text; on a hit the cached document is returned. Otherwise the document is loaded with all arguments and stored for 3600 seconds under that key, or under its own type and name when no key could be built (for example a lookup by filter dictionary). Keyword arguments are not part of the key, so a hit ignores them. No permission check is made here.

**Edge cases**

- A lookup by filters never reads the cache but refreshes the entry of the record found.

**Evidence** [document.py L4110–4124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4110-L4124) `get_cached_doc`; [document.py L4127–4128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4127-L4128) `_set_document_in_cache`; [document.py L4131–4145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4131-L4145) `can_cache_doc`; [document.py L4148–4149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4148-L4149) `get_document_cache_key`

---

<a id="f-model-318"></a>

### F-MODEL-318 · Deferred cache clearing after commit or rollback

`automation` · trigger `called-by: transaction commit or rollback after clear_document_cache` · applies to all documents · confidence high

The deferred clear runs after commit and also after rollback. It takes and empties the pending set, deletes all entries of each type queued without a name by pattern, and then deletes all named entries in one call. Every deletion is attempted even if one fails; the first failure is raised at the end and later ones are logged.

**Refused when**

- A cache deletion failed: the first failure is raised after all entries have been attempted.

**Evidence** [document.py L4152–4179](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4152-L4179) `_flush_pending_document_cache_clears`; [cache_manager.py L135–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L135-L145) `defer_unique_cache_clear`

---

<a id="f-model-319"></a>

### F-MODEL-319 · Clearing a cached document

`automation` · trigger `called-by: saves, deletes, direct writes` · applies to all documents · confidence high

Clearing a document cache drops the per-connection cached values of the whole type, deletes the shared cache entry of the named document (or every entry of the type when no name is given), and queues the same deletion to run again when the transaction ends, when the database connection supports commit callbacks. For System Settings and Website Settings the per-request copy is also removed.

**Evidence** [document.py L4182–4200](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4182-L4200) `clear_document_cache`; [cache_manager.py L135–136](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L135-L136) `defer_unique_cache_clear`; [document.py L1823–1824](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1823-L1824) `Document.clear_cache`; [document.py L4185–4200](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4185-L4200) `clear_document_cache`

---

<a id="f-model-320"></a>

### F-MODEL-320 · Cached single values

`data-model` · trigger `called-by: get_cached_value, get_single_value` · applies to all documents · confidence high

Fields are read from the cached document identified by type and name (or filter dictionary), without permission checks. A record that does not exist gives nothing and the pending not-found message is removed. A single field name (default `name`) returns its value; a list of names returns a list, or a dictionary when `as_dict` is set. A Single setting is read using its type as the name.

**Refused when**

- A dictionary is requested for a single field name: refused (only after the record has been found).

**Evidence** [document.py L4203–4220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4220) `get_cached_value`; [document.py L4223–4229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4223-L4229) `get_single_value`

---

<a id="f-model-321"></a>

### F-MODEL-321 · Most recent document of a type

`data-model` · trigger `called-by: controller code (get_last_doc)` · applies to all documents · confidence high

The name of the first record matching the filters is found with a list query that does not apply user permissions, ordered by `creation` descending unless another order is given, limited to one row; that record is then loaded, locked when `for_update` is set.

**Refused when**

- No record matches: a does-not-exist error for the type.

**Evidence** [document.py L4232–4244](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4232-L4244) `get_last_doc`

---

<a id="f-model-322"></a>

### F-MODEL-322 · Loading a Single document

`data-model` · trigger `called-by: get_single` · applies to all documents · confidence high

A Single is loaded as the document whose name equals its type.

**Evidence** [document.py L4249–4249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4249-L4249) `get_single`

---

<a id="f-model-323"></a>

### F-MODEL-323 · Which dynamic link fields exist

`data-model` · trigger `called-by: get_dynamic_link_map` · applies to all documents · confidence high

Dynamic Link fields are collected by two queries: standard field definitions whose type is not virtual and which are not virtual themselves, then custom fields (no virtual filter). Each result gives the owning type, the field name and the field naming the target type, and each list is ordered by whether the owning type is read only and then by `in_create`, so user-facing types come first.

**Evidence** [dynamic_links.py L55–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L55-L61) `get_dynamic_links`; [dynamic_links.py L10–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L10-L25) `<module>`

---

<a id="f-model-324"></a>

### F-MODEL-324 · Map of types referenced through dynamic links

`data-model` · trigger `called-by: delete link check, rename of dynamic references and the linked-with view (get_dynamic_link_map)` · applies to all documents · confidence high

The map from a target type to the dynamic link fields that point at it is built once per request (rebuilt on every call while tests run). A field on a Single type is filed under that Single itself without looking at its data; for other types it is filed under each distinct value found in the type column, which may include empty values. A missing table is ignored. The `for_delete` argument has no effect.

**Evidence** [dynamic_links.py L28–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L28-L52) `get_dynamic_link_map`

---

<a id="f-model-326"></a>

### F-MODEL-326 · A new dynamic target type evicts the cache

`automation` · trigger `called-by: link validation` · applies to all documents · confidence high

If cached types exist and the new target type is not among them, the cache entry and request map are dropped, and the entry is dropped again after commit. Without a cached list nothing happens.

**Evidence** [dynamic_links.py L90–100](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L90-L100) `invalidate_distinct_link_doctypes`

---

<a id="f-model-327"></a>

### F-MODEL-327 · Remote creation of a mapped document

`integration` · trigger `api: frappe.model.mapper.make_mapped_doc` · applies to all documents · confidence high

The mapper method path is replaced by the last registered whitelist override, and the method must be whitelisted and, in a web request, allow the HTTP method. Selected child rows given as JSON are placed in the request flag `selected_children` (empty means none), extra arguments given as JSON are placed in the flag `args`, and the method is called with the source name only.

**Refused when**

- The method is not whitelisted, or is not allowed for a guest: refused as not permitted.
- The HTTP method of the request is not allowed for the method: permission error.

**Edge cases**

- The HTTP method check is skipped in background jobs, safe execution and without a request.

**Evidence** [mapper.py L13–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L13-L35) `make_mapped_doc`; [__init__.py L496–504](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L496-L504) `is_whitelisted`; [handler.py L105–117](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L105-L117) `is_valid_http_method`; [__init__.py L1605–1606](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1605-L1606) `override_whitelisted_method`

---

<a id="f-model-328"></a>

### F-MODEL-328 · Mapping several sources into one target

`integration` · trigger `api: frappe.model.mapper.map_docs (client: the multi-source mapping dialog of erpnext.utils.map_current_doc)` · applies to all documents · confidence high

The same override, whitelist and HTTP method checks apply. The method is called once per source name from the JSON list, in order, with the name, the current target and, when given, the parsed extra arguments as a third argument; each result becomes the target of the next call, and the last one is returned. No child row selection is set.

**Refused when**

- The method is not whitelisted or the HTTP method is not allowed: refused.

**Edge cases**

- An empty source list returns the target exactly as sent.

**Evidence** [mapper.py L38–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L38-L55) `map_docs`

---

<a id="f-model-329"></a>

### F-MODEL-329 · Choosing the mapping target

`defaulting` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

With no target given, a new document of the type mapped for the source type is created and returned. If that map has `on_parent` (a document or JSON text), the new record is instead built as a row of the first table of the parent holding that type, appended to it, and the parent is what is returned. A target given as JSON text is loaded as a document; a document object is used as is.

**Evidence** [mapper.py L71–90](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L71-L90) `get_mapped_doc`; [document.py L2840–2848](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2840-L2848) `Document.get_parentfield_of_doctype`

---

<a id="f-model-330"></a>

### F-MODEL-330 · Permissions when mapping

`permission` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

Unless `ignore_permissions` is set, read permission on the source is required, and create permission is required on the target: checked on the target record before mapping when `apply_strict_user_permissions` is off, or on the returned document after mapping when it is on.

**Settings**

- System Settings `apply_strict_user_permissions`: moves the create check to after mapping.

**Refused when**

- No create permission: refused.
- No read permission on the source: refused.

**Evidence** [mapper.py L68–68](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L68-L68) `get_mapped_doc`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L172–173](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L172-L173) `get_mapped_doc`

---

<a id="f-model-331"></a>

### F-MODEL-331 · Mapping order and events

`automation` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

The source is read (from the document cache when `cached` is set). The `before_mapping` hook of the returned document runs with the source and table maps; parent fields are mapped with the map of the source type; child rows follow unless `ignore_child_tables` is set; then the caller postprocess runs with source and target, the `after_mapping` hook runs, and the result carries the on-load marker `load_after_mapping`. Nothing is saved. The read and create permission checks made along the way are in [F-MODEL-330](/kb/rules/f-model-3/#f-model-330).

**Evidence** [mapper.py L95–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L95-L111) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`

---

<a id="f-model-332"></a>

### F-MODEL-332 · Which child tables are mapped

`data-model` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

For each non-computed table of the source, the table map for its child type is used. Without one, a map is inferred when the target has a table field of the same name with the same child type and neither field is `no_copy`. The receiving table is the first table field of the target holding the mapped child type, which can differ from the source field name when two tables share a type. With `reset_value` that table is emptied before rows are copied.

**Evidence** [mapper.py L107–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L107-L133) `get_mapped_doc`; [document.py L2840–2848](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2840-L2848) `Document.get_parentfield_of_doctype`

---

<a id="f-model-333"></a>

### F-MODEL-333 · Which source rows are mapped

`validation` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

A source row is skipped, testing in this order, when the map `condition` returns false; when the user selected rows for this source table and it is not among them; when the map says `ignore`; when `add_if_empty` is set and the receiving table already held rows (decided once, before the first row is added for that table); or when the map `filter` returns true.

**Evidence** [mapper.py L135–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L135-L164) `get_mapped_doc`

---

<a id="f-model-334"></a>

### F-MODEL-334 · Mapping preconditions

`validation` · trigger `called-by: map_doc` · applies to all documents · confidence high

Each `validation` entry with operator = must match the source value, otherwise mapping is refused; other operators are ignored. Then fields are copied and the map's postprocess runs with source, target and source parent.

**Refused when**

- A validation condition fails: refused naming field and expected value.

**Evidence** [mapper.py L179–189](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L179-L189) `map_doc`

---

<a id="f-model-335"></a>

### F-MODEL-335 · Fields never copied by mapping

`data-model` · trigger `called-by: map_fields` · applies to all documents · confidence high

Source fields marked `no_copy`, all table fields of source and target, the standard default and parent-linkage fields, and the map's `field_no_map` list are excluded from same-name copying.

**Evidence** [mapper.py L193–203](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L193-L203) `map_fields`

---

<a id="f-model-336"></a>

### F-MODEL-336 · Copying same-named fields and source links

`defaulting` · trigger `called-by: map_doc` · applies to all documents · confidence high

For each target field not excluded, a non-empty source value of the same name is copied. Otherwise an empty Link field pointing at the source type gets the source name, or one pointing at the source parent type gets the parent name. Zero counts as a value.

**Evidence** [mapper.py L205–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L219) `map_fields`

---

<a id="f-model-337"></a>

### F-MODEL-337 · Explicit field mapping and row order

`defaulting` · trigger `called-by: map_doc` · applies to all documents · confidence high

`field_map` pairs (dictionary or list) copy non-empty source values to the named target fields, even if excluded from same-name copying. A non-zero source `idx` is copied. Then fetched values are filled for every filled Link field of the target.

**Evidence** [mapper.py L222–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L222-L243) `map_fields`

---

<a id="f-model-338"></a>

### F-MODEL-338 · Fetched values after mapping

`defaulting` · trigger `called-by: map_fields` · applies to all documents · confidence high

For each filled Link field of the target, fields declared to be fetched through it are filled when they are not excluded from copying and are either empty or of type Read Only. The linked record is loaded once, without a permission check in these lines, and a non-empty value is copied. If the record cannot be loaded for any reason, the remaining fetches through that link are skipped silently and other links are still processed.

**Evidence** [mapper.py L246–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L246-L265) `map_fetch_fields`; [mapper.py L240–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L240-L243) `map_fields`

---

<a id="f-model-339"></a>

### F-MODEL-339 · Mapping a child row

`data-model` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

A new row of the mapped type is built under the matching parent table, mapped, its copied `idx` cleared so it is numbered on appending, and appended.

**Evidence** [mapper.py L269–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L269-L277) `map_child_doc`

---

<a id="f-model-340"></a>

### F-MODEL-340 · Metadata is cached per document type

`data-model` · trigger `called-by: all metadata reads (get_meta)` · applies to all documents · confidence high

Metadata is returned from the client cache when caching is allowed, the argument is a type name and an entry exists. Otherwise it is rebuilt and stored under the type name, even when the caller asked for no caching. Clearing removes the entry of one type, or all entries when no type is given.

**Evidence** [meta.py L68–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L68-L89) `get_meta`; [meta.py L92–97](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L92-L97) `clear_meta_cache`; [meta.py L100–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L100-L101) `load_meta`

---

<a id="f-model-341"></a>

### F-MODEL-341 · Bootstrapping metadata from files

`data-model` · trigger `called-by: Meta.load_from_db` · applies to all documents · confidence high

The special definition types are DocField, DocPerm, DocType, Module Def, DocType Action, DocType Link and DocType State. If the stored definition of one of them is not found while its metadata is loaded, the definition is read from the JSON file of that type in the core module of the framework, and its field and permission entries are turned into document objects. For any other type the not-found error propagates. Special types get no full post-processing (only DocPerm receives custom fields), which avoids circular dependencies.

**Refused when**

- A definition of a non-special type is missing: does-not-exist error.

**Evidence** [meta.py L129–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L129-L139) `Meta`; [meta.py L153–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L153-L160) `Meta.load_from_db`; [meta.py L108–123](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L108-L123) `load_doctype_from_file`; [meta.py L162–169](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L162-L169) `Meta.process`

---

<a id="f-model-342"></a>

### F-MODEL-342 · Building and processing metadata

`data-model` · trigger `called-by: get_meta` · applies to all documents · confidence high

Metadata is initialised from a definition object or the stored DocType. For special core types only field caches (and custom fields for DocPerm) are prepared; for others custom fields, property overrides, caches, field order, columns, custom permissions, custom links and actions and the large-table check are applied in that order.

**Evidence** [meta.py L146–151](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L146-L151) `Meta.__init__`; [meta.py L165–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L165-L178) `Meta.process`

---

<a id="f-model-343"></a>

### F-MODEL-343 · Field category selectors

`data-model` · trigger `called-by: validations and display` · applies to all documents · confidence high

Metadata offers field lists by type: Link (excluding the select placeholder option), Data, Phone, Dynamic Link, Select (excluding placeholder options), Attach Image and Code; table fields with or without computed ones; and serialisation of the metadata itself.

**Evidence** [meta.py L184–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L184-L184) `Meta.get_link_fields`; [meta.py L187–187](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L187-L187) `Meta.get_data_fields`; [meta.py L221–221](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L221-L221) `Meta.get_select_fields`; [meta.py L245–245](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L245-L245) `Meta.get_table_fields`; [meta.py L181–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L181-L181) `Meta.as_dict`

---

<a id="f-model-344"></a>

### F-MODEL-344 · Additional field selectors

`data-model` · trigger `called-by: validations` · applies to all documents · confidence high

The Phone, Dynamic Link, Attach Image and Code selectors return the fields of the definition having that field type; the Dynamic Link list is computed once per metadata object.

**Evidence** [meta.py L189–190](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L189-L190) `Meta.get_phone_fields`; [meta.py L192–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L192-L193) `Meta.get_dynamic_link_fields`; [meta.py L217–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L217-L218) `Meta._dynamic_link_fields`; [meta.py L226–227](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L226-L227) `Meta.get_code_fields`; [meta.py L223–224](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L223-L224) `Meta.get_image_fields`

---

<a id="f-model-345"></a>

### F-MODEL-345 · Raw update of a lazy document writes only loaded tables

`data-model` · trigger `called-by: LazyDocument.db_update_all` · applies to all documents · confidence high

A raw update of a lazy document updates the parent row and then, only for tables already loaded on the object, updates each row held. Tables never read are left untouched. Neither validations nor events run here.

**Edge cases**

- Only updates are issued: this step does not itself delete removed rows.

**Evidence** [document.py L4007–4015](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4007-L4015) `LazyDocument.db_update_all`

---

<a id="f-model-346"></a>

### F-MODEL-346 · Client start of a mapped document

`integration` · trigger `client` · applies to all documents with mapping actions · confidence high

Before asking the server to build a mapped document, the browser refuses when the source form has unsaved changes. The source name defaults to that of the open form, and the child rows ticked on the form are sent as the selected rows. A further request is ignored while an earlier result is still being checked by client guards. After the server returns the mapped document without an error, the registered client guards are run one after another; the first that gives a false or empty answer stops the document from being opened, and a guard that throws is only logged and does not block. Otherwise the document is synced into the browser and opened as an unsaved form, with link triggers marked to run when the caller set `run_link_triggers`.

**Refused when**

- The source form has unsaved changes: the user is asked to save first.

**Edge cases**

- A server error leaves the user on the source form and opens nothing.

**Evidence** [create_new.js L361–407](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/create_new.js#L361-L407) `<module>`; [mapper.py L13–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L13-L35) `make_mapped_doc`; [create_new.js L347–359](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/create_new.js#L347-L359) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="f-model-347"></a>

### F-MODEL-347 · Field types that hold a stored value

`data-model` · trigger `called-by:Meta._valid_columns` · applies to all document types · confidence high

A document type's columns are the standard columns plus every non-virtual field whose type is in the data field type list: Currency, Int, Long Int, Float, Percent, Check, Small Text, Long Text, Code, Text Editor, Markdown Editor, HTML Editor, Date, Datetime, Time, Text, Data, Link, Dynamic Link, Password, Select, Rating, Read Only, Attach, Attach Image, Signature, Color, Barcode, Geolocation, Duration, Icon, Phone, Autocomplete and JSON. Fields of any other type get no column.

**Edge cases**

- The special metadata document types take their columns from the database table instead when it exists.

**Evidence** [__init__.py L8–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L8-L43) `<module>`; [meta.py L264–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L264-L269) `Meta._valid_columns`; [meta.py L260–263](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L260-L263) `Meta._valid_columns`

---

<a id="f-model-348"></a>

### F-MODEL-348 · Field types without a value, layout types and table types

`data-model` · trigger `called-by:Meta.get_global_search_fields; called-by:Document.reset_values_if_no_permlevel_access` · applies to all document types · confidence high

The no-value types are Section Break, Column Break, Tab Break, Attachment Gallery, HTML, Table, Table MultiSelect, Button, Image, Fold, Heading and Vue Component. The display-only types are the same list without Table and Table MultiSelect, and the table types are exactly Table and Table MultiSelect. No-value fields are never global-search fields and never fetch a value from a link; display-only fields are never reset for lack of field-level permission.

**Evidence** [__init__.py L53–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L53-L80) `<module>`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`; [meta.py L247–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L247-L253) `Meta.get_global_search_fields`; [meta.py L1069–1074](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1069-L1074) `_get_fetch_from_link_fieldname`; [document.py L3655–3663](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3655-L3663) `Document.reset_values_if_no_permlevel_access`

---

<a id="f-model-349"></a>

### F-MODEL-349 · Labels of standard fields

`data-model` · trigger `called-by:Meta.get_label` · applies to all document types · confidence high

Standard fields carry fixed labels: `name` is ID, `creation` Created On, `modified` Last Updated On, `modified_by` Last Updated By, `owner` Created By, `docstatus` Document Status, `idx` Index, `_user_tags` Tags, `_liked_by` Liked By and `_assign` Assigned To. A declared field's own label wins in the plain label lookup, the standard label wins in the translated lookup, and an unknown field is labelled No Label.

**Edge cases**

- A declared field without a label gives no label in the plain lookup.

**Evidence** [meta.py L48–59](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L48-L59) `<module>`; [meta.py L301–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L301-L309) `Meta.get_label`; [meta.py L311–316](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L311-L316) `Meta.get_translated_label`

---

<a id="f-model-350"></a>

### F-MODEL-350 · Log-like document types are left out of automation

`automation` · trigger `called-by:set_new_name; on_update` · applies to all document types · confidence high

Version, Error Log, Scheduled Job Log, Event Sync Log, Event Update Log, Access Log, View Log, Activity Log, Energy Point Log, Notification Log, Email Queue, DocShare, Document Follow and Console Log are log types. Assignment rules are not applied to them, they cannot be followed, and Document Naming Rules are not applied to them (nor to metadata types, DefaultValue or Patch Log).

**Evidence** [__init__.py L127–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L127-L142) `<module>`; [naming.py L243–246](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L243-L246) `set_naming_from_document_naming_rule`; [assignment_rule.py L281–289](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L281-L289) `apply`; [document_follow.py L44–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/document_follow.py#L44-L52) `_follow_document`

---

<a id="f-model-351"></a>

### F-MODEL-351 · Naming series characters and placeholders

`naming` · trigger `called-by:NamingSeries.validate; called-by:_format_autoname` · applies to all document types · confidence high

A naming series may contain only letters, digits and underscore, hyphen, space, slash, dot, hash and curly braces. In a format-style naming rule each braced placeholder of word characters, spaces, bars or hashes is replaced by its parsed value and the rest is kept. When series parts are assembled, text is added as it is, a whole decimal number without decimals, and other numbers, dates, times and durations as trimmed text.

**Refused when**

- A naming series contains a character outside the allowed set.

**Evidence** [naming.py L24–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L24-L37) `<module>`; [naming.py L65–71](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L65-L71) `NamingSeries.validate`; [naming.py L611–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L611-L619) `_format_autoname`; [naming.py L383–388](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L383-L388) `parse_naming_series`

---

<a id="f-model-352"></a>

### F-MODEL-352 · Which fields count as masked for a user

`permission` · trigger `called-by: list queries, document loading and saving, form metadata and print formatting (get_masked_fields)` · applies to all documents · confidence high

A field is masked for a user when its definition has `mask` set and its permission level (`permlevel`) is not among the levels at which one of the user roles grants `mask`, using the permissions of the parent type for a child type. The Administrator never has masked fields. Each returned definition is a copy marked `mask_readonly`. The list is cached per document type, parent type and session user.

**Evidence** [meta.py L195–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L195-L214) `Meta.get_masked_fields`; [meta.py L746–754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L746-L754) `Meta.get_permlevel_access`; [meta.py L756–763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L756-L763) `Meta.get_permissions`

---

<a id="f-model-354"></a>

### F-MODEL-354 · Global search fields

`data-model` · trigger `called-by: global search indexing and rebuilding (get_global_search_fields)` · applies to all documents · confidence high

The global search fields are the fields flagged `in_global_search` whose type holds a value (not a layout or table type). When the type sets `show_name_in_global_search`, an entry for `name` labelled Name is added at the end.

**Evidence** [meta.py L247–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L247-L253) `Meta.get_global_search_fields`

---

<a id="f-model-355"></a>

### F-MODEL-355 · Database columns of a type

`data-model` · trigger `called-by: metadata processing, bulk insert and loading (get_valid_columns)` · applies to all documents · confidence high

The columns of a special definition type whose table exists are read from the database table, leaving out `_comments`. For every other type, and for a special type without a table, they are the standard default fields (without `doctype`) plus every non-virtual field with a value-holding data type, plus `parent`, `parentfield` and `parenttype` for a child table. The result is computed once per metadata object.

**Evidence** [meta.py L258–273](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L258-L273) `Meta._valid_columns`; [meta.py L128–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L128-L128) `Meta`; [__init__.py L98–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L98-L98) `<module>`

---

<a id="f-model-356"></a>

### F-MODEL-356 · Fields that are serialised

`data-model` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

The fields written from a document are like its columns but include virtual data fields: standard default fields, every field with a data type, and the parent linkage fields for a child table. During installation or migration the special definition types use the real table columns instead. The list is computed once per metadata object.

**Evidence** [meta.py L278–289](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L278-L289) `Meta._valid_fields`; [meta.py L275–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L275-L276) `Meta.get_valid_fields`

---

<a id="f-model-357"></a>

### F-MODEL-357 · Field and option lookups

`data-model` · trigger `called-by: validations and messages` · applies to all documents · confidence high

A field definition is looked up by field name, giving nothing when unknown; an existence test uses the same map of fields by name. Asking for the options of a field reads them from its definition and therefore fails for an unknown field name. Labels are covered by [F-MODEL-349](/kb/rules/f-model-3/#f-model-349).

**Evidence** [meta.py L291–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L291-L294) `Meta.get_field`; [meta.py L296–299](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L296-L299) `Meta.has_field`; [meta.py L318–319](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L318-L319) `Meta.get_options`; [meta.py L514–516](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L514-L516) `Meta._fields`

---

<a id="f-model-358"></a>

### F-MODEL-358 · Target type of a link field

`data-model` · trigger `called-by: get_link_doctype (no caller found in the framework application)` · applies to all documents · confidence high

For a Link field the target type is the field `options`. For a Dynamic Link field the lookup returns the `options` of the controlling field named in `options`, which describes that selector field and is not the type chosen on a particular record. Other field types give nothing, and an unknown field name fails.

**Evidence** [meta.py L321–328](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L321-L328) `Meta.get_link_doctype`; [meta.py L318–319](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L318-L319) `Meta.get_options`

---

<a id="f-model-359"></a>

### F-MODEL-359 · Search fields of a type

`data-model` · trigger `called-by: search` · applies to all documents · confidence high

The comma-separated `search_fields` (default name) are trimmed and name is always included.

**Evidence** [meta.py L331–336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L331-L336) `Meta.get_search_fields`

---

<a id="f-model-360"></a>

### F-MODEL-360 · Fields fetched through a link

`data-model` · trigger `called-by: link validation, client fetch helpers and DocType update (get_fields_to_fetch)` · applies to all documents · confidence high

A field is fetched through a link when its type holds a value and its `fetch_from` contains a dot; the text before the first dot names the link field. Asked for one link field, all fields naming it are returned, without checking that it is a link field. Asked for none, the result is every field whose named link field is a Link field with options other than the Select placeholder.

**Evidence** [meta.py L338–349](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L338-L349) `Meta.get_fields_to_fetch`; [meta.py L351–358](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L351-L358) `Meta._fields_to_fetch_by_link`; [meta.py L1069–1074](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1069-L1074) `_get_fetch_from_link_fieldname`; [meta.py L183–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L183-L184) `Meta.get_link_fields`

---

<a id="f-model-361"></a>

### F-MODEL-361 · List view, custom, link-to-validate and translatable fields

`data-model` · trigger `called-by: list views, link validation, translation` · applies to all documents · confidence high

List fields are the name, the in-list-view data fields and the title field if missing. Custom fields are those marked `is_custom_field`. Link validation covers Link and Dynamic Link fields. Translatable fields are those flagged `translatable`; asking about an unknown field gives nothing.

**Evidence** [meta.py L365–370](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L365-L370) `Meta.get_list_fields`; [meta.py L373–373](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L373-L373) `Meta.get_custom_fields`; [meta.py L393–394](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L393-L394) `Meta.is_translatable`; [meta.py L388–388](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L388-L388) `Meta.get_translatable_fields`

---

<a id="f-model-362"></a>

### F-MODEL-362 · Title field fallback

`defaulting` · trigger `called-by: titles and rename (get_title_field)` · applies to all documents · confidence high

The title field is the configured `title_field`, else a field named title if the type has one, else the name.

**Evidence** [meta.py L378–384](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L378-L384) `Meta.get_title_field`

---

<a id="f-model-363"></a>

### F-MODEL-363 · Naming series options and workflow of a type

`data-model` · trigger `called-by: naming and save` · applies to all documents · confidence high

The naming series options are the lines of the options of the `naming_series` field, split at newlines, so blank lines stay as empty entries; a type without that field gives an empty list. The workflow of a type is the name of the active Workflow whose `document_type` is the type, cached per type (an absent workflow is cached as empty).

**Evidence** [meta.py L399–406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L399-L406) `Meta.get_naming_series_options`; [meta.py L396–397](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L396-L397) `Meta.get_workflow`; [workflow.py L35–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/workflow.py#L35-L41) `get_workflow_name`

---

<a id="f-model-364"></a>

### F-MODEL-364 · Custom fields are merged into metadata

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

When the Custom Field table exists, all Custom Field records with `dt` equal to the type are read in `idx` order, marked `is_custom_field`, and appended after the standard fields; their final position is set by field sorting.

**Evidence** [meta.py L408–424](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L408-L424) `Meta.add_custom_fields`

---

<a id="f-model-365"></a>

### F-MODEL-365 · Property setters override metadata

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

When the Property Setter table exists, each record with `doc_type` equal to the type overrides one property with its value converted to the declared `property_type`. The target is the type itself, the first field whose name equals `field_name`, or the first link, action or state whose row name equals `row_name`. Records with no matching target are ignored. No ordering is requested, so with two records for one property the database order decides which wins.

**Evidence** [meta.py L426–466](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L426-L466) `Meta.apply_property_setters`

---

<a id="f-model-366"></a>

### F-MODEL-366 · Custom links, actions and states and their order

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

Link, action and state rows of the type marked `custom` = 1 are appended to the `links`, `actions` and `states` lists. When a saved order exists for a list (a JSON list of row names held under the list name with the suffix `_order`), rows are arranged in that order, unknown names are dropped, and rows not listed are added at the end in their previous order.

**Evidence** [meta.py L468–493](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L468-L493) `Meta.add_custom_links_and_actions`

---

<a id="f-model-367"></a>

### F-MODEL-367 · Large table heuristic

`calculation` · trigger `called-by: Meta.process` · applies to all documents · confidence high

A type is marked as large only when it is not a child table, its table exists, the estimated row count is greater than 100,000, and the `creation` time of its newest row is later than 30 days before now. Otherwise `is_large_table` is false.

**Evidence** [meta.py L495–512](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L495-L512) `Meta.check_if_large_table`; [meta.py L64–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L64-L65) `<module>`

---

<a id="f-model-368"></a>

### F-MODEL-368 · Metadata field caches

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

Each metadata object caches its fields by name, its table fields, its non-virtual table fields and the child type of each. For the `DocType` definition itself the table fields are a fixed list (fields, permissions, actions, links and states) and all count as non-virtual.

**Evidence** [meta.py L514–516](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L514-L516) `Meta._fields`; [meta.py L518–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L518-L523) `Meta._table_fields`; [meta.py L525–530](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L525-L530) `Meta._non_computed_table_fields`; [meta.py L532–534](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L532-L534) `Meta._table_doctypes`; [meta.py L536–538](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L536-L538) `Meta._non_computed_table_doctypes`; [meta.py L540–545](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L540-L545) `Meta.init_field_caches`; [document.py L93–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L93-L99) `<module>`

---

<a id="f-model-369"></a>

### F-MODEL-369 · Field order from a saved order

`data-model` · trigger `called-by: Meta.process (sort_fields)` · applies to all documents · confidence high

A saved `field_order` (JSON list) is first reduced to fields that exist. If it then holds as many entries as there are fields it is applied directly. Otherwise, when the first field of the definition is missing from it, the standard fields preceding the first listed one are put in front; if a custom field or the end of the list is reached before any listed standard field, the saved order is discarded and only those leading standard fields are kept as the starting order.

**Evidence** [meta.py L547–583](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L547-L583) `Meta.sort_fields`

---

<a id="f-model-370"></a>

### F-MODEL-370 · Placing unordered and custom fields

`calculation` · trigger `called-by: Meta.sort_fields` · applies to all documents · confidence high

Fields missing from the starting order are placed next. A standard field goes after the field preceding it in the definition; when there is no starting order it is simply appended. A custom field goes after its `insert_after` target, or to the very front when it has none. For a Section Break the target moves forward to just before the next Section Break; for a Column Break to just before the next Section Break or Column Break; for a Tab Break to just before the next Tab Break.

**Edge cases**

- Several custom fields without `insert_after` end up in reverse order at the front.

**Evidence** [meta.py L585–626](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L585-L626) `Meta.sort_fields`

---

<a id="f-model-371"></a>

### F-MODEL-371 · Resolving insert-after chains and numbering

`calculation` · trigger `called-by: Meta.sort_fields` · applies to all documents · confidence high

Pending fields are inserted, in the order collected, right after their target as soon as the target is in the order, repeating while any insertion succeeds, so chains of insert-after references resolve. Fields whose target never appears are added at the end. All fields are then renumbered `idx` from 1 and the field list is replaced in that order.

**Evidence** [meta.py L1041–1063](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1041-L1063) `_update_field_order_based_on_insert_after`; [meta.py L628–636](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L628-L636) `Meta._update_fields_based_on_order`

---

<a id="f-model-372"></a>

### F-MODEL-372 · Custom permissions replace standard ones

`permission` · trigger `called-by: Meta.process` · applies to all documents · confidence high

Except during patch or install, for types other than child tables, DocType, DocField, DocPerm and Custom DocPerm, any Custom DocPerm rows replace the whole permission list.

**Evidence** [meta.py L640–651](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L640-L651) `Meta.set_custom_permissions`

---
