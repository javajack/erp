# Framework permissions, workflow, numeric helpers, trees and recurrence (F-PERM-FLOW)

## Purpose and scope

This chapter covers the parts of the framework that every business module relies on:

- who may do what (role permissions, user permissions, sharing);
- approval workflows and the pending-action list;
- automatic assignment of documents to users;
- recurring documents (auto repeat);
- document naming rules and series settings;
- version history, deleted-document recovery and queued submission;
- tree structures with left and right numbers;
- defaults, error types, and the shared date, number and text helpers.

No document type in this package is submittable or a tree, and the package posts to no ledger. The routine that applies a workflow transition lives outside the package files; this chapter covers only what its rules state about it (see Open questions).

## Entities

"Table" means a child table row type; "single" means one settings record. None has a submit, cancel or amend cycle. Identity and relation details are in F-PERM-FLOW-138 to F-PERM-FLOW-164.

| Entity | What it represents | Key data and relations | Flags and access | Rules |
|---|---|---|---|---|
| Amended Document Naming Settings | How amended copies of one type are named | document_type (unique), action | table | F-PERM-FLOW-001, F-PERM-FLOW-138 |
| Assignment Rule | Automatic assignment policy for one type | conditions, method, users or weighted_users, assignment_days, due_date_based_on | System Manager only; renameable | F-PERM-FLOW-002 to F-PERM-FLOW-006, F-PERM-FLOW-139 |
| Assignment Rule Day | One weekday of a rule | day | table | F-PERM-FLOW-007, F-PERM-FLOW-140 |
| Assignment Rule User | One user of a rule | user, weight (default 1) | table | F-PERM-FLOW-008, F-PERM-FLOW-141 |
| Auto Repeat | Recurrence schedule for one source record | reference_doctype, reference_document, frequency, dates, recipients, assignees | System Manager, Accounts Manager, Accounts User | F-PERM-FLOW-009 to F-PERM-FLOW-014, F-PERM-FLOW-142 |
| Auto Repeat Day | Weekday for weekly repetition | day | table | F-PERM-FLOW-015, F-PERM-FLOW-143 |
| Auto Repeat User | Assignee of generated documents | user | table | F-PERM-FLOW-016, F-PERM-FLOW-144 |
| Custom DocPerm | Site override of role permissions for a type | parent, role, permlevel, if_owner, right flags | System Manager only | F-PERM-FLOW-017 to F-PERM-FLOW-019, F-PERM-FLOW-145 |
| Deleted Document | Stored copy of a deleted record | deleted_doctype, deleted_name, data, restored | System Manager: read, export, delete | F-PERM-FLOW-025, F-PERM-FLOW-026, F-PERM-FLOW-146 |
| DocPerm | Standard permission row of a type definition | role, permlevel, if_owner, right flags | table | F-PERM-FLOW-020, F-PERM-FLOW-021, F-PERM-FLOW-147 |
| DocShare | One record shared with a user or everyone | share_doctype, share_name, user, everyone, read/write/share/submit | System Manager administers | F-PERM-FLOW-022 to F-PERM-FLOW-024, F-PERM-FLOW-148 |
| Document Naming Rule | Conditional prefix and counter naming | document_type, priority, prefix, prefix_digits, counter | System Manager only | F-PERM-FLOW-027 to F-PERM-FLOW-029, F-PERM-FLOW-149 |
| Document Naming Rule Condition | One field test of a naming rule | field, condition, value | table | F-PERM-FLOW-030, F-PERM-FLOW-150 |
| Document Naming Settings | Series maintenance screen | transaction_type, naming_series_options, prefix, current_value, amendment naming | single; System Manager only | F-PERM-FLOW-031 to F-PERM-FLOW-033, F-PERM-FLOW-151 |
| Role | A permission group | role_name, desk_access, two_factor_auth, disabled, is_custom | System Manager; desk users may select | F-PERM-FLOW-034, F-PERM-FLOW-035, F-PERM-FLOW-152 |
| Submission Queue | One queued submit or cancel | ref_doctype, ref_docname, status, job_id, exception | System Manager reads all, others own | F-PERM-FLOW-036, F-PERM-FLOW-037, F-PERM-FLOW-153 |
| User Permission | Restriction of a user to a record | user, allow, for_value, applicable_for, is_default, hide_descendants | System Manager only | F-PERM-FLOW-038 to F-PERM-FLOW-040, F-PERM-FLOW-154 |
| Version | Change history entry | ref_doctype, docname, data | read by System Manager; delete by Administrator | F-PERM-FLOW-041, F-PERM-FLOW-042, F-PERM-FLOW-155 |
| Workflow | Approval process for one type | states, transitions, workflow_state_field, is_active | System Manager only | F-PERM-FLOW-043 to F-PERM-FLOW-045, F-PERM-FLOW-156 |
| Workflow Action | A pending or completed approval | reference record, status, permitted_roles, completed_by | desk users read and delete, filtered | F-PERM-FLOW-046 to F-PERM-FLOW-048, F-PERM-FLOW-157 |
| Workflow Action Master | Name of an action | workflow_action_name | System Manager only | F-PERM-FLOW-049, F-PERM-FLOW-050, F-PERM-FLOW-158 |
| Workflow Action Permitted Role | Role allowed to act on an action | role | table | F-PERM-FLOW-051, F-PERM-FLOW-159 |
| Workflow Document State | One state of a workflow | state, doc_status, allow_edit, update_field, send_email | table | F-PERM-FLOW-052, F-PERM-FLOW-053, F-PERM-FLOW-160 |
| Workflow State | State name and colour | workflow_state_name, style | System Manager; desk users select | F-PERM-FLOW-054, F-PERM-FLOW-055, F-PERM-FLOW-161 |
| Workflow Transition | One allowed move | state, action, next_state, allowed, condition, allow_self_approval | table | F-PERM-FLOW-056, F-PERM-FLOW-057, F-PERM-FLOW-162 |
| Workflow Transition Task | One follow-up task | task, link, asynchronous, enabled | table | F-PERM-FLOW-058, F-PERM-FLOW-163 |
| Workflow Transition Tasks | Named set of follow-up tasks | tasks | System Manager only | F-PERM-FLOW-059, F-PERM-FLOW-060, F-PERM-FLOW-164 |

