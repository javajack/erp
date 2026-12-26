# Framework document model: lifecycle, naming, mapping, rename and delete

Package F-MODEL. Source: the frappe application. All rule ids below refer to `research/kb/rules/F-MODEL.jsonl`.

## Purpose and scope

This package is the generic engine under every business document. It decides what a record is made of, how it is created, checked, saved, submitted, cancelled and deleted, how it gets its name, who may see or change which part of it, how one document is turned into another, how it is renamed, and how lists of records are queried. It defines no document types of its own (the package checklist of document types is empty), and it has no browser-side files and no reports. Business packages add behaviour by attaching controller methods and event handlers to this engine (F-MODEL-193 to F-MODEL-197).

## Entities

The package defines no document types. These are the framework concepts it works with.

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Document | One record of a document type | `name`, `owner`, `creation`, `modified`, `modified_by`, `docstatus`, `idx` (F-MODEL-007, F-MODEL-009) | Owns child rows | Draft, submitted, cancelled; new marker `__islocal` (F-MODEL-023, F-MODEL-255) |
| Child row | A line of a table field | `parent`, `parenttype`, `parentfield`, `idx` | Belongs to one parent (F-MODEL-121, F-MODEL-248) | Takes the parent status (F-MODEL-160) |
| Single | A type with one record | Field values stored as one row per field | No table of its own | Missing values fall back to defaults (F-MODEL-118, F-MODEL-157) |
| Virtual type | A type not stored by the framework | Supplied by its controller | Listing and deletion are delegated | F-MODEL-057, F-MODEL-394, F-MODEL-398, F-MODEL-464 |
| Metadata | The processed definition of a type | Fields, permissions, links, actions, states | Built from the stored type plus customisations (F-MODEL-333 to F-MODEL-372) | Cached per type |

Core, log-like and bootstrap types get special treatment (F-MODEL-011 to F-MODEL-014). Field types decide which columns exist and how values are coerced (F-MODEL-001 to F-MODEL-006, F-MODEL-341, F-MODEL-342, F-MODEL-359). A set of attribute names is reserved (F-MODEL-019).

## Lifecycle and states

The status `docstatus` is 0 draft, 1 submitted or 2 cancelled (F-MODEL-023, F-MODEL-104, F-MODEL-256). The save derives an action from the stored and requested status (F-MODEL-180 to F-MODEL-183).

| From | To | Action | Permission needed |
|---|---|---|---|
| Draft | Draft | save | write |
| Draft | Submitted | submit | submit |
| Draft | Cancelled | refused (only `discard` does this, F-MODEL-202) | write |
| Submitted | Submitted | update after submit | submit |
| Submitted | Cancelled | cancel | cancel |
| Submitted | Draft | refused | |
| Cancelled | any | refused | |

Submit, update after submit and cancel are checked on both the new and the stored values (F-MODEL-184). Single types get no transition check (F-MODEL-181). A cancelled document is corrected by amending it: the new document names the cancelled one in `amended_from` (F-MODEL-136, F-MODEL-137, F-MODEL-392).

Locks: a document lock is a file named from a hash of type and name. It stops counting after 3 hours, a Force Unlock button is offered after 30 minutes, and the unlock endpoint itself checks only write permission (F-MODEL-018, F-MODEL-117, F-MODEL-138 to F-MODEL-143, F-MODEL-303).

## Main flows

### Creating and inserting
1. A new document starts from a cached per-type template, marked new, owned by the session user, in draft (F-MODEL-041, F-MODEL-042, F-MODEL-309).
2. User and static defaults are applied, honouring user permissions, then dynamic defaults (F-MODEL-043 to F-MODEL-051).
3. `insert` does nothing while printing. It sets the override flags, runs the pre-write steps in a fixed order (permission for create, link checks, `before_insert`, naming, validation) and writes the row and children (F-MODEL-129 to F-MODEL-132, F-MODEL-259 to F-MODEL-262, F-MODEL-301, F-MODEL-302).
4. `after_insert` runs, an amendment is checked and its attachments copied, temporary attachments are relinked, post-save events run, and the creator may follow the document (F-MODEL-133 to F-MODEL-135).

