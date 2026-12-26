---
title: "F-MODEL: rules 481 to 502"
description: "Rule catalogue for Framework document model: lifecycle, naming, mapping, rename and delete, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Framework document model: lifecycle, naming, mapping, rename and delete](/kb/framework/f-model/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-model-481"></a>

### F-MODEL-481 · Bounded static link lookup overflows

`validation` · trigger `called-by: get_linked_docs` · applies to all documents · confidence high

A caller may pass a `limit`. Before querying a further linking type, if the collected blockers already number at least `limit`, or when one query returns at least `limit` rows (before any filtering), the lookup raises `LinkedDocumentsOverflow` instead of returning a partial set. The single-type branch is not subject to this test. Without a limit, all rows are read.

**Refused when**

- Abandoned with an overflow error when the blockers already collected reach the limit before another type is queried.
- Abandoned with an overflow error when one query returns as many rows as the limit.

**Evidence** [delete_doc.py L371–385](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L371-L385) `get_linked_docs`; [delete_doc.py L359–364](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L359-L364) `get_linked_docs`

---

<a id="f-model-482"></a>

### F-MODEL-482 · Refusing on the first static blocker

`validation` · trigger `called-by: delete_doc, Document.check_no_back_links_exist` · applies to all documents · confidence high

The static link check gathers all blockers without a limit and, if there is any, raises the link-exists refusal naming the first one found. It is used before deletion (the default method) and, unless the document's `ignore_links` flag is set, before cancellation.

**Refused when**

- Refused with a link-exists error naming the first blocking document.

**Evidence** [delete_doc.py L414–421](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L414-L421) `check_if_doc_is_linked`; [document.py L1924–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1924-L1930) `Document.check_no_back_links_exist`

---

<a id="f-model-483"></a>

### F-MODEL-483 · Which dynamic link fields are searched

`data-model` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

Candidate dynamic links are Dynamic Link fields, standard and custom, ordered by the holding type's read-only and create-only flags so that user-facing types are reported first (standard fields before custom fields). A field on a single type is always checked; a field on another type is checked only if the target type occurs among the distinct values of its companion type column, a list cached for 12 hours (missing tables are skipped). The map is kept for the current request and rebuilt each time in tests.

**Porting notes**

- The cached list of target types can be stale when rows are written by raw queries, which could let a blocker go unnoticed.