## Lifecycle and states

| Object | States and what moves them | Rules |
|---|---|---|
| Auto Repeat | Disabled when switched off; else Completed when the end date is before today; else Active. A generation failure sets disabled without changing status. An ended rule is marked Completed after processing. | F-PERM-FLOW-206, F-PERM-FLOW-213, F-PERM-FLOW-222 |
| Assignment (ToDo) | Open when created; Cancelled when a rule unassigns or reassigns; Closed when the close condition holds; reopened when it no longer does. | F-PERM-FLOW-176 to F-PERM-FLOW-180, F-PERM-FLOW-188 to F-PERM-FLOW-190 |
| Workflow Action | Open for the current state, then Completed with user, role and time (only when the acting user holds a role allowed on a transition into the new state). Deleted with its document while the type has an active workflow. | F-PERM-FLOW-553, F-PERM-FLOW-561, F-PERM-FLOW-562, F-PERM-FLOW-566, F-PERM-FLOW-573 |
| Submission Queue | Queued, then Finished or Failed. | F-PERM-FLOW-280, F-PERM-FLOW-285 |
| Deleted Document | Not restored, then restored once. | F-PERM-FLOW-231, F-PERM-FLOW-232 |
| Workflow definition | At most one active workflow per type; a state maps to document status 0, 1 or 2. | F-PERM-FLOW-052, F-PERM-FLOW-545, F-PERM-FLOW-547 |

## Main flows

### Checking a permission

1. Administrator is always allowed; the share right is refused when document sharing is disabled; child tables are checked through their parent F-PERM-FLOW-346, F-PERM-FLOW-384, F-PERM-FLOW-385.
2. With a document, the document rules are evaluated; without one, the type rules F-PERM-FLOW-347, F-PERM-FLOW-348.
3. Controller hooks can only deny F-PERM-FLOW-362. Role rules at level 0 are combined, any grant wins F-PERM-FLOW-354, F-PERM-FLOW-364, F-PERM-FLOW-367.
4. Owner-only grants apply only to the owner. Once any applicable rule is owner only, the owner-only values overwrite the general ones for every user, so a non-owner also loses the provisional read and select F-PERM-FLOW-351, F-PERM-FLOW-352, F-PERM-FLOW-355.
5. User permissions may remove access. A rejected owner keeps only the owner-only rights (without create); anyone else is left with none. Creating a node in a restricted tree type is tested on the parent and its ancestors F-PERM-FLOW-359. The other checks are F-PERM-FLOW-353, F-PERM-FLOW-357, F-PERM-FLOW-358, F-PERM-FLOW-360, F-PERM-FLOW-361.
6. A share can still grant the right, even over a denial F-PERM-FLOW-349. A refused select is retried as read F-PERM-FLOW-350.
7. Reasons for a refusal are shown only when the check concerns the session user (judged by the `user` keyword argument) F-PERM-FLOW-345, F-PERM-FLOW-363.

### Restricting a user to records

1. A System Manager adds permissions singly or in bulk F-PERM-FLOW-084 to F-PERM-FLOW-088, F-PERM-FLOW-306 to F-PERM-FLOW-311. Programmatic helpers add and remove them F-PERM-FLOW-369, F-PERM-FLOW-370.
2. An entry for a record already covered is not added again by the helper, and the removal helper deletes only one matching record F-PERM-FLOW-369 to F-PERM-FLOW-371. Duplicates and second defaults are refused F-PERM-FLOW-292 to F-PERM-FLOW-295, F-PERM-FLOW-300.
3. The effective list per user is cached and includes tree descendants unless hidden; only the current user's cache is dropped when a record changes F-PERM-FLOW-293, F-PERM-FLOW-299, F-PERM-FLOW-356.
4. It also drives defaults F-PERM-FLOW-328 to F-PERM-FLOW-332, F-PERM-FLOW-383.