### Saving an existing document
1. A new or unnamed document is routed to insert (F-MODEL-146).
2. The stored copy is loaded with a row lock and the save is refused if someone else modified it (F-MODEL-180, F-MODEL-206).
3. Timestamps and child linkage are set, masked placeholders replaced, restricted fields reverted, write permission checked (F-MODEL-147, F-MODEL-158 to F-MODEL-160, F-MODEL-173 to F-MODEL-175, F-MODEL-178, F-MODEL-185).
4. Before-save events run for the action (F-MODEL-205).
5. Field validation runs, except on cancel (F-MODEL-148, F-MODEL-161, F-MODEL-162).
6. The parent is written and child tables are synchronised. Rows that disappeared are deleted by direct query with no delete events (F-MODEL-148 to F-MODEL-151, F-MODEL-263).
7. Post-save events run (F-MODEL-207), then caches are cleared, clients notified, the search index and version history updated (F-MODEL-208 to F-MODEL-211, F-MODEL-216, F-MODEL-217).

| Action | Before write | After write |
|---|---|---|
| save | `before_validate`, `validate`, `before_save` | `on_update` |
| submit | `before_validate`, `validate`, `before_submit` | `on_update`, `on_submit` |
| cancel | `before_cancel` | `on_cancel`, then the linked-document check (F-MODEL-215) |
| update after submit | `before_update_after_submit` | `on_update_after_submit` |

Each event runs the controller method, then handlers for the type, then handlers for all types, then notifications, webhooks, server scripts and automations (F-MODEL-193 to F-MODEL-199). Application handlers cannot commit or roll back. Controllers can be replaced or extended through hooks (F-MODEL-105 to F-MODEL-111).

### Submitting, cancelling, discarding
Submit and cancel only set the status and save (F-MODEL-200). The desk actions map onto this and may queue the work (F-MODEL-201). Queued actions lock the document, start after commit, release the lock before running, and add a failure comment if the action raises (F-MODEL-144, F-MODEL-145, F-MODEL-299). Discard cancels a draft by direct write without validation or link checks (F-MODEL-202).

### Loading and writing outside the lifecycle
Loading reads the parent, then child rows ordered by `idx`, optionally with row locks; lazy loading defers child tables (F-MODEL-112 to F-MODEL-122, F-MODEL-304 to F-MODEL-306, F-MODEL-310 to F-MODEL-315). Several routes write without validation: `db_set` (F-MODEL-212, F-MODEL-213), raw update of parent and rows (F-MODEL-266), touching the timestamp (F-MODEL-267), bulk insert (F-MODEL-300) and deferred insert through the cache (F-MODEL-235).

### Naming a document
1. A name already assigned is kept unless forced; a prompt name from the client or an explicit name is validated and used (F-MODEL-154, F-MODEL-259).
2. Otherwise `before_naming` runs and any preset name is cleared except for prompt, UUID and import. Autoincrement and UUID types are named immediately (F-MODEL-378).
3. Then in order: amendment name, Single type name, configurable naming rules by priority, controller `autoname`, the type's naming option, random hash (F-MODEL-379, F-MODEL-383).
4. The result must be non-empty and is trimmed; a hash collision is retried up to the limit of 5 (F-MODEL-390, F-MODEL-261, F-MODEL-262).

Naming options are field, naming series, prompt, format and series pattern (F-MODEL-380 to F-MODEL-382, F-MODEL-384, F-MODEL-385). A field-based name keeps the source field equal to the name (F-MODEL-284).

### Deleting a document
1. Names are processed one by one; a missing name ends the whole call unless `ignore_missing` is off (F-MODEL-462, F-MODEL-463, F-MODEL-465).
2. Virtual types delegate to their own `delete` method and skip everything else (F-MODEL-464).
3. The row is locked without waiting, permission is checked, and submitted documents are refused even with `force` (F-MODEL-471 to F-MODEL-474).
4. `on_trash` and `on_change` run before the link checks (F-MODEL-475).
5. Unless forced or reloading, static then dynamic links block deletion (F-MODEL-476 to F-MODEL-490).
6. The naming counter is given back if this was the latest number (F-MODEL-491, F-MODEL-492).
7. The row and child rows are removed directly, `after_delete` runs, attachments are deleted (F-MODEL-493 to F-MODEL-495).
8. Related records are cleaned up after commit: some types are deleted, communications and activity logs are only unlinked (F-MODEL-496 to F-MODEL-498).
9. Passwords, cache, search entry and tags are removed, a recycle bin copy is kept unless permanent, and the deletion is announced (F-MODEL-499 to F-MODEL-502).

