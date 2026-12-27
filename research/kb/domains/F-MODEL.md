# Framework document model: lifecycle, naming, mapping, rename and delete

Package F-MODEL. Source: the frappe application. All rule ids below refer to `research/kb/rules/F-MODEL.jsonl`.

## Purpose and scope

This package is the generic engine under every business document. It decides what a record is made of, how it is created, checked, saved, submitted, cancelled and deleted, how it gets its name, who may see or change which part of it, how one document is turned into another, how it is renamed, and how lists of records are queried. It defines no document types of its own (the package checklist of document types is empty), and no reports. The package checklist lists no browser-side files; the one browser behaviour recorded, the client start of a mapped document, is F-MODEL-346. Business packages add behaviour by attaching controller methods and event handlers to this engine (F-MODEL-217, F-MODEL-195, F-MODEL-217 to F-MODEL-219).

## Entities

The package defines no document types. These are the framework concepts it works with.

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Document | One record of a document type | `name`, `owner`, `creation`, `modified`, `modified_by`, `docstatus`, `idx` (F-MODEL-210, F-MODEL-349) | Owns child rows | Draft, submitted, cancelled; new marker `__islocal` (F-MODEL-257, F-MODEL-260) |
| Child row | A line of a table field | `parent`, `parenttype`, `parentfield`, `idx` | Belongs to one parent (F-MODEL-137, F-MODEL-045) | Takes the parent status (F-MODEL-167) |
| Single | A type with one record | Field values stored as one row per field | No table of its own | A Single with nothing stored loads as a default document (F-MODEL-134, F-MODEL-164) |
| Virtual type | A type not stored by the framework | Supplied by its controller | Listing and deletion are delegated | F-MODEL-443, F-MODEL-410, F-MODEL-414, F-MODEL-095 |
| Metadata | The processed definition of a type | Fields, permissions, links, actions, states | Built from the stored type plus customisations (F-MODEL-340 to F-MODEL-344, F-MODEL-273, F-MODEL-352, F-MODEL-354 to F-MODEL-386) | Cached per type |

Core, log-like and bootstrap types get special treatment (F-MODEL-010, F-MODEL-252, F-MODEL-341, F-MODEL-350). Field types decide which columns exist and how values are coerced (F-MODEL-001, F-MODEL-257, F-MODEL-273, F-MODEL-289, F-MODEL-347, F-MODEL-348, F-MODEL-355, F-MODEL-356, F-MODEL-373). A set of attribute names is reserved (F-MODEL-211).

## Lifecycle and states

The status `docstatus` is 0 draft, 1 submitted or 2 cancelled (F-MODEL-257, F-MODEL-261). The save derives an action from the stored and requested status (F-MODEL-184 to F-MODEL-187).

| From | To | Action | Permission needed |
|---|---|---|---|
| Draft | Draft | save | write |
| Draft | Submitted | submit | submit |
| Draft | Cancelled | refused (only `discard` does this, F-MODEL-200) | write |
| Submitted | Submitted | update after submit | submit |
| Submitted | Cancelled | cancel | cancel |
| Submitted | Draft | refused | |
| Cancelled | any | refused | |

The action is derived only when a stored copy exists; a new document is checked for a valid status from draft (F-MODEL-184). Submit, update after submit and cancel are checked on both the new and the stored values (F-MODEL-188). Single types get no transition check (F-MODEL-185). A cancelled document is corrected by amending it: the new document names the cancelled one in `amended_from` (F-MODEL-149, F-MODEL-150, F-MODEL-403).

Locks: a document lock is a file named from a hash of type and name. It stops counting after 3 hours, a Force Unlock button is offered after 30 minutes, and the unlock endpoint itself checks only write permission (F-MODEL-064, F-MODEL-151, F-MODEL-310, F-MODEL-212 to F-MODEL-214).

Workflow state, where a type has a workflow, is a second state machine layered on `docstatus` (see Workflow below).

