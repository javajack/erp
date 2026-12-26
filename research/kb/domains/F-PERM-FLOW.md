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

No document type in this package is submittable or a tree, and the package posts to no ledger. Applying a workflow transition itself lives outside the package files; this chapter covers only what is stated by its rules (see Open questions).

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
| Auto Repeat | Disabled when switched off; else Completed when the end date is before today; else Active. A generation failure sets disabled without changing status. An ended rule is marked Completed after processing. | F-PERM-FLOW-201, F-PERM-FLOW-208, F-PERM-FLOW-217 |
| Assignment (ToDo) | Open when created; Cancelled when a rule unassigns or reassigns; Closed when the close condition holds; reopened when it no longer does. | F-PERM-FLOW-171 to F-PERM-FLOW-175, F-PERM-FLOW-183 to F-PERM-FLOW-185 |
| Workflow Action | Open for the current state, then Completed with user, role and time. Deleted with its document. | F-PERM-FLOW-536, F-PERM-FLOW-543, F-PERM-FLOW-544, F-PERM-FLOW-547, F-PERM-FLOW-551 |
| Submission Queue | Queued, then Finished or Failed. | F-PERM-FLOW-276, F-PERM-FLOW-281 |
| Deleted Document | Not restored, then restored once. | F-PERM-FLOW-226 to F-PERM-FLOW-228 |
| Workflow definition | At most one active workflow per type; a state maps to document status 0, 1 or 2. | F-PERM-FLOW-052, F-PERM-FLOW-530, F-PERM-FLOW-531 |

## Main flows

### Checking a permission

1. Administrator is always allowed; the share right is refused when document sharing is disabled; child tables are checked through their parent F-PERM-FLOW-342, F-PERM-FLOW-374, F-PERM-FLOW-375.
2. With a document, the document rules are evaluated; without one, the type rules F-PERM-FLOW-343, F-PERM-FLOW-344.
3. Controller hooks can only deny F-PERM-FLOW-356. Role rules at level 0 are combined, any grant wins F-PERM-FLOW-349, F-PERM-FLOW-357, F-PERM-FLOW-360.
4. Owner-only grants apply only to the owner F-PERM-FLOW-347, F-PERM-FLOW-350.
5. User permissions may remove access F-PERM-FLOW-348, F-PERM-FLOW-352 to F-PERM-FLOW-355.
6. A share can still grant the right, even over a denial F-PERM-FLOW-345. A refused select is retried as read F-PERM-FLOW-346.
7. Reasons for a refusal are shown to the session user F-PERM-FLOW-340, F-PERM-FLOW-341.

### Restricting a user to records

1. A System Manager adds permissions singly or in bulk F-PERM-FLOW-084 to F-PERM-FLOW-088, F-PERM-FLOW-302 to F-PERM-FLOW-307. Programmatic helpers add and remove them F-PERM-FLOW-362, F-PERM-FLOW-363.
2. Duplicates and second defaults are refused F-PERM-FLOW-288 to F-PERM-FLOW-291, F-PERM-FLOW-296.
3. The effective list per user is cached and includes tree descendants unless hidden F-PERM-FLOW-294, F-PERM-FLOW-295.
4. It also drives defaults F-PERM-FLOW-324 to F-PERM-FLOW-328, F-PERM-FLOW-373.

### Sharing

1. The sharer needs the share right and may not give more than they hold F-PERM-FLOW-232, F-PERM-FLOW-380, F-PERM-FLOW-390.
2. The share is created or updated; read is implied F-PERM-FLOW-230, F-PERM-FLOW-231, F-PERM-FLOW-234, F-PERM-FLOW-379, F-PERM-FLOW-381.
3. A comment is added, the user is notified and may start following F-PERM-FLOW-235, F-PERM-FLOW-382, F-PERM-FLOW-383.
4. Changing or removing rights F-PERM-FLOW-236, F-PERM-FLOW-384 to F-PERM-FLOW-386. Listing shares F-PERM-FLOW-387 to F-PERM-FLOW-389.

### Automatic assignment

