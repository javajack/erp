---
title: "F-MODEL: rules 241 to 360"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-241"></a>

### F-MODEL-241 · Filter syntax for child rows

`calculation` · trigger `called-by: Document.get` · applies to all documents · confidence high

In a row filter, True means the value is present, False means it is None, a string starting with a caret means begins-with, a list or tuple gives an operator and value, and anything else means equality. A row must satisfy all filters; row order is kept and the search stops at the limit.

**Evidence** [document.py L3722–3753](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3722-L3753) `_filter`

---

<a id="f-model-242"></a>

### F-MODEL-242 · Assigning and deleting a single value

`data-model` · trigger `called-by: all code writing document values` · applies to all documents · confidence high

Setting a reserved key is silently ignored. Setting a table field (unless `as_value`) replaces the rows with ones built from the value, or an empty list for an empty value; any other key is stored as is. `delete_key` removes a key if present.

**Evidence** [document.py L2470–2482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2470-L2482) `Document.set`; [document.py L2484–2486](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2484-L2486) `Document.delete_key`

---

<a id="f-model-243"></a>

### F-MODEL-243 · Appending a child row and numbering rows

`data-model` · trigger `called-by: controller, mapping and client data loading` · applies to all documents · confidence high

Appending adds a row (an empty one if no value) to a table. At the end (position -1) it keeps an existing non-zero `idx`, otherwise it is numbered with the new row count; inserted at a specific position, all rows are renumbered from 1. The row holds a weak reference to its parent. `extend` appends each item of an iterable.

**Refused when**

- `extend` is given something that is not iterable: a value error.

**Evidence** [document.py L2498–2522](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2498-L2522) `Document.append`; [document.py L2542–2548](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2542-L2548) `Document.extend`

---

<a id="f-model-244"></a>

### F-MODEL-244 · Removing a child row

`data-model` · trigger `called-by: controller code (remove)` · applies to all documents · confidence high

A row that has a `parentfield` is removed from that table and the remaining rows are renumbered from 1; a row without one is ignored. The database row is deleted only at the next save.

**Evidence** [document.py L2554–2559](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2554-L2559) `Document.remove`

---

<a id="f-model-245"></a>

### F-MODEL-245 · Building a child row object

`data-model` · trigger `called-by: Document.append` · applies to all documents · confidence high

A dictionary value becomes a document of the table's child type using that type's controller, with no child tables of its own; a ready document object is used as is. The row's parent, parent type and table field are set from this document, a missing status becomes draft, and a row without a name is marked new and given a random temporary name of 10 characters.

**Refused when**

- The key is not a table field and the value is not a document: an attribute error.

**Evidence** [document.py L2562–2588](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2562-L2588) `Document._init_child`

---

<a id="f-model-246"></a>

### F-MODEL-246 · Which table fields a document has

`data-model` · trigger `called-by: document loading, saving and value assignment` · applies to all documents · confidence high

A DocType definition has the fixed tables fields, permissions, actions, links and states; those row types have no child tables; every other type takes its tables from its metadata. Lists that exclude computed tables, or optionally include them, are used by different steps.

**Evidence** [document.py L2592–2598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2592-L2598) `Document._table_fieldnames`; [document.py L2602–2605](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2602-L2605) `Document._non_computed_table_fieldnames`; [document.py L2613–2620](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2613-L2620) `Document._get_table_fields`; [document.py L93–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L93-L106) `<module>`

---

<a id="f-model-247"></a>

### F-MODEL-247 · Virtual field formulas are evaluated in a restricted sandbox

`calculation` · trigger `called-by: value serialisation of virtual fields` · applies to all documents · confidence high

A virtual field's formula is evaluated as a restricted expression with the document available as `doc`.

**Evidence** [document.py L2623–2629](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2623-L2629) `Document._evaluate_virtual_field_options`

---

<a id="f-model-248"></a>

### F-MODEL-248 · Parent of a child row object

`data-model` · trigger `called-by: permission-level value reset and controller code (parent_doc)` · applies to all documents · confidence high

A child row gives access to its parent document through `parent_doc`: a weak reference is dereferenced, a direct document reference is returned as is, and otherwise the result is empty. The property can be assigned, and deleting it sets the reference to empty. A collected parent therefore yields nothing.

**Evidence** [document.py L2524–2539](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2524-L2539) `Document.parent_doc`

---

<a id="f-model-249"></a>

### F-MODEL-249 · Which fields are written when a document is serialised

`data-model` · trigger `called-by: db_insert, db_update, as_dict, update_single, field validations (get_valid_dict)` · applies to all documents · confidence high

The serialised values of a document cover exactly the type's valid fields. A truthy value of a field marked as masked (flag `masked_fieldnames`) is passed through unchanged so the placeholder is not cast to zero. When `sanitize` is false, a None value is copied as None without any coercion.

**Evidence** [document.py L2639–2652](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2639-L2652) `Document.get_valid_dict`; [document.py L2637–2637](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2637-L2637) `Document.get_valid_dict`

---

<a id="f-model-250"></a>

### F-MODEL-250 · Virtual fields in serialised values

`calculation` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

A virtual field is left out when the caller asks to ignore virtual fields or the user is not permitted to see it. Otherwise its value comes from a controller property of the same name if one exists, else from evaluating the formula in the field options, else from the stored attribute.

**Evidence** [document.py L2654–2666](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2654-L2666) `Document.get_valid_dict`

---

<a id="f-model-251"></a>

### F-MODEL-251 · Value coercion by field type when serialising

`defaulting` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

Values are coerced by field type: Check becomes 1 or 0; a non-integer Int is converted to an integer (empty becomes 0); a dictionary in a JSON field is encoded compactly; a non-decimal Float, Currency or Percent value is converted to a decimal (empty becomes 0); a non-string, non-None Read Only value becomes a string. A list in a non-table field is refused.

**Refused when**

- A non-table field holds a list: refused, naming the field.

**Evidence** [document.py L2668–2685](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2668-L2685) `Document.get_valid_dict`; [__init__.py L45–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L45-L45) `<module>`

---

<a id="f-model-252"></a>

### F-MODEL-252 · Blank values stored as null, date strings and not-null defaults

`defaulting` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

An empty string in a Datetime, Date or Time field, or a blank (whitespace only) value in a unique field, becomes None. On sqlite, when dates are to be returned as strings, a string in a Datetime or Date field is parsed first, and date and time values are then turned into strings. With `ignore_nulls`, None values of non-virtual fields are omitted. A remaining None in a non-nullable field is replaced by the field default, or else by the empty value for its type.

