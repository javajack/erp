# Support, maintenance, quality and telephony (E-SUPPORT-ETC)

References such as E-SUPPORT-ETC-177 point to rules in `research/kb/rules/E-SUPPORT-ETC.jsonl`. The rule is the authority for exact conditions.

## Purpose and scope

This area covers what a company does after a sale and around its own quality and phone work. It has five parts.

- **Support**: issues (tickets), service level agreements (deadlines in working hours), warranty claims, portal access and support reports.
- **Maintenance**: contract schedules of planned visits, and the visits actually made.
- **Quality management**: goals, reviews, actions, feedback, meetings, non-conformances and a tree of procedures.
- **Telephony**: call logs, caller identification, popups for the people on duty and call summaries.
- **Communication**: media (voice, e-mail, chat) with weekly time slots that say which employee group is on duty.

No rule in the package describes a general ledger, stock, payment or tax posting. No India-specific behaviour was found.

## Entities

"Submittable" means the record has draft, submitted and cancelled states. Field lists are in the rules named in the last column.

| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Call Log | One phone call | id, numbers, status, type, duration, summary | Dynamic links to contacts, customers, leads; receiving employee | No submission; no manual creation | E-SUPPORT-ETC-001 to E-SUPPORT-ETC-005 |
| Communication Medium | A channel such as a phone line | type, catch-all group, disabled, timeslots | Supplier as provider | Plain master | E-SUPPORT-ETC-006 to E-SUPPORT-ETC-008 |
| Communication Medium Timeslot | Who is on duty when | weekday, from, to, employee group | Child of Communication Medium | Child row | E-SUPPORT-ETC-009 to E-SUPPORT-ETC-010 |
| Incoming Call Handling Schedule | Weekly slot for incoming calls | weekday, from, to, agent group | Child of Incoming Call Settings | Child row | E-SUPPORT-ETC-011 to E-SUPPORT-ETC-012 |
| Incoming Call Settings | Routing and greeting setup | routing mode, messages, schedule | Has schedule rows | Plain record | E-SUPPORT-ETC-013 to E-SUPPORT-ETC-015 |
| Issue | Support ticket | subject, raised by, status, priority, type, agreement fields | Customer, lead, contact, project, company, Service Level Agreement | Open, Replied, On Hold, Resolved, Closed | E-SUPPORT-ETC-016 to E-SUPPORT-ETC-022 |
| Issue Priority | Priority level | name, description | Used by issues and agreements | Master | E-SUPPORT-ETC-023 to E-SUPPORT-ETC-025 |
| Issue Type | Grouping of issues | name, description | Used by issues | Master | E-SUPPORT-ETC-026 to E-SUPPORT-ETC-028 |
| Maintenance Schedule | Maintenance contract with planned visits | customer, company, date, item rows, schedule rows | Sales Order, Serial No, visits | Submittable | E-SUPPORT-ETC-029 to E-SUPPORT-ETC-033 |
| Maintenance Schedule Detail | One planned visit | item, date, sales person, serial text, completion, actual date | Child of Maintenance Schedule; points to its item row | Pending, Partially Completed, Fully Completed | E-SUPPORT-ETC-034 to E-SUPPORT-ETC-036 |
| Maintenance Schedule Item | Item under contract | start, end, periodicity, visit count, serial bundle | Child of Maintenance Schedule; Sales Order | Child row | E-SUPPORT-ETC-037 to E-SUPPORT-ETC-039 |
| Maintenance Visit | A visit made | customer, date, type, completion, schedule link | Maintenance Schedule, Warranty Claim | Submittable | E-SUPPORT-ETC-040 to E-SUPPORT-ETC-046 |
| Maintenance Visit Purpose | What was done for one item | item, serial, service person, work done, source document | Child of Maintenance Visit | Child row | E-SUPPORT-ETC-047 to E-SUPPORT-ETC-049 |
| Non Conformance | A recorded quality deviation | subject, procedure, status, corrective and preventive action | Quality Procedure | Open, Resolved, Cancelled (set by the user) | E-SUPPORT-ETC-050 to E-SUPPORT-ETC-053 |
| Pause SLA On Status | A status that stops the clock | status | Child of Service Level Agreement | Child row | E-SUPPORT-ETC-054 to E-SUPPORT-ETC-055 |
| Quality Action | Corrective or preventive action | type, review, feedback, goal, resolutions | Quality Review, Quality Feedback, Quality Procedure | Open or Completed, derived | E-SUPPORT-ETC-056 to E-SUPPORT-ETC-059 |
| Quality Action Resolution | One problem and its fix | problem, resolution, status, responsible, date | Child of Quality Action | Child row | E-SUPPORT-ETC-060 to E-SUPPORT-ETC-061 |
| Quality Feedback | Ratings given by a user or customer | template, subject, parameter rows | Quality Feedback Template | No states | E-SUPPORT-ETC-062 to E-SUPPORT-ETC-064 |
| Quality Feedback Parameter | One rated parameter | parameter, rating 1 to 5, comment | Child of Quality Feedback | Child row | E-SUPPORT-ETC-065 to E-SUPPORT-ETC-066 |
| Quality Feedback Template | Reusable list of parameters | unique name, parameters | Used by feedback | Master | E-SUPPORT-ETC-067 to E-SUPPORT-ETC-069 |
| Quality Feedback Template Parameter | One template entry | parameter | Child of Quality Feedback Template | Child row | E-SUPPORT-ETC-070 to E-SUPPORT-ETC-071 |
| Quality Goal | A measurable goal and review rhythm | frequency, weekday or day of month, procedure, objectives | Reviews | Master | E-SUPPORT-ETC-072 to E-SUPPORT-ETC-074 |
| Quality Goal Objective | One target | objective, target, unit | Child of Quality Goal | Child row | E-SUPPORT-ETC-075 to E-SUPPORT-ETC-076 |
| Quality Meeting | Meeting record | status, agenda, minutes | Minutes can point to a review, action or feedback | Open or Closed | E-SUPPORT-ETC-077 to E-SUPPORT-ETC-079 |
| Quality Meeting Agenda | Agenda item | text | Child of Quality Meeting | Child row | E-SUPPORT-ETC-080 to E-SUPPORT-ETC-081 |
| Quality Meeting Minutes | Minute entry | text, linked quality record | Child of Quality Meeting | Child row | E-SUPPORT-ETC-082 to E-SUPPORT-ETC-083 |
| Quality Procedure | Procedure in a tree | parent, group flag, owner, process rows | Self-referencing tree | Master; renaming allowed | E-SUPPORT-ETC-084 to E-SUPPORT-ETC-087 |
| Quality Procedure Process | A step or child procedure | description, child procedure | Child of Quality Procedure | Child row | E-SUPPORT-ETC-088 to E-SUPPORT-ETC-089 |
| Quality Review | Assessment of a goal | goal, date, objective rows, status | Quality Goal, Quality Action | Open, Passed, Failed, derived | E-SUPPORT-ETC-090 to E-SUPPORT-ETC-092 |
| Quality Review Objective | One assessed objective | objective, target, unit, review text, status | Child of Quality Review | Open, Passed, Failed | E-SUPPORT-ETC-093 to E-SUPPORT-ETC-094 |
| SLA Fulfilled On Status | A status that counts as done | status | Child of Service Level Agreement | Child row | E-SUPPORT-ETC-095 to E-SUPPORT-ETC-096 |
| Service Day | Working hours of one weekday | weekday, start, end | Child of Service Level Agreement | Child row | E-SUPPORT-ETC-097 to E-SUPPORT-ETC-098 |
| Service Level Agreement | Deadline contract for a document type | document type, entity, condition, priorities, hours, holidays | Holiday List, customer, group or territory | Enabled or disabled | E-SUPPORT-ETC-099 to E-SUPPORT-ETC-104 |
| Service Level Priority | Allotted times per priority | priority, response time, resolution time, default flag | Child of Service Level Agreement | Child row | E-SUPPORT-ETC-105 to E-SUPPORT-ETC-106 |
| Support Search Source | External or internal search source for help | source type, API routes and keys, or document fields | Child of Support Settings | Child row | E-SUPPORT-ETC-107 to E-SUPPORT-ETC-110 |
| Support Settings | Single settings record | tracking, reset, auto close days, portal texts, search sources | | Single | E-SUPPORT-ETC-111 to E-SUPPORT-ETC-116 |
| Telephony Call Type | Category of a call | call type | Call Log | Submittable | E-SUPPORT-ETC-117 to E-SUPPORT-ETC-119 |
| Voice Call Settings | Per-user voice preferences | user, greetings, receiving device | User | One per user | E-SUPPORT-ETC-120 to E-SUPPORT-ETC-122, E-SUPPORT-ETC-362 to E-SUPPORT-ETC-364 |
| Warranty Claim | A complaint under warranty or contract | customer, item, serial, complaint, status, resolution | Serial No, Maintenance Visit | Open, Work In Progress, Closed, Cancelled; not submittable | E-SUPPORT-ETC-123 to E-SUPPORT-ETC-130 |