1. After a document is saved, cancelled or updated after submission the engine runs, except in setup contexts and for log types F-PERM-FLOW-169, F-PERM-FLOW-170.
2. Existing assignments are removed only when an unassign condition succeeds; if none does, no new assignment is made F-PERM-FLOW-171, F-PERM-FLOW-172.
3. Rules are tried in descending priority; the first whose assign condition is true and whose weekday applies assigns F-PERM-FLOW-173, F-PERM-FLOW-174, F-PERM-FLOW-181, F-PERM-FLOW-182.
4. The assignee is chosen by the method (see Calculations) and a ToDo is created F-PERM-FLOW-175 to F-PERM-FLOW-180.
5. Close conditions then close or reopen assignments F-PERM-FLOW-183 to F-PERM-FLOW-185.
6. The due date follows its source field F-PERM-FLOW-186. The list action applies rules in bulk F-PERM-FLOW-187. F-PERM-FLOW-188 lists types with enabled rules.

### Recurring documents

1. Saving validates type, permission, submit option, dates, recipients and weekdays, then links the source record F-PERM-FLOW-189 to F-PERM-FLOW-201. Creating from a document is F-PERM-FLOW-218.
2. The daily job queues due rules F-PERM-FLOW-215, F-PERM-FLOW-216.
3. A rule generates only when its next date is today, then moves the date forward F-PERM-FLOW-217.
4. The source is copied, adjusted, inserted, assigned and optionally submitted F-PERM-FLOW-207, F-PERM-FLOW-209 to F-PERM-FLOW-212.
5. A notification with a PDF is sent F-PERM-FLOW-213. Any failure disables the rule and emails administrators F-PERM-FLOW-208.
6. Deleting or completing a rule releases the source record F-PERM-FLOW-191, F-PERM-FLOW-193. Repointing bypasses validation F-PERM-FLOW-220.

### Workflow and approvals

1. Saving a workflow deactivates others for the type, checks states and transitions, creates the state field and fills empty states F-PERM-FLOW-527 to F-PERM-FLOW-531.
2. After document events the engine completes the previous action and opens one for the new state F-PERM-FLOW-536, F-PERM-FLOW-543 to F-PERM-FLOW-545, F-PERM-FLOW-547, F-PERM-FLOW-550 to F-PERM-FLOW-552.
3. Approvers are emailed signed links when enabled F-PERM-FLOW-537, F-PERM-FLOW-546, F-PERM-FLOW-548, F-PERM-FLOW-549, F-PERM-FLOW-553, F-PERM-FLOW-554.
4. A link opens a confirmation page or an expiry page; confirming applies the transition as the logged-in user F-PERM-FLOW-538 to F-PERM-FLOW-542.

### Naming

1. A document without a name is offered to enabled naming rules by priority; the first whose conditions all match names it F-PERM-FLOW-242, F-PERM-FLOW-243.
2. Series lists are maintained per type, with format and clash checks F-PERM-FLOW-244 to F-PERM-FLOW-253.
3. A counter can be reset, with an audit record F-PERM-FLOW-254, F-PERM-FLOW-256, F-PERM-FLOW-257. Names can be previewed F-PERM-FLOW-258, F-PERM-FLOW-259.

### Versions, deletion and restore

1. A version is recorded for tracked types F-PERM-FLOW-308 to F-PERM-FLOW-313, holding field and child row differences F-PERM-FLOW-315 to F-PERM-FLOW-320.
2. Long texts get a side-by-side view F-PERM-FLOW-314, F-PERM-FLOW-321, F-PERM-FLOW-322.
3. A deleted record can be restored; a cancelled one returns as a draft F-PERM-FLOW-226 to F-PERM-FLOW-229.

### Queued submission

1. Desk submit or cancel is queued when the type asks for it and the scheduler is active F-PERM-FLOW-285.
2. One queued record per document; the document is locked while queued F-PERM-FLOW-273, F-PERM-FLOW-274, F-PERM-FLOW-276 to F-PERM-FLOW-280, F-PERM-FLOW-284.
3. The job runs the action, stores the result and notifies the requester F-PERM-FLOW-281, F-PERM-FLOW-282. A queued record can be unlocked by hand F-PERM-FLOW-283; its latest state can be read F-PERM-FLOW-286, F-PERM-FLOW-287.

