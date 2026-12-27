---
title: "F-PERM-FLOW: rules 001 to 121"
description: "Rule catalogue for Framework permissions, workflow, numeric helpers, trees and recurrence, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Framework permissions, workflow, numeric helpers, trees and recurrence](/kb/framework/f-perm-flow/). Source: `frappe/frappe` at `1e59ebb81219`.

<a id="f-perm-flow-001"></a>

### F-PERM-FLOW-001 · Amended Document Naming Settings: per document type amendment naming override row

`data-model` · trigger `called-by:document type definition loading` · applies to Amended Document Naming Settings · confidence high

Each `Amended Document Naming Settings` row is a child table row that names a document type (`document_type`, a mandatory link to DocType that must be unique) and the way an amended copy of it is named (`action`). The `action` choice is mandatory, offers Amend Counter or Default Naming, and defaults to Amend Counter.

**Edge cases**

- The uniqueness rule means a document type can have only one override row.

**Evidence** [amended_document_naming_settings.json L13–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/amended_document_naming_settings/amended_document_naming_settings.json#L13-L33) `<module>`; [amended_document_naming_settings.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/amended_document_naming_settings/amended_document_naming_settings.py#L8-L8) `AmendedDocumentNamingSettings`

---

<a id="f-perm-flow-002"></a>

### F-PERM-FLOW-002 · Assignment Rule: identity, targeting and activation fields

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule · confidence high

An `Assignment Rule` is named by the user when it is created, records changes, and allows renaming. It targets one document type (`document_type`, mandatory), has an integer `priority`, a `disabled` check that is off by default, and a mandatory `description` that defaults to Automatic Assignment.

**Evidence** [assignment_rule.json L3–4](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L3-L4) `<module>`; [assignment_rule.json L36–67](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L36-L67) `<module>`; [assignment_rule.json L205–205](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L205-L205) `<module>`; [assignment_rule.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L16-L16) `AssignmentRule`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-003"></a>

### F-PERM-FLOW-003 · Assignment Rule: assign, unassign and close conditions

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule · confidence high

An `Assignment Rule` holds three conditions written as Python expressions. The assign condition (`assign_condition`) is mandatory, while the unassign condition (`unassign_condition`) and the close condition (`close_condition`) are optional and may be left empty.

**Evidence** [assignment_rule.json L73–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L73-L92) `<module>`; [assignment_rule.json L125–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L125-L131) `<module>`; [assignment_rule.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L16-L16) `AssignmentRule`

---

<a id="f-perm-flow-004"></a>

### F-PERM-FLOW-004 · Assignment Rule: distribution method and user lists

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule · confidence high

The distribution method (`rule`) is mandatory and is one of Round Robin, Load Balancing, Based on Field or Weighted Distribution. The user list (`users`) is shown and mandatory only for Round Robin and Load Balancing, the source field (`field`) only for Based on Field, and the weighted user table (`weighted_users`) only for Weighted Distribution. `last_user` is a read-only link to the last assigned user and `current_index` is a read-only counter shown for Weighted Distribution.

**Evidence** [assignment_rule.json L98–120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L98-L120) `<module>`; [assignment_rule.json L151–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L151-L176) `<module>`; [assignment_rule.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L16-L16) `AssignmentRule`

---

<a id="f-perm-flow-005"></a>

### F-PERM-FLOW-005 · Assignment Rule: working days and due date source

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule · confidence high

An `Assignment Rule` must list at least one assignment day in the `assignment_days` child table. The optional due date source (`due_date_based_on`) is a selection whose choices are filled from the target document type, and it is shown only when `document_type` has a value.

**Evidence** [assignment_rule.json L137–150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L137-L150) `<module>`; [assignment_rule.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L16-L16) `AssignmentRule`

---

<a id="f-perm-flow-006"></a>

### F-PERM-FLOW-006 · Assignment Rule: only System Manager manages rules

`permission` · trigger `validate and every read or write of the record` · applies to Assignment Rule · confidence high

Only the role System Manager is granted access to `Assignment Rule` records, with read, write, create, delete, print, email, export, report and share rights. Users without that role get no access through this definition.

**Evidence** [assignment_rule.json L187–200](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.json#L187-L200) `<module>`; [assignment_rule.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.py#L16-L16) `AssignmentRule`

---

<a id="f-perm-flow-007"></a>

### F-PERM-FLOW-007 · Assignment Rule Day: weekday row

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule Day · confidence high

An `Assignment Rule Day` child row holds one weekday (`day`) chosen from Monday through Sunday. The field is not marked mandatory, so an empty row is accepted by the definition.

**Evidence** [assignment_rule_day.json L11–19](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_day/assignment_rule_day.json#L11-L19) `<module>`; [assignment_rule_day.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_day/assignment_rule_day.py#L8-L8) `AssignmentRuleDay`

---

<a id="f-perm-flow-008"></a>

### F-PERM-FLOW-008 · Assignment Rule User: user and weight row

`data-model` · trigger `called-by:document type definition loading` · applies to Assignment Rule User · confidence high

An `Assignment Rule User` child row links one user (`user`, mandatory) and carries an integer weight (`weight`) that defaults to 1. The weight only matters for weighted distribution.

**Evidence** [assignment_rule_user.json L12–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_user/assignment_rule_user.json#L12-L30) `<module>`; [assignment_rule_user.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule_user/assignment_rule_user.py#L8-L8) `AssignmentRuleUser`

---

<a id="f-perm-flow-009"></a>

### F-PERM-FLOW-009 · Auto Repeat: numbering, title and change history

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat · confidence high

An `Auto Repeat` record is numbered by the pattern AUT-AR- followed by a five digit counter. Its title and search field is the reference document, changes are tracked, renaming and data import are allowed.

**Evidence** [auto_repeat.json L4–6](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L4-L6) `<module>`; [auto_repeat.json L51–58](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L51-L58) `<module>`; [auto_repeat.json L271–276](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L271-L276) `<module>`; [auto_repeat.py L44–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L44-L44) `AutoRepeat`

---

<a id="f-perm-flow-010"></a>

### F-PERM-FLOW-010 · Auto Repeat: source document and schedule window

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat · confidence high

An `Auto Repeat` must name the source document type (`reference_doctype`) and source record (`reference_document`, not copied on duplication). The start date (`start_date`) is mandatory and defaults to today, the end date (`end_date`) is optional, `disabled` is off by default and not copied, and `status` is a hidden read-only value among Active, Disabled or Completed (or blank).

**Evidence** [auto_repeat.json L43–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L43-L83) `<module>`; [auto_repeat.json L173–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L173-L181) `<module>`; [auto_repeat.py L44–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L44-L44) `AutoRepeat`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-011"></a>

### F-PERM-FLOW-011 · Auto Repeat: frequency and day selection fields

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat · confidence high

The `frequency` is mandatory and one of Daily, Weekly, Fortnightly, Monthly, Quarterly, Half-yearly or Yearly. The day of month (`repeat_on_day`) is shown for Monthly, Quarterly, Half-yearly and Yearly unless `repeat_on_last_day` is ticked. The last day option is shown only for Monthly, the weekday table (`repeat_on_days`) only for Weekly, and `next_schedule_date` is read-only and not copied.

**Evidence** [auto_repeat.json L89–115](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L89-L115) `<module>`; [auto_repeat.json L182–195](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L182-L195) `<module>`; [auto_repeat.py L44–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L44-L44) `AutoRepeat`

---

<a id="f-perm-flow-012"></a>

### F-PERM-FLOW-012 · Auto Repeat: email notification fields

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat · confidence high

Email notification is off by default (`notify_by_email`). When on, the form shows recipients (`recipients`), an email template link (`template`), a subject, a message body that by default refers to the attached document's type and name, and a `print_format`. The contact fetch button (`get_contacts`) and preview button (`preview_message`) appear only when notification is on and both the reference document type and record are set.

**Evidence** [auto_repeat.json L121–172](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L121-L172) `<module>`; [auto_repeat.py L44–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L44-L44) `AutoRepeat`

---

<a id="f-perm-flow-013"></a>

### F-PERM-FLOW-013 · Auto Repeat: generation options and assignees

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat · confidence high

Two checks, both off by default, control generation: submit the new document on creation (`submit_on_creation`) and generate a separate document for each assignee (`generate_separate_documents_for_each_assignee`). The assignees are a multi-select list of users (`assignee`).

**Evidence** [auto_repeat.json L196–222](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L196-L222) `<module>`; [auto_repeat.py L44–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L44-L44) `AutoRepeat`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-014"></a>

### F-PERM-FLOW-014 · Auto Repeat: full access for System Manager and accounting roles

`permission` · trigger `validate and every read or write of the record` · applies to Auto Repeat · confidence high

The roles System Manager, Accounts Manager and Accounts User each receive read, write, create, delete, print, email, export, report and share rights on `Auto Repeat` records. No other role is granted access by the definition.

**Evidence** [auto_repeat.json L232–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.json#L232-L269) `<module>`; [auto_repeat.py L44–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L44-L44) `AutoRepeat`

---

<a id="f-perm-flow-015"></a>

### F-PERM-FLOW-015 · Auto Repeat Day: weekday row

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat Day · confidence high

An `Auto Repeat Day` child row holds one mandatory weekday (`day`) from Monday through Sunday, used by weekly repetition.

**Evidence** [auto_repeat_day.json L11–21](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_day/auto_repeat_day.json#L11-L21) `<module>`; [auto_repeat_day.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_day/auto_repeat_day.py#L8-L8) `AutoRepeatDay`

---

<a id="f-perm-flow-016"></a>

### F-PERM-FLOW-016 · Auto Repeat User: assignee row

`data-model` · trigger `called-by:document type definition loading` · applies to Auto Repeat User · confidence high

An `Auto Repeat User` child row holds one mandatory user link (`user`) naming an assignee of the generated documents.

**Evidence** [auto_repeat_user.json L12–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_user/auto_repeat_user.json#L12-L23) `<module>`; [auto_repeat_user.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat_user/auto_repeat_user.py#L8-L8) `AutoRepeatUser`

---

<a id="f-perm-flow-017"></a>

### F-PERM-FLOW-017 · Custom DocPerm: record shape and role scope

`data-model` · trigger `called-by:document type definition loading` · applies to Custom DocPerm · confidence high

A `Custom DocPerm` record has a random name, is titled by its `parent` document type, is marked read-only in the form, and allows data import. It names a mandatory role (`role`), an `if_owner` flag (off by default), a permission level `permlevel` (default 0), and the document type it applies to (`parent`, read-only).

**Evidence** [custom_docperm.json L3–4](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L3-L4) `<module>`; [custom_docperm.json L43–76](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L43-L76) `<module>`; [custom_docperm.json L215–221](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L215-L221) `<module>`; [custom_docperm.json L257–257](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L257-L257) `<module>`; [custom_docperm.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L8-L8) `CustomDocPerm`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-018"></a>

### F-PERM-FLOW-018 · Custom DocPerm: rights flags and their defaults

`data-model` · trigger `called-by:document type definition loading` · applies to Custom DocPerm · confidence high

A `Custom DocPerm` rule carries one check per right: `select`, `read`, `write`, `create`, `delete`, `submit`, `cancel`, `amend`, `mask`, `report`, `export`, `import`, `share`, `print` and `email`. Only `read` and `export` default to on; all others default to off, which differs from the defaults of the standard `DocPerm` table.

**Evidence** [custom_docperm.json L82–227](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L82-L227) `<module>`; [custom_docperm.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L8-L8) `CustomDocPerm`

---

<a id="f-perm-flow-019"></a>

### F-PERM-FLOW-019 · Custom DocPerm: only System Manager edits custom permissions

`permission` · trigger `validate and every read or write of the record` · applies to Custom DocPerm · confidence high

Only System Manager is granted rights on `Custom DocPerm` records: read, write, create, delete, print, email, export, import, report and share.

**Evidence** [custom_docperm.json L237–251](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.json#L237-L251) `<module>`; [custom_docperm.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_docperm/custom_docperm.py#L8-L8) `CustomDocPerm`

---

<a id="f-perm-flow-020"></a>

### F-PERM-FLOW-020 · DocPerm: record shape and role scope

`data-model` · trigger `called-by:document type definition loading` · applies to DocPerm · confidence high

A `DocPerm` row is a child table row of a document type with a random name. It names a mandatory role (`role`), applies only to records the user created when `if_owner` is ticked (off by default), and belongs to a permission level `permlevel` that defaults to 0.

**Edge cases**

- The meaning of `if_owner` as an owner restriction is implemented by the permission engine, not by the definition.

**Evidence** [docperm.json L3–3](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L3-L3) `<module>`; [docperm.json L41–74](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L41-L74) `<module>`; [docperm.json L220–220](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L220-L220) `<module>`; [docperm.py L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.py#L7-L7) `DocPerm`

---

<a id="f-perm-flow-021"></a>

### F-PERM-FLOW-021 · DocPerm: rights flags and their defaults

`data-model` · trigger `called-by:document type definition loading` · applies to DocPerm · confidence high

A new `DocPerm` row starts with `read`, `write`, `create`, `delete`, `report`, `export`, `share`, `print` and `email` switched on. The rights `submit`, `cancel`, `amend`, `import`, `select` and `mask` start switched off.

**Evidence** [docperm.json L80–215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L80-L215) `<module>`; [docperm.py L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.py#L7-L7) `DocPerm`

---

<a id="f-perm-flow-022"></a>

### F-PERM-FLOW-022 · DocShare: who is shared what

`data-model` · trigger `called-by:document type definition loading` · applies to DocShare · confidence high

A `DocShare` record shares one record, identified by a mandatory document type (`share_doctype`) and record name (`share_name`), with a user (`user`) or with everyone (`everyone`, off by default). The user field is optional. The record has a random name, is marked read-only, cannot be created from the list view, allows import and tracks changes.

**Evidence** [docshare.json L3–4](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L3-L4) `<module>`; [docshare.json L22–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L22-L47) `<module>`; [docshare.json L66–72](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L66-L72) `<module>`; [docshare.json L87–87](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L87-L87) `<module>`; [docshare.json L108–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L108-L112) `<module>`; [docshare.py L12–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L12-L12) `DocShare`

---

<a id="f-perm-flow-023"></a>

### F-PERM-FLOW-023 · DocShare: shared rights and notification

`data-model` · trigger `called-by:document type definition loading` · applies to DocShare · confidence high

A `DocShare` grants any of `read`, `write`, `share` and `submit`, each off by default. Notification by email (`notify_by_email`) is on by default.

**Evidence** [docshare.json L48–85](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L48-L85) `<module>`; [docshare.py L12–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L12-L12) `DocShare`

---

<a id="f-perm-flow-024"></a>

### F-PERM-FLOW-024 · DocShare: only System Manager administers share records

`permission` · trigger `validate and every read or write of the record` · applies to DocShare · confidence high

Only System Manager is granted direct rights on `DocShare` records: read, write, create, delete, export, import, report and share.

**Evidence** [docshare.json L95–107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.json#L95-L107) `<module>`; [docshare.py L12–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docshare/docshare.py#L12-L12) `DocShare`

---

<a id="f-perm-flow-025"></a>

### F-PERM-FLOW-025 · Deleted Document: stored copy of a deleted record

`data-model` · trigger `called-by:document type definition loading` · applies to Deleted Document · confidence high

A `Deleted Document` keeps the original record name (`deleted_name`), its document type (`deleted_doctype`), the serialised content (`data`), a `restored` flag (off by default) and the name given on restore (`new_name`). All of these are read-only. The record is titled by `deleted_name`, tracks changes and cannot be created by users from the list.

**Evidence** [deleted_document.json L18–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.json#L18-L63) `<module>`; [deleted_document.json L82–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.json#L82-L83) `<module>`; [deleted_document.py L13–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L13-L13) `DeletedDocument`

---

<a id="f-perm-flow-026"></a>

### F-PERM-FLOW-026 · Deleted Document: System Manager may read, export and delete

`permission` · trigger `validate and every read or write of the record` · applies to Deleted Document · confidence high

Only System Manager is granted rights on `Deleted Document` records, limited to read, export and delete. No create or write right is granted.

**Evidence** [deleted_document.json L70–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.json#L70-L77) `<module>`; [deleted_document.py L13–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.py#L13-L13) `DeletedDocument`

---

<a id="f-perm-flow-027"></a>

### F-PERM-FLOW-027 · Document Naming Rule: target, activation and ordering

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Rule · confidence high

A `Document Naming Rule` applies to one mandatory document type (`document_type`), can be switched off with `disabled` (off by default), carries an integer `priority`, and may list conditions in a child table (`conditions`). Lists of rules are sorted by priority in descending order, titled by the document type, and changes are tracked.

**Evidence** [document_naming_rule.json L21–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L21-L35) `<module>`; [document_naming_rule.json L75–87](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L75-L87) `<module>`; [document_naming_rule.json L115–119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L115-L119) `<module>`; [document_naming_rule.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L11-L11) `DocumentNamingRule`

---

<a id="f-perm-flow-028"></a>

### F-PERM-FLOW-028 · Document Naming Rule: prefix and counter fields

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Rule · confidence high

A `Document Naming Rule` requires a `prefix` and a number of digits (`prefix_digits`, default 5). The last used number is kept in `counter` (default 0), which is hidden, read-only and not copied to duplicates.

**Edge cases**

- The definition also carries a conditional mandatory expression for both fields that refers to a `naming_by` value, which this document type does not define.

**Evidence** [document_naming_rule.json L36–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L36-L62) `<module>`; [document_naming_rule.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L11-L11) `DocumentNamingRule`

---

<a id="f-perm-flow-029"></a>

### F-PERM-FLOW-029 · Document Naming Rule: only System Manager manages naming rules

`permission` · trigger `validate and every read or write of the record` · applies to Document Naming Rule · confidence high

Only System Manager is granted rights on `Document Naming Rule` records: read, write, create, delete, print, email, export, report and share.

**Evidence** [document_naming_rule.json L100–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.json#L100-L113) `<module>`; [document_naming_rule.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.py#L11-L11) `DocumentNamingRule`

---

<a id="f-perm-flow-030"></a>

### F-PERM-FLOW-030 · Document Naming Rule Condition: field comparison row

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Rule Condition · confidence high

A `Document Naming Rule Condition` child row has three mandatory parts: the field to test (`field`), the comparison operator (`condition`, one of =, !=, &gt;, &lt;, &gt;= or &lt;=) and the comparison `value` stored as text.

**Evidence** [document_naming_rule_condition.json L13–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule_condition/document_naming_rule_condition.json#L13-L37) `<module>`; [document_naming_rule_condition.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule_condition/document_naming_rule_condition.py#L8-L8) `DocumentNamingRuleCondition`

---

<a id="f-perm-flow-031"></a>

### F-PERM-FLOW-031 · Document Naming Settings: single settings screen for series maintenance

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Settings · confidence high

`Document Naming Settings` is a single record. It offers a transaction type picker (`transaction_type`), a series `prefix` picker, the counter value `current_value`, the editable series list (`naming_series_options`), a test box (`try_naming_series`) with a read-only `series_preview`, and a `user_must_always_select` check (off by default). The series list, test box and select-always check show only after a transaction type is chosen.

**Evidence** [document_naming_settings.json L43–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L43-L50) `<module>`; [document_naming_settings.json L64–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L64-L113) `<module>`; [document_naming_settings.json L145–145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L145-L145) `<module>`; [document_naming_settings.py L13–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L13-L13) `NamingSeriesNotSetError`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-032"></a>

### F-PERM-FLOW-032 · Document Naming Settings: action buttons and amendment naming defaults

`data-model` · trigger `called-by:document type definition loading` · applies to Document Naming Settings · confidence high

The update button shows only once a transaction type is chosen. The buttons on `Document Naming Settings` update the series of the chosen transaction (`update`), update the series start value, and save amendment naming changes (`update_amendment_naming`). The default amendment naming (`default_amend_naming`) is mandatory with choices Amend Counter or Default Naming (default Amend Counter), and per document type exceptions are listed in `amend_naming_override`.

**Evidence** [document_naming_settings.json L51–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L51-L56) `<module>`; [document_naming_settings.json L75–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L75-L80) `<module>`; [document_naming_settings.json L94–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L94-L98) `<module>`; [document_naming_settings.json L121–141](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L121-L141) `<module>`; [document_naming_settings.py L13–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L13-L13) `NamingSeriesNotSetError`

---

<a id="f-perm-flow-033"></a>

### F-PERM-FLOW-033 · Document Naming Settings: only System Manager may change naming settings

`permission` · trigger `validate and every read or write of the record` · applies to Document Naming Settings · confidence high

Only System Manager is granted rights on `Document Naming Settings`: read, write, create, print, email and share.

**Evidence** [document_naming_settings.json L152–162](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.json#L152-L162) `<module>`; [document_naming_settings.py L13–13](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.py#L13-L13) `NamingSeriesNotSetError`

---

<a id="f-perm-flow-034"></a>

### F-PERM-FLOW-034 · Role: identity and behaviour flags

`data-model` · trigger `called-by:document type definition loading` · applies to Role · confidence high

A `Role` is named by its mandatory, unique `role_name`. It may set a `home_page`, be restricted to a domain (`restrict_to_domain`), be `disabled` (off), marked custom (`is_custom`, off), grant desk access (`desk_access`, on by default) and require two factor authentication (`two_factor_auth`, off). Roles can be renamed, track changes and have translatable names.

**Evidence** [role.json L3–4](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L3-L4) `<module>`; [role.json L33–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L33-L84) `<module>`; [role.json L178–179](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L178-L179) `<module>`; [role.py L14–14](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L14-L14) `Role`

---

<a id="f-perm-flow-035"></a>

### F-PERM-FLOW-035 · Role: System Manager manages, desk users may select

`permission` · trigger `validate and every read or write of the record` · applies to Role · confidence high

System Manager is granted read, write, create, delete, print, email, report and share rights on `Role`. The Desk User role receives only the `select` right, which lets system users pick a role in link fields.

**Evidence** [role.json L156–172](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.json#L156-L172) `<module>`; [role.py L14–14](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.py#L14-L14) `Role`

---

<a id="f-perm-flow-036"></a>

### F-PERM-FLOW-036 · Submission Queue: queued submission tracking fields

`data-model` · trigger `called-by:document type definition loading` · applies to Submission Queue · confidence high

A `Submission Queue` record has a random name and tracks one background submission: the job (`job_id`), the referenced document (`ref_doctype`, `ref_docname`), a hidden `status` of Queued, Finished or Failed, the end time (`ended_at`) and any error text (`exception`). All are read-only. `enqueued_by` and `created_at` are virtual fields computed rather than stored.

**Evidence** [submission_queue.json L3–3](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.json#L3-L3) `<module>`; [submission_queue.json L22–88](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.json#L22-L88) `<module>`; [submission_queue.py L17–17](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L17-L17) `SubmissionQueue`

---

<a id="f-perm-flow-037"></a>

### F-PERM-FLOW-037 · Submission Queue: System Manager reads all, desk users only their own

`permission` · trigger `validate and every read or write of the record` · applies to Submission Queue · confidence high

System Manager may read, export, report, print, email and share every `Submission Queue` record. A Desk User may only read records that they own. No role is granted create, write or delete.

**Evidence** [submission_queue.json L98–113](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.json#L98-L113) `<module>`; [submission_queue.py L17–17](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L17-L17) `SubmissionQueue`

---

<a id="f-perm-flow-038"></a>

### F-PERM-FLOW-038 · User Permission: restriction subject and value

`data-model` · trigger `called-by:document type definition loading` · applies to User Permission · confidence high

A `User Permission` restricts one user (`user`) to one value: the document type of the allowed record (`allow`) and the record itself (`for_value`). All three are mandatory. The list is titled by user, data import is allowed and changes are tracked.

**Evidence** [user_permission.json L3–3](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L3-L3) `<module>`; [user_permission.json L22–49](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L22-L49) `<module>`; [user_permission.json L117–118](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L117-L118) `<module>`; [user_permission.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L16-L16) `UserPermission`

---

<a id="f-perm-flow-039"></a>

### F-PERM-FLOW-039 · User Permission: applicability and hierarchy options

`data-model` · trigger `called-by:document type definition loading` · applies to User Permission · confidence high

A `User Permission` can be marked as the default value (`is_default`, off), applies to all document types unless `apply_to_all_doctypes` is unticked (it is on by default), and can be limited to one document type (`applicable_for`), shown only when apply to all is off. The `hide_descendants` flag is off by default and hidden in the definition.

**Evidence** [user_permission.json L50–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L50-L86) `<module>`; [user_permission.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L16-L16) `UserPermission`

---

<a id="f-perm-flow-040"></a>

### F-PERM-FLOW-040 · User Permission: only System Manager manages user restrictions

`permission` · trigger `validate and every read or write of the record` · applies to User Permission · confidence high

Only System Manager is granted rights on `User Permission` records: read, write, create, delete, print, email, export, report and share.

**Evidence** [user_permission.json L99–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.json#L99-L112) `<module>`; [user_permission.py L16–16](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L16-L16) `UserPermission`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-041"></a>

### F-PERM-FLOW-041 · Version: change log entry

`data-model` · trigger `called-by:document type definition loading` · applies to Version · confidence high

A `Version` entry records changes to one record, identified by a mandatory document type (`ref_doctype`) and record name (`docname`). The change details are stored in a hidden `data` field and displayed through an HTML area (`table_html`). Entries have random names, are titled by record name, track changes and cannot be created by users from the list.

**Evidence** [version.json L4–4](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.json#L4-L4) `<module>`; [version.json L18–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.json#L18-L55) `<module>`; [version.json L81–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.json#L81-L82) `<module>`; [version.py L15–15](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L15-L15) `Version`

---

<a id="f-perm-flow-042"></a>

### F-PERM-FLOW-042 · Version: read by System Manager, delete by Administrator

`permission` · trigger `validate and every read or write of the record` · applies to Version · confidence high

System Manager may read, export and report on `Version` entries. The Administrator role may read and delete them. No role is granted write or create.

**Evidence** [version.json L63–75](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.json#L63-L75) `<module>`; [version.py L15–15](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L15-L15) `Version`

---

<a id="f-perm-flow-043"></a>

### F-PERM-FLOW-043 · Workflow: identity and target

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow · confidence high

A `Workflow` is named by its mandatory, unique `workflow_name` and applies to one mandatory document type (`document_type`). Four checks, all off by default, control it: `is_active`, `override_status`, `send_email_alert` and `enable_action_confirmation`. Workflows can be renamed and changes are tracked.

**Evidence** [workflow.json L4–5](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L4-L5) `<module>`; [workflow.json L27–72](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L27-L72) `<module>`; [workflow.json L140–140](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L140-L140) `<module>`; [workflow.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L11-L11) `Workflow`

---

<a id="f-perm-flow-044"></a>

### F-PERM-FLOW-044 · Workflow: states, transitions and state field

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow · confidence high

A `Workflow` holds its states in the `states` child table and its transitions in `transitions`. The document field that stores the current state is named in `workflow_state_field`, which is mandatory and defaults to `workflow_state`. The hidden `workflow_data` field stores builder layout data as JSON.

**Evidence** [workflow.json L79–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L79-L112) `<module>`; [workflow.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L11-L11) `Workflow`

---

<a id="f-perm-flow-045"></a>

### F-PERM-FLOW-045 · Workflow: only System Manager manages workflows

`permission` · trigger `validate and every read or write of the record` · applies to Workflow · confidence high

Only System Manager is granted rights on `Workflow` records: read, write, create, delete, print, email and share.

**Evidence** [workflow.json L123–134](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.json#L123-L134) `<module>`; [workflow.py L11–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.py#L11-L11) `Workflow`

---

<a id="f-perm-flow-046"></a>

### F-PERM-FLOW-046 · Workflow Action: pending approval record

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Action · confidence high

A `Workflow Action` records an action on one referenced record (`reference_doctype`, `reference_name`) with a `status` of Open or Completed. The `user` and `workflow_state` fields are hidden. Records are titled by the referenced name and changes are tracked.

**Evidence** [workflow_action.json L20–53](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.json#L20-L53) `<module>`; [workflow_action.json L98–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.json#L98-L99) `<module>`; [workflow_action.py L27–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L27-L27) `WorkflowAction`

---

<a id="f-perm-flow-047"></a>

### F-PERM-FLOW-047 · Workflow Action: completion and permitted roles

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Action · confidence high

A `Workflow Action` keeps who completed it (`completed_by`) and through which role (`completed_by_role`), both read-only and shown only once filled. The roles allowed to act are a read-only multi-select (`permitted_roles`).

**Evidence** [workflow_action.json L54–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.json#L54-L80) `<module>`; [workflow_action.py L27–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L27-L27) `WorkflowAction`

---

<a id="f-perm-flow-048"></a>

### F-PERM-FLOW-048 · Workflow Action: desk users may read and delete

`permission` · trigger `validate and every read or write of the record` · applies to Workflow Action · confidence high

The Desk User role is granted only read and delete rights on `Workflow Action`; no other role appears in the definition. Which records each user actually sees is decided elsewhere.

**Open questions**

- The list filtering of actions per user is implemented in the controller, not in the definition.

**Evidence** [workflow_action.json L88–94](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.json#L88-L94) `<module>`; [workflow_action.py L27–27](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action.py#L27-L27) `WorkflowAction`

---

<a id="f-perm-flow-049"></a>

### F-PERM-FLOW-049 · Workflow Action Master: action name master

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Action Master · confidence high

A `Workflow Action Master` is named by its mandatory, unique `workflow_action_name`, can be renamed and tracks changes.

**Evidence** [workflow_action_master.json L3–20](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.json#L3-L20) `<module>`; [workflow_action_master.json L46–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.json#L46-L46) `<module>`; [workflow_action_master.py L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.py#L7-L7) `WorkflowActionMaster`

---

<a id="f-perm-flow-050"></a>

### F-PERM-FLOW-050 · Workflow Action Master: only System Manager maintains actions

`permission` · trigger `validate and every read or write of the record` · applies to Workflow Action Master · confidence high

Only System Manager is granted rights on `Workflow Action Master`: read, write, create, delete, print, email and share.

**Evidence** [workflow_action_master.json L30–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.json#L30-L41) `<module>`; [workflow_action_master.py L7–7](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_master/workflow_action_master.py#L7-L7) `WorkflowActionMaster`

---

<a id="f-perm-flow-051"></a>

### F-PERM-FLOW-051 · Workflow Action Permitted Role: permitted role row

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Action Permitted Role · confidence high

A `Workflow Action Permitted Role` child row holds one role link (`role`), which is not marked mandatory.

**Evidence** [workflow_action_permitted_role.json L13–21](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_permitted_role/workflow_action_permitted_role.json#L13-L21) `<module>`; [workflow_action_permitted_role.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action_permitted_role/workflow_action_permitted_role.py#L8-L8) `WorkflowActionPermittedRole`

---

<a id="f-perm-flow-052"></a>

### F-PERM-FLOW-052 · Workflow Document State: state, document status and edit role

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Document State · confidence high

Each `Workflow Document State` row names a mandatory `state`, the document status it maps to (`doc_status`, 0, 1 or 2, default 0) and the mandatory role that may edit documents in that state (`allow_edit`). `is_optional_state` and `avoid_status_override` are off by default, and `workflow_builder_id` is a hidden builder key.

**Evidence** [workflow_document_state.json L26–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L26-L46) `<module>`; [workflow_document_state.json L60–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L60-L69) `<module>`; [workflow_document_state.json L84–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L84-L111) `<module>`; [workflow_document_state.json L128–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L128-L128) `<module>`; [workflow_document_state.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.py#L8-L8) `WorkflowDocumentState`

---

<a id="f-perm-flow-053"></a>

### F-PERM-FLOW-053 · Workflow Document State: field update and notification

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Document State · confidence high

A state row may set a document field when entered: the field (`update_field`) and value (`update_value`), with `evaluate_as_expression` (off by default) asking for the value to be evaluated. It may also carry a `message`, an email template for the next action (`next_action_email_template`) and a `send_email` check that is on by default.

**Evidence** [workflow_document_state.json L47–83](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L47-L83) `<module>`; [workflow_document_state.json L112–125](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.json#L112-L125) `<module>`; [workflow_document_state.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_document_state/workflow_document_state.py#L8-L8) `WorkflowDocumentState`

---

<a id="f-perm-flow-054"></a>

### F-PERM-FLOW-054 · Workflow State: state master and display style

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow State · confidence high

A `Workflow State` is named by its mandatory, unique `workflow_state_name`. It has a hidden `icon` and a display `style` chosen from Primary, Info, Success, Warning, Danger, Inverse or blank. Import is allowed, names are translatable and changes are tracked.

**Evidence** [workflow_state.json L3–4](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.json#L3-L4) `<module>`; [workflow_state.json L17–38](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.json#L17-L38) `<module>`; [workflow_state.json L70–71](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.json#L70-L71) `<module>`; [workflow_state.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.py#L8-L8) `WorkflowState`

---

<a id="f-perm-flow-055"></a>

### F-PERM-FLOW-055 · Workflow State: System Manager manages, desk users select

`permission` · trigger `validate and every read or write of the record` · applies to Workflow State · confidence high

System Manager is granted read, write, create, delete, print, email and share rights on `Workflow State`. The Desk User role receives only the `select` right.

**Evidence** [workflow_state.json L49–64](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.json#L49-L64) `<module>`; [workflow_state.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_state/workflow_state.py#L8-L8) `WorkflowState`

---

<a id="f-perm-flow-056"></a>

### F-PERM-FLOW-056 · Workflow Transition: from state, action, to state and role

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Transition · confidence high

Each `Workflow Transition` row defines a move and requires the current `state`, the `action` (a link to Workflow Action Master), the `next_state` and the role allowed to perform it (`allowed`).

**Evidence** [workflow_transition.json L23–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.json#L23-L62) `<module>`; [workflow_transition.json L112–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.json#L112-L112) `<module>`; [workflow_transition.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.py#L8-L8) `WorkflowTransition`

---

<a id="f-perm-flow-057"></a>

### F-PERM-FLOW-057 · Workflow Transition: guard, self approval and tasks

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Transition · confidence high

A transition allows self approval by default (`allow_self_approval` is on) and may carry a Python `condition`. The option to email the creator (`send_email_to_creator`, off) is shown only when self approval is on. A transition may link a set of follow-up tasks (`transition_tasks`); `workflow_builder_id` is a hidden builder key.

**Evidence** [workflow_transition.json L63–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.json#L63-L109) `<module>`; [workflow_transition.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition/workflow_transition.py#L8-L8) `WorkflowTransition`

---

<a id="f-perm-flow-058"></a>

### F-PERM-FLOW-058 · Workflow Transition Task: task row

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Transition Task · confidence high

A `Workflow Transition Task` row has a mandatory `task` selection, is enabled by default (`enabled`), and runs synchronously unless `asynchronous` is ticked. The `link` field, which points at the script or webhook, is shown and mandatory only when the task is Server Script or Webhook and carries the fetch-if-empty flag.

**Evidence** [workflow_transition_task.json L14–51](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_task/workflow_transition_task.json#L14-L51) `<module>`; [workflow_transition_task.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_task/workflow_transition_task.py#L8-L8) `WorkflowTransitionTask`

---

<a id="f-perm-flow-059"></a>

### F-PERM-FLOW-059 · Workflow Transition Tasks: named task set

`data-model` · trigger `called-by:document type definition loading` · applies to Workflow Transition Tasks · confidence high

A `Workflow Transition Tasks` record is named by the user, can be renamed and holds its task rows in the `tasks` child table.

**Evidence** [workflow_transition_tasks.json L3–18](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.json#L3-L18) `<module>`; [workflow_transition_tasks.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.py#L8-L8) `WorkflowTransitionTasks`

---

<a id="f-perm-flow-060"></a>

### F-PERM-FLOW-060 · Workflow Transition Tasks: only System Manager manages task sets

`permission` · trigger `validate and every read or write of the record` · applies to Workflow Transition Tasks · confidence high

Only System Manager is granted rights on `Workflow Transition Tasks`: read, write, create, delete, print, email, export, report and share.

**Evidence** [workflow_transition_tasks.json L29–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.json#L29-L42) `<module>`; [workflow_transition_tasks.py L8–8](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_transition_tasks/workflow_transition_tasks.py#L8-L8) `WorkflowTransitionTasks`

---

<a id="f-perm-flow-061"></a>

### F-PERM-FLOW-061 · Assignment Rule form: ToDo cannot be targeted

`validation` · trigger `client` · applies to Assignment Rule · confidence high

On the `Assignment Rule` form, the `document_type` picker excludes the ToDo document type, so a rule cannot be set up through the form to assign ToDo records.

**Edge cases**

- This is a picker filter in the browser; it is not a server side refusal.

**Evidence** [assignment_rule.js L12–19](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.js#L12-L19) `<module>`

---

<a id="f-perm-flow-062"></a>

### F-PERM-FLOW-062 · Assignment Rule form: choices for source field and due date field

`defaulting` · trigger `client` · applies to Assignment Rule · confidence high

When the form refreshes or `document_type` changes, the source field list (`field`) is filled with an Owner entry followed by the target's Dynamic Link and Data fields and its Link fields that point to User. If a target is set, `due_date_based_on` is also filled with a blank entry followed by the target's Date and Datetime fields; each entry is labelled with the field label, or the field name when there is no label. The code would hide `due_date_based_on` when the option list is empty, but the blank entry is always in that list, so the field is not hidden this way even when the target has no date field.

**Evidence** [assignment_rule.js L59–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.js#L59-L79) `<module>`; [assignment_rule.js L6–10](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.js#L6-L10) `<module>`; [assignment_rule.js L22–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.js#L22-L24) `<module>`; [form.js L2483–2509](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/form.js#L2483-L2509) `<module>`

---

<a id="f-perm-flow-063"></a>

### F-PERM-FLOW-063 · Assignment Rule form: weekday preset buttons

`automation` · trigger `client` · applies to Assignment Rule · confidence high

The assignment days grid has three buttons, Weekends, Weekdays and All Days. Pressing one clears the `assignment_days` table and adds one row per day: Saturday and Sunday for Weekends, Monday to Friday for Weekdays, and Monday through Sunday for All Days.

**Evidence** [assignment_rule.js L26–48](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.js#L26-L48) `<module>`

---

<a id="f-perm-flow-064"></a>

### F-PERM-FLOW-064 · Assignment Rule form: method description

`automation` · trigger `client` · applies to Assignment Rule · confidence high

Choosing the distribution method (`rule`) shows help text under it: sequential assignment for Round Robin, assignment to the person with the fewest assignments for Load Balancing, and assignment to the user named in a field for Based on Field. Weighted Distribution gets no description.

**Evidence** [assignment_rule.js L50–57](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/assignment_rule/assignment_rule.js#L50-L57) `<module>`

---

<a id="f-perm-flow-065"></a>

### F-PERM-FLOW-065 · Auto Repeat form: pickers for source type, source record and print format

`validation` · trigger `client` · applies to Auto Repeat · confidence high

The `Auto Repeat` form restricts three pickers. Source document types come from the server query `get_auto_repeat_doctypes`; the source record (`reference_document`) must have an empty `auto_repeat` value and a document status other than 2; and `print_format` must belong to the selected document type.

**Evidence** [auto_repeat.js L6–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L6-L29) `<module>`

---

<a id="f-perm-flow-066"></a>

### F-PERM-FLOW-066 · Auto Repeat form: setup hint and view button

`automation` · trigger `client` · applies to Auto Repeat · confidence high

A new `Auto Repeat` shows a headline telling the user to enable repetition for the document type from Customize Form. When the form has no unsaved changes, a button opens the list of the reference document type filtered to records whose `auto_repeat` equals this record.

**Evidence** [auto_repeat.js L31–48](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L31-L48) `<module>`

---

<a id="f-perm-flow-067"></a>

### F-PERM-FLOW-067 · Auto Repeat form: schedule preview panel

`report` · trigger `client` · applies to Auto Repeat · confidence high

On refresh, if the form is saved and `status` is not Disabled, the browser calls `get_auto_repeat_schedule` and renders the returned schedule in a dashboard section; a missing result renders as an empty list. Otherwise the dashboard is hidden.

**Evidence** [auto_repeat.js L113–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L113-L128) `<module>`; [auto_repeat.js L50–51](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L50-L51) `<module>`

---

<a id="f-perm-flow-068"></a>

### F-PERM-FLOW-068 · Auto Repeat form: submit on creation shown only for submittable types

`defaulting` · trigger `client` · applies to Auto Repeat · confidence high

When a reference document type is set, on refresh or change, the `submit_on_creation` check is shown only if that type is submittable (`is_submittable`) and hidden otherwise. With no type set the visibility is left unchanged.

**Evidence** [auto_repeat.js L60–68](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L60-L68) `<module>`; [auto_repeat.js L53–58](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L53-L58) `<module>`

---

<a id="f-perm-flow-069"></a>

### F-PERM-FLOW-069 · Auto Repeat form: email template fills subject and message

`defaulting` · trigger `client` · applies to Auto Repeat · confidence high

Selecting an Email Template copies its subject into `subject` and its body into `message`. The HTML body (`response_html`) is used when the template has `use_html` set, otherwise the plain `response` is used. Clearing the template changes nothing.

**Evidence** [auto_repeat.js L70–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L70-L82) `<module>`

---

<a id="f-perm-flow-070"></a>

### F-PERM-FLOW-070 · Auto Repeat form: fetch contacts and preview message

`integration` · trigger `client` · applies to Auto Repeat · confidence high

The contacts button calls the record method `fetch_linked_contacts`. The preview button refuses when the form has unsaved changes and asks the user to save; with no `message` it warns that no message is set up; otherwise it calls `generate_message_preview` with the record name and shows the returned subject and message.

**Refused when**

- Preview is stopped when the form has unsaved changes; the user is asked to save first.
- Preview is stopped when there is no message; the user is told to set one up.

**Evidence** [auto_repeat.js L84–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L84-L86) `<module>`; [auto_repeat.js L88–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.js#L88-L110) `<module>`

---

<a id="f-perm-flow-071"></a>

### F-PERM-FLOW-071 · Auto Repeat list: status colours

`report` · trigger `client` · applies to Auto Repeat · confidence high

The `Auto Repeat` list loads `next_schedule_date` and shows each record's status as an indicator: green for Active, red for Disabled and blue for Completed, clickable as a status filter.

**Evidence** [auto_repeat_list.js L1–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat_list.js#L1-L11) `<module>`

---

<a id="f-perm-flow-072"></a>

### F-PERM-FLOW-072 · Deleted Document form: restore or open

`state` · trigger `client` · applies to Deleted Document · confidence high

A `Deleted Document` that is not yet `restored` offers a Restore button that calls the server `restore` method with the record name and reloads the form. Once restored, the button is replaced by Open, which navigates to the record of type `deleted_doctype` named `new_name`.

**Evidence** [deleted_document.js L5–21](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document.js#L5-L21) `<module>`

---

<a id="f-perm-flow-073"></a>

### F-PERM-FLOW-073 · Deleted Document list: bulk restore with summary

`automation` · trigger `client` · applies to Deleted Document · confidence high

The list adds a Restore action for the selected rows; with nothing selected it does nothing. It sends the selected names to `bulk_restore` and shows a summary listing those restored, those already restored (`invalid`) and those that failed. The list refreshes only when at least one record was restored.

**Evidence** [deleted_document_list.js L3–48](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/deleted_document/deleted_document_list.js#L3-L48) `<module>`

---

<a id="f-perm-flow-074"></a>

### F-PERM-FLOW-074 · Document Naming Rule form: confirm manual counter changes

`validation` · trigger `client` · applies to Document Naming Rule · confidence high

When an existing naming rule is saved and its `counter` differs from the value at last refresh, the save is stopped and the user is warned that changing the counter may cause name conflicts. Choosing Proceed saves again and skips the warning. New records and unchanged counters save directly.

**Refused when**

- The save is halted until the user confirms a changed counter.

**Evidence** [document_naming_rule.js L5–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.js#L5-L25) `<module>`

---

<a id="f-perm-flow-075"></a>

### F-PERM-FLOW-075 · Document Naming Rule form: condition field choices

`defaulting` · trigger `client` · applies to Document Naming Rule · confidence high

When `document_type` is set, the field selector of each condition row offers every field of that type that holds a value (layout field types are left out), labelled with the field label and name.

**Evidence** [document_naming_rule.js L26–45](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.js#L26-L45) `<module>`; [document_naming_rule.js L5–6](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule.js#L5-L6) `<module>`

---

<a id="f-perm-flow-076"></a>

### F-PERM-FLOW-076 · Document Naming Rule list hides the record name

`report` · trigger `client` · applies to Document Naming Rule · confidence high

The `Document Naming Rule` list hides the generated name column.

**Evidence** [document_naming_rule_list.js L1–3](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_rule/document_naming_rule_list.js#L1-L3) `<module>`

---

<a id="f-perm-flow-077"></a>

### F-PERM-FLOW-077 · Naming settings: amendment override limited to submittable types

`validation` · trigger `client` · applies to Document Naming Settings · confidence high

In the amendment override table, the document type picker offers only submittable document types (`is_submittable`). The screen also removes the Save button and loads the lists of transaction types and prefixes through `get_transactions_and_prefixes`.

**Evidence** [document_naming_settings.js L5–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.js#L5-L29) `<module>`

---

<a id="f-perm-flow-078"></a>

### F-PERM-FLOW-078 · Naming settings: selecting a transaction or prefix loads current data

`defaulting` · trigger `client` · applies to Document Naming Settings · confidence high

Choosing a `transaction_type` first resets `user_must_always_select` to 0, then fills `naming_series_options` from `get_options`; if the first line of the returned options is empty, the check is set to 1. Choosing a `prefix` calls `get_current` and refreshes `current_value`.

**Evidence** [document_naming_settings.js L31–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.js#L31-L52) `<module>`

---

<a id="f-perm-flow-079"></a>

### F-PERM-FLOW-079 · Naming settings: update series and preview

`automation` · trigger `client` · applies to Document Naming Settings · confidence high

The update button calls `update_series` with the screen frozen, then reloads the transaction and prefix lists and the selected transaction's options. Testing a series calls `preview_series` and writes the result into `series_preview`, or a failure notice when the call raised an error.

**Evidence** [document_naming_settings.js L54–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/document_naming_settings/document_naming_settings.js#L54-L79) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-080"></a>

### F-PERM-FLOW-080 · Submission Queue form: unlock the referenced document

`permission` · trigger `client` · applies to Submission Queue · confidence high

While a `Submission Queue` record is Queued, users holding the System Manager role see a button to unlock the referenced document. After a confirmation warning that other queued submissions of the same document could also be affected, it calls `unlock_doc`.

**Evidence** [submission_queue.js L5–18](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.js#L5-L18) `<module>`

---

<a id="f-perm-flow-081"></a>

### F-PERM-FLOW-081 · User Permission form: picker restrictions

`validation` · trigger `client` · applies to User Permission · confidence high

On the `User Permission` form, `allow` offers only document types that are neither single nor child tables, and `applicable_for` offers the types returned by `get_applicable_for_doctype_list` for the chosen `allow` value.

**Evidence** [user_permission.js L5–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.js#L5-L23) `<module>`

---

<a id="f-perm-flow-082"></a>

### F-PERM-FLOW-082 · User Permission form: dependent field handling

`defaulting` · trigger `client` · applies to User Permission · confidence high

On the `User Permission` form, changing `allow` to a non-empty value clears any chosen `for_value` and re-evaluates whether `hide_descendants` is displayed, which is only for a tree type listed in `nested_set_doctypes`. On refresh and whenever `apply_to_all_doctypes` changes, `applicable_for` is made required when apply to all is off, and an existing `applicable_for` value is cleared when it is on.

**Evidence** [user_permission.js L35–59](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.js#L35-L59) `<module>`

---

<a id="f-perm-flow-083"></a>

### F-PERM-FLOW-083 · User Permission form: view permitted documents

`report` · trigger `client` · applies to User Permission · confidence high

The form adds a button that opens the Permitted Documents For User report for the record's user.

**Evidence** [user_permission.js L25–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.js#L25-L30) `<module>`

---

<a id="f-perm-flow-084"></a>

### F-PERM-FLOW-084 · User Permission bulk add dialog: fields and reset

`automation` · trigger `client` · applies to User Permission · confidence high

The list offers an Add / Update dialog that asks for a mandatory user and document type and then a document. Changing the user clears the chosen document type and document and hides the document field and the default, apply-to-all, applicable types and hide-descendants controls.

**Evidence** [user_permission_list.js L4–39](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L4-L39) `<module>`; [user_permission_list.js L63–111](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L63-L111) `<module>`

---

<a id="f-perm-flow-085"></a>

### F-PERM-FLOW-085 · User Permission dialog: behaviour after choosing the document type

`defaulting` · trigger `client` · applies to User Permission · confidence high

Once a document type is chosen, the dialog shows the document field as required, shows the default and apply-to-all checks, ticks apply to all, and shows hide descendants only for tree types listed in `nested_set_doctypes`.

**Evidence** [user_permission_list.js L249–258](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L249-L258) `<module>`

---

<a id="f-perm-flow-086"></a>

### F-PERM-FLOW-086 · User Permission dialog: existing restrictions turn it into an update

`state` · trigger `client` · applies to User Permission · confidence high

When user, type and document are set, the dialog asks the server which types already have a restriction (`check_applicable_doc_perm`) and which types link to the record (`get_linked_doctypes`), ticking the restricted ones. If any exist it switches to Update mode and shows the type list unless every type is ticked, unticking apply to all. Otherwise it stays in Submit mode with the list hidden. More than 5 options add a select-all control.

**Evidence** [user_permission_list.js L40–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L40-L61) `<module>`; [user_permission_list.js L208–247](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L208-L247) `<module>`; [user_permission_list.js L260–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L260-L281) `<module>`

---

<a id="f-perm-flow-087"></a>

### F-PERM-FLOW-087 · User Permission dialog: apply-to-all toggles the type list

`defaulting` · trigger `client` · applies to User Permission · confidence high

Unticking apply to all in the dialog reveals the list of applicable document types and ticking it hides the list. This runs only when user, document type and document are all filled.

**Evidence** [user_permission_list.js L283–292](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L283-L292) `<module>`; [user_permission_list.js L78–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L78-L89) `<module>`

---

<a id="f-perm-flow-088"></a>

### F-PERM-FLOW-088 · User Permission dialog: submit normalisation and result

`validation` · trigger `client` · applies to User Permission · confidence high

On submit, if no applicable type is unticked, the request is sent with `apply_to_all_doctypes` set to 1 and an empty type list. If apply to all is 0 and no type list is present, the submit is refused. The data goes to `add_user_permissions`; a result of 1 reports success and anything else reports nothing to update, then the dialog closes and the list refreshes.

**Refused when**

- Submit is refused when apply to all is off and no applicable document types are selected.

**Evidence** [user_permission_list.js L196–206](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L196-L206) `<module>`; [user_permission_list.js L113–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L113-L137) `<module>`

---

<a id="f-perm-flow-089"></a>

### F-PERM-FLOW-089 · User Permission bulk delete dialog

`automation` · trigger `client` · applies to User Permission · confidence high

A Bulk Delete button asks for a mandatory user and document type and, after confirmation, calls `clear_user_permissions`. The user is told that no records, one record or a number of records were deleted, and the list refreshes.

**Evidence** [user_permission_list.js L142–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission_list.js#L142-L193) `<module>`

---

<a id="f-perm-flow-090"></a>

### F-PERM-FLOW-090 · Version form: history links and rendering

`report` · trigger `client` · applies to Version · confidence high

A `Version` record offers a button listing all versions of the same `ref_doctype` and `docname`. The stored `data` is parsed as JSON and rendered with the `version_view` template into the `table_html` area.

**Evidence** [version.js L2–22](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.js#L2-L22) `<module>`

---

<a id="f-perm-flow-091"></a>

### F-PERM-FLOW-091 · Workflow form: target and state pickers

`validation` · trigger `client` · applies to Workflow · confidence high

A workflow's `document_type` picker excludes single and child table types. In the transitions table, both `state` and `next_state` offer only states already listed in the workflow's `states` table.

**Evidence** [workflow.js L4–11](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L4-L11) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-092"></a>

### F-PERM-FLOW-092 · Workflow form: builder notice and list shortcut

`automation` · trigger `client` · applies to Workflow · confidence high

The `Workflow` form shows a banner linking to the visual Workflow Builder, with a note on existing records that rows added in tables must be positioned manually and that the builder is in beta. If `document_type` is set, a button opens that type's list.

**Evidence** [workflow.js L12–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L12-L52) `<module>`

---

<a id="f-perm-flow-093"></a>

### F-PERM-FLOW-093 · Workflow form: state table initialisation and warning skip flag

`state` · trigger `client` · applies to Workflow · confidence high

On refresh the form reloads the field choices for the target type and sets `ignore_warning` to true for a new record and to false for a saved one. While `ignore_warning` is true, saving skips both the question about changed document statuses and the check for orphaned states. For a saved workflow the form also records each state's current `doc_status` in `state_status_mapping` and loads the table of orphaned states.

**Evidence** [workflow.js L54–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L54-L69) `<module>`

---

<a id="f-perm-flow-094"></a>

### F-PERM-FLOW-094 · Workflow form: active workflow needs states and transitions

`validation` · trigger `validate` · applies to Workflow · confidence high

On save in the browser, a workflow marked `is_active` must have at least one row in `states` and at least one in `transitions`; otherwise the save is refused with a missing values message.

**Refused when**

- Saving an active workflow without any state or any transition is refused.

**Evidence** [workflow.js L71–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L71-L79) `<module>`

---

<a id="f-perm-flow-095"></a>

### F-PERM-FLOW-095 · Workflow form: changed document status of a state

`state` · trigger `validate` · applies to Workflow · confidence high

When an existing workflow is saved in the browser, each state row whose `doc_status` differs from the value recorded at the last refresh is collected; states that had no recorded value, such as newly added ones, are not. If any were collected, the user is asked whether the document status of existing documents in those states should be updated, and the yes or no answer is stored on the record as `_update_state_docstatus`. The question says that this does not undo effects of the earlier status. The whole check is skipped when `ignore_warning` is set.

**Conditions**

- The form flag `ignore_warning` is not set (it is set for new records and after Save Anyway).

**Evidence** [workflow.js L81–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L81-L99) `<module>`; [workflow.js L289–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L289-L303) `<module>`

---

<a id="f-perm-flow-096"></a>

### F-PERM-FLOW-096 · Workflow form: warn when removed states are still in use

`validation` · trigger `validate` · applies to Workflow · confidence high

Before saving, the form counts documents whose workflow state is not among the workflow's states. If any exist, the save is stopped and a warning shows each state and its document count; Save Anyway sets `ignore_warning` and saves again.

**Conditions**

- The count is requested only for saved workflows and users with write permission.
- The check does not run while the form flag `ignore_warning` is set, which is the case for new records and on the save that follows Save Anyway.

**Refused when**

- The save is halted while documents sit in states missing from the workflow, until the user chooses to save anyway.

**Evidence** [workflow.js L101–106](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L101-L106) `<module>`; [workflow.js L157–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L157-L177) `<module>`; [workflow.js L208–223](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L208-L223) `<module>`

---

<a id="f-perm-flow-097"></a>

### F-PERM-FLOW-097 · Workflow form: field choices and non-submittable reset

`defaulting` · trigger `client` · applies to Workflow · confidence high

When the target type is known, the `update_field` choices of state rows are a blank plus every value-holding field of that type, and `doc_status` is read-only when the type is not submittable. For such types any state with a non-zero `doc_status` is reset to 0 and the user is informed.

**Evidence** [workflow.js L111–155](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L111-L155) `<module>`

---

<a id="f-perm-flow-098"></a>

### F-PERM-FLOW-098 · Workflow form: orphaned state table and navigation

`report` · trigger `client` · applies to Workflow · confidence medium

The form lists states that documents hold but the workflow lacks, with an indicator colour and a count, under the states table. Clicking a state opens the target type's list filtered on the workflow state field. The list is recalculated when a state or transition row is removed through the handlers registered on the child tables.

**Open questions**

- The second removal handler is registered on the transition child type under the name `states_remove`; whether it ever fires for transition rows is not established from this file.

**Evidence** [workflow.js L179–206](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L179-L206) `<module>`; [workflow.js L225–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L225-L249) `<module>`; [workflow.js L259–263](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L259-L263) `<module>`; [workflow.js L282–286](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L282-L286) `<module>`

---

<a id="f-perm-flow-099"></a>

### F-PERM-FLOW-099 · Workflow form: editing a row clears its builder key

`state` · trigger `client` · applies to Workflow · confidence high

Changing the `state` of a state row, or the `state`, `next_state` or `action` of a transition row, deletes that row's `workflow_builder_id`, so the builder treats it as a new node or edge.

**Evidence** [workflow.js L253–257](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L253-L257) `<module>`; [workflow.js L266–280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow.js#L266-L280) `<module>`

---

<a id="f-perm-flow-100"></a>

### F-PERM-FLOW-100 · Workflow list: activity indicator and builder shortcut

`report` · trigger `client` · applies to Workflow · confidence high

The `Workflow` list shows Active in green when `is_active` is set and Not active in gray otherwise, and each row has a button that opens the Workflow Builder for that workflow.

**Evidence** [workflow_list.js L1–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow/workflow_list.js#L1-L24) `<module>`

---

<a id="f-perm-flow-101"></a>

### F-PERM-FLOW-101 · Workflow Action list: link target depends on status

`report` · trigger `client` · applies to Workflow Action · confidence high

Opening a row in the `Workflow Action` list goes to the referenced document while the action is Open, and to the action record itself otherwise. Names containing a percent sign or quote characters are URL encoded.

**Evidence** [workflow_action_list.js L1–15](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/doctype/workflow_action/workflow_action_list.js#L1-L15) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="f-perm-flow-103"></a>

### F-PERM-FLOW-103 · Workflow Builder page: open an existing workflow by route

`integration` · trigger `client` · applies to Workflow · confidence high

The workflow builder page loads the visual editor for the workflow named in the route each time the page is shown, after loading its script bundle.

**Evidence** [workflow_builder.js L15–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/page/workflow_builder/workflow_builder.js#L15-L31) `<module>`

---

<a id="f-perm-flow-104"></a>

### F-PERM-FLOW-104 · Workflow Builder page: create or choose a workflow

`automation` · trigger `client` · applies to Workflow · confidence high

When the builder page is opened without a workflow in the route, a dialog offers Create New (preselected) or Edit Existing and requires a document type that is not a child table. Create also requires a new `workflow_name`, inserts a `Workflow` with that name and `document_type`, and opens it in the builder; the primary button is disabled while the insert runs. Edit requires choosing an existing `Workflow`, with the choices filtered to the selected document type, and opens that workflow in the builder.

**Evidence** [workflow_builder.js L32–107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/workflow/page/workflow_builder/workflow_builder.js#L32-L107) `<module>`

---

<a id="f-perm-flow-105"></a>

### F-PERM-FLOW-105 · Role form: banner and custom flag lock

`permission` · trigger `client` · applies to Role · confidence high

The `Role` form shows a note for the All role (given to all system and website users) and for Desk User (given to all system users). The `is_custom` field is read-only for every session user other than Administrator.

**Evidence** [role.js L33–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L33-L42) `<module>`; [role.js L86–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L86-L92) `<module>`

---

<a id="f-perm-flow-106"></a>

### F-PERM-FLOW-106 · Role form: tabs and lazy loading

`automation` · trigger `client` · applies to Role · confidence high

The form builds tabs for users, document permissions, reports, pages and workspaces, plus a role profile list that loads at once. Each tab reloads when activated; an unsaved role shows a placeholder asking to save first. If the list component fails to load, an error toast asks the user to refresh.

**Evidence** [role.js L44–84](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L44-L84) `<module>`; [role.js L132–147](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L132-L147) `<module>`

---

<a id="f-perm-flow-107"></a>

### F-PERM-FLOW-107 · Role form: navigation and replicate buttons

`permission` · trigger `client` · applies to Role · confidence high

A button opens the Role Permissions Manager filtered to the role. A Replicate Role button is shown only to users who have the System Manager role.

**Evidence** [role.js L94–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L94-L110) `<module>`

---

<a id="f-perm-flow-108"></a>

### F-PERM-FLOW-108 · Role form: replicate role dialog

`automation` · trigger `client` · applies to Role · confidence high

Replicate Role asks for a mandatory new name, defaulting to the current name, and calls the document method `replicate_role` with the current and new role names. On success it opens the returned role and confirms; on a server exception each error is shown as an alert.

**Refused when**

- Server errors raised while copying the role are shown to the user and no new role is opened.

**Evidence** [role.js L774–816](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L774-L816) `<module>`

---

<a id="f-perm-flow-109"></a>

### F-PERM-FLOW-109 · Role form: role profiles listing

`report` · trigger `client` · applies to Role · confidence high

The role profile list shows the distinct Role Profiles that have this role, read from `Has Role` rows whose `parenttype` is Role Profile with no row limit.

**Evidence** [role.js L170–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L170-L193) `<module>`; [role.js L827–835](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L827-L835) `<module>`

---

<a id="f-perm-flow-110"></a>

### F-PERM-FLOW-110 · Role form: users listing shows enabled users only

`report` · trigger `client` · applies to Role · confidence high

The users tab collects the distinct parents of `Has Role` rows for this role with parent type User, then lists only those users that are `enabled`, ordered by full name. With no rows the list is empty.

**Evidence** [role.js L231–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L231-L248) `<module>`

---

<a id="f-perm-flow-111"></a>

### F-PERM-FLOW-111 · Role form: adding an existing user

`validation` · trigger `client` · applies to Role · confidence high

Add User offers only enabled users not already listed. If the chosen user has any role profile, the role is not added and the user is told the roles are managed by that profile. Otherwise the user record is loaded, the role is appended to its `roles` if absent, and the record is saved.

**Conditions**

- The user must be enabled and not already listed.

**Refused when**

- A user whose roles come from a role profile cannot be given the role from this screen.

**Evidence** [role.js L250–292](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L250-L292) `<module>`; [role.js L359–368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L359-L368) `<module>`; [role.js L381–397](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L381-L397) `<module>`

---

<a id="f-perm-flow-112"></a>

### F-PERM-FLOW-112 · Role form: saving role rows on another record

`state` · trigger `client` · applies to Role · confidence high

Role membership changes made from this form load the target record, replace its `roles` table with the transformed list and save the whole record through `frappe.client.save`, so the target record's own validations and permissions apply.

**Porting notes**

- The read, modify and save sequence relies on the framework's modified timestamp check to catch concurrent edits.

**Evidence** [role.js L153–158](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L153-L158) `<module>`; [role.js L823–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L823-L825) `<module>`

---

<a id="f-perm-flow-113"></a>

### F-PERM-FLOW-113 · Role form: creating a new user for the role

`automation` · trigger `client` · applies to Role · confidence high

From the Add User dialog a new user can be created with mandatory email and first name. The optional role profile choice is limited to profiles that contain this role. With a profile the new user gets `role_profiles`; without one they get the role directly in `roles`. A full form option opens a prefilled new user instead.

**Edge cases**

- When no role profile contains this role, the role profile picker offers nothing, because it is filtered to a single empty name.

**Evidence** [role.js L294–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L294-L357) `<module>`; [role.js L370–379](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L370-L379) `<module>`

---

<a id="f-perm-flow-114"></a>

### F-PERM-FLOW-114 · Role form: removing a user

`validation` · trigger `client` · applies to Role · confidence high

Removing a user is refused with an explanation when the user's roles come from a role profile. Otherwise, after confirmation, the role is filtered out of the user's `roles` and the user is saved.

**Refused when**

- A user managed by a role profile cannot be removed from the role here.

**Evidence** [role.js L399–412](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L399-L412) `<module>`

---

<a id="f-perm-flow-115"></a>

### F-PERM-FLOW-115 · Role form: document permission listing

`report` · trigger `client` · applies to Role · confidence high

The documents tab fetches the role's permission rows with `get_permissions`, labels a row Standard when it has a `parenttype` and Custom otherwise, and sorts by document type then permission level (missing level counted as 0). It shows the `if_owner` flag and one column per permission flag, 50 rows per page.

**Evidence** [role.js L424–482](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L424-L482) `<module>`

---

<a id="f-perm-flow-116"></a>

### F-PERM-FLOW-116 · Role form: adding a document permission

`state` · trigger `client` · applies to Role · confidence high

Adding a permission from the Role form calls the permission manager `add` method with the chosen document type (`ref_doctype`), the role and the permission level converted to an integer. It then finds the newest `Custom DocPerm` row with that document type, role, level and `if_owner` 0, and writes `if_owner` and every flag offered by the dialog (`ALL_PERM_FLAGS`) to it as 1 or 0, so a flag that was not ticked is written as 0. If no row is found nothing more is written.

**Evidence** [role.js L492–514](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L492-L514) `<module>`; [role.js L571–575](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L571-L575) `<module>`

---

<a id="f-perm-flow-117"></a>

### F-PERM-FLOW-117 · Role form: editing a document permission

`state` · trigger `client` · applies to Role · confidence high

Editing a Custom row updates that `Custom DocPerm` directly. Editing a Standard row first calls the permission manager `update` on the `read` flag, which converts standard rules to custom ones, then looks up the new row by parent, role, permission level and `if_owner` and writes the flags. If the row is not found the user is told to refresh.

**Refused when**

- The edit fails when the converted permission row cannot be found.

**Evidence** [role.js L516–557](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L516-L557) `<module>`; [role.js L571–575](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L571-L575) `<module>`

---

<a id="f-perm-flow-118"></a>

### F-PERM-FLOW-118 · Role form: removing a document permission

`state` · trigger `client` · applies to Role · confidence high

Removing a permission row calls the permission manager `remove` method with the document type, role, permission level and `if_owner` value of the row (0 when unset).

**Evidence** [role.js L559–569](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L559-L569) `<module>`

---

<a id="f-perm-flow-119"></a>

### F-PERM-FLOW-119 · Role form: report, page and workspace access listing

`report` · trigger `client` · applies to Role · confidence high

The report, page and workspace tabs each list the distinct records whose role table contains this role, ordered by name with no limit. Reports show module and open either a report builder view (when `report_type` is Report Builder) or a query report; pages and workspaces show title, falling back to name.

**Evidence** [role.js L583–601](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L583-L601) `<module>`; [role.js L666–732](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L666-L732) `<module>`; [role.js L734–762](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L734-L762) `<module>`

---

<a id="f-perm-flow-120"></a>

### F-PERM-FLOW-120 · Role form: granting and revoking access to reports, pages, workspaces

`state` · trigger `client` · applies to Role · confidence high

Adding access picks a record not already listed and appends this role to its `roles` table if absent; removing access, after a confirmation, filters the role out. Both save the Report, Page or Workspace record itself.

**Refused when**

- A failed save shows the server message or a generic failed to add access notice.

**Evidence** [role.js L603–664](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/role/role.js#L603-L664) `<module>`

---

<a id="f-perm-flow-121"></a>

### F-PERM-FLOW-121 · Standard rights list

`permission` · trigger `called-by:module constants used across the permission and workflow code` · applies to all documents · confidence high

The standard permission rights, in order, are `select`, `read`, `write`, `create`, `delete`, `submit`, `cancel`, `amend`, `print`, `email`, `report`, `import`, `export` and `share`. The name `rights` is an alias of `std_rights`.

**Edge cases**

- The `mask` right that permission tables carry is not part of this list.

**Evidence** [permissions.py L13–30](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L13-L30) `<module>`; [docperm.json L212–212](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L212-L212) `<module>`

---