### Sharing

1. The sharer needs the share right and may not give more than they hold F-PERM-FLOW-236, F-PERM-FLOW-390, F-PERM-FLOW-402.
2. The target must be visible to the sharer. The share is created or updated (an update overwrites read, write, submit and share with what is passed) and read is implied F-PERM-FLOW-234, F-PERM-FLOW-235, F-PERM-FLOW-238, F-PERM-FLOW-389, F-PERM-FLOW-391.
3. A comment is added, the user is notified and may start following F-PERM-FLOW-239, F-PERM-FLOW-393, F-PERM-FLOW-394.
4. Changing or removing rights F-PERM-FLOW-240, F-PERM-FLOW-395 to F-PERM-FLOW-397. Listing shares F-PERM-FLOW-398 to F-PERM-FLOW-400.

### Automatic assignment

1. After a document is saved, cancelled or updated after submission, or when an incoming communication reopens its parent, the engine runs, except in setup contexts and for log types. Data imports are not skipped by the assignment engine, although the due date follower skips them F-PERM-FLOW-174, F-PERM-FLOW-175.
2. Existing assignments are removed only when an unassign condition succeeds; if none does, no new assignment is made F-PERM-FLOW-176, F-PERM-FLOW-177.
3. Rules are tried in descending priority; the first whose assign condition is true and whose weekday applies assigns F-PERM-FLOW-178, F-PERM-FLOW-179, F-PERM-FLOW-186, F-PERM-FLOW-187.
4. The assignee is chosen by the method (see Calculations) and a ToDo is created F-PERM-FLOW-180 to F-PERM-FLOW-185.
5. Close conditions then close or reopen assignments F-PERM-FLOW-188 to F-PERM-FLOW-190.
6. The due date follows its source field F-PERM-FLOW-191. The list action applies rules in bulk F-PERM-FLOW-192. F-PERM-FLOW-193 lists types with enabled rules.

### Recurring documents

1. Saving validates type, permission, submit option, dates, recipients and weekdays, then links the source record F-PERM-FLOW-194 to F-PERM-FLOW-206. Creating from a document is F-PERM-FLOW-223.
2. The daily job queues due rules F-PERM-FLOW-220, F-PERM-FLOW-221.
3. A rule generates only when its next date is today, then moves the date forward F-PERM-FLOW-222. A run skipped because the owner cannot read the source still moves the date, so that occurrence is lost F-PERM-FLOW-212.
4. The source is copied, adjusted, inserted, assigned and optionally submitted F-PERM-FLOW-212, F-PERM-FLOW-214 to F-PERM-FLOW-217.
5. A notification with a PDF is sent F-PERM-FLOW-218. Any failure disables the rule and emails administrators F-PERM-FLOW-213.
6. Deleting or completing a rule releases the source record F-PERM-FLOW-196, F-PERM-FLOW-198. Repointing bypasses validation F-PERM-FLOW-225.

### Workflow and approvals

1. Saving an active workflow deactivates the others for the type by a direct update. Every save checks states and transitions, creates the state field if missing and fills empty states, even for an inactive workflow F-PERM-FLOW-542 to F-PERM-FLOW-545, F-PERM-FLOW-547.
2. After document events, and only if no open action exists for the current state, the engine completes a previous action and opens one for the new state F-PERM-FLOW-553, F-PERM-FLOW-561 to F-PERM-FLOW-563, F-PERM-FLOW-566, F-PERM-FLOW-572 to F-PERM-FLOW-574.
3. Approvers (enabled holders of the role, not Administrator, with read access and approval access, the owner removed) are emailed signed links when the workflow and the state row enable it F-PERM-FLOW-565, F-PERM-FLOW-568, F-PERM-FLOW-576; see also F-PERM-FLOW-555, F-PERM-FLOW-564, F-PERM-FLOW-567, F-PERM-FLOW-569, F-PERM-FLOW-575, F-PERM-FLOW-577.
4. A signed link opens a confirmation page, without login, or an expiry page. Confirming needs a logged-in user and applies the named action as that user through the normal transition, from whatever state the document is then in F-PERM-FLOW-570, F-PERM-FLOW-571; see F-PERM-FLOW-556 to F-PERM-FLOW-560.

### Naming