### Trees

1. On save the parent is validated, left and right numbers are inserted or moved, and leaf rules checked F-PERM-FLOW-505 to F-PERM-FLOW-508, F-PERM-FLOW-516, F-PERM-FLOW-517, F-PERM-FLOW-523.
2. Deletion is refused when children exist F-PERM-FLOW-518, F-PERM-FLOW-519. Whole branches can be removed directly F-PERM-FLOW-513.
3. Rename and merge keep the tree consistent F-PERM-FLOW-520, F-PERM-FLOW-521. Rebuilding renumbers everything F-PERM-FLOW-509 to F-PERM-FLOW-511.

## Calculations

### Assignment and recurrence

| Calculation | Behaviour | Rules |
|---|---|---|
| Round robin | User after the last assigned one, wrapping to the first | F-PERM-FLOW-177 |
| Load balancing | Fewest open ToDos for the type; ties go to the first listed | F-PERM-FLOW-178 |
| Field based | User named in a field, or matched by email | F-PERM-FLOW-179 |
| Weighted | Locked counter modulo total weight selects the user; counter then increases | F-PERM-FLOW-180 |
| Month-based next date | Step of 1, 3, 6 or 12 months counted from the start date, day shortened to month length | F-PERM-FLOW-135, F-PERM-FLOW-203 |
| Day-based next date | Daily 1, weekly by offset, fortnightly 14 days | F-PERM-FLOW-204, F-PERM-FLOW-206 |
| Rolling forward | Past results advance to today or later, limited by the end date | F-PERM-FLOW-192, F-PERM-FLOW-202, F-PERM-FLOW-205 |
| Service period | Period n counted from the reference period so month ends do not drift | F-PERM-FLOW-211, F-PERM-FLOW-212 |

### Dates and times

| Topic | Rules |
|---|---|
| Formats, accepted duration text, weekday numbering, named timespans | F-PERM-FLOW-129, F-PERM-FLOW-130, F-PERM-FLOW-132, F-PERM-FLOW-133 |
| Converting to date, datetime, duration, time of day, text | F-PERM-FLOW-392 to F-PERM-FLOW-396, F-PERM-FLOW-413 to F-PERM-FLOW-415, F-PERM-FLOW-487 |
| Adding periods, differences in days, months and moments | F-PERM-FLOW-397 to F-PERM-FLOW-402 |
| System time zone (Asia/Kolkata when unset), UTC conversion, now and today | F-PERM-FLOW-403, F-PERM-FLOW-405, F-PERM-FLOW-406 |
| Month, quarter, year and week boundaries | F-PERM-FLOW-391, F-PERM-FLOW-408 to F-PERM-FLOW-412 |
| Relative ranges such as last month or next quarter | F-PERM-FLOW-426, F-PERM-FLOW-427 |
| Weekday and month names | F-PERM-FLOW-423 to F-PERM-FLOW-425 |
| Display formatting and relative time | F-PERM-FLOW-416 to F-PERM-FLOW-420, F-PERM-FLOW-428, F-PERM-FLOW-460, F-PERM-FLOW-493, F-PERM-FLOW-494 |
| Duration text to seconds | F-PERM-FLOW-421, F-PERM-FLOW-422 |
| Timestamps and remaining time | F-PERM-FLOW-404 |

### Numbers, money and rounding

