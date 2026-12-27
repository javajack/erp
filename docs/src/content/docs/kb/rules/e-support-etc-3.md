---
title: "E-SUPPORT-ETC: rules 243 to 368"
description: "Rule catalogue for Support, maintenance, quality and telephony, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Support, maintenance, quality and telephony](/kb/setup-crm/e-support-etc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-support-etc-243"></a>

### E-SUPPORT-ETC-243 · Splitting an issue: who may and from which message

`permission` · trigger `api: Issue.split_issue (POST)` · applies to Issue · confidence high

Splitting requires write permission on the issue, and the chosen message must be on the timeline of that issue, referenced or linked.

**Refused when**

- The user has no write permission.
- The message is not on the timeline of the issue.

**Evidence** [issue.py L214–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L214-L227) `Issue.split_issue`

---

<a id="e-support-etc-244"></a>

### E-SUPPORT-ETC-244 · Contents of the issue created by a split

`state` · trigger `api: Issue.split_issue` · applies to Issue · confidence high

The new issue is a copy of the original with the entered subject and `issue_split_from` set to the original. Status is Open, opening date today, first response time zero with no first response date, and opening time, resolution times, resolution date, hold start and total hold time cleared. If the original had a service level agreement, the agreement is cleared for re-application, the agreement creation time is now, the agreement status First Response Due and both deadlines empty. The copy is inserted with normal checks.

**Edge cases**

- Fields not listed, such as customer, priority, resolution details and average response time, are carried over.
- An issue without an agreement keeps its agreement fields as copied.
- The opening time cleared on the copy is filled again on insert by the normal issue validation.

**Evidence** [issue.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L230-L255) `Issue.split_issue`

**Tests cited** `TestIssue.test_split_of_closed_issue_keeps_parent_metrics`, `TestIssue.test_split_of_issue_on_hold_starts_without_hold_time`

---

<a id="e-support-etc-245"></a>

### E-SUPPORT-ETC-245 · Messages moved by a split

`state` · trigger `api: Issue.split_issue` · applies to Issue, Communication, Comment · confidence high

All timeline messages from the split point onwards are processed in name order: a message referencing the original is re-pointed to the new issue, and any timeline link to the original is re-pointed too, leaving a reference to another document untouched. Each is saved without permission checks. An informational comment on the new issue records the origin, and the new issue name is returned.

**Evidence** [issue.py L257–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L257-L289) `Issue.split_issue`

**Tests cited** `TestSplitIssue.test_split_moves_referenced_communications_from_the_split_point`, `TestSplitIssue.test_split_moves_timeline_linked_communications`

---

<a id="e-support-etc-246"></a>

### E-SUPPORT-ETC-246 · Portal list of issues

`report` · trigger `portal list page (/issues)` · applies to Issue · confidence high

The portal page is titled Issues with search and sidebar. For a signed in website user, the list is restricted to the customers for which the user is a portal user; a user with none sees the issues he or she raised. Permission checks are skipped for this list. Other users get the ordinary permission-checked list.

