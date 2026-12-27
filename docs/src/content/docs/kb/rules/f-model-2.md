---
title: "F-MODEL: rules 124 to 248"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-124"></a>

### F-MODEL-124 · Removing child table rows

`data-model` · trigger `called-by: delete_doc` · applies to all documents · confidence high

After the main record, child rows are deleted from every child table of the type where the parent type and parent name match the document. For a loaded document the child tables are its non-computed table fields, leaving out virtual child types; when a `DocType` is deleted they are read from the stored field definitions of kind Table or Table MultiSelect of the deleted type. Each child type is handled once, and types in `ignore_doctypes` are left untouched.

**Edge cases**

- Custom fields are not read by the stored-definition lookup used for a `DocType`, which reads `DocField` only.

**Evidence** [delete_doc.py L278–293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L278-L293) `delete_from_table`; [meta.py L244–245](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L244-L245) `Meta.get_table_fields`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`

---

<a id="f-model-125"></a>

### F-MODEL-125 · After-delete hook and attachments

`automation` · trigger `after_delete` · applies to all documents · confidence high

After an ordinary document's rows are removed, the `after_delete` method and hooks run (also on reload, and even with `ignore_on_trash`). Then every `File` attached to the document is deleted through the normal delete routine with permissions ignored, passing on the caller's `delete_permanently` choice. A database error with code 1054 (unknown column) while doing so is ignored; any other error stops the deletion.

**Edge cases**

- On reload, attachments are removed too, and the caller's `delete_permanently` value (not yet forced on at this point) decides whether the file records go to the recycle bin.

**Evidence** [delete_doc.py L204–209](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L204-L209) `delete_doc`; [file_manager.py L256–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/file_manager.py#L256-L276) `remove_all`; [delete_doc.py L185–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L185-L185) `delete_doc`

---

<a id="f-model-126"></a>

### F-MODEL-126 · Dynamic-link cleanup is queued

`automation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Outside a reload, a background job to clean up records that refer to the deleted document is queued to start only after the transaction commits. It runs immediately instead during tests, installation, migration or the setup wizard. It is queued even when `force` or `ignore_on_trash` is used.

**Porting notes**

- If the job fails after the deletion has committed, dangling references remain.

**Evidence** [delete_doc.py L211–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L211-L225) `delete_doc`; [delete_doc.py L185–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L185-L185) `delete_doc`

---

<a id="f-model-127"></a>

### F-MODEL-127 · Records deleted along with a document

`data-model` · trigger `called-by: delete_dynamic_links` · applies to all documents · confidence high

The cleanup job deletes, without running any hooks, every record that refers to the deleted type and name in: `Submission Queue`, `ToDo`, `Email Unsubscribe`, `DocShare`, `Version`, `Comment`, `View Log`, `Document Follow` and `Notification Log`. Each uses that table's own reference type and name columns.

**Evidence** [delete_doc.py L542–551](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L542-L551) `delete_dynamic_links`; [delete_doc.py L561–570](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L561-L570) `delete_references`

**Tests cited** `TestDynamicLinks.test_delete_with_comment`

---

<a id="f-model-128"></a>

### F-MODEL-128 · Communications and activity logs are kept but unlinked

`data-model` · trigger `called-by: delete_dynamic_links` · applies to all documents · confidence high

The cleanup job deletes the `Communication Link` rows pointing at the deleted document, then keeps `Communication` records but empties their reference type and name, and does the same for `Activity Log` records, both for the reference columns and separately for the timeline columns. The empties are direct updates that run no hooks and do not change modification stamps.

**Evidence** [delete_doc.py L553–558](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L553-L558) `delete_dynamic_links`; [delete_doc.py L573–588](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L573-L588) `clear_references`; [delete_doc.py L591–592](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L591-L592) `clear_timeline_references`

---

<a id="f-model-129"></a>

### F-MODEL-129 · Passwords, cache, search entry and tags are removed

`data-model` · trigger `called-by: delete_doc` · applies to all documents · confidence high

For every non-virtual deletion, including type definitions and reloads, the document's stored secrets are deleted (a missing-column database error is ignored), its cache is cleared, its global search entry is deleted and its tag links are deleted (skipped if the tag link table does not exist).