- Decimal conversion removes commas, returns 0.0 on failure and rounds only when a precision is given F-PERM-FLOW-433. Whole-number conversion cuts toward zero F-PERM-FLOW-434. Result type declarations F-PERM-FLOW-398, F-PERM-FLOW-432.
- Rounding method: the argument, else the system setting rounding_method, else legacy bankers F-PERM-FLOW-438. The three methods differ at exact halves F-PERM-FLOW-439 to F-PERM-FLOW-441.
- Floor, ceiling, remainder and safe division F-PERM-FLOW-435, F-PERM-FLOW-442, F-PERM-FLOW-443. A zero remainder divisor fails; a zero division divisor gives 0.
- Rounding to the smallest currency fraction: only a remainder above half rounds up F-PERM-FLOW-444.
- Money display precision, grouping and symbol F-PERM-FLOW-446 to F-PERM-FLOW-448. Amount and number in words F-PERM-FLOW-450 to F-PERM-FLOW-452.
- Type casting differs between two helpers: the deprecated one reads an empty date as today, the other as the first day of year 1 F-PERM-FLOW-430, F-PERM-FLOW-431.

### Filters evaluated in memory

Operators, pattern matching, set and not set, ranges, casting and filter parsing: F-PERM-FLOW-134, F-PERM-FLOW-470 to F-PERM-FLOW-478. An unknown comparison is false.

### Text, links, images and other helpers

| Topic | Rules |
|---|---|
| Recognised markup and links | F-PERM-FLOW-131, F-PERM-FLOW-453, F-PERM-FLOW-459, F-PERM-FLOW-483, F-PERM-FLOW-492 |
| Outgoing address guard, thumbnails, base64 files | F-PERM-FLOW-454 to F-PERM-FLOW-458 |
| Site addresses and links to forms, lists, reports | F-PERM-FLOW-463 to F-PERM-FLOW-469, F-PERM-FLOW-479, F-PERM-FLOW-480, F-PERM-FLOW-497 |
| Campaign tracking | F-PERM-FLOW-501 to F-PERM-FLOW-503 |
| Lists, strings, sets, hashes, JSON, byte conversion | F-PERM-FLOW-407, F-PERM-FLOW-429, F-PERM-FLOW-436, F-PERM-FLOW-437, F-PERM-FLOW-445, F-PERM-FLOW-461, F-PERM-FLOW-462, F-PERM-FLOW-481, F-PERM-FLOW-482, F-PERM-FLOW-484 to F-PERM-FLOW-486, F-PERM-FLOW-488, F-PERM-FLOW-489, F-PERM-FLOW-498, F-PERM-FLOW-500 |
| Deprecated attribute, avatar, job names, tracking pixel, fake data, linked record expansion | F-PERM-FLOW-449, F-PERM-FLOW-490, F-PERM-FLOW-495, F-PERM-FLOW-496, F-PERM-FLOW-499, F-PERM-FLOW-504 |
| Code field validation | F-PERM-FLOW-491 |

### Trees

Insert, move, renumber and remove arithmetic F-PERM-FLOW-507, F-PERM-FLOW-508, F-PERM-FLOW-510, F-PERM-FLOW-511, F-PERM-FLOW-513; navigation, roots, ancestors and descendants F-PERM-FLOW-524 to F-PERM-FLOW-526.

## Ledger postings

This package makes no general, stock, payment, tax, leave or loan ledger postings. The data writes it makes instead are series counters and property setters F-PERM-FLOW-250, F-PERM-FLOW-256.

| Ledger | Debit | Credit | Amount | Reversal |
|---|---|---|---|---|
| none | none | none | none | none |

## Validations by document

### Assignment Rule
ToDo cannot be the target, weekdays must be unique, and saving clears cached rule lists F-PERM-FLOW-061, F-PERM-FLOW-166 to F-PERM-FLOW-168. A failing condition shows a warning and counts as false F-PERM-FLOW-181.

### Auto Repeat
Type must allow auto repeat, write access on the source, submittable type for submit on creation, end date not before start and not today, valid recipients, unique weekdays, one rule per source record, valid templates F-PERM-FLOW-065, F-PERM-FLOW-189, F-PERM-FLOW-194 to F-PERM-FLOW-200. A past start date becomes today on insert F-PERM-FLOW-190.

### DocShare
A user or everyone, share right held, submit only on submittable types, then the target type's own validate_share method F-PERM-FLOW-230 to F-PERM-FLOW-234.