**Evidence** [issue.py L292–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L292-L300) `get_list_context`; [issue.py L303–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L303-L323) `get_issue_list`; [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`

---

<a id="e-support-etc-247"></a>

### E-SUPPORT-ETC-247 · Portal access to a single issue

`permission` · trigger `has_website_permission hook` · applies to Issue · confidence high

Guests have no access. The user who raised the issue has every access asked for. Otherwise only read and print are possible, and only for a portal user with the Supplier or Customer role whose customer matches the issue customer.

**Evidence** [issue.py L370–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L370-L380) `has_website_permission`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [website_list_for_contact.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L337-L344) `get_customer_filter`; [hooks.py L401–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L401-L401) `<module>`

---

<a id="e-support-etc-248"></a>

### E-SUPPORT-ETC-248 · Bulk status change of issues

`state` · trigger `api: set_multiple_status, set_status (POST)` · applies to Issue · confidence high

The bulk method parses a list of issue names, refuses any entry that is not a text value, and sets each to the given status. Setting a status requires write permission on that issue and saves the document, so all save rules run.

**Refused when**

- A list entry is not a name string.
- The user may not write an issue.

**Evidence** [issue.py L326–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L326-L332) `set_multiple_status`; [issue.py L335–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L335-L340) `set_status`

---

<a id="e-support-etc-249"></a>

### E-SUPPORT-ETC-249 · Automatic closing of replied issues

`automation` · trigger `scheduler:daily (maintenance queue)` · applies to Issue, Support Settings · confidence high

When `close_issue_after_days` in Support Settings is non-zero, every issue in status Replied that was last modified earlier than now minus that number of days is set to Closed and saved without permission or mandatory checks. Zero or empty disables the job.

**Evidence** [issue.py L343–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L343-L367) `auto_close_tickets`; [hooks.py L570–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L570-L570) `<module>`

---

<a id="e-support-etc-250"></a>

### E-SUPPORT-ETC-250 · Deleting a contact unlinks its issues

`automation` · trigger `on_trash of Contact` · applies to Issue, Contact · confidence high

When a Contact is deleted, the contact field of every issue that names it is blanked directly in the database.

**Evidence** [issue.py L383–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L383-L385) `update_issue`; [hooks.py L500–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L500-L500) `<module>`

---

<a id="e-support-etc-251"></a>

### E-SUPPORT-ETC-251 · Task from an issue

`integration` · trigger `api: make_task (form button)` · applies to Issue, Task · confidence high

The method `make_task` maps the Issue into a new, unsaved Task, or into `target_doc` when the caller passes one. The framework mapper copies every non-empty field that has the same name in both, such as `subject`, `description`, `priority`, `project` and `company`, and skips fields marked `no_copy`, such as the Issue `status`. It also sets the Task field `issue`, a link to Issue, to the name of the Issue, so the Task refers back to it. The status of the Issue is not tested.

**Refused when**

- Refused by the framework when the user may not create the Task.
- Refused by the framework when the user may not read the Issue.

**Edge cases**

- The Issue `priority` is a link to Issue Priority and is copied as text into the Task `priority`, whose choices are Low, Medium, High and Urgent.
- `issue_type` is not copied to the Task field `type`, because the names differ.

**Evidence** [issue.py L388–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L388-L390) `make_task`; [mapper.py L70–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L70-L101) `get_mapped_doc`; [mapper.py L193–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L193-L243) `map_fields`; [task.json L67–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L67-L100) `<module>`; [task.json L132–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L132-L140) `<module>`; [task.json L225–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L225-L229) `<module>`; [task.json L348–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L348-L352) `<module>`; [issue.json L116–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L116-L139) `<module>`

---

<a id="e-support-etc-252"></a>

### E-SUPPORT-ETC-252 · Activity links on the issue form

`data-model` · trigger `form dashboard` · applies to Issue, Task · confidence high

The issue dashboard lists Tasks that refer to the issue through their `issue` field.

**Evidence** [issue_dashboard.py L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue_dashboard.py#L4-L5) `get_data`

---

<a id="e-support-etc-253"></a>

### E-SUPPORT-ETC-253 · Raising an issue from an e-mail

`integration` · trigger `api: make_issue_from_communication (POST)` · applies to Issue, Communication · confidence high

The caller must have permission on the Communication. An Issue is inserted with normal checks from its subject, content, medium and phone number, raised by the sender of a received message or the first recipient of a sent one, and the message is then linked to the issue (other links are ignored when requested).

**Refused when**

- The user may not access the Communication.

**Edge cases**

- A sent message without recipients gives an empty address, which validation then replaces with the session user only if it stays empty.
- The `communication_medium` and `raised_by_phone` values are passed to the new Issue, but the Issue definition has no fields of those names.

**Evidence** [issue.py L393–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L393-L415) `make_issue_from_communication`; [issue.py L418–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L418-L423) `get_customer_email`; [issue.json L1–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L1-L61) `<module>`

---

<a id="e-support-etc-254"></a>

### E-SUPPORT-ETC-254 · First response time recorded when the first reply is sent

`calculation` · trigger `on_update of Communication` · applies to Issue, Communication · confidence high

When a saved Communication references an Issue, exactly one sent Communication references it and the issue has a service level agreement, the first response time is computed up to `first_responded_on` and written to the issue directly.

**Edge cases**

- After a second sent message the value is no longer recalculated by this hook.
- Sent messages are counted by `reference_name` and direction only, without filtering on the reference document type.

**Evidence** [issue.py L433–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L433-L438) `set_first_response_time`; [issue.py L459–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L459-L465) `is_first_response`; [hooks.py L459–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L459-L459) `<module>`

---

<a id="e-support-etc-255"></a>

### E-SUPPORT-ETC-255 · First response time when answered on the creation day

`calculation` · trigger `called-by: set_first_response_time` · applies to Issue · confidence high

Start is the agreement creation time, else the issue creation. If the response is on the same day and it is a working day: both instants within working hours give the elapsed time between them; creation within and response outside gives creation to the end of the working day; creation outside and response within gives start of the day to the response. In every other case, including a non-working day or creation before and response after hours, the value is 1 second.

**Edge cases**

- The value 1.0 is used instead of zero because a zero would be recalculated on a later response.
- A ticket opened before hours and answered after hours scores 1 second although a full working day passed.

**Formula**

elapsed seconds, rounded to 2 decimals; 1.0 as the floor value

**Evidence** [issue.py L469–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L469-L499) `calculate_first_response_time`; [issue.py L562–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L562-L563) `get_elapsed_time`

---

<a id="e-support-etc-256"></a>

### E-SUPPORT-ETC-256 · First response time across several days

`calculation` · trigger `called-by: set_first_response_time` · applies to Issue · confidence high

When the response is on a later date, the time is the sum of three parts: the full working hours of every working day strictly between the two dates; on the creation day, creation to end of day when created within hours, or the whole working day when created before hours, nothing when after; on the response day, start of day to the response when within hours, the whole working day when after, nothing when before. Non-working days add nothing, and a total of zero becomes 1 second. Holidays are not considered.

**Edge cases**

- A holiday that falls on a support weekday is counted as worked.

**Formula**

response = sum(full days between) + part on creation day + part on response day

**Evidence** [issue.py L501–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L501-L531) `calculate_first_response_time`; [issue.py L566–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L566-L574) `calculate_initial_frt`

**Tests cited** `TestFirstResponseTime.test_first_response_time_case1`

---

<a id="e-support-etc-257"></a>

### E-SUPPORT-ETC-257 · Working day and working hours of an agreement

`calculation` · trigger `called-by: calculate_first_response_time` · applies to Service Level Agreement · confidence high

A date is a working day when the support and resolution table of the agreement has a row for its weekday; the working hours are the start and end time of the first such row. An instant is within hours when its time of day is between start and end inclusive, and before hours when strictly earlier than the start.

**Evidence** [issue.py L538–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L538-L543) `get_working_hours`; [issue.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L546-L551) `is_work_day`; [issue.py L554–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L554-L559) `is_during_working_hours`; [issue.py L577–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L577-L582) `is_before_working_hours`; [issue.py L534–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L534-L535) `get_time_in_seconds`

---

<a id="e-support-etc-258"></a>

### E-SUPPORT-ETC-258 · Receiving mail reopens a resolved issue that has no agreement

`state` · trigger `on_update of Communication` · applies to Issue, Communication · confidence high

For a received message on an issue without an agreement that has a resolution date, the issue is re-saved so that the resolution metrics are cleared: the previous status is first written back without touching the modified time, and the document is then saved without permission checks, letting status handling see the change.

**Conditions**

- The message references an Issue and was received.
- The issue has no agreement and has a resolution date.

**Evidence** [issue.py L441–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L441-L456) `reopen_issue_without_sla`; [hooks.py L460–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L460-L460) `<module>`

---

<a id="e-support-etc-259"></a>

### E-SUPPORT-ETC-259 · Holiday dates of a holiday list

`data-model` · trigger `called-by: other modules` · applies to Holiday List, Service Level Agreement, Workstation · confidence high

The holidays of a named Holiday List are the dates of all its holiday rows.

**Evidence** [issue.py L585–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L585-L588) `get_holidays`

---

<a id="e-support-etc-260"></a>

### E-SUPPORT-ETC-260 · Service level agreement validation order

`validation` · trigger `validate` · applies to Service Level Agreement · confidence high

An agreement is validated in this order: the covered document type, the settings, default, date and entity checks, the presence of a status field, the priority table, the support hour table and the applicability condition.

**Evidence** [service_level_agreement.py L69–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L69-L75) `ServiceLevelAgreement.validate`

---

<a id="e-support-etc-261"></a>

### E-SUPPORT-ETC-261 · Document types an agreement may cover

`validation` · trigger `validate` · applies to Service Level Agreement · confidence high

The `document_type` must be a document type that is not single, not a child table and not submittable, is not a core type, Cost Center or Company, and does not belong to the Email, Core, Custom, Event Streaming, Social, Data Migration, Geo or Desk modules.

**Refused when**

- The chosen document type is not in the allowed set.

**Evidence** [service_level_agreement.py L181–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L181-L200) `ServiceLevelAgreement.validate_selected_doctype`

---

<a id="e-support-etc-262"></a>

### E-SUPPORT-ETC-262 · Covered document types need a status field

`validation` · trigger `validate` · applies to Service Level Agreement · confidence high

The covered document type must have a field named status; otherwise the agreement is refused.

**Refused when**

- The document type has no status field.

**Evidence** [service_level_agreement.py L202–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L202-L209) `ServiceLevelAgreement.validate_status_field`

---

<a id="e-support-etc-263"></a>

### E-SUPPORT-ETC-263 · Agreement settings, default and entity uniqueness

`validation` · trigger `validate` · applies to Service Level Agreement, Support Settings · confidence high

An enabled agreement requires `track_service_level_agreement` in Support Settings. Only one agreement per document type may be the default, counting disabled ones. When both entity type and entity are given, no other agreement may use the same pair, whatever its document type. When both a start and an end date are given, a date order check is requested from the framework, but it never refuses anything ([E-SUPPORT-ETC-264](/kb/rules/e-support-etc-3/#e-support-etc-264)).

**Refused when**

- The agreement is enabled while tracking is switched off.
- A default agreement for the document type already exists.
- An agreement for the same entity already exists.

**Evidence** [service_level_agreement.py L141–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L141-L179) `ServiceLevelAgreement.validate_doc`

---

<a id="e-support-etc-264"></a>

### E-SUPPORT-ETC-264 · Agreement date order is never checked

`validation` · trigger `validate` · applies to Service Level Agreement · confidence high

When a Service Level Agreement has both `start_date` and `end_date`, the agreement passes the two date values to the framework helper `validate_from_to_dates`, which expects two field names. The helper looks each argument up as a field name with `get`, finds nothing, and returns without raising. An agreement whose start date is later than its end date is therefore accepted: the order of the two dates is never checked.

**Conditions**

- Both `start_date` and `end_date` are set.

**Edge cases**

- The helper would refuse a later start date only if it were given the field names.

**Porting notes**

- Decide whether to reproduce this or to enforce that the start date is not after the end date.

**Evidence** [service_level_agreement.py L164–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L164-L165) `ServiceLevelAgreement.validate_doc`; [document.py L2272–2281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2281) `Document.validate_from_to_dates`; [document.py L2448–2464](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2448-L2464) `Document.get`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-support-etc-265"></a>

### E-SUPPORT-ETC-265 · Priority rows of an agreement

`validation` · trigger `validate` · applies to Service Level Agreement · confidence high

Every priority row needs a response time. When `apply_sla_for_resolution` is set it also needs a resolution time, and the response time may not exceed the resolution time (equal is allowed). A priority may appear only once. The `default_priority` is set from the first row marked as default, and at least one row must be marked.

**Refused when**

- A row has no response time.
- A row has no resolution time while resolution tracking is on (the message wrongly speaks of the response time).
- The response time is greater than the resolution time.
- A priority is listed twice.
- No row is marked as the default.

**Edge cases**

- Several rows may be marked as default without error; the first marked row gives `default_priority`.

**Evidence** [service_level_agreement.py L77–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L77-L117) `ServiceLevelAgreement.check_priorities`

---

<a id="e-support-etc-266"></a>

### E-SUPPORT-ETC-266 · Support hour rows of an agreement

`validation` · trigger `validate` · applies to Service Level Agreement · confidence high

Each support row has a weekday, a start time and an end time; the start must be strictly before the end, and a weekday may appear only once. Rows are renumbered by weekday position so that they are stored in week order.

**Refused when**

- A start time is not before its end time.
- A weekday is repeated.

**Evidence** [service_level_agreement.py L119–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L119-L139) `ServiceLevelAgreement.check_support_and_resolution`

---

<a id="e-support-etc-267"></a>

### E-SUPPORT-ETC-267 · Listing repeated values in messages

`data-model` · trigger `called-by: check_priorities, check_support_and_resolution` · applies to Service Level Agreement · confidence high

Repeated priorities or weekdays are named once each, separated by spaces.

**Evidence** [service_level_agreement.py L488–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L488-L497) `get_repeated`

---

<a id="e-support-etc-268"></a>

### E-SUPPORT-ETC-268 · Applicability condition must evaluate

`validation` · trigger `validate` · applies to Service Level Agreement · confidence high

A non-empty `condition` is evaluated against a blank new document of the covered type with the document, the current date function and framework utilities available; any error rejects the agreement.

**Refused when**

- The condition raises an error when evaluated.

**Evidence** [service_level_agreement.py L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L211-L217) `ServiceLevelAgreement.validate_condition`; [service_level_agreement.py L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L423-L428) `get_context`

---

<a id="e-support-etc-269"></a>

### E-SUPPORT-ETC-269 · Fields added to other document types for agreements

`automation` · trigger `before_insert` · applies to Service Level Agreement, Custom Field · confidence high

Creating an agreement for a document type other than Issue adds the service level fields to that type: as document fields when the type is a custom one, else as custom fields appended at the end. Missing fields are created. Existing ones are reset to the standard definition on custom types; on standard types only those that are custom fields are reset.

**Edge cases**

- Issue is skipped because it already has these fields.
- Deleting the agreement does not remove the fields.

**Evidence** [service_level_agreement.py L230–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L230-L241) `ServiceLevelAgreement.before_insert`; [service_level_agreement.py L256–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L256-L287) `ServiceLevelAgreement.create_docfields`; [service_level_agreement.py L289–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L289-L313) `ServiceLevelAgreement.create_custom_fields`; [service_level_agreement.py L315–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L315-L328) `ServiceLevelAgreement.reset_field_properties`

---

<a id="e-support-etc-270"></a>

### E-SUPPORT-ETC-270 · Definition of the service level fields

`data-model` · trigger `called-by: before_insert` · applies to Service Level Agreement · confidence high

The added fields are a collapsible Service Level section, the agreement link restricted to agreements of that type, priority (link to Issue Priority), response deadline, first response time stamp, hidden hold start, total hold duration, agreement status (First Response Due, Resolution Due, Fulfilled or Failed, default First Response Due), resolution deadline, hidden agreement creation time and resolution date; the outcome fields are read only.

**Edge cases**

- No `first_response_time`, `resolution_time` or `user_resolution_time` field is added, so on other document types those durations are recorded only if the type already has such fields.

**Evidence** [service_level_agreement.py L1035–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1035-L1104) `get_service_level_agreement_fields`; [service_level_agreement.py L799–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L799-L804) `set_resolution_time`; [service_level_agreement.py L606–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L606-L607) `handle_status_change.set_first_response`

---

<a id="e-support-etc-271"></a>

### E-SUPPORT-ETC-271 · Cache of document types with agreements

`automation` · trigger `after_insert, on_update, on_trash, cache clear` · applies to Service Level Agreement · confidence medium

The set of document types that have any agreement, enabled or not, is cached under `doctypes_with_active_sla` and rebuilt after an agreement is inserted, updated or deleted; it is also built on first use. A missing table during install or uninstall yields an empty set. Clearing the document cache also clears the cached list of enabled types.

**Edge cases**

- The deletion hook runs before the row is gone, so the deleted type may stay cached until the next rebuild.

**Evidence** [service_level_agreement.py L243–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L243-L244) `ServiceLevelAgreement.on_trash`; [service_level_agreement.py L246–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L246-L247) `ServiceLevelAgreement.after_insert`; [service_level_agreement.py L249–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L249-L250) `ServiceLevelAgreement.on_update`; [service_level_agreement.py L252–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L252-L254) `ServiceLevelAgreement.clear_cache`; [service_level_agreement.py L500–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L500-L506) `get_documents_with_active_service_level_agreement`; [service_level_agreement.py L509–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L509-L520) `set_documents_with_active_service_level_agreement`

---

<a id="e-support-etc-272"></a>

### E-SUPPORT-ETC-272 · Enabled agreement document types for the browser

`integration` · trigger `api: get_sla_doctypes; extend_bootinfo` · applies to Service Level Agreement · confidence high

The list of distinct document types of enabled agreements is cached and sent to every session in the boot information as `service_level_agreement_doctypes`. The method that returns the list is whitelisted and makes no permission check.

**Evidence** [service_level_agreement.py L1222–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1222-L1231) `get_sla_doctypes`; [service_level_agreement.py L1234–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1234-L1235) `add_sla_doctypes`; [hooks.py L786–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L786-L789) `<module>`

---

<a id="e-support-etc-273"></a>

### E-SUPPORT-ETC-273 · Daily expiry of agreements

`automation` · trigger `scheduler:daily (maintenance queue)` · applies to Service Level Agreement · confidence high

Every enabled agreement whose `end_date` is earlier than today is disabled directly in the database.

**Evidence** [service_level_agreement.py L331–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L331-L341) `check_agreement_status`; [hooks.py L584–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L584-L584) `<module>`

---

<a id="e-support-etc-274"></a>

### E-SUPPORT-ETC-274 · Choosing candidate agreements for a document

`calculation` · trigger `called-by: apply` · applies to Service Level Agreement, Issue · confidence high

With tracking off there is none. Candidates are enabled agreements of the document type; when the document has a priority, they must list that priority. Non-default candidates must have no entity type, or name the customer of the document, its customer group or an ancestor, or its territory or an ancestor; they must be valid today and their condition, if any, must be true for the document. Default agreements of the type only need the priority and date validity: neither entity nor condition is checked.

**Edge cases**

- Only the `customer` of the document is used to find entities. An error raised while a condition is evaluated is not caught, so it stops the save.

**Evidence** [service_level_agreement.py L344–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L344-L389) `get_active_service_level_agreement_for`; [service_level_agreement.py L402–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L402-L406) `is_valid_today`; [service_level_agreement.py L409–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L409-L412) `get_sla_entities`; [service_level_agreement.py L431–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L431-L438) `get_customer_group`; [service_level_agreement.py L441–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L441-L448) `get_customer_territory`

---

<a id="e-support-etc-275"></a>

### E-SUPPORT-ETC-275 · Ranking of candidate agreements

`calculation` · trigger `called-by: apply` · applies to Service Level Agreement · confidence high

Non-default candidates are ordered by how specific their entity is (customer, then customer groups from own to highest, then territories, then agreements without entity); default agreements come last. The agreement already on the document is kept if it is in this list; otherwise the first one is taken.

**Edge cases**

- Validity dates are inclusive of today.
- Ties between agreements of equal rank follow the query order.

**Evidence** [service_level_agreement.py L391–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L391-L399) `get_active_service_level_agreement_for`; [service_level_agreement.py L415–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L415-L420) `get_selected_or_first`

**Tests cited** `TestIssue.test_most_specific_sla_is_applied`

---

<a id="e-support-etc-276"></a>

### E-SUPPORT-ETC-276 · Applying agreements on every validation

`automation` · trigger `validate of every document (doc_events *)` · applies to all transactions, Service Level Agreement · confidence high

On validation of any document the agreement is applied unless a patch, migration, installation or setup wizard is running, the type has no agreement, or the document stays resolved. When no agreement qualifies, the agreement, response deadline, resolution deadline and agreement status are cleared.

**Edge cases**

- With tracking switched off no agreement qualifies, so saving a document of a type that has an agreement clears these four fields on it.

**Evidence** [service_level_agreement.py L523–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L523-L543) `apply`; [service_level_agreement.py L561–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L561-L565) `remove_sla_if_applied`; [hooks.py L430–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L430-L436) `<module>`; [service_level_agreement.py L345–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L345-L346) `get_active_service_level_agreement_for`

---

<a id="e-support-etc-277"></a>

### E-SUPPORT-ETC-277 · A document that stays resolved keeps its outcome

`state` · trigger `called-by: apply` · applies to Service Level Agreement · confidence high

A saved document with an agreement is not recalculated when its agreement, priority and agreement creation time are unchanged and both the stored and the new status are fulfilment statuses of the agreement.

**Evidence** [service_level_agreement.py L546–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L546-L558) `stays_resolved`

**Tests cited** `TestIssue.test_changing_sla_keeps_outcome_of_resolved_issues`

---

<a id="e-support-etc-278"></a>

### E-SUPPORT-ETC-278 · Processing steps when an agreement applies

`automation` · trigger `called-by: apply` · applies to Service Level Agreement · confidence high

A document without creation time gets the current time, also as agreement creation time where the field exists. The agreement name and, if empty, its default priority are set; then status change handling, deadline calculation and agreement status are run in that order.

**Evidence** [service_level_agreement.py L568–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L568-L581) `process_sla`

---

<a id="e-support-etc-279"></a>

### E-SUPPORT-ETC-279 · Hold and fulfilment statuses of an agreement

`data-model` · trigger `called-by: status handling` · applies to Service Level Agreement · confidence high

The fulfilment statuses are the rows of the fulfilled-on table of the agreement and the hold statuses the rows of its pause table. A status in neither is open.

**Evidence** [service_level_agreement.py L667–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L667-L673) `get_fulfillment_statuses`; [service_level_agreement.py L676–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L676-L682) `get_hold_statuses`; [service_level_agreement.py L597–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L597-L598) `handle_status_change`

---

<a id="e-support-etc-280"></a>

### E-SUPPORT-ETC-280 · First response stamp

`state` · trigger `called-by: handle_status_change` · applies to Service Level Agreement, Issue · confidence high

When a document with an agreement leaves an open status, or the first reply flag is set, an empty `first_responded_on` is stamped with now and the first response time is computed in support hours. If that stamp is after `response_by`, the assigned users are recorded as having failed.

**Edge cases**

- Without an agreement no first response is recorded.
- Status handling runs before the deadlines are calculated, so on a new document `response_by` may still be empty when it is compared.

**Evidence** [service_level_agreement.py L600–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L600-L609) `handle_status_change`; [service_level_agreement.py L621–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L621-L622) `handle_status_change`; [service_level_agreement.py L1025–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1025-L1032) `record_assigned_users_on_failure`; [service_level_agreement.py L600–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L600-L609) `handle_status_change.set_first_response`; [service_level_agreement.py L577–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L577-L581) `process_sla`

---

<a id="e-support-etc-281"></a>

### E-SUPPORT-ETC-281 · Status transitions between open, hold and fulfilled

`state` · trigger `called-by: handle_status_change` · applies to Service Level Agreement · confidence high

Open to hold stamps the hold start. Hold to open adds the hold duration and clears resolution data. Open to fulfilled stamps the resolution date and times. Fulfilled to open adds the time since resolution as hold and clears resolution data. Fulfilled to hold does the same and starts a new hold. Hold to fulfilled adds the hold duration and stamps resolution only when resolution tracking is on. Other combinations change nothing.

**Edge cases**

- A new document has no previous status, which counts as open.
- Open to fulfilled stamps resolution even when resolution tracking is off, unlike hold to fulfilled.

**Evidence** [service_level_agreement.py L624–664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L624-L664) `handle_status_change`

**Tests cited** `TestIssue.test_issue_open_after_closed`, `TestIssue.test_hold_time_when_closed_issue_is_reopened_as_replied`

---

<a id="e-support-etc-282"></a>

### E-SUPPORT-ETC-282 · Accumulating hold time

`calculation` · trigger `called-by: handle_status_change` · applies to Service Level Agreement · confidence high

On leaving a hold or a resolved state, the seconds from the resolution date, or else from the hold start, to now are added to `total_hold_time`, in wall clock time, and the hold start is cleared. The current time is the test override when set, else the clock.

**Formula**

total_hold_time = previous total + (now - (resolution date or hold start))

**Evidence** [service_level_agreement.py L587–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L587-L590) `handle_status_change`; [service_level_agreement.py L611–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L611-L619) `handle_status_change`; [service_level_agreement.py L611–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L611-L619) `handle_status_change.calculate_hold_hours`

**Tests cited** `TestIssue.test_hold_time_on_replied`

---

<a id="e-support-etc-283"></a>

### E-SUPPORT-ETC-283 · Resolution and user resolution time

`calculation` · trigger `called-by: handle_status_change` · applies to Service Level Agreement, Issue, Communication · confidence high

The resolution time is the elapsed seconds from the agreement creation time, or document creation, to the resolution date. The user resolution time subtracts customer waiting: in creation order, for each received message directly preceded by a sent one, the positive gap between them.

**Edge cases**

- Both are wall clock seconds, not working hours.
- Documents lacking the fields are skipped.
- The first message in the list is compared with the last one; a negative gap from that comparison is discarded.

**Formula**

user_resolution_time = resolution_time - sum(received.creation - preceding sent.creation)

**Evidence** [service_level_agreement.py L797–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L797-L825) `set_resolution_time`

---

<a id="e-support-etc-284"></a>

### E-SUPPORT-ETC-284 · Clearing resolution metrics

`state` · trigger `called-by: handle_status_change` · applies to Service Level Agreement · confidence high

Reopening or pausing a resolved document clears its resolution date, resolution time and user resolution time where those fields exist.

**Evidence** [service_level_agreement.py L857–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L857-L865) `reset_resolution_metrics`

---

<a id="e-support-etc-285"></a>

### E-SUPPORT-ETC-285 · Response and resolution deadlines

`calculation` · trigger `called-by: process_sla, on_communication_update` · applies to Service Level Agreement · confidence high

Allotted response and resolution times come from the priority row of the agreement for the document priority. The deadlines count from the agreement creation time, else the creation time. The response deadline is always set where the field exists; the resolution deadline only when resolution tracking is on.

**Refused when**

- The document priority has no row in the agreement, so loading it fails.

**Edge cases**

- A resumed hold moves the response deadline only while no first response has been made; the resolution deadline is always moved.

**Evidence** [service_level_agreement.py L685–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L685-L690) `update_response_and_resolution_metrics`; [service_level_agreement.py L828–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L828-L832) `get_response_and_resolution_duration`; [service_level_agreement.py L219–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L219-L228) `ServiceLevelAgreement.get_service_level_agreement_priority`; [service_level_agreement.py L928–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L928-L931) `set_response_by`; [service_level_agreement.py L934–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L934-L937) `set_resolution_by`

---

<a id="e-support-etc-286"></a>

### E-SUPPORT-ETC-286 · Adding working time to a start instant

`calculation` · trigger `called-by: deadline calculation` · applies to Service Level Agreement · confidence high

Zero or negative time returns the start. Otherwise the calendar is walked day by day: a day counts when its weekday has support hours and it is not in the holiday list. On the first day counting starts at the later of the start instant and opening time; on later days at opening time. If the remaining time fits before closing, the deadline is start of counting plus the remainder, else the whole available time is consumed and the next day is tried. Days with nothing left are skipped.

**Edge cases**

- A remainder of 86400 seconds or more at exit would place the deadline at closing time of the last day examined.
- With no usable support day the loop would not end.

**Porting notes**

- Holiday dates come from the holiday list of the agreement.

**Evidence** [service_level_agreement.py L698–747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L698-L747) `add_working_seconds`; [service_level_agreement.py L785–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L785-L794) `get_support_days`; [service_level_agreement.py L1186–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1186-L1187) `is_holiday`; [service_level_agreement.py L1190–1194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1190-L1194) `get_time_in_timedelta`; [service_level_agreement.py L693–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L693-L695) `get_expected_time_for`

---

<a id="e-support-etc-287"></a>

### E-SUPPORT-ETC-287 · Allotted time parameter

`validation` · trigger `called-by: get_expected_time_for` · applies to Service Level Agreement · confidence high

The allotted time is the `response_time` for the response parameter and the `resolution_time` for resolution; any other parameter is refused.

**Refused when**

- The parameter is neither response nor resolution.

**Evidence** [service_level_agreement.py L773–782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L773-L782) `get_allotted_seconds`

---

<a id="e-support-etc-288"></a>

### E-SUPPORT-ETC-288 · Working time between two instants

`calculation` · trigger `called-by: hold adjustment` · applies to Service Level Agreement · confidence high

For each date from the start date to the end date inclusive that is a support weekday and not a holiday, the overlap of that day support window with the interval is added; negative overlaps count as zero.

**Evidence** [service_level_agreement.py L750–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L750-L763) `get_working_seconds_between`; [service_level_agreement.py L766–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L766-L770) `get_working_seconds_on`

---

<a id="e-support-etc-289"></a>

### E-SUPPORT-ETC-289 · Moving deadlines for hold time

`calculation` · trigger `called-by: set_response_by, set_resolution_by` · applies to Service Level Agreement · confidence high

A deadline is the plain deadline plus, in working time, the delay of earlier holds and, when allowed, the hold ending with this save. Earlier delay is the working time between the previous saved deadline and what it would have been without holds, and is zero without a previous deadline or previous total hold time.

**Edge cases**

- The unheld deadline uses the previous agreement, priority and calendar; without an allotted time for them no earlier delay is applied.

**Evidence** [service_level_agreement.py L943–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L943-L949) `SLADeadline.__init__`; [service_level_agreement.py L951–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L951-L956) `SLADeadline.get`; [service_level_agreement.py L958–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L958-L969) `SLADeadline.get_previous_hold_seconds`; [service_level_agreement.py L983–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L983-L985) `SLADeadline.get_previous_deadline`; [service_level_agreement.py L999–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L999-L1012) `SLADeadline.get_previous_deadline_without_hold`

**Tests cited** `TestIssue.test_hold_moves_resolution_by_in_working_hours`, `TestIssue.test_switching_sla_keeps_hold_in_working_hours`

---

<a id="e-support-etc-290"></a>

### E-SUPPORT-ETC-290 · Delay added by the hold that ends now

`calculation` · trigger `called-by: deadline adjustment` · applies to Service Level Agreement · confidence high

The hold start of the saved document is its resolution date or else its pause time. It adds no delay when there is none, when the current document still carries a hold that began no later, or when it began at or after the previous deadline. Otherwise the working time from it to now is added.

**Evidence** [service_level_agreement.py L971–981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L971-L981) `SLADeadline.get_resumed_hold_seconds`; [service_level_agreement.py L1015–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1015-L1018) `get_hold_start`; [service_level_agreement.py L1021–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1021-L1022) `get_current_time`

---

<a id="e-support-etc-291"></a>

### E-SUPPORT-ETC-291 · Calendar used for earlier holds

`calculation` · trigger `called-by: deadline adjustment` · applies to Service Level Agreement · confidence high

Earlier holds are measured with the support hours and holiday list of the previously applied agreement; when there is none, it is the same one or it no longer exists, the current calendar is used.

**Evidence** [service_level_agreement.py L987–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L987-L997) `SLADeadline.get_previous_calendar`

---

<a id="e-support-etc-292"></a>

### E-SUPPORT-ETC-292 · Agreement status

`state` · trigger `called-by: process_sla, on_communication_update` · applies to Service Level Agreement · confidence high

Where the field exists, the status is Failed if the response deadline, or with resolution tracking the resolution deadline, was missed. Otherwise it is First Response Due without a first response, else Resolution Due while resolution tracking is on and unresolved, else Fulfilled.

**Evidence** [service_level_agreement.py L1115–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1115-L1133) `update_agreement_status`

---

<a id="e-support-etc-293"></a>

### E-SUPPORT-ETC-293 · When a deadline counts as missed

`calculation` · trigger `called-by: agreement status, overdue job` · applies to Service Level Agreement · confidence high

A missing deadline is never missed. Otherwise the reference instant is when the step was done, else the hold start, else now, and it is missed only if strictly later than the deadline.

**Evidence** [service_level_agreement.py L1136–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1136-L1143) `has_missed_deadline`

---

<a id="e-support-etc-294"></a>

### E-SUPPORT-ETC-294 · Recomputing agreement status for custom statuses

`integration` · trigger `called-by: custom scripts` · applies to Service Level Agreement · confidence high

A helper re-derives the agreement status of a document using the resolution setting of its agreement; nothing in the standard application calls it.

**Evidence** [service_level_agreement.py L1107–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1107-L1112) `update_agreement_status_on_custom_status`

---

<a id="e-support-etc-295"></a>

### E-SUPPORT-ETC-295 · Hourly failing of overdue documents

`automation` · trigger `scheduler:hourly` · applies to Service Level Agreement · confidence high

With tracking on, for each document type with an enabled agreement, documents with an agreement are selected whose status is First Response Due or Resolution Due and whose deadline is before the hold start, or now when not on hold. Each is reloaded with a row lock, rechecked, and set to Failed directly with a notification.

**Evidence** [service_level_agreement.py L1146–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1146-L1153) `fail_overdue_agreements`; [service_level_agreement.py L1156–1168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1156-L1168) `get_overdue_documents`; [service_level_agreement.py L1171–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1171-L1175) `fail_agreement_if_overdue`; [service_level_agreement.py L1178–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1178-L1183) `is_overdue`; [hooks.py L551–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L551-L555) `<module>`

**Tests cited** `TestIssue.test_overdue_agreement_fails_unless_on_hold`

---

<a id="e-support-etc-296"></a>

### E-SUPPORT-ETC-296 · Replies move agreement tracking

`state` · trigger `on_update of Communication` · applies to Service Level Agreement, Communication, Issue · confidence high

Comments are ignored, as are messages whose parent has no agreement. For a received message that turned the parent status to Open, the old status is first restored in the database so that the change is processed as a transition. For a sent message that just set the first response time stamp, the stamp is cleared and the first reply flag set. Other cases stop. Then status handling, deadlines and agreement status are recomputed and the parent saved without permission checks.

**Evidence** [service_level_agreement.py L869–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L869-L925) `on_communication_update`; [hooks.py L455–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L455-L461) `<module>`

---

<a id="e-support-etc-297"></a>

### E-SUPPORT-ETC-297 · Resetting an agreement

`state` · trigger `api: reset_service_level_agreement (POST)` · applies to Service Level Agreement, Comment · confidence high

Allowed only when `allow_resetting_service_level_agreement` is on and the user may write the document. An informational comment records the user and reason, the agreement creation time is set to now and the document saved, which recalculates the deadlines from that time.

**Refused when**

- Resetting is not enabled in Support Settings.
- The user may not write the document.

**Evidence** [service_level_agreement.py L835–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L835-L854) `reset_service_level_agreement`

---

<a id="e-support-etc-298"></a>

### E-SUPPORT-ETC-298 · Choices of priority and agreement on a form

`integration` · trigger `api: get_service_level_agreement_filters (form onload)` · applies to Service Level Agreement · confidence high

The caller needs read permission on the document type; with tracking off nothing is returned. It returns the priorities of the named agreement and the enabled agreements of the type that are default or, when a customer is given, have an empty entity or the customer, its groups or territories. Forms restrict the two pickers to these.

**Refused when**

- The user may not read the document type.

**Edge cases**

- Without a customer only default agreements are offered.
- Dates and conditions are not applied to this list.

**Evidence** [service_level_agreement.py L451–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L451-L485) `get_service_level_agreement_filters`; [utils.js L1326–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1326-L1365) `<module>`

---

<a id="e-support-etc-299"></a>

### E-SUPPORT-ETC-299 · Current time of a user

`integration` · trigger `api: get_user_time` · applies to User · confidence high

Returns the current time, without zone information, in the time zone of the given user, or the system zone when the user has none; an unknown zone name leaves it in UTC. It can be returned as text. No permission check is made.

**Evidence** [service_level_agreement.py L1217–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1217-L1219) `get_user_time`; [service_level_agreement.py L1197–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1197-L1199) `now_datetime`; [service_level_agreement.py L1202–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1202-L1210) `convert_utc_to_user_timezone`; [service_level_agreement.py L1213–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L1213-L1214) `get_tz`

---

<a id="e-support-etc-300"></a>

### E-SUPPORT-ETC-300 · Warranty claim validation order and customer requirement

`validation` · trigger `validate` · applies to Warranty Claim · confidence high

On each save the customer details are defaulted, a serial ownership warning is issued, cancelling is checked, and the customer is required for every user other than Guest. Resolution fields and the warranty or contract status are then set.

**Refused when**

- No customer is given by a signed in user.

**Evidence** [warranty_claim.py L52–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L52-L61) `WarrantyClaim.validate`

---

<a id="e-support-etc-301"></a>

### E-SUPPORT-ETC-301 · Resolution date of a warranty claim

`state` · trigger `validate` · applies to Warranty Claim · confidence high

A claim that changes to Closed without a resolution date gets the current time. A claim leaving Closed has its resolution date and resolver cleared.

**Evidence** [warranty_claim.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L63-L69) `WarrantyClaim.set_resolution`

---

<a id="e-support-etc-302"></a>

### E-SUPPORT-ETC-302 · Warranty or contract status of a claim

`calculation` · trigger `validate` · applies to Warranty Claim · confidence high

On every validation of a Warranty Claim that has a warranty expiry date (`warranty_expiry_date`) or a contract expiry date (`amc_expiry_date`), `warranty_amc_status` is recalculated as of the complaint date (`complaint_date`). It is Under Warranty if the warranty expiry is on or after the complaint date. Otherwise, if a contract expiry exists, it is Under AMC when that date is on or after the complaint date and Out of AMC when earlier. Otherwise (only an expired warranty date) it is Out of Warranty.

**Edge cases**

- Without either expiry date the value already on the claim is kept.
- With either date present, a value chosen by the user is overwritten.
- A missing complaint date is read as the current date.

**Evidence** [warranty_claim.py L71–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L71-L85) `WarrantyClaim.set_warranty_amc_status`; [warranty_claim.py L52–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L52-L61) `WarrantyClaim.validate`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestWarrantyClaim.test_warranty_status_is_taken_on_the_complaint_date`

---

<a id="e-support-etc-303"></a>

### E-SUPPORT-ETC-303 · Serial ownership warning on a claim

`validation` · trigger `validate` · applies to Warranty Claim, Serial No · confidence high

On validation, a claim that has both a serial number (`serial_no`) and a `customer`, and on which either of the two has changed, is checked against the Serial No record; on a new claim both count as changed. If the serial is delivered to a different customer, a warning names the serial and both customers. Otherwise, if the serial has no customer but has a `warehouse`, a warning says it is still in stock in that warehouse. The warning is shown in orange and never refuses the save.

**Edge cases**

- An unknown serial number gives no warning.
- A serial whose customer equals the claim customer gives no warning even if it has a warehouse, and so does a serial with neither customer nor warehouse.
- A claim without serial number or customer, or with neither changed, is not checked.

**Evidence** [warranty_claim.py L87–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L87-L95) `WarrantyClaim.warn_if_serial_no_not_delivered_to_customer`; [warranty_claim.py L97–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L97-L111) `WarrantyClaim.get_serial_no_ownership_warning`; [document.py L954–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L961) `Document.has_value_changed`

**Tests cited** `TestWarrantyClaim.test_warns_when_serial_no_is_not_delivered_to_the_claim_customer`

---

<a id="e-support-etc-304"></a>

### E-SUPPORT-ETC-304 · Cancelling a claim with visits

`validation` · trigger `validate` · applies to Warranty Claim, Maintenance Visit · confidence high

Changing the status to Cancelled is refused while any draft or submitted Maintenance Visit has a purpose row referring to the claim; cancelled visits do not block.

**Refused when**

- A draft or submitted maintenance visit refers to the claim; the visit names are listed.

**Evidence** [warranty_claim.py L55–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L55-L56) `WarrantyClaim.validate`; [warranty_claim.py L113–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L113-L122) `WarrantyClaim.validate_no_active_visits`

**Tests cited** `TestWarrantyClaim.test_cancel_blocked_by_active_maintenance_visit`

---

<a id="e-support-etc-305"></a>

### E-SUPPORT-ETC-305 · Maintenance visit from a warranty claim: blocked once fully completed

`integration` · trigger `api:erpnext.support.doctype.warranty_claim.warranty_claim.make_maintenance_visit` · applies to Warranty Claim, Maintenance Visit · confidence high

The callable method `make_maintenance_visit` creates a Maintenance Visit from a Warranty Claim only when no submitted visit with `completion_status` Fully Completed has a purpose row whose `prevdoc_docname` is the claim name. When such a visit exists the method returns nothing and raises no message. Draft, cancelled or not fully completed visits do not block. The method does not check the claim status.

**Conditions**

- No submitted, Fully Completed visit refers to the claim.

**Edge cases**

- The lookup matches the purpose row by document name only, not by `prevdoc_doctype`.

**Evidence** [warranty_claim.py L128–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L128-L157) `make_maintenance_visit`

---

<a id="e-support-etc-306"></a>

### E-SUPPORT-ETC-306 · Support report date range check

`validation` · trigger `report execution` · applies to First Response Time for Issues, Issue Analytics, Issue Summary · confidence high

The First Response Time for Issues, Issue Analytics, Issue Summary and Support Hour Distribution reports refuse to run when both `from_date` and `to_date` are given and `from_date` is later than `to_date`. Equal dates are accepted, and the comparison is skipped when either date is missing or no filters are passed.

**Refused when**

- The report is refused when the from date is after the to date; the user is told the from date must come before the to date.

**Evidence** [first_response_time_for_issues.py L13–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/first_response_time_for_issues/first_response_time_for_issues.py#L13-L14) `execute`; [issue_analytics.py L16–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L16-L19) `execute`; [issue_summary.py L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L14-L17) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [support_hour_distribution.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L24-L25) `execute`

---

<a id="e-support-etc-307"></a>

### E-SUPPORT-ETC-307 · First response time report

`report` · trigger `report: First Response Time for Issues` · applies to First Response Time for Issues · confidence high

For issues created between the two dates, inclusive, the report averages the calendar seconds from creation to `first_responded_on`, each timestamp floored to whole seconds, keeping only positive differences. Rows are one per creation date, newest first. Only issues the user may read are included, limited to the company when chosen. It deliberately ignores the stored working-time response field. The two columns are the creation date and the average, a duration, and the average is not rounded by the report.

**Edge cases**

- An issue without `first_responded_on` has no difference and is left out, as is one whose difference is zero or negative.
- A date with no qualifying issue has no row.

**Formula**

average(floor(first response time) - floor(creation time)) per creation date

**Evidence** [first_response_time_for_issues.py L13–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/first_response_time_for_issues/first_response_time_for_issues.py#L13-L45) `execute`; [first_response_time_for_issues.py L48–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/first_response_time_for_issues/first_response_time_for_issues.py#L48-L50) `get_epoch_seconds`; [first_response_time_for_issues.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/first_response_time_for_issues/first_response_time_for_issues.py#L53-L55) `get_permitted_issues`

**Tests cited** `TestFirstResponseTimeForIssues.test_average_uses_calendar_time_for_issues_with_and_without_sla`, `TestFirstResponseTimeForIssues.test_average_covers_only_permitted_issues_of_the_company`, `TestFirstResponseTimeForIssues.test_average_ignores_fractional_seconds_on_every_database`

---

<a id="e-support-etc-308"></a>

### E-SUPPORT-ETC-308 · Issue analytics: period ranges

`calculation` · trigger `report: Issue Analytics` · applies to Issue Analytics · confidence high

The period ends of Issue Analytics are built from `from_date` and `to_date`. The start is first moved back: to the first day of its month for Monthly, of its calendar quarter for Quarterly, to the start of its fiscal year for Yearly, and otherwise to the Monday on or before it. Weekly periods are 7 days long; other periods are 1, 3, 6 or 12 months long for Monthly, Quarterly, Half-Yearly and Yearly. Periods follow each other without gaps, and the one that would pass `to_date` is cut at it.

**Steps**

1. Move the start date back according to `range`.
2. Take the period end as start plus 6 days (Weekly) or start plus the month increment minus one day.
3. Cap the end at `to_date`, record it, and continue from the next day until the recorded end equals `to_date`.

**Refused when**

- With the Yearly range the report is refused when no fiscal year contains `from_date`.

**Edge cases**

- Half-Yearly is not one of the range choices in the browser; when passed it starts on a Monday and runs in blocks of 6 months.
- The quarter is the calendar quarter, not the fiscal one.
- Issues are still read from `from_date`, so moving the start back does not add earlier issues to the first period.

**Evidence** [issue_analytics.py L23–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L23-L26) `IssueAnalytics.__init__`; [issue_analytics.py L123–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L123-L155) `IssueAnalytics.get_period_date_ranges`; [issue_analytics.py L172–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L172-L174) `IssueAnalytics.get_common_filters`; [utils.py L121–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L121-L143) `get_fiscal_years`; [issue_analytics.js L36–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.js#L36-L47) `<module>`

**Tests cited** `TestIssueAnalytics.test_quarterly_issue_count_from_mid_quarter`

---

<a id="e-support-etc-309"></a>

### E-SUPPORT-ETC-309 · Issue analytics: period labels

`report` · trigger `report: Issue Analytics` · applies to Issue Analytics · confidence high

Each period is labelled from its end date. Weekly labels are the word Week and the ISO week number, followed by the ISO week-year when the period end dates fall in more than one ISO year. Monthly labels are the three-letter month name, Quarterly labels the word Quarter and the calendar quarter number, and any other range uses the fiscal year name. For every range except Weekly and Yearly the calendar year of the end date is appended when `from_date` and `to_date` lie in different calendar years.

**Refused when**

- A yearly or half-yearly label is refused when no fiscal year contains the period end date.

**Edge cases**

- The fiscal year used in a label is found by date only: the company filter is passed in the position of a fiscal year name, so it does not restrict the fiscal years to that company.

**Evidence** [issue_analytics.py L94–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L94-L114) `IssueAnalytics.get_period`; [issue_analytics.py L116–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L116-L121) `IssueAnalytics.get_week`; [issue_analytics.py L155–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L155-L155) `IssueAnalytics.get_period_date_ranges`; [utils.py L66–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L88) `get_fiscal_year`; [utils.py L115–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L143) `get_fiscal_years`

**Tests cited** `TestIssueAnalytics.test_weekly_periods_of_a_year_ending_in_next_iso_year`, `TestIssueAnalytics.test_weekly_issue_count_across_year_end`

---

<a id="e-support-etc-310"></a>

### E-SUPPORT-ETC-310 · Issue analytics: issues counted

`report` · trigger `report: Issue Analytics` · applies to Issue Analytics · confidence high

Issues the user may list whose opening date lies between the two dates are read, further restricted by company, status, priority, customer and project when given, and by assignee with a substring match on the assignment list.

**Edge cases**

- The assignee text is not escaped for pattern characters here, unlike in the summary report.

**Evidence** [issue_analytics.py L90–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L90-L92) `IssueAnalytics.get_data`; [issue_analytics.py L157–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L157-L170) `IssueAnalytics.get_issues`; [issue_analytics.py L172–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L172-L183) `IssueAnalytics.get_common_filters`

**Tests cited** `TestIssueAnalytics.test_issue_count_respects_user_permissions`

---

<a id="e-support-etc-311"></a>

### E-SUPPORT-ETC-311 · Issue analytics: counting and columns

`calculation` · trigger `report: Issue Analytics` · applies to Issue Analytics · confidence high

Issue Analytics counts each issue once in the first period whose end date is on or after its opening date, under its value of the grouping field, an empty value becoming Not Specified. Grouped by Assigned To, the assignment list `_assign` is parsed and the issue counts once for every assignee, or under Not Assigned when the list is empty. Rows appear in the order in which their group was first met, hold one count per period (0 when none) and a total of those counts. Columns are the grouping entity (Customer, User, Issue Type or Issue Priority), one integer column per period and Total. A Not Assigned row carries no `user_doctype`, so it shows as plain text instead of a user link.

**Edge cases**

- With assignee grouping the column totals can exceed the number of issues.
- Periods with the same label share one count, one column name and are added to the total once per period end.
- A `based_on` value other than the four gets no entity column, and the report fails when it has issues to show.

**Formula**

row total = sum over the period columns of the count stored under each period label

**Evidence** [issue_analytics.py L211–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L211-L229) `IssueAnalytics.get_periodic_data`; [issue_analytics.py L231–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L231-L234) `IssueAnalytics.get_period_of`; [issue_analytics.py L185–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L185-L209) `IssueAnalytics.get_rows`; [issue_analytics.py L35–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L35-L88) `IssueAnalytics.get_columns`

**Tests cited** `TestIssueAnalytics.test_assigned_to_matches_whole_user_and_lists_unassigned`, `TestIssueAnalytics.test_issue_count_over_a_long_weekly_range`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-312"></a>

### E-SUPPORT-ETC-312 · Issue analytics: run and chart

`report` · trigger `report: Issue Analytics` · applies to Issue Analytics · confidence high

The Issue Analytics report returns its columns, rows, no message and a line chart. The chart labels are the labels of all columns except the first and the last, which are the period columns, and the chart starts with no data series; series are added when rows are ticked in the browser.

**Evidence** [issue_analytics.py L28–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L28-L33) `IssueAnalytics.run`; [issue_analytics.py L236–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L236-L239) `IssueAnalytics.get_chart_data`

---

<a id="e-support-etc-318"></a>

### E-SUPPORT-ETC-318 · Issue Summary: run order and filters offered

`report` · trigger `report:Issue Summary` · applies to Issue · confidence high

The Issue Summary report, after the date check of [E-SUPPORT-ETC-306](/kb/rules/e-support-etc-3/#e-support-etc-306), builds in order the columns, the data rows, the chart and the summary figures, and returns no message. In the browser the filters `company`, `based_on`, `from_date` and `to_date` are required: `based_on` offers Customer, Issue Type, Issue Priority and Assigned To and defaults to Customer, the company defaults to the user default and the dates default to the global `year_start_date` and `year_end_date`.

**Edge cases**

- The server does not require the browser-required filters; a call without them reaches the query with empty values.

**Evidence** [issue_summary.py L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L14-L17) `execute`; [issue_summary.py L24–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L24-L30) `IssueSummary.run`; [issue_summary.js L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.js#L4-L36) `<module>`

---

<a id="e-support-etc-319"></a>

### E-SUPPORT-ETC-319 · Issue Summary: columns

`report` · trigger `report:Issue Summary` · applies to Issue · confidence high

The first column depends on the `based_on` filter: Customer (link to Customer, field `customer`), Assigned To (link to User, labelled User, field `user`), Issue Type (link, field `issue_type`) or Issue Priority (link, field `priority`). It is followed by one integer column for each of the five fixed statuses Open, Replied, On Hold, Resolved and Closed, then the total number of issues (`total_issues`), then four integer columns for the SLA statuses `failed`, `fulfilled`, `first_response_due` and `resolution_due` (labelled SLA Failed, SLA Fulfilled, First Response Due and Resolution Due), then five duration columns: average first response time, response time, hold time, resolution time and user resolution time. A `based_on` value outside the four gets no first column.

**Edge cases**

- A status outside the five fixed ones has no column, although such issues still count in the total.
- With such a value and at least one issue read, building the rows fails because no row is started for an unknown grouping.

**Evidence** [issue_summary.py L32–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L32-L110) `IssueSummary.get_columns`; [issue_summary.py L161–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L161-L173) `IssueSummary.get_rows`

---

<a id="e-support-etc-320"></a>

### E-SUPPORT-ETC-320 · Issue Summary: which issues are read

`report` · trigger `report:Issue Summary` · applies to Issue · confidence high

The report reads Issue records through the permission-checked list query, so a user sees only the issues they may read. The opening date (`opening_date`) must lie between `from_date` and `to_date`. Each of the filters `company`, `status`, `priority`, `customer` and `project` is applied as an equality only when it has a value. The query returns the grouping field, the name, opening date, status, the five time measures (`avg_response_time`, `first_response_time`, `total_hold_time`, `user_resolution_time`, `resolution_time`), `agreement_status` and `service_level_agreement`; no ordering or row limit is stated. The grouping field is `customer`, `issue_type`, `priority` or `_assign` according to `based_on`.

**Evidence** [issue_summary.py L116–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L116-L141) `IssueSummary.get_issues`; [issue_summary.py L143–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L143-L155) `IssueSummary.get_common_filters`; [issue_summary.py L112–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L112-L114) `IssueSummary.get_data`

**Tests cited** `TestIssueSummary.test_counts_only_issues_the_user_may_read`

---

<a id="e-support-etc-321"></a>

### E-SUPPORT-ETC-321 · Issue Summary: assignee filter matches one user exactly

`report` · trigger `report:Issue Summary` · applies to Issue · confidence high

When the `assigned_to` filter has a value, the report keeps issues whose stored assignment list (`_assign`, a JSON text of user ids) contains that user id enclosed in double quotes. The percent and underscore characters in the id are escaped first, so they match literally and not as wildcards. A user id that merely contains the chosen id as a part does not match.

**Evidence** [issue_summary.py L147–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L147-L149) `IssueSummary.get_common_filters`

**Tests cited** `TestIssueSummary.test_assigned_to_filter_matches_the_user_exactly`, `TestIssueSummary.test_assigned_to_filter_matches_wildcard_characters_literally`

---

<a id="e-support-etc-322"></a>

### E-SUPPORT-ETC-322 · Issue Summary: counting by Customer, Issue Type or Issue Priority

`calculation` · trigger `report:Issue Summary` · applies to Issue · confidence high

When `based_on` is not Assigned To, each issue is counted once under its value of the grouping field; an empty or missing value is grouped under Not Specified. For that group the count of the issue status is raised by 1 and `total_issues` is raised by 1. Groups appear in the order in which their first issue was returned.

**Evidence** [issue_summary.py L187–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L187-L222) `IssueSummary.get_summary_data`

---

<a id="e-support-etc-323"></a>

### E-SUPPORT-ETC-323 · Issue Summary: counting by assignee

`calculation` · trigger `report:Issue Summary` · applies to Issue · confidence high

When `based_on` is Assigned To, the assignment list `_assign` of each issue is parsed and the issue is counted once for every user in it, raising that user's status count and `total_issues` by 1 and the SLA status count when it applies. Issues with no assignment are left out altogether; no Not Specified row is made for them.

**Edge cases**

- An issue with several assignees appears in several rows, so the column totals and the summary figures count it more than once.

**Evidence** [issue_summary.py L190–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L190-L206) `IssueSummary.get_summary_data`

---

<a id="e-support-etc-324"></a>

### E-SUPPORT-ETC-324 · Issue Summary: SLA status counts only for issues under an agreement

`calculation` · trigger `report:Issue Summary` · applies to Issue · confidence medium

An issue adds to an SLA status column only when it has a `service_level_agreement`. Its `agreement_status` is then converted to a field name (lower case with underscores) and counted under it, which feeds the columns `first_response_due`, `resolution_due`, `fulfilled` and `failed`. An issue without an agreement is counted by status and in the total but in no SLA column, even if it carries a default agreement status.

**Edge cases**

- An issue with an agreement but an empty `agreement_status` makes the field name conversion fail, so the report errors.

**Evidence** [issue_summary.py L191–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L191-L194) `IssueSummary.get_summary_data`; [issue_summary.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L217-L219) `IssueSummary.get_summary_data`; [issue_summary.py L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L89-L97) `IssueSummary.get_columns`

**Tests cited** `TestIssueSummary.test_sla_statuses_count_only_issues_with_an_sla`

---

<a id="e-support-etc-325"></a>

### E-SUPPORT-ETC-325 · Issue Summary: rows and number coercion

`calculation` · trigger `report:Issue Summary` · applies to Issue · confidence high

One row is produced per group. Each of the five status counts is converted to a number with a missing count read as 0; `total_issues` is copied as counted; each SLA count and each of the five averages is converted with a rounding precision of 0.0, which the framework turns into 0 decimal places. The averages are therefore shown rounded to whole seconds, using the system rounding method, which is legacy banker's rounding when none is set. A missing average becomes 0.

**Porting notes**

- A 0 shown in an average column can mean either a true zero or that no issue of the group has the measure.

**Evidence** [issue_summary.py L157–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L157-L185) `IssueSummary.get_rows`; [data.py L1155–1157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1155-L1157) `flt`; [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `rounded`

---

<a id="e-support-etc-326"></a>

### E-SUPPORT-ETC-326 · Issue Summary: averages by Customer, Issue Type or Issue Priority

`calculation` · trigger `report:Issue Summary` · applies to Issue · confidence high

When at least one issue was read and `based_on` is not Assigned To, a second database query over exactly those issue names groups them by the grouping field and takes the database average of `first_response_time`, `avg_response_time`, `total_hold_time`, `resolution_time` and `user_resolution_time`. A database average ignores unset (null) values and includes zeros. The five fields are of type Duration, which the framework does not force to be non-null, and they declare no default, so a field that was never set is stored as null and does not lower the average. A null average is stored as 0, and a group with an empty value is renamed Not Specified. With no issues the query is not run.

**Edge cases**

- If the database returns both a null group and an empty-text group, both map to Not Specified and the one processed last overwrites the averages of the other, although their counts were added together.

**Porting notes**

- The second query applies no permission check of its own; it relies on the names returned by the first, permission-checked query. The grouping column name is inserted into the query text.

**Evidence** [issue_summary.py L224–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L224-L278) `IssueSummary.get_metrics_data`; [schema.py L183–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L183-L183) `<module>`; [schema.py L223–255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L223-L255) `DbColumn.get_definition`; [document.py L2708–2714](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2708-L2714) `Document.get_valid_dict`; [issue.json L336–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L336-L381) `<module>`

---

<a id="e-support-etc-327"></a>

### E-SUPPORT-ETC-327 · Issue Summary: averages by assignee

`calculation` · trigger `report:Issue Summary` · applies to Issue · confidence high

When `based_on` is Assigned To, the averages are computed in the report itself, one measure at a time. For every issue in which the measure is not null, its value is added to the list of each assignee of that issue (none when `_assign` is empty); each user's average is the sum of the list divided by its length. A user with no value for a measure gets no figure, which the row later shows as 0. The measures map to the fields `avg_response_time`, `first_response_time`, `total_hold_time`, `resolution_time` and `user_resolution_time`.

**Formula**

average(user, measure) = sum(non-null values) / count(non-null values)

**Evidence** [issue_summary.py L280–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L280-L297) `IssueSummary.set_metrics_by_assignee`; [issue_summary.py L240–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L240-L242) `IssueSummary.get_metrics_data`

**Tests cited** `TestIssueSummary.test_assignee_averages_skip_issues_without_the_metric`

---

<a id="e-support-etc-328"></a>

### E-SUPPORT-ETC-328 · Issue Summary: stacked bar chart of the first 30 groups

`report` · trigger `report:Issue Summary` · applies to Issue · confidence high

The chart is a stacked bar chart with one bar per data row, labelled by the grouping value (the `user` field for Assigned To), and five series: Open, Replied, On Hold, Resolved and Closed. Only the first 30 rows, in row order, are plotted; rows are not sorted by count first.

**Evidence** [issue_summary.py L299–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L299-L335) `IssueSummary.get_chart_data`

---

<a id="e-support-etc-329"></a>

### E-SUPPORT-ETC-329 · Issue Summary: summary figures

`report` · trigger `report:Issue Summary` · applies to Issue · confidence high

Above the table the report shows five integer totals, the sums over all data rows (including rows left out of the chart) of the Open (red), Replied (grey), On Hold (grey), Resolved (green) and Closed (green) counts.

**Edge cases**

- With Assigned To grouping an issue with several assignees is counted once per assignee in these totals.

**Evidence** [issue_summary.py L337–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L337-L384) `IssueSummary.get_report_summary`

---

<a id="e-support-etc-330"></a>

### E-SUPPORT-ETC-330 · Support reports: roles that may open them

`permission` · trigger `report:Issue Summary` · applies to Issue · confidence high

All four support reports are attached to the Issue document type. First Response Time for Issues, Issue Analytics and Issue Summary list one role, Support Team. Support Hour Distribution lists Support Team and System Manager.

**Evidence** [issue_summary.json L18–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.json#L18-L27) `<module>`; [issue_summary.py L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.py#L14-L17) `execute`; [first_response_time_for_issues.json L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/first_response_time_for_issues/first_response_time_for_issues.json#L19-L26) `<module>`; [issue_analytics.json L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.json#L19-L26) `<module>`; [support_hour_distribution.json L17–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.json#L17-L27) `<module>`

---

<a id="e-support-etc-331"></a>

### E-SUPPORT-ETC-331 · Support Hour Distribution: filters and defaults

`report` · trigger `report:Support Hour Distribution` · applies to Issue · confidence high

The Support Hour Distribution report, after the date check of [E-SUPPORT-ETC-306](/kb/rules/e-support-etc-3/#e-support-etc-306), sets an empty `periodicity` filter to Daily, which nothing else reads. In the browser `from_date` and `to_date` are required and default to today, and `company` is optional. The report returns the date and time-slot columns, one row per date, no message and a chart.

**Evidence** [support_hour_distribution.py L24–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L24-L34) `execute`; [support_hour_distribution.js L4–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.js#L4-L27) `<module>`

---

<a id="e-support-etc-332"></a>

### E-SUPPORT-ETC-332 · Support Hour Distribution: one row per day with eight three-hour counts

`calculation` · trigger `report:Support Hour Distribution` · applies to Issue · confidence high

For every calendar date from `from_date` to `to_date`, both included, the report counts issues created in each of eight slots starting at 00:00, 03:00, 06:00, 09:00, 12:00, 15:00, 18:00 and 21:00. Each slot ends 3 hours after it starts, so the last one ends at midnight. A date with no issues still gets a row of zeros. Each slot count is also added to a running total for that slot over the whole period. How one slot is counted, including its boundaries, the `company` filter and the restriction to issues the user may read, is defined in [E-SUPPORT-ETC-333](/kb/rules/e-support-etc-3/#e-support-etc-333).

**Porting notes**

- The report runs eight count queries for every date in the range, so long ranges are expensive.

**Evidence** [support_hour_distribution.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L12-L21) `<module>`; [support_hour_distribution.py L37–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L37-L54) `get_data`

**Tests cited** `TestSupportHourDistribution.test_late_evening_issues_count_in_the_last_slot`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-support-etc-333"></a>

### E-SUPPORT-ETC-333 · Support Hour Distribution: how one slot is counted

`calculation` · trigger `report:Support Hour Distribution` · applies to Issue · confidence high

A slot counts Issue records whose creation time (`creation`) is at or after the slot start and strictly before the slot end, so an issue on a boundary is counted once, in the later slot. When the `company` filter is set only that company's issues count. The count uses the permission-checked list query, so it covers only issues the user may read. Status and opening date play no part.

**Evidence** [support_hour_distribution.py L57–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L57-L62) `get_hours_count`

**Tests cited** `TestSupportHourDistribution.test_issue_on_a_slot_boundary_counts_once`, `TestSupportHourDistribution.test_counts_only_issues_the_user_may_read`

---

<a id="e-support-etc-334"></a>

### E-SUPPORT-ETC-334 · Support Hour Distribution: columns and line chart

`report` · trigger `report:Support Hour Distribution` · applies to Issue · confidence high

The table has a date column followed by eight columns, one for each three-hour slot from 12AM - 3AM to 9PM - 12AM, typed as text. The chart is a line chart over the eight slot labels showing, for each, the total count over all dates of the period, 0 when a slot has no total.

**Evidence** [support_hour_distribution.py L65–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L65-L80) `get_columns`; [support_hour_distribution.py L83–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L83-L103) `get_chart_data`

---

<a id="e-support-etc-335"></a>

### E-SUPPORT-ETC-335 · Call Log validation: duplicate links removed and agent reassigned on transfer

`automation` · trigger `validate` · applies to Call Log · confidence high

Every validation of a Call Log removes repeated rows from its `links` table, keeping the first occurrence of each pair of document type and name. Then, only when the record already exists, the call is Incoming (`type`) and the called number (`to`) has changed, the receiving employee is looked up again from the new number.

**Edge cases**

- If no employee matches the new number, the previous receiver and user id are kept.

**Evidence** [call_log.py L55–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L55-L58) `CallLog.validate`; [call_log.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L102-L103) `CallLog.is_incoming_call`; [dynamic_link.py L32–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/dynamic_link/dynamic_link.py#L32-L44) `deduplicate_dynamic_links`

**Tests cited** `TestCallLog.test_transferred_call_is_stored_with_the_new_agent`

---

<a id="e-support-etc-336"></a>

### E-SUPPORT-ETC-336 · Receiving employee of a call

`defaulting` · trigger `called-by: CallLog.validate, CallLog.before_insert` · applies to Call Log · confidence high

The employees matching the called number (`to`) are looked up and, when at least one is found, the first one of the result is written to `call_received_by` and its user id to `employee_user_id`. When none is found both fields are left as they were.

**Edge cases**

- When several employees share the number the choice follows the query order, which the code does not specify.

**Evidence** [call_log.py L150–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L150-L153) `CallLog.update_received_by`

---

<a id="e-support-etc-337"></a>

### E-SUPPORT-ETC-337 · New call: link contacts, customer and leads of the other party

`automation` · trigger `before_insert` · applies to Call Log · confidence high

Before a Call Log is inserted, the other party's number is taken from `from` for an Incoming call and from `to` for any other call. Every Contact with a matching number is added to `links`, followed for each contact by its Customer when it has one, and then every Lead with a matching number is added. For an Incoming call the receiving employee is then set from the called number.

**Evidence** [call_log.py L60–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L60-L73) `CallLog.before_insert`; [call_log.py L105–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L105-L106) `CallLog.add_link`

**Tests cited** `TestCallLog.test_call_links_all_contacts_and_leads_with_formatted_numbers`

---

<a id="e-support-etc-338"></a>

### E-SUPPORT-ETC-338 · Customer taken from a linked contact

`defaulting` · trigger `called-by: CallLog.before_insert, link_existing_conversations` · applies to Call Log · confidence high

For a given contact the system reads one Dynamic Link row of that Contact that points to a Customer. When there is one, the `customer` field of the call is filled with it only if still empty, and a Customer link is appended to `links`. A contact without a customer changes nothing.

**Edge cases**

- A contact linked to several customers contributes only the one row the query returns; with several contacts, the first customer found stays in the field while later customers are still added as links.

**Evidence** [call_log.py L108–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L108-L116) `CallLog.link_customer_of_contact`

**Tests cited** `TestCallLog.test_call_from_customer_contact_links_the_customer`

---

<a id="e-support-etc-339"></a>

### E-SUPPORT-ETC-339 · Incoming call popup: who is shown the popup

`automation` · trigger `after_insert, on_update` · applies to Call Log · confidence high

A popup is raised only for an Incoming call. The users scheduled for the communication medium of the call (`medium`) are intersected with the user ids of the employees whose number matches the called number (`to`), and each user in the intersection receives the realtime event `show_call_popup` carrying the call record. When matching employees exist but none is scheduled, a comment saying so is added to the call. When the site runs in developer mode, a comment listing the scheduled users, the matching users and the chosen users is added as well. When no employee matches, nothing is published and no comment about scheduling is added.

**Evidence** [call_log.py L118–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L118-L142) `CallLog.trigger_call_popup`; [call_log.py L75–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L75-L76) `CallLog.after_insert`; [call_log.py L90–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L90-L92) `CallLog.on_update`

---

<a id="e-support-etc-340"></a>

### E-SUPPORT-ETC-340 · Users scheduled to receive call popups for a medium

`calculation` · trigger `called-by: CallLog.trigger_call_popup` · applies to Call Log, Communication Medium · confidence high

With no communication medium, or a medium marked `disabled`, nobody is scheduled. Otherwise the timeslot rows of the medium for the current weekday whose `from_time` is not after and `to_time` not before the current time give the employee groups; when there is none, the medium's `catch_all` group is used if set. The result is the set of user ids of the members of those groups whose Employee record is Active and has a user id.

**Settings**

- Communication Medium: `disabled` suppresses popups; `catch_all` is the fallback group outside all timeslots; its timeslot rows schedule the groups.

**Edge cases**

- Both ends of a timeslot are inclusive.
- The times and weekday are those of the site clock.
- When no Communication Medium record of that name exists, the timeslots are still read but there is no `catch_all` fallback.

**Evidence** [utils.py L20–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L20-L61) `get_scheduled_employees_for_popup`; [call_log.py L118–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L118-L127) `CallLog.trigger_call_popup`

---

<a id="e-support-etc-341"></a>

### E-SUPPORT-ETC-341 · Incoming call popup window in the browser

`integration` · trigger `client` · applies to Call Log · confidence medium

On the event `show_call_popup` the browser updates and shows the open popup when it is for the same call record, and otherwise creates a new one, which plays the incoming call sound. The title follows the call status: Ringing or empty shows an incoming call from the linked contact or else the caller number, In Progress shows connected, No Answer or Missed shows missed, Completed, Busy or Failed shows ended, and any other status is shown as is. When the ended or missed event arrives, the popup plays a disconnect sound, updates, stops listening, and after 60000 milliseconds closes itself unless a summary has been typed. Saving does nothing without a summary; the call type list offers only submitted call types, and a successful save closes the popup.

**Evidence** [call_popup.js L8–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L8-L108) `CallPopup`; [call_popup.js L150–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L150-L204) `CallPopup`; [call_popup.js L228–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L228-L237) `<module>`; [call_log.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L141-L142) `CallLog.trigger_call_popup`

---

<a id="e-support-etc-342"></a>

### E-SUPPORT-ETC-342 · Notification when a ringing or ongoing call is moved to another number

`automation` · trigger `on_update` · applies to Call Log · confidence high

On each update of an existing call, the call counts as missed by the previous agents when the called number (`to`) differs from the value before the save and the new status is not one of No Answer, Completed, Busy or Failed. The agents of the previous version then get the missed event, and the popup is raised again for the new number. Nothing happens on the first insert, when there is no earlier version.

**Porting notes**

- The code itself notes that detecting a missed call by a changed number suits one telephony provider and not necessarily others.

**Evidence** [call_log.py L78–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L78-L95) `CallLog.on_update`; [call_log.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L79-L81) `CallLog.on_update._is_call_missed`; [call_log.py L21–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L21-L22) `<module>`

---

<a id="e-support-etc-343"></a>

### E-SUPPORT-ETC-343 · Notification when a call ends

`automation` · trigger `on_update` · applies to Call Log · confidence high

When the status before the save was not one of No Answer, Completed, Busy or Failed and the new status is one of them, the agents of the previous version of the call are sent the ended event. The test is independent of the missed-call test, and a later update of an already ended call sends nothing.

**Evidence** [call_log.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L86-L95) `CallLog.on_update`; [call_log.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L83-L84) `CallLog.on_update._is_call_ended`; [call_log.py L21–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L21-L21) `<module>`

**Tests cited** `TestCallLog.test_call_status_events_go_only_to_agents_of_the_call`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-344"></a>

### E-SUPPORT-ETC-344 · Which users are agents of a call and receive its status events

`automation` · trigger `called-by: CallLog.on_update` · applies to Call Log · confidence high

The agents of a call are, for an Incoming call, the set of user ids of all employees whose number matches `to`; any other call has none. Each of them is sent a realtime event named from the call `id` and the event kind (missed or ended), carrying the current record. The popup schedule is deliberately not consulted, so an agent whose slot ended during the call still has the popup closed.

**Evidence** [call_log.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L97-L100) `CallLog.notify_call_agents`; [call_log.py L144–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L144-L148) `CallLog.get_agent_emails`

**Tests cited** `TestCallLog.test_call_status_events_go_only_to_agents_of_the_call`

---

<a id="e-support-etc-345"></a>

### E-SUPPORT-ETC-345 · Saving a call summary and call type

`permission` · trigger `api:erpnext.telephony.doctype.call_log.call_log.add_call_summary_and_call_type` · applies to Call Log · confidence high

A POST-only method, used by the incoming call popup, records a summary on a Call Log. It first validates the call type, then loads the call and requires read permission on it. Write permission is also required unless the session user is the call's `employee_user_id`. The call type is stored in `type_of_call` only when one is given, the `summary` field is replaced by the new text, the record is saved without a further permission check, and a comment headed Call Summary with the text is added.

**Refused when**

- Refused when a call type is given that is not submitted or does not exist.
- Refused by the framework when the user may not read the call.
- Refused by the framework when a user other than the receiving user lacks write permission.

**Edge cases**

- An empty call type leaves an earlier type unchanged.
- The summary is concatenated into the comment markup without escaping in this method.

**Evidence** [call_log.py L156–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L156-L169) `add_call_summary_and_call_type`; [call_popup.js L172–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L172-L182) `CallPopup`

**Tests cited** `TestCallLog.test_agent_can_save_summary_of_own_call`, `TestCallLog.test_summary_can_be_saved_without_call_type`

---

<a id="e-support-etc-346"></a>

### E-SUPPORT-ETC-346 · Call type must be submitted

`validation` · trigger `called-by: add_call_summary_and_call_type` · applies to Call Log, Telephony Call Type · confidence high

A call type passed with a summary must be a Telephony Call Type whose document status is 1 (submitted). A draft, cancelled or unknown type is refused; no value skips the check.

**Refused when**

- The call type is not submitted: the user is told so, naming the type.

**Edge cases**

- The check is made only by the summary method; a type set by an ordinary save is not checked by it.

**Evidence** [call_log.py L207–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L207-L209) `validate_call_type`

---

<a id="e-support-etc-347"></a>

### E-SUPPORT-ETC-347 · Reading a single call log

`permission` · trigger `called-by: framework permission check on Call Log` · applies to Call Log · confidence high

A user may access a Call Log when the user is its `employee_user_id`, or holds read permission on Call Log through a role other than Employee. Otherwise access is allowed by this check only when the call has a `call_received_by` employee and the user has at least one Employee user permission that applies to Call Log; the framework's own user permission filtering then decides which employees those are. The kind of access asked for is not looked at, so the same test applies to every action.

**Evidence** [call_log.py L172–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L172-L179) `has_permission`; [hooks.py L371–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L371-L372) `<module>`; [call_log.py L172–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L172-L172) `has_permission`

**Tests cited** `TestCallLog.test_unassigned_call_is_visible_only_to_its_agent_and_privileged_roles`

---

<a id="e-support-etc-348"></a>

### E-SUPPORT-ETC-348 · Listing call logs

`permission` · trigger `called-by: framework list queries on Call Log` · applies to Call Log · confidence high

List queries are not restricted for a user who reads call logs through a role other than Employee. For anyone else they are limited to calls whose `employee_user_id` is the user; if the user also has an Employee user permission applying to Call Log, calls with a non-empty `call_received_by` are included too, subject to the framework's user permission filter.

**Evidence** [call_log.py L182–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L182-L191) `get_permission_query_conditions`; [hooks.py L350–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L350-L352) `<module>`

**Tests cited** `TestCallLog.test_unassigned_call_is_visible_only_to_its_agent_and_privileged_roles`

---

<a id="e-support-etc-349"></a>

### E-SUPPORT-ETC-349 · What counts as unrestricted access and as an Employee user permission

`permission` · trigger `called-by: has_permission, get_permission_query_conditions` · applies to Call Log · confidence high

Unrestricted access means that among the user's valid permission rules for Call Log (custom rules replace the standard ones when they exist, permission level 0 only) at least one grants read and belongs to a role other than Employee. An Employee user permission counts when it has no restriction to a document type, or is restricted to Call Log.

**Evidence** [call_log.py L199–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L199-L204) `has_unrestricted_access`; [call_log.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L23-L23) `<module>`; [call_log.py L194–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L194-L196) `has_employee_user_permission`; [permissions.py L526–546](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L526-L546) `get_valid_perms`; [permissions.py L819–821](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L819-L821) `filter_allowed_docs_for_doctype`

---

<a id="e-support-etc-350"></a>

### E-SUPPORT-ETC-350 · Finding employees by phone number

`calculation` · trigger `called-by: CallLog.update_received_by, CallLog.trigger_call_popup, CallLog.get_agent_emails` · applies to Call Log, Employee · confidence high

A number is reduced to its matching key; with no key the result is empty. A non-empty cached result for the key is returned as is. Otherwise employees with a non-empty `user_id` whose `cell_number` matches a broad pattern are read, only those whose own key equals the key are kept as pairs of employee name and user id, and the list is cached under the key. Employee status is not filtered.

**Edge cases**

- An empty result is cached but not reused, so it is looked up again each time.
- An employee who has left but still has a user id and number still matches.

**Evidence** [call_log.py L212–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L212-L234) `get_employees_with_number`

**Tests cited** `TestCallLog.test_call_is_received_by_agent_with_same_number_only`

---

<a id="e-support-etc-351"></a>

### E-SUPPORT-ETC-351 · Cache of employees by number is cleared with the unprocessed number

`automation` · trigger `on_update of Employee` · applies to Employee · confidence high

When an Employee is updated and either `cell_number` or `user_id` changed, the cache entries stored under the old and the new `cell_number` text are removed. The entries are stored under the reduced matching key, so a number written with a country prefix, spaces or punctuation does not clear its entry, and a stale employee list can keep being used. The entries are written without an expiry time. Apart from this removal, a clearing of the whole site cache deletes them, because their key is not among the keys kept by `persistent_cache_keys`.

**Porting notes**

- A re-implementation should invalidate by the same reduced key that it caches under.

**Evidence** [employee.py L384–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L384-L390) `Employee.reset_employee_emails_cache`; [call_log.py L213–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L213-L232) `get_employees_with_number`; [redis_wrapper.py L220–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L220-L241) `RedisWrapper.hset`; [cache_manager.py L329–360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L329-L360) `clear_cache`; [hooks.py L622–633](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L622-L633) `<module>`

---

<a id="e-support-etc-352"></a>

### E-SUPPORT-ETC-352 · Matching key of a phone number

`calculation` · trigger `called-by: phone number lookups` · applies to Call Log, Contact, Lead, Employee · confidence high

Phone numbers are compared by their digits only, with leading zeros removed. A number with fewer than 7 remaining digits has no key and matches nothing; otherwise the key is its last 10 digits (or all of them when fewer). A database pre-filter looks for the last 7 digits of the key in order with anything between them, and candidates are then confirmed by exact key equality.

**Evidence** [utils.py L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L3-L5) `<module>`; [utils.py L64–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L64-L71) `strip_number`; [utils.py L74–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L74-L79) `get_phone_number_key`; [utils.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L82-L84) `get_phone_number_like_pattern`; [call_log.py L212–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L212-L215) `get_employees_with_number`

**Tests cited** `TestCallLog.test_call_links_all_contacts_and_leads_with_formatted_numbers`

---

<a id="e-support-etc-353"></a>

### E-SUPPORT-ETC-353 · Contacts and leads that match a number

`calculation` · trigger `called-by: CallLog.before_insert` · applies to Call Log, Contact, Lead · confidence high

Matching contacts are the distinct parents of Contact Phone rows whose `phone` has the same key as the number. Matching leads are those where any of `phone`, `whatsapp_no` or `mobile_no` has the same key, newest first. No status of the contact or lead is considered.

**Evidence** [utils.py L87–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L87-L97) `get_contacts_with_phone_number`; [lead.py L559–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L559-L574) `get_leads_with_phone_number`; [call_log.py L62–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L62-L69) `CallLog.before_insert`

---

<a id="e-support-etc-354"></a>

### E-SUPPORT-ETC-354 · Linking past calls when a contact or lead gets a new number

`automation` · trigger `on_update of Contact and Lead; called-by: update_lead_phone_numbers` · applies to Call Log, Contact, Lead · confidence high

After a Contact or Lead is saved, past calls of each newly added number are linked to it, unless the document carries the flag `ignore_auto_link_call_log` or has no new number. It also runs for a Lead whose phone numbers were copied from its contact by a direct database write. For each unlinked call found, a link to the document is added; for a Contact and a call with no `customer`, the contact's customer is added too; and the call is saved without permission checks. All of this runs after a database savepoint: any error rolls every link back to it, is logged, and does not stop the save of the Contact or Lead.

**Edge cases**

- A call that already has a customer gets no Customer link from the new contact.
- For a Lead reached through the phone number copy, the Lead is loaded fresh and has no earlier version, so all of its phone and mobile numbers count as new.

**Evidence** [call_log.py L237–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L237-L257) `link_existing_conversations`; [hooks.py L499–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L499-L506) `<module>`; [utils.py L27–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L27-L28) `update_lead_phone_numbers`; [utils.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L45-L49) `link_existing_conversations_of_lead`; [call_log.py L290–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L290-L294) `get_new_phone_numbers`

**Tests cited** `TestCallLog.test_past_calls_are_linked_to_new_lead_and_new_contact_number`, `TestCallLog.test_new_contact_number_links_past_calls_to_customer_and_lead_of_contact`, `TestCallLog.test_linking_does_not_commit`

---

<a id="e-support-etc-355"></a>

### E-SUPPORT-ETC-355 · Which numbers of a contact or lead are new

`calculation` · trigger `called-by: link_existing_conversations` · applies to Contact, Lead · confidence high

For a Contact the numbers are the `phone` values of its phone rows; for any other document they are its `phone` and `mobile_no`; empty values are dropped. New numbers are those present now and not among the numbers of the version before the save, compared as exact text; on a document with no earlier version all numbers are new.

**Edge cases**

- Reformatting a number counts as a new number; already linked calls are excluded later.
- A Lead's WhatsApp number does not trigger linking of past calls, although new calls are matched against it.

**Evidence** [call_log.py L290–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L290-L294) `get_new_phone_numbers`; [call_log.py L297–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L297-L302) `get_phone_numbers`

---

<a id="e-support-etc-356"></a>

### E-SUPPORT-ETC-356 · Which past calls are still unlinked for a number

`calculation` · trigger `called-by: link_existing_conversations` · applies to Call Log · confidence high

For a number with a matching key, calls whose `from` or `to` matches the broad digit pattern are read with their link rows, and only calls having no link row for this document type and name are kept. Of those, a call is returned only when the key of its `from` or of its `to` equals the key exactly. A number without a key returns nothing.

**Edge cases**

- Both the caller and the called number are searched, regardless of call direction.

**Evidence** [call_log.py L260–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L260-L287) `get_unlinked_call_logs_with_number`

**Tests cited** `TestCallLog.test_new_contact_number_links_past_calls_in_any_format`

---

<a id="e-support-etc-357"></a>

### E-SUPPORT-ETC-357 · Call logs shown in the timeline of a record

`integration` · trigger `called-by: get_additional_timeline_content on opening a form` · applies to all documents · confidence high

When a form of any document type is loaded, the calls linked to that record are offered for its timeline. A user without read permission on Call Log gets nothing. Otherwise the distinct call logs that have a link row for this document type and name are collected and then read through the permission-checked list, so only calls the user may see are shown. Each entry is a phone card dated by the call creation, showing type, numbers, duration, summary and recording, with the call button switched off.

**Evidence** [call_log.py L305–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L305-L339) `get_linked_call_logs`; [hooks.py L783–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L783-L783) `<module>`; [load.py L468–477](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/load.py#L468-L477) `get_additional_timeline_content`

**Tests cited** `TestCallLog.test_timeline_shows_only_permitted_call_logs`

---

<a id="e-support-etc-358"></a>

### E-SUPPORT-ETC-358 · Call Log form: play recording and call back

`integration` · trigger `client` · applies to Call Log · confidence high

The form shows an audio player when `recording_url` has a value other than the text null, and empties the player area otherwise. A button, named Callback for an Incoming call and Call Again otherwise, passes the other party's number (`from` for incoming, `to` otherwise) to the telephony handler of the framework.

**Edge cases**

- The button is added whether or not a telephony handler is installed.

**Evidence** [call_log.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.js#L4-L22) `<module>`

---

<a id="e-support-etc-359"></a>

### E-SUPPORT-ETC-359 · Incoming call schedule: end time after start time

`validation` · trigger `validate` · applies to Incoming Call Settings · confidence high

On save, every row of the call handling schedule (`call_handling_schedule`) is checked: the start time `from_time` must be strictly earlier than the end time `to_time`, so equal or reversed times are refused and an overnight slot has to be split by day. All failing rows are reported together by row number. Both values are converted to time durations first, so different text formats compare correctly. This check runs before the overlap check.

**Refused when**

- Refused when any row has a start time at or after its end time; the message lists each such row number.

**Evidence** [incoming_call_settings.py L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L33-L39) `IncomingCallSettings.validate`; [incoming_call_settings.py L41–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L41-L55) `IncomingCallSettings.validate_call_schedule_timeslot`; [incoming_call_settings.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L82-L84) `IncomingCallSettings.time_to_seconds`

**Tests cited** `TestIncomingCallSettings.test_schedule_times_in_other_formats_and_overnight_slots`, `TestIncomingCallSettings.test_saved_settings_can_be_saved_again`

---

<a id="e-support-etc-360"></a>

### E-SUPPORT-ETC-360 · Incoming call schedule: no overlapping slots on a day

`validation` · trigger `validate` · applies to Incoming Call Settings · confidence high

For each weekday (`day_of_week`) with at least two slots, the slots are sorted by start and then end time and each is compared with the one before. Two neighbours do not overlap when the first starts earlier and ends at or before the second starts, or starts at or after the second ends and ends after it; every other pair overlaps. Slots that only touch are therefore allowed, and two slots with the same start are refused. The first overlapping day found stops the save.

**Refused when**

- Refused when two slots of one day overlap; the message names the day.

**Edge cases**

- The agent group of the slots is not considered.
- When several days overlap, which one is reported is not fixed, since the days are held in an unordered set.

**Evidence** [incoming_call_settings.py L57–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L57-L73) `IncomingCallSettings.validate_call_schedule_overlaps`; [incoming_call_settings.py L76–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L76-L79) `IncomingCallSettings.check_timeslots_overlap`

---

<a id="e-support-etc-362"></a>

### E-SUPPORT-ETC-362 · Voice Call Settings: the creator is the owner of the settings

`defaulting` · trigger `before_insert` · applies to Voice Call Settings · confidence high

Before a Voice Call Settings record is inserted, a caller who ignores permissions or may write the `user` field at its permission level keeps the user they chose. For anyone else the `user` field is overwritten with the session user, and the field-level permission for `user` is ignored so that this value is accepted.

**Evidence** [voice_call_settings.py L27–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L27-L28) `VoiceCallSettings.before_insert`; [voice_call_settings.py L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L30-L36) `VoiceCallSettings.set_user_for_restricted_creator`

**Tests cited** `TestVoiceCallSettings.test_user_creates_own_settings`

---

<a id="e-support-etc-363"></a>

### E-SUPPORT-ETC-363 · Voice Call Settings: access to one record

`permission` · trigger `called-by: framework permission check on Voice Call Settings` · applies to Voice Call Settings · confidence high

This check allows any user to create settings. For every other action it allows users with the role System Manager, and otherwise only the user named in the record's `user` field.

**Evidence** [voice_call_settings.py L39–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L39-L44) `has_permission`; [voice_call_settings.py L56–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L56-L57) `is_admin`; [voice_call_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L8-L8) `<module>`; [hooks.py L373–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L373-L374) `<module>`

**Tests cited** `TestVoiceCallSettings.test_settings_are_limited_to_their_user`

---

<a id="e-support-etc-364"></a>

### E-SUPPORT-ETC-364 · Voice Call Settings: list restriction

`permission` · trigger `called-by: framework list queries on Voice Call Settings` · applies to Voice Call Settings · confidence high

List queries of users with the role System Manager are not restricted. Every other user sees only records whose `user` is themselves.

**Evidence** [voice_call_settings.py L47–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L47-L53) `get_permission_query_conditions`; [voice_call_settings.py L56–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L56-L57) `is_admin`; [voice_call_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L8-L8) `<module>`; [hooks.py L353–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L353-L354) `<module>`

**Tests cited** `TestVoiceCallSettings.test_settings_are_limited_to_their_user`

---

<a id="e-support-etc-365"></a>

### E-SUPPORT-ETC-365 · Maintenance Schedules report: planned visits of submitted schedules

`report` · trigger `report:Maintenance Schedules` · applies to Maintenance Schedule, Maintenance Schedule Detail, Maintenance Schedule Item · confidence high

The Maintenance Schedules query report lists one line for each scheduled visit row of every submitted Maintenance Schedule, so drafts and cancelled schedules are left out. The columns are the scheduled date, item code, item name, serial number text, sales person, customer, customer name, customer address, sales order and company. The sales order comes from the item row of the same schedule that the visit row refers to through `item_reference`; a visit row without that reference is matched to item rows by item code. Lines are ordered by scheduled date and then item code, both ascending.

**Conditions**

- Only schedules with `docstatus` 1 are read.
- The report defines no filters and adds no total row.

**Refused when**

- Refused by the framework when the report has a role list and the user has none of those roles.
- Refused by the framework when the user has no `report` permission on Maintenance Schedule.

**Edge cases**

- An item row match is optional, so a visit row with no matching item row is still listed with an empty sales order.
- When a visit row has no `item_reference` and several item rows carry the same item code, the visit row is repeated once per matching item row.

**Porting notes**

- The report definition lists no roles of its own in `roles`, so the framework role test on the report passes for any role unless custom roles are configured for it. Running the report still requires the `report` permission on its reference document type, `ref_doctype`, which is Maintenance Schedule.
- The query applies no record-level permission filter.

**Evidence** [maintenance_schedules.json L2–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/report/maintenance_schedules/maintenance_schedules.json#L2-L25) `<module>`; [maintenance_schedule.py L52–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L52-L71) `MaintenanceSchedule.generate_schedule`; [report.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L151-L166) `Report.is_permitted`; [query_report.py L49–59](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L49-L59) `get_report_doc`; [query_report.py L311–318](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L311-L318) `_run`

---

<a id="e-support-etc-366"></a>

### E-SUPPORT-ETC-366 · Address and contact defaulted on a maintenance document

`defaulting` · trigger `validate` · applies to Maintenance Schedule, Maintenance Visit · confidence high

When the `customer` has changed, the default address of the customer (skipped when the user may not read it, unless the document ignores permissions) and the default contact are offered for `customer_address` and `contact_person`. When the customer or `customer_address` changed and the caller did not send `address_display`, the display is rebuilt from the address, or emptied when there is none. When `contact_person` changed, the contact detail fields are filled from that Contact. A value is written only into a field the document has and the caller did not send: on an existing record a field the caller changed counts as sent, and on a new record a non-empty value that differs from the blank-document default counts as sent.

**Conditions**

- Called on every validation through `set_customer_details`; each step depends on the change tests above.

**Steps**

1. Default address and contact when the customer changed.
2. Rebuild the address display when the customer or address changed.
3. Fill contact name, e-mail, mobile, phone, designation and department when the contact person changed, as far as the document has those fields.

**Edge cases**

- A fetched default never replaces an address or contact the caller sent.

**Porting notes**

- Relies on the framework change detection against the saved version and on the default address and contact lookups of the framework and party module.

**Evidence** [maintenance_schedule.py L268–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L268-L268) `MaintenanceSchedule.validate`; [transaction_base.py L327–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L327-L346) `TransactionBase.set_party_address_and_contact`; [transaction_base.py L302–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L302-L314) `TransactionBase.set_values_not_sent`; [transaction_base.py L348–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L348-L352) `TransactionBase.get_readable_default_address`; [transaction_base.py L354–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L354-L361) `TransactionBase.set_contact_details`; [party.py L357–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L357-L385) `complete_contact_details`

---

<a id="e-support-etc-367"></a>

### E-SUPPORT-ETC-367 · Visit header mapped from a warranty claim

`integration` · trigger `api:erpnext.support.doctype.warranty_claim.warranty_claim.make_maintenance_visit` · applies to Warranty Claim, Maintenance Visit · confidence high

When creating the visit is not blocked, the claim is mapped into the Maintenance Visit passed by the caller (`target_doc`), or into a new one when none is passed. The user needs permission to create the target and to read the claim. Every visit field with the same name as a claim field receives the claim value when that value is neither null nor empty text, overwriting what the target already held. Table fields, standard system fields and fields marked not to be copied (`no_copy`, for example the claim `status` and `naming_series`) are skipped.

**Conditions**

- No submitted, Fully Completed visit refers to the claim.

**Refused when**

- Refused by the framework when the user may not create the Maintenance Visit.
- Refused by the framework when the user may not read the Warranty Claim.

**Edge cases**

- The claim document status and its `status` value are not tested.
- After the values are set, fields that are declared as fetched from a linked record are filled from that record when they are still empty or are of the read-only field type.

**Evidence** [warranty_claim.py L144–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L144-L157) `make_maintenance_visit`; [mapper.py L70–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L70-L101) `get_mapped_doc`; [mapper.py L193–210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L193-L210) `map_fields`; [warranty_claim.json L50–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L50-L71) `<module>`; [mapper.py L240–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L240-L265) `map_fetch_fields`

**Audit** round 3 (after the re-read): faithful, then no-change-needed

---

<a id="e-support-etc-368"></a>

### E-SUPPORT-ETC-368 · Visit purpose row mapped from a warranty claim

`integration` · trigger `api:erpnext.support.doctype.warranty_claim.warranty_claim.make_maintenance_visit` · applies to Warranty Claim, Maintenance Visit · confidence high

After the header is mapped, a claim that has an item (`item_code`) adds one row to the Maintenance Visit Purpose table of the visit. The claim itself is the source of the row, so fields with the same name, such as `item_code`, `item_name`, `serial_no` and `description`, are copied when not empty. The row then gets `prevdoc_doctype` set to the claim document type and `prevdoc_docname` set to the claim name. A claim without an item adds no row, so the visit then carries no reference back to the claim.

**Conditions**

- No submitted, Fully Completed visit refers to the claim.
- The claim has an `item_code`.

**Edge cases**

- Calling the method again for a visit that already holds the claim appends another row; no duplicate check is made.

**Evidence** [warranty_claim.py L152–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L152-L155) `make_maintenance_visit`; [warranty_claim.py L132–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L132-L134) `make_maintenance_visit._update_links`; [mapper.py L268–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L268-L277) `map_child_doc`; [mapper.py L205–210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L210) `map_fields`; [maintenance_visit_purpose.json L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.json#L9-L22) `<module>`

---