The support module also declares the roles it installs (E-SUPPORT-ETC-175).

## Lifecycle and states

### Issue
- Status is one of Open (default), Replied, On Hold, Resolved, Closed. The form closes and reopens issues (E-SUPPORT-ETC-149); lists offer bulk changes (E-SUPPORT-ETC-152, E-SUPPORT-ETC-248).
- Resolved and Closed count as resolved (E-SUPPORT-ETC-171). Entering either closes the assignments of the issue, after the update hooks (E-SUPPORT-ETC-241).
- Replied issues left untouched are closed by a daily job (E-SUPPORT-ETC-249).
- Without an agreement, resolution metrics are still maintained (E-SUPPORT-ETC-239), and incoming mail on a resolved issue re-saves it so they are cleared (E-SUPPORT-ETC-258).

### Agreement status on a document
First Response Due, then Resolution Due, then Fulfilled; Failed once a deadline is missed (E-SUPPORT-ETC-292, E-SUPPORT-ETC-293). A daily job disables expired agreements (E-SUPPORT-ETC-273) and an hourly job fails overdue documents (E-SUPPORT-ETC-295).

### Maintenance Schedule
Draft, Submitted, Cancelled (E-SUPPORT-ETC-191, E-SUPPORT-ETC-193, E-SUPPORT-ETC-194). Each schedule row moves between Pending, Partially Completed and Fully Completed as visits are submitted or cancelled (E-SUPPORT-ETC-211).