### Document Naming Rule and Settings
Condition fields must exist; no duplicate enabled rule with the same priority and conditions F-PERM-FLOW-074, F-PERM-FLOW-238, F-PERM-FLOW-240, F-PERM-FLOW-241. Series text required, unique across types and well formed F-PERM-FLOW-249, F-PERM-FLOW-251, F-PERM-FLOW-252.

### User Permission
No duplicates; one default per type and scope F-PERM-FLOW-288 to F-PERM-FLOW-292. Form and dialog checks F-PERM-FLOW-081, F-PERM-FLOW-082, F-PERM-FLOW-088.

### Role
Standard roles cannot be renamed or disabled; disabling removes all assignments; home page must be valid; Guest never gets desk access F-PERM-FLOW-123, F-PERM-FLOW-260 to F-PERM-FLOW-265. Changing desk access recalculates user types F-PERM-FLOW-266, F-PERM-FLOW-267.

### Workflow
Active workflows need states and transitions (browser only) F-PERM-FLOW-094. Document status paths are restricted F-PERM-FLOW-530. The form warns about states still in use and asks about changed status F-PERM-FLOW-095, F-PERM-FLOW-096.

### Trees
No moves under own descendants, parent must be a group, root and child deletion rules, merge only like with like, single root where the controller asks F-PERM-FLOW-128, F-PERM-FLOW-512, F-PERM-FLOW-517 to F-PERM-FLOW-523.