## Main flows

### Creating and inserting
1. A new document starts from a cached per-type template, marked new, owned by the session user, in draft (F-MODEL-367, F-MODEL-292, F-MODEL-316).
2. User and static defaults are applied, honouring user permissions, then dynamic defaults (F-MODEL-018 to F-MODEL-068).
3. `insert` does nothing while printing. It sets the override flags, runs the pre-write steps in a fixed order (permission for create, link checks, `before_insert`, naming, validation) and writes the row and children (F-MODEL-143 to F-MODEL-145, F-MODEL-309, F-MODEL-264 to F-MODEL-267, F-MODEL-308).
4. `after_insert` runs, an amendment is checked and its attachments copied, temporary attachments are relinked, post-save events run, and the creator may follow the document (F-MODEL-146 to F-MODEL-148).

### Saving an existing document
1. A new or unnamed document is routed to insert (F-MODEL-153).
2. The stored copy is loaded with a row lock and the save is refused if someone else modified it (F-MODEL-184, F-MODEL-203).
3. Timestamps, child linkage and child status are set, masked placeholders replaced, restricted fields reverted, write permission checked (F-MODEL-154, F-MODEL-165 to F-MODEL-167, F-MODEL-179, F-MODEL-283, F-MODEL-183, F-MODEL-274).
4. Before-save events run for the action (F-MODEL-202).
5. Field validation runs, except on cancel; for an update after submit the protected values are then compared, newly added rows of tables that allow changes being exempt (F-MODEL-284) (F-MODEL-155, F-MODEL-003, F-MODEL-169).
6. The parent is written and child tables are synchronised. Rows that disappeared are deleted by direct query with no delete events (F-MODEL-155 to F-MODEL-158, F-MODEL-268).
7. Post-save events run (F-MODEL-209), then caches are cleared, clients notified, the search index and version history updated (F-MODEL-205, F-MODEL-207, F-MODEL-208, F-MODEL-319, F-MODEL-224, F-MODEL-225).

| Action | Before write | After write |
|---|---|---|
| save | `before_validate`, `validate`, `before_save` | `on_update` |
| submit | `before_validate`, `validate`, `before_submit` | `on_update`, `on_submit` |
| cancel | `before_cancel` | `on_cancel`, then the linked-document check (F-MODEL-223) |
| update after submit | `before_update_after_submit` | `on_update_after_submit` |

Each event runs the controller method, then handlers for the type, then handlers for all types, then notifications, webhooks, server scripts and automations (F-MODEL-217, F-MODEL-195 to F-MODEL-197, F-MODEL-217 to F-MODEL-219). Application handlers cannot commit or roll back. Controllers can be replaced or extended through hooks (F-MODEL-082 to F-MODEL-087, F-MODEL-217).

### Submitting, cancelling, discarding
Submit and cancel only set the status and save (F-MODEL-198). The desk actions map onto this and may queue the work (F-MODEL-199). Queued actions lock the document, start after commit, release the lock before running, and add a failure comment if the action raises (F-MODEL-215, F-MODEL-282). Discard cancels a draft by direct write without validation or link checks (F-MODEL-200).

### Loading and writing outside the lifecycle
Loading reads the parent, then child rows ordered by `idx`, optionally with row locks; lazy loading defers child tables (F-MODEL-088 to F-MODEL-092, F-MODEL-134 to F-MODEL-138, F-MODEL-311 to F-MODEL-313, F-MODEL-317 to F-MODEL-322). Several routes write without validation: `db_set` (F-MODEL-220, F-MODEL-221), raw update of parent and rows (F-MODEL-271), touching the timestamp (F-MODEL-272), bulk insert (F-MODEL-307) and deferred insert through the cache (F-MODEL-242).

### Creating through other routes
A document can be built from a dictionary, copied, or fetched from cache (F-MODEL-306, F-MODEL-314, F-MODEL-316, F-MODEL-317, F-MODEL-320, F-MODEL-321). Caches are cleared at once and again when the transaction ends (F-MODEL-318, F-MODEL-319).