1. A document without a name is offered to enabled naming rules by priority; the first whose conditions all match names it F-PERM-FLOW-246, F-PERM-FLOW-247.
2. Series lists are maintained per type, with format and clash checks F-PERM-FLOW-248 to F-PERM-FLOW-257.
3. A counter can be reset, with an audit record F-PERM-FLOW-258, F-PERM-FLOW-260, F-PERM-FLOW-261. Names can be previewed F-PERM-FLOW-262, F-PERM-FLOW-263.

### Versions, deletion and restore

1. A version is recorded for tracked types F-PERM-FLOW-312 to F-PERM-FLOW-317, holding field and child row differences F-PERM-FLOW-319 to F-PERM-FLOW-324.
2. Long texts get a side-by-side view F-PERM-FLOW-318, F-PERM-FLOW-325, F-PERM-FLOW-326.
3. A System Manager with create and read permission can restore a deleted record; a cancelled one returns as a draft F-PERM-FLOW-231 to F-PERM-FLOW-233.

### Queued submission

1. Desk submit or cancel is queued when the type asks for it and the scheduler is active F-PERM-FLOW-289.
2. One queued record per document; the document is locked while queued F-PERM-FLOW-277, F-PERM-FLOW-278, F-PERM-FLOW-280 to F-PERM-FLOW-284, F-PERM-FLOW-288.
3. The job runs the action, stores the result and notifies the requester F-PERM-FLOW-285, F-PERM-FLOW-286. A queued record can be unlocked by hand F-PERM-FLOW-287; its latest state can be read F-PERM-FLOW-290, F-PERM-FLOW-291.

### Trees

1. On save the parent is validated, left and right numbers are inserted or moved, and leaf rules checked F-PERM-FLOW-519 to F-PERM-FLOW-522, F-PERM-FLOW-530, F-PERM-FLOW-531, F-PERM-FLOW-537.
2. Deletion is refused when children exist F-PERM-FLOW-532, F-PERM-FLOW-533. Whole branches can be removed directly without document hooks, and with throwing switched off even without delete permission F-PERM-FLOW-527. Roots, ancestors and descendants are read from the tree numbers F-PERM-FLOW-539 to F-PERM-FLOW-541.
3. Rename and merge keep the tree consistent F-PERM-FLOW-534, F-PERM-FLOW-535. A System Manager can request a rebuild, which renumbers everything F-PERM-FLOW-523 to F-PERM-FLOW-525.

## Calculations

### Assignment and recurrence

| Calculation | Behaviour | Rules |
|---|---|---|
| Round robin | User after the last assigned one, wrapping to the first | F-PERM-FLOW-182 |
| Load balancing | Fewest open ToDos for the type; ties go to the first listed | F-PERM-FLOW-183 |
| Field based | User named in a field, or matched by email | F-PERM-FLOW-184 |
| Weighted | Locked counter modulo total weight selects the user; counter then increases | F-PERM-FLOW-185 |
| Estimated time remaining | (100 - percent) / percent times elapsed seconds; a percent of 0 fails | F-PERM-FLOW-416 |
| Month-based next date | Step of 1, 3, 6 or 12 months counted from the start date, day shortened to month length | F-PERM-FLOW-135, F-PERM-FLOW-208 |
| Day-based next date | Daily 1, weekly by offset, fortnightly 14 days | F-PERM-FLOW-209, F-PERM-FLOW-211 |
| Rolling forward | Past results advance to today or later, limited by the end date | F-PERM-FLOW-197, F-PERM-FLOW-207, F-PERM-FLOW-210 |
| Service period | Period n counted from the reference period so month ends do not drift | F-PERM-FLOW-216, F-PERM-FLOW-217 |

### Dates and times

| Topic | Rules |
|---|---|
| Formats, accepted duration text, weekday numbering, named timespans | F-PERM-FLOW-129, F-PERM-FLOW-130, F-PERM-FLOW-132, F-PERM-FLOW-133 |
| Converting to date, datetime, duration, time of day, text | F-PERM-FLOW-404 to F-PERM-FLOW-408, F-PERM-FLOW-426 to F-PERM-FLOW-428, F-PERM-FLOW-501 |
| Adding periods, differences in days, months and moments | F-PERM-FLOW-167, F-PERM-FLOW-409 to F-PERM-FLOW-413 |
| System time zone (Asia/Kolkata when unset), UTC conversion, now and today | F-PERM-FLOW-414, F-PERM-FLOW-417, F-PERM-FLOW-418 |
| Month, quarter, year and week boundaries | F-PERM-FLOW-422, F-PERM-FLOW-403, F-PERM-FLOW-420, F-PERM-FLOW-421, F-PERM-FLOW-423 to F-PERM-FLOW-425 |
| Relative ranges such as last month or next quarter | F-PERM-FLOW-441, F-PERM-FLOW-439, F-PERM-FLOW-440 |
| Weekday and month names | F-PERM-FLOW-436 to F-PERM-FLOW-438 |
| Display formatting and relative time | F-PERM-FLOW-429 to F-PERM-FLOW-433, F-PERM-FLOW-442, F-PERM-FLOW-474, F-PERM-FLOW-507, F-PERM-FLOW-508 |
| Duration text to seconds | F-PERM-FLOW-434, F-PERM-FLOW-435 |
| Timestamps and remaining time | F-PERM-FLOW-415 |