### Maintenance Visit
Submit: update warranty claims, set status, refresh schedule rows (E-SUPPORT-ETC-209). Cancel: guard and roll back claims, set status, refresh rows (E-SUPPORT-ETC-210).

### Warranty Claim
Open at first. Visits set Closed, Work In Progress or Open (E-SUPPORT-ETC-170, E-SUPPORT-ETC-212). Closing stamps a resolution date; leaving Closed clears it (E-SUPPORT-ETC-301). Cancelling is blocked while draft or submitted visits refer to the claim (E-SUPPORT-ETC-304, E-SUPPORT-ETC-371).

### Quality records
- Quality Action: Completed only if it has resolution rows and all are Completed; a manual choice is overwritten (E-SUPPORT-ETC-217).
- Quality Review: Open while any row is undecided or there are no rows; else Failed if any row failed, else Passed (E-SUPPORT-ETC-230).

### Call Log
Status comes from the telephony provider. No Answer, Completed, Busy and Failed are ended; Ringing and In Progress are ongoing (E-SUPPORT-ETC-173).

## Main flows

### Raising and handling an issue
1. An issue arrives from the desk, a web form, the customer portal or an e-mail (E-SUPPORT-ETC-240, E-SUPPORT-ETC-253).
2. On save the sender is filled in, and lead, contact, customer and company are derived from the address (E-SUPPORT-ETC-235, E-SUPPORT-ETC-237, E-SUPPORT-ETC-238).
3. Website users and web forms cannot set the customer or status (E-SUPPORT-ETC-236).
4. The agreement engine runs on validation (E-SUPPORT-ETC-276-E-SUPPORT-ETC-278).
5. Replies move the status and stamp the first response (E-SUPPORT-ETC-254, E-SUPPORT-ETC-296, E-SUPPORT-ETC-280).
6. A message and everything after it can be split into a new issue (E-SUPPORT-ETC-243 to E-SUPPORT-ETC-245); the form offers this on each message (E-SUPPORT-ETC-151).
7. A Task can be made from the issue (E-SUPPORT-ETC-251, E-SUPPORT-ETC-252).
8. Deleting a contact blanks it on issues (E-SUPPORT-ETC-250).
9. An empty opening time is filled (E-SUPPORT-ETC-238). Without an agreement, resolution metrics are still kept (E-SUPPORT-ETC-239); received mail can reopen a resolved one (E-SUPPORT-ETC-258).
10. Portal users list and read only their own or their customer's issues (E-SUPPORT-ETC-246, E-SUPPORT-ETC-247).

### Applying a service level agreement
1. Skip during patch, migration, install or setup wizard, when the document type has no agreement, or when the document stays resolved (E-SUPPORT-ETC-276, E-SUPPORT-ETC-277).
2. Collect candidates: enabled agreements of the type. Non-default ones must pass the priority, entity, date and condition tests; default ones only priority and date (E-SUPPORT-ETC-274).
3. Rank by specificity and keep the current agreement if it still qualifies (E-SUPPORT-ETC-275). With none, clear the agreement fields (E-SUPPORT-ETC-276).
4. Set the agreement and default priority, then process the status change, the deadlines and the agreement status (E-SUPPORT-ETC-278).

### Status changes and the clock
| From, to | Effect | Rules |
|---|---|---|
| open to hold | start of hold stamped | E-SUPPORT-ETC-281 |
| hold to open | hold time added, resolution data cleared | E-SUPPORT-ETC-281, E-SUPPORT-ETC-282, E-SUPPORT-ETC-284 |
| open to fulfilled | resolution date and times stamped | E-SUPPORT-ETC-281, E-SUPPORT-ETC-283 |
| fulfilled to open | time since resolution counted as hold, data cleared | E-SUPPORT-ETC-281, E-SUPPORT-ETC-282 |
| fulfilled to hold | as above, and a new hold starts | E-SUPPORT-ETC-281 |
| hold to fulfilled | hold time added; resolution stamped only with resolution tracking | E-SUPPORT-ETC-281 |

A new document counts as open before. Open to fulfilled stamps resolution even without resolution tracking, unlike hold to fulfilled.

### Maintenance contract to visit
1. Create the schedule, by hand or from a submitted Sales Order (E-SUPPORT-ETC-132, E-SUPPORT-ETC-134).
   Customer name, territory, group, address and contact are defaulted only into fields the caller did not send (E-SUPPORT-ETC-177, E-SUPPORT-ETC-366).