### Naming a document
1. A name already assigned is kept unless forced; a prompt name from the client or an explicit name is validated and used (F-MODEL-161, F-MODEL-264).
2. Otherwise `before_naming` runs and any preset name is cleared except for prompt, UUID and import. Autoincrement and UUID types are named immediately (F-MODEL-392).
3. Then in order: amendment name, Single type name, configurable naming rules by priority, controller `autoname`, the type's naming option, random hash (F-MODEL-393, F-MODEL-395).
4. The result must be non-empty and is trimmed; a hash collision is retried up to the limit of 5 (F-MODEL-401, F-MODEL-266, F-MODEL-267).

An amendment name adds or increments a numeric suffix unless the amendment rule says to use default naming (F-MODEL-403). Name validity rules are in F-MODEL-401.

Naming options are field, naming series, prompt, format and series pattern (F-MODEL-394, F-MODEL-407, F-MODEL-408, F-MODEL-396, F-MODEL-397). A field-based name keeps the source field equal to the name (F-MODEL-295).

### Deleting a document
1. Names are processed one by one. With `ignore_missing` on (the default) the first missing name ends the whole call, leaving later names unprocessed; with it off an error is raised (F-MODEL-094, F-MODEL-209, F-MODEL-096).
2. Virtual types delegate to their own `delete` method and skip everything else (F-MODEL-095).
3. The row is locked without waiting, permission is checked, and submitted documents are refused even with `force` (F-MODEL-102 to F-MODEL-105).
4. Unless reloading or told to ignore them, `on_trash` and `on_change` run before the link checks (F-MODEL-106).
5. Unless forced or reloading, static then dynamic links block deletion; for a type with an enabled or disabled field the message suggests disabling instead (F-MODEL-107 to F-MODEL-121).
6. The naming counter is given back if this was the latest number (F-MODEL-122, F-MODEL-406).
7. The row and child rows are removed directly, `after_delete` runs, attachments are deleted (F-MODEL-123 to F-MODEL-125).
8. Related records are cleaned up after commit: some types are deleted, communications and activity logs are only unlinked (F-MODEL-126 to F-MODEL-128).
9. Passwords, cache, search entry and tags are removed, a recycle bin copy is kept unless permanent, and the deletion is announced (F-MODEL-129 to F-MODEL-309).

Deleting a type definition is different: standard types are protected, custom table fields pointing at it are removed, and no trash hooks or link checks run (F-MODEL-097 to F-MODEL-101). Fields can also be removed from a type, optionally dropping stored data irreversibly (F-MODEL-011, F-MODEL-012).

### Renaming and merging
1. Entry is from the document (F-MODEL-201), the form's title and name endpoint (F-MODEL-415 to F-MODEL-417) or bulk rename (F-MODEL-436, F-MODEL-437).
2. `before_rename` may change the target; permissions and rules are checked with the target row locked (F-MODEL-418, F-MODEL-425, F-MODEL-426).
3. Without merge the row, autoname field and child rows are renamed; with merge assignments are combined (F-MODEL-419, F-MODEL-421, F-MODEL-424).
4. Link fields, dynamic links, permissions, attachments and versions are repointed; saved list filters are meant to be, but the selection that finds them ordinarily matches nothing (F-MODEL-422) (F-MODEL-422, F-MODEL-423, F-MODEL-428, F-MODEL-108, F-MODEL-435).
5. Renaming a type also updates field options, select options and row `parenttype` (F-MODEL-427, F-MODEL-431 to F-MODEL-434).
6. `after_rename` runs, passwords move, a comment is recorded and a merged source is deleted (F-MODEL-420).