### Numbers, money and rounding

- Decimal conversion removes commas, returns 0.0 on failure (except that an unknown rounding method is raised) and rounds only when a precision is given F-PERM-FLOW-446. Whole-number conversion cuts toward zero F-PERM-FLOW-447. Result type declarations F-PERM-FLOW-167, F-PERM-FLOW-168.
- Rounding method: the argument, else the system setting rounding_method, else legacy bankers F-PERM-FLOW-451. The three methods differ at exact halves F-PERM-FLOW-452 to F-PERM-FLOW-454.
- Floor, ceiling, remainder and safe division F-PERM-FLOW-448, F-PERM-FLOW-455, F-PERM-FLOW-456. A zero remainder divisor fails; a zero division divisor gives 0.
- Values read from queries are simplified to text or plain integers F-PERM-FLOW-459.
- Rounding to the smallest currency fraction: only a remainder above half rounds up F-PERM-FLOW-457.
- Money display precision, grouping and symbol F-PERM-FLOW-460 to F-PERM-FLOW-462. Amount and number in words F-PERM-FLOW-464 to F-PERM-FLOW-466.
- Type casting differs between two helpers: the deprecated one, used by document-level casting, reads an empty date as today; the newer one, also used for database reads of single-type values, reads it as the first day of year 1 F-PERM-FLOW-444, F-PERM-FLOW-445.

### Filters evaluated in memory

Operators, pattern matching, set and not set, ranges, casting and filter parsing: F-PERM-FLOW-484 to F-PERM-FLOW-492. An unknown comparison is false.

### Text, links, images and other helpers

| Topic | Rules |
|---|---|
| Recognised markup and links | F-PERM-FLOW-131, F-PERM-FLOW-467, F-PERM-FLOW-473, F-PERM-FLOW-497, F-PERM-FLOW-506 |
| Outgoing address guard, thumbnails, base64 files | F-PERM-FLOW-468 to F-PERM-FLOW-472 |
| Site addresses and links to forms, lists, reports | F-PERM-FLOW-477 to F-PERM-FLOW-483, F-PERM-FLOW-493, F-PERM-FLOW-494, F-PERM-FLOW-511 |
| Campaign tracking | F-PERM-FLOW-515 to F-PERM-FLOW-517 |
| Lists, strings, sets, hashes, JSON, byte conversion | F-PERM-FLOW-419, F-PERM-FLOW-443, F-PERM-FLOW-449, F-PERM-FLOW-450, F-PERM-FLOW-458, F-PERM-FLOW-475, F-PERM-FLOW-476, F-PERM-FLOW-495, F-PERM-FLOW-496, F-PERM-FLOW-498 to F-PERM-FLOW-500, F-PERM-FLOW-502, F-PERM-FLOW-503, F-PERM-FLOW-512, F-PERM-FLOW-514 |
| Deprecated attribute, avatar, job names, tracking pixel, fake data, linked record expansion | F-PERM-FLOW-463, F-PERM-FLOW-504, F-PERM-FLOW-509, F-PERM-FLOW-510, F-PERM-FLOW-513, F-PERM-FLOW-518 |
| Code field validation | F-PERM-FLOW-505 |

### Trees

Insert, move, renumber and remove arithmetic F-PERM-FLOW-521, F-PERM-FLOW-522, F-PERM-FLOW-524, F-PERM-FLOW-525, F-PERM-FLOW-527; navigation, roots, ancestors and descendants F-PERM-FLOW-538 to F-PERM-FLOW-540.

Matching with `like` is case sensitive F-PERM-FLOW-484.

## Ledger postings

This package makes no general, stock, payment, tax, leave or loan ledger postings. Its notable data writes outside the normal save include series counters and property setters F-PERM-FLOW-254, F-PERM-FLOW-260, initial workflow states F-PERM-FLOW-544 and workflow action completion and deletion F-PERM-FLOW-562, F-PERM-FLOW-573.

| Ledger | Debit | Credit | Amount | Reversal |
|---|---|---|---|---|
| none | none | none | none | none |

## Validations by document

### Assignment Rule
ToDo cannot be the target, weekdays must be unique, and saving clears cached rule lists F-PERM-FLOW-061, F-PERM-FLOW-171 to F-PERM-FLOW-173. A failing condition shows a warning and counts as false F-PERM-FLOW-186.

### Auto Repeat
Type must allow auto repeat, write access on the source, submittable type for submit on creation, end date not before start and not today, valid recipients, unique weekdays, one rule per source record, valid templates F-PERM-FLOW-065, F-PERM-FLOW-194, F-PERM-FLOW-199 to F-PERM-FLOW-205. A past start date becomes today on insert F-PERM-FLOW-195.