2. On save, run the checks in order and regenerate visit rows when needed (E-SUPPORT-ETC-176, E-SUPPORT-ETC-182 to E-SUPPORT-ETC-186).
3. Submit: every item must be covered; serials are validated and stamped with the contract expiry; calendar events are created (E-SUPPORT-ETC-187 to E-SUPPORT-ETC-192).
4. Make visits from the schedule, a single row or all unfinished rows (E-SUPPORT-ETC-135, E-SUPPORT-ETC-196 to E-SUPPORT-ETC-199).
5. Validate and submit the visit; schedule rows are updated (E-SUPPORT-ETC-200 to E-SUPPORT-ETC-211).
6. Cancelling the schedule restores serial expiry and removes events (E-SUPPORT-ETC-194); deleting it removes events too (E-SUPPORT-ETC-195).

### Warranty claim to visit
1. Record the claim; defaults and warranty status are worked out (E-SUPPORT-ETC-158, E-SUPPORT-ETC-366, E-SUPPORT-ETC-300 to E-SUPPORT-ETC-303).
2. Make a visit from it unless a submitted Fully Completed visit already exists (E-SUPPORT-ETC-159, E-SUPPORT-ETC-305). Matching fields are copied to the visit header, and a claim with an item adds one purpose row pointing back to it (E-SUPPORT-ETC-367, E-SUPPORT-ETC-368).
   From a draft visit several claims can be fetched at once; a blocked claim among them loses the rows gathered before it (E-SUPPORT-ETC-369).
3. Submitting the visit updates the claim, only for visits without a schedule (E-SUPPORT-ETC-212, E-SUPPORT-ETC-213).
4. Visits can only be cancelled latest first (E-SUPPORT-ETC-215); the claim is then rolled back (E-SUPPORT-ETC-214).

### Quality cycle
1. Write procedures in a tree (E-SUPPORT-ETC-222 to E-SUPPORT-ETC-227) and goals with objectives.
2. A daily job creates due reviews (E-SUPPORT-ETC-231 to E-SUPPORT-ETC-233); rows are copied from the goal (E-SUPPORT-ETC-146, E-SUPPORT-ETC-228).
3. Assessors mark rows; the review status follows (E-SUPPORT-ETC-229, E-SUPPORT-ETC-230).
4. Actions record resolutions (E-SUPPORT-ETC-217). Feedback is collected from templates (E-SUPPORT-ETC-218 to E-SUPPORT-ETC-221). Meetings record agenda and minutes.

### Phone call
1. A new Call Log links contacts, their customers and leads of the other party, and for incoming calls finds the receiving employee (E-SUPPORT-ETC-336 to E-SUPPORT-ETC-338, E-SUPPORT-ETC-350, E-SUPPORT-ETC-352, E-SUPPORT-ETC-353).
2. The popup goes to users who are both on duty and match the called number (E-SUPPORT-ETC-339, E-SUPPORT-ETC-340). It names the caller from the first linked contact, or offers to create a Contact, Customer or Lead (E-SUPPORT-ETC-370).
3. Updates move or end the popup (E-SUPPORT-ETC-342 to E-SUPPORT-ETC-344); the agent saves a summary and call type (E-SUPPORT-ETC-341, E-SUPPORT-ETC-345, E-SUPPORT-ETC-346). Each save replaces the summary and adds another comment (E-SUPPORT-ETC-372).
   Every validation also removes duplicate links and looks up the receiver again when an incoming call moves to another number (E-SUPPORT-ETC-335).
4. Calls are shown on record timelines (E-SUPPORT-ETC-357); saving a contact or lead with new numbers links older calls (E-SUPPORT-ETC-354 to E-SUPPORT-ETC-356).

## Calculations

### Maintenance dates
- Period length in days: Weekly 7, Monthly 30, Quarterly 91, Half Yearly 182, Yearly 365. Missing end date = start + visits (1 if empty) x length. Expected visits = (end - start in days + 1) / length, rounded to a whole number, halves to even. An empty count takes it; a different entered count is refused. Random or blank periodicity is skipped (E-SUPPORT-ETC-178).
- Interval = days from start to end / number of visits, possibly fractional. The first visit is one interval after the start (E-SUPPORT-ETC-184).
- Holiday list of the sales person's employee (which falls back to the employee company's default), or, without an employee, the company default list; weekly offs included: move back to a working day, or forward if that would precede the start (E-SUPPORT-ETC-186). Past the end date: pulled back if not moved by holidays, otherwise refused (E-SUPPORT-ETC-185).

### Serial numbers
Eligibility for a contract (E-SUPPORT-ETC-189), delivery date (E-SUPPORT-ETC-190) and whether a serial was delivered to the customer (E-SUPPORT-ETC-202) read submitted outward serial bundles and older stock ledger entries of Delivery Note and Sales Invoice.