Related utilities: moving data when a field is renamed (F-MODEL-452, F-MODEL-454, F-MODEL-456), replacing values in saved filters (F-MODEL-463), field renames of child tables, report sort keys, property setters and saved filters (F-MODEL-453, F-MODEL-455, F-MODEL-457, F-MODEL-458), propagating a changed master value (F-MODEL-450, F-MODEL-451), a single default record (F-MODEL-438) and setting a property on matching fields (F-MODEL-439).

### Mapping one document into another
1. The mapper method must be whitelisted; several sources can be folded into one target (F-MODEL-327, F-MODEL-328).
2. A target is chosen or created, and read on the source and create on the target are required unless permissions are ignored (F-MODEL-329, F-MODEL-330).
3. Order: `before_mapping`, parent fields, child rows, caller postprocess, `after_mapping`. Nothing is saved (F-MODEL-331).
4. Tables and rows are selected (F-MODEL-332, F-MODEL-333, F-MODEL-339); `validation` entries can refuse (F-MODEL-334).
5. Same-named fields are copied except excluded ones, then explicit field maps and fetched values (F-MODEL-335 to F-MODEL-352). Zero counts as a value.

Copying a document clears identity fields; `no_copy` fields are cleared only on request (F-MODEL-314, F-MODEL-315).

### Workflow
The active workflow of a type is cached (F-MODEL-464). Available transitions depend on the current state, the user's role and the condition; self approval is not filtered there but is checked when a transition is applied (F-MODEL-465, F-MODEL-466, F-MODEL-476). Applying one reloads the document, sets the state and optional update field, runs tasks and maps the state's status to save, submit or cancel (F-MODEL-468 to F-MODEL-470, F-MODEL-472). Saves validate the state change (F-MODEL-172, F-MODEL-475) and align the state with submit and cancel (F-MODEL-483). The form hides the Cancel button when any transition leads to a cancelling state (F-MODEL-474). Submit and cancel by a transition can be queued, and the state's update value can be literal or an expression (F-MODEL-467, F-MODEL-473). Bulk approval: below 20 documents immediately, up to 500 queued, more refused; each document succeeds or fails on its own (F-MODEL-480, F-MODEL-478, F-MODEL-479, F-MODEL-481, F-MODEL-482). Tasks and error kinds: F-MODEL-471, F-MODEL-005, F-MODEL-477.

### Listing records
The legacy builder `DatabaseQuery` is deprecated (F-MODEL-037); the newer entry delegates to a query builder (F-MODEL-409 to F-MODEL-414).

1. Select or read permission is required and arguments are normalised (F-MODEL-079, F-MODEL-323, F-MODEL-043). Virtual types go to their controller (F-MODEL-443).
2. Fields are parsed, screened and permission filtered; link and child tables are joined (F-MODEL-040, F-MODEL-289, F-MODEL-038 to F-MODEL-042, F-MODEL-044 to F-MODEL-049).
3. Filters are translated (F-MODEL-050 to F-MODEL-058, F-MODEL-075 to F-MODEL-077).
4. Row restrictions are added: sharing, owner only, user permissions, app hooks and server scripts (F-MODEL-059 to F-MODEL-061, F-MODEL-065, F-MODEL-066, F-MODEL-078).
5. Order, grouping and paging are validated and applied (F-MODEL-068, F-MODEL-037, F-MODEL-036, F-MODEL-067 to F-MODEL-069, F-MODEL-073).
6. Results are post-processed: comment counts, masking, saved view settings (F-MODEL-463 to F-MODEL-440, F-MODEL-070, F-MODEL-071).

Database-specific handling of names on PostgreSQL: F-MODEL-072. Text helpers: F-MODEL-079.

## Calculations