### Errors and HTTP statuses
Business refusals answer 417, authentication 401, permission 403, missing 404, conflicts 409, rate limits 429, unavailability 503; some errors are not logged F-PERM-FLOW-124 to F-PERM-FLOW-128, F-PERM-FLOW-338, F-PERM-FLOW-339, F-PERM-FLOW-378. A missing-record error for a type the user cannot read is turned into a permission error F-PERM-FLOW-377, F-PERM-FLOW-378.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| System Settings disable_document_sharing | Refuses the share right; assignment to users without access is refused instead of shared | F-PERM-FLOW-175, F-PERM-FLOW-342 |
| System Settings apply_strict_user_permissions | Empty link values are restricted too | F-PERM-FLOW-352, F-PERM-FLOW-354 |
| System Settings rounding_method | Default rounding method | F-PERM-FLOW-438 |
| System Settings time_zone | System clock zone; Asia/Kolkata when unset | F-PERM-FLOW-403 |
| System Settings submission_queue_timeout | Job timeout, 600 seconds when unset | F-PERM-FLOW-278 |
| First day of the week (locale) | Week boundaries | F-PERM-FLOW-391, F-PERM-FLOW-411 |
| Default currency_precision; Currency smallest_currency_fraction_value | Money precision and rounding | F-PERM-FLOW-444, F-PERM-FLOW-446, F-PERM-FLOW-447 |
| Global default hide_currency_symbol | Omits the currency symbol | F-PERM-FLOW-448 |
| Log Settings retention days | Purge of queue records and, if registered, deleted documents | F-PERM-FLOW-225, F-PERM-FLOW-275 |
| Print Settings Allow Print for Draft | Mentioned when a recurring PDF cannot be attached | F-PERM-FLOW-213 |
| Site configuration host_name, ssl_certificate; Website Settings subdomain | Site address | F-PERM-FLOW-463, F-PERM-FLOW-464 |
| Workflow is_active, override_status, send_email_alert, enable_action_confirmation; state send_email | Workflow behaviour and emails | F-PERM-FLOW-043, F-PERM-FLOW-531, F-PERM-FLOW-537 |
| Type queue_in_background | Queue desk submit and cancel | F-PERM-FLOW-285 |
| Type allow_auto_repeat | Permits auto repeat | F-PERM-FLOW-194, F-PERM-FLOW-219 |
| Assignment Rule and Document Naming Rule disabled, priority | Selection and order | F-PERM-FLOW-170, F-PERM-FLOW-242 |

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Queue due auto repeats on the long queue | Daily maintenance | F-PERM-FLOW-215 to F-PERM-FLOW-217 |
| Purge submission queue records and deleted documents | Log clean-up | F-PERM-FLOW-225, F-PERM-FLOW-275 |
| Assignment and due-date hooks | Document events, synchronous | F-PERM-FLOW-169, F-PERM-FLOW-186 |
| Workflow action refresh | Document events | F-PERM-FLOW-536 |
| Approval emails | Short queue after commit | F-PERM-FLOW-537, F-PERM-FLOW-548 |
| Queued submit or cancel | Background job after commit | F-PERM-FLOW-278, F-PERM-FLOW-281 |
| Bulk assignment over 5 names | Background jobs | F-PERM-FLOW-187 |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| bulk_apply | Apply assignment rules to many documents | F-PERM-FLOW-187 |
| get_auto_repeat_schedule | Preview occurrences | F-PERM-FLOW-067, F-PERM-FLOW-202 |
| fetch_linked_contacts | Fill recipients | F-PERM-FLOW-214 |
| make_auto_repeat | Create a rule from a document | F-PERM-FLOW-218 |
| get_auto_repeat_doctypes | Picker of types | F-PERM-FLOW-219 |
| update_reference | Repoint a rule | F-PERM-FLOW-220 |
| generate_message_preview | Preview the notification | F-PERM-FLOW-221 |
| restore, bulk_restore | Restore deleted documents | F-PERM-FLOW-226 to F-PERM-FLOW-229 |
| get_transactions_and_prefixes, get_options, update_series | Series lists | F-PERM-FLOW-244, F-PERM-FLOW-248, F-PERM-FLOW-253 |
| get_current, update_series_start, preview_series | Counters and previews | F-PERM-FLOW-254, F-PERM-FLOW-256, F-PERM-FLOW-258 |
| update_amendment_rule | Amendment naming | F-PERM-FLOW-255 |
| replicate_role, role_query | Copy a role; role picker | F-PERM-FLOW-268, F-PERM-FLOW-272 |
| unlock_doc, get_latest_submissions | Queue control | F-PERM-FLOW-283, F-PERM-FLOW-286 |
| get_current_user_permissions, get_applicable_for_doctype_list, check_applicable_doc_perm | Read restrictions | F-PERM-FLOW-293, F-PERM-FLOW-297, F-PERM-FLOW-299 |
| add_user_permissions, clear_user_permissions, get_user_permission_list | Manage restrictions | F-PERM-FLOW-300 to F-PERM-FLOW-303 |
| add, set_permission, get_users (share) | Sharing | F-PERM-FLOW-379, F-PERM-FLOW-385, F-PERM-FLOW-387 |
| rebuild_tree_for_doctype | Renumber a tree | F-PERM-FLOW-509 |
| get_workflow_state_count, get_workflow_methods | Workflow form support | F-PERM-FLOW-532, F-PERM-FLOW-533 |
| apply_action, confirm_action | Email approval links | F-PERM-FLOW-538, F-PERM-FLOW-539 |

Permission management helpers used by the permission screens and other code: F-PERM-FLOW-364 to F-PERM-FLOW-372, F-PERM-FLOW-376. Other role and type queries: F-PERM-FLOW-269 to F-PERM-FLOW-271, F-PERM-FLOW-358, F-PERM-FLOW-359, F-PERM-FLOW-361, F-PERM-FLOW-370.

## Defaults

User and global defaults are stored as key and value rows, merged with user values over global ones, cached, and filtered by user permissions F-PERM-FLOW-323 to F-PERM-FLOW-337, F-PERM-FLOW-329, F-PERM-FLOW-351.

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
| Workflow | Pickers, checks, orphaned states, lists, builder | F-PERM-FLOW-091 to F-PERM-FLOW-104 |
| Role | Tabs, users, permission grid, access lists, replicate | F-PERM-FLOW-105 to F-PERM-FLOW-120 |

Shared standard lists: rights and automatic roles F-PERM-FLOW-121, F-PERM-FLOW-122; value-less field types in versions F-PERM-FLOW-136; activity feed exclusions F-PERM-FLOW-137; permission log and cache handling F-PERM-FLOW-222 to F-PERM-FLOW-224; share indexes F-PERM-FLOW-237; status colours F-PERM-FLOW-165.