**Evidence** [delete_doc.py L227–235](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L227-L235) `delete_doc`; [password.py L180–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L180-L185) `delete_all_passwords_for`; [global_search.py L500–506](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/global_search.py#L500-L506) `delete_for_document`; [tag.py L285–293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/tag/tag.py#L285-L293) `delete_tags_for_document`

**Tests cited** `TestPassword.test_password_on_delete`

---

<a id="f-model-130"></a>

### F-MODEL-130 · Recycle bin copy of a deleted document

`data-model` · trigger `called-by: delete_doc, Workspace` · applies to all documents · confidence high

Unless the deletion is permanent, a `Deleted Document` record is written holding the deleted type, name, a JSON copy of the document and the session user as owner. It is inserted directly, without validation or hooks. Nothing is written when the deleted record is itself a `Deleted Document` or while the framework application is being installed. A reload is always treated as permanent.

**Porting notes**

- The copy is taken from the in-memory document after its rows were removed, so it includes child rows as loaded and any changes made by hooks. The workspace controller also calls this routine to keep a copy of a workspace.

**Evidence** [delete_doc.py L237–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L237-L241) `delete_doc`; [delete_doc.py L252–261](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L252-L261) `add_to_deleted_document`; [workspace.py L449–457](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/workspace/workspace.py#L449-L457) `Workspace`

---

<a id="f-model-131"></a>

### F-MODEL-131 · Realtime notice and feed entry after deletion

`automation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Outside reloads and patches, the deletion is announced after commit: a document-update event and, for types that are not read-only, single or child tables, a list-update event; then a feed entry is recorded. Nothing is announced while importing, migrating or installing. An `ImportError` from either step is ignored.

**Evidence** [delete_doc.py L243–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L243-L249) `delete_doc`; [document.py L1837–1857](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1837-L1857) `Document.notify_update`

---

<a id="f-model-132"></a>

### F-MODEL-132 · Deletion feed comment

`automation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

A `Comment` of kind `Deleted` is inserted, ignoring permissions, with the deleted document's type, a subject of type and name, and the full name of the document's owner (not of the person deleting); no reference name is set. None is written during installation, uninstallation or import, or for types that declare `no_feed_on_delete`.

**Porting notes**

- The framework types that declare the switch are File, DocShare, Deleted Document, Data Import Log, Comment and Communication.

**Evidence** [delete_doc.py L595–614](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L595-L614) `insert_feed`

---

<a id="f-model-133"></a>

### F-MODEL-133 · Calendar ranges of named relative periods

`calculation` · trigger `called-by:get_date_range` · applies to all document types · confidence high

A named period is turned into a start and end date from today. `yesterday`, `today` and `tomorrow` give that single day twice. `last 7 days`, `last 14 days`, `last 30 days` and `last 90 days` run from that many days back to today, and `next 7 days`, `next 14 days` and `next 30 days` from today to that many days ahead. `this`, `last` and `next` forms of week, month, quarter and year give the first and last day of that calendar week, month, quarter or year. Any other name gives no range.

**Steps**

1. `last 6 months` runs from the start of the quarter containing the date 6 months back to the end of the quarter containing the date 3 months back.
2. `next 6 months` runs from the start of the quarter containing the date 3 months ahead to the end of the quarter containing the date 6 months ahead.

**Edge cases**

- The six month periods are aligned to quarters, not counted from today.
- There is no `this` form for six months.

**Evidence** [db_query.py L1482–1482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L1482-L1482) `get_date_range`; [data.py L914–949](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L914-L949) `get_timespan_date_range`; [data.py L951–1006](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L951-L1006) `get_timespan_date_range`

---

<a id="f-model-134"></a>

### F-MODEL-134 · Load a Single document from stored values or defaults

`data-model` · trigger `called-by: Document.load_from_db (document fetch or reload)` · applies to Single document types other than DocType · confidence high

When a Single document (a type with one record, `issingle`) is loaded, its stored field values are read from the singles store, taking a row lock when the `for_update` flag is set. If nothing is stored yet, a fresh default document is built with `frappe.new_doc`, its name is set to the document type name and the unsaved marker `__islocal` is removed. The values are applied to the object, the valid columns are initialised and numeric fields are coerced to their numeric types. A missing Single is therefore never a not-found error.

**Conditions**

- The document type is not DocType and its metadata says `issingle`.

**Evidence** [document.py L509–521](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L509-L521) `Document.load_from_db`

---

<a id="f-model-135"></a>

### F-MODEL-135 · Load a normal document row and refuse a missing one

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

<a id="f-model-136"></a>

### F-MODEL-136 · Load child tables and re-run setup after a document load

`data-model` · trigger `called-by: Document.load_from_db; api: Document.reload` · applies to all documents · confidence high

After the parent values are loaded, every table field is filled from the database and, if the controller defines a `__setup__` hook, that hook is run again so that it can depend on child rows. `reload` performs exactly this whole load again on the same object, replacing its field values and child rows.

**Evidence** [document.py L556–562](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L556-L562) `Document.load_from_db`; [document.py L640–642](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L640-L642) `Document.reload`

---

<a id="f-model-137"></a>

### F-MODEL-137 · Child rows are selected by parent, parent type and table field in row order

`data-model` · trigger `called-by: Document.load_from_db` · applies to all documents · confidence high

For each table field of a document, the child rows are those whose `parent` equals the document name (compared as a string), whose `parenttype` is the document type and whose `parentfield` is the table field, ordered by `idx` ascending. When the `for_update` flag is set and the database is not sqlite, the child rows are locked with `FOR UPDATE`. A missing result becomes an empty list.

**Evidence** [document.py L594–618](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L594-L618) `Document.load_children_from_db`; [document.py L622–638](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L622-L638) `Document._load_child_table_from_db`

---

<a id="f-model-138"></a>

### F-MODEL-138 · Virtual and DocType child tables are loaded differently

`data-model` · trigger `called-by: Document.load_children_from_db` · applies to all documents · confidence high

A table whose child type is virtual (not stored in the database) is not queried: any previously cached value of that field is removed so it is recomputed on next access. For a DocType definition itself, the virtual check is skipped and children are read with the generic value query, filtered by `parent`, `parenttype` and `parentfield`, ordered by `idx asc`, honouring `for_update`.

**Evidence** [document.py L591–611](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L591-L611) `Document.load_children_from_db`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-139"></a>

### F-MODEL-139 · Latest saved copy used for comparisons is loaded once

`data-model` · trigger `called-by: permission-level value reset (Document.get_latest)` · applies to all documents · confidence high

`get_latest` returns the copy of the document as it was before the current save (`_doc_before_save`). If no copy is held yet, it is loaded from the database first. For a document that is new, the result is empty.

**Evidence** [document.py L644–648](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L644-L648) `Document.get_latest`; [document.py L1768–1771](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1768-L1771) `Document.load_doc_before_save`

---

<a id="f-model-140"></a>

### F-MODEL-140 · Masked field values are replaced on parent and child rows

`permission` · trigger `called-by: Document.apply_fieldlevel_read_permissions` · applies to all documents · confidence high

Fields that the current user may only see masked are overwritten in memory with a placeholder. The parent records the set of masked fieldnames in the flag `masked_fieldnames` so that later serialisation does not coerce the placeholder back to 0 for numeric types. For each table field, the child type's masked fields are computed against this parent type and the same replacement and flag are applied to every child row. Nothing is written to the database.

**Evidence** [document.py L567–589](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L567-L589) `Document.mask_fields`

---

<a id="f-model-141"></a>

### F-MODEL-141 · Permission check on a document object

`permission` · trigger `called-by: Document.insert, Document._save and controller code (check_permission)` · applies to all documents · confidence high

A document permits any permission type (read by default) without further checks when its flag `ignore_permissions` is set. Otherwise the framework permission engine decides for this document type, permission type, this document and the given user. `check_permission` calls this check and, if it fails, runs the failure handler which raises a permission error. Its `permlevel` argument has no effect, and it does not pass a user, so the current session user is judged.

**Refused when**

- The user lacks the requested permission type: a permission error is raised through the failure handler.

**Evidence** [document.py L650–653](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L650-L653) `Document.check_permission`; [document.py L662–667](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L662-L667) `Document.has_permission`

---

<a id="f-model-142"></a>

### F-MODEL-142 · Permission failure names the parent for child rows

`permission` · trigger `called-by: Document.check_permission` · applies to all documents · confidence high

On a failed permission check, a check is first made at document type level (ignoring shares) on the parent type for a child row, or on the document's own type; if the user lacks even that, its own permission error is raised. Otherwise a permission error is raised with a message saying which permission is needed on which document; for a child row with a parent type, the parent type and parent name are shown instead of the row.

**Refused when**

- The user lacks the permission on the document type: refused by the type-level check.
- The user has the type-level permission but not on this record: refused with a message naming the permission, type and name.

**Evidence** [document.py L669–674](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L669-L674) `Document._handle_permission_failure`; [document.py L678–689](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L678-L689) `Document.raise_no_permission_to`; [permissions.py L943–951](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L943-L951) `check_doctype_permission`

---

<a id="f-model-143"></a>

### F-MODEL-143 · Insert flags and early exit while printing

`state` · trigger `called-by: Document.insert (API create, desk first save, server code)` · applies to all documents · confidence high

`insert` does nothing and returns the object unchanged while the document is being printed (flag `in_print`). Otherwise the list of already-fired notifications is reset, and each of the arguments `ignore_permissions`, `ignore_links` and `ignore_mandatory` overrides the matching document flag only when it is passed (not None). The document is then marked unsaved with `__islocal`.

**Evidence** [document.py L711–725](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L711-L725) `Document.insert`

---

<a id="f-model-144"></a>

### F-MODEL-144 · Order of steps before an inserted row is written

`state` · trigger `called-by: Document.insert` · applies to all documents · confidence high

Insert runs in a fixed order, and any refusal stops it before the row is written. Note that permission for `create` is checked after defaults, timestamps and document status have been applied, and that links are validated before the `before_insert` event and before naming.

**Steps**

1. Apply default values.
2. Stamp user and time.
3. Copy the document status to child rows.
4. Check `create` permission.
5. Load the previous copy and derive the save action (`check_if_latest`).
6. Validate links.
7. Run `before_insert`.
8. Assign the name and child names.
9. Set `parent` and `parenttype` on children.
10. Reset fields at permission levels the user cannot write.
11. With flag `in_insert` set, run the before-save events and the field validations.
12. Copy the document status to children again and clear `in_insert`.

**Evidence** [document.py L727–742](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L727-L742) `Document.insert`

---

<a id="f-model-145"></a>

### F-MODEL-145 · Writing the new document and its children

`data-model` · trigger `called-by: Document.insert` · applies to all documents · confidence high

A Single document is written to the singles store; any other document is inserted as a row, and `ignore_if_duplicate` tells the row insert not to fail on a duplicate. Child rows are inserted for every non-virtual document type, then cached computed (virtual) child tables are dropped so they are recomputed.

**Evidence** [document.py L747–756](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L747-L756) `Document.insert`

---

<a id="f-model-146"></a>

### F-MODEL-146 · After-insert events, amendment handling and file relinking

`automation` · trigger `called-by: Document.insert` · applies to all documents · confidence high

After the rows are written the `after_insert` event runs, then the flag `in_insert` is set again. If the document has `amended_from`, the amendment check runs and attachments are copied from the amended document. Files attached under a temporary name are relinked, then the post-save events run while `in_insert` is still set, after which the flag is cleared and the markers `__islocal` and `__unsaved` are removed. Because the amendment check happens after the row is written, a refusal relies on the surrounding transaction being rolled back.

**Porting notes**

- The refusal for a non-cancelled amendment source happens after the database insert and after after_insert hooks, so transaction rollback is required.

**Evidence** [document.py L757–775](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L757-L775) `Document.insert`

---

<a id="f-model-147"></a>

### F-MODEL-147 · Creator follows the new document if the user preference is on

`automation` · trigger `called-by: Document.insert` · applies to all documents · confidence high

Unless the system is migrating, installing or running the setup wizard, a user whose record has `follow_created_documents` set is made a follower of the document just inserted. Following is skipped for Communication, ToDo, Email Unsubscribe, File, Comment, Email Account, Email Domain and log types, for types that do not track changes, for the Administrator, for a user who cannot read the document, for a user without follow notifications enabled, without permission to create a Document Follow, or who already follows it.

**Settings**

- User `follow_created_documents`: turns auto-follow on.
- User `document_follow_notify`: must be set for the follow record to be created.

**Evidence** [document.py L776–779](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L776-L779) `Document.insert`; [document_follow.py L39–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/document_follow.py#L39-L79) `_follow_document`

---

<a id="f-model-148"></a>

### F-MODEL-148 · Files attached to an unsaved document are moved to its real name

`automation` · trigger `called-by: Document.insert` · applies to documents with Attach fields first saved from the desk · confidence medium

If the document carries a temporary name (`__temporary_name`), each filled Attach or Attach Image field on the parent has its files relinked from the temporary name to the final one. For each child row of a Table field, File records matching the field's file address and the parent's temporary name are re-pointed to the document's name. The temporary name is deleted afterwards only when the loop reaches its end.

**Open questions**

- The relinking helper relink_files was not examined line by line here.

**Evidence** [utils.py L444–474](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/file/utils.py#L444-L474) `relink_mismatched_files`; [document.py L764–764](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L764-L764) `Document.insert`

---

<a id="f-model-149"></a>

### F-MODEL-149 · An amendment may only be created from a cancelled document

`validation` · trigger `called-by: Document.insert` · applies to documents with amended_from set · confidence high

When a new document names a source in `amended_from`, the stored document status of that source (same document type) must be 2 (cancelled).

**Refused when**

- The source named by `amended_from` does not have status 2 (including a source that does not exist): the amendment is refused and the user is told to cancel the document first.

**Evidence** [document.py L875–879](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L875-L879) `Document.validate_amended_from`

---

<a id="f-model-150"></a>

### F-MODEL-150 · Attachments are copied to an amendment

`automation` · trigger `called-by: Document.insert` · applies to documents with amended_from set · confidence high

Every attachment of the amended-from document is duplicated as a new File record pointing at the new document, keeping the file address, file name, attached field and privacy flag; a missing folder defaults to Home/Attachments. The file content itself is referenced by address, not re-uploaded here.

**Edge cases**

- Each copy is saved normally, so the File record's own permission and validation checks apply to the current user and a refusal stops the insert.

**Evidence** [document.py L886–900](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L886-L900) `Document.copy_attachments_from_amended_from`

---

<a id="f-model-151"></a>

### F-MODEL-151 · A locked document cannot be saved or queued

`validation` · trigger `called-by: Document._save, Document.discard, Document.queue_action` · applies to all documents · confidence high

If the document has a creation time and is currently locked, saving it (including submit and cancel, which save), discarding it or queuing an action on it is refused. When the lock is older than 30 minutes the refusal also offers a Force Unlock action that calls the unlock endpoint for this document. A document without a creation time, or not locked, passes.

**Conditions**

- `creation` is set and `is_locked` is true.

**Refused when**

- The document is locked because it is queued for background execution: a document-locked error asks the user to try again later.

**Evidence** [document.py L782–805](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L782-L805) `Document.check_if_locked`; [document.py L275–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L275-L276) `<module>`

---

<a id="f-model-153"></a>

### F-MODEL-153 · Save routes new documents to insert and resets per-save flags

`state` · trigger `api: Document.save (desk save, REST update, submit, cancel, server code)` · applies to all documents · confidence high

`save` does nothing while the document is being printed (`in_print`). Otherwise it resets the fired-notification list, applies the `ignore_permissions` argument when given, and sets the flag `ignore_version` to the `ignore_version` argument, or, when that is not given, to whether the system is running tests. If the document is marked new (`__islocal`) or has no name, it is inserted instead and the remaining save steps do not apply.

**Evidence** [document.py L807–809](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L807-L809) `Document.save`; [document.py L820–831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L820-L831) `Document._save`

---

<a id="f-model-154"></a>

### F-MODEL-154 · Order of steps when saving an existing document

`state` · trigger `called-by: Document._save` · applies to all documents · confidence high

Saving an existing document follows a fixed order, and a refusal at any step stops it before the database write. The write permission is checked after defaults are applied and masked values restored.

**Steps**

1. Refuse if locked.
2. Apply defaults.
3. Restore masked values from the database.
4. Check `write` permission.
5. Stamp user and time.
6. Copy status to children.
7. Load the stored copy, check for concurrent changes and derive the action.
8. Set `parent`, `parenttype` and missing names on children.
9. Reset fields at permission levels the user cannot write.
10. Validate links.
11. Run the before-save events.

**Refused when**

- The user lacks write permission on the document: refused.

**Evidence** [document.py L833–846](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L833-L846) `Document._save`

---

<a id="f-model-155"></a>

### F-MODEL-155 · Field validations are skipped on cancel and change checks apply after submit

`state` · trigger `called-by: Document._save` · applies to all documents · confidence high

After the before-save events, the full field validation runs for every action except `cancel`; on cancel only the workflow state is moved to its cancelled state. When the action is `update_after_submit`, the check that protects submitted values also runs. The document status is then copied to children, a Single is written to the singles store or else the row is updated, child tables are synchronised, computed child tables are reset, post-save events run and the `__unsaved` marker is removed.

**Evidence** [document.py L848–872](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L848-L872) `Document._save`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-156"></a>

### F-MODEL-156 · Child table synchronisation on save

`data-model` · trigger `called-by: Document.update_children from Document._save` · applies to all documents · confidence high

For every table field of a non-virtual document type, rows stored in the database that belong to this parent, parent type and field but are not among the document's existing (already saved, named) rows are deleted; if the document has no such rows, all stored rows of that field are deleted. Then every row in the document is updated or inserted. Deletion is a direct query, so no delete events run for removed rows.

**Evidence** [document.py L904–909](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L904-L909) `Document.update_children`; [document.py L913–943](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L913-L943) `Document.update_child_table`

---

<a id="f-model-157"></a>

### F-MODEL-157 · Child tables excluded from row deletion or syncing

`data-model` · trigger `called-by: Document.update_child_table` · applies to all documents · confidence high

A virtual table field is skipped completely. Rows are not deleted (but the rows present are still updated or inserted) when the child type is listed in the flag `ignore_children_type` or the child type is virtual.

**Evidence** [document.py L914–922](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L914-L922) `Document.update_child_table`

---

<a id="f-model-158"></a>

### F-MODEL-158 · Computed child tables are recomputed after a write

`data-model` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

After a document is written, the cached values of all virtual (computed) table fields are discarded so that they are rebuilt the next time they are read.

**Evidence** [document.py L947–949](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L947-L949) `Document.reset_computed_child_tables`

---

<a id="f-model-159"></a>

### F-MODEL-159 · Access to the previous values of a saved document

`data-model` · trigger `called-by: controller and hook code during save` · applies to all documents · confidence high

`get_doc_before_save` returns the stored copy loaded at the start of the current save, or nothing. `get_value_before_save` returns one field from that copy, or nothing when there is no copy (for example on insert or outside a save).

**Evidence** [document.py L951–952](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L951-L952) `Document.get_doc_before_save`; [document.py L980–983](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L980-L983) `Document.get_value_before_save`; [document.py L975–975](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L975-L975) `Document.get_value_before_save`

---

<a id="f-model-160"></a>

### F-MODEL-160 · Deciding whether a field value changed

`calculation` · trigger `called-by: controller code (has_value_changed)` · applies to all documents · confidence high

A field counts as changed when there is no previous copy (so every field is changed on a new document). Otherwise the previous and current values are compared for inequality, after converting the current value according to the previous value's kind: a date-time, a date or a time span, so that a string and a stored value of the same moment compare equal.

**Edge cases**

- An empty current value is converted before comparison: for a stored date it becomes today's date, so clearing a date that held today's date is reported as unchanged.
- For a stored date-time a missing (None) current value becomes the current moment, and for a stored time span an empty value becomes zero, so clearing a stored zero time is reported as unchanged.

**Evidence** [document.py L958–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L958-L973) `Document.has_value_changed`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [data.py L165–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L165-L166) `get_datetime`; [data.py L205–205](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L205-L205) `get_timedelta`

---

<a id="f-model-161"></a>

### F-MODEL-161 · Choosing the name of a new document

`naming` · trigger `called-by: Document.insert` · applies to all documents · confidence high

A name already marked as assigned (flag `name_set`) is kept unless forced. If the client supplied `__newname` and the type's naming rule is Prompt (compared case-insensitively), that value is validated and used, and child rows are not named in this step. Otherwise an explicit `set_name` is validated and used, or the standard naming engine assigns one; then, unless `set_child_names` is false, every non-computed child row is named too. The flag `name_set` is then set.

**Porting notes**

- In the Prompt branch child rows are not named here; insert relies on the row insert to name them.

**Evidence** [document.py L988–1009](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L988-L1009) `Document.set_new_name`

---

<a id="f-model-162"></a>

### F-MODEL-162 · Display title of a document

`data-model` · trigger `called-by: controller and UI code (get_title)` · applies to all documents · confidence high

The display title is the value of the type's title field, or an empty string when that value is empty.

**Evidence** [document.py L1011–1013](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1011-L1013) `Document.get_title`

---

<a id="f-model-163"></a>

### F-MODEL-163 · Title templates are filled before saving

`defaulting` · trigger `called-by: Document.run_before_save_methods (validate, before_submit, before_cancel, update after submit)` · applies to types whose title field is named title · confidence high

Only when the type's title field is the field `title`: if that field's `options` hold a template, the title is rebuilt from the document's values each time the before-save step reaches it, overwriting what was there. Otherwise, only for a new document with an empty title and a field `default`, the default is used as the template. Missing (None) values are substituted as empty strings.

**Conditions**

- The type's `title_field` is `title`.
- The before-save step was not cut short by the `ignore_validate` flag.

**Edge cases**

- A template that names a key the document does not have fails the save with a lookup error.
- The template is applied for every save action, including cancel and update after submit.

**Evidence** [document.py L1026–1033](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1026-L1033) `Document.set_title_field`; [document.py L1018–1024](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1018-L1024) `Document.set_title_field.get_values`; [document.py L1749–1763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1749-L1763) `Document.run_before_save_methods`

---

<a id="f-model-164"></a>

### F-MODEL-164 · Storage of Single documents

`data-model` · trigger `called-by: Document.insert, Document._save` · applies to Single document types · confidence high

Saving a non-virtual Single replaces all of its stored values: every row for that document type is deleted and one row per field (except `doctype`) is inserted. Any cached values for the type are then dropped. A virtual Single writes nothing.

**Evidence** [document.py L1037–1050](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1037-L1050) `Document.update_single`

---

<a id="f-model-165"></a>

### F-MODEL-165 · Stamping modified and creation details

`defaulting` · trigger `called-by: Document.insert, Document._save, Document.discard, Document.deferred_insert` · applies to all documents · confidence high

Before writing, the incoming `modified` value is remembered for the concurrency check. Then `modified` and `modified_by` are set to now and the session user, unless the flag `keep_user_and_timestamp` is set and a `modified` value already exists. For a new document, `creation` and `owner` are copied from those two, except during install, patch or migrate, or when keeping is requested and a creation time exists.

**Evidence** [document.py L1053–1068](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1053-L1068) `Document.set_user_and_timestamp`

---

<a id="f-model-166"></a>

### F-MODEL-166 · Child rows inherit timestamps and the document is marked as being saved

`defaulting` · trigger `called-by: Document.set_user_and_timestamp` · applies to all documents · confidence high

Every child row receives the parent's `modified` and `modified_by`; a row without an `owner` or `creation` takes the parent's. The document type and name are then added to the list of documents currently being saved (`currently_saving`), and while they are on it a direct field write (`db_set`) does not stamp a new modification time or user.

**Edge cases**

- The entry is removed only when the post-save step completes, so after a failed save or a discard it stays for the rest of the request.

**Evidence** [document.py L1070–1078](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1070-L1078) `Document.set_user_and_timestamp`; [document.py L1859–1880](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1859-L1880) `Document.db_set`; [document.py L1820–1821](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1820-L1821) `Document.run_post_save_methods`

---

<a id="f-model-167"></a>

### F-MODEL-167 · Child rows take the parent document status

`state` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

The document status (draft, submitted or cancelled) of the parent is written onto every non-computed child row.

**Evidence** [document.py L1082–1085](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1082-L1085) `Document.set_docstatus`

---

<a id="f-model-168"></a>

### F-MODEL-168 · Field validation sequence for the parent

`validation` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

The parent is validated in this order: mandatory fields, data-field formats, select values, non-negative numbers, rating clamp, code fields, name-field synchronisation, extraction of images embedded in text editors, content sanitising, password storage, workflow transition, and length limits.

**Evidence** [document.py L1088–1099](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1088-L1099) `Document._validate`

---

<a id="f-model-169"></a>

### F-MODEL-169 · Field validations for child rows and new-versus-existing handling

`validation` · trigger `called-by: Document._validate` · applies to all documents · confidence high

Each child row then runs the data format, select, non-negative, rating, code, name synchronisation, image extraction, sanitising (with the parent's save action), password and length steps; workflow is not repeated per row. Finally, a new document has the system fields `_user_tags`, `_assign`, `_liked_by` and `_seen` cleared, while an existing one is checked for changes to set-once fields.

**Evidence** [document.py L1101–1117](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1101-L1117) `Document._validate`; [__init__.py L100–100](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L100-L100) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-170"></a>

### F-MODEL-170 · Negative values are refused in non-negative numeric fields

`validation` · trigger `called-by: Document._validate (parent and child rows)` · applies to all documents · confidence high

For every field marked `non_negative` of type Int, Float, Currency or Percent, a value below 0 (empty counts as 0) is refused. For a child row the message gives the child type, row number and field label.

**Refused when**

- A non-negative numeric field holds a value below 0: a negative-value error names the field (and the row for child rows).

**Evidence** [document.py L1134–1139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1134-L1139) `Document._validate_non_negative`; [document.py L1121–1132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1121-L1132) `Document._validate_non_negative.get_msg`

---

<a id="f-model-171"></a>

### F-MODEL-171 · Rating values are clamped to between 0 and 1

`calculation` · trigger `called-by: Document._validate (parent and child rows)` · applies to all documents · confidence high

Every Rating field is converted to a decimal number (empty or non-numeric becomes 0) and limited to the range 0 to 1 inclusive.

**Formula**

rating = max(0, min(value, 1))

**Evidence** [document.py L1142–1148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1142-L1148) `Document._fix_rating_value`

---

<a id="f-model-172"></a>

### F-MODEL-172 · Workflow transition is validated and the state follows the action

`state` · trigger `called-by: Document._validate` · applies to document types with an active workflow · confidence high

Except while installing the framework itself, a document whose type has a workflow has its state transition validated; for any action other than a plain `save`, the workflow state field is then aligned with the action.

**Conditions**

- `in_install` is not the framework app.
- A workflow exists for the type.

**Evidence** [document.py L1154–1160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1154-L1160) `Document.validate_workflow`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-174"></a>

### F-MODEL-174 · Set-once fields cannot change after creation

`validation` · trigger `called-by: Document._validate for existing documents` · applies to all documents · confidence high

When a stored copy exists, each field flagged set-once is compared with its stored value: table fields by row-by-row comparison, Datetime fields with both values present by parsed date-time, Date, Datetime (when one side is empty) and Time fields by their string form, and all others by direct inequality. The check applies to the parent only.

**Refused when**

- A set-once field differs from the stored value: a cannot-change-constant error names the field label.

**Edge cases**

- For Date and Time fields, and for a Datetime field with one side empty, a missing value and an empty string differ in string form and are treated as a change.

**Evidence** [document.py L1170–1196](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1170-L1196) `Document.validate_set_only_once`

---

<a id="f-model-175"></a>

### F-MODEL-175 · Whether a child table is unchanged

`calculation` · trigger `called-by: Document.validate_set_only_once` · applies to all documents · confidence high

A child table is unchanged only when the document is not new, it has the same number of rows as stored, and each row at the same position is equal in every value except `modified`, `modified_by` and `creation`, with dates compared as strings. Reordering rows therefore counts as a change.

**Evidence** [document.py L1201–1225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1201-L1225) `Document.is_child_table_same`

---

<a id="f-model-176"></a>

### F-MODEL-176 · Fields above the user read level are removed from a document

`permission` · trigger `called-by: desk form load, REST read and method responses, Document.copy_with_fieldlevel_read_permissions` · applies to all documents · confidence high

For any user other than Administrator, fields with a permission level (`permlevel`) above 0 that the user's roles cannot read are deleted from the parent object and from every child row, including computed child tables; then masked fields are masked. If every field of the document and its child types is at level 0, only masking is applied. This changes the in-memory object, so the object must not be saved afterwards as if complete.

**Evidence** [document.py L1229–1257](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1229-L1257) `Document.apply_fieldlevel_read_permissions`

---

<a id="f-model-177"></a>

### F-MODEL-177 · A restricted copy is returned when the original must stay complete

`permission` · trigger `called-by: REST create and update responses, client and workflow APIs` · applies to all documents · confidence high

Where the caller still needs the whole document (for queued webhooks or jobs), a restricted copy is produced instead. The same object is returned for Administrator or when nothing would be removed or masked; otherwise a deep copy is made from the document's values and the read restrictions are applied to the copy.

**Evidence** [document.py L1262–1267](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1262-L1267) `Document.copy_with_fieldlevel_read_permissions`

---

<a id="f-model-178"></a>

### F-MODEL-178 · Detecting whether read restrictions apply

`permission` · trigger `called-by: Document.copy_with_fieldlevel_read_permissions` · applies to all documents · confidence high

Restrictions apply if the type or any child type (computed tables included) has a masked field for the user, or if any field or child field uses a non-zero permission level that is not among the levels the user can read.

**Evidence** [document.py L1271–1281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1271-L1281) `Document._has_fieldlevel_read_restrictions`

---

<a id="f-model-179"></a>

### F-MODEL-179 · Masked placeholders are replaced by stored values before saving

`permission` · trigger `called-by: Document._save` · applies to all documents · confidence high

So that a placeholder sent back by the client is not treated as real data, the real stored values of masked fields are reloaded from the database and put onto the parent and onto each child row that exists in the database (matched by row name); new rows are left as sent. Skipped during install, for Administrator, for new documents and when there are no masked fields.

**Evidence** [document.py L1286–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1286-L1313) `Document._restore_masked_fields_from_db`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-181"></a>

### F-MODEL-181 · Permission levels granted by the user roles

`permission` · trigger `called-by: read and write restriction checks` · applies to all documents · confidence high

The levels a user has for a permission type (write by default) are the distinct `permlevel` values of the type's permission rows whose role the user holds and which grant that type. For a child document the permission rows of its parent type are used.

**Evidence** [document.py L1340–1348](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1340-L1348) `Document.get_permlevel_access`; [document.py L1357–1363](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1357-L1363) `Document.get_permissions`

---

<a id="f-model-182"></a>

### F-MODEL-182 · Read access to one field

`permission` · trigger `called-by: print view and print format generation` · applies to all documents · confidence high

A user may access a field, for read by default, when the field's permission level is among the levels granted for that permission type.

**Evidence** [document.py L1350–1354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1350-L1354) `Document.has_permlevel_access_to`

---

<a id="f-model-183"></a>

### F-MODEL-183 · Default values on save and insert

`defaulting` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

Except during data import, a new document receives, for every field that is still empty, the value a fresh document of its type would have. Separately, on every save, each new child row in every table field receives the child type's defaults for its empty fields; existing rows are not touched.

**Evidence** [document.py L1366–1380](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1366-L1380) `Document._set_defaults`

---

<a id="f-model-184"></a>

### F-MODEL-184 · Concurrent modification is refused

`validation` · trigger `called-by: Document.insert, Document._save, Document.discard, run_doc_method` · applies to all documents · confidence high

The stored copy is loaded with a row lock (a missing document is an error here) and the save action defaults to `save`. When a stored copy exists, its `modified` time must equal the `modified` value the caller held before stamping (`_original_modified`), both parsed as date-times with empty treated as none. For a new document with no stored copy, only the status transition from draft is checked, unless discarding.

**Refused when**

- The stored `modified` time differs from the one the caller opened: a timestamp-mismatch error asks the user to refresh.
- The document to be updated does not exist: the does-not-exist error is raised.

**Edge cases**

- A new document may be inserted directly as submitted: it is checked as a change from draft, so the action becomes `submit` and submit permission is required.

**Evidence** [document.py L1391–1410](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1391-L1410) `Document.check_if_latest`; [document.py L1428–1430](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1428-L1430) `Document.check_docstatus_transition`

---

<a id="f-model-185"></a>

### F-MODEL-185 · Status transition is checked against the stored status

`state` · trigger `called-by: Document.check_if_latest` · applies to all documents · confidence high

For an existing document that is not a Single and not being discarded, the new status is checked against the stored status. Single documents get no transition check, so their action stays `save`.

**Evidence** [document.py L1412–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1412-L1413) `Document.check_if_latest`

---

<a id="f-model-186"></a>

### F-MODEL-186 · Allowed transitions from draft

`state` · trigger `called-by: Document.check_if_latest` · applies to all documents · confidence high

From stored status draft, keeping draft gives action `save`; moving to submitted gives action `submit` and requires submit permission. Draft directly to cancelled is refused.

**Refused when**

- Draft changed to cancelled: a status-transition error.
- The new status is none of the three known values: a validation error for an invalid status.

**Evidence** [document.py L1425–1436](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1425-L1436) `Document.check_docstatus_transition`

---

<a id="f-model-187"></a>

### F-MODEL-187 · Allowed transitions from submitted and cancelled

`state` · trigger `called-by: Document.check_if_latest` · applies to all documents · confidence high

From stored status submitted, staying submitted gives action `update_after_submit` and requires submit permission; moving to cancelled gives action `cancel` and requires cancel permission. Returning to draft is refused. A document whose stored status is cancelled cannot be edited at all.

**Refused when**

- Submitted changed back to draft: a status-transition error.
- The new status is none of the three known values: a validation error for an invalid status.
- The stored document is cancelled: a validation error says cancelled documents cannot be edited.

**Evidence** [document.py L1438–1453](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1438-L1453) `Document.check_docstatus_transition`

---

<a id="f-model-188"></a>

### F-MODEL-188 · Transition permission is checked on new and stored values

`permission` · trigger `called-by: Document.check_docstatus_transition` · applies to all documents · confidence high

Submit, update-after-submit and cancel require that permission type on the document as it is now and, unless `ignore_permissions` is set, also on the stored copy from before the change, so that edits in the same request cannot grant the right.

**Refused when**

- The user lacks the permission on the changed document or on the stored copy: refused.

**Evidence** [document.py L1455–1458](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1455-L1458) `Document._check_transition_permission`

---

<a id="f-model-189"></a>

### F-MODEL-189 · Children are linked to their parent and named

`data-model` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

Before writing, each non-computed child row gets the parent's name as `parent` and its type as `parenttype`. On save of an existing document, rows without a name are then named by the naming engine.

**Evidence** [document.py L1462–1464](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1462-L1464) `Document.set_parent_in_children`; [document.py L1468–1470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1468-L1470) `Document.set_name_in_children`

---

<a id="f-model-191"></a>

### F-MODEL-191 · Mandatory field enforcement

`validation` · trigger `called-by: Document._validate` · applies to all documents · confidence high

Unless the flag `ignore_mandatory` is set, missing mandatory values are collected from the parent and all non-computed child rows. If any exist, one message is shown for each and then a single mandatory error lists the document type, name and missing fieldnames.

**Refused when**

- At least one mandatory value is missing: a mandatory error listing the fields.

**Evidence** [document.py L1487–1507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1487-L1507) `Document._validate_mandatory`

---

<a id="f-model-192"></a>

### F-MODEL-192 · Link validation refuses missing and cancelled targets

`validation` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

Unless the flag `ignore_links` is set or the action is `cancel`, link values of the parent and every non-computed child row are checked, children being told whether the parent type is submittable. All missing targets are reported together first; if none are missing, all cancelled targets are reported.

**Refused when**

- A linked record does not exist: a link validation error lists the values.
- A linked record is cancelled: a cancelled-link error lists them.

**Evidence** [document.py L1510–1528](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1510-L1528) `Document._validate_links`

---

<a id="f-model-193"></a>

### F-MODEL-193 · Link values are read in batches

`data-model` · trigger `called-by: Document._validate_links` · applies to all documents · confidence high

To avoid one query per link, the targets of all Link fields that have a string value and a target type (excluding Single and virtual targets) are grouped by target type and the columns needed. Groups with at least 2 distinct names are read in batches of 1000 with no ordering; smaller groups are left to the per-link check.

**Evidence** [document.py L1531–1544](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1531-L1544) `Document._prefetch_link_values`; [document.py L1547–1563](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1547-L1563) `Document._get_link_names_to_prefetch`

---

<a id="f-model-194"></a>

### F-MODEL-194 · Listing all child rows

`data-model` · trigger `called-by: save, validation and naming steps` · applies to all documents · confidence high

The child rows of a document are gathered table by table from all non-computed table fields (computed ones only on request), optionally limited to one child type; empty tables contribute nothing.

**Evidence** [document.py L1571–1581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1571-L1581) `Document.get_all_children`

---

<a id="f-model-195"></a>

### F-MODEL-195 · Lifecycle events run controller code then every extension

`automation` · trigger `called-by: all lifecycle steps (run_method)` · applies to all documents · confidence high

Running an event method calls the controller method if the document has one (if not, the event still proceeds), then the handlers registered for it, then in order: notifications, webhooks, server scripts for the event and automations. Method names starting with an underscore are refused.

**Refused when**

- An underscore-prefixed method name is passed: an error is raised.

**Evidence** [document.py L1586–1605](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1586-L1605) `Document.run_method`; [document.py L1590–1595](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1590-L1595) `Document.run_method.fn`; [document.py L1607–1608](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1607-L1608) `Document.run_trigger`

---

<a id="f-model-196"></a>

### F-MODEL-196 · When notifications are evaluated

`automation` · trigger `called-by: Document.run_method` · applies to all documents · confidence high

Notifications are not evaluated for `onload`, during a patch or install, or during an import that mutes emails. Otherwise the enabled Notification records of the document type are read (cached per type).

**Conditions**

- Notification `enabled` is 1 and `document_type` matches.

**Evidence** [document.py L1612–1639](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1612-L1639) `Document.run_notifications`

---

<a id="f-model-197"></a>

### F-MODEL-197 · Which notification event fires for which document event

`automation` · trigger `called-by: Document.run_method` · applies to all documents · confidence high

`on_update` fires Save notifications, `after_insert` New, `on_submit` Submit, `on_cancel` Cancel, and `on_change` Value Change except while inserting or deleting. A notification of type Method fires when the method name equals its configured `method`. Each notification is evaluated at most once per save operation.

**Evidence** [document.py L1648–1664](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1648-L1664) `Document.run_notifications`; [document.py L1642–1646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1642-L1646) `Document.run_notifications._evaluate_alert`

---

<a id="f-model-198"></a>

### F-MODEL-198 · Submit and cancel set the status and save

`state` · trigger `api: Document.submit, Document.cancel (whitelisted); desk save and cancel; submission queue` · applies to submittable documents · confidence high

Submitting sets the document status to submitted (1) and saves; cancelling sets it to cancelled (2) and saves. Permissions and transitions are enforced by the save. Controllers may override the public methods and call the underscored ones.

**Evidence** [document.py L1666–1669](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1666-L1669) `Document._submit`; [document.py L1671–1674](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1671-L1674) `Document._cancel`; [document.py L1685–1688](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1685-L1688) `Document.submit`; [document.py L1690–1693](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1690-L1693) `Document.cancel`

---

<a id="f-model-199"></a>

### F-MODEL-199 · Desk save action maps to a document status

`state` · trigger `api: frappe.desk.form.save.savedocs, cancel, discard` · applies to all documents · confidence high

The desk sends the action Save, Submit, Update or Cancel, which sets status draft, submitted, submitted or cancelled; a submitted status calls `submit`, anything else `save`. A Cancel reloads the stored document first. Submit of a type with `queue_in_background` is queued when the scheduler is active. The separate cancel endpoint may first set the workflow state field and is also queued for such types.

**Settings**

- DocType `queue_in_background`: submit and cancel go to the submission queue.

**Evidence** [save.py L19–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/save.py#L19-L47) `savedocs`; [save.py L66–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/save.py#L66-L80) `cancel`; [document.py L1666–1669](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1666-L1669) `Document._submit`

---

<a id="f-model-200"></a>

### F-MODEL-200 · Discarding a draft marks it cancelled without save validations

`state` · trigger `api: Document.discard (whitelisted), frappe.desk.form.save.discard` · applies to draft documents · confidence high

Discard refuses a locked document, stamps the user and time, and applies the concurrent-modification check. Only a draft may be discarded, and unless `ignore_permissions` is set the user needs write permission. It runs `before_discard`, writes status 2 (cancelled) directly to the database, then runs `on_discard`. No validate, cancel events or back-link checks run.

**Steps**

1. Lock check.
2. Stamp and concurrency check.
3. Require draft status.
4. Require write permission.
5. Run `before_discard`, set status, run `on_discard`.

**Refused when**

- The document is not a draft: a validation error says only drafts can be discarded.
- The user lacks write permission: refused.
- The document is locked or was modified meanwhile: refused by those checks.

**Edge cases**

- The status is written by a direct field write, which still runs the `before_change` and `on_change` events and stores the modification time stamped at the start of the discard.
- Discarding a document that was never saved fails, because there is no stored copy to compare with.

**Evidence** [document.py L1698–1713](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1698-L1713) `Document.discard`; [document.py L1883–1912](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1883-L1912) `Document.db_set`; [document.py L1398–1403](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1398-L1403) `Document.check_if_latest`

---

<a id="f-model-201"></a>

### F-MODEL-201 · Renaming a document from its own object

`state` · trigger `api: Document.rename (whitelisted)` · applies to all documents · confidence high

The public rename of a document object requires write permission on the document unless `ignore_permissions` is set. It then calls the internal rename with the new name, `merge` and `force`; the internal step calls the rename engine, stores the resulting name on the object and reloads it from the database. The public method accepts `validate_rename` but does not pass it on, so validation is always on there.

**Refused when**

- The user lacks write permission: refused.

**Evidence** [document.py L1718–1720](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1718-L1720) `Document.rename`; [document.py L1680–1683](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1680-L1683) `Document._rename`

---

<a id="f-model-202"></a>

### F-MODEL-202 · Before-save events per action

`state` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

First the current user is recorded as the only viewer. `before_validate` runs for `save` and `submit`, even when validation is ignored. If the flag `ignore_validate` is set nothing else runs. Otherwise save runs `validate` then `before_save`; submit runs `validate` then `before_submit`; cancel runs only `before_cancel`; update after submit runs only `before_update_after_submit`. Title templates are then applied.

**Evidence** [document.py L1743–1763](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1743-L1763) `Document.run_before_save_methods`

---

<a id="f-model-203"></a>

### F-MODEL-203 · Loading the stored copy before saving

`data-model` · trigger `called-by: check_if_latest, get_latest, db_set` · applies to all documents · confidence high

For a document that is not new, the stored version is loaded with a row lock into `_doc_before_save`; if it does not exist, the error propagates only when requested, otherwise the message is cleared and no copy is held. Each current child row in a non-computed table is paired with the stored row of the same name.

**Refused when**

- The document no longer exists and the caller asked for errors: a does-not-exist error.

**Evidence** [document.py L1768–1785](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1768-L1785) `Document.load_doc_before_save`

---

<a id="f-model-204"></a>

### F-MODEL-204 · Post-save events per action

`state` · trigger `called-by: Document.insert, Document._save` · applies to all documents · confidence high

After writing, save runs `on_update`; submit runs `on_update` then `on_submit`; cancel runs `on_cancel` and then the linked-document check; update after submit runs `on_update_after_submit`.

**Evidence** [document.py L1795–1804](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1804) `Document.run_post_save_methods`

---

<a id="f-model-205"></a>

### F-MODEL-205 · Housekeeping after every save

`automation` · trigger `called-by: Document.run_post_save_methods` · applies to all documents · confidence high

Then the document cache is cleared (except for new documents during import), clients are notified unless the flag `notify_update` is false, the global search index is updated, a version record is written if applicable, `on_change` runs and the document is removed from the currently-saving list.

**Evidence** [document.py L1806–1821](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1806-L1821) `Document.run_post_save_methods`

---

<a id="f-model-207"></a>

### F-MODEL-207 · Saving resets who has seen the document

`automation` · trigger `called-by: Document.run_before_save_methods` · applies to types that track seen · confidence high

For an existing, non-Single document of a type with `track_seen`, the `_seen` list is replaced by only the current user, without changing the modification time.

**Evidence** [document.py L1828–1835](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1828-L1835) `Document.reset_seen`

---

<a id="f-model-208"></a>

### F-MODEL-208 · Realtime notifications of a change

`integration` · trigger `called-by: post-save, db_set with notify, delete, background actions` · applies to all documents · confidence high

Unless importing, patching, migrating or installing, a document-updated event with the modified time, type and name is published to that document's viewers after commit. A list-updated event with the acting user is also published unless the type is read-only, Single or a child table.

**Evidence** [document.py L1839–1857](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1839-L1857) `Document.notify_update`

---

<a id="f-model-209"></a>

### F-MODEL-209 · All entry points share the same delete routine

`integration` · trigger `called-by: frappe.delete_doc, Document.delete` · applies to all documents · confidence high

The public helper `frappe.delete_doc` hands every argument unchanged to the delete routine. Deleting a loaded document object calls that helper with the document's own type and name, its current flags, and the caller's `ignore_permissions`, `force` and `delete_permanently` choices, all off by default; `for_reload`, `ignore_on_trash` and `ignore_missing` cannot be set this way.

**Edge cases**

- The delete routine's own rules govern what happens after the hand-over.

**Evidence** [__init__.py L770–795](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L770-L795) `delete_doc`; [document.py L1722–1731](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1722-L1731) `Document.delete`; [delete_doc.py L24–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L24-L35) `delete_doc`

---

<a id="f-model-210"></a>

### F-MODEL-210 · Standard columns of every record

`data-model` · trigger `called-by:Meta._valid_columns; called-by:Document.as_dict` · applies to all document types · confidence high

Every record has the standard fields `doctype`, `name`, `owner`, `creation`, `modified`, `modified_by`, `docstatus` and `idx`; the metadata keeps the same list without `doctype` as its columns. Child table rows also have `parent`, `parentfield` and `parenttype`. When a document is exported as data, the caller can ask to remove the standard fields or the child-table fields.

**Evidence** [__init__.py L86–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L86-L98) `<module>`; [meta.py L128–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L128-L128) `Meta`; [document.py L2810–2818](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2810-L2818) `Document.as_dict`; [meta.py L270–272](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L270-L272) `Meta._valid_columns`

---

<a id="f-model-211"></a>

### F-MODEL-211 · Reserved attribute names

`validation` · trigger `validate` · applies to DocType · confidence high

The names `doctype`, `flags`, `_parent_doc`, `_doc_before_save`, `_action`, `dont_update_if_missing` and the names of the computed cached attributes of a document are reserved. Setting such a key on a document is silently ignored, and a document type cannot define a field with a reserved name.

**Refused when**

- A field name is a reserved name.

**Evidence** [document.py L3756–3777](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3756-L3777) `<module>`; [document.py L2469–2471](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2469-L2471) `Document.set`; [document.py L2410–2413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2410-L2413) `Document.update`; [doctype.py L1400–1406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/doctype/doctype.py#L1400-L1406) `validate_fields.check_invalid_fieldnames`

---

<a id="f-model-212"></a>

### F-MODEL-212 · Document signature names the lock file

`data-model` · trigger `called-by: lock, unlock, is_locked, check_if_locked` · applies to all documents · confidence high

The signature of a document is the SHA-224 hex digest of its document type and name joined by a colon. It names the lock file, which is created in the site's locks folder with the signature lower-cased. The signature is used for document locking; the framework does not build private links from it, although the method is described as doing so.

**Evidence** [document.py L2165–2167](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2165-L2167) `Document.get_signature`; [file_lock.py L67–68](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/file_lock.py#L67-L68) `get_lock_path`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="f-model-213"></a>

### F-MODEL-213 · Acquiring a document lock

`state` · trigger `called-by: Document.queue_action and controller code` · applies to all documents · confidence high

To lock a document, an existing lock older than 3 hours is deleted and ignored. If a live lock exists and a timeout in seconds was given, the caller waits, checking once a second for up to that many times; if the lock still exists the attempt is refused. Otherwise the lock file is created and the document is remembered in the request's list of locked documents.

**Refused when**

- A live lock exists and was not released within the timeout (immediately when no timeout is given): a document-locked error is raised.

**Porting notes**

- The lock is a file on the application host, explicitly weak and race prone; a port needs a shared, atomic lock.

**Evidence** [document.py L2249–2264](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2249-L2264) `Document.lock`; [document.py L275–275](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L275-L275) `<module>`

---

<a id="f-model-214"></a>

### F-MODEL-214 · Releasing a document lock

`state` · trigger `called-by: execute_action, unlock endpoint, transaction rollback callback` · applies to all documents · confidence high

Unlocking deletes the lock file (a missing file is not an error) and removes the document from the request's list of locked documents.

**Evidence** [document.py L2268–2270](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2268-L2270) `Document.unlock`; [file_lock.py L59–64](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/file_lock.py#L59-L64) `delete_lock`

---

<a id="f-model-215"></a>

### F-MODEL-215 · Queueing a document action for background execution

`automation` · trigger `called-by: controller code (queue_action), submission queue` · applies to all documents · confidence high

To run an action in the background, the underscored form of the method (for example `_submit` for `submit`) is used when it exists. The document is refused if already locked, then locked. Unless `enqueue_after_commit` is passed as false, the job is enqueued only after the current transaction commits (it defaults to true) and a rollback releases the lock. The job receives the document type, name, action and remaining arguments.

**Refused when**

- The document is already locked: refused.

**Evidence** [document.py L2223–2242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2223-L2242) `Document.queue_action`

---

<a id="f-model-216"></a>

### F-MODEL-216 · Filling only missing values

`defaulting` · trigger `called-by: Document._set_defaults and controller code` · applies to all documents · confidence high

Values from a source document or mapping are copied only when the source value is not None, the current value is None and the field is not listed in `dont_update_if_missing` (emptied when a document is initialised from data). Zero and empty string therefore count as present and are not overwritten.

**Evidence** [document.py L2432–2443](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2432-L2443) `Document.update_if_missing`; [document.py L488–489](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L488-L489) `Document.init_from_dict`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-217"></a>

### F-MODEL-217 · Hooked handlers: order, signature and transaction control

`automation` · trigger `called-by: Document.run_method` · applies to all documents · confidence high

Running a hookable method calls the controller method first, then the handlers configured for the document type, then those configured for all types (`*`). A handler is called without the event name only if there are no extra positional arguments and its signature does not accept it, that is, it takes neither variable positional arguments nor more than one positional parameter; otherwise it receives the document, the event name and the arguments. Keyword arguments are always passed. While an application handler runs, committing and rolling back the database transaction is disabled.

**Evidence** [document.py L1996–2005](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1996-L2005) `Document.hook.composer`; [document.py L1979–1991](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1979-L1991) `Document.hook.compose.runner`; [document.py L1977–1993](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1977-L1993) `Document.hook.compose`; [document.py L285–293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L285-L293) `_accepts_method_argument`; [document.py L1978–1989](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1978-L1989) `Document.hook.compose.runner`

**Tests cited** `TestDocEventHandlerDispatch.test_doc_method_default_handler_called_with_method`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-218"></a>

### F-MODEL-218 · Handler return values are combined

`automation` · trigger `called-by: Document.run_method` · applies to all documents · confidence high

Return values of the controller method and handlers are combined: None is ignored, dictionaries are merged with later keys winning, and any other value replaces what was collected. The result is returned and the temporary store removed.

**Edge cases**

- If a value that is not a dictionary has already been collected and a later handler returns a dictionary, merging it fails.

**Evidence** [document.py L1966–1975](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1966-L1975) `Document.hook.add_to_return_value`; [document.py L1958–2007](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1958-L2007) `Document.hook`

---

<a id="f-model-219"></a>

### F-MODEL-219 · How event handler registrations are collected

`integration` · trigger `called-by: Document.hook` · applies to all documents · confidence high

The `doc_events` hooks of installed applications are collected per document type; a registration keyed by a tuple of types applies to each. The result is cached for the request.

**Evidence** [__init__.py L970–982](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L970-L982) `get_doc_hooks`; [document.py L1998–1998](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1998-L1998) `Document.hook.composer`

---

<a id="f-model-220"></a>

### F-MODEL-220 · Direct field write bypasses validation

`state` · trigger `called-by: controller and server code (db_set)` · applies to all documents · confidence high

`db_set` sets one field, or several from a dictionary, on the object and in the database without validation or permission checks. Unless `update_modified` is false or the document is in the currently-saving list, `modified` and `modified_by` are first set to now and the session user on the object. If no stored copy is held and the type is not a child table, it is loaded. Then `before_change` runs; a document with no name stops there.

**Evidence** [document.py L1871–1890](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1871-L1890) `Document.db_set`; [document.py L1859–1859](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1859-L1859) `Document.db_set`

---

<a id="f-model-221"></a>

### F-MODEL-221 · Direct field write: storage, events and options

`data-model` · trigger `called-by: Document.db_set` · applies to all documents · confidence high

The value is written to the singles store for Single types or to the document's row otherwise, passing the modification stamp and `update_modified`. Then `on_change` runs, clients are notified only if `notify` is true, and the transaction is committed only if `commit` is true.

**Porting notes**

- For a Single with a dictionary argument, the dictionary is passed through as the field argument.

**Evidence** [document.py L1892–1918](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1892-L1918) `Document.db_set`

---

<a id="f-model-222"></a>

### F-MODEL-222 · Reading a stored field value

`data-model` · trigger `called-by: controller code (db_get, get_db_value)` · applies to all documents · confidence high

Both readers query the database for the given field of this document, bypassing the values held in the object.

**Evidence** [document.py L1920–1922](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1920-L1922) `Document.db_get`; [document.py L2445–2446](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2445-L2446) `Document.get_db_value`

---

<a id="f-model-223"></a>

### F-MODEL-223 · Cancel is refused while submitted documents link to it

`validation` · trigger `called-by: Document.run_post_save_methods on cancel` · applies to all documents · confidence high

Unless the flag `ignore_links` is set, after `on_cancel` the direct and dynamic link checks of the delete engine run in cancel mode and refuse the cancellation when other documents still depend on this one. Because this happens after the write, the transaction must be rolled back.

**Refused when**

- Another document still links to this one: the cancellation is refused by the link checks.

**Evidence** [document.py L1928–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1928-L1930) `Document.check_no_back_links_exist`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`

---

<a id="f-model-224"></a>

### F-MODEL-224 · When a version record is skipped

`automation` · trigger `called-by: Document.run_post_save_methods` · applies to all documents · confidence high

No version record is kept when the type does not have `track_changes`, the document is itself a Version, the flag `ignore_version` is set, the system is installing, or there is no previous copy during a patch.

**Evidence** [document.py L1936–1943](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1936-L1943) `Document.save_version`

---

<a id="f-model-225"></a>

### F-MODEL-225 · What a version record compares

`automation` · trigger `called-by: Document.save_version` · applies to all documents · confidence high

The new state is compared with the stored copy, or for a new amendment with the document named in `amended_from`. With neither, a record is made only if the flag `updater_reference` is present (recording creation time, creator and that reference). Otherwise it is saved, ignoring permissions, only when the difference is non-empty.

**Evidence** [document.py L1945–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1945-L1955) `Document.save_version`; [version.py L60–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L60-L73) `Version.for_insert`; [version.py L49–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L49-L57) `Version.set_diff`

---

<a id="f-model-226"></a>

### F-MODEL-226 · Only whitelisted controller methods may be called remotely

`permission` · trigger `api: REST document method execution` · applies to all documents · confidence high

Before a remote call of a document method, the method must exist on the document and be in the whitelist; guests additionally need it to allow guests.

**Refused when**

- The method does not exist: a not-found error.
- The method is not whitelisted (or not allowed for guests): a permission error.
- A guest whose session expired: a session-expired error.

**Evidence** [document.py L2010–2014](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2010-L2014) `Document.is_whitelisted`; [__init__.py L496–504](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L496-L504) `is_whitelisted`

---

<a id="f-model-227"></a>

### F-MODEL-227 · Running a document method from the desk

`permission` · trigger `api: frappe.handler run_doc_method` · applies to all documents · confidence high

A method run by type and name loads the stored document with a permission check. A method run with document data requires read permission and passes the concurrent-modification check. The method must be whitelisted and allow the request's HTTP method, is run through the event pipeline, and the returned document has restricted fields removed.

**Refused when**

- The name is not a string or integer: refused.
- No document: a permission error.
- Read permission missing, stale data, or method not whitelisted: refused.

**Evidence** [handler.py L314–358](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L314-L358) `run_doc_method`; [document.py L2009–2014](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2009-L2014) `Document.is_whitelisted`

---

<a id="f-model-228"></a>

### F-MODEL-228 · Conditional check of one field value

`validation` · trigger `called-by: data import and grid import` · applies to all documents · confidence high

`validate_value` reads a field of the given document (or of this one), converts both it and the comparison value to the field's type and tests the stated operator. On failure a message states the field label and the requirement, prefixed with the row number for child rows, and raises the passed exception, or a general validation error when none is passed. The wording differs for `in`, `not in`, the prefix operator `^`, equality and other operators.

**Refused when**

- The comparison is false: refused with the value requirement.

**Evidence** [document.py L2019–2046](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2019-L2046) `Document.validate_value`; [document.py L2016–2016](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2016-L2016) `Document.validate_value`; [document.py L3699–3706](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3699-L3706) `Document.get_value`; [messages.py L48–59](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/messages.py#L48-L59) `msgprint`

---

<a id="f-model-229"></a>

### F-MODEL-229 · A table that must have rows

`validation` · trigger `called-by: controller code (validate_table_has_rows)` · applies to all documents · confidence high

The check refuses when the named table field is not a list with at least one row.

**Refused when**

- The table is empty or missing: an empty-table error (or the exception the caller passed).

**Evidence** [document.py L2050–2054](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2050-L2054) `Document.validate_table_has_rows`

---

<a id="f-model-230"></a>

### F-MODEL-230 · Rounding numeric fields to their precision

`calculation` · trigger `called-by: controller code (round_floats_in)` · applies to all documents · confidence high

Each listed field (by default every Currency, Float and Percent field of the given document) is converted to a decimal and rounded to the field's precision. Listed fields in `do_not_round_fields` are skipped. The precision is taken from the field of the given row's table (or of this document) and exists only for Currency, Float and Percent fields; other fields are converted without rounding. The rounding method is the system setting `rounding_method`, or `Banker's Rounding (legacy)` when unset. A missing or non-numeric value becomes 0, and thousands separators in text are ignored.

**Settings**

- System Settings `rounding_method`: Banker's Rounding, Banker's Rounding (legacy) (default) or Commercial Rounding.

**Refused when**

- The configured rounding method is not one of the three known ones: the rounding is refused as an unknown method.

**Porting notes**

- Precision is looked up on the object the method is called on, with the child table field of the rounded row.

**Evidence** [document.py L2061–2080](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2061-L2080) `Document.round_floats_in`; [document.py L3566–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3566-L3578) `Document.precision`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1244–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1244-L1260) `rounded`

---

<a id="f-model-231"></a>

### F-MODEL-231 · Desk URL of a document

`data-model` · trigger `called-by: controller and template code` · applies to all documents · confidence high

The desk address of a document is built from its type and name.

**Evidence** [document.py L2082–2084](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2082-L2084) `Document.get_url`

---

<a id="f-model-232"></a>

### F-MODEL-232 · Recording that a user has seen a document

`automation` · trigger `called-by: desk form load, inbox, web form` · applies to all documents · confidence high

For a type with `track_seen` that is not Single, and when the database is writable, a user not yet in the `_seen` list is added; the write happens after the response, without changing the modification time.

**Evidence** [document.py L2112–2125](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2112-L2125) `Document.add_seen`

---

<a id="f-model-233"></a>

### F-MODEL-233 · Recording a view of a document

`automation` · trigger `called-by: desk form load` · applies to all documents · confidence high

A View Log is created when the type has `track_views` or the caller forces it. With `unique_views`, nothing is added if that user already has a view log for the document. On a read-only database the record is queued for later insertion; otherwise it is inserted after the response ignoring permissions.

**Evidence** [document.py L2130–2153](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2130-L2153) `Document.add_viewed`

---

<a id="f-model-234"></a>

### F-MODEL-234 · Running work after the response

`automation` · trigger `called-by: add_seen, add_viewed` · applies to all documents · confidence high

Outside a web request, or in tests, the function runs immediately; in a request it is collected and run after the response is sent.

**Evidence** [utils.py L227–239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L227-L239) `commit_after_response`; [document.py L2121–2125](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2121-L2125) `Document.add_seen`

---

<a id="f-model-235"></a>

### F-MODEL-235 · Attaching an error log to a document

`automation` · trigger `called-by: controller code (log_error)` · applies to all documents · confidence high

`log_error` writes an Error Log with the title and message referencing this document, optionally deferred.

**Evidence** [document.py L2155–2163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2155-L2163) `Document.log_error`

---

<a id="f-model-236"></a>

### F-MODEL-236 · Share key for a document

`permission` · trigger `called-by: email link generation` · applies to all documents · confidence high

Asking for a share key first looks for a `Document Share Key` with the same document type, name and expiry value; `no_expiry` forces the expiry to empty. If one exists its key is returned. Otherwise a new one is created ignoring permissions, with a random key whose length is chosen at random from 25 up to, not including, 35. When no expiry was given and `no_expiry` is off, the new record gets an expiry of today plus the system setting `document_share_key_expiry` days, or 90 when unset.

**Settings**

- System Settings `document_share_key_expiry`: lifetime in days of a key created without an expiry (default 90).

**Edge cases**

- A call without an expiry and without `no_expiry` looks for a key with an empty expiry, which the keys it creates do not have, so it creates a new key each time unless a never-expiring key exists.
- The lookup does not test whether the found key has expired.

**Evidence** [document.py L2170–2191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2170-L2191) `Document.get_document_share_key`; [document_share_key.py L25–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_share_key/document_share_key.py#L25-L30) `DocumentShareKey.before_insert`

---

<a id="f-model-237"></a>

### F-MODEL-237 · Users who liked a document

`data-model` · trigger `called-by: controller code (get_liked_by)` · applies to all documents · confidence high

The liked-by list is the parsed `_liked_by` value, or empty.

**Evidence** [document.py L2193–2198](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2193-L2198) `Document.get_liked_by`

---

<a id="f-model-238"></a>

### F-MODEL-238 · Extra data sent to the form on load

`integration` · trigger `called-by: onload hooks and mapping` · applies to all documents · confidence high

A per-document dictionary (`__onload`) is created on first use. `set_onload` stores a key in it; `get_onload` returns one key (an unknown key is an error) or the whole dictionary.

**Evidence** [document.py L2201–2207](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2201-L2207) `Document.__onload`; [document.py L2209–2210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2209-L2210) `Document.set_onload`; [document.py L2212–2213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2212-L2213) `Document.get_onload`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-239"></a>

### F-MODEL-239 · End date must not precede start date

`validation` · trigger `called-by: controller code (validate_from_to_dates)` · applies to all documents · confidence high

When both named date fields have values, the second must not be earlier than the first by calendar-day difference; equal days are allowed. If either is empty no check is made.

**Refused when**

- The later field is at least one day before the earlier field: an invalid-dates error names both labels, prefixed with table and row number for child rows.

**Evidence** [document.py L2274–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2274-L2297) `Document.validate_from_to_dates`

---

<a id="f-model-240"></a>

### F-MODEL-240 · Users assigned to a document

`data-model` · trigger `called-by: controller code (get_assigned_users)` · applies to all documents · confidence high

The assigned users are the distinct `allocated_to` values of ToDo records referencing the document whose status is not Cancelled.

**Evidence** [document.py L2301–2311](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2301-L2311) `Document.get_assigned_users`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-model-241"></a>

### F-MODEL-241 · Tagging a document

`data-model` · trigger `called-by: controller code` · applies to all documents · confidence high

A tag can be added (optionally with a colour, attributed to the given application or else the application owning the type's module), removed, or listed; the list omits empty entries.

**Evidence** [document.py L2317–2319](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2317-L2319) `Document.add_tag`; [document.py L2323–2325](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2323-L2325) `Document.remove_tag`; [document.py L2331–2333](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2331-L2333) `Document.get_tags`

---

<a id="f-model-242"></a>

### F-MODEL-242 · Insert deferred through the cache

`automation` · trigger `called-by: view logging on read-only databases and log writers` · applies to all documents · confidence high

A deferred insert stamps the document (keeping any existing creation and owner), converts its non-virtual values and queues them for later insertion. No validations or events run, and the record can be lost if the cache restarts.

**Edge cases**

- Only the parent's own values are queued; child rows are not part of the queued record.

**Evidence** [document.py L2342–2350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2342-L2350) `Document.deferred_insert`

---

<a id="f-model-243"></a>

### F-MODEL-243 · Text and JSON representations

`data-model` · trigger `called-by: logging and response serialisation` · applies to all documents · confidence high

A document prints as its type and name (or `unsaved`); its debug form also shows the class, the status when not draft and the parent when set; its JSON form is its dictionary form with None values omitted.

**Evidence** [document.py L2352–2353](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2352-L2353) `Document.__str__`; [document.py L2355–2361](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2355-L2361) `Document.__repr__`; [document.py L2363–2364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2363-L2364) `Document.__json__`

---

<a id="f-model-244"></a>

### F-MODEL-244 · Cached per-object attributes

`data-model` · trigger `called-by: any document method` · applies to all documents · confidence high

Metadata of the type, the set of fields the user is permitted to see (for this type and parent type) and a weak self-reference are computed once per object.

**Evidence** [document.py L2367–2368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2367-L2368) `Document.meta`; [document.py L2371–2372](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2371-L2372) `Document.permitted_fieldnames`; [document.py L2375–2376](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2375-L2376) `Document._weakref`

---

<a id="f-model-245"></a>

### F-MODEL-245 · Serialising a document object

`data-model` · trigger `called-by: caching and job queues (pickling)` · applies to all documents · confidence high

When a document is pickled, a copy of its state is taken without the parent reference and cached properties such as metadata; the original object is unchanged.

**Evidence** [document.py L2385–2389](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2385-L2389) `Document.__getstate__`; [document.py L2394–2396](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2394-L2396) `Document.remove_unpicklable_values`; [document.py L3760–3765](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3760-L3765) `<module>`

---

<a id="f-model-246"></a>

### F-MODEL-246 · Bulk assignment of values ignores reserved keys

`data-model` · trigger `called-by: init_from_dict, REST update, db_set` · applies to all documents · confidence high

`update` writes all given values onto the object, dropping reserved keys (`doctype`, `flags`, internal state and cached properties). Table field values are then rebuilt into child document objects, an empty value giving an empty list, unless the flag `ignore_children` is set. REST update removes `flags` and then saves, and saves the parent too for a child row.

**Evidence** [document.py L2410–2428](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2410-L2428) `Document.update`; [document.py L3767–3776](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3767-L3776) `<module>`; [v1.py L51–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/api/v1.py#L51-L63) `update_doc`

---

<a id="f-model-247"></a>

### F-MODEL-247 · Reading values and filtering child rows

`data-model` · trigger `called-by: all code reading document values` · applies to all documents · confidence high

`get` with a dictionary filters all child rows; with a key and dictionary filters, filters that table; a non-dictionary second argument is treated as the default. A `limit` truncates a list. `getone` returns the first match and fails when there is none.

**Evidence** [document.py L2449–2464](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2449-L2464) `Document.get`; [document.py L2466–2467](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2466-L2467) `Document.getone`

---

<a id="f-model-248"></a>

### F-MODEL-248 · Assigning and deleting a single value

`data-model` · trigger `called-by: all code writing document values` · applies to all documents · confidence high

Setting a reserved key is silently ignored. Setting a table field (unless `as_value`) replaces the rows with ones built from the value, or an empty list for an empty value; any other key is stored as is. `delete_key` removes a key if present.

**Evidence** [document.py L2470–2482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2470-L2482) `Document.set`; [document.py L2484–2486](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2484-L2486) `Document.delete_key`

---