| What | Rule in short | Ids |
|---|---|---|
| Field precision | Own `precision`; Currency falls back to currency precision or number format; Float and Percent to `float_precision` or 3 | F-MODEL-300, F-MODEL-383 |
| Rounding | Listed numeric fields rounded with the system rounding method; empty becomes 0 | F-MODEL-230 |
| Currency of a money field | From a linked record, the row or the parent; cached per request | F-MODEL-382, F-MODEL-405 |
| Rating | Clamped to the range 0 to 1 | F-MODEL-171 |
| Virtual fields and tables | Controller property or sandboxed expression | F-MODEL-087, F-MODEL-253, F-MODEL-255 |
| Changed-value tests | Dates compared by meaning; table rows compared position by position | F-MODEL-160, F-MODEL-175 |
| Integer limits | Smallint, int and bigint maxima | F-MODEL-292 |
| Large table | Over 100,000 rows and newest row within 30 days | F-MODEL-367 |
| Series week number | ISO week adjusted at year boundaries | F-MODEL-399 |
| Series counter | Locked increment, zero padded | F-MODEL-390, F-MODEL-391, F-MODEL-398, F-MODEL-400, F-MODEL-406 |
| Relative periods | Named periods become a start and end date from today | F-MODEL-133, F-MODEL-077 |
| Format-naming counters | Braced counters share one counter with an empty prefix, whatever the rule's text | F-MODEL-408 |
| Unique suffix | Next number after the existing suffix | F-MODEL-402 |
| Masking patterns | By field type | F-MODEL-447 |

## Ledger postings

This package makes no ledger postings. Postings are made by business controllers from the events listed above.

| Ledger | Debit | Credit | Reversal |
|---|---|---|---|
| none | none | none | none |

## Validations by document

The package has no document types, so validations are grouped by operation. They apply to every type.

| Operation | Refusal or correction | Ids |
|---|---|---|
| Any save | Locked document; concurrent modification; illegal status change | F-MODEL-151, F-MODEL-184 to F-MODEL-188 |
| Required data | Mandatory fields, and what counts as missing | F-MODEL-191, F-MODEL-274 |
| Links | Missing or cancelled targets; letter case corrected; values fetched | F-MODEL-192, F-MODEL-193, F-MODEL-275 to F-MODEL-279, F-MODEL-286 |
| Submitted and locked documents | Submitted documents cannot be deleted; submitted links block cancellation; a locked document cannot be saved | F-MODEL-104, F-MODEL-223, F-MODEL-151 |
| Delete | Standard type definitions, missing permission, locked row, linked documents | F-MODEL-097, F-MODEL-102, F-MODEL-103, F-MODEL-113, F-MODEL-120 |
| Rename | Single type, missing source, existing target, permission, `allow_rename`, bulk limit of 500 rows | F-MODEL-425, F-MODEL-426, F-MODEL-436 |
| Workflow | Disallowed action or state change, self approval, more than 500 names in bulk | F-MODEL-468, F-MODEL-475, F-MODEL-476, F-MODEL-478 |
| Listing | Missing permission, blocked functions, subqueries, unsafe order or group text, unknown operator | F-MODEL-039, F-MODEL-040, F-MODEL-043, F-MODEL-068, F-MODEL-063 |
| Mapping | A `validation` entry that does not match the source | F-MODEL-334 |
| Choices and formats | Select options, phone, data formats | F-MODEL-289, F-MODEL-287 to F-MODEL-289 |
| Numbers and lengths | Non-negative, column length, integer range | F-MODEL-170, F-MODEL-291 to F-MODEL-293 |
| Content | Python code must compile; markup sanitised; images extracted; passwords stored apart | F-MODEL-283, F-MODEL-296 to F-MODEL-282, F-MODEL-305 |
| Immutability | Set-once fields; fields after submit | F-MODEL-273, F-MODEL-174, F-MODEL-284, F-MODEL-290 |
| Database uniqueness | Duplicate name and unique index errors; too-long data | F-MODEL-266, F-MODEL-269, F-MODEL-270 |
| Controller helpers | Field comparison, non-empty table, date order | F-MODEL-228, F-MODEL-229, F-MODEL-239 |
| Naming | Series syntax and characters, default digits | F-MODEL-351, F-MODEL-387 to F-MODEL-406 |
| Value preparation | Type coercion, blanks to null, not-null defaults | F-MODEL-254, F-MODEL-256 to F-MODEL-259, F-MODEL-273 |