### Deadlines in working time
- Allotted times come from the priority row (E-SUPPORT-ETC-285, E-SUPPORT-ETC-287). Time is added day by day over support weekdays that are not holidays (E-SUPPORT-ETC-286).
- Working time between two instants is the sum of daily overlaps (E-SUPPORT-ETC-288).
- Hold time moves deadlines by the working time of earlier holds plus, when allowed, the hold ending now (E-SUPPORT-ETC-289 to E-SUPPORT-ETC-291). A resumed hold moves the response deadline only while no first response exists.
- A deadline is missed only if the reference time (done, else hold start, else now) is strictly later (E-SUPPORT-ETC-293).

### Times measured on a document
| Measure | How | Rules |
|---|---|---|
| Accumulated hold | wall clock seconds | E-SUPPORT-ETC-282 |
| Resolution time | wall clock from the agreement creation time, else document creation, to resolution | E-SUPPORT-ETC-283 |
| User resolution time | resolution time less customer waiting between a sent and the next received message | E-SUPPORT-ETC-283 |
| First response, same day | working-hours elapsed time; several edge cases give 1 second | E-SUPPORT-ETC-255 |
| First response, later day | whole days between plus parts of first and last day; holidays ignored | E-SUPPORT-ETC-256, E-SUPPORT-ETC-257 |

### Other
- Warranty or contract status of a claim on the complaint date (E-SUPPORT-ETC-302).
- Review day of month is capped at the month's last day (E-SUPPORT-ETC-232).
- Phone matching key: digits only, leading zeros removed, at least 7 digits, last 10 compared (E-SUPPORT-ETC-352).
- Call slot overlap in the browser (E-SUPPORT-ETC-168) and on the server (E-SUPPORT-ETC-360).

## Ledger postings

| Ledger | Posting |
|---|---|
| none | No rule of this package creates general, stock, payment, tax, leave or loan entries. |

## Validations by document

| Document | Refusals and checks | Rules |
|---|---|---|
| Maintenance Schedule | visit count against periodicity; mandatory item data and dates; one submitted schedule per sales order; bundle voucher type; schedule completeness and serial checks on submit; holidays; serial eligibility | E-SUPPORT-ETC-176, E-SUPPORT-ETC-178 to E-SUPPORT-ETC-181, E-SUPPORT-ETC-185, E-SUPPORT-ETC-187, E-SUPPORT-ETC-188, E-SUPPORT-ETC-189 |
| Maintenance Visit | serials; purpose rows required; schedule exists, submitted and same customer and company; rows and items belong to it; claims match; date within contract; latest claim visit only may be cancelled | E-SUPPORT-ETC-200 to E-SUPPORT-ETC-208, E-SUPPORT-ETC-215 |
| Warranty Claim | customer required unless Guest; serial ownership warning only; no cancel with visits | E-SUPPORT-ETC-300, E-SUPPORT-ETC-303, E-SUPPORT-ETC-304, E-SUPPORT-ETC-371 |
| Issue | portal field protection; split and bulk permissions | E-SUPPORT-ETC-236, E-SUPPORT-ETC-243, E-SUPPORT-ETC-248 |
| Service Level Agreement | document type and status field; settings, default and entity uniqueness; priorities; support hours; condition; form checks | E-SUPPORT-ETC-154, E-SUPPORT-ETC-157, E-SUPPORT-ETC-260 to E-SUPPORT-ETC-268 |
| Communication Medium | slot end after start; overlaps are not checked | E-SUPPORT-ETC-216 |
| Incoming Call Settings | end after start and no overlap per day, on server and browser | E-SUPPORT-ETC-167, E-SUPPORT-ETC-168, E-SUPPORT-ETC-359, E-SUPPORT-ETC-360 |
| Call Log | call type must be submitted when saved with a summary; read permission, and write permission unless the receiving user | E-SUPPORT-ETC-345, E-SUPPORT-ETC-346 |
| Quality Feedback and template | rows must belong to template; no duplicate parameters | E-SUPPORT-ETC-220, E-SUPPORT-ETC-221 |
| Quality Review | rows must belong to goal | E-SUPPORT-ETC-229 |
| Quality Procedure | a child cannot have two parents | E-SUPPORT-ETC-222 |
| Support reports (all four) | from date not after to date, when both are given | E-SUPPORT-ETC-306, E-SUPPORT-ETC-318, E-SUPPORT-ETC-331 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Support Settings `track_service_level_agreement` | off: no agreement can be enabled or applied, form section hidden, hourly job idle, no form choices. Saving a document of a type that has an agreement then clears its agreement, both deadlines and agreement status (E-SUPPORT-ETC-276) | E-SUPPORT-ETC-148, E-SUPPORT-ETC-263, E-SUPPORT-ETC-274, E-SUPPORT-ETC-295, E-SUPPORT-ETC-298 |
| Support Settings `allow_resetting_service_level_agreement` | allows the reset action | E-SUPPORT-ETC-148, E-SUPPORT-ETC-150, E-SUPPORT-ETC-297 |
| Support Settings `close_issue_after_days` (default 7) | age after which Replied issues close; 0 disables | E-SUPPORT-ETC-249 |
| Support Settings portal, forum and search source fields | portal texts and help search setup | E-SUPPORT-ETC-107 to E-SUPPORT-ETC-115 |
| Agreement `enabled`, `default_service_level_agreement`, `apply_sla_for_resolution`, `condition` | selection and which deadlines exist | E-SUPPORT-ETC-265, E-SUPPORT-ETC-274, E-SUPPORT-ETC-285, E-SUPPORT-ETC-292 |
| Agreement pause and fulfilment status tables | which statuses stop the clock or finish it | E-SUPPORT-ETC-279 |
| Communication Medium `disabled`, `catch_all`, timeslots | who gets popups | E-SUPPORT-ETC-340 |
| Quality Goal `frequency`, `weekday`, `date` | when reviews are created | E-SUPPORT-ETC-231, E-SUPPORT-ETC-232 |
| Company `default_holiday_list` | visit holidays when the sales person has no employee, or the employee has no list | E-SUPPORT-ETC-186 |
| Hook `employee_holiday_list` | an installed app may replace the employee holiday list lookup | E-SUPPORT-ETC-186 |
| Flag `ignore_auto_link_call_log` | suppresses linking of past calls | E-SUPPORT-ETC-354 |
| Developer mode | adds diagnostic comments to calls | E-SUPPORT-ETC-339 |