### DocShare
A user or everyone, share right held, submit only on submittable types, then the target type's own validate_share method F-PERM-FLOW-234 to F-PERM-FLOW-238.

### Document Naming Rule and Settings
A new plain series is refused when its part before the first dot is already used by another type's automatic naming F-PERM-FLOW-255. Condition fields must exist; no duplicate enabled rule with the same priority and conditions F-PERM-FLOW-074, F-PERM-FLOW-242, F-PERM-FLOW-244, F-PERM-FLOW-245. Series text required, unique across types and well formed F-PERM-FLOW-253, F-PERM-FLOW-255, F-PERM-FLOW-256.

### User Permission
No duplicates; one default per type and scope F-PERM-FLOW-292 to F-PERM-FLOW-296. Form and dialog checks F-PERM-FLOW-081, F-PERM-FLOW-082, F-PERM-FLOW-088.

### Role
Standard roles cannot be renamed or disabled; disabling removes all assignments; home page must be valid; Guest never gets desk access F-PERM-FLOW-123, F-PERM-FLOW-264 to F-PERM-FLOW-269. Changing desk access recalculates user types F-PERM-FLOW-270, F-PERM-FLOW-271.

### Workflow
Active workflows need states and transitions (browser only) F-PERM-FLOW-094. Document status paths are restricted F-PERM-FLOW-545. The form warns about states still in use and asks about changed status F-PERM-FLOW-095, F-PERM-FLOW-096.

### Trees
No moves under own descendants, parent must be a group, root and child deletion rules, merge only like with like, single root where the controller asks F-PERM-FLOW-128, F-PERM-FLOW-526, F-PERM-FLOW-531 to F-PERM-FLOW-537.

### Errors and HTTP statuses
Business refusals answer 417, authentication 401, permission 403, missing 404, conflicts 409, rate limits 429, unavailability 503; some errors are not logged F-PERM-FLOW-124 to F-PERM-FLOW-128, F-PERM-FLOW-342, F-PERM-FLOW-343, F-PERM-FLOW-388. A missing-record error for a type the user cannot read is turned into a permission error F-PERM-FLOW-387, F-PERM-FLOW-388.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| System Settings disable_document_sharing | Refuses the share right; assignment to users without access is refused instead of shared | F-PERM-FLOW-180, F-PERM-FLOW-346 |
| System Settings apply_strict_user_permissions (default off) | Empty link values are restricted too; never applied to single types or to some unsaved documents | F-PERM-FLOW-357, F-PERM-FLOW-360 |
| System Settings rounding_method | Default rounding method | F-PERM-FLOW-451 |
| System Settings time_zone | System clock zone; Asia/Kolkata when unset | F-PERM-FLOW-414 |
| System Settings submission_queue_timeout | Job timeout, 600 seconds when unset | F-PERM-FLOW-282 |
| Code fields | A syntax error refuses the save (F-PERM-FLOW-505) | F-PERM-FLOW-505 |
| First day of the week (locale) | Week boundaries | F-PERM-FLOW-403, F-PERM-FLOW-423 |
| Default currency_precision; Currency smallest_currency_fraction_value | Money precision and rounding | F-PERM-FLOW-457, F-PERM-FLOW-460, F-PERM-FLOW-461 |
| Global default hide_currency_symbol | Omits the currency symbol | F-PERM-FLOW-462 |
| Log Settings retention days | Purge of queue records and, if registered, deleted documents | F-PERM-FLOW-230, F-PERM-FLOW-279 |
| Print Settings Allow Print for Draft | Mentioned when a recurring PDF cannot be attached | F-PERM-FLOW-218 |
| Site configuration host_name, ssl_certificate; Website Settings subdomain | Site address | F-PERM-FLOW-477, F-PERM-FLOW-478 |
| Workflow is_active, override_status, send_email_alert, enable_action_confirmation; state send_email | Workflow behaviour and emails | F-PERM-FLOW-043, F-PERM-FLOW-547, F-PERM-FLOW-555 |
| Type queue_in_background | Queue desk submit and cancel | F-PERM-FLOW-289 |
| Type allow_auto_repeat | Permits auto repeat | F-PERM-FLOW-199, F-PERM-FLOW-224 |
| Assignment Rule and Document Naming Rule disabled, priority | Selection and order | F-PERM-FLOW-175, F-PERM-FLOW-246 |

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Queue due auto repeats on the long queue | Daily maintenance | F-PERM-FLOW-220 to F-PERM-FLOW-222 |
| Purge submission queue records and deleted documents | Log clean-up | F-PERM-FLOW-230, F-PERM-FLOW-279 |
| Assignment and due-date hooks | Document events, synchronous | F-PERM-FLOW-174, F-PERM-FLOW-191 |
| Workflow action refresh | Document events | F-PERM-FLOW-553, F-PERM-FLOW-554 |
| Approval emails | Short queue after commit | F-PERM-FLOW-555, F-PERM-FLOW-567 |
| Queued submit or cancel | Background job after commit | F-PERM-FLOW-282, F-PERM-FLOW-285 |
| Bulk assignment over 5 names | Background jobs | F-PERM-FLOW-192 |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| bulk_apply | Apply assignment rules to many documents | F-PERM-FLOW-192 |
| get_auto_repeat_schedule | Preview occurrences | F-PERM-FLOW-067, F-PERM-FLOW-207 |
| fetch_linked_contacts | Fill recipients | F-PERM-FLOW-219 |
| make_auto_repeat | Create a rule from a document | F-PERM-FLOW-223 |
| get_auto_repeat_doctypes | Picker of types | F-PERM-FLOW-224 |
| update_reference | Repoint a rule | F-PERM-FLOW-225 |
| generate_message_preview | Preview the notification | F-PERM-FLOW-226 |
| restore, bulk_restore | Restore deleted documents | F-PERM-FLOW-231 to F-PERM-FLOW-233 |
| get_transactions_and_prefixes, get_options, update_series | Series lists | F-PERM-FLOW-248, F-PERM-FLOW-252, F-PERM-FLOW-257 |
| get_current, update_series_start, preview_series | Counters and previews | F-PERM-FLOW-258, F-PERM-FLOW-260, F-PERM-FLOW-262 |
| update_amendment_rule | Amendment naming | F-PERM-FLOW-259 |
| replicate_role, role_query | Copy a role; role picker | F-PERM-FLOW-272, F-PERM-FLOW-276 |
| unlock_doc, get_latest_submissions | Queue control | F-PERM-FLOW-287, F-PERM-FLOW-290 |
| get_current_user_permissions, get_applicable_for_doctype_list, check_applicable_doc_perm | Read restrictions | F-PERM-FLOW-297, F-PERM-FLOW-301, F-PERM-FLOW-303 |
| add_user_permissions, clear_user_permissions, get_user_permission_list | Manage restrictions | F-PERM-FLOW-304 to F-PERM-FLOW-307 |
| add, set_permission, get_users (share) | Sharing | F-PERM-FLOW-389, F-PERM-FLOW-396, F-PERM-FLOW-398 |
| rebuild_tree_for_doctype | Renumber a tree (System Manager) | F-PERM-FLOW-523 |
| get_workflow_state_count, get_workflow_methods | Workflow form support | F-PERM-FLOW-548, F-PERM-FLOW-549 |
| apply_action, confirm_action | Email approval links | F-PERM-FLOW-556, F-PERM-FLOW-557 |