Flags that skip checks include `ignore_validate`, `ignore_mandatory`, `ignore_links`, `ignore_permissions` and `ignore_validate_update_after_submit` (F-MODEL-143, F-MODEL-284, F-MODEL-191, F-MODEL-192, F-MODEL-202).

## Permissions and data protection

- Object permission checks and failure messages: F-MODEL-141, F-MODEL-142.
- Field levels (`permlevel`): unreadable fields are removed, unwritable changes reverted on save; child rows of a new document are not reverted (F-MODEL-252, F-MODEL-341, F-MODEL-176 to F-MODEL-179, F-MODEL-181, F-MODEL-182, F-MODEL-283, F-MODEL-372, F-MODEL-374 to F-MODEL-377).
- Masked fields: F-MODEL-140, F-MODEL-352, F-MODEL-447, F-MODEL-062, F-MODEL-447 to F-MODEL-449.
- Remote method calls must be whitelisted: F-MODEL-226, F-MODEL-227.

## Configuration switches

| Setting | Effect | Ids |
|---|---|---|
| System Settings `apply_strict_user_permissions` | Empty links no longer pass user permission filters; mapping checks create permission after mapping | F-MODEL-065, F-MODEL-330 |
| System Settings `rounding_method` | How halves are rounded | F-MODEL-230 |
| Field `precision`, currency precision, `float_precision`, `use_number_format_from_currency` | Numeric precision | F-MODEL-300, F-MODEL-383 |
| Document Naming Settings `default_amend_naming` and per type setting | How amendments are named | F-MODEL-403 |
| User `follow_created_documents`, `document_follow_notify` | Creator auto-follows | F-MODEL-147 |
| DocType `queue_in_background` | Submit and cancel are queued when the scheduler is active | F-MODEL-199, F-MODEL-472 |
| Site `developer_mode` | Allows deleting standard types (removing their code folder) and updates options on type rename | F-MODEL-431, F-MODEL-097, F-MODEL-101 |
| DocType `allow_rename` | Required to rename unless forced or permissions are ignored | F-MODEL-426 |
| DocType `track_changes`, `track_seen`, `track_views` | Version records, seen marks, view logs | F-MODEL-224, F-MODEL-232, F-MODEL-233 |
| DocType `max_attachments` | Raised to the number of attachment fields | F-MODEL-001 |
| DocType `make_attachments_public` | Images pasted into editors are saved as public files | F-MODEL-305 |
| System Settings `document_share_key_expiry` | Days a share key lasts, 90 when unset | F-MODEL-236 |
| Field `ignore_user_permissions` | Field is left out of user permission filtering and defaults | F-MODEL-245, F-MODEL-023, F-MODEL-065 |
| Hooks `doc_events`, `override_whitelisted_methods`, `naming_series_variables`, `workflow_methods` | Add event handlers, replace mapper methods, add series tokens, add transition tasks | F-MODEL-219, F-MODEL-327, F-MODEL-398, F-MODEL-470 |
| Hook `permission_query_conditions` | Extra row restrictions | F-MODEL-066 |
| Hook `filters_config` | Extra filter operators | F-MODEL-050, F-MODEL-076 |
| Hooks `override_doctype_class`, `extend_doctype_class` | Replace or extend controllers | F-MODEL-084, F-MODEL-085 |
| Hook `override_doctype_dashboards` | Changes dashboard data | F-MODEL-378 |
| Hook `ignore_links_on_delete` | Types whose links never block deletion | F-MODEL-109, F-MODEL-115 |

## Scheduled and background work

