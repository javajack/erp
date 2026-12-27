---
title: "F-PERM-FLOW: rules 122 to 243"
description: "Rule catalogue for Framework permissions, workflow, numeric helpers, trees and recurrence, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Framework permissions, workflow, numeric helpers, trees and recurrence](/kb/framework/f-perm-flow/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-perm-flow-122"></a>

### F-PERM-FLOW-122 · Automatic roles

`permission` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

Four roles are assigned automatically from the kind of user rather than granted by hand: Guest, All (which also covers website users), Desk User (system users) and Administrator. They are collected in `AUTOMATIC_ROLES`.

**Evidence** [permissions.py L33–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L33-L40) `<module>`

---

<a id="f-perm-flow-123"></a>

### F-PERM-FLOW-123 · Standard roles that are protected

`permission` · trigger `called-by:module constants used across the permission and workflow code` · applies to Role · confidence high

The roles Administrator, System Manager, Script Manager, All and Guest form the list `STANDARD_ROLES`, which the role code treats as built in.

**Open questions**

- How the list is applied is described by the rules for the `Role` controller, not by this constant.

**Evidence** [role.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L11-L11) `<module>`

---

<a id="f-perm-flow-124"></a>

### F-PERM-FLOW-124 · Business refusals answer with HTTP 417

`validation` · trigger `called-by:any refusal raised by business code` · applies to all documents · confidence high

`ValidationError` and `FrappeTypeError` answer with HTTP status 417. Data, mandatory, non-negative, link, cancelled link, document status transition, timestamp mismatch, update after submit, constant change, length, empty table, link exists, unique and document lock errors are subclasses of `ValidationError`.

**Evidence** [exceptions.py L24–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L24-L29) `<module>`; [exceptions.py L112–201](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L112-L201) `<module>`; [exceptions.py L216–217](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L216-L217) `<module>`

---

<a id="f-perm-flow-125"></a>

### F-PERM-FLOW-125 · Authentication, authorisation and missing record statuses

`permission` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

Failed authentication and expired sessions answer 401, a permission refusal (`PermissionError`) answers 403, and a missing document or page answers 404. `AuthenticationError` is not written to the error log. `DoesNotExistError` remembers the document type.

**Edge cases**

- `DoesNotExistError` and `PageDoesNotExistError` are subclasses of `ValidationError` but answer 404 instead of the status of the parent class.

**Evidence** [exceptions.py L32–54](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L32-L54) `<module>`; [exceptions.py L45–54](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L45-L54) `<module>`

---

<a id="f-perm-flow-126"></a>

### F-PERM-FLOW-126 · Conflict, rate limit, availability and other statuses

`integration` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

A name conflict (`NameError`, and `DuplicateEntryError` derived from it) answers 409, rate limiting answers 429, a stopped session, unavailable service, overloaded queue or read-only mode answer 503, an expired link 410, a CSRF or authorization header problem 400, unsupported media 415, an outgoing email failure 501 and a failed session boot 500.

**Edge cases**

- The `RequestToken` exception carries status 200.

**Evidence** [exceptions.py L57–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L57-L92) `<module>`; [exceptions.py L108–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L108-L109) `<module>`; [exceptions.py L140–141](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L140-L141) `<module>`; [exceptions.py L264–321](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L264-L321) `<module>`; [exceptions.py L73–74](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L73-L74) `<module>`

---

<a id="f-perm-flow-127"></a>

### F-PERM-FLOW-127 · Errors that are not written to the error log

`integration` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

Authentication failures, CSRF token errors, security exceptions and read-only mode refusals set `skip_error_log`, so they are not recorded in the error log.

**Evidence** [exceptions.py L32–34](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L32-L34) `<module>`; [exceptions.py L82–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L82-L84) `<module>`; [exceptions.py L224–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L224-L225) `<module>`; [exceptions.py L264–266](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L264-L266) `<module>`

---

<a id="f-perm-flow-128"></a>

### F-PERM-FLOW-128 · Tree and naming series error types

`validation` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

Tree structures raise their own validation errors for a recursive move, more than one root, deleting a node that has children and an invalid merge. Naming settings raise `NamingSeriesNotSetError` when a series is missing.

**Evidence** [nestedset.py L24–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L24-L37) `<module>`; [document_naming_settings.py L13–14](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L13-L14) `<module>`

---

<a id="f-perm-flow-129"></a>

### F-PERM-FLOW-129 · Canonical date and time formats

`calculation` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

Dates are formatted as year-month-day, times as hours, minutes, seconds and microseconds, and date-times as the date format, a space and the time format.