Permission management helpers used by the permission screens and other code: F-PERM-FLOW-372 to F-PERM-FLOW-374, F-PERM-FLOW-376 to F-PERM-FLOW-381, F-PERM-FLOW-386. Other role and type queries: F-PERM-FLOW-273 to F-PERM-FLOW-275, F-PERM-FLOW-365, F-PERM-FLOW-366, F-PERM-FLOW-368, F-PERM-FLOW-379.

## Defaults

User and global defaults are stored as key and value rows, merged with user values over global ones, cached, and filtered by user permissions F-PERM-FLOW-327 to F-PERM-FLOW-341, F-PERM-FLOW-356.

## Browser behaviour

| Screen | Behaviour | Rules |
|---|---|---|
| Assignment Rule | Field choices, weekday presets, method help | F-PERM-FLOW-061 to F-PERM-FLOW-064 |
| Auto Repeat | Pickers, hints, schedule panel, template fill, preview, list colours | F-PERM-FLOW-065 to F-PERM-FLOW-071 |
| Deleted Document | Restore and bulk restore | F-PERM-FLOW-072, F-PERM-FLOW-073 |
| Naming rule and settings | Counter confirmation, choices, buttons | F-PERM-FLOW-074 to F-PERM-FLOW-079 |
| Submission Queue | Unlock button | F-PERM-FLOW-080 |
| User Permission | Form, bulk dialog, bulk delete | F-PERM-FLOW-081 to F-PERM-FLOW-089 |
| Version | History rendering | F-PERM-FLOW-090 |
| Workflow | Pickers, checks, orphaned states, lists, builder | F-PERM-FLOW-091 to F-PERM-FLOW-101, F-PERM-FLOW-103, F-PERM-FLOW-104, F-PERM-FLOW-549 |
| Role | Tabs, users, permission grid, access lists, permission dialog, replicate | F-PERM-FLOW-105 to F-PERM-FLOW-120, F-PERM-FLOW-169, F-PERM-FLOW-170 |