| When | Work | Ids |
|---|---|---|
| Every 15 minutes | Apply buffered link popularity counts | F-MODEL-445 (sampling and buffer: F-MODEL-443, F-MODEL-444) |
| Hourly maintenance (and Kanban changes) | Persist cached user list settings | F-MODEL-461 |
| On demand | Queued document actions | F-MODEL-215, F-MODEL-282 |
| After commit | Deleted-document cleanup; deferred cache clearing | F-MODEL-318, F-MODEL-126 to F-MODEL-128 |
| After commit | Cleanup of dynamic links to a deleted document; asynchronous transition tasks | F-MODEL-126, F-MODEL-470 |
| On demand | Queued renames, bulk workflow actions and search rebuilds | F-MODEL-416, F-MODEL-420, F-MODEL-437, F-MODEL-478 |
| After the response | Seen marks, view logs, error logs | F-MODEL-232 to F-MODEL-235 |

## Callable methods

| Method | Purpose | Ids |
|---|---|---|
| `Document.save`, `submit`, `cancel`, `discard`, `rename` | Lifecycle from client or server | F-MODEL-153, F-MODEL-198, F-MODEL-200, F-MODEL-201 |
| `frappe.desk.form.save.savedocs`, `cancel`, `discard` | Desk form actions | F-MODEL-199, F-MODEL-200 |
| `frappe.model.document.unlock_document` | Force unlock | F-MODEL-310 |
| `run_doc_method` and REST document methods | Run a whitelisted controller method | F-MODEL-226, F-MODEL-227 |
| `Document.add_comment` | Add a comment | F-MODEL-007 |
| `frappe.model.mapper.make_mapped_doc`, `map_docs` | Mapping | F-MODEL-327, F-MODEL-328 |
| `frappe.model.rename_doc.update_document_title` | Change title or name | F-MODEL-415 to F-MODEL-417 |
| Bulk rename | Rename many records, committing each row | F-MODEL-436, F-MODEL-437 |
| `frappe.model.utils.user_settings.get`, `save` | Saved list settings | F-MODEL-459, F-MODEL-460 |
| `frappe.model.workflow.get_transitions`, `apply_workflow`, `can_cancel_document` | Workflow actions | F-MODEL-465, F-MODEL-468, F-MODEL-474 |
| `frappe.model.workflow.bulk_workflow_approval`, `get_common_transition_actions` | Bulk workflow | F-MODEL-478, F-MODEL-481 |

## Smaller document services

Display and title templates (F-MODEL-162, F-MODEL-163), previous values (F-MODEL-064, F-MODEL-159, F-MODEL-222, F-MODEL-304), child row handling and in-memory filtering (F-MODEL-244 to F-MODEL-252, F-MODEL-284, F-MODEL-263), serialisation (F-MODEL-245, F-MODEL-086, F-MODEL-243, F-MODEL-262), comments, share keys, likes, assignments, tags and on-load data (F-MODEL-231, F-MODEL-236 to F-MODEL-241, F-MODEL-306), print and formatting (F-MODEL-301 to F-MODEL-303), child inserts in bulk and lazy loading (F-MODEL-308, F-MODEL-309, F-MODEL-311 to F-MODEL-313), dynamic link discovery (F-MODEL-323, F-MODEL-114, F-MODEL-324, F-MODEL-326), standard field labels and definitions (F-MODEL-349, F-MODEL-002, F-MODEL-384), optional columns (F-MODEL-045), client script includes (F-MODEL-440), fetch on link choice (F-MODEL-441), type flags and dispatch (F-MODEL-080, F-MODEL-009, F-MODEL-442) and schema trimming (F-MODEL-385). Smaller helpers: the default-field test (F-MODEL-015), per-query metadata caching (F-MODEL-072), listing all child rows (F-MODEL-194), filling only missing values (F-MODEL-216), the raw update of a lazy document (F-MODEL-345) and clearing cached list settings of one type (F-MODEL-462).

## Metadata