**Evidence** [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`

---

<a id="f-perm-flow-130"></a>

### F-PERM-FLOW-130 · Accepted text patterns for durations and time differences

`validation` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

A duration string is valid when it consists of optional day, hour, minute and second parts in that order, such as a number followed by d, h, m or s, separated by spaces. Time difference text is read either as a day count followed by hours, minutes and seconds, or as hours, minutes and seconds alone.

**Edge cases**

- An empty string also satisfies the duration pattern because every part is optional.

**Evidence** [data.py L70–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L70-L73) `<module>`; [data.py L83–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L83-L83) `<module>`

---

<a id="f-perm-flow-131"></a>

### F-PERM-FLOW-131 · Markup and relative link patterns

`integration` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

Separate patterns recognise absolute web links in `href` or `src` attributes, relative links in those attributes, relative links inside style sheet url references, any markup tag, and database specific comments beginning with a hash sign.

**Evidence** [data.py L74–85](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L74-L85) `<module>`

---

<a id="f-perm-flow-132"></a>

### F-PERM-FLOW-132 · Weekday numbering

`calculation` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

The weekday enumeration numbers the days from Sunday as 0 through Saturday as 6.

**Edge cases**

- This differs from the Auto Repeat week map, which starts from Monday.

**Evidence** [data.py L97–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L97-L104) `<module>`

---

<a id="f-perm-flow-133"></a>

### F-PERM-FLOW-133 · Named relative timespans

`report` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

Relative date filters accept: last week, last month, last quarter, last 6 months, last year, yesterday, today, tomorrow, this week, this month, this quarter, this year, next week, next month, next quarter, next 6 months and next year.

**Evidence** [data.py L37–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L37-L55) `<module>`

---

<a id="f-perm-flow-135"></a>

### F-PERM-FLOW-135 · Auto Repeat frequency steps

`calculation` · trigger `called-by:module constants used across the permission and workflow code` · applies to Auto Repeat · confidence high

Monthly, Quarterly, Half-yearly and Yearly repetition advance by 1, 3, 6 and 12 months respectively, while Daily, Weekly and Fortnightly advance by 1, 7 and 14 days. Weekdays are numbered from Monday as 0 to Sunday as 6.

**Evidence** [auto_repeat.py L31–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L31-L41) `<module>`

---

<a id="f-perm-flow-136"></a>

### F-PERM-FLOW-136 · Version history field filtering

`data-model` · trigger `called-by:module constants used across the permission and workflow code` · applies to Version · confidence high

When versions are computed, the field types to ignore are every value-less field type except the table types, so child table changes are still tracked.

**Evidence** [version.py L12–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L12-L12) `<module>`

---

<a id="f-perm-flow-137"></a>

### F-PERM-FLOW-137 · Shares and deleted records create no activity feed entry

`automation` · trigger `called-by:module constants used across the permission and workflow code` · applies to DocShare · confidence medium

`DocShare` and `Deleted Document` records are flagged so that deleting them adds no entry to the activity feed. `DocShare` is additionally excluded from the linked records listing.

**Evidence** [docshare.py L9–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L9-L9) `<module>`; [docshare.py L32–32](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L32-L32) `<module>`; [deleted_document.py L29–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L29-L29) `<module>`

---

<a id="f-perm-flow-138"></a>

### F-PERM-FLOW-138 · Amended Document Naming Settings: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Amended Document Naming Settings · confidence high

The `Amended Document Naming Settings` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is off, and renaming is allowed. Relations: `document_type` links to DocType.

**Evidence** [amended_document_naming_settings.json L3–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/amended_document_naming_settings/amended_document_naming_settings.json#L3-L7) `<module>`; [amended_document_naming_settings.json L22–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/amended_document_naming_settings/amended_document_naming_settings.json#L22-L33) `<module>`; [amended_document_naming_settings.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/amended_document_naming_settings/amended_document_naming_settings.py#L8-L8) `AmendedDocumentNamingSettings`

---

<a id="f-perm-flow-139"></a>

### F-PERM-FLOW-139 · Assignment Rule: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule · confidence high

The `Assignment Rule` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, the user types the name. Change tracking is on, and renaming is allowed. Relations: `document_type` links to DocType; `users` is a table of Assignment Rule User; `last_user` links to User; `assignment_days` is a table of Assignment Rule Day; `weighted_users` is a table of Assignment Rule User.

**Evidence** [assignment_rule.json L3–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L3-L10) `<module>`; [assignment_rule.json L36–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L36-L43) `<module>`; [assignment_rule.json L106–120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L106-L120) `<module>`; [assignment_rule.json L137–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L137-L143) `<module>`; [assignment_rule.json L169–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L169-L185) `<module>`; [assignment_rule.json L205–205](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L205-L205) `<module>`; [assignment_rule.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L16-L16) `AssignmentRule`

---

<a id="f-perm-flow-140"></a>

### F-PERM-FLOW-140 · Assignment Rule Day: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule Day · confidence high

The `Assignment Rule Day` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on.

**Evidence** [assignment_rule_day.json L6–6](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_day/assignment_rule_day.json#L6-L6) `<module>`; [assignment_rule_day.json L19–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_day/assignment_rule_day.json#L19-L30) `<module>`; [assignment_rule_day.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_day/assignment_rule_day.py#L8-L8) `AssignmentRuleDay`

---

<a id="f-perm-flow-141"></a>

### F-PERM-FLOW-141 · Assignment Rule User: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule User · confidence high

The `Assignment Rule User` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on. Relations: `user` links to User.

**Evidence** [assignment_rule_user.json L6–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_user/assignment_rule_user.json#L6-L30) `<module>`; [assignment_rule_user.json L43–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_user/assignment_rule_user.json#L43-L43) `<module>`; [assignment_rule_user.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_user/assignment_rule_user.py#L8-L8) `AssignmentRuleUser`

---

<a id="f-perm-flow-142"></a>

### F-PERM-FLOW-142 · Auto Repeat: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat · confidence high

The `Auto Repeat` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, the name follows the pattern AUT-AR-&#123;#####&#125;. Change tracking is on, and renaming is allowed. Relations: `reference_doctype` links to DocType; `reference_document` is a dynamic link whose type comes from `reference_doctype`; `template` links to Email Template; `print_format` links to Print Format; `repeat_on_days` is a table of Auto Repeat Day; `assignee` is a table of Auto Repeat User. Indexed fields: `next_schedule_date`.

**Evidence** [auto_repeat.json L5–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L5-L11) `<module>`; [auto_repeat.json L43–58](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L43-L58) `<module>`; [auto_repeat.json L107–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L107-L115) `<module>`; [auto_repeat.json L139–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L139-L145) `<module>`; [auto_repeat.json L166–172](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L166-L172) `<module>`; [auto_repeat.json L189–195](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L189-L195) `<module>`; [auto_repeat.json L217–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L217-L230) `<module>`; [auto_repeat.json L276–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L276-L276) `<module>`; [auto_repeat.py L44–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L44-L44) `AutoRepeat`

---

<a id="f-perm-flow-143"></a>

### F-PERM-FLOW-143 · Auto Repeat Day: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat Day · confidence high

The `Auto Repeat Day` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on.

**Evidence** [auto_repeat_day.json L6–6](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_day/auto_repeat_day.json#L6-L6) `<module>`; [auto_repeat_day.json L21–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_day/auto_repeat_day.json#L21-L33) `<module>`; [auto_repeat_day.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_day/auto_repeat_day.py#L8-L8) `AutoRepeatDay`

---

<a id="f-perm-flow-144"></a>

### F-PERM-FLOW-144 · Auto Repeat User: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat User · confidence high

The `Auto Repeat User` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is off, and renaming is allowed. Relations: `user` links to User.

**Evidence** [auto_repeat_user.json L3–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_user/auto_repeat_user.json#L3-L23) `<module>`; [auto_repeat_user.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_user/auto_repeat_user.py#L8-L8) `AutoRepeatUser`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-145"></a>

### F-PERM-FLOW-145 · Custom DocPerm: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Custom DocPerm · confidence high

The `Custom DocPerm` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, names are random. Change tracking is off. Relations: `role` links to Role. Indexed fields: `parent`.

**Evidence** [custom_docperm.json L4–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L4-L9) `<module>`; [custom_docperm.json L43–54](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L43-L54) `<module>`; [custom_docperm.json L215–221](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L215-L221) `<module>`; [custom_docperm.json L235–235](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L235-L235) `<module>`; [custom_docperm.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L8-L8) `CustomDocPerm`

---

<a id="f-perm-flow-146"></a>

### F-PERM-FLOW-146 · Deleted Document: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Deleted Document · confidence high

The `Deleted Document` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on.

**Evidence** [deleted_document.json L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.json#L7-L7) `<module>`; [deleted_document.json L83–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.json#L83-L83) `<module>`; [deleted_document.py L13–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L13-L13) `DeletedDocument`

---

<a id="f-perm-flow-147"></a>

### F-PERM-FLOW-147 · DocPerm: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to DocPerm · confidence high

The `DocPerm` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, names are random. Change tracking is off. Relations: `role` links to Role.

**Evidence** [docperm.json L3–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L3-L8) `<module>`; [docperm.json L41–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L41-L52) `<module>`; [docperm.json L220–220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L220-L220) `<module>`; [docperm.py L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.py#L7-L7) `DocPerm`

---

<a id="f-perm-flow-148"></a>

### F-PERM-FLOW-148 · DocShare: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to DocShare · confidence high

The `DocShare` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, names are random. Change tracking is on. Relations: `user` links to User; `share_doctype` links to DocType; `share_name` is a dynamic link whose type comes from `share_doctype`. Indexed fields: `user`, `share_doctype`, `share_name`, `everyone`. Composite indexes added outside the definition are described in [F-PERM-FLOW-241](/kb/rules/f-perm-flow-2/#f-perm-flow-241).

**Evidence** [docshare.json L4–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L4-L9) `<module>`; [docshare.json L22–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L22-L47) `<module>`; [docshare.json L66–72](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L66-L72) `<module>`; [docshare.json L93–93](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L93-L93) `<module>`; [docshare.json L112–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L112-L112) `<module>`; [docshare.py L12–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L12-L12) `DocShare`

---

<a id="f-perm-flow-149"></a>

### F-PERM-FLOW-149 · Document Naming Rule: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Rule · confidence high

The `Document Naming Rule` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on. Relations: `document_type` links to DocType; `conditions` is a table of Document Naming Rule Condition.

**Evidence** [document_naming_rule.json L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L7-L7) `<module>`; [document_naming_rule.json L21–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L21-L29) `<module>`; [document_naming_rule.json L75–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L75-L80) `<module>`; [document_naming_rule.json L119–119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L119-L119) `<module>`; [document_naming_rule.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L11-L11) `DocumentNamingRule`

---

<a id="f-perm-flow-150"></a>

### F-PERM-FLOW-150 · Document Naming Rule Condition: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Rule Condition · confidence high

The `Document Naming Rule Condition` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on.

**Evidence** [document_naming_rule_condition.json L6–6](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule_condition/document_naming_rule_condition.json#L6-L6) `<module>`; [document_naming_rule_condition.json L37–49](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule_condition/document_naming_rule_condition.json#L37-L49) `<module>`; [document_naming_rule_condition.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule_condition/document_naming_rule_condition.py#L8-L8) `DocumentNamingRuleCondition`

---

<a id="f-perm-flow-151"></a>

### F-PERM-FLOW-151 · Document Naming Settings: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Settings · confidence high

The `Document Naming Settings` definition describes a single settings record that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is off. Relations: `amend_naming_override` is a table of Amended Document Naming Settings.

**Evidence** [document_naming_settings.json L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L7-L7) `<module>`; [document_naming_settings.json L130–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L130-L145) `<module>`; [document_naming_settings.py L13–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L13-L13) `NamingSeriesNotSetError`

---

<a id="f-perm-flow-152"></a>

### F-PERM-FLOW-152 · Role: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Role · confidence high

The `Role` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, the name is taken from the `role_name` field. Change tracking is on, and renaming is allowed. Relations: `restrict_to_domain` links to Domain.

**Evidence** [role.json L3–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L3-L9) `<module>`; [role.json L48–53](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L48-L53) `<module>`; [role.json L154–154](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L154-L154) `<module>`; [role.json L178–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L178-L178) `<module>`; [role.py L14–14](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L14-L14) `Role`

---

<a id="f-perm-flow-153"></a>

### F-PERM-FLOW-153 · Submission Queue: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Submission Queue · confidence high

The `Submission Queue` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, names are random. Change tracking is off. Relations: `job_id` links to RQ Job; `ref_doctype` links to DocType; `ref_docname` is a dynamic link whose type comes from `ref_doctype`. Indexed fields: `ref_docname`.

**Evidence** [submission_queue.json L3–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.json#L3-L8) `<module>`; [submission_queue.json L22–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.json#L22-L45) `<module>`; [submission_queue.json L96–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.json#L96-L96) `<module>`; [submission_queue.py L17–17](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L17-L17) `SubmissionQueue`

---

<a id="f-perm-flow-154"></a>

### F-PERM-FLOW-154 · User Permission: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to User Permission · confidence high

The `User Permission` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on. Relations: `user` links to User; `allow` links to DocType; `for_value` is a dynamic link whose type comes from `allow`; `applicable_for` links to DocType. Indexed fields: `user`.

**Evidence** [user_permission.json L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L8-L8) `<module>`; [user_permission.json L22–49](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L22-L49) `<module>`; [user_permission.json L67–74](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L67-L74) `<module>`; [user_permission.json L118–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L118-L118) `<module>`; [user_permission.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L16-L16) `UserPermission`

---

<a id="f-perm-flow-155"></a>

### F-PERM-FLOW-155 · Version: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Version · confidence high

The `Version` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, names are random. Change tracking is on. Relations: `ref_doctype` links to DocType. Composite indexes added outside the definition are described in [F-PERM-FLOW-324](/kb/rules/f-perm-flow-3/#f-perm-flow-324).

**Evidence** [version.json L4–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.json#L4-L25) `<module>`; [version.json L61–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.json#L61-L61) `<module>`; [version.json L82–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.json#L82-L82) `<module>`; [version.py L15–15](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L15-L15) `Version`

---

<a id="f-perm-flow-156"></a>

### F-PERM-FLOW-156 · Workflow: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow · confidence high

The `Workflow` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, the name is taken from the `workflow_name` field. Change tracking is on, and renaming is allowed. Relations: `document_type` links to DocType; `states` is a table of Workflow Document State; `transitions` is a table of Workflow Transition.

**Evidence** [workflow.json L4–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L4-L11) `<module>`; [workflow.json L35–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L35-L44) `<module>`; [workflow.json L79–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L79-L98) `<module>`; [workflow.json L121–121](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L121-L121) `<module>`; [workflow.json L140–140](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L140-L140) `<module>`; [workflow.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L11-L11) `Workflow`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-157"></a>

### F-PERM-FLOW-157 · Workflow Action: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Action · confidence high

The `Workflow Action` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on. Relations: `reference_name` is a dynamic link whose type comes from `reference_doctype`; `reference_doctype` links to DocType; `user` links to User; `completed_by` links to User; `completed_by_role` links to Role; `permitted_roles` is a table of Workflow Action Permitted Role. Fields marked as indexed in the definition: `user`. A composite index is added separately ([F-PERM-FLOW-550](/kb/rules/f-perm-flow-5/#f-perm-flow-550)).

**Evidence** [workflow_action.json L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.json#L7-L7) `<module>`; [workflow_action.json L27–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.json#L27-L80) `<module>`; [workflow_action.json L99–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.json#L99-L99) `<module>`; [workflow_action.py L27–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L27-L27) `WorkflowAction`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="f-perm-flow-158"></a>

### F-PERM-FLOW-158 · Workflow Action Master: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Action Master · confidence high

The `Workflow Action Master` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, the name is taken from the `workflow_action_name` field. Change tracking is on, and renaming is allowed.

**Evidence** [workflow_action_master.json L3–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.json#L3-L8) `<module>`; [workflow_action_master.json L46–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.json#L46-L46) `<module>`; [workflow_action_master.py L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.py#L7-L7) `WorkflowActionMaster`

---

<a id="f-perm-flow-159"></a>

### F-PERM-FLOW-159 · Workflow Action Permitted Role: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Action Permitted Role · confidence high

The `Workflow Action Permitted Role` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, names are random. Change tracking is off, and renaming is allowed. Relations: `role` links to Role.

**Evidence** [workflow_action_permitted_role.json L3–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_permitted_role/workflow_action_permitted_role.json#L3-L27) `<module>`; [workflow_action_permitted_role.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_permitted_role/workflow_action_permitted_role.py#L8-L8) `WorkflowActionPermittedRole`

---

<a id="f-perm-flow-160"></a>

### F-PERM-FLOW-160 · Workflow Document State: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Document State · confidence high

The `Workflow Document State` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is on. Relations: `state` links to Workflow State; `allow_edit` links to Role; `next_action_email_template` links to Email Template.

**Evidence** [workflow_document_state.json L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L8-L8) `<module>`; [workflow_document_state.json L26–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L26-L35) `<module>`; [workflow_document_state.json L60–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L60-L83) `<module>`; [workflow_document_state.json L128–140](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L128-L140) `<module>`; [workflow_document_state.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.py#L8-L8) `WorkflowDocumentState`

---

<a id="f-perm-flow-161"></a>

### F-PERM-FLOW-161 · Workflow State: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow State · confidence high

The `Workflow State` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, the name is taken from the `workflow_state_name` field. Change tracking is on.

**Evidence** [workflow_state.json L4–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.json#L4-L10) `<module>`; [workflow_state.json L47–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.json#L47-L47) `<module>`; [workflow_state.json L70–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.json#L70-L70) `<module>`; [workflow_state.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.py#L8-L8) `WorkflowState`

---

<a id="f-perm-flow-162"></a>

### F-PERM-FLOW-162 · Workflow Transition: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Transition · confidence high

The `Workflow Transition` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is off. Relations: `state` links to Workflow State; `action` links to Workflow Action Master; `next_state` links to Workflow State; `allowed` links to Role; `transition_tasks` links to Workflow Transition Tasks.

**Evidence** [workflow_transition.json L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.json#L7-L7) `<module>`; [workflow_transition.json L23–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.json#L23-L62) `<module>`; [workflow_transition.json L104–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.json#L104-L112) `<module>`; [workflow_transition.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.py#L8-L8) `WorkflowTransition`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-163"></a>

### F-PERM-FLOW-163 · Workflow Transition Task: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Transition Task · confidence high

The `Workflow Transition Task` definition describes a child table that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, no naming rule is set in the definition. Change tracking is off, and renaming is allowed. Relations: `link` is a dynamic link whose type comes from `task`.

**Evidence** [workflow_transition_task.json L3–6](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_task/workflow_transition_task.json#L3-L6) `<module>`; [workflow_transition_task.json L30–38](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_task/workflow_transition_task.json#L30-L38) `<module>`; [workflow_transition_task.json L51–51](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_task/workflow_transition_task.json#L51-L51) `<module>`; [workflow_transition_task.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_task/workflow_transition_task.py#L8-L8) `WorkflowTransitionTask`

---

<a id="f-perm-flow-164"></a>

### F-PERM-FLOW-164 · Workflow Transition Tasks: document type properties and relations

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Transition Tasks · confidence high

The `Workflow Transition Tasks` definition describes a standalone document type that is not submittable and not a tree, so no submit, cancel or amend cycle applies to its own records. For naming, the user types the name. Change tracking is off, and renaming is allowed. Relations: `tasks` is a table of Workflow Transition Task.

**Evidence** [workflow_transition_tasks.json L3–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.json#L3-L27) `<module>`; [workflow_transition_tasks.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.py#L8-L8) `WorkflowTransitionTasks`

---

<a id="f-perm-flow-165"></a>

### F-PERM-FLOW-165 · Submission Queue: status indicator colours

`data-model` · trigger `client` · applies to Submission Queue · confidence high

The `Submission Queue` definition colours its statuses in the user interface: Queued is blue, Failed is red and Finished is green.

**Evidence** [submission_queue.json L116–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.json#L116-L129) `<module>`; [submission_queue.py L17–17](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L17-L17) `SubmissionQueue`

---

<a id="f-perm-flow-167"></a>

### F-PERM-FLOW-167 · Declared result types of date addition

`calculation` · trigger `called-by:type checkers only` · applies to all documents · confidence high

Three declarations only state that the result is a date, a date and time or text depending on the flags; they carry no behaviour.

**Evidence** [data.py L238–250](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L238-L250) `add_to_date`; [data.py L253–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L253-L265) `add_to_date`; [data.py L268–280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L268-L280) `add_to_date`

---

<a id="f-perm-flow-168"></a>

### F-PERM-FLOW-168 · Declared result types of number conversion

`calculation` · trigger `called-by:utility callers and server scripts` · applies to all documents · confidence high

Three declarations only describe result types (whole number when the precision is 0, otherwise a decimal, and zero for nothing); they carry no behaviour.

**Evidence** [data.py L1111–1112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1111-L1112) `flt`; [data.py L1115–1116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1115-L1116) `flt`; [data.py L1119–1120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1119-L1120) `flt`

---

<a id="f-perm-flow-169"></a>

### F-PERM-FLOW-169 · Role permission dialog: fields, defaults and save

`defaulting` · trigger `client` · applies to Role, Custom DocPerm · confidence high

The add and edit permission dialog used by the Role form is titled for adding or editing and offers one check for each of `read`, `write`, `create`, `delete`, `submit`, `cancel`, `amend`, `select`, `mask`, `report`, `export`, `import`, `share`, `print` and `email`, plus Only if Creator (`if_owner`). A new permission starts with only `read` ticked, asks for a mandatory document type (`ref_doctype`) and offers permission levels 0 to 9 with 0 preselected. Editing an existing row starts from the row's values and shows the document type and permission level read-only; it also offers a Remove Permission action that asks for confirmation before calling the remove routine.

**Refused when**

- A failed save or removal shows the server message or a generic failure notice, and the dialog stays open.

**Evidence** [permission_dialog.js L12–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/permission_dialog.js#L12-L89) `<module>`; [permission_dialog.js L176–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/permission_dialog.js#L176-L192) `<module>`; [permission_dialog.js L233–275](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/permission_dialog.js#L233-L275) `<module>`; [permission_dialog.js L355–396](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/permission_dialog.js#L355-L396) `<module>`; [role.js L484–490](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L484-L490) `<module>`

---

<a id="f-perm-flow-170"></a>

### F-PERM-FLOW-170 · Role permission dialog: which rights are offered

`permission` · trigger `client` · applies to Role, Custom DocPerm · confidence high

The permission dialog hides `submit`, `cancel` and `amend` unless the chosen document type is submittable. When the permission level is above 0 it offers only `read`, `write` and `mask`, and hides Only if Creator (`if_owner`). A section with no visible right is hidden. In add mode on the Role form the submittable flag is looked up each time the document type changes; in edit mode it is taken from the row's `is_submittable`.

**Edge cases**

- Hiding a check is only a display property; the dialog code shown does not reset the value of a hidden check.

**Open questions**

- Whether the form framework returns the value of a hidden check on save was not traced.

**Evidence** [permission_dialog.js L86–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/permission_dialog.js#L86-L89) `<module>`; [permission_dialog.js L316–353](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/permission_dialog.js#L316-L353) `<module>`; [permission_dialog.js L118–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/permission_dialog.js#L118-L122) `<module>`; [role.js L484–490](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L484-L490) `<module>`

---

<a id="f-perm-flow-171"></a>

### F-PERM-FLOW-171 · Assignment rule may not target ToDo

`validation` · trigger `validate` · applies to Assignment Rule · confidence high

Saving an Assignment Rule is refused when its target document type (`document_type`) is ToDo. The check runs first in the rule validation, before the assignment days are checked.

**Refused when**

- The target document type is ToDo; the user is told assignment rules are not allowed on that type.

**Evidence** [assignment_rule.py L44–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L44-L46) `AssignmentRule.validate`; [assignment_rule.py L53–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L53-L57) `AssignmentRule.validate_document_types`

---

<a id="f-perm-flow-172"></a>

### F-PERM-FLOW-172 · Assignment days must be unique

`validation` · trigger `validate` · applies to Assignment Rule · confidence high

Saving an Assignment Rule is refused when the same weekday appears on more than one row of `assignment_days`. The message lists each repeated day once, translated and joined with commas and a final "and".

**Refused when**

- A weekday occurs more than once in the assignment days; the user is told which days were repeated.

**Edge cases**

- The helper that finds repeated values collects them in a set and returns them as text, so their order in the message is not defined.

**Evidence** [assignment_rule.py L59–66](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L59-L66) `AssignmentRule.validate_assignment_days`; [assignment_rule.py L220–221](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L220-L221) `AssignmentRule.get_assignment_days`; [assignment_rule.py L435–445](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L435-L445) `get_repeated`

---

<a id="f-perm-flow-173"></a>

### F-PERM-FLOW-173 · Changing a rule drops the cached rule lists

`automation` · trigger `on change of an Assignment Rule (cache clearing)` · applies to Assignment Rule · confidence high

When an Assignment Rule clears its cache, the normal document cache is cleared and then two cached lists for its `document_type` are dropped: the list of rules that assign, and the list of rules that set due dates (keyed with the prefix `due_date_rules_for_`). The next assignment run therefore reads the rules afresh.

**Edge cases**

- Only the lists of the current `document_type` are dropped here, so when the target type of a rule is changed this method leaves the lists of the previous type cached.

**Porting notes**

- The rule lists are held in a client side cache and must be invalidated whenever a rule changes.

**Evidence** [assignment_rule.py L48–51](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L48-L51) `AssignmentRule.clear_cache`; [cache_manager.py L254–255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L254-L255) `clear_doctype_map`

---

<a id="f-perm-flow-174"></a>

### F-PERM-FLOW-174 · Assignment processing is wired to document events

`automation` · trigger `called-by:on_update, on_cancel and on_update_after_submit of every document` · applies to all documents · confidence high

The assignment engine `apply` runs for every document type after a document is updated, cancelled or updated after submission. The due date follower `update_due_date` runs after update and after update on submitted documents, but not on cancellation. The engine is also called directly when an incoming communication sets the status of its parent document back to Open.

**Porting notes**

- Both run synchronously inside the transaction of the document event.

**Evidence** [hooks.py L226–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L226-L258) `<module>`; [assignment_rule.py L278–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L278-L281) `apply`; [communication.py L692–700](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/communication/communication.py#L692-L700) `update_parent_document_on_communication`

---

<a id="f-perm-flow-175"></a>

### F-PERM-FLOW-175 · Assignment processing skip conditions and rule selection

`automation` · trigger `called-by:assignment events and bulk_apply` · applies to Assignment Rule, ToDo · confidence high

Assignment processing does nothing during patches, installation or the setup wizard, or for a log document type (the list `log_types`, which includes Version, DocShare and Email Queue). When only a type and name are given, the document is loaded and the current user must pass its permission check. The enabled rules of the document type are taken in descending `priority` from a cached list, and when there are none nothing else happens.

**Conditions**

- Rules are filtered to `disabled` = 0 and the document type of the document.

**Edge cases**

- A document passed by the caller is not permission checked.
- Data import is not one of the skip conditions of `apply`, so imported documents are assigned, unlike the due date follower which skips imports.

**Evidence** [assignment_rule.py L278–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L278-L308) `apply`; [__init__.py L127–142](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L127-L142) `<module>`; [cache_manager.py L247–251](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/cache_manager.py#L247-L251) `get_doctype_map`; [assignment_rule.py L380–389](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L380-L389) `update_due_date`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-176"></a>

### F-PERM-FLOW-176 · Existing assignments: unassign before reassigning

`state` · trigger `called-by:apply` · applies to Assignment Rule, ToDo · confidence high

The engine reads the ToDos of the document that are not Cancelled, at most 5 of them, with their source rule. If there are any, it walks the applicable rules in priority order and asks each to unassign; it stops at the first that does. Only when this succeeds, or when there were no ToDos at all, does it go on to try assigning; otherwise no new assignment is made.

**Edge cases**

- A rule that is not applicable on the current weekday is skipped for unassigning.
- Because only 5 ToDos are read, a rule whose assignment is beyond those rows is not recognised as having assigned the document.
- Closed ToDos count as existing assignments.

**Evidence** [assignment_rule.py L310–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L310-L327) `apply`; [assignment_rule.py L229–237](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L229-L237) `get_assignments`; [assignment_rule.py L68–72](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L68-L72) `AssignmentRule.apply_unassign`

---

<a id="f-perm-flow-177"></a>

### F-PERM-FLOW-177 · A rule unassigns only what it assigned, when its unassign condition holds

`state` · trigger `called-by:apply` · applies to Assignment Rule, ToDo · confidence high

A rule unassigns only if it has an `unassign_condition`, one of the ToDos read for the document ([F-PERM-FLOW-176](/kb/rules/f-perm-flow-2/#f-perm-flow-176)) carries this rule name, and the condition evaluates to true. It then cancels every ToDo of the document, including ones created by other rules or by hand, without permission checks. It reports failure when there was nothing to cancel.

**Evidence** [assignment_rule.py L68–72](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L68-L72) `AssignmentRule.apply_unassign`; [assignment_rule.py L104–107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L104-L107) `AssignmentRule.clear_assignment`; [assign_to.py L282–304](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L282-L304) `clear`; [assignment_rule.py L209–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L209-L218) `AssignmentRule.safe_eval`

---

<a id="f-perm-flow-178"></a>

### F-PERM-FLOW-178 · Assignment by the first matching rule

`automation` · trigger `called-by:apply` · applies to Assignment Rule, ToDo · confidence high

When assigning is allowed, the applicable rules are tried in descending priority. A rule assigns only when its `assign_condition` evaluates to true, and the loop stops at the first rule that reports success. A rule that is not applicable today, because it lists assignment days and the current weekday is not one of them, is skipped.

**Evidence** [assignment_rule.py L329–337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L329-L337) `apply`; [assignment_rule.py L74–76](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L74-L76) `AssignmentRule.apply_assign`; [assignment_rule.py L209–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L209-L218) `AssignmentRule.safe_eval`; [assignment_rule.py L223–226](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L223-L226) `AssignmentRule.is_rule_not_applicable_today`

---

<a id="f-perm-flow-179"></a>

### F-PERM-FLOW-179 · Creating the assignment

`automation` · trigger `called-by:AssignmentRule.apply_assign` · applies to Assignment Rule, ToDo · confidence high

The rule first cancels all existing ToDos of the document, then picks a user. If no user is returned or the User record does not exist, it reports failure, and the cancelled ToDos stay cancelled. Otherwise it assigns that one user without permission checks, with the rule `description` rendered as a restricted template over the document, the rule name, notification on, and a due date taken from the field named by `due_date_based_on` (empty when the rule names none). It then stores the user as `last_user` and reports success.

**Evidence** [assignment_rule.py L78–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L78-L102) `AssignmentRule.do_assignment`; [assign_to.py L282–304](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L282-L304) `clear`

---

<a id="f-perm-flow-180"></a>

### F-PERM-FLOW-180 · Effects of creating a ToDo assignment

`automation` · trigger `called-by:assignment creation` · applies to Assignment Rule, ToDo · confidence high

For each assignee an existing Open ToDo of the same document and user prevents a duplicate and a notice is shown. Otherwise a ToDo with status Open and priority Medium by default is inserted ignoring permissions, with a generated description when the given one is blank. A `assigned_to` field of the document, when it exists, is set to the assignee. An assignee who cannot access the document gets it shared, unless the system setting `disable_document_sharing` is on, in which case the assignment is refused. Users who follow assigned documents start following it, and the assignee is notified.

**Settings**

- System Settings `disable_document_sharing`: refuses assigning to users without access instead of sharing.

**Refused when**

- The assignee has no permission on the document and document sharing is disabled; the user is told to grant permission first.

**Evidence** [assign_to.py L72–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L72-L161) `_add`; [assignment_rule.py L78–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L78-L102) `AssignmentRule.do_assignment`

---

<a id="f-perm-flow-181"></a>

### F-PERM-FLOW-181 · Choice of assignment method

`calculation` · trigger `called-by:AssignmentRule.do_assignment` · applies to Assignment Rule · confidence high

The assignee is chosen according to the field `rule`: Round Robin, Load Balancing, Based on Field or Weighted Distribution. Any other value yields no user.

**Evidence** [assignment_rule.py L116–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L116-L127) `AssignmentRule.get_user`

---

<a id="f-perm-flow-182"></a>

### F-PERM-FLOW-182 · Round robin choice

`calculation` · trigger `called-by:AssignmentRule.get_user` · applies to Assignment Rule · confidence high

The last assigned user is read from the database with a row lock, not from the cached rule. If there is none, or it is the last entry of the `users` list, the first listed user is chosen; if it appears elsewhere in the list, the user after its first occurrence is chosen; if it is no longer listed, the first user is chosen.

**Edge cases**

- An empty user list is not guarded against.

**Porting notes**

- The row lock serialises concurrent assignments of the same rule until the transaction ends.

**Evidence** [assignment_rule.py L129–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L129-L147) `AssignmentRule.get_user_round_robin`

---

<a id="f-perm-flow-183"></a>

### F-PERM-FLOW-183 · Load balancing choice

`calculation` · trigger `called-by:AssignmentRule.get_user` · applies to Assignment Rule, ToDo · confidence high

For each user of the rule, the engine counts ToDos with status Open, allocated to that user, whose reference type is the rule `document_type`, regardless of which rule or person created them. The user with the smallest count is chosen, and ties go to the one listed first.

**Evidence** [assignment_rule.py L149–169](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L149-L169) `AssignmentRule.get_user_load_balancing`

---

<a id="f-perm-flow-184"></a>

### F-PERM-FLOW-184 · Assignee taken from a document field

`calculation` · trigger `called-by:AssignmentRule.get_user` · applies to Assignment Rule · confidence high

For the method Based on Field, the value of the configured `field` of the document is used. An empty value gives no user. A value that names an existing User is used directly; otherwise it is treated as an email address, trimmed and lower cased, and matched to a user other than the standard accounts.

**Evidence** [assignment_rule.py L171–180](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L171-L180) `AssignmentRule.get_user_based_on_field`; [__init__.py L125–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L125-L143) `get_user_by_email`

---

<a id="f-perm-flow-185"></a>

### F-PERM-FLOW-185 · Weighted distribution choice

`calculation` · trigger `called-by:AssignmentRule.get_user` · applies to Assignment Rule · confidence high

Rows of `weighted_users` that have a user take part, with a missing or zero `weight` counted as 1. With no such rows, or a total weight not above zero, no user is returned. The counter `current_index` is read with a row lock (0 when empty); its remainder by the total weight selects the user whose cumulative weight first exceeds it, and the counter is then increased by 1 without changing the modification time.

**Edge cases**

- The counter advances even if the later assignment is rejected because the user does not exist.

**Porting notes**

- The locked counter serialises concurrent assignments.

**Formula**

slot = current_index mod total_weight; chosen = first user whose running weight sum &gt; slot

**Evidence** [assignment_rule.py L182–207](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L182-L207) `AssignmentRule.get_weighted_user`

---

<a id="f-perm-flow-186"></a>

### F-PERM-FLOW-186 · Condition evaluation never blocks the document

`validation` · trigger `called-by:assignment conditions` · applies to Assignment Rule · confidence high

A condition field of a rule is evaluated only when it is filled, using the restricted evaluator with the document values as variables. If evaluation raises an error, an orange message says automatic assignment failed with the error text and the condition counts as false, so saving the document continues.

**Evidence** [assignment_rule.py L209–218](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L209-L218) `AssignmentRule.safe_eval`

---

<a id="f-perm-flow-187"></a>

### F-PERM-FLOW-187 · Weekday restriction of a rule

`validation` · trigger `called-by:apply` · applies to Assignment Rule · confidence high

A rule with assignment days applies only when the current weekday name is among them; a rule with no days applies every day. A request level override `assignment_day` replaces today when it is set.

**Evidence** [assignment_rule.py L223–226](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L223-L226) `AssignmentRule.is_rule_not_applicable_today`; [assignment_rule.py L220–221](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L220-L221) `AssignmentRule.get_assignment_days`; [data.py L881–893](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L881-L893) `get_weekday`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-188"></a>

### F-PERM-FLOW-188 · Closing by close condition after a run that assigned nothing

`state` · trigger `called-by:apply` · applies to Assignment Rule, ToDo · confidence high

After assigning, the ToDos are read again with the same limited query that excludes Cancelled ones ([F-PERM-FLOW-176](/kb/rules/f-perm-flow-2/#f-perm-flow-176)), and only if some exist are the applicable rules walked again. When nothing new was assigned in this run and a rule close condition is true, every ToDo of the document, whatever its status, is set to Closed ignoring permissions and the walk stops. Rules not applicable on the current weekday are skipped ([F-PERM-FLOW-178](/kb/rules/f-perm-flow-2/#f-perm-flow-178)).

**Edge cases**

- Cancelled ToDos are also set to Closed by this step because the query filters only on the document.

**Evidence** [assignment_rule.py L339–367](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L339-L367) `apply`; [assignment_rule.py L229–237](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L229-L237) `get_assignments`

---

<a id="f-perm-flow-189"></a>

### F-PERM-FLOW-189 · Reopening closed assignments

`state` · trigger `called-by:apply` · applies to Assignment Rule, ToDo · confidence high

When nothing new was assigned and the first applicable rule reached has a false close condition, the Closed ToDos of the document are set back to Open, ignoring permissions. This is attempted only once per run, and if anything was reopened the walk stops.

**Evidence** [assignment_rule.py L344–373](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L344-L373) `apply`; [assignment_rule.py L259–275](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L259-L275) `reopen_closed_assignment`

---

<a id="f-perm-flow-190"></a>

### F-PERM-FLOW-190 · Per rule closing of open assignments

`state` · trigger `called-by:apply` · applies to Assignment Rule, ToDo · confidence high

For each applicable rule that the second walk reaches without stopping, including after a new assignment, the rule closes the assignments when its `close_condition` is true: every ToDo of the document that is neither Cancelled nor Closed is set to Closed without permission checks.

**Evidence** [assignment_rule.py L344–375](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L344-L375) `apply`; [assignment_rule.py L109–114](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L109-L114) `AssignmentRule.close_assignments`; [assign_to.py L176–195](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/assign_to.py#L176-L195) `close_all_assignments`

---

<a id="f-perm-flow-191"></a>

### F-PERM-FLOW-191 · Due date of assignments follows a document field

`automation` · trigger `called-by:on_update and on_update_after_submit of every document` · applies to Assignment Rule, ToDo · confidence high

Nothing happens during migration, patches, data import, the setup wizard or installation. For each enabled rule of the document type that has `due_date_based_on` set, if the document has that field and its value changed in this save, every Open ToDo created by that rule for the document gets the new value as its date, is marked as updated through the Assignment Rule, and is saved ignoring permissions.

**Edge cases**

- The weekday restriction of the rule is not considered.
- Closed and Cancelled ToDos keep their old date.

**Evidence** [assignment_rule.py L378–428](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L378-L428) `update_due_date`

---

<a id="f-perm-flow-192"></a>

### F-PERM-FLOW-192 · Applying rules to many documents at once

`automation` · trigger `api:frappe.automation.doctype.assignment_rule.assignment_rule.bulk_apply` · applies to Assignment Rule, ToDo · confidence high

The list view action applies the assignment rules to a list of document names, given as a list or JSON text. With more than 5 names each one is queued as a background job; otherwise they are processed immediately in order. Each document is loaded and permission checked by the engine, and the method returns whether background processing was used.

**Evidence** [assignment_rule.py L241–256](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L241-L256) `bulk_apply`; [assignment_rule.py L278–293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L278-L293) `apply`

---

<a id="f-perm-flow-193"></a>

### F-PERM-FLOW-193 · List of document types that have enabled rules

`report` · trigger `called-by:server code` · applies to Assignment Rule · confidence high

This helper returns the `document_type` of every enabled Assignment Rule, one entry per rule, so a type with several rules appears several times.

**Open questions**

- No caller of this helper was found in the framework.

**Evidence** [assignment_rule.py L431–432](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L431-L432) `get_assignment_rules`

---

<a id="f-perm-flow-194"></a>

### F-PERM-FLOW-194 · Order of auto repeat validation

`validation` · trigger `validate` · applies to Auto Repeat · confidence high

Saving an Auto Repeat derives its status, then checks the reference document type, permission on the reference document, submit on creation, dates, recipients and repeat days, computes the next schedule date, links the reference document, clears the link when completed or disabled, and finally checks that the `subject` and `message` templates are valid.

**Refused when**

- The `subject` or `message` template has a syntax error; the user is told the line and the syntax problem.

**Evidence** [auto_repeat.py L79–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L79-L92) `AutoRepeat.validate`; [jinja.py L96–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/jinja.py#L96-L108) `validate_template`

---

<a id="f-perm-flow-195"></a>

### F-PERM-FLOW-195 · A past start date is moved to today

`defaulting` · trigger `before_insert` · applies to Auto Repeat · confidence high

When a new Auto Repeat is inserted outside test runs and its `start_date` is earlier than today, the start date is replaced by today.

**Evidence** [auto_repeat.py L94–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L94-L98) `AutoRepeat.before_insert`

---

<a id="f-perm-flow-196"></a>

### F-PERM-FLOW-196 · Reference document is notified and unlinked

`automation` · trigger `on_update, on_trash` · applies to Auto Repeat · confidence high

After an Auto Repeat is saved, the reference document is told to refresh in open clients. When an Auto Repeat is deleted, the `auto_repeat` field of the reference document is cleared and it is notified.

**Evidence** [auto_repeat.py L100–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L100-L101) `AutoRepeat.on_update`; [auto_repeat.py L103–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L103-L105) `AutoRepeat.on_trash`

---

<a id="f-perm-flow-197"></a>

### F-PERM-FLOW-197 · Next schedule date on save

`calculation` · trigger `validate` · applies to Auto Repeat · confidence high

A disabled auto repeat has no `next_schedule_date`. Otherwise it is recalculated from the `start_date` on every save, using the rolling calculation that never returns a past date, and the save is refused if an end date exists and is earlier than the result.

**Refused when**

- The computed next date is after the end date; the user is told the next scheduled date cannot be later than the end date.

**Edge cases**

- The calculation replaces a result beyond the end date with the date passed in, here the start date, so this refusal is rarely reached and the stored next date can equal the start date.

**Evidence** [auto_repeat.py L107–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L107-L113) `AutoRepeat.set_dates`

---

<a id="f-perm-flow-198"></a>

### F-PERM-FLOW-198 · Completed or disabled rules release the reference document

`state` · trigger `validate` · applies to Auto Repeat · confidence high

If the status is Completed or the rule is disabled, the `auto_repeat` field of the reference document is cleared, undoing the link set just before.

**Evidence** [auto_repeat.py L115–117](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L115-L117) `AutoRepeat.unlink_if_applicable`

---

<a id="f-perm-flow-199"></a>

### F-PERM-FLOW-199 · Reference type must allow auto repeat

`validation` · trigger `validate` · applies to Auto Repeat · confidence high

Outside tests and patches, the reference document type must have `allow_auto_repeat` enabled, otherwise the save is refused.

**Refused when**

- The reference type does not allow auto repeat; the user is told to enable it in Customize Form.

**Evidence** [auto_repeat.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L119-L127) `AutoRepeat.validate_reference_doctype`

---

<a id="f-perm-flow-200"></a>

### F-PERM-FLOW-200 · Write access on the reference document is required

`permission` · trigger `validate` · applies to Auto Repeat · confidence high

When the Auto Repeat is new or its `reference_doctype` or `reference_document` changed, the current user must have write permission on the reference document. The check is skipped during patches and when permissions are ignored.

**Refused when**

- The user has no write permission on the reference document; the framework permission error is raised.

**Evidence** [auto_repeat.py L129–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L129-L137) `AutoRepeat.validate_reference_permission`

---

<a id="f-perm-flow-201"></a>

### F-PERM-FLOW-201 · Submit on creation needs a submittable type

`validation` · trigger `validate` · applies to Auto Repeat · confidence high

The option `submit_on_creation` is refused for a reference type that is not submittable.

**Refused when**

- Submit on creation is enabled for a type that cannot be submitted; the user is told so.

**Evidence** [auto_repeat.py L139–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L139-L145) `AutoRepeat.validate_submit_on_creation`

---

<a id="f-perm-flow-202"></a>

### F-PERM-FLOW-202 · End date checks

`validation` · trigger `validate` · applies to Auto Repeat · confidence high

Outside patches, when an end date is given it must not be earlier than the start date, must not be today and must not equal the start date.

**Refused when**

- The end date is earlier than the start date; the user is told the end date must be after the start date.
- The end date is today.
- The end date equals the start date.

**Edge cases**

- A past end date is accepted and leads to the status Completed.

**Evidence** [auto_repeat.py L147–163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L147-L163) `AutoRepeat.validate_dates`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

---

<a id="f-perm-flow-203"></a>

### F-PERM-FLOW-203 · Recipients required for email notification

`validation` · trigger `validate` · applies to Auto Repeat · confidence high

With `notify_by_email` set, `recipients` must be filled. Line breaks are removed, the text is split into addresses at commas, and every address must be valid.

**Refused when**

- Notification is on and no recipients are given.
- One of the recipient addresses is invalid; the user is told which.

**Edge cases**

- Because line breaks are removed before splitting, addresses separated only by a line break are run together.

**Evidence** [auto_repeat.py L165–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L165-L175) `AutoRepeat.validate_email_id`; [__init__.py L299–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L299-L309) `split_emails`

---

<a id="f-perm-flow-204"></a>

### F-PERM-FLOW-204 · Repeat weekdays must be unique

`validation` · trigger `validate` · applies to Auto Repeat · confidence high

The weekday rows in `repeat_on_days` may not contain the same day twice.

**Refused when**

- A weekday is repeated; the user is told which days.

**Evidence** [auto_repeat.py L177–187](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L177-L187) `AutoRepeat.validate_auto_repeat_days`; [auto_repeat.py L414–415](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L414-L415) `AutoRepeat.get_auto_repeat_days`; [assignment_rule.py L435–445](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L435-L445) `get_repeated`

---

<a id="f-perm-flow-205"></a>

### F-PERM-FLOW-205 · One auto repeat per document

`state` · trigger `validate` · applies to Auto Repeat · confidence high

If the reference document already names a different Auto Repeat in `auto_repeat`, the save is refused (patches excepted). Otherwise the reference document is updated to name this one.

**Refused when**

- The reference document is already on another auto repeat; the user is told which.

**Evidence** [auto_repeat.py L189–197](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L189-L197) `AutoRepeat.update_auto_repeat_id`

---

<a id="f-perm-flow-206"></a>

### F-PERM-FLOW-206 · Auto repeat status

`state` · trigger `validate` · applies to Auto Repeat · confidence high

The status is Disabled when the rule is disabled; otherwise Completed when it has an end date earlier than today; otherwise Active.

**Evidence** [auto_repeat.py L199–205](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L199-L205) `AutoRepeat.update_status`; [auto_repeat.py L207–208](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L207-L208) `AutoRepeat.is_completed`

---

<a id="f-perm-flow-207"></a>

### F-PERM-FLOW-207 · Schedule preview

`report` · trigger `api:AutoRepeat.get_auto_repeat_schedule` · applies to Auto Repeat · confidence high

Without an end date the preview holds one row with the next date from today onwards. With an end date it lists every occurrence after the start date, past ones included, while the date is not later than the end date. Each row gives the reference document, frequency and date.

**Evidence** [auto_repeat.py L211–237](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L211-L237) `AutoRepeat.get_auto_repeat_schedule`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-208"></a>

### F-PERM-FLOW-208 · Next date for monthly based frequencies

`calculation` · trigger `called-by:schedule calculation` · applies to Auto Repeat · confidence high

For Monthly, Quarterly, Half-yearly and Yearly the step is 1, 3, 6 or 12 months. The next date is the `start_date` plus a month count equal to the step plus the calendar months from the start month to the month of the given date. The day is 31 (month end) when `repeat_on_last_day` is set, otherwise `repeat_on_day` when filled, otherwise the start day, shortened to the length of the month.

**Formula**

month_count = step + (calendar months between start_date and schedule_date); next = start_date + month_count months, day = 31 if last day else repeat_on_day

**Evidence** [auto_repeat.py L348–368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L348-L368) `AutoRepeat.get_next_schedule_date`; [auto_repeat.py L31–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L31-L33) `<module>`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`; [auto_repeat.py L517–520](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L517-L520) `get_next_date`

---

<a id="f-perm-flow-209"></a>

### F-PERM-FLOW-209 · Next date for day based frequencies

`calculation` · trigger `called-by:schedule calculation` · applies to Auto Repeat · confidence high

Daily adds 1 day and Fortnightly adds 14 days to the given date; Weekly adds the weekly offset. Any frequency that is not Weekly or Fortnightly and not month based is treated as daily.

**Evidence** [auto_repeat.py L359–368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L359-L368) `AutoRepeat.get_next_schedule_date`; [auto_repeat.py L384–393](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L384-L393) `AutoRepeat.get_days`

---

<a id="f-perm-flow-210"></a>

### F-PERM-FLOW-210 · Rolling forward past dates and the end date limit

`calculation` · trigger `called-by:schedule calculation` · applies to Auto Repeat · confidence high

Unless the full schedule is being listed, a result earlier than today is advanced by further steps until it is today or later (month based dates are recomputed from the start date with a growing month count). If the result is then later than `end_date`, the date that was passed in is returned instead.

**Evidence** [auto_repeat.py L369–382](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L369-L382) `AutoRepeat.get_next_schedule_date`

---

<a id="f-perm-flow-211"></a>

### F-PERM-FLOW-211 · Weekly offset with chosen weekdays

`calculation` · trigger `called-by:AutoRepeat.get_days` · applies to Auto Repeat · confidence high

Without repeat days a weekly rule advances 7 days. With repeat days, if more than one is chosen or the weekday of the given date is not one of them, the date advances to the next chosen weekday after it, wrapping around the week (Monday is 0, Sunday 6). If the only chosen day is the weekday of the given date, it advances 7 days.

**Formula**

offset = (7 + next_weekday_number - current_schedule_day) mod 7

**Evidence** [auto_repeat.py L395–412](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L395-L412) `AutoRepeat.get_offset_for_weekly_frequency`; [auto_repeat.py L536–545](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L536-L545) `get_next_weekday`; [auto_repeat.py L33–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L33-L41) `<module>`; [auto_repeat.py L414–415](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L414-L415) `AutoRepeat.get_auto_repeat_days`

---

<a id="f-perm-flow-212"></a>

### F-PERM-FLOW-212 · Creating the recurring documents

`automation` · trigger `called-by:create_repeated_entries` · applies to Auto Repeat · confidence high

The owner of the Auto Repeat must be able to read the reference document, otherwise the run is logged and skipped. When `generate_separate_documents_for_each_assignee` is set and there are assignees, one new document per assignee is made; otherwise one document is made and all assignees are assigned to it. With `notify_by_email` and recipients, a notification is sent for every new document.

**Edge cases**

- A run skipped because the owner cannot read the reference document ends normally: the rule is not disabled, and the daily job still moves `next_schedule_date` forward, so that occurrence is lost.

**Evidence** [auto_repeat.py L239–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L239-L265) `AutoRepeat.create_documents`; [auto_repeat.py L267–272](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L267-L272) `AutoRepeat.make_new_documents`; [auto_repeat.py L559–570](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L559-L570) `create_repeated_entries`

---

<a id="f-perm-flow-213"></a>

### F-PERM-FLOW-213 · Failure disables the auto repeat

`automation` · trigger `called-by:AutoRepeat.create_documents` · applies to Auto Repeat · confidence high

Any error while creating or notifying is logged and the rule is set to disabled directly in the database, without changing its status. If a reference document is set and this is not a test, an email with the error log link goes to the system managers and to the owner unless the owner is Administrator. The system managers are the enabled holders of the System Manager role whose user record is not cancelled and is not one of the standard accounts. The owner is added only when the owner account is enabled, is not Guest and has an email address.

**Edge cases**

- No rollback is made here, so documents already inserted before the error remain.
- The status stays as it was although the rule is disabled.

**Evidence** [auto_repeat.py L239–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L239-L265) `AutoRepeat.create_documents`; [auto_repeat.py L493–494](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L493-L494) `AutoRepeat.disable_auto_repeat`; [auto_repeat.py L496–514](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L496-L514) `AutoRepeat.notify_error_to_user`; [user.py L351–365](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L351-L365) `get_system_managers`; [__init__.py L114–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L114-L122) `get_email_addresses`

---

<a id="f-perm-flow-214"></a>

### F-PERM-FLOW-214 · Building one new document

`automation` · trigger `called-by:AutoRepeat.make_new_documents and create_documents` · applies to Auto Repeat · confidence high

The reference document is loaded, the owner must have read permission on it, and it is copied without identity fields and without the fields marked not to be copied. The copy is adjusted, marked as created via this Auto Repeat, and inserted ignoring permissions. Assignees are then assigned to it with its title as description, and with `submit_on_creation` it is submitted.

**Refused when**

- The owner lacks read permission on the reference document; the framework permission error is raised.

**Evidence** [auto_repeat.py L274–296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L274-L296) `AutoRepeat.make_new_document`; [document.py L4044–4083](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4044-L4083) `copy_doc`

---

<a id="f-perm-flow-215"></a>

### F-PERM-FLOW-215 · Field values of a repeated document

`defaulting` · trigger `called-by:AutoRepeat.make_new_document` · applies to Auto Repeat · confidence high

The copy is made a draft. When the fields exist, `set_posting_time` is set to 1 and `auto_repeat` to this rule. The fields `naming_series`, `ignore_pricing_rule`, `posting_time`, `select_print_heading`, `user_remark`, `remarks` and `owner` are taken from the reference document when the type has them. Every mandatory Date field gets the `next_schedule_date`. The service period is then set and the `on_recurring` method of the document type is run with the reference document and the rule.

**Evidence** [auto_repeat.py L298–328](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L298-L328) `AutoRepeat.update_doc`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-216"></a>

### F-PERM-FLOW-216 · Service period of the repeated document

`calculation` · trigger `called-by:AutoRepeat.update_doc` · applies to Auto Repeat · confidence high

The period is set only when the reference document has a `from_date` and the new type has a `to_date` field. The reference is period 0 and the new document is period n counted from the `start_date`: for month based frequencies n is the months from start to the schedule date divided by the step, rounded down; for others n is the days from start divided by 1, 7 or 14, rounded down. `from_date` and `to_date` are then set from the reference period.

**Formula**

month based: n = (month_diff(schedule, start) - 1) // step; otherwise n = date_diff(schedule, start) // days

**Evidence** [auto_repeat.py L330–346](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L330-L346) `AutoRepeat.set_auto_repeat_period`; [auto_repeat.py L31–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L31-L33) `<module>`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`

---

<a id="f-perm-flow-217"></a>

### F-PERM-FLOW-217 · Bounds of period n

`calculation` · trigger `called-by:AutoRepeat.set_auto_repeat_period` · applies to Auto Repeat · confidence high

Period n starts n steps after the reference start date and ends one day before the start of period n plus 1, always counted from the reference start so that month end dates do not drift. For day based frequencies it is a block of that many days.

**Evidence** [auto_repeat.py L523–533](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L523-L533) `get_auto_repeat_period`; [auto_repeat.py L517–520](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L517-L520) `get_next_date`

---

<a id="f-perm-flow-218"></a>

### F-PERM-FLOW-218 · Notification of a repeated document

`integration` · trigger `called-by:AutoRepeat.create_documents` · applies to Auto Repeat · confidence high

The subject defaults to "New" plus type and name, and is rendered as a restricted template only if it contains a brace. The print format is the rule `print_format` or the default of the type, and the PDF is attached while acting as the rule owner, in the document language or the print format default. If that raises a permission error, no attachment is sent and the body instead explains that the document was created and could not be attached. Otherwise the body is a default sentence, or the rule message (rendered only if it contains a brace). The email is sent to `recipients` and recorded against the new document.

**Settings**

- Print Settings Allow Print for Draft: the explanatory text says enabling it lets the draft be attached.

**Edge cases**

- Only a permission error while attaching is handled here; any other error leaves this method, and the caller that generates documents treats it as a failed run and disables the rule.

**Porting notes**

- The session user is switched to the owner and restored afterwards.

**Evidence** [auto_repeat.py L417–476](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L417-L476) `AutoRepeat.send_notification`; [auto_repeat.py L247–262](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L247-L262) `AutoRepeat.create_documents`

---

<a id="f-perm-flow-219"></a>

### F-PERM-FLOW-219 · Fetching recipient addresses from contacts

`integration` · trigger `api:AutoRepeat.fetch_linked_contacts` · applies to Auto Repeat · confidence high

When both `reference_doctype` and `reference_document` are set, the email addresses (`email_id`) of the contacts that link to the reference document, and of the contacts that the document links to through its Link fields of type Contact, are collected without duplicates and placed in `recipients`, joined by commas. Both lookups use the permission-checked list query, so only contacts the current user may see are included. If none are found a notice is shown and the field is left unchanged. The method does not save the document.

**Conditions**

- `reference_doctype` and `reference_document` are both set; otherwise nothing happens.

**Edge cases**

- The order of the addresses is not defined, and contacts with an empty email address are not filtered out before joining.

**Evidence** [auto_repeat.py L479–491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L479-L491) `AutoRepeat.fetch_linked_contacts`; [contact.py L518–540](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.py#L518-L540) `get_contacts_linking_to`

---

<a id="f-perm-flow-220"></a>

### F-PERM-FLOW-220 · Daily scheduling of auto repeats

`automation` · trigger `scheduler:daily_maintenance` · applies to Auto Repeat · confidence high

The daily maintenance job, unless a job for the same work is already queued for the site, collects the due rules for today and queues their processing on the long queue. Which rules are due is decided by [F-PERM-FLOW-221](/kb/rules/f-perm-flow-2/#f-perm-flow-221).

**Evidence** [auto_repeat.py L549–556](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L549-L556) `make_auto_repeat_entry`; [hooks.py L346–352](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/hooks.py#L346-L352) `<module>`

---

<a id="f-perm-flow-221"></a>

### F-PERM-FLOW-221 · Which rules are due

`report` · trigger `called-by:make_auto_repeat_entry` · applies to Auto Repeat · confidence high

Due rules are those with status Active, a `next_schedule_date` on or before the date (today by default), and either no end date or an end date on or after the next schedule date.

**Evidence** [auto_repeat.py L577–589](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L577-L589) `get_auto_repeat_entries`

---

<a id="f-perm-flow-222"></a>

### F-PERM-FLOW-222 · Processing due auto repeats

`automation` · trigger `called-by:background job from make_auto_repeat_entry` · applies to Auto Repeat · confidence high

A document is generated only for an enabled rule whose `next_schedule_date` equals today. The next date is then calculated and stored if the loaded rule was not disabled. Afterwards a rule whose end date has passed is marked Completed and saved.

**Edge cases**

- A rule whose next date is already in the past, for example after a missed run, is selected but generates nothing and its date is not advanced.
- A failure inside generation disables the stored rule but the loaded copy still looks enabled, so the next date is advanced anyway.
- Saving a rule marked Completed runs the normal validation again, so it can be refused by any of the save checks.

**Evidence** [auto_repeat.py L559–574](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L559-L574) `create_repeated_entries`

---

<a id="f-perm-flow-223"></a>

### F-PERM-FLOW-223 · Creating an auto repeat from a document

`integration` · trigger `api:frappe.automation.doctype.auto_repeat.auto_repeat.make_auto_repeat` · applies to Auto Repeat · confidence high

The method creates an Auto Repeat for the given document with frequency Daily unless given, start date today unless given, and the optional end date, and saves it with normal permission checks.

**Edge cases**

- The desk repeat dialog calls this method with the frequency, start date and end date that the user entered.

**Evidence** [auto_repeat.py L593–610](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L593-L610) `make_auto_repeat`; [common.js L390–398](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/common.js#L390-L398) `<module>`

---

<a id="f-perm-flow-224"></a>

### F-PERM-FLOW-224 · Types selectable for auto repeat

`report` · trigger `api:frappe.automation.doctype.auto_repeat.auto_repeat.get_auto_repeat_doctypes` · applies to Auto Repeat · confidence high

The picker offers the union of types enabled for auto repeat through a Property Setter and through the type definition (`allow_auto_repeat`), filtered to names containing the typed text (case sensitive), without paging.

**Evidence** [auto_repeat.py L616–639](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L616-L639) `get_auto_repeat_doctypes`

---

<a id="f-perm-flow-225"></a>

### F-PERM-FLOW-225 · Repointing an auto repeat

`integration` · trigger `api:frappe.automation.doctype.auto_repeat.auto_repeat.update_reference` · applies to Auto Repeat · confidence high

The caller needs write permission on the Auto Repeat and on the new reference document. The `reference_document` is then written directly, so no validation runs, the old document keeps its link and the new one is not linked.

**Edge cases**

- ERPNext sales and buying forms call this method with the current document name as the new reference when the document carries an `auto_repeat` value.

**Evidence** [auto_repeat.py L643–648](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L643-L648) `update_reference`; [sales_common.js L522–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L522-L529) `<module>`

---

<a id="f-perm-flow-226"></a>

### F-PERM-FLOW-226 · Preview of the notification text

`integration` · trigger `api:frappe.automation.doctype.auto_repeat.auto_repeat.generate_message_preview` · applies to Auto Repeat · confidence high

A POST request by a user with write permission on Auto Repeat renders the rule `message` against the reference document, which the user must be able to access, and the `subject` if set, otherwise a prompt to add one.

**Evidence** [auto_repeat.py L652–662](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L652-L662) `generate_message_preview`

---

<a id="f-perm-flow-227"></a>

### F-PERM-FLOW-227 · Custom permission changes clear the type cache

`automation` · trigger `on_update, on_trash` · applies to Custom DocPerm · confidence high

Saving or deleting a Custom DocPerm clears all cached data of the document type it applies to (`parent`).

**Evidence** [custom_docperm.py L37–38](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L37-L38) `CustomDocPerm.on_update`; [custom_docperm.py L40–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L40-L41) `CustomDocPerm.on_trash`

---

<a id="f-perm-flow-228"></a>

### F-PERM-FLOW-228 · Permission log entries are filed under the type

`data-model` · trigger `called-by:permission logging` · applies to Custom DocPerm · confidence high

Permission log entries for a Custom DocPerm change are recorded against the DocType named in `parent`.

**Evidence** [custom_docperm.py L43–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L43-L44) `CustomDocPerm.get_permission_log_options`

---

<a id="f-perm-flow-229"></a>

### F-PERM-FLOW-229 · Updating one custom permission row

`integration` · trigger `called-by:update_permission_property and User Type permission setup` · applies to Custom DocPerm · confidence high

The named Custom DocPerm is loaded, the given values are applied and it is saved ignoring permissions.

**Evidence** [custom_docperm.py L47–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L47-L50) `update_custom_docperm`; [permissions.py L687–711](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L687-L711) `update_permission_property`

---

<a id="f-perm-flow-230"></a>

### F-PERM-FLOW-230 · Purging old deleted documents

`automation` · trigger `scheduler:log clean up when registered in Log Settings` · applies to Deleted Document · confidence high

Entries created more than a number of days ago (180 unless another value is passed) are removed directly from the table. The log clean up passes the retention days configured in Log Settings.

**Settings**

- Log Settings retention days for this log type.

**Open questions**

- Deleted Document is not in the default retention list, so it is purged only if an administrator registers it.

**Evidence** [deleted_document.py L32–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L32-L37) `DeletedDocument.clear_old_logs`; [log_settings.py L82–97](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/log_settings/log_settings.py#L82-L97) `LogSettings.clear_logs`

---

<a id="f-perm-flow-231"></a>

### F-PERM-FLOW-231 · Restoring a deleted document: who may do it and what happens

`state` · trigger `api:frappe.core.doctype.deleted_document.deleted_document.restore` · applies to Deleted Document · confidence high

Restoring is first subject to these refusals: the caller needs the System Manager role, an entry already marked `restored` is refused, and the user needs create permission on the document type and read permission on the rebuilt document. The document is rebuilt from the stored `data`, flagged as coming from a restore, and inserted as new. If the insert is rejected because of the document status (a cancelled document), it is restored as a draft: the status is set to 0, the workflow state field of an active workflow is emptied if filled, and it is inserted again. Any other insert error is passed on to the caller.

**Refused when**

- The caller does not have the System Manager role; the request is refused.
- The entry was already restored; the user is told so.
- The user has no create permission on the document type; the user is told they may not create or restore it.
- The user has no read permission on the rebuilt document; the user is told they may not restore it.

**Edge cases**

- Cancelled documents come back as drafts with a notice.

**Evidence** [deleted_document.py L42–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L42-L57) `restore`; [deleted_document.py L48–74](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L48-L74) `restore`; [deleted_document.py L40–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L40-L57) `restore`

---

<a id="f-perm-flow-232"></a>

### F-PERM-FLOW-232 · Original metadata and bookkeeping after restore

`data-model` · trigger `called-by:restore` · applies to Deleted Document · confidence high

The original owner, creation time, modification time and modifier are written back without changing the modification stamp, a comment records the restore, and the entry is marked `restored` with the new name. A success message is shown unless the caller suppresses it.

**Evidence** [deleted_document.py L59–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L59-L96) `restore`

---

<a id="f-perm-flow-233"></a>

### F-PERM-FLOW-233 · Restoring several documents

`automation` · trigger `api:frappe.core.doctype.deleted_document.deleted_document.bulk_restore` · applies to Deleted Document · confidence high

A System Manager can restore a list of entries. Each is restored and committed on its own, with progress shown. Already restored entries are reported as invalid; other errors are reported as failed and rolled back. The three lists are returned.

**Porting notes**

- Commits per entry, so the batch is not atomic.

**Evidence** [deleted_document.py L100–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L100-L122) `bulk_restore`

---

<a id="f-perm-flow-234"></a>

### F-PERM-FLOW-234 · Share validation order and target hook

`validation` · trigger `validate` · applies to DocShare · confidence high

Saving a share checks the user, the right to share and submit suitability, then completes the implied rights, and finally runs the `validate_share` method of the shared document with the share as argument.

**Evidence** [docshare.py L34–39](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L34-L39) `DocShare.validate`; [docshare.py L47–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L47-L50) `DocShare.get_doc`

---

<a id="f-perm-flow-235"></a>

### F-PERM-FLOW-235 · A share names a user or everyone

`validation` · trigger `validate` · applies to DocShare · confidence high

A share for `everyone` has its `user` cleared; otherwise a user is mandatory.

**Refused when**

- Neither everyone nor a user is given; the user is told a user is mandatory for sharing.

**Evidence** [docshare.py L52–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L52-L56) `DocShare.validate_user`

---

<a id="f-perm-flow-236"></a>

### F-PERM-FLOW-236 · Right to share

`permission` · trigger `validate, on_trash` · applies to DocShare · confidence high

Creating or changing a share requires the current user to hold the share right on the shared document, unless the flag `ignore_share_permission` is set.

**Refused when**

- The user lacks share permission on the document.

**Evidence** [docshare.py L58–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L58-L62) `DocShare.check_share_permission`; [docshare.py L47–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L47-L50) `DocShare.get_doc`

---

<a id="f-perm-flow-237"></a>

### F-PERM-FLOW-237 · Submit right only on submittable types

`validation` · trigger `validate` · applies to DocShare · confidence high

A share granting `submit` is refused when the shared document type is not submittable.

**Refused when**

- Submit permission is shared for a type that cannot be submitted.

**Evidence** [docshare.py L64–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L64-L70) `DocShare.check_is_submittable`

**Tests cited** `TestDocShare.test_share_with_submit_perm`

---

<a id="f-perm-flow-238"></a>

### F-PERM-FLOW-238 · Implied rights of a share

`defaulting` · trigger `validate` · applies to DocShare · confidence high

Granting share, write or submit also grants read, and granting submit also grants write.

**Evidence** [docshare.py L41–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L41-L45) `DocShare.cascade_permissions_downwards`

**Tests cited** `TestDocShare.test_share_with_submit_perm`

---

<a id="f-perm-flow-239"></a>

### F-PERM-FLOW-239 · Comment when a document is shared

`automation` · trigger `after_insert` · applies to DocShare · confidence high

A new share adds a Shared comment to the document naming who shared it and either everyone or the user.

**Evidence** [docshare.py L72–81](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L72-L81) `DocShare.after_insert`

---

<a id="f-perm-flow-240"></a>

### F-PERM-FLOW-240 · Removing a share

`automation` · trigger `on_trash` · applies to DocShare · confidence high

Deleting a share checks the share right again unless that check is ignored, and adds an Unshared comment to the document.

**Refused when**

- The user lacks share permission when removing the share (raised by the permission check it calls).

**Edge cases**

- For a share with everyone the `user` is empty, and the name helper then takes the current user, so the comment names the current user instead of everyone.

**Evidence** [docshare.py L83–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L83-L92) `DocShare.on_trash`; [__init__.py L62–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L62-L65) `get_fullname`

---

<a id="f-perm-flow-241"></a>

### F-PERM-FLOW-241 · Indexes on shares

`data-model` · trigger `called-by:on_doctype_update` · applies to DocShare · confidence high

Shares are indexed on user with shared type, and on shared type with shared name.

**Evidence** [docshare.py L95–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L95-L98) `on_doctype_update`

---

<a id="f-perm-flow-242"></a>

### F-PERM-FLOW-242 · Order of naming rule validation

`validation` · trigger `validate` · applies to Document Naming Rule · confidence high

Saving a naming rule checks the condition fields and then looks for a duplicate rule.

**Evidence** [document_naming_rule.py L32–34](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L32-L34) `DocumentNamingRule.validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-243"></a>

### F-PERM-FLOW-243 · Naming rule cache is cleared

`automation` · trigger `on_update, on_trash` · applies to Document Naming Rule · confidence high

Saving or deleting a naming rule drops the cached list of rules of its `document_type`.

**Evidence** [document_naming_rule.py L36–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L36-L37) `DocumentNamingRule.clear_doctype_map`; [document_naming_rule.py L39–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L39-L40) `DocumentNamingRule.on_update`; [document_naming_rule.py L42–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L42-L43) `DocumentNamingRule.on_trash`

---