Shared standard lists: rights and automatic roles F-PERM-FLOW-121, F-PERM-FLOW-122; value-less field types in versions F-PERM-FLOW-136; activity feed exclusions F-PERM-FLOW-137; permission log and cache handling F-PERM-FLOW-227 to F-PERM-FLOW-229; share indexes F-PERM-FLOW-241; status colours F-PERM-FLOW-165.

## India-specific behaviour

- Money grouping with the format #,##,###.## uses three digits and then groups of two F-PERM-FLOW-462.
- Amounts in words default to INR and use lakh grouping for that format; whole numbers use Indian English when millions are not wanted F-PERM-FLOW-464 to F-PERM-FLOW-466.
- The system time zone falls back to Asia/Kolkata F-PERM-FLOW-414.

## Reports

The package defines no reports. The User Permission form links to the Permitted Documents For User report, which belongs elsewhere F-PERM-FLOW-083. Report links are built by F-PERM-FLOW-482.

## Porting notes

**Framework assumptions**
- Event hooks run inside the saving transaction F-PERM-FLOW-174. Editing a record from the role screen relies on the modified-timestamp check F-PERM-FLOW-112.
- Permission, rule and default caches must be invalidated on change F-PERM-FLOW-173, F-PERM-FLOW-227, F-PERM-FLOW-243, F-PERM-FLOW-293, F-PERM-FLOW-341.
- A permission hook that returns nothing denies access F-PERM-FLOW-362.
- The assignment rule cache of a previous target type, and the permission cache of a previous user, are not dropped when those fields change F-PERM-FLOW-173, F-PERM-FLOW-293.

**Concurrency**
- Row locks serialise round robin and weighted assignment and default writes; a default key with no row yet cannot be locked F-PERM-FLOW-182, F-PERM-FLOW-185, F-PERM-FLOW-337.
- Queued submission uses lock files, not database locks; unlocking may release another action's lock F-PERM-FLOW-283, F-PERM-FLOW-287.
- Bulk restore commits per entry F-PERM-FLOW-233.

**Hazards**
- Lowering a series counter leads to name collisions F-PERM-FLOW-260.
- A confirmation link carries no expected state and no expiry, so the action applies from a later state when it is valid there F-PERM-FLOW-557, F-PERM-FLOW-569, F-PERM-FLOW-570.
- Unlocking a queued submission leaves its record Queued, which still blocks a new request F-PERM-FLOW-287.
- Saving default values compares only the first stored row, and deleting defaults with an empty filter widens the deletion F-PERM-FLOW-337, F-PERM-FLOW-339.
- Direct deletes skip document events, and some do not clear the permission cache F-PERM-FLOW-304, F-PERM-FLOW-307, F-PERM-FLOW-527.
- A share can override a denial from user permissions or controller rules F-PERM-FLOW-349.
- The assignment reader looks at no more than 5 ToDos, which can hide the assigning rule F-PERM-FLOW-176.
- Past next schedule dates are neither generated nor advanced by the daily job F-PERM-FLOW-222.
- The queued document is loaded again on each access F-PERM-FLOW-278. Running a mail notification switches the session user F-PERM-FLOW-218.

## Open questions

- The transition routine (field updates, tasks, the full who-may-transition logic) is outside the package files; only the refusals seen through email confirmation are described F-PERM-FLOW-557.
- The mandatory expression on Document Naming Rule prefix fields refers to naming_by, which the definition lacks.
- Whether the second removal handler on the workflow form ever fires F-PERM-FLOW-098.
- No framework caller was found for get_assignment_rules F-PERM-FLOW-193.
- Deleted Document is not in the default log retention list F-PERM-FLOW-230.
- Omission of send_email_to_creator from the transition query removes the owner from approval emails F-PERM-FLOW-564; confirm_action ignores the user in the link F-PERM-FLOW-557.
- The expiry or permission behaviour that the framework applies to remotely called document methods (naming settings, unlock) was not traced F-PERM-FLOW-287.
- Passing a list or tuple to the datetime converter cannot succeed F-PERM-FLOW-406.
- In-memory filtering accepts lowercase timespan, previous and next while the operator table is keyed differently, so they compare as false, or raise when a date field type casts the value first F-PERM-FLOW-489.
- A link starting with two slashes counts as a link on this site F-PERM-FLOW-511.
- Dynamic link fields are expanded as if their option were a type F-PERM-FLOW-518.
- Removing a branch with refusal turned off deletes even without permission; no caller was found F-PERM-FLOW-527.
- The default parent field name differs between deletion and update F-PERM-FLOW-519, F-PERM-FLOW-532.
- No tree document types exist inside the framework itself, so tree behaviour is exercised by other applications F-PERM-FLOW-528, F-PERM-FLOW-536.
- The Workflow Action visibility filter and the STANDARD_ROLES usage are described by F-PERM-FLOW-551 and F-PERM-FLOW-264, F-PERM-FLOW-267.