Deleting a type definition is different: standard types are protected, custom table fields pointing at it are removed, and no trash hooks or link checks run (F-MODEL-466 to F-MODEL-470). Fields can also be removed from a type, optionally dropping stored data irreversibly (F-MODEL-036, F-MODEL-037).

### Renaming and merging
1. Entry is from the document (F-MODEL-203), the form's title and name endpoint (F-MODEL-399 to F-MODEL-401) or bulk rename (F-MODEL-422, F-MODEL-423).
2. `before_rename` may change the target; permissions and rules are checked with the target row locked (F-MODEL-402, F-MODEL-409, F-MODEL-410).
3. Without merge the row, autoname field and child rows are renamed; with merge assignments are combined (F-MODEL-403, F-MODEL-405, F-MODEL-408).
4. Link fields, dynamic links, saved settings, permissions, attachments and versions are repointed (F-MODEL-406, F-MODEL-407, F-MODEL-412, F-MODEL-415, F-MODEL-416, F-MODEL-421).
5. Renaming a type also updates field options, select options and row `parenttype` (F-MODEL-411, F-MODEL-417 to F-MODEL-420).
6. `after_rename` runs, passwords move, a comment is recorded and a merged source is deleted (F-MODEL-404).

Related utilities: moving data when a field is renamed (F-MODEL-439 to F-MODEL-441), replacing values in saved filters (F-MODEL-032, F-MODEL-445), propagating a changed master value (F-MODEL-437, F-MODEL-438), a single default record (F-MODEL-424) and setting a property on matching fields (F-MODEL-425).

### Mapping one document into another
1. The mapper method must be whitelisted; several sources can be folded into one target (F-MODEL-320, F-MODEL-321).
2. A target is chosen or created, and permissions are checked (F-MODEL-322, F-MODEL-323).
3. Order: `before_mapping`, parent fields, child rows, caller postprocess, `after_mapping`. Nothing is saved (F-MODEL-324).
4. Tables and rows are selected (F-MODEL-325, F-MODEL-326, F-MODEL-332); `validation` entries can refuse (F-MODEL-327).
5. Same-named fields are copied except excluded ones, then explicit field maps and fetched values (F-MODEL-328 to F-MODEL-331). Zero counts as a value.

Copying a document clears identity fields; `no_copy` fields are cleared only on request (F-MODEL-307, F-MODEL-308).

### Workflow
The active workflow of a type is cached (F-MODEL-446). Available transitions depend on the current state, the user's role, the condition and self approval (F-MODEL-447, F-MODEL-448, F-MODEL-455). Applying one reloads the document, sets the state and optional update field, runs tasks and maps the state's status to save, submit or cancel (F-MODEL-449 to F-MODEL-452). Saves validate the state change (F-MODEL-165, F-MODEL-454) and align the state with submit and cancel (F-MODEL-166, F-MODEL-461). Direct cancel is blocked when a transition leads to a cancelling state (F-MODEL-453). Bulk approval: below 20 documents immediately, up to 500 queued, more refused (F-MODEL-457 to F-MODEL-460). Tasks and error kinds: F-MODEL-033, F-MODEL-034, F-MODEL-456.

### Listing records
The legacy builder `DatabaseQuery` is deprecated (F-MODEL-053); the newer entry delegates to a query builder (F-MODEL-393 to F-MODEL-398).

1. Select or read permission is required and arguments are normalised (F-MODEL-055, F-MODEL-056, F-MODEL-069). Virtual types go to their controller (F-MODEL-057).
2. Fields are parsed, screened and permission filtered; link and child tables are joined (F-MODEL-025, F-MODEL-052, F-MODEL-064 to F-MODEL-068, F-MODEL-070 to F-MODEL-075).
3. Filters are translated (F-MODEL-076 to F-MODEL-084, F-MODEL-098 to F-MODEL-100).
4. Row restrictions are added: sharing, owner only, user permissions, app hooks and server scripts (F-MODEL-085 to F-MODEL-089, F-MODEL-097, F-MODEL-101).
5. Order, grouping and paging are validated and applied (F-MODEL-026, F-MODEL-027, F-MODEL-062, F-MODEL-063, F-MODEL-090 to F-MODEL-092, F-MODEL-096).
6. Results are post-processed: comment counts, masking, saved view settings (F-MODEL-058 to F-MODEL-061, F-MODEL-093, F-MODEL-094).