## India-specific behaviour

- Money grouping with the format #,##,###.## uses three digits and then groups of two F-PERM-FLOW-448.
- Amounts in words default to INR and use lakh grouping for that format; whole numbers use Indian English when millions are not wanted F-PERM-FLOW-450 to F-PERM-FLOW-452.
- The system time zone falls back to Asia/Kolkata F-PERM-FLOW-403.

## Reports

The package defines no reports. The User Permission form links to the Permitted Documents For User report, which belongs elsewhere F-PERM-FLOW-083. Report links are built by F-PERM-FLOW-468.

## Porting notes

**Framework assumptions**
- Event hooks run inside the saving transaction F-PERM-FLOW-169. Editing a record from the role screen relies on the modified-timestamp check F-PERM-FLOW-112.
- Permission, rule and default caches must be invalidated on change F-PERM-FLOW-168, F-PERM-FLOW-222, F-PERM-FLOW-239, F-PERM-FLOW-289, F-PERM-FLOW-337.
- A permission hook that returns nothing denies access F-PERM-FLOW-356.

**Concurrency**
- Row locks serialise round robin and weighted assignment and default writes; a default key with no row yet cannot be locked F-PERM-FLOW-177, F-PERM-FLOW-180, F-PERM-FLOW-333.
- Queued submission uses lock files, not database locks; unlocking may release another action's lock F-PERM-FLOW-279, F-PERM-FLOW-283.
- Bulk restore commits per entry F-PERM-FLOW-229.

**Hazards**
- Lowering a series counter leads to name collisions F-PERM-FLOW-256.
- Direct deletes skip document events, and some do not clear the permission cache F-PERM-FLOW-300, F-PERM-FLOW-303, F-PERM-FLOW-513.
- A share can override a denial from user permissions or controller rules F-PERM-FLOW-345.
- The assignment reader looks at no more than 5 ToDos, which can hide the assigning rule F-PERM-FLOW-171.
- Past next schedule dates are neither generated nor advanced by the daily job F-PERM-FLOW-217.
- The queued document is loaded again on each access F-PERM-FLOW-274. Running a mail notification switches the session user F-PERM-FLOW-213.

## Open questions

- Transition application (who may transition, self approval, field updates, tasks) is in code outside the package files and is not described here.
- The mandatory expression on Document Naming Rule prefix fields refers to naming_by, which the definition lacks.
- Whether the second removal handler on the workflow form ever fires F-PERM-FLOW-098.
- No framework caller was found for get_assignment_rules F-PERM-FLOW-188.
- Deleted Document is not in the default log retention list F-PERM-FLOW-225.
- Omission of send_email_to_creator from the transition query removes the owner from approval emails F-PERM-FLOW-546; confirm_action ignores the user in the link F-PERM-FLOW-539.
- The expiry or permission behaviour that the framework applies to remotely called document methods (naming settings, unlock) was not traced F-PERM-FLOW-283.
- Passing a list or tuple to the datetime converter cannot succeed F-PERM-FLOW-394.
- In-memory filtering accepts lowercase timespan, previous and next while the operator table is keyed differently, so they compare as false F-PERM-FLOW-134, F-PERM-FLOW-475.
- A link starting with two slashes counts as a link on this site F-PERM-FLOW-497.
- Dynamic link fields are expanded as if their option were a type F-PERM-FLOW-504.
- Removing a branch with refusal turned off deletes even without permission; no caller was found F-PERM-FLOW-513.
- The default parent field name differs between deletion and update F-PERM-FLOW-505, F-PERM-FLOW-518.
- No tree document types exist inside the framework itself, so tree behaviour is exercised by other applications F-PERM-FLOW-514, F-PERM-FLOW-522.
- The Workflow Action visibility filter and the STANDARD_ROLES usage are described by F-PERM-FLOW-535 and F-PERM-FLOW-260, F-PERM-FLOW-263.