**Evidence** [delete_doc.py L429–429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L429) `get_dynamic_linked_docs`; [dynamic_links.py L10–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L10-L25) `<module>`; [dynamic_links.py L28–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L28-L52) `get_dynamic_link_map`; [dynamic_links.py L55–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L55-L61) `get_dynamic_links`; [dynamic_links.py L68–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/dynamic_links.py#L68-L84) `fetch_distinct_link_doctypes`

**Tests cited** `TestDynamicLinks.test_custom_fields`

---

<a id="f-model-484"></a>

### F-MODEL-484 · Ignored types in the dynamic link check

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

A dynamic link field is skipped when the type holding it is listed in the `ignore_links_on_delete` hook (for both deletion and cancellation), or, on cancellation only, when that type is in the document's `ignore_linked_doctypes`. For rows found in a table, the same two tests are applied again to the parent type of a child row (or the holding type otherwise), and such rows are not counted.

**Evidence** [delete_doc.py L429–438](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L438) `get_dynamic_linked_docs`; [delete_doc.py L493–500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L493-L500) `get_dynamic_linked_docs`

---

<a id="f-model-485"></a>

### F-MODEL-485 · Dynamic links held in single settings records

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence medium

For a single type, its stored values are read; it blocks when the companion type field equals the document's type and the dynamic link field equals its name, and additionally, on deletion, the single record is not cancelled, or, on cancellation, it is submitted. The blocker is reported as the single type itself with no row position.

**Open questions**

- The status is read from the single record's stored `docstatus` value; behaviour when no such value is stored could not be established.

**Evidence** [delete_doc.py L440–461](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L440-L461) `get_dynamic_linked_docs`

---

<a id="f-model-486"></a>

### F-MODEL-486 · Querying dynamic-link rows

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

For other holding types, rows are selected whose companion type column equals the document's type and whose link column equals its name. On deletion only rows that are not cancelled are selected (drafts and submitted), and for `Submission Queue` additionally only rows with status `Queued`. On cancellation only submitted rows are selected. The status filters are applied before any `limit`; no ordering is set.

**Edge cases**

- Unlike static links, a cancelled document holding a dynamic link does not block deletion.

**Evidence** [delete_doc.py L462–483](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L462-L483) `get_dynamic_linked_docs`

---

<a id="f-model-487"></a>

### F-MODEL-487 · Dynamic blockers and their reporting

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

Each matching row that is not cancelled (deletion) or is submitted (cancellation) is reported as a blocker: a child-table row as its parent document and parent type with its row number, any other row as itself with no position. There is no exclusion of the document's own rows, so a self-reference through a dynamic link is reported.

**Evidence** [delete_doc.py L487–513](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L487-L513) `get_dynamic_linked_docs`

---

<a id="f-model-488"></a>

### F-MODEL-488 · Bounded dynamic link lookup overflows

`validation` · trigger `called-by: get_dynamic_linked_docs` · applies to all documents · confidence high

When a `limit` is given, the lookup raises `LinkedDocumentsOverflow` if, before examining the next field, the blockers already number at least `limit`, or if a table query returns at least `limit` rows. Single types are not subject to the row test.

**Refused when**

- Abandoned with an overflow error when the blockers already collected reach the limit before another field is examined.
- Abandoned with an overflow error when one table query returns as many rows as the limit.

**Evidence** [delete_doc.py L429–431](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L429-L431) `get_dynamic_linked_docs`; [delete_doc.py L481–486](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L481-L486) `get_dynamic_linked_docs`

---

<a id="f-model-489"></a>

### F-MODEL-489 · Refusing on the first dynamic blocker

`validation` · trigger `called-by: delete_doc, Document.check_no_back_links_exist` · applies to all documents · confidence high

The dynamic link check gathers all blockers without a limit and, if any exist, raises the link-exists refusal for the first one, including its row position. It runs after the static check before deletion and, unless the `ignore_links` flag is set, before cancellation.

**Refused when**

- Refused with a link-exists error naming the first dynamically linked document.

**Evidence** [delete_doc.py L516–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L516-L523) `check_if_doc_is_dynamically_linked`; [document.py L1924–1930](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1924-L1930) `Document.check_no_back_links_exist`; [delete_doc.py L192–194](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L192-L194) `delete_doc`

**Tests cited** `TestDynamicLinks.test_delete_normal`

---

<a id="f-model-490"></a>

### F-MODEL-490 · Content of the link refusal message

`validation` · trigger `called-by: check_if_doc_is_linked, check_if_doc_is_dynamically_linked` · applies to all documents · confidence high

The link refusal, worded for both deletion and cancellation, names the document's type and name and the blocking type and name, both names as links to their forms, followed by the row position when there is one. When the blocker's type and name are identical (a single settings record), the type is left out so it is not shown twice. The error class is the link-exists error.

**Refused when**

- Always raises the link-exists refusal.

**Evidence** [delete_doc.py L526–539](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L526-L539) `raise_link_exists_exception`

---

<a id="f-model-491"></a>

### F-MODEL-491 · Naming counter is rolled back for the latest document

`naming` · trigger `called-by: delete_doc` · applies to all documents · confidence high

When an ordinary document is deleted (including for reload), its type's naming rule decides whether a counter is reverted. A rule starting with `naming_series:` reverts the series stored on the document in `naming_series`, if it has one. Any other non-empty rule reverts using the rule itself as the series pattern, except when the part before the first colon is `Prompt`, `field`, `hash` or `autoincrement`. Types with no naming rule revert nothing.

**Edge cases**

- A `naming_series:` rule on a document without a series value falls through to the second branch, which calls the revert with the rule text itself as the pattern.

**Evidence** [delete_doc.py L264–270](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L264-L270) `update_naming_series`; [delete_doc.py L204–205](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L204-L205) `delete_doc`

---

<a id="f-model-492"></a>

### F-MODEL-492 · The counter is decreased only if it matches the deleted number

`naming` · trigger `called-by: update_naming_series` · applies to all documents · confidence high

The series pattern is split into the counter key (prefix) and the number. A pattern containing a `#` placeholder after a dot is split at the last dot; if the last part holds no placeholder and none exists anywhere, nothing happens. Date or field parts in the prefix are resolved only to learn their length, and the actual prefix and number are cut from the document's own name, so deletion on a later date still works. The counter row is locked, and it is reduced by 1 only when its current value equals the deleted document's number; otherwise it is left unchanged.

**Evidence** [naming.py L463–490](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L463-L490) `revert_series_if_last`

**Tests cited** `TestNaming.test_revert_series_date_based_cross_date`

---

<a id="f-model-493"></a>

### F-MODEL-493 · Removing the document row

`data-model` · trigger `called-by: delete_doc` · applies to all documents · confidence high

The document's main record is deleted with a direct database delete. For a single type (the name equals the type name, and the type is not `DocType`), all its rows in `Singles` are deleted instead.

**Evidence** [delete_doc.py L273–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L273-L277) `delete_from_table`

---

<a id="f-model-494"></a>

### F-MODEL-494 · Removing child table rows

`data-model` · trigger `called-by: delete_doc` · applies to all documents · confidence high

After the main record, child rows are deleted from every child table of the type where the parent type and parent name match the document. For a loaded document the child tables are its non-computed table fields, leaving out virtual child types; when a `DocType` is deleted they are read from the stored field definitions of kind Table or Table MultiSelect of the deleted type. Each child type is handled once, and types in `ignore_doctypes` are left untouched.

**Edge cases**

- Custom fields are not read by the stored-definition lookup used for a `DocType`, which reads `DocField` only.

**Evidence** [delete_doc.py L278–293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L278-L293) `delete_from_table`; [meta.py L244–245](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L244-L245) `Meta.get_table_fields`; [__init__.py L103–103](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L103-L103) `<module>`

---

<a id="f-model-495"></a>

### F-MODEL-495 · After-delete hook and attachments

`automation` · trigger `after_delete` · applies to all documents · confidence high

After an ordinary document's rows are removed, the `after_delete` method and hooks run (also on reload, and even with `ignore_on_trash`). Then every `File` attached to the document is deleted through the normal delete routine with permissions ignored, passing on the caller's `delete_permanently` choice. A database error with code 1054 (unknown column) while doing so is ignored; any other error stops the deletion.

**Edge cases**

- On reload, attachments are removed too, and the caller's `delete_permanently` value (not yet forced on at this point) decides whether the file records go to the recycle bin.

**Evidence** [delete_doc.py L204–209](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L204-L209) `delete_doc`; [file_manager.py L256–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/file_manager.py#L256-L276) `remove_all`; [delete_doc.py L185–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L185-L185) `delete_doc`

---

<a id="f-model-496"></a>

### F-MODEL-496 · Dynamic-link cleanup is queued

`automation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Outside a reload, a background job to clean up records that refer to the deleted document is queued to start only after the transaction commits. It runs immediately instead during tests, installation, migration or the setup wizard. It is queued even when `force` or `ignore_on_trash` is used.

**Porting notes**

- If the job fails after the deletion has committed, dangling references remain.

**Evidence** [delete_doc.py L211–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L211-L225) `delete_doc`; [delete_doc.py L185–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L185-L185) `delete_doc`

---

<a id="f-model-497"></a>

### F-MODEL-497 · Records deleted along with a document

`data-model` · trigger `called-by: delete_dynamic_links` · applies to all documents · confidence high

The cleanup job deletes, without running any hooks, every record that refers to the deleted type and name in: `Submission Queue`, `ToDo`, `Email Unsubscribe`, `DocShare`, `Version`, `Comment`, `View Log`, `Document Follow` and `Notification Log`. Each uses that table's own reference type and name columns.

**Evidence** [delete_doc.py L542–551](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L542-L551) `delete_dynamic_links`; [delete_doc.py L561–570](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L561-L570) `delete_references`

**Tests cited** `TestDynamicLinks.test_delete_with_comment`

---

<a id="f-model-498"></a>

### F-MODEL-498 · Communications and activity logs are kept but unlinked

`data-model` · trigger `called-by: delete_dynamic_links` · applies to all documents · confidence high

The cleanup job deletes the `Communication Link` rows pointing at the deleted document, then keeps `Communication` records but empties their reference type and name, and does the same for `Activity Log` records, both for the reference columns and separately for the timeline columns. The empties are direct updates that run no hooks and do not change modification stamps.

**Evidence** [delete_doc.py L553–558](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L553-L558) `delete_dynamic_links`; [delete_doc.py L573–588](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L573-L588) `clear_references`; [delete_doc.py L591–592](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L591-L592) `clear_timeline_references`

---

<a id="f-model-499"></a>

### F-MODEL-499 · Passwords, cache, search entry and tags are removed

`data-model` · trigger `called-by: delete_doc` · applies to all documents · confidence high

For every non-virtual deletion, including type definitions and reloads, the document's stored secrets are deleted (a missing-column database error is ignored), its cache is cleared, its global search entry is deleted and its tag links are deleted (skipped if the tag link table does not exist).

**Evidence** [delete_doc.py L227–235](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L227-L235) `delete_doc`; [password.py L180–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L180-L185) `delete_all_passwords_for`; [global_search.py L500–506](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/global_search.py#L500-L506) `delete_for_document`; [tag.py L285–293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/tag/tag.py#L285-L293) `delete_tags_for_document`

**Tests cited** `TestPassword.test_password_on_delete`

---

<a id="f-model-500"></a>

### F-MODEL-500 · Recycle bin copy of a deleted document

`data-model` · trigger `called-by: delete_doc, Workspace` · applies to all documents · confidence high

Unless the deletion is permanent, a `Deleted Document` record is written holding the deleted type, name, a JSON copy of the document and the session user as owner. It is inserted directly, without validation or hooks. Nothing is written when the deleted record is itself a `Deleted Document` or while the framework application is being installed. A reload is always treated as permanent.

**Porting notes**

- The copy is taken from the in-memory document after its rows were removed, so it includes child rows as loaded and any changes made by hooks. The workspace controller also calls this routine to keep a copy of a workspace.

**Evidence** [delete_doc.py L237–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L237-L241) `delete_doc`; [delete_doc.py L252–261](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L252-L261) `add_to_deleted_document`; [workspace.py L449–457](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/doctype/workspace/workspace.py#L449-L457) `Workspace`

---

<a id="f-model-501"></a>

### F-MODEL-501 · Realtime notice and feed entry after deletion

`automation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

Outside reloads and patches, the deletion is announced after commit: a document-update event and, for types that are not read-only, single or child tables, a list-update event; then a feed entry is recorded. Nothing is announced while importing, migrating or installing. An `ImportError` from either step is ignored.

**Evidence** [delete_doc.py L243–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L243-L249) `delete_doc`; [document.py L1837–1857](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1837-L1857) `Document.notify_update`

---

<a id="f-model-502"></a>

### F-MODEL-502 · Deletion feed comment

`automation` · trigger `called-by: delete_doc` · applies to all documents · confidence high

A `Comment` of kind `Deleted` is inserted, ignoring permissions, with the deleted document's type, a subject of type and name, and the full name of the document's owner (not of the person deleting); no reference name is set. None is written during installation, uninstallation or import, or for types that declare `no_feed_on_delete`.

**Porting notes**

- The framework types that declare the switch are File, DocShare, Deleted Document, Data Import Log, Comment and Communication.

**Evidence** [delete_doc.py L595–614](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L595-L614) `insert_feed`

---