Database-specific handling of names on PostgreSQL: F-MODEL-028, F-MODEL-095. Text helpers: F-MODEL-029, F-MODEL-102.

## Calculations

| What | Rule in short | Ids |
|---|---|---|
| Field precision | Own `precision`; Currency falls back to currency precision or number format; Float and Percent to `float_precision` or 3 | F-MODEL-290, F-MODEL-369 |
| Rounding | Listed numeric fields rounded with the system rounding method; empty becomes 0 | F-MODEL-222 |
| Currency of a money field | From a linked record, the row or the parent; cached per request | F-MODEL-368, F-MODEL-414 |
| Rating | Clamped to the range 0 to 1 | F-MODEL-164 |
| Virtual fields and tables | Controller property or sandboxed expression | F-MODEL-110, F-MODEL-247, F-MODEL-250 |
| Changed-value tests | Dates compared by meaning; table rows compared position by position | F-MODEL-153, F-MODEL-169 |
| Integer limits | Smallint, int and bigint maxima | F-MODEL-017, F-MODEL-281 |
| Large table | Over 100,000 rows and newest row within 30 days | F-MODEL-016, F-MODEL-353 |
| Series week number | ISO week adjusted at year boundaries | F-MODEL-387 |
| Series counter | Locked increment, zero padded | F-MODEL-376, F-MODEL-377, F-MODEL-386, F-MODEL-388, F-MODEL-389 |
| Unique suffix | Next number after the existing suffix | F-MODEL-391 |
| Masking patterns | By field type | F-MODEL-126, F-MODEL-433 |

## Ledger postings

This package makes no ledger postings. Postings are made by business controllers from the events listed above.

| Ledger | Debit | Credit | Reversal |
|---|---|---|---|
| none | none | none | none |

## Validations by document

The package has no document types, so validations are grouped by operation. They apply to every type.

| Operation | Refusal or correction | Ids |
|---|---|---|
| Any save | Locked document; concurrent modification; illegal status change | F-MODEL-138, F-MODEL-180 to F-MODEL-184 |
| Required data | Mandatory fields, and what counts as missing | F-MODEL-188, F-MODEL-189, F-MODEL-269 |
| Links | Missing or cancelled targets; letter case corrected; values fetched | F-MODEL-190, F-MODEL-191, F-MODEL-270 to F-MODEL-275 |
| Choices and formats | Select options, phone, data formats | F-MODEL-006, F-MODEL-276 to F-MODEL-278 |
| Numbers and lengths | Non-negative, column length, integer range | F-MODEL-163, F-MODEL-280 to F-MODEL-282 |
| Content | Python code must compile; markup sanitised; images extracted; passwords stored apart | F-MODEL-283, F-MODEL-286 to F-MODEL-289, F-MODEL-296 |
| Immutability | Set-once fields; fields after submit | F-MODEL-015, F-MODEL-167, F-MODEL-168, F-MODEL-186, F-MODEL-187, F-MODEL-279, F-MODEL-285, F-MODEL-339 |
| Database uniqueness | Duplicate name and unique index errors; too-long data | F-MODEL-261, F-MODEL-264, F-MODEL-265 |
| Controller helpers | Field comparison, non-empty table, date order | F-MODEL-220, F-MODEL-221, F-MODEL-232 |
| Naming | Series syntax and characters, default digits | F-MODEL-024, F-MODEL-373 to F-MODEL-375 |
| Value preparation | Type coercion, blanks to null, not-null defaults | F-MODEL-249, F-MODEL-251 to F-MODEL-254, F-MODEL-268 |

Flags that skip checks include `ignore_validate`, `ignore_mandatory`, `ignore_links`, `ignore_permissions` and `ignore_validate_update_after_submit` (F-MODEL-129, F-MODEL-186, F-MODEL-188, F-MODEL-190, F-MODEL-205).