The fields of Incoming Call Settings and Voice Call Settings are described (E-SUPPORT-ETC-014, E-SUPPORT-ETC-121). The merge notes report that no code under `sources/` reads their values; popups are scheduled from Communication Medium.

## Scheduled and background work

| When | Job | Rules |
|---|---|---|
| daily (maintenance queue) | create due quality reviews | E-SUPPORT-ETC-231 to E-SUPPORT-ETC-233 |
| daily (maintenance queue) | close old Replied issues | E-SUPPORT-ETC-249 |
| daily (maintenance queue) | disable expired agreements | E-SUPPORT-ETC-273 |
| hourly | mark overdue documents Failed, under row lock, with notification | E-SUPPORT-ETC-295 |

Event-driven work: the agreement is applied on validation of any document (E-SUPPORT-ETC-276); communications update first response and tracking (E-SUPPORT-ETC-254, E-SUPPORT-ETC-258, E-SUPPORT-ETC-296); contact deletion, contact or lead saves and employee updates trigger E-SUPPORT-ETC-250, E-SUPPORT-ETC-354 and E-SUPPORT-ETC-351; the list of agreement document types is cached and sent at session start (E-SUPPORT-ETC-271, E-SUPPORT-ETC-272); creating an agreement adds fields to the target type (E-SUPPORT-ETC-269, E-SUPPORT-ETC-270).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `generate_schedule` | build visit rows | E-SUPPORT-ETC-133, E-SUPPORT-ETC-183 |
| `validate_end_date_visits` | end date and visit count check | E-SUPPORT-ETC-178 |
| `get_pending_data` | items, dates and row id for the visit dialog | E-SUPPORT-ETC-196 |
| `get_serial_nos_from_schedule` | serials of a scheduled item | E-SUPPORT-ETC-197 |
| `make_maintenance_visit` (schedule) | visit from schedule | E-SUPPORT-ETC-198 |
| `make_maintenance_visit` (claim) | visit from claim | E-SUPPORT-ETC-305, E-SUPPORT-ETC-367, E-SUPPORT-ETC-368, E-SUPPORT-ETC-369 |
| `set_parameters` | load feedback parameters | E-SUPPORT-ETC-142, E-SUPPORT-ETC-218 |
| `get_children`, `add_node` | procedure tree | E-SUPPORT-ETC-226, E-SUPPORT-ETC-227 |
| `split_issue` | split a ticket | E-SUPPORT-ETC-243 to E-SUPPORT-ETC-245 |
| `set_multiple_status`, `set_status` | change issue status | E-SUPPORT-ETC-248 |
| `make_task` | task from issue | E-SUPPORT-ETC-251 |
| `make_issue_from_communication` | issue from e-mail | E-SUPPORT-ETC-253 |
| `get_sla_doctypes` | document types with agreements | E-SUPPORT-ETC-272 |
| `reset_service_level_agreement` | restart the clock | E-SUPPORT-ETC-297 |
| `get_service_level_agreement_filters` | priority and agreement choices | E-SUPPORT-ETC-298 |
| `get_user_time` | current time of a user, no permission check | E-SUPPORT-ETC-299 |
| `add_call_summary_and_call_type` | save a call summary | E-SUPPORT-ETC-345, E-SUPPORT-ETC-372 |
| `get_linked_call_logs` | calls for a record timeline | E-SUPPORT-ETC-357 |

## Permissions