Definitions are built from the stored type, then custom fields, property overrides, field order, custom permissions, links and actions are layered on (F-MODEL-340 to F-MODEL-342, F-MODEL-364 to F-MODEL-372). Custom permission rows replace the standard list entirely (F-MODEL-372). Field selectors and lookups are F-MODEL-343, F-MODEL-344, F-MODEL-354 to F-MODEL-363, F-MODEL-381. Dashboard data is F-MODEL-378, F-MODEL-379 and F-MODEL-404; templates and tree detection F-MODEL-380.

## India-specific behaviour

None. No rule in this package is specific to India.

## Reports

This package defines no reports.

## Porting notes

- A request is one database transaction. Several refusals happen after writes and rely on rollback: the amendment source check (F-MODEL-146), the cancel link check (F-MODEL-223) and delete link checks after trash hooks (F-MODEL-106).
- Some effects are not undone by rollback: controller folder deletion (F-MODEL-101) and explicit commits around column drops (F-MODEL-012).
- Concurrency rests on row locks and the `modified` comparison (F-MODEL-184, F-MODEL-102). Series counters are locked until commit, so naming serialises (F-MODEL-400).
- Document locks are files on one server and are race prone; use a shared atomic lock (F-MODEL-213). A queued action runs after its lock is released (F-MODEL-282).
- Link usage counts can be lost between reading and deleting the buffer (F-MODEL-445). Deferred inserts can be lost with the cache (F-MODEL-242). A failed cleanup job leaves dangling references (F-MODEL-126).
- The dynamic link type list is cached for 12 hours, so raw writes can hide a blocker (F-MODEL-114).
- Child rows removed on save, discards, `db_set` and bulk inserts bypass events and validation (F-MODEL-156, F-MODEL-200, F-MODEL-220, F-MODEL-307).
- Series date parts use the current time, not the posting date, unless an application parser does otherwise (F-MODEL-398).
- Format naming rules with a braced counter share one counter row (F-MODEL-408).
- Child rows of a new document are not reverted for field permission levels (F-MODEL-283).
- Bulk rename and bulk workflow commit per record, so a batch is not atomic (F-MODEL-437, F-MODEL-479).
- The rename repointing of saved list filters ordinarily finds nothing (F-MODEL-422).
- The public rename of a document object does not pass `validate_rename` on, so validation is always on (F-MODEL-201).
- The guard for blank-only Select option lists never fires (F-MODEL-287), and the print layout map of a top-level document is never consulted (F-MODEL-303).
- Do not port the deprecated query builder as the list API (F-MODEL-037). Permission logic is duplicated in the newer builder and both must agree (F-MODEL-252).
- Other deprecations: the old base initialiser (F-MODEL-090).
- Batch and size figures: link values are read in batches of 1000 (F-MODEL-193).

## Open questions

- Whether the newer query builder behaves identically to the deprecated one in every respect (F-MODEL-037, F-MODEL-463).
- List row alias detection appears to miss an upper case alias keyword (F-MODEL-033). Between on field types other than dates is coerced as one value and does not form a valid condition (F-MODEL-055).
- The file relinking helper `relink_files` was not examined (F-MODEL-148).
- No caller was found for the database set-once check (F-MODEL-290).
- A reload delete whose definition cannot be loaded might fail at cache clearing (F-MODEL-098).
- Type deletion does not call `after_delete` although the class defines it (F-MODEL-100).
- Behaviour of the dynamic link check on a single type with no stored status (F-MODEL-116).
- What the lookup for a fetched default returns when no record name is found (F-MODEL-068).
- Whether incomplete Python code is accepted rests on standard-library behaviour (F-MODEL-283).
- Whether ignoring the print layout map for top-level documents, and the missing wildcards in the saved-filter selection, are intended (F-MODEL-303, F-MODEL-422).
- Which mask applies when one expression references several masked fields (F-MODEL-448).
- Whether propagating a master value updates modification times (F-MODEL-450), and whether the settings data column accepts an empty value (F-MODEL-461).
- Applications can register their own naming series tokens which override the built-in ones; those parsers belong to other packages (F-MODEL-398).