## Permissions and data protection

- Object permission checks and failure messages: F-MODEL-127, F-MODEL-128.
- Field levels (`permlevel`): unreadable fields are removed, unwritable changes reverted on save; child rows of a new document are not reverted (F-MODEL-038, F-MODEL-039, F-MODEL-170 to F-MODEL-177, F-MODEL-294, F-MODEL-358, F-MODEL-360 to F-MODEL-363).
- Masked fields: F-MODEL-124 to F-MODEL-126, F-MODEL-338, F-MODEL-433 to F-MODEL-436.
- Remote method calls must be whitelisted: F-MODEL-218, F-MODEL-219.

## Configuration switches

| Setting | Effect | Ids |
|---|---|---|
| System Settings `apply_strict_user_permissions` | Empty links no longer pass user permission filters; mapping checks create permission after mapping | F-MODEL-088, F-MODEL-323 |
| System Settings `rounding_method` | How halves are rounded | F-MODEL-222 |
| Field `precision`, currency precision, `float_precision`, `use_number_format_from_currency` | Numeric precision | F-MODEL-290, F-MODEL-369 |
| Document Naming Settings `default_amend_naming` and per type setting | How amendments are named | F-MODEL-392 |
| User `follow_created_documents`, `document_follow_notify` | Creator auto-follows | F-MODEL-134 |
| DocType `queue_in_background` | Submit and cancel are queued when the scheduler is active | F-MODEL-201, F-MODEL-452 |
| Site `developer_mode` | Allows deleting standard types (removing their code folder) and updates options on type rename | F-MODEL-417, F-MODEL-466, F-MODEL-470 |
| Hook `permission_query_conditions` | Extra row restrictions | F-MODEL-089 |
| Hook `filters_config` | Extra filter operators | F-MODEL-076, F-MODEL-099 |
| Hooks `override_doctype_class`, `extend_doctype_class` | Replace or extend controllers | F-MODEL-107, F-MODEL-108 |
| Hook `override_doctype_dashboards` | Changes dashboard data | F-MODEL-364 |
| Hook `ignore_links_on_delete` | Types whose links never block deletion | F-MODEL-478, F-MODEL-484 |

## Scheduled and background work

| When | Work | Ids |
|---|---|---|
| Every 15 minutes | Apply buffered link popularity counts | F-MODEL-432 (sampling and buffer: F-MODEL-031, F-MODEL-430, F-MODEL-431) |
| Hourly maintenance (and Kanban changes) | Persist cached user list settings | F-MODEL-444 |
| On demand | Queued document actions | F-MODEL-144, F-MODEL-145, F-MODEL-299 |
| After commit | Deleted-document cleanup; deferred cache clearing | F-MODEL-311, F-MODEL-496 to F-MODEL-498 |
| After the response | Seen marks, view logs, error logs | F-MODEL-225 to F-MODEL-228 |

## Callable methods

| Method | Purpose | Ids |
|---|---|---|
| `Document.save`, `submit`, `cancel`, `discard`, `rename` | Lifecycle from client or server | F-MODEL-146, F-MODEL-200, F-MODEL-202, F-MODEL-203 |
| `frappe.desk.form.save.savedocs`, `cancel`, `discard` | Desk form actions | F-MODEL-201, F-MODEL-202 |
| `frappe.model.document.unlock_document` | Force unlock | F-MODEL-143, F-MODEL-303 |
| `run_doc_method` and REST document methods | Run a whitelisted controller method | F-MODEL-218, F-MODEL-219 |
| `Document.add_comment` | Add a comment | F-MODEL-224 |
| `frappe.model.mapper.make_mapped_doc`, `map_docs` | Mapping | F-MODEL-320, F-MODEL-321 |
| `frappe.model.rename_doc.update_document_title` | Change title or name | F-MODEL-399 to F-MODEL-401 |
| `frappe.model.utils.user_settings.get`, `save` | Saved list settings | F-MODEL-442, F-MODEL-443 |
| `frappe.model.workflow.get_transitions`, `apply_workflow`, `can_cancel_document` | Workflow actions | F-MODEL-447, F-MODEL-449, F-MODEL-453 |
| `frappe.model.workflow.bulk_workflow_approval`, `get_common_transition_actions` | Bulk workflow | F-MODEL-457, F-MODEL-459 |