Role tables are in the "role permissions" rules of each entity. Special record-level behaviour:
- Portal users see issues of their customers, or their own (E-SUPPORT-ETC-246, E-SUPPORT-ETC-247).
- Call logs: the Employee role is restricted to its own calls; other reading roles are unrestricted (E-SUPPORT-ETC-347 to E-SUPPORT-ETC-349).
- Voice Call Settings: everyone may create; otherwise only the named user or System Manager (E-SUPPORT-ETC-174, E-SUPPORT-ETC-362 to E-SUPPORT-ETC-364).

## Browser-only behaviour

- Maintenance forms: pickers, defaults, buttons to pull source documents (E-SUPPORT-ETC-131 to E-SUPPORT-ETC-138, E-SUPPORT-ETC-140, E-SUPPORT-ETC-369); list colours (E-SUPPORT-ETC-141).
- Feedback, meeting, procedure and review forms and lists (E-SUPPORT-ETC-142 to E-SUPPORT-ETC-147).
- Issue, agreement and warranty forms and lists (E-SUPPORT-ETC-148 to E-SUPPORT-ETC-160).
- Report filters (E-SUPPORT-ETC-161 to E-SUPPORT-ETC-165); call log actions, popup and schedule checks (E-SUPPORT-ETC-358, E-SUPPORT-ETC-341, E-SUPPORT-ETC-370, E-SUPPORT-ETC-167, E-SUPPORT-ETC-168). The portal web form script has no behaviour (E-SUPPORT-ETC-169).

## India-specific behaviour

None found in this package.

## Reports