**Evidence** [document.py L2687–2716](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2687-L2716) `Document.get_valid_dict`; [defaults.py L10–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/defaults.py#L10-L30) `get_not_null_defaults`; [__init__.py L46–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L46-L46) `<module>`

---

<a id="f-model-253"></a>

### F-MODEL-253 · Child tables and standard columns are initialised

`defaulting` · trigger `called-by: document construction and Single loading` · applies to all documents · confidence high

Every non-computed table field that is unset becomes an empty list. A missing document status becomes draft, a missing `idx` becomes 0, and every valid column not yet present is created with value None.

**Evidence** [document.py L2724–2731](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2724-L2731) `Document.init_child_tables`; [document.py L2736–2744](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2736-L2744) `Document.init_valid_columns`

---

<a id="f-model-254"></a>

### F-MODEL-254 · Columns of a document type are cached per request

`data-model` · trigger `called-by: Document.init_valid_columns` · applies to all documents · confidence high

The column list of a type is cached for the request. For DocType and its row types it is read from the actual database table; for all others it comes from the metadata.

**Evidence** [document.py L2747–2759](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2747-L2759) `Document.get_valid_columns`

---

<a id="f-model-255"></a>

### F-MODEL-255 · Unsaved marker decides whether a document is new

`state` · trigger `called-by: all save logic` · applies to all documents · confidence high

A document is treated as new, not yet stored, exactly when its `__islocal` marker is truthy; otherwise it is treated as already saved.

**Evidence** [document.py L2761–2762](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2761-L2762) `Document.is_new`

---

<a id="f-model-256"></a>

### F-MODEL-256 · Document status is always one of the status values with draft default

`state` · trigger `called-by: any read or write of docstatus` · applies to all documents · confidence high

Reading or assigning the document status converts the value to the status type; a missing or empty value means 0 (draft). The conversion does not reject numbers other than the three known ones.

**Evidence** [document.py L2765–2779](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2765-L2779) `Document.docstatus`

---

<a id="f-model-257"></a>

### F-MODEL-257 · Dictionary form of a document

`data-model` · trigger `called-by: responses, comparisons, copying (as_dict, as_json)` · applies to all documents · confidence high

The dictionary form holds the valid field values, the `doctype` and each table field as a list of row dictionaries (computed tables can be excluded at the top level). Options remove the standard default fields, remove the parent linkage fields, or omit private properties. Otherwise non-empty `_user_tags`, `__islocal`, `__onload`, `_liked_by`, `__run_link_triggers` and `__unsaved` are added. `as_json` encodes this form.

**Evidence** [document.py L2791–2832](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2791-L2832) `Document.as_dict`; [document.py L2834–2835](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2834-L2835) `Document.as_json`

---

<a id="f-model-258"></a>

### F-MODEL-258 · Looking up table fields and child types

`data-model` · trigger `called-by: mapping and child handling` · applies to all documents · confidence high

The child type of a table field is looked up by field name, and the reverse lookup returns the first table field whose child type matches, or nothing.

**Evidence** [document.py L2837–2838](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2837-L2838) `Document.get_table_field_doctype`; [document.py L2841–2848](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2841-L2848) `Document.get_parentfield_of_doctype`

---

<a id="f-model-259"></a>

### F-MODEL-259 · Name and owner are assigned before an insert

`naming` · trigger `called-by: db_insert, bulk child insert` · applies to all documents · confidence high

A row without a name is named by the naming engine; a row without a creation time gets creation and modification set to now and owner and last modifier set to the session user.

**Evidence** [document.py L2859–2865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2859-L2865) `Document._set_name_and_owner_for_insert`

---

<a id="f-model-260"></a>

### F-MODEL-260 · Inserting a row and handling ignored duplicates per database

`data-model` · trigger `called-by: Document.insert, child inserts, db_update of new rows` · applies to all documents · confidence high

The insert writes the serialised non-virtual values (null values omitted only for DocType and its row types). On postgres, when duplicates are to be ignored or names are random hashes and fewer than 5 retries have happened, the statement skips conflicts: only on `name` for hash naming, otherwise on any unique index. On sqlite with `ignore_if_duplicate`, conflicts on `name` are skipped. After a successful insert the document is marked saved.

**Evidence** [document.py L2875–2917](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2875-L2917) `Document.db_insert`; [document.py L2956–2956](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2956-L2956) `Document.db_insert`

---

<a id="f-model-261"></a>

### F-MODEL-261 · Duplicate key errors on insert

`validation` · trigger `called-by: Document.db_insert` · applies to all documents · confidence high

A primary-key collision with hash naming leads to a new name and another try. Otherwise it is reported as a duplicate name unless `ignore_if_duplicate` is set. A unique-index violation is likewise ignored if requested; on sqlite, if a record with this name exists it is reported as a duplicate name, else as a uniqueness violation. A postgres hash insert that returns no name is treated as a collision. Other errors propagate.

**Refused when**

- Primary key already used: a duplicate-entry error saying the record exists.
- Unique index violated by an existing name on sqlite: a duplicate-entry error.
- Other unique violation: a unique-validation error.

**Evidence** [document.py L2918–2954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2918-L2954) `Document.db_insert`

---

<a id="f-model-262"></a>

### F-MODEL-262 · Hash name collisions are retried a limited number of times

`naming` · trigger `called-by: Document.db_insert` · applies to all documents · confidence high

Each collision increments a retry counter; on reaching 5 the error is raised, otherwise the name is cleared and the insert repeated.

**Refused when**

- The fifth collision: the failure is raised.

**Evidence** [document.py L2852–2856](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2852-L2856) `Document._handle_hash_conflict`

---

<a id="f-model-263"></a>

### F-MODEL-263 · Updating a stored row

`data-model` · trigger `called-by: Document._save, child synchronisation` · applies to all documents · confidence high

A new or unnamed row is inserted instead. Otherwise all serialised non-virtual values except `name` (so that a changed letter case is not written) are updated for the row with that name; a missing row is not detected.

**Evidence** [document.py L2959–2982](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2959-L2982) `Document.db_update`

---

<a id="f-model-264"></a>

### F-MODEL-264 · Too-long and non-unique values on update

`validation` · trigger `called-by: Document.db_update` · applies to all documents · confidence high

A database data-too-long error naming a column is turned into a message about the field's label suggesting a shorter value or a Long Text field. A unique-index violation raises the uniqueness error; other errors propagate. A too-long error whose column cannot be parsed, and that is not a unique violation, propagates too.

**Refused when**

- A value exceeds its column: refused naming the field.
- A unique index is violated: a unique-validation error.

**Evidence** [document.py L2984–3001](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2984-L3001) `Document.db_update`

---

<a id="f-model-265"></a>

### F-MODEL-265 · Unique violation message

`validation` · trigger `called-by: db_insert, db_update` · applies to all documents · confidence high

On mariadb the key name is taken from the error text, translated to its column through the table's unique indexes (kept as is when not found), and a message says the field label (or name) must be unique. On every database a unique-validation error is raised.

**Refused when**

- Unique constraint violated: the unique-validation error.

**Evidence** [document.py L3012–3027](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3012-L3027) `Document.show_unique_validation_message`; [document.py L3042–3055](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3042-L3055) `Document.get_field_name_by_key_name`; [document.py L3066–3068](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3066-L3068) `Document.get_label_from_fieldname`

---

<a id="f-model-266"></a>

### F-MODEL-266 · Raw update of parent and all rows

`data-model` · trigger `called-by: controller code (db_update_all)` · applies to all documents · confidence high

Updates the parent row and every row of every non-computed child table directly, without validation, events or deletion of removed rows. Lazily loaded documents only update tables that were actually loaded.

**Evidence** [document.py L3006–3009](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3006-L3009) `Document.db_update_all`; [document.py L4009–4015](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4009-L4015) `LazyDocument.db_update_all`

---

<a id="f-model-267"></a>

### F-MODEL-267 · Touching the modification time

`data-model` · trigger `called-by: controller code (update_modified)` · applies to all documents · confidence high

Sets `modified` to now on the object and stores only that value, in the singles store for Single types or on the row otherwise; the last modifier is left unchanged.

**Evidence** [document.py L3072–3076](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3072-L3076) `Document.update_modified`

---

<a id="f-model-268"></a>

### F-MODEL-268 · Numeric coercion of loaded Single values

`defaulting` · trigger `called-by: Document.load_from_db for Single types` · applies to all documents · confidence high

Check fields are always converted to integers; other numeric values are converted only when present: Int to integer, Float, Currency and Percent to decimal (Long Int values are left as they are). The document status is normalised.

**Evidence** [document.py L3079–3091](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3079-L3091) `Document._fix_numeric_types`; [__init__.py L82–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L82-L82) `<module>`

---

<a id="f-model-269"></a>

### F-MODEL-269 · Mandatory check per field and its messages

`validation` · trigger `called-by: Document._validate_mandatory` · applies to all documents · confidence high

Each required field is missing when its value is None or an empty list or lacks content: Text Editor and HTML Code fields count text or an image, Check fields always count, others need text after stripping markup. For child types `parent` and `parenttype` are also required. Messages distinguish an empty table, a child row (with its number) and a plain field.

**Evidence** [document.py L3125–3137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3137) `Document._get_missing_mandatory_fields`; [document.py L3110–3123](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3110-L3123) `Document._get_missing_mandatory_fields.has_content`; [document.py L3096–3108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3096-L3108) `Document._get_missing_mandatory_fields.get_msg`

---

<a id="f-model-270"></a>

### F-MODEL-270 · Links to verify and link popularity counting

`validation` · trigger `called-by: Document._validate_links` · applies to all documents · confidence high

Every Link and Dynamic Link field with a value is examined; the value must be a string or integer (otherwise an assertion fails). For targets that are not child tables a usage count is noted. The document counts as submittable when its own type is or the caller says the parent is.

**Refused when**

- A link field holds another kind of value: an assertion error.

**Evidence** [document.py L3142–3164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3142-L3164) `Document.get_invalid_links`; [meta.py L361–362](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L361-L362) `Meta._link_fields_to_validate`

---

<a id="f-model-271"></a>

### F-MODEL-271 · Invalid and cancelled link detection with case correction

`validation` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

After looking up the target, a non-virtual link field is overwritten with the stored name (which preserves the target's letter case, or empties it if not found). A target that is not found is listed as invalid. A found target with status cancelled is listed as cancelled when both the linking and target types are submittable, except for `amended_from`. Row numbers are included for child rows.

**Evidence** [document.py L3169–3188](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3169-L3188) `Document.get_invalid_links`; [document.py L3144–3149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3144-L3149) `Document.get_invalid_links.get_msg`

---

<a id="f-model-272"></a>

### F-MODEL-272 · Values fetched from a linked record on save

`defaulting` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

Fields whose `fetch_from` points through the link are read from the target, except those marked `fetch_if_empty` that already have a value. They are written when the document is new or not submitted, or when the field has `allow_on_submit`. The status column is also read when both types are submittable.

**Evidence** [document.py L3207–3216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3207-L3216) `Document._get_link_values_to_fetch`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [meta.py L345–346](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L345-L346) `Meta.get_fields_to_fetch`

---

<a id="f-model-273"></a>

### F-MODEL-273 · Link field target type and prerequisites

`validation` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

A Link field's target is its options; a Dynamic Link's target is the value of the field named in its options. Discovering a dynamic target type also refreshes the dynamic link cache if it is new.

**Refused when**

- A Link field has no options: refused.
- A Dynamic Link's type field is empty: the user is told to set it first.

**Evidence** [document.py L3191–3201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3191-L3201) `Document._get_link_doctype`

---

<a id="f-model-274"></a>

### F-MODEL-274 · How the link target row is read

`data-model` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

A virtual target type is read as a full document. Otherwise a prefetched row is used if present; else a cached value read is made and, if it finds nothing, repeated uncached because misses are cached. A missing target yields all requested values as None, and for a Single target the name is the type name.

**Evidence** [document.py L3219–3237](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3219-L3237) `Document._get_link_values`

---

<a id="f-model-275"></a>

### F-MODEL-275 · Writing a fetched value

`defaulting` · trigger `called-by: Document.get_invalid_links` · applies to all documents · confidence high

The value of the source field is copied to the target field. When the target field is Small Text, Text or Data and the source field is a Text Editor, markup is stripped and entities unescaped.

**Refused when**

- For those target types the source field does not exist: a wrong fetch-from error names the target field.

**Evidence** [document.py L3240–3260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3240-L3260) `Document.set_fetch_from_value`; [meta.py L971–981](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L971-L981) `get_default_df`

---

<a id="f-model-276"></a>

### F-MODEL-276 · Select values must be one of the options

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Except during data import, every Select field other than `naming_series` that has a value and options is trimmed of surrounding whitespace and must equal one of the newline-separated options. In tests, values beginning with _T- are tolerated.

**Refused when**

- Value not among the options: refused, listing the allowed values and the row number for child rows.

**Evidence** [document.py L3263–3290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3263-L3290) `Document._validate_selects`

---

<a id="f-model-277"></a>

### F-MODEL-277 · Phone number fields need a valid international number

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Every Phone-type field with a value must parse as a valid phone number including its country code.

**Refused when**

- No valid country code: the user is asked to select one.
- Otherwise invalid: invalid phone number.

**Evidence** [document.py L3303–3305](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3303-L3305) `Document._validate_data_fields`; [__init__.py L196–215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L196-L215) `validate_phone_number_with_country_code`

---

<a id="f-model-278"></a>

### F-MODEL-278 · Format validation of Data fields

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Non-empty Data fields are validated by their option, unless the field was previously a different field type (`oldfieldtype`). Email: each address split on commas or newlines must be well formed, except when both owner and value are standard users. Name: a person-name pattern. Phone: up to 20 digits, spaces and punctuation. URL: needs a scheme with host or path, or a leading slash. IBAN: must be a valid IBAN.

**Refused when**

- Invalid email address.
- Invalid person name.
- Invalid phone number.
- Invalid URL.
- Invalid IBAN.

**Evidence** [document.py L3308–3336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3308-L3336) `Document._validate_data_fields`; [__init__.py L324–334](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L324-L334) `validate_url`; [__init__.py L48–49](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L48-L49) `<module>`

---

<a id="f-model-279"></a>

### F-MODEL-279 · Stand-alone check of set-once fields against the database

`validation` · trigger `called-by: no caller found in the framework (_validate_constants)` · applies to all documents · confidence medium

This alternative check compares each set-once field with the stored value (Date and Datetime as strings), skipping imports, new documents and the flag `ignore_validate_constants`. The active enforcement is the in-memory comparison in the save validations.

**Refused when**

- A set-once field differs: cannot-change-constant error.

**Open questions**

- No caller was found in the framework application.

**Evidence** [document.py L3339–3360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3339-L3360) `Document._validate_constants`

---

<a id="f-model-280"></a>

### F-MODEL-280 · Text length limits

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Except during install and for Single types, each non-Check field stored as a varchar column may not exceed the field's `length` or else the column type's default length.

**Refused when**

- The value is longer than the limit: a length-exceeded error.

**Evidence** [document.py L3363–3386](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3363-L3386) `Document._validate_length`

---

<a id="f-model-281"></a>

### F-MODEL-281 · Integer range limits

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

For fields stored as integer columns the absolute value may not exceed the maximum of the column type (smallint, int or bigint); a field with `length` above 11 is treated as bigint.

**Refused when**

- Out of range: a length-exceeded error.

**Evidence** [document.py L3388–3395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3388-L3395) `Document._validate_length`; [document.py L91–91](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L91-L91) `<module>`

---

<a id="f-model-282"></a>

### F-MODEL-282 · Length error wording

`validation` · trigger `called-by: Document._validate_length` · applies to all documents · confidence high

The refusal names the type and document (or type and row number for child rows), the field label, the value and the maximum.

**Refused when**

- Raised whenever a limit is exceeded.

**Evidence** [document.py L3421–3432](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3421-L3432) `Document.throw_length_exceeded_error`

---

<a id="f-model-283"></a>

### F-MODEL-283 · Python code fields must compile

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Code fields with option Python must compile as a script and those with option PythonExpression as a single expression; empty values pass. A syntax error is refused with line and position; other compile problems only warn.

**Refused when**

- Syntax error in the code.

**Evidence** [document.py L3398–3406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3398-L3406) `Document._validate_code_fields`; [data.py L2833–2853](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2833-L2853) `validate_python_code`

---

<a id="f-model-284"></a>

### F-MODEL-284 · Naming field stays equal to the name

`naming` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

When the naming rule is field-based and the document has a name, the source field is overwritten with the name, converted to the field's type, if they differ. A user edit of that field is therefore undone.

**Evidence** [document.py L3410–3417](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3410-L3417) `Document._sync_autoname_field`

---

<a id="f-model-285"></a>

### F-MODEL-285 · Protected values after submit

`validation` · trigger `called-by: Document.validate_update_after_submit` · applies to all documents · confidence high

The stored document is read fresh. Every key that is a non-virtual field without `allow_on_submit`, truthy now or stored, must be unchanged; tables are compared by row count and stored clock times converted to time spans.

**Refused when**

- A protected field changed: an update-after-submit error with the old and new values.

**Evidence** [document.py L3436–3469](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3436-L3469) `Document._validate_update_after_submit`

---

<a id="f-model-286"></a>

### F-MODEL-286 · Which values are sanitised against script injection

`validation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Except during install, only non-empty strings containing an angle bracket are considered; markdown-marked content without HTML tags is skipped. Fields are skipped if they ignore the XSS filter, are Email Data, Small Text or Text, are Attach, Attach Image, Barcode, Code or JSON, the document is cancelled, the field is locked on update-after-submit, or it is set-once on an existing non-child document.

**Evidence** [document.py L3476–3508](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3476-L3508) `Document._sanitize_content`

---

<a id="f-model-287"></a>

### F-MODEL-287 · How unsafe markup is cleaned

`calculation` · trigger `called-by: Document._sanitize_content` · applies to all documents · confidence high

Values with complete HTML tags are sanitised to an allowed set of tags and attributes (with automatic links for Text Editor fields). Values without complete tags in rich text editor fields have unfinished tag openings escaped. The result is written back.

**Evidence** [document.py L3510–3516](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3510-L3516) `Document._sanitize_content`; [html_utils.py L175–200](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/html_utils.py#L175-L200) `sanitize_html`

---

<a id="f-model-288"></a>

### F-MODEL-288 · Passwords are stored separately and masked in the document

`data-model` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

Unless the flag `ignore_save_passwords` is true or lists the field, each Password field is handled: an empty value removes the stored secret; a value that is not all asterisks is encrypted and stored separately and the field is replaced by the same number of asterisks. An all-asterisk value changes nothing.

**Evidence** [document.py L3522–3538](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3522-L3538) `Document._save_passwords`

---

<a id="f-model-289"></a>

### F-MODEL-289 · Reading a password

`data-model` · trigger `called-by: controller code (get_password)` · applies to all documents · confidence high

An unmasked value held on the object is returned; otherwise the stored secret is decrypted, raising if absent unless the caller says not to.

**Evidence** [document.py L3543–3546](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3543-L3546) `Document.get_password`; [document.py L3548–3549](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3548-L3549) `Document.is_dummy_password`

---

<a id="f-model-290"></a>

### F-MODEL-290 · Field precision

`calculation` · trigger `called-by: rounding and controller code (precision)` · applies to all documents · confidence high

Precision is defined only for Currency, Float and Percent fields (of the document or of the child type of the given table field), and cached per object; other fields give nothing. A field's own `precision` wins; Currency otherwise uses the currency precision setting or the number format; other types use the `float_precision` default or 3.

**Settings**

- Field `precision`, system currency precision, `float_precision`, `use_number_format_from_currency`.

**Evidence** [document.py L3558–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3558-L3578) `Document.precision`; [meta.py L942–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L942-L954) `get_field_precision`; [meta.py L962–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L962-L967) `get_precision_from_currency_format`

---

<a id="f-model-291"></a>

### F-MODEL-291 · Formatting a field for display

`data-model` · trigger `called-by: print and controller code (get_formatted)` · applies to all documents · confidence high

The field definition (or the standard definition for system fields) drives formatting. For a Currency field with no currency supplied, the currency named by the field option is used. The value may be translated; the context document defaults to the parent; if absolute values are requested and the value is numeric, its magnitude is shown.

**Evidence** [document.py L3585–3611](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3585-L3611) `Document.get_formatted`

---

<a id="f-model-292"></a>

### F-MODEL-292 · Whether a field is hidden in print

`data-model` · trigger `called-by: print formats (is_print_hide)` · applies to all documents · confidence high

A field flagged `__print_hide` is hidden. Otherwise on a non-child document a value equal to 0 is hidden when `print_hide_if_no_value` is set; else the given definition's `print_hide` or the type's applies.

**Evidence** [document.py L3625–3640](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3625-L3640) `Document.is_print_hide`

---

<a id="f-model-293"></a>

### F-MODEL-293 · Fields covered by a custom print layout

`data-model` · trigger `called-by: standard print format (in_format_data)` · applies to all documents · confidence high

If the document (or parent) has a `format_data_map`, only fields in it are shown; otherwise all are.

**Evidence** [document.py L3646–3651](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3646-L3651) `Document.in_format_data`

---

<a id="f-model-294"></a>

### F-MODEL-294 · Reverting restricted fields

`permission` · trigger `called-by: Document.validate_higher_perm_levels` · applies to all documents · confidence high

Fields to reset are those above the user's write levels, excluding display-only types and names in `ignore_permlevel_for_fields`, plus any masked fields passed in. New documents take defaults; existing ones the latest saved values (child rows matched by name within the saved parent, left unchanged if absent); read-masked fields take the stored database values.

**Evidence** [document.py L3655–3697](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3655-L3697) `Document.reset_values_if_no_permlevel_access`

---

<a id="f-model-295"></a>

### F-MODEL-295 · Typed reading of a field value

`data-model` · trigger `called-by: change and value checks (get_value, cast)` · applies to all documents · confidence high

A field value is converted to the type of its field definition without warnings.

**Evidence** [document.py L3700–3703](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3700-L3703) `Document.get_value`; [document.py L3705–3706](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3705-L3706) `Document.cast`

---

<a id="f-model-296"></a>

### F-MODEL-296 · Images pasted into text editors become files

`automation` · trigger `called-by: Document._validate (parent and rows)` · applies to all documents · confidence high

For every Text Editor field (except on DocType definitions) embedded images are extracted and saved as files.

**Evidence** [document.py L3711–3713](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3711-L3713) `Document._extract_images_from_text_editor`

---

<a id="f-model-297"></a>

### F-MODEL-297 · Filtering rows in memory

`calculation` · trigger `called-by: Document.get` · applies to all documents · confidence high

Rows are matched against all filters: True means has a value, False means empty, a caret prefix means starts-with, other scalars equality, pairs give operator and value. Matching rows are returned in order up to the limit.

**Evidence** [document.py L3724–3753](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3724-L3753) `_filter`

---

<a id="f-model-298"></a>

### F-MODEL-298 · Passing a document to get_doc returns it

`data-model` · trigger `called-by: get_doc with a document argument` · applies to all documents · confidence high

Asking the document factory for an object that already is a document returns that same object.

**Evidence** [document.py L3781–3782](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3781-L3782) `_identity`

---

<a id="f-model-299"></a>

### F-MODEL-299 · Queued action execution and failure comment

`automation` · trigger `scheduler: background job from queue_action` · applies to all documents · confidence high

The worker unlocks the document and runs the action; a failure rolls back and adds an Action Failed comment with the last message or traceback; clients are notified either way.

**Evidence** [document.py L3787–3801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3787-L3801) `execute_action`

---

<a id="f-model-300"></a>

### F-MODEL-300 · Bulk insert without any events

`data-model` · trigger `called-by: migration and integration code (bulk_insert)` · applies to all documents · confidence high

Documents are inserted in batches of 1000 by default without hooks, validation or naming; each parent and child gets creation and modification stamps and the session user, missing values are omitted, duplicates may be ignored and each batch may be committed.

**Evidence** [document.py L3819–3850](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3819-L3850) `bulk_insert`; [document.py L3915–3923](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3915-L3923) `_document_values_generator`; [document.py L3804–3810](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3804-L3810) `bulk_insert`

---

<a id="f-model-301"></a>

### F-MODEL-301 · Child inserts grouped by type

`automation` · trigger `called-by: Document.insert` · applies to all documents · confidence high

Rows whose controller opts into bulk insert and keeps the standard row insert are grouped by type; others are inserted immediately.

**Evidence** [document.py L3858–3866](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3858-L3866) `db_insert_children`; [document.py L3870–3871](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3870-L3871) `_can_insert_in_bulk`

---

<a id="f-model-302"></a>

### F-MODEL-302 · Bulk child insert with row-by-row fallback

`automation` · trigger `called-by: db_insert_children` · applies to all documents · confidence high

Fewer than 5 rows, or automatic commit on many writes, mean individual inserts. Otherwise rows are named, inserted together in a savepoint using the first row's columns, and on a primary or unique key violation rolled back and inserted one by one; other errors propagate. Success marks the rows saved.

**Evidence** [document.py L3875–3900](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3875-L3900) `db_insert_in_bulk`; [document.py L3904–3908](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3904-L3908) `_insert_rows`; [document.py L3854–3854](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3854-L3854) `<module>`

---

<a id="f-model-303"></a>

### F-MODEL-303 · Unlock endpoint

`permission` · trigger `api: frappe.model.document.unlock_document (POST)` · applies to all documents · confidence high

Requires write permission on the document, removes its lock and confirms.

**Refused when**

- No write permission: refused.

**Evidence** [document.py L3928–3931](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3928-L3931) `unlock_document`

---

<a id="f-model-304"></a>

### F-MODEL-304 · Lazy controller classes

`data-model` · trigger `called-by: frappe.get_lazy_doc` · applies to all documents · confidence high

For each site and type a subclass is built once in which every table field loads on first access. Virtual types are not supported: a warning is raised and the normal controller used.

**Evidence** [document.py L3941–3957](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3941-L3957) `get_lazy_controller`

---

<a id="f-model-305"></a>

### F-MODEL-305 · Pickling lazy documents

`data-model` · trigger `called-by: caching and queues` · applies to all documents · confidence high

A lazy document is pickled as its site, type, metadata, original controller and state, and rebuilt from them without database calls.

**Evidence** [document.py L3977–3982](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3977-L3982) `LazyDocument.__reduce__`; [document.py L3967–3968](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3967-L3968) `_reconstruct_lazy_doc`

---

<a id="f-model-306"></a>

### F-MODEL-306 · Lazy loading of child tables

`data-model` · trigger `called-by: lazy document access` · applies to all documents · confidence high

A lazy document does not read children at load: reloading just discards loaded tables. Reading a table through attribute, `get` or `append` loads its rows from the database and builds row objects.

**Evidence** [document.py L3989–3990](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3989-L3990) `LazyDocument.load_children_from_db`; [document.py L3995–3997](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3995-L3997) `LazyDocument.get`; [document.py L4003–4005](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4003-L4005) `LazyDocument.append`; [document.py L4032–4039](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4032-L4039) `LazyChildTable.__get__`

---

<a id="f-model-307"></a>

### F-MODEL-307 · Copying a document

`defaulting` · trigger `called-by: controller code and amendment or duplicate actions (copy_doc)` · applies to all documents · confidence high

A deep copy is made and marked new, with `name`, `owner`, `creation`, `modified`, `modified_by`, `amended_from` and `amendment_date` cleared; `docstatus` is cleared except in tests. Child rows are marked new and have the same identity fields cleared.

**Evidence** [document.py L4054–4083](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4054-L4083) `copy_doc`

---

<a id="f-model-308"></a>

### F-MODEL-308 · No-copy fields are cleared only on request

`defaulting` · trigger `called-by: copy_doc` · applies to all documents · confidence high

Fields marked `no_copy` are emptied on the copy and its rows only when `ignore_no_copy` is false; by default they are copied.

**Evidence** [document.py L4071–4081](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4071-L4081) `copy_doc`; [document.py L4050–4052](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4050-L4052) `copy_doc.remove_no_copy_fields`

---

<a id="f-model-309"></a>

### F-MODEL-309 · Creating a new document with defaults

`defaulting` · trigger `called-by: frappe.new_doc` · applies to all documents · confidence high

A new document with type defaults is built (optionally attached to a parent field or returned as a dictionary), then the given keyword values overwrite them.

**Evidence** [document.py L4105–4107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4105-L4107) `new_doc`

---

<a id="f-model-310"></a>

### F-MODEL-310 · Cached document reading

`data-model` · trigger `called-by: get_cached_doc` · applies to all documents · confidence high

When type and name are strings the cache is consulted first; on a miss the document is read and cached for 3600 seconds. For a single argument the name is the type. Permissions are not checked here.

**Evidence** [document.py L4112–4124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4112-L4124) `get_cached_doc`; [document.py L4128–4128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4128-L4128) `_set_document_in_cache`; [document.py L4137–4145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4137-L4145) `can_cache_doc`; [document.py L4148–4149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4148-L4149) `get_document_cache_key`

---

<a id="f-model-311"></a>

### F-MODEL-311 · Deferred cache clearing after commit or rollback

`automation` · trigger `called-by: transaction end after clear_document_cache` · applies to all documents · confidence high

Pending entries are cleared again: single documents together by key, whole types by pattern. All are attempted; the first failure is raised afterwards and later ones logged.

**Refused when**

- A cache deletion failed: the first failure is raised after all entries have been attempted.

**Evidence** [document.py L4153–4179](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4153-L4179) `_flush_pending_document_cache_clears`; [cache_manager.py L137–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L137-L145) `defer_unique_cache_clear`

---

<a id="f-model-312"></a>

### F-MODEL-312 · Clearing a cached document

`automation` · trigger `called-by: saves, deletes, direct writes` · applies to all documents · confidence high

Cached values of the type are dropped, the document's cache entry (or all of the type) deleted, a deferred clear registered, and per-request System Settings or Website Settings copies removed.

**Evidence** [document.py L4185–4200](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4185-L4200) `clear_document_cache`

---

<a id="f-model-313"></a>

### F-MODEL-313 · Cached single values

`data-model` · trigger `called-by: get_cached_value, get_single_value` · applies to all documents · confidence high

One or several fields are read from the cached document; a missing document gives nothing. Several fields return a list or a dictionary. A Single setting is read with the type as name.

**Refused when**

- A dictionary is requested for a single field name: refused.

**Evidence** [document.py L4206–4220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4206-L4220) `get_cached_value`; [document.py L4229–4229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4229-L4229) `get_single_value`

---

<a id="f-model-314"></a>

### F-MODEL-314 · Most recent document of a type

`data-model` · trigger `called-by: controller code (get_last_doc)` · applies to all documents · confidence high

The first name matching the filters, ordered by creation descending by default, is loaded (optionally locked).

**Refused when**

- No match: a does-not-exist error.

**Evidence** [document.py L4240–4244](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4240-L4244) `get_last_doc`; [document.py L4232–4238](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4232-L4238) `get_last_doc`

---

<a id="f-model-315"></a>

### F-MODEL-315 · Loading a Single document

`data-model` · trigger `called-by: get_single` · applies to all documents · confidence high

A Single is loaded as the document whose name equals its type.

**Evidence** [document.py L4249–4249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4249-L4249) `get_single`

---

<a id="f-model-316"></a>

### F-MODEL-316 · Which dynamic link fields exist

`data-model` · trigger `called-by: get_dynamic_link_map` · applies to all documents · confidence high

Dynamic Link fields come from standard field definitions of non-virtual types (excluding virtual fields) and from custom fields, each list ordered with non-read-only, non in-create types first so that user-facing types are reported first.

**Evidence** [dynamic_links.py L58–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L58-L61) `get_dynamic_links`; [dynamic_links.py L10–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L10-L25) `<module>`

---

<a id="f-model-317"></a>

### F-MODEL-317 · Map of types referenced through dynamic links

`data-model` · trigger `called-by: delete and rename link checks` · applies to all documents · confidence high

The map from a target type to the dynamic link fields pointing at it is built once per request (always in tests). A field of a Single type is filed under that Single's own name; for other types under each distinct type found in the data. Missing tables are ignored.

**Evidence** [dynamic_links.py L35–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L35-L52) `get_dynamic_link_map`

---

<a id="f-model-318"></a>

### F-MODEL-318 · Distinct target types of a dynamic link are cached

`data-model` · trigger `called-by: get_dynamic_link_map` · applies to all documents · confidence high

The distinct values of the type column are queried once and cached for 12 hours, so they may be stale if rows are written by raw queries.

**Evidence** [dynamic_links.py L77–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L77-L84) `fetch_distinct_link_doctypes`; [dynamic_links.py L65–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L65-L65) `_dynamic_link_map_key`

---

<a id="f-model-319"></a>

### F-MODEL-319 · A new dynamic target type evicts the cache

`automation` · trigger `called-by: link validation` · applies to all documents · confidence high

If cached types exist and the new target type is not among them, the cache entry and request map are dropped, and the entry is dropped again after commit. Without a cached list nothing happens.

**Evidence** [dynamic_links.py L90–100](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L90-L100) `invalidate_distinct_link_doctypes`

---

<a id="f-model-320"></a>

### F-MODEL-320 · Remote creation of a mapped document

`integration` · trigger `api: frappe.model.mapper.make_mapped_doc` · applies to all documents · confidence high

The mapper method is resolved through whitelist overrides and must be whitelisted and allow the HTTP method. Selected child rows and extra arguments given as JSON are placed in request flags, then the method is called with the source name.

**Refused when**

- The method is not whitelisted or the HTTP method is not allowed: refused.

**Evidence** [mapper.py L21–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L21-L35) `make_mapped_doc`

---

<a id="f-model-321"></a>

### F-MODEL-321 · Mapping several sources into one target

`integration` · trigger `api: frappe.model.mapper.map_docs` · applies to all documents · confidence high

The same checks apply; the method is then called for each source name in order, each result becoming the target of the next call, with the parsed extra arguments if given.

**Refused when**

- Method not whitelisted or HTTP method not allowed: refused.

**Evidence** [mapper.py L46–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L46-L55) `map_docs`

---

<a id="f-model-322"></a>

### F-MODEL-322 · Choosing the mapping target

`defaulting` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

With no target given, a new document of the mapped type is created; if the map names a parent (`on_parent`), a new row of that type is appended to the parent and the parent is returned. A target given as JSON text is loaded.

**Evidence** [mapper.py L71–90](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L71-L90) `get_mapped_doc`

---

<a id="f-model-323"></a>

### F-MODEL-323 · Permissions when mapping

`permission` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

Unless `ignore_permissions` is set, read permission on the source is required, and create permission on the target is checked before mapping, or after it (on the returned document) when `apply_strict_user_permissions` is enabled.

**Settings**

- System Settings `apply_strict_user_permissions`: moves the create check after mapping.

**Refused when**

- No create permission: refused before or after mapping.
- No read permission on the source: refused.

**Evidence** [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L172–173](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L172-L173) `get_mapped_doc`; [mapper.py L68–68](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L68-L68) `get_mapped_doc`

---

<a id="f-model-324"></a>

### F-MODEL-324 · Mapping order and events

`automation` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

The source is read (from cache if requested). `before_mapping` runs, parent fields are mapped, child rows unless `ignore_child_tables`, then the caller's postprocess, `after_mapping`, and the result is flagged `load_after_mapping`. Nothing is saved.

**Evidence** [mapper.py L95–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L95-L111) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`

---

<a id="f-model-325"></a>

### F-MODEL-325 · Which child tables are mapped

`data-model` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

A source table is mapped when the table map names its child type, or, without a map, when the target has the same field name with the same child type and neither field is `no_copy`. With `reset_value` the target table is emptied first.

**Evidence** [mapper.py L111–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L111-L133) `get_mapped_doc`

---

<a id="f-model-326"></a>

### F-MODEL-326 · Which source rows are mapped

`validation` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

A row is skipped if the map's `condition` is false, if the user selected rows for this table and it is not among them, if the map says `ignore`, if `add_if_empty` is set and the target table already had rows before mapping, or if the map's `filter` returns true.

**Evidence** [mapper.py L135–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L135-L164) `get_mapped_doc`

---

<a id="f-model-327"></a>

### F-MODEL-327 · Mapping preconditions

`validation` · trigger `called-by: map_doc` · applies to all documents · confidence high

Each `validation` entry with operator = must match the source value, otherwise mapping is refused; other operators are ignored. Then fields are copied and the map's postprocess runs with source, target and source parent.

**Refused when**

- A validation condition fails: refused naming field and expected value.

**Evidence** [mapper.py L179–189](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L179-L189) `map_doc`

---

<a id="f-model-328"></a>

### F-MODEL-328 · Fields never copied by mapping

`data-model` · trigger `called-by: map_fields` · applies to all documents · confidence high

Source fields marked `no_copy`, all table fields of source and target, the standard default and parent-linkage fields, and the map's `field_no_map` list are excluded from same-name copying.

**Evidence** [mapper.py L193–203](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L193-L203) `map_fields`

---

<a id="f-model-329"></a>

### F-MODEL-329 · Copying same-named fields and source links

`defaulting` · trigger `called-by: map_doc` · applies to all documents · confidence high

For each target field not excluded, a non-empty source value of the same name is copied. Otherwise an empty Link field pointing at the source type gets the source name, or one pointing at the source parent type gets the parent name. Zero counts as a value.

**Evidence** [mapper.py L205–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L219) `map_fields`

---

<a id="f-model-330"></a>

### F-MODEL-330 · Explicit field mapping and row order

`defaulting` · trigger `called-by: map_doc` · applies to all documents · confidence high

`field_map` pairs (dictionary or list) copy non-empty source values to the named target fields, even if excluded from same-name copying. A non-zero source `idx` is copied. Then fetched values are filled for every filled Link field of the target.

**Evidence** [mapper.py L222–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L222-L243) `map_fields`

---

<a id="f-model-331"></a>

### F-MODEL-331 · Fetched values after mapping

`defaulting` · trigger `called-by: map_fields` · applies to all documents · confidence high

For fields fetched through a filled link, not excluded, and either empty or Read Only, the linked document is loaded and its non-empty value copied. If the linked document cannot be loaded, the remaining fields are left alone.

**Evidence** [mapper.py L250–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L250-L265) `map_fetch_fields`

---

<a id="f-model-332"></a>

### F-MODEL-332 · Mapping a child row

`data-model` · trigger `called-by: get_mapped_doc` · applies to all documents · confidence high

A new row of the mapped type is built under the matching parent table, mapped, its copied `idx` cleared so it is numbered on appending, and appended.

**Evidence** [mapper.py L269–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L269-L277) `map_child_doc`

---

<a id="f-model-333"></a>

### F-MODEL-333 · Metadata is cached per document type

`data-model` · trigger `called-by: all metadata reads (get_meta)` · applies to all documents · confidence high

Metadata is returned from the client cache when allowed and the argument is a name; otherwise it is rebuilt and cached. Clearing removes one type or all.

**Evidence** [meta.py L78–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L78-L89) `get_meta`; [meta.py L93–97](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L93-L97) `clear_meta_cache`; [meta.py L101–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L101-L101) `load_meta`

---

<a id="f-model-334"></a>

### F-MODEL-334 · Bootstrapping metadata from files

`data-model` · trigger `called-by: Meta.load_from_db` · applies to all documents · confidence high

If a DocType record is not found and it is one of the core special types, its definition is read from the framework's JSON file; otherwise the error propagates.

**Refused when**

- A non-special DocType is missing: does-not-exist error.

**Evidence** [meta.py L154–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L154-L160) `Meta.load_from_db`; [meta.py L109–123](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L109-L123) `load_doctype_from_file`; [meta.py L105–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L105-L105) `get_table_columns`; [meta.py L129–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L129-L143) `<module>`

---

<a id="f-model-335"></a>

### F-MODEL-335 · Building and processing metadata

`data-model` · trigger `called-by: get_meta` · applies to all documents · confidence high

Metadata is initialised from a definition object or the stored DocType. For special core types only field caches (and custom fields for DocPerm) are prepared; for others custom fields, property overrides, caches, field order, columns, custom permissions, custom links and actions and the large-table check are applied in that order.

**Evidence** [meta.py L146–151](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L146-L151) `Meta.__init__`; [meta.py L165–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L165-L178) `Meta.process`

---

<a id="f-model-336"></a>

### F-MODEL-336 · Field category selectors

`data-model` · trigger `called-by: validations and display` · applies to all documents · confidence high

Metadata offers field lists by type: Link (excluding the select placeholder option), Data, Phone, Dynamic Link, Select (excluding placeholder options), Attach Image and Code; table fields with or without computed ones; and serialisation of the metadata itself.

**Evidence** [meta.py L184–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L184-L184) `Meta.get_link_fields`; [meta.py L187–187](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L187-L187) `Meta.get_data_fields`; [meta.py L221–221](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L221-L221) `Meta.get_select_fields`; [meta.py L245–245](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L245-L245) `Meta.get_table_fields`; [meta.py L181–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L181-L181) `Meta.as_dict`

---

<a id="f-model-337"></a>

### F-MODEL-337 · Additional field selectors

`data-model` · trigger `called-by: validations` · applies to all documents · confidence high

Phone, dynamic link, image, code and set-once selectors return the corresponding cached lists.

**Evidence** [meta.py L190–190](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L190-L190) `Meta.get_phone_fields`; [meta.py L193–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L193-L193) `Meta.get_dynamic_link_fields`; [meta.py L217–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L217-L218) `Meta._dynamic_link_fields`; [meta.py L227–227](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L227-L227) `Meta.get_code_fields`; [meta.py L223–224](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L223-L224) `Meta.get_image_fields`

---

<a id="f-model-338"></a>

### F-MODEL-338 · Masked fields of a type

`permission` · trigger `called-by: read restriction steps` · applies to all documents · confidence high

For non-Administrators, fields with `mask` whose level is not granted the mask permission are returned as read-only masked copies, cached per type, parent type and user.

**Evidence** [meta.py L198–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L198-L214) `Meta.get_masked_fields`

---

<a id="f-model-339"></a>

### F-MODEL-339 · Set-once fields include creation and owner

`data-model` · trigger `called-by: Document.validate_set_only_once` · applies to all documents · confidence high

The list is the fields flagged `set_only_once` plus `creation` and `owner` if not already there.

**Evidence** [meta.py L235–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L235-L242) `Meta._set_only_once_fields`; [meta.py L140–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L140-L143) `<module>`; [meta.py L231–231](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L231-L231) `Meta.get_set_only_once_fields`

---

<a id="f-model-340"></a>

### F-MODEL-340 · Global search fields

`data-model` · trigger `called-by: search indexing` · applies to all documents · confidence high

The searchable fields are those flagged `in_global_search` with a value-holding type, plus the name when `show_name_in_global_search` is set.

**Evidence** [meta.py L249–253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L249-L253) `Meta.get_global_search_fields`

---

<a id="f-model-341"></a>

### F-MODEL-341 · Database columns of a type

`data-model` · trigger `called-by: loading and saving` · applies to all documents · confidence high

For special core types with an existing table the real columns are used, without `_comments`. Otherwise the default fields plus non-virtual data fields, plus parent linkage fields for child tables.

**Evidence** [meta.py L260–273](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L260-L273) `Meta._valid_columns`; [meta.py L256–256](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L256-L256) `Meta.get_valid_columns`

---

<a id="f-model-342"></a>

### F-MODEL-342 · Fields that are serialised

`data-model` · trigger `called-by: Document.get_valid_dict` · applies to all documents · confidence high

Like the columns but including virtual data fields; during install or migration special types use the real table columns.

**Evidence** [meta.py L280–289](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L280-L289) `Meta._valid_fields`; [meta.py L276–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L276-L276) `Meta.get_valid_fields`

---

<a id="f-model-343"></a>

### F-MODEL-343 · Field, label and option lookups

`data-model` · trigger `called-by: validations and messages` · applies to all documents · confidence high

A field is looked up by name (with an existence test and options). A label falls back to the standard system field label, else a No Label text. The translated label prefers the standard label and otherwise translates in the type's context.

**Evidence** [meta.py L294–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L294-L294) `Meta.get_field`; [meta.py L299–299](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L299-L299) `Meta.has_field`; [meta.py L319–319](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L319-L319) `Meta.get_options`; [meta.py L303–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L303-L309) `Meta.get_label`; [meta.py L313–316](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L313-L316) `Meta.get_translated_label`

---

<a id="f-model-344"></a>

### F-MODEL-344 · Target type of a link field

`data-model` · trigger `called-by: link handling` · applies to all documents · confidence high

A Link field's target is its options; a Dynamic Link returns the options of the controlling field; others give nothing.

**Evidence** [meta.py L322–328](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L322-L328) `Meta.get_link_doctype`

---

<a id="f-model-345"></a>

### F-MODEL-345 · Search fields of a type

`data-model` · trigger `called-by: search` · applies to all documents · confidence high

The comma-separated `search_fields` (default name) are trimmed and name is always included.

**Evidence** [meta.py L331–336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L331-L336) `Meta.get_search_fields`

---

<a id="f-model-346"></a>

### F-MODEL-346 · Fields fetched through a link

`data-model` · trigger `called-by: link validation (get_fields_to_fetch)` · applies to all documents · confidence high

A field is fetched through a link when it holds a value (not a layout type) and its `fetch_from` contains a dot; the part before the first dot is the link field. For a given link field the matching fields are returned; with none given, all fields whose fetch source is one of the Link fields.

**Evidence** [meta.py L345–349](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L345-L349) `Meta.get_fields_to_fetch`; [meta.py L353–358](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L353-L358) `Meta._fields_to_fetch_by_link`; [meta.py L1070–1074](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1070-L1074) `_get_fetch_from_link_fieldname`

---

<a id="f-model-347"></a>

### F-MODEL-347 · List view, custom, link-to-validate and translatable fields

`data-model` · trigger `called-by: list views, link validation, translation` · applies to all documents · confidence high

List fields are the name, the in-list-view data fields and the title field if missing. Custom fields are those marked `is_custom_field`. Link validation covers Link and Dynamic Link fields. Translatable fields are those flagged `translatable`; asking about an unknown field gives nothing.

**Evidence** [meta.py L365–370](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L365-L370) `Meta.get_list_fields`; [meta.py L373–373](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L373-L373) `Meta.get_custom_fields`; [meta.py L393–394](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L393-L394) `Meta.is_translatable`; [meta.py L388–388](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L388-L388) `Meta.get_translatable_fields`

---

<a id="f-model-348"></a>

### F-MODEL-348 · Title field fallback

`defaulting` · trigger `called-by: titles and rename (get_title_field)` · applies to all documents · confidence high

The title field is the configured `title_field`, else a field named title if the type has one, else the name.

**Evidence** [meta.py L378–384](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L378-L384) `Meta.get_title_field`

---

<a id="f-model-349"></a>

### F-MODEL-349 · Naming series options and workflow of a type

`data-model` · trigger `called-by: naming and save` · applies to all documents · confidence high

The naming series options are the lines of the `naming_series` field's options (empty list without the field). The type's workflow is looked up by type name.

**Evidence** [meta.py L402–406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L402-L406) `Meta.get_naming_series_options`; [meta.py L397–397](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L397-L397) `Meta.get_workflow`

---

<a id="f-model-350"></a>

### F-MODEL-350 · Custom fields are merged into metadata

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

If the Custom Field table exists, its records for this type are added to the fields in `idx` order, marked `is_custom_field`.

**Evidence** [meta.py L409–424](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L409-L424) `Meta.add_custom_fields`

---

<a id="f-model-351"></a>

### F-MODEL-351 · Property setters override metadata

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

Each Property Setter of the type overrides one property, cast to its declared type, on the type itself, on the field matching `field_name`, or on the link, action or state whose row name matches. Settings with no matching target are ignored.

**Evidence** [meta.py L427–466](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L427-L466) `Meta.apply_property_setters`

---

<a id="f-model-352"></a>

### F-MODEL-352 · Custom links, actions and states and their order

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

Custom rows (`custom` = 1) of type links, actions and states are appended. If a saved order exists for a list, rows follow it and rows not in it are appended afterwards.

**Evidence** [meta.py L469–493](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L469-L493) `Meta.add_custom_links_and_actions`

---

<a id="f-model-353"></a>

### F-MODEL-353 · Large table heuristic

`calculation` · trigger `called-by: Meta.process` · applies to all documents · confidence high

A non-child type with an existing table is marked large when its estimated row count exceeds 100000 and its most recently created row is newer than 30 days.

**Evidence** [meta.py L500–512](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L500-L512) `Meta.check_if_large_table`; [meta.py L64–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L64-L65) `<module>`

---

<a id="f-model-354"></a>

### F-MODEL-354 · Metadata field caches

`data-model` · trigger `called-by: Meta.process` · applies to all documents · confidence high

Caches are built of fields by name, table fields, non-virtual table fields and their child types. DocType definitions use a fixed table list.

**Evidence** [meta.py L520–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L520-L523) `Meta._table_fields`; [meta.py L527–530](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L527-L530) `Meta._non_computed_table_fields`; [meta.py L540–545](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L540-L545) `Meta.init_field_caches`; [meta.py L516–516](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L516-L516) `Meta._fields`; [meta.py L534–534](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L534-L534) `Meta._table_doctypes`; [meta.py L538–538](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L538-L538) `Meta._non_computed_table_doctypes`

---

<a id="f-model-355"></a>

### F-MODEL-355 · Field order from a saved order

`data-model` · trigger `called-by: Meta.sort_fields` · applies to all documents · confidence high

A saved `field_order` keeps only existing fields. If it covers all fields it is applied directly. If it lacks the first field, the leading standard fields up to the first ordered one are prepended; if no standard field is found in it before custom fields start, the saved order is discarded in favour of those standard fields.

**Evidence** [meta.py L555–583](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L555-L583) `Meta.sort_fields`

---

<a id="f-model-356"></a>

### F-MODEL-356 · Placing unordered and custom fields

`calculation` · trigger `called-by: Meta.sort_fields` · applies to all documents · confidence high

Fields not in the order are placed: standard ones after the preceding field (or appended in sequence when there is no order); custom ones after their `insert_after` target, or at the top when it is empty. A Section or Column Break moves to the end of the target's section or column, a Tab Break to the end of the target's tab.

**Evidence** [meta.py L585–626](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L585-L626) `Meta.sort_fields`

---

<a id="f-model-357"></a>

### F-MODEL-357 · Resolving insert-after chains and numbering

`calculation` · trigger `called-by: Meta.sort_fields` · applies to all documents · confidence high

Pending fields are inserted after their target as soon as the target is placed, repeating until no progress; those with an unknown target go to the end. Fields are then renumbered `idx` from 1.

**Evidence** [meta.py L1044–1063](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L1044-L1063) `_update_field_order_based_on_insert_after`; [meta.py L629–636](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L629-L636) `Meta._update_fields_based_on_order`

---

<a id="f-model-358"></a>

### F-MODEL-358 · Custom permissions replace standard ones

`permission` · trigger `called-by: Meta.process` · applies to all documents · confidence high

Except during patch or install, for types other than child tables, DocType, DocField, DocPerm and Custom DocPerm, any Custom DocPerm rows replace the whole permission list.

**Evidence** [meta.py L640–651](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L640-L651) `Meta.set_custom_permissions`

---

<a id="f-model-359"></a>

### F-MODEL-359 · Value-bearing fields

`data-model` · trigger `called-by: trimming and permissions` · applies to all documents · confidence high

A field holds a value when its type is not a layout or table type and it is not virtual, unless virtual ones are requested.

**Evidence** [meta.py L654–662](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L654-L662) `Meta.get_fieldnames_with_value`; [meta.py L655–657](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L655-L657) `Meta.get_fieldnames_with_value.is_value_field`

---

<a id="f-model-360"></a>

### F-MODEL-360 · Fields checked against user permissions

`permission` · trigger `called-by: user permission checks` · applies to all documents · confidence high

These are Link fields of the type whose target is a restricted type and that do not ignore user permissions, plus the name when the type itself is restricted.

**Evidence** [meta.py L665–678](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L665-L678) `Meta.get_fields_to_check_permissions`; [meta.py L682–682](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L682-L682) `Meta.get_high_permlevel_fields`; [meta.py L686–686](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L686-L686) `Meta.high_permlevel_fields`

---