## Smaller document services

Display and title templates (F-MODEL-155, F-MODEL-156), previous values (F-MODEL-123, F-MODEL-152, F-MODEL-214, F-MODEL-295), child row handling and in-memory filtering (F-MODEL-237 to F-MODEL-246, F-MODEL-258, F-MODEL-297), serialisation (F-MODEL-020, F-MODEL-109, F-MODEL-236, F-MODEL-257), comments, share keys, likes, assignments, tags and on-load data (F-MODEL-223, F-MODEL-229 to F-MODEL-234, F-MODEL-298), print and formatting (F-MODEL-291 to F-MODEL-293), child inserts in bulk (F-MODEL-021, F-MODEL-022), dynamic link discovery (F-MODEL-030, F-MODEL-316 to F-MODEL-319), standard field labels and definitions (F-MODEL-009, F-MODEL-010, F-MODEL-370), optional columns (F-MODEL-008), client script includes (F-MODEL-035, F-MODEL-426), fetch on link choice (F-MODEL-427), type flags and dispatch (F-MODEL-103, F-MODEL-428, F-MODEL-429) and schema trimming (F-MODEL-371).

## Metadata

Definitions are built from the stored type, then custom fields, property overrides, field order, custom permissions, links and actions are layered on (F-MODEL-333 to F-MODEL-335, F-MODEL-350 to F-MODEL-358). Custom permission rows replace the standard list entirely (F-MODEL-358). Field selectors and lookups are F-MODEL-336, F-MODEL-337, F-MODEL-340 to F-MODEL-349, F-MODEL-367. Dashboard data is F-MODEL-364, F-MODEL-365 and F-MODEL-413; templates and tree detection F-MODEL-366.

## India-specific behaviour

None. No rule in this package is specific to India.

## Reports

This package defines no reports.

## Porting notes

- A request is one database transaction. Several refusals happen after writes and rely on rollback: the amendment source check (F-MODEL-133), the cancel link check (F-MODEL-215) and delete link checks after trash hooks (F-MODEL-475).
- Some effects are not undone by rollback: controller folder deletion (F-MODEL-470) and explicit commits around column drops (F-MODEL-037).
- Concurrency rests on row locks and the `modified` comparison (F-MODEL-180, F-MODEL-471). Series counters are locked until commit, so naming serialises (F-MODEL-388).
- Document locks are files on one server and are race prone; use a shared atomic lock (F-MODEL-141). A queued action runs after its lock is released (F-MODEL-145).
- Link usage counts can be lost between reading and deleting the buffer (F-MODEL-432). Deferred inserts can be lost with the cache (F-MODEL-235). A failed cleanup job leaves dangling references (F-MODEL-496).
- The dynamic link type list is cached for 12 hours, so raw writes can hide a blocker (F-MODEL-318, F-MODEL-483).
- Child rows removed on save, discards, `db_set` and bulk inserts bypass events and validation (F-MODEL-149, F-MODEL-202, F-MODEL-212, F-MODEL-300).
- Series date parts use the current time, not the posting date, unless an application parser does otherwise (F-MODEL-386).
- Do not port the deprecated query builder as the list API (F-MODEL-053). Permission logic is duplicated in the newer builder and both must agree (F-MODEL-038).
- Other deprecations: the old base initialiser (F-MODEL-114).
- Batch and size figures: link values are read in batches of 1000 (F-MODEL-191).

## Open questions

- Whether the newer query builder behaves identically to the deprecated one in every respect (F-MODEL-053, F-MODEL-058).
- List row alias detection appears to miss an upper case alias keyword (F-MODEL-059). The between test is a substring test, and between on other field types was not traced to SQL (F-MODEL-081).
- The file relinking helper `relink_files` was not examined (F-MODEL-135).
- No caller was found for the database set-once check (F-MODEL-279).
- A reload delete whose definition cannot be loaded might fail at cache clearing (F-MODEL-467).
- Type deletion does not call `after_delete` although the class defines it (F-MODEL-469).
- Behaviour of the dynamic link check on a single type with no stored status (F-MODEL-485).
- Applications can register their own naming series tokens which override the built-in ones; those parsers belong to other packages (F-MODEL-386).