| Report | Answers | Filters | Columns and figures | Rules |
|---|---|---|---|---|
| Maintenance Schedules | Which visits are planned? | none | one line per visit row of submitted schedules: date, item code and name, serial, sales person, customer and name, address, sales order (through the row's `item_reference`, else by item code, which can repeat a line), company; ordered by date then item | E-SUPPORT-ETC-365 |
| Review | Which actions came from reviews? | none | action, corrective or preventive, review, date, status; no computation | E-SUPPORT-ETC-234 |
| First Response Time for Issues | How fast are issues answered? | company; from and to (last 30 days) | two columns: creation date (newest first) and average calendar seconds to first response, positive values only, not rounded; only issues the user may read; line chart. It does not use the stored working-time field | E-SUPPORT-ETC-161, E-SUPPORT-ETC-307 |
| Issue Analytics | How many issues per period and group? | company, grouping, from, to, range; status, priority, customer, project, assignee | group, one count per period, total; only issues the user may list; lines added by ticking rows | E-SUPPORT-ETC-162, E-SUPPORT-ETC-163, E-SUPPORT-ETC-308 to E-SUPPORT-ETC-312 |
| Issue Summary | Status, SLA results and average times per group | company, grouping, from, to; status, priority, customer, project, assignee | see below | E-SUPPORT-ETC-164, E-SUPPORT-ETC-319 to E-SUPPORT-ETC-330 |
| Support Hour Distribution | At what hours are issues created? | from, to, company | per date, counts in eight three-hour slots by creation time (start included, end excluded), only issues the user may read; line chart of totals | E-SUPPORT-ETC-165, E-SUPPORT-ETC-172, E-SUPPORT-ETC-331 to E-SUPPORT-ETC-334 |

**Issue Summary detail.** Groups are Customer, Assigned To, Issue Type or Issue Priority (E-SUPPORT-ETC-319); issues are chosen by opening date (E-SUPPORT-ETC-320, E-SUPPORT-ETC-321). Columns are the group, five status counts, total, four SLA status counts (only for issues under an agreement, E-SUPPORT-ETC-324) and five average durations (first response, response, hold, resolution, user resolution) rounded to whole seconds with the system rounding method (E-SUPPORT-ETC-325). A filter on assignee matches one user id exactly (E-SUPPORT-ETC-321). With Assigned To, an issue counts once per assignee and unassigned issues are dropped (E-SUPPORT-ETC-323, E-SUPPORT-ETC-327); otherwise empty values group as Not Specified (E-SUPPORT-ETC-322, E-SUPPORT-ETC-326). The chart shows the first 30 rows (E-SUPPORT-ETC-328); summary figures add all rows (E-SUPPORT-ETC-329).

**Issue Analytics detail.** Weekly, Monthly, Quarterly or Yearly periods start at the beginning of the period containing the from date (E-SUPPORT-ETC-308, E-SUPPORT-ETC-309); each issue falls in the period of its opening date (E-SUPPORT-ETC-310, E-SUPPORT-ETC-311). With Assigned To it counts once per assignee, or under Not Assigned; otherwise an empty value is Not Specified (E-SUPPORT-ETC-311). Labels are week numbers, month names, calendar quarters or fiscal year names (E-SUPPORT-ETC-309). The server also accepts Half-Yearly, which the browser does not offer (E-SUPPORT-ETC-308).

The First Response Time, Analytics and Summary reports are for Support Team; Support Hour Distribution also for System Manager (E-SUPPORT-ETC-330).

## Porting notes

### Framework assumptions
- A document lifecycle with draft, submit and cancel; validation hooks on every document; row lists as child tables; a tree structure for procedures (E-SUPPORT-ETC-222 to E-SUPPORT-ETC-225).
- The agreement engine writes into other document types and adds fields to them at run time (E-SUPPORT-ETC-269).
- Several updates write straight to the database and skip validation (E-SUPPORT-ETC-193, E-SUPPORT-ETC-211, E-SUPPORT-ETC-212, E-SUPPORT-ETC-254, E-SUPPORT-ETC-273).
- Several inserts and saves skip permission checks (E-SUPPORT-ETC-191, E-SUPPORT-ETC-233, E-SUPPORT-ETC-240, E-SUPPORT-ETC-245).
- The order of checks on a schedule matters: defaults may fill values that later checks require (E-SUPPORT-ETC-176).

### Concurrency
- The one-schedule-per-sales-order check has no lock or unique constraint (E-SUPPORT-ETC-180).
- Row locks protect schedule row refresh (E-SUPPORT-ETC-211) and the hourly failing job (E-SUPPORT-ETC-295).
- Contact and lead linking uses a savepoint so that errors do not block the save (E-SUPPORT-ETC-354).
- Procedure synchronisation saves other procedures and relies on the lists matching to stop the chain (E-SUPPORT-ETC-223).

### Performance
- Delivery date lookup matches substrings in a large text column (E-SUPPORT-ETC-190).
- Support Hour Distribution runs eight count queries per date (E-SUPPORT-ETC-332).
- Working-time calculations walk the calendar day by day; with no usable support day the loop would not end (E-SUPPORT-ETC-286).

### Fragile behaviour to decide on, not copy blindly
- The agreement date-order check never checks anything: it passes date values where field names are expected (E-SUPPORT-ETC-264).
- Default agreements ignore entity and condition (E-SUPPORT-ETC-274).
- Same-day first response can be 1 second although a working day passed, and holidays are ignored (E-SUPPORT-ETC-255, E-SUPPORT-ETC-256).
- Claim rollback picks the other visit by highest name, not latest date (E-SUPPORT-ETC-214); only one claim is checked before cancel (E-SUPPORT-ETC-215).
- Visits missed on the due day are not caught up for reviews (E-SUPPORT-ETC-231).
- The quality meeting list colours green on a status value that differs from the stored option (E-SUPPORT-ETC-143, E-SUPPORT-ETC-078). The review list colours by a field and values the review does not have (E-SUPPORT-ETC-147, E-SUPPORT-ETC-091). The visit form offers claims with a status spelled differently from the option (E-SUPPORT-ETC-369, E-SUPPORT-ETC-124).
- The browser slot check does not really sort, so it can miss overlaps (E-SUPPORT-ETC-168, E-SUPPORT-ETC-167); the server check catches them (E-SUPPORT-ETC-360).
- The employee-by-number cache is cleared under a different key than it is stored (E-SUPPORT-ETC-351).
- Past calls are not linked for a Lead's WhatsApp number although new calls match it (E-SUPPORT-ETC-355, E-SUPPORT-ETC-353).
- Summary report: null and empty groups can overwrite each other's averages (E-SUPPORT-ETC-326); multi-assignee issues are counted repeatedly (E-SUPPORT-ETC-323, E-SUPPORT-ETC-329). Analytics does not escape pattern characters in the assignee filter (E-SUPPORT-ETC-310).
- Detecting a missed call by a changed number suits one provider only (E-SUPPORT-ETC-342).
- Call summaries are put into comment markup without escaping (E-SUPPORT-ETC-345).
- Some definitions and scripts name fields that do not exist or values that are not options: feedback parameter auto-copy (E-SUPPORT-ETC-063), review objective unit (E-SUPPORT-ETC-094), an agreement form column (E-SUPPORT-ETC-103), the sales order picker's order type (E-SUPPORT-ETC-140), phone and medium passed to a new issue (E-SUPPORT-ETC-253).
- A Scheduled visit with no purpose rows raises a browser error on load (E-SUPPORT-ETC-136); a status-less document type breaks the agreement form (E-SUPPORT-ETC-156).
- An error in an agreement condition stops the save (E-SUPPORT-ETC-274); an issue with an agreement but an empty agreement status breaks Issue Summary (E-SUPPORT-ETC-324), as does an unknown grouping (E-SUPPORT-ETC-319).
- Fetching several claims can silently lose rows (E-SUPPORT-ETC-369); re-fetching a claim appends a duplicate row (E-SUPPORT-ETC-368).
- First response is counted by sent messages on the reference name alone, whatever the reference type (E-SUPPORT-ETC-254).
- The fiscal year lookup for analytics labels receives the company where a fiscal year name is expected (E-SUPPORT-ETC-309).

## Open questions

- How the third-party date library treats a fraction of a day when visits are spaced (E-SUPPORT-ETC-184).
- Site customisations can change the field definitions described here.
