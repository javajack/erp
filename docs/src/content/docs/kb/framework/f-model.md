---
title: "Framework document model: lifecycle, naming, mapping, rename and delete"
description: "What the frappe/frappe code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 1
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/frappe` at commit `1e59ebb81219` (11,398 lines of logic in 21 files). **502 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Package F-MODEL. Source: the frappe application. All rule ids below refer to `research/kb/rules/F-MODEL.jsonl`.

## Purpose and scope

This package is the generic engine under every business document. It decides what a record is made of, how it is created, checked, saved, submitted, cancelled and deleted, how it gets its name, who may see or change which part of it, how one document is turned into another, how it is renamed, and how lists of records are queried. It defines no document types of its own (the package checklist of document types is empty), and it has no browser-side files and no reports. Business packages add behaviour by attaching controller methods and event handlers to this engine ([F-MODEL-193](/kb/rules/f-model-2/#f-model-193) to [F-MODEL-197](/kb/rules/f-model-2/#f-model-197)).

## Entities

The package defines no document types. These are the framework concepts it works with.

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Document | One record of a document type | `name`, `owner`, `creation`, `modified`, `modified_by`, `docstatus`, `idx` ([F-MODEL-007](/kb/rules/f-model-1/#f-model-007), [F-MODEL-009](/kb/rules/f-model-1/#f-model-009)) | Owns child rows | Draft, submitted, cancelled; new marker `__islocal` ([F-MODEL-023](/kb/rules/f-model-1/#f-model-023), [F-MODEL-255](/kb/rules/f-model-3/#f-model-255)) |
| Child row | A line of a table field | `parent`, `parenttype`, `parentfield`, `idx` | Belongs to one parent ([F-MODEL-121](/kb/rules/f-model-2/#f-model-121), [F-MODEL-248](/kb/rules/f-model-3/#f-model-248)) | Takes the parent status ([F-MODEL-160](/kb/rules/f-model-2/#f-model-160)) |
| Single | A type with one record | Field values stored as one row per field | No table of its own | Missing values fall back to defaults ([F-MODEL-118](/kb/rules/f-model-1/#f-model-118), [F-MODEL-157](/kb/rules/f-model-2/#f-model-157)) |
| Virtual type | A type not stored by the framework | Supplied by its controller | Listing and deletion are delegated | [F-MODEL-057](/kb/rules/f-model-1/#f-model-057), [F-MODEL-394](/kb/rules/f-model-4/#f-model-394), [F-MODEL-398](/kb/rules/f-model-4/#f-model-398), [F-MODEL-464](/kb/rules/f-model-4/#f-model-464) |
| Metadata | The processed definition of a type | Fields, permissions, links, actions, states | Built from the stored type plus customisations ([F-MODEL-333](/kb/rules/f-model-3/#f-model-333) to [F-MODEL-372](/kb/rules/f-model-4/#f-model-372)) | Cached per type |

Core, log-like and bootstrap types get special treatment ([F-MODEL-011](/kb/rules/f-model-1/#f-model-011) to [F-MODEL-014](/kb/rules/f-model-1/#f-model-014)). Field types decide which columns exist and how values are coerced ([F-MODEL-001](/kb/rules/f-model-1/#f-model-001) to [F-MODEL-006](/kb/rules/f-model-1/#f-model-006), [F-MODEL-341](/kb/rules/f-model-3/#f-model-341), [F-MODEL-342](/kb/rules/f-model-3/#f-model-342), [F-MODEL-359](/kb/rules/f-model-3/#f-model-359)). A set of attribute names is reserved ([F-MODEL-019](/kb/rules/f-model-1/#f-model-019)).

## Lifecycle and states

The status `docstatus` is 0 draft, 1 submitted or 2 cancelled ([F-MODEL-023](/kb/rules/f-model-1/#f-model-023), [F-MODEL-104](/kb/rules/f-model-1/#f-model-104), [F-MODEL-256](/kb/rules/f-model-3/#f-model-256)). The save derives an action from the stored and requested status ([F-MODEL-180](/kb/rules/f-model-2/#f-model-180) to [F-MODEL-183](/kb/rules/f-model-2/#f-model-183)).

| From | To | Action | Permission needed |
|---|---|---|---|
| Draft | Draft | save | write |
| Draft | Submitted | submit | submit |
| Draft | Cancelled | refused (only `discard` does this, [F-MODEL-202](/kb/rules/f-model-2/#f-model-202)) | write |
| Submitted | Submitted | update after submit | submit |
| Submitted | Cancelled | cancel | cancel |
| Submitted | Draft | refused | |
| Cancelled | any | refused | |

Submit, update after submit and cancel are checked on both the new and the stored values ([F-MODEL-184](/kb/rules/f-model-2/#f-model-184)). Single types get no transition check ([F-MODEL-181](/kb/rules/f-model-2/#f-model-181)). A cancelled document is corrected by amending it: the new document names the cancelled one in `amended_from` ([F-MODEL-136](/kb/rules/f-model-2/#f-model-136), [F-MODEL-137](/kb/rules/f-model-2/#f-model-137), [F-MODEL-392](/kb/rules/f-model-4/#f-model-392)).

Locks: a document lock is a file named from a hash of type and name. It stops counting after 3 hours, a Force Unlock button is offered after 30 minutes, and the unlock endpoint itself checks only write permission ([F-MODEL-018](/kb/rules/f-model-1/#f-model-018), [F-MODEL-117](/kb/rules/f-model-1/#f-model-117), [F-MODEL-138](/kb/rules/f-model-2/#f-model-138) to [F-MODEL-143](/kb/rules/f-model-2/#f-model-143), [F-MODEL-303](/kb/rules/f-model-3/#f-model-303)).

## Main flows

### Creating and inserting
1. A new document starts from a cached per-type template, marked new, owned by the session user, in draft ([F-MODEL-041](/kb/rules/f-model-1/#f-model-041), [F-MODEL-042](/kb/rules/f-model-1/#f-model-042), [F-MODEL-309](/kb/rules/f-model-3/#f-model-309)).
2. User and static defaults are applied, honouring user permissions, then dynamic defaults ([F-MODEL-043](/kb/rules/f-model-1/#f-model-043) to [F-MODEL-051](/kb/rules/f-model-1/#f-model-051)).
3. `insert` does nothing while printing. It sets the override flags, runs the pre-write steps in a fixed order (permission for create, link checks, `before_insert`, naming, validation) and writes the row and children ([F-MODEL-129](/kb/rules/f-model-2/#f-model-129) to [F-MODEL-132](/kb/rules/f-model-2/#f-model-132), [F-MODEL-259](/kb/rules/f-model-3/#f-model-259) to [F-MODEL-262](/kb/rules/f-model-3/#f-model-262), [F-MODEL-301](/kb/rules/f-model-3/#f-model-301), [F-MODEL-302](/kb/rules/f-model-3/#f-model-302)).
4. `after_insert` runs, an amendment is checked and its attachments copied, temporary attachments are relinked, post-save events run, and the creator may follow the document ([F-MODEL-133](/kb/rules/f-model-2/#f-model-133) to [F-MODEL-135](/kb/rules/f-model-2/#f-model-135)).

### Saving an existing document
1. A new or unnamed document is routed to insert ([F-MODEL-146](/kb/rules/f-model-2/#f-model-146)).
2. The stored copy is loaded with a row lock and the save is refused if someone else modified it ([F-MODEL-180](/kb/rules/f-model-2/#f-model-180), [F-MODEL-206](/kb/rules/f-model-2/#f-model-206)).
3. Timestamps and child linkage are set, masked placeholders replaced, restricted fields reverted, write permission checked ([F-MODEL-147](/kb/rules/f-model-2/#f-model-147), [F-MODEL-158](/kb/rules/f-model-2/#f-model-158) to [F-MODEL-160](/kb/rules/f-model-2/#f-model-160), [F-MODEL-173](/kb/rules/f-model-2/#f-model-173) to [F-MODEL-175](/kb/rules/f-model-2/#f-model-175), [F-MODEL-178](/kb/rules/f-model-2/#f-model-178), [F-MODEL-185](/kb/rules/f-model-2/#f-model-185)).
4. Before-save events run for the action ([F-MODEL-205](/kb/rules/f-model-2/#f-model-205)).
5. Field validation runs, except on cancel ([F-MODEL-148](/kb/rules/f-model-2/#f-model-148), [F-MODEL-161](/kb/rules/f-model-2/#f-model-161), [F-MODEL-162](/kb/rules/f-model-2/#f-model-162)).
6. The parent is written and child tables are synchronised. Rows that disappeared are deleted by direct query with no delete events ([F-MODEL-148](/kb/rules/f-model-2/#f-model-148) to [F-MODEL-151](/kb/rules/f-model-2/#f-model-151), [F-MODEL-263](/kb/rules/f-model-3/#f-model-263)).
7. Post-save events run ([F-MODEL-207](/kb/rules/f-model-2/#f-model-207)), then caches are cleared, clients notified, the search index and version history updated ([F-MODEL-208](/kb/rules/f-model-2/#f-model-208) to [F-MODEL-211](/kb/rules/f-model-2/#f-model-211), [F-MODEL-216](/kb/rules/f-model-2/#f-model-216), [F-MODEL-217](/kb/rules/f-model-2/#f-model-217)).

| Action | Before write | After write |
|---|---|---|
| save | `before_validate`, `validate`, `before_save` | `on_update` |
| submit | `before_validate`, `validate`, `before_submit` | `on_update`, `on_submit` |
| cancel | `before_cancel` | `on_cancel`, then the linked-document check ([F-MODEL-215](/kb/rules/f-model-2/#f-model-215)) |
| update after submit | `before_update_after_submit` | `on_update_after_submit` |

Each event runs the controller method, then handlers for the type, then handlers for all types, then notifications, webhooks, server scripts and automations ([F-MODEL-193](/kb/rules/f-model-2/#f-model-193) to [F-MODEL-199](/kb/rules/f-model-2/#f-model-199)). Application handlers cannot commit or roll back. Controllers can be replaced or extended through hooks ([F-MODEL-105](/kb/rules/f-model-1/#f-model-105) to [F-MODEL-111](/kb/rules/f-model-1/#f-model-111)).

### Submitting, cancelling, discarding
Submit and cancel only set the status and save ([F-MODEL-200](/kb/rules/f-model-2/#f-model-200)). The desk actions map onto this and may queue the work ([F-MODEL-201](/kb/rules/f-model-2/#f-model-201)). Queued actions lock the document, start after commit, release the lock before running, and add a failure comment if the action raises ([F-MODEL-144](/kb/rules/f-model-2/#f-model-144), [F-MODEL-145](/kb/rules/f-model-2/#f-model-145), [F-MODEL-299](/kb/rules/f-model-3/#f-model-299)). Discard cancels a draft by direct write without validation or link checks ([F-MODEL-202](/kb/rules/f-model-2/#f-model-202)).

### Loading and writing outside the lifecycle
Loading reads the parent, then child rows ordered by `idx`, optionally with row locks; lazy loading defers child tables ([F-MODEL-112](/kb/rules/f-model-1/#f-model-112) to [F-MODEL-122](/kb/rules/f-model-2/#f-model-122), [F-MODEL-304](/kb/rules/f-model-3/#f-model-304) to [F-MODEL-306](/kb/rules/f-model-3/#f-model-306), [F-MODEL-310](/kb/rules/f-model-3/#f-model-310) to [F-MODEL-315](/kb/rules/f-model-3/#f-model-315)). Several routes write without validation: `db_set` ([F-MODEL-212](/kb/rules/f-model-2/#f-model-212), [F-MODEL-213](/kb/rules/f-model-2/#f-model-213)), raw update of parent and rows ([F-MODEL-266](/kb/rules/f-model-3/#f-model-266)), touching the timestamp ([F-MODEL-267](/kb/rules/f-model-3/#f-model-267)), bulk insert ([F-MODEL-300](/kb/rules/f-model-3/#f-model-300)) and deferred insert through the cache ([F-MODEL-235](/kb/rules/f-model-2/#f-model-235)).

### Naming a document
1. A name already assigned is kept unless forced; a prompt name from the client or an explicit name is validated and used ([F-MODEL-154](/kb/rules/f-model-2/#f-model-154), [F-MODEL-259](/kb/rules/f-model-3/#f-model-259)).
2. Otherwise `before_naming` runs and any preset name is cleared except for prompt, UUID and import. Autoincrement and UUID types are named immediately ([F-MODEL-378](/kb/rules/f-model-4/#f-model-378)).
3. Then in order: amendment name, Single type name, configurable naming rules by priority, controller `autoname`, the type's naming option, random hash ([F-MODEL-379](/kb/rules/f-model-4/#f-model-379), [F-MODEL-383](/kb/rules/f-model-4/#f-model-383)).
4. The result must be non-empty and is trimmed; a hash collision is retried up to the limit of 5 ([F-MODEL-390](/kb/rules/f-model-4/#f-model-390), [F-MODEL-261](/kb/rules/f-model-3/#f-model-261), [F-MODEL-262](/kb/rules/f-model-3/#f-model-262)).

Naming options are field, naming series, prompt, format and series pattern ([F-MODEL-380](/kb/rules/f-model-4/#f-model-380) to [F-MODEL-382](/kb/rules/f-model-4/#f-model-382), [F-MODEL-384](/kb/rules/f-model-4/#f-model-384), [F-MODEL-385](/kb/rules/f-model-4/#f-model-385)). A field-based name keeps the source field equal to the name ([F-MODEL-284](/kb/rules/f-model-3/#f-model-284)).

### Deleting a document
1. Names are processed one by one; a missing name ends the whole call unless `ignore_missing` is off ([F-MODEL-462](/kb/rules/f-model-4/#f-model-462), [F-MODEL-463](/kb/rules/f-model-4/#f-model-463), [F-MODEL-465](/kb/rules/f-model-4/#f-model-465)).
2. Virtual types delegate to their own `delete` method and skip everything else ([F-MODEL-464](/kb/rules/f-model-4/#f-model-464)).
3. The row is locked without waiting, permission is checked, and submitted documents are refused even with `force` ([F-MODEL-471](/kb/rules/f-model-4/#f-model-471) to [F-MODEL-474](/kb/rules/f-model-4/#f-model-474)).
4. `on_trash` and `on_change` run before the link checks ([F-MODEL-475](/kb/rules/f-model-4/#f-model-475)).
5. Unless forced or reloading, static then dynamic links block deletion ([F-MODEL-476](/kb/rules/f-model-4/#f-model-476) to [F-MODEL-490](/kb/rules/f-model-5/#f-model-490)).
6. The naming counter is given back if this was the latest number ([F-MODEL-491](/kb/rules/f-model-5/#f-model-491), [F-MODEL-492](/kb/rules/f-model-5/#f-model-492)).
7. The row and child rows are removed directly, `after_delete` runs, attachments are deleted ([F-MODEL-493](/kb/rules/f-model-5/#f-model-493) to [F-MODEL-495](/kb/rules/f-model-5/#f-model-495)).
8. Related records are cleaned up after commit: some types are deleted, communications and activity logs are only unlinked ([F-MODEL-496](/kb/rules/f-model-5/#f-model-496) to [F-MODEL-498](/kb/rules/f-model-5/#f-model-498)).
9. Passwords, cache, search entry and tags are removed, a recycle bin copy is kept unless permanent, and the deletion is announced ([F-MODEL-499](/kb/rules/f-model-5/#f-model-499) to [F-MODEL-502](/kb/rules/f-model-5/#f-model-502)).

Deleting a type definition is different: standard types are protected, custom table fields pointing at it are removed, and no trash hooks or link checks run ([F-MODEL-466](/kb/rules/f-model-4/#f-model-466) to [F-MODEL-470](/kb/rules/f-model-4/#f-model-470)). Fields can also be removed from a type, optionally dropping stored data irreversibly ([F-MODEL-036](/kb/rules/f-model-1/#f-model-036), [F-MODEL-037](/kb/rules/f-model-1/#f-model-037)).

### Renaming and merging
1. Entry is from the document ([F-MODEL-203](/kb/rules/f-model-2/#f-model-203)), the form's title and name endpoint ([F-MODEL-399](/kb/rules/f-model-4/#f-model-399) to [F-MODEL-401](/kb/rules/f-model-4/#f-model-401)) or bulk rename ([F-MODEL-422](/kb/rules/f-model-4/#f-model-422), [F-MODEL-423](/kb/rules/f-model-4/#f-model-423)).
2. `before_rename` may change the target; permissions and rules are checked with the target row locked ([F-MODEL-402](/kb/rules/f-model-4/#f-model-402), [F-MODEL-409](/kb/rules/f-model-4/#f-model-409), [F-MODEL-410](/kb/rules/f-model-4/#f-model-410)).
3. Without merge the row, autoname field and child rows are renamed; with merge assignments are combined ([F-MODEL-403](/kb/rules/f-model-4/#f-model-403), [F-MODEL-405](/kb/rules/f-model-4/#f-model-405), [F-MODEL-408](/kb/rules/f-model-4/#f-model-408)).
4. Link fields, dynamic links, saved settings, permissions, attachments and versions are repointed ([F-MODEL-406](/kb/rules/f-model-4/#f-model-406), [F-MODEL-407](/kb/rules/f-model-4/#f-model-407), [F-MODEL-412](/kb/rules/f-model-4/#f-model-412), [F-MODEL-415](/kb/rules/f-model-4/#f-model-415), [F-MODEL-416](/kb/rules/f-model-4/#f-model-416), [F-MODEL-421](/kb/rules/f-model-4/#f-model-421)).
5. Renaming a type also updates field options, select options and row `parenttype` ([F-MODEL-411](/kb/rules/f-model-4/#f-model-411), [F-MODEL-417](/kb/rules/f-model-4/#f-model-417) to [F-MODEL-420](/kb/rules/f-model-4/#f-model-420)).
6. `after_rename` runs, passwords move, a comment is recorded and a merged source is deleted ([F-MODEL-404](/kb/rules/f-model-4/#f-model-404)).

Related utilities: moving data when a field is renamed ([F-MODEL-439](/kb/rules/f-model-4/#f-model-439) to [F-MODEL-441](/kb/rules/f-model-4/#f-model-441)), replacing values in saved filters ([F-MODEL-032](/kb/rules/f-model-1/#f-model-032), [F-MODEL-445](/kb/rules/f-model-4/#f-model-445)), propagating a changed master value ([F-MODEL-437](/kb/rules/f-model-4/#f-model-437), [F-MODEL-438](/kb/rules/f-model-4/#f-model-438)), a single default record ([F-MODEL-424](/kb/rules/f-model-4/#f-model-424)) and setting a property on matching fields ([F-MODEL-425](/kb/rules/f-model-4/#f-model-425)).

### Mapping one document into another
1. The mapper method must be whitelisted; several sources can be folded into one target ([F-MODEL-320](/kb/rules/f-model-3/#f-model-320), [F-MODEL-321](/kb/rules/f-model-3/#f-model-321)).
2. A target is chosen or created, and permissions are checked ([F-MODEL-322](/kb/rules/f-model-3/#f-model-322), [F-MODEL-323](/kb/rules/f-model-3/#f-model-323)).
3. Order: `before_mapping`, parent fields, child rows, caller postprocess, `after_mapping`. Nothing is saved ([F-MODEL-324](/kb/rules/f-model-3/#f-model-324)).
4. Tables and rows are selected ([F-MODEL-325](/kb/rules/f-model-3/#f-model-325), [F-MODEL-326](/kb/rules/f-model-3/#f-model-326), [F-MODEL-332](/kb/rules/f-model-3/#f-model-332)); `validation` entries can refuse ([F-MODEL-327](/kb/rules/f-model-3/#f-model-327)).
5. Same-named fields are copied except excluded ones, then explicit field maps and fetched values ([F-MODEL-328](/kb/rules/f-model-3/#f-model-328) to [F-MODEL-331](/kb/rules/f-model-3/#f-model-331)). Zero counts as a value.

Copying a document clears identity fields; `no_copy` fields are cleared only on request ([F-MODEL-307](/kb/rules/f-model-3/#f-model-307), [F-MODEL-308](/kb/rules/f-model-3/#f-model-308)).

### Workflow
The active workflow of a type is cached ([F-MODEL-446](/kb/rules/f-model-4/#f-model-446)). Available transitions depend on the current state, the user's role, the condition and self approval ([F-MODEL-447](/kb/rules/f-model-4/#f-model-447), [F-MODEL-448](/kb/rules/f-model-4/#f-model-448), [F-MODEL-455](/kb/rules/f-model-4/#f-model-455)). Applying one reloads the document, sets the state and optional update field, runs tasks and maps the state's status to save, submit or cancel ([F-MODEL-449](/kb/rules/f-model-4/#f-model-449) to [F-MODEL-452](/kb/rules/f-model-4/#f-model-452)). Saves validate the state change ([F-MODEL-165](/kb/rules/f-model-2/#f-model-165), [F-MODEL-454](/kb/rules/f-model-4/#f-model-454)) and align the state with submit and cancel ([F-MODEL-166](/kb/rules/f-model-2/#f-model-166), [F-MODEL-461](/kb/rules/f-model-4/#f-model-461)). Direct cancel is blocked when a transition leads to a cancelling state ([F-MODEL-453](/kb/rules/f-model-4/#f-model-453)). Bulk approval: below 20 documents immediately, up to 500 queued, more refused ([F-MODEL-457](/kb/rules/f-model-4/#f-model-457) to [F-MODEL-460](/kb/rules/f-model-4/#f-model-460)). Tasks and error kinds: [F-MODEL-033](/kb/rules/f-model-1/#f-model-033), [F-MODEL-034](/kb/rules/f-model-1/#f-model-034), [F-MODEL-456](/kb/rules/f-model-4/#f-model-456).

### Listing records
The legacy builder `DatabaseQuery` is deprecated ([F-MODEL-053](/kb/rules/f-model-1/#f-model-053)); the newer entry delegates to a query builder ([F-MODEL-393](/kb/rules/f-model-4/#f-model-393) to [F-MODEL-398](/kb/rules/f-model-4/#f-model-398)).

1. Select or read permission is required and arguments are normalised ([F-MODEL-055](/kb/rules/f-model-1/#f-model-055), [F-MODEL-056](/kb/rules/f-model-1/#f-model-056), [F-MODEL-069](/kb/rules/f-model-1/#f-model-069)). Virtual types go to their controller ([F-MODEL-057](/kb/rules/f-model-1/#f-model-057)).
2. Fields are parsed, screened and permission filtered; link and child tables are joined ([F-MODEL-025](/kb/rules/f-model-1/#f-model-025), [F-MODEL-052](/kb/rules/f-model-1/#f-model-052), [F-MODEL-064](/kb/rules/f-model-1/#f-model-064) to [F-MODEL-068](/kb/rules/f-model-1/#f-model-068), [F-MODEL-070](/kb/rules/f-model-1/#f-model-070) to [F-MODEL-075](/kb/rules/f-model-1/#f-model-075)).
3. Filters are translated ([F-MODEL-076](/kb/rules/f-model-1/#f-model-076) to [F-MODEL-084](/kb/rules/f-model-1/#f-model-084), [F-MODEL-098](/kb/rules/f-model-1/#f-model-098) to [F-MODEL-100](/kb/rules/f-model-1/#f-model-100)).
4. Row restrictions are added: sharing, owner only, user permissions, app hooks and server scripts ([F-MODEL-085](/kb/rules/f-model-1/#f-model-085) to [F-MODEL-089](/kb/rules/f-model-1/#f-model-089), [F-MODEL-097](/kb/rules/f-model-1/#f-model-097), [F-MODEL-101](/kb/rules/f-model-1/#f-model-101)).
5. Order, grouping and paging are validated and applied ([F-MODEL-026](/kb/rules/f-model-1/#f-model-026), [F-MODEL-027](/kb/rules/f-model-1/#f-model-027), [F-MODEL-062](/kb/rules/f-model-1/#f-model-062), [F-MODEL-063](/kb/rules/f-model-1/#f-model-063), [F-MODEL-090](/kb/rules/f-model-1/#f-model-090) to [F-MODEL-092](/kb/rules/f-model-1/#f-model-092), [F-MODEL-096](/kb/rules/f-model-1/#f-model-096)).
6. Results are post-processed: comment counts, masking, saved view settings ([F-MODEL-058](/kb/rules/f-model-1/#f-model-058) to [F-MODEL-061](/kb/rules/f-model-1/#f-model-061), [F-MODEL-093](/kb/rules/f-model-1/#f-model-093), [F-MODEL-094](/kb/rules/f-model-1/#f-model-094)).

Database-specific handling of names on PostgreSQL: [F-MODEL-028](/kb/rules/f-model-1/#f-model-028), [F-MODEL-095](/kb/rules/f-model-1/#f-model-095). Text helpers: [F-MODEL-029](/kb/rules/f-model-1/#f-model-029), [F-MODEL-102](/kb/rules/f-model-1/#f-model-102).

## Calculations

| What | Rule in short | Ids |
|---|---|---|
| Field precision | Own `precision`; Currency falls back to currency precision or number format; Float and Percent to `float_precision` or 3 | [F-MODEL-290](/kb/rules/f-model-3/#f-model-290), [F-MODEL-369](/kb/rules/f-model-4/#f-model-369) |
| Rounding | Listed numeric fields rounded with the system rounding method; empty becomes 0 | [F-MODEL-222](/kb/rules/f-model-2/#f-model-222) |
| Currency of a money field | From a linked record, the row or the parent; cached per request | [F-MODEL-368](/kb/rules/f-model-4/#f-model-368), [F-MODEL-414](/kb/rules/f-model-4/#f-model-414) |
| Rating | Clamped to the range 0 to 1 | [F-MODEL-164](/kb/rules/f-model-2/#f-model-164) |
| Virtual fields and tables | Controller property or sandboxed expression | [F-MODEL-110](/kb/rules/f-model-1/#f-model-110), [F-MODEL-247](/kb/rules/f-model-3/#f-model-247), [F-MODEL-250](/kb/rules/f-model-3/#f-model-250) |
| Changed-value tests | Dates compared by meaning; table rows compared position by position | [F-MODEL-153](/kb/rules/f-model-2/#f-model-153), [F-MODEL-169](/kb/rules/f-model-2/#f-model-169) |
| Integer limits | Smallint, int and bigint maxima | [F-MODEL-017](/kb/rules/f-model-1/#f-model-017), [F-MODEL-281](/kb/rules/f-model-3/#f-model-281) |
| Large table | Over 100,000 rows and newest row within 30 days | [F-MODEL-016](/kb/rules/f-model-1/#f-model-016), [F-MODEL-353](/kb/rules/f-model-3/#f-model-353) |
| Series week number | ISO week adjusted at year boundaries | [F-MODEL-387](/kb/rules/f-model-4/#f-model-387) |
| Series counter | Locked increment, zero padded | [F-MODEL-376](/kb/rules/f-model-4/#f-model-376), [F-MODEL-377](/kb/rules/f-model-4/#f-model-377), [F-MODEL-386](/kb/rules/f-model-4/#f-model-386), [F-MODEL-388](/kb/rules/f-model-4/#f-model-388), [F-MODEL-389](/kb/rules/f-model-4/#f-model-389) |
| Unique suffix | Next number after the existing suffix | [F-MODEL-391](/kb/rules/f-model-4/#f-model-391) |
| Masking patterns | By field type | [F-MODEL-126](/kb/rules/f-model-2/#f-model-126), [F-MODEL-433](/kb/rules/f-model-4/#f-model-433) |

## Ledger postings

This package makes no ledger postings. Postings are made by business controllers from the events listed above.

| Ledger | Debit | Credit | Reversal |
|---|---|---|---|
| none | none | none | none |

## Validations by document

The package has no document types, so validations are grouped by operation. They apply to every type.

| Operation | Refusal or correction | Ids |
|---|---|---|
| Any save | Locked document; concurrent modification; illegal status change | [F-MODEL-138](/kb/rules/f-model-2/#f-model-138), [F-MODEL-180](/kb/rules/f-model-2/#f-model-180) to [F-MODEL-184](/kb/rules/f-model-2/#f-model-184) |
| Required data | Mandatory fields, and what counts as missing | [F-MODEL-188](/kb/rules/f-model-2/#f-model-188), [F-MODEL-189](/kb/rules/f-model-2/#f-model-189), [F-MODEL-269](/kb/rules/f-model-3/#f-model-269) |
| Links | Missing or cancelled targets; letter case corrected; values fetched | [F-MODEL-190](/kb/rules/f-model-2/#f-model-190), [F-MODEL-191](/kb/rules/f-model-2/#f-model-191), [F-MODEL-270](/kb/rules/f-model-3/#f-model-270) to [F-MODEL-275](/kb/rules/f-model-3/#f-model-275) |
| Choices and formats | Select options, phone, data formats | [F-MODEL-006](/kb/rules/f-model-1/#f-model-006), [F-MODEL-276](/kb/rules/f-model-3/#f-model-276) to [F-MODEL-278](/kb/rules/f-model-3/#f-model-278) |
| Numbers and lengths | Non-negative, column length, integer range | [F-MODEL-163](/kb/rules/f-model-2/#f-model-163), [F-MODEL-280](/kb/rules/f-model-3/#f-model-280) to [F-MODEL-282](/kb/rules/f-model-3/#f-model-282) |
| Content | Python code must compile; markup sanitised; images extracted; passwords stored apart | [F-MODEL-283](/kb/rules/f-model-3/#f-model-283), [F-MODEL-286](/kb/rules/f-model-3/#f-model-286) to [F-MODEL-289](/kb/rules/f-model-3/#f-model-289), [F-MODEL-296](/kb/rules/f-model-3/#f-model-296) |
| Immutability | Set-once fields; fields after submit | [F-MODEL-015](/kb/rules/f-model-1/#f-model-015), [F-MODEL-167](/kb/rules/f-model-2/#f-model-167), [F-MODEL-168](/kb/rules/f-model-2/#f-model-168), [F-MODEL-186](/kb/rules/f-model-2/#f-model-186), [F-MODEL-187](/kb/rules/f-model-2/#f-model-187), [F-MODEL-279](/kb/rules/f-model-3/#f-model-279), [F-MODEL-285](/kb/rules/f-model-3/#f-model-285), [F-MODEL-339](/kb/rules/f-model-3/#f-model-339) |
| Database uniqueness | Duplicate name and unique index errors; too-long data | [F-MODEL-261](/kb/rules/f-model-3/#f-model-261), [F-MODEL-264](/kb/rules/f-model-3/#f-model-264), [F-MODEL-265](/kb/rules/f-model-3/#f-model-265) |
| Controller helpers | Field comparison, non-empty table, date order | [F-MODEL-220](/kb/rules/f-model-2/#f-model-220), [F-MODEL-221](/kb/rules/f-model-2/#f-model-221), [F-MODEL-232](/kb/rules/f-model-2/#f-model-232) |
| Naming | Series syntax and characters, default digits | [F-MODEL-024](/kb/rules/f-model-1/#f-model-024), [F-MODEL-373](/kb/rules/f-model-4/#f-model-373) to [F-MODEL-375](/kb/rules/f-model-4/#f-model-375) |
| Value preparation | Type coercion, blanks to null, not-null defaults | [F-MODEL-249](/kb/rules/f-model-3/#f-model-249), [F-MODEL-251](/kb/rules/f-model-3/#f-model-251) to [F-MODEL-254](/kb/rules/f-model-3/#f-model-254), [F-MODEL-268](/kb/rules/f-model-3/#f-model-268) |

Flags that skip checks include `ignore_validate`, `ignore_mandatory`, `ignore_links`, `ignore_permissions` and `ignore_validate_update_after_submit` ([F-MODEL-129](/kb/rules/f-model-2/#f-model-129), [F-MODEL-186](/kb/rules/f-model-2/#f-model-186), [F-MODEL-188](/kb/rules/f-model-2/#f-model-188), [F-MODEL-190](/kb/rules/f-model-2/#f-model-190), [F-MODEL-205](/kb/rules/f-model-2/#f-model-205)).

## Permissions and data protection

- Object permission checks and failure messages: [F-MODEL-127](/kb/rules/f-model-2/#f-model-127), [F-MODEL-128](/kb/rules/f-model-2/#f-model-128).
- Field levels (`permlevel`): unreadable fields are removed, unwritable changes reverted on save; child rows of a new document are not reverted ([F-MODEL-038](/kb/rules/f-model-1/#f-model-038), [F-MODEL-039](/kb/rules/f-model-1/#f-model-039), [F-MODEL-170](/kb/rules/f-model-2/#f-model-170) to [F-MODEL-177](/kb/rules/f-model-2/#f-model-177), [F-MODEL-294](/kb/rules/f-model-3/#f-model-294), [F-MODEL-358](/kb/rules/f-model-3/#f-model-358), [F-MODEL-360](/kb/rules/f-model-3/#f-model-360) to [F-MODEL-363](/kb/rules/f-model-4/#f-model-363)).
- Masked fields: [F-MODEL-124](/kb/rules/f-model-2/#f-model-124) to [F-MODEL-126](/kb/rules/f-model-2/#f-model-126), [F-MODEL-338](/kb/rules/f-model-3/#f-model-338), [F-MODEL-433](/kb/rules/f-model-4/#f-model-433) to [F-MODEL-436](/kb/rules/f-model-4/#f-model-436).
- Remote method calls must be whitelisted: [F-MODEL-218](/kb/rules/f-model-2/#f-model-218), [F-MODEL-219](/kb/rules/f-model-2/#f-model-219).

## Configuration switches

| Setting | Effect | Ids |
|---|---|---|
| System Settings `apply_strict_user_permissions` | Empty links no longer pass user permission filters; mapping checks create permission after mapping | [F-MODEL-088](/kb/rules/f-model-1/#f-model-088), [F-MODEL-323](/kb/rules/f-model-3/#f-model-323) |
| System Settings `rounding_method` | How halves are rounded | [F-MODEL-222](/kb/rules/f-model-2/#f-model-222) |
| Field `precision`, currency precision, `float_precision`, `use_number_format_from_currency` | Numeric precision | [F-MODEL-290](/kb/rules/f-model-3/#f-model-290), [F-MODEL-369](/kb/rules/f-model-4/#f-model-369) |
| Document Naming Settings `default_amend_naming` and per type setting | How amendments are named | [F-MODEL-392](/kb/rules/f-model-4/#f-model-392) |
| User `follow_created_documents`, `document_follow_notify` | Creator auto-follows | [F-MODEL-134](/kb/rules/f-model-2/#f-model-134) |
| DocType `queue_in_background` | Submit and cancel are queued when the scheduler is active | [F-MODEL-201](/kb/rules/f-model-2/#f-model-201), [F-MODEL-452](/kb/rules/f-model-4/#f-model-452) |
| Site `developer_mode` | Allows deleting standard types (removing their code folder) and updates options on type rename | [F-MODEL-417](/kb/rules/f-model-4/#f-model-417), [F-MODEL-466](/kb/rules/f-model-4/#f-model-466), [F-MODEL-470](/kb/rules/f-model-4/#f-model-470) |
| Hook `permission_query_conditions` | Extra row restrictions | [F-MODEL-089](/kb/rules/f-model-1/#f-model-089) |
| Hook `filters_config` | Extra filter operators | [F-MODEL-076](/kb/rules/f-model-1/#f-model-076), [F-MODEL-099](/kb/rules/f-model-1/#f-model-099) |
| Hooks `override_doctype_class`, `extend_doctype_class` | Replace or extend controllers | [F-MODEL-107](/kb/rules/f-model-1/#f-model-107), [F-MODEL-108](/kb/rules/f-model-1/#f-model-108) |
| Hook `override_doctype_dashboards` | Changes dashboard data | [F-MODEL-364](/kb/rules/f-model-4/#f-model-364) |
| Hook `ignore_links_on_delete` | Types whose links never block deletion | [F-MODEL-478](/kb/rules/f-model-4/#f-model-478), [F-MODEL-484](/kb/rules/f-model-5/#f-model-484) |

## Scheduled and background work

| When | Work | Ids |
|---|---|---|
| Every 15 minutes | Apply buffered link popularity counts | [F-MODEL-432](/kb/rules/f-model-4/#f-model-432) (sampling and buffer: [F-MODEL-031](/kb/rules/f-model-1/#f-model-031), [F-MODEL-430](/kb/rules/f-model-4/#f-model-430), [F-MODEL-431](/kb/rules/f-model-4/#f-model-431)) |
| Hourly maintenance (and Kanban changes) | Persist cached user list settings | [F-MODEL-444](/kb/rules/f-model-4/#f-model-444) |
| On demand | Queued document actions | [F-MODEL-144](/kb/rules/f-model-2/#f-model-144), [F-MODEL-145](/kb/rules/f-model-2/#f-model-145), [F-MODEL-299](/kb/rules/f-model-3/#f-model-299) |
| After commit | Deleted-document cleanup; deferred cache clearing | [F-MODEL-311](/kb/rules/f-model-3/#f-model-311), [F-MODEL-496](/kb/rules/f-model-5/#f-model-496) to [F-MODEL-498](/kb/rules/f-model-5/#f-model-498) |
| After the response | Seen marks, view logs, error logs | [F-MODEL-225](/kb/rules/f-model-2/#f-model-225) to [F-MODEL-228](/kb/rules/f-model-2/#f-model-228) |

## Callable methods

| Method | Purpose | Ids |
|---|---|---|
| `Document.save`, `submit`, `cancel`, `discard`, `rename` | Lifecycle from client or server | [F-MODEL-146](/kb/rules/f-model-2/#f-model-146), [F-MODEL-200](/kb/rules/f-model-2/#f-model-200), [F-MODEL-202](/kb/rules/f-model-2/#f-model-202), [F-MODEL-203](/kb/rules/f-model-2/#f-model-203) |
| `frappe.desk.form.save.savedocs`, `cancel`, `discard` | Desk form actions | [F-MODEL-201](/kb/rules/f-model-2/#f-model-201), [F-MODEL-202](/kb/rules/f-model-2/#f-model-202) |
| `frappe.model.document.unlock_document` | Force unlock | [F-MODEL-143](/kb/rules/f-model-2/#f-model-143), [F-MODEL-303](/kb/rules/f-model-3/#f-model-303) |
| `run_doc_method` and REST document methods | Run a whitelisted controller method | [F-MODEL-218](/kb/rules/f-model-2/#f-model-218), [F-MODEL-219](/kb/rules/f-model-2/#f-model-219) |
| `Document.add_comment` | Add a comment | [F-MODEL-224](/kb/rules/f-model-2/#f-model-224) |
| `frappe.model.mapper.make_mapped_doc`, `map_docs` | Mapping | [F-MODEL-320](/kb/rules/f-model-3/#f-model-320), [F-MODEL-321](/kb/rules/f-model-3/#f-model-321) |
| `frappe.model.rename_doc.update_document_title` | Change title or name | [F-MODEL-399](/kb/rules/f-model-4/#f-model-399) to [F-MODEL-401](/kb/rules/f-model-4/#f-model-401) |
| `frappe.model.utils.user_settings.get`, `save` | Saved list settings | [F-MODEL-442](/kb/rules/f-model-4/#f-model-442), [F-MODEL-443](/kb/rules/f-model-4/#f-model-443) |
| `frappe.model.workflow.get_transitions`, `apply_workflow`, `can_cancel_document` | Workflow actions | [F-MODEL-447](/kb/rules/f-model-4/#f-model-447), [F-MODEL-449](/kb/rules/f-model-4/#f-model-449), [F-MODEL-453](/kb/rules/f-model-4/#f-model-453) |
| `frappe.model.workflow.bulk_workflow_approval`, `get_common_transition_actions` | Bulk workflow | [F-MODEL-457](/kb/rules/f-model-4/#f-model-457), [F-MODEL-459](/kb/rules/f-model-4/#f-model-459) |

## Smaller document services

Display and title templates ([F-MODEL-155](/kb/rules/f-model-2/#f-model-155), [F-MODEL-156](/kb/rules/f-model-2/#f-model-156)), previous values ([F-MODEL-123](/kb/rules/f-model-2/#f-model-123), [F-MODEL-152](/kb/rules/f-model-2/#f-model-152), [F-MODEL-214](/kb/rules/f-model-2/#f-model-214), [F-MODEL-295](/kb/rules/f-model-3/#f-model-295)), child row handling and in-memory filtering ([F-MODEL-237](/kb/rules/f-model-2/#f-model-237) to [F-MODEL-246](/kb/rules/f-model-3/#f-model-246), [F-MODEL-258](/kb/rules/f-model-3/#f-model-258), [F-MODEL-297](/kb/rules/f-model-3/#f-model-297)), serialisation ([F-MODEL-020](/kb/rules/f-model-1/#f-model-020), [F-MODEL-109](/kb/rules/f-model-1/#f-model-109), [F-MODEL-236](/kb/rules/f-model-2/#f-model-236), [F-MODEL-257](/kb/rules/f-model-3/#f-model-257)), comments, share keys, likes, assignments, tags and on-load data ([F-MODEL-223](/kb/rules/f-model-2/#f-model-223), [F-MODEL-229](/kb/rules/f-model-2/#f-model-229) to [F-MODEL-234](/kb/rules/f-model-2/#f-model-234), [F-MODEL-298](/kb/rules/f-model-3/#f-model-298)), print and formatting ([F-MODEL-291](/kb/rules/f-model-3/#f-model-291) to [F-MODEL-293](/kb/rules/f-model-3/#f-model-293)), child inserts in bulk ([F-MODEL-021](/kb/rules/f-model-1/#f-model-021), [F-MODEL-022](/kb/rules/f-model-1/#f-model-022)), dynamic link discovery ([F-MODEL-030](/kb/rules/f-model-1/#f-model-030), [F-MODEL-316](/kb/rules/f-model-3/#f-model-316) to [F-MODEL-319](/kb/rules/f-model-3/#f-model-319)), standard field labels and definitions ([F-MODEL-009](/kb/rules/f-model-1/#f-model-009), [F-MODEL-010](/kb/rules/f-model-1/#f-model-010), [F-MODEL-370](/kb/rules/f-model-4/#f-model-370)), optional columns ([F-MODEL-008](/kb/rules/f-model-1/#f-model-008)), client script includes ([F-MODEL-035](/kb/rules/f-model-1/#f-model-035), [F-MODEL-426](/kb/rules/f-model-4/#f-model-426)), fetch on link choice ([F-MODEL-427](/kb/rules/f-model-4/#f-model-427)), type flags and dispatch ([F-MODEL-103](/kb/rules/f-model-1/#f-model-103), [F-MODEL-428](/kb/rules/f-model-4/#f-model-428), [F-MODEL-429](/kb/rules/f-model-4/#f-model-429)) and schema trimming ([F-MODEL-371](/kb/rules/f-model-4/#f-model-371)).

## Metadata

Definitions are built from the stored type, then custom fields, property overrides, field order, custom permissions, links and actions are layered on ([F-MODEL-333](/kb/rules/f-model-3/#f-model-333) to [F-MODEL-335](/kb/rules/f-model-3/#f-model-335), [F-MODEL-350](/kb/rules/f-model-3/#f-model-350) to [F-MODEL-358](/kb/rules/f-model-3/#f-model-358)). Custom permission rows replace the standard list entirely ([F-MODEL-358](/kb/rules/f-model-3/#f-model-358)). Field selectors and lookups are [F-MODEL-336](/kb/rules/f-model-3/#f-model-336), [F-MODEL-337](/kb/rules/f-model-3/#f-model-337), [F-MODEL-340](/kb/rules/f-model-3/#f-model-340) to [F-MODEL-349](/kb/rules/f-model-3/#f-model-349), [F-MODEL-367](/kb/rules/f-model-4/#f-model-367). Dashboard data is [F-MODEL-364](/kb/rules/f-model-4/#f-model-364), [F-MODEL-365](/kb/rules/f-model-4/#f-model-365) and [F-MODEL-413](/kb/rules/f-model-4/#f-model-413); templates and tree detection [F-MODEL-366](/kb/rules/f-model-4/#f-model-366).

## India-specific behaviour

None. No rule in this package is specific to India.

## Reports

This package defines no reports.

## Porting notes

- A request is one database transaction. Several refusals happen after writes and rely on rollback: the amendment source check ([F-MODEL-133](/kb/rules/f-model-2/#f-model-133)), the cancel link check ([F-MODEL-215](/kb/rules/f-model-2/#f-model-215)) and delete link checks after trash hooks ([F-MODEL-475](/kb/rules/f-model-4/#f-model-475)).
- Some effects are not undone by rollback: controller folder deletion ([F-MODEL-470](/kb/rules/f-model-4/#f-model-470)) and explicit commits around column drops ([F-MODEL-037](/kb/rules/f-model-1/#f-model-037)).
- Concurrency rests on row locks and the `modified` comparison ([F-MODEL-180](/kb/rules/f-model-2/#f-model-180), [F-MODEL-471](/kb/rules/f-model-4/#f-model-471)). Series counters are locked until commit, so naming serialises ([F-MODEL-388](/kb/rules/f-model-4/#f-model-388)).
- Document locks are files on one server and are race prone; use a shared atomic lock ([F-MODEL-141](/kb/rules/f-model-2/#f-model-141)). A queued action runs after its lock is released ([F-MODEL-145](/kb/rules/f-model-2/#f-model-145)).
- Link usage counts can be lost between reading and deleting the buffer ([F-MODEL-432](/kb/rules/f-model-4/#f-model-432)). Deferred inserts can be lost with the cache ([F-MODEL-235](/kb/rules/f-model-2/#f-model-235)). A failed cleanup job leaves dangling references ([F-MODEL-496](/kb/rules/f-model-5/#f-model-496)).
- The dynamic link type list is cached for 12 hours, so raw writes can hide a blocker ([F-MODEL-318](/kb/rules/f-model-3/#f-model-318), [F-MODEL-483](/kb/rules/f-model-5/#f-model-483)).
- Child rows removed on save, discards, `db_set` and bulk inserts bypass events and validation ([F-MODEL-149](/kb/rules/f-model-2/#f-model-149), [F-MODEL-202](/kb/rules/f-model-2/#f-model-202), [F-MODEL-212](/kb/rules/f-model-2/#f-model-212), [F-MODEL-300](/kb/rules/f-model-3/#f-model-300)).
- Series date parts use the current time, not the posting date, unless an application parser does otherwise ([F-MODEL-386](/kb/rules/f-model-4/#f-model-386)).
- Do not port the deprecated query builder as the list API ([F-MODEL-053](/kb/rules/f-model-1/#f-model-053)). Permission logic is duplicated in the newer builder and both must agree ([F-MODEL-038](/kb/rules/f-model-1/#f-model-038)).
- Other deprecations: the old base initialiser ([F-MODEL-114](/kb/rules/f-model-1/#f-model-114)).
- Batch and size figures: link values are read in batches of 1000 ([F-MODEL-191](/kb/rules/f-model-2/#f-model-191)).

## Open questions

- Whether the newer query builder behaves identically to the deprecated one in every respect ([F-MODEL-053](/kb/rules/f-model-1/#f-model-053), [F-MODEL-058](/kb/rules/f-model-1/#f-model-058)).
- List row alias detection appears to miss an upper case alias keyword ([F-MODEL-059](/kb/rules/f-model-1/#f-model-059)). The between test is a substring test, and between on other field types was not traced to SQL ([F-MODEL-081](/kb/rules/f-model-1/#f-model-081)).
- The file relinking helper `relink_files` was not examined ([F-MODEL-135](/kb/rules/f-model-2/#f-model-135)).
- No caller was found for the database set-once check ([F-MODEL-279](/kb/rules/f-model-3/#f-model-279)).
- A reload delete whose definition cannot be loaded might fail at cache clearing ([F-MODEL-467](/kb/rules/f-model-4/#f-model-467)).
- Type deletion does not call `after_delete` although the class defines it ([F-MODEL-469](/kb/rules/f-model-4/#f-model-469)).
- Behaviour of the dynamic link check on a single type with no stored status ([F-MODEL-485](/kb/rules/f-model-5/#f-model-485)).
- Applications can register their own naming series tokens which override the built-in ones; those parsers belong to other packages ([F-MODEL-386](/kb/rules/f-model-4/#f-model-386)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/f-model-1/) | F-MODEL-001 to F-MODEL-120 |
| [Part 2](/kb/rules/f-model-2/) | F-MODEL-121 to F-MODEL-240 |
| [Part 3](/kb/rules/f-model-3/) | F-MODEL-241 to F-MODEL-360 |
| [Part 4](/kb/rules/f-model-4/) | F-MODEL-361 to F-MODEL-480 |
| [Part 5](/kb/rules/f-model-5/) | F-MODEL-481 to F-MODEL-502 |
