---
title: "E-SUPPORT-ETC: rules 001 to 120"
description: "Rule catalogue for Support, maintenance, quality and telephony, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Support, maintenance, quality and telephony](/kb/setup-crm/e-support-etc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-support-etc-001"></a>

### E-SUPPORT-ETC-001 · Call Log: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Call Log · confidence high

Call Log: Records are named by the value of `id`. In addition, it cannot be submitted; changes are tracked; users are not offered manual creation; the title shown is `from`; lists sort by `creation` DESC. Views of a record are also tracked.

**Evidence** [call_log.json L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.json#L1-L31) `<module>`; [call_log.json L164–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.json#L164-L201) `<module>`; [call_log.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L26-L26) `CallLog`

---

<a id="e-support-etc-002"></a>

### E-SUPPORT-ETC-002 · Call Log: fields 1 of 3 (id, from, to, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Call Log · confidence high

Call Log has these fields: `id` (Data; unique; read only), `from` (Data; read only), `to` (Data; read only), `status` (choice of Ringing, In Progress, Completed, Failed, Busy, No Answer, Queued, Cancelled; read only), `duration` (Duration, in seconds; read only), `recording_url` (Data; hidden), `medium` (Data; read only).

**Evidence** [call_log.json L32–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.json#L32-L80) `<module>`; [call_log.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L26-L26) `CallLog`

---

<a id="e-support-etc-003"></a>

### E-SUPPORT-ETC-003 · Call Log: fields 2 of 3 (type, links, summary, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Call Log · confidence high

Call Log has these fields: `type` (choice of Incoming, Outgoing; read only), `links` (child rows of Dynamic Link), `summary` (Small Text), `start_time` (Datetime; read only), `end_time` (Datetime; read only), `customer` (link to Customer; read only), `employee_user_id` (link to User; hidden). It also has `recording_html`, an HTML display area that stores no data.

**Evidence** [call_log.json L81–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.json#L81-L149) `<module>`; [call_log.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L26-L26) `CallLog`

---

<a id="e-support-etc-004"></a>

### E-SUPPORT-ETC-004 · Call Log: fields 3 of 3 (type_of_call, call_received_by)

`data-model` · trigger `validate and form (document type definition)` · applies to Call Log · confidence high

Call Log has these fields: `type_of_call` (link to Telephony Call Type), `call_received_by` (link to Employee; read only; shown only when to).

**Evidence** [call_log.json L150–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.json#L150-L163) `<module>`; [call_log.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L26-L26) `CallLog`

---

<a id="e-support-etc-005"></a>

### E-SUPPORT-ETC-005 · Call Log: role permissions

`permission` · trigger `every access (document type definition)` · applies to Call Log · confidence high

Access to Call Log is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Employee may read. A role that is not listed gets no access from this table.

**Evidence** [call_log.json L175–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.json#L175-L192) `<module>`; [call_log.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L26-L26) `CallLog`

---

<a id="e-support-etc-006"></a>

### E-SUPPORT-ETC-006 · Communication Medium: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Communication Medium · confidence high

Communication Medium: The user types the record name when creating it. In addition, it cannot be submitted; changes are tracked; lists sort by `creation` ASC.

**Evidence** [communication_medium.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.json#L1-L18) `<module>`; [communication_medium.json L66–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.json#L66-L92) `<module>`; [communication_medium.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.py#L11-L11) `CommunicationMedium`

---

<a id="e-support-etc-007"></a>

### E-SUPPORT-ETC-007 · Communication Medium: fields (communication_medium_type, catch_all, provider, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Communication Medium · confidence high

Communication Medium has these fields: `communication_medium_type` (choice of Voice, Email, Chat; mandatory), `catch_all` (link to Employee Group), `provider` (link to Supplier), `disabled` (Check; default 0), `timeslots` (child rows of Communication Medium Timeslot), `communication_channel` (choice of blank).

**Evidence** [communication_medium.json L19–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.json#L19-L65) `<module>`; [communication_medium.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.py#L11-L11) `CommunicationMedium`

---

<a id="e-support-etc-008"></a>

### E-SUPPORT-ETC-008 · Communication Medium: role permissions

`permission` · trigger `every access (document type definition)` · applies to Communication Medium · confidence high

Access to Communication Medium is granted by role: System Manager may read, write, create, delete, report, export, share, print, email. A role that is not listed gets no access from this table.

**Evidence** [communication_medium.json L74–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.json#L74-L87) `<module>`; [communication_medium.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.py#L11-L11) `CommunicationMedium`

---

<a id="e-support-etc-009"></a>

### E-SUPPORT-ETC-009 · Communication Medium Timeslot: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Communication Medium Timeslot · confidence high

Communication Medium Timeslot: It is a child table kept inside a parent document. In addition, changes are tracked; lists sort by `creation` ASC.

**Evidence** [communication_medium_timeslot.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium_timeslot/communication_medium_timeslot.json#L1-L13) `<module>`; [communication_medium_timeslot.json L46–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium_timeslot/communication_medium_timeslot.json#L46-L59) `<module>`; [communication_medium_timeslot.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium_timeslot/communication_medium_timeslot.py#L9-L9) `CommunicationMediumTimeslot`

---

<a id="e-support-etc-010"></a>

### E-SUPPORT-ETC-010 · Communication Medium Timeslot: fields (day_of_week, from_time, to_time, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Communication Medium Timeslot · confidence high

Communication Medium Timeslot has these fields: `day_of_week` (choice of Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday; mandatory), `from_time` (Time; mandatory), `to_time` (Time; mandatory), `employee_group` (link to Employee Group; mandatory).

**Evidence** [communication_medium_timeslot.json L14–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium_timeslot/communication_medium_timeslot.json#L14-L45) `<module>`; [communication_medium_timeslot.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium_timeslot/communication_medium_timeslot.py#L9-L9) `CommunicationMediumTimeslot`

---

<a id="e-support-etc-011"></a>

### E-SUPPORT-ETC-011 · Incoming Call Handling Schedule: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Incoming Call Handling Schedule · confidence high

Incoming Call Handling Schedule: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [incoming_call_handling_schedule.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_handling_schedule/incoming_call_handling_schedule.json#L1-L13) `<module>`; [incoming_call_handling_schedule.json L46–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_handling_schedule/incoming_call_handling_schedule.json#L46-L61) `<module>`; [incoming_call_handling_schedule.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_handling_schedule/incoming_call_handling_schedule.py#L9-L9) `IncomingCallHandlingSchedule`

---

<a id="e-support-etc-012"></a>

### E-SUPPORT-ETC-012 · Incoming Call Handling Schedule: fields (day_of_week, from_time, to_time, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Incoming Call Handling Schedule · confidence high

Incoming Call Handling Schedule has these fields: `day_of_week` (choice of Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday; mandatory), `from_time` (Time; mandatory; default 9:00:00), `to_time` (Time; mandatory; default 17:00:00), `agent_group` (link to Employee Group; mandatory).

**Evidence** [incoming_call_handling_schedule.json L14–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_handling_schedule/incoming_call_handling_schedule.json#L14-L45) `<module>`; [incoming_call_handling_schedule.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_handling_schedule/incoming_call_handling_schedule.py#L9-L9) `IncomingCallHandlingSchedule`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-013"></a>

### E-SUPPORT-ETC-013 · Incoming Call Settings: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Incoming Call Settings · confidence high

Incoming Call Settings: The user types the record name when creating it. In addition, it cannot be submitted; changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [incoming_call_settings.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.json#L1-L18) `<module>`; [incoming_call_settings.json L57–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.json#L57-L85) `<module>`; [incoming_call_settings.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L13-L13) `IncomingCallSettings`

---

<a id="e-support-etc-014"></a>

### E-SUPPORT-ETC-014 · Incoming Call Settings: fields (call_routing, greeting_message, agent_busy_message, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Incoming Call Settings · confidence high

Incoming Call Settings has these fields: `call_routing` (choice of Sequential, Simultaneous; default Sequential), `greeting_message` (Data), `agent_busy_message` (Data), `agent_unavailable_message` (Data), `call_handling_schedule` (child rows of Incoming Call Handling Schedule; mandatory).

**Evidence** [incoming_call_settings.json L19–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.json#L19-L56) `<module>`; [incoming_call_settings.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L13-L13) `IncomingCallSettings`

---

<a id="e-support-etc-015"></a>

### E-SUPPORT-ETC-015 · Incoming Call Settings: role permissions

`permission` · trigger `every access (document type definition)` · applies to Incoming Call Settings · confidence high

Access to Incoming Call Settings is granted by role: System Manager may read, write, create, delete, report, export, share, print, email. A role that is not listed gets no access from this table.

**Evidence** [incoming_call_settings.json L66–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.json#L66-L79) `<module>`; [incoming_call_settings.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L13-L13) `IncomingCallSettings`

---

<a id="e-support-etc-016"></a>

### E-SUPPORT-ETC-016 · Issue: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Issue · confidence high

Issue: Records are named from the series chosen in `naming_series`. In addition, it cannot be submitted; changes are tracked; seen status is tracked; quick entry is allowed; records may be renamed; data import is allowed; the title shown is `subject`; searches also look at `status`, `customer`, `subject`, `raised_by`; incoming e-mail can create records, taking the subject from `subject` and the sender from `raised_by`; the timeline is also shown on the record in `customer`; lists sort by `creation` DESC. The incoming e-mail account is recorded in `email_account`.

**Evidence** [issue.json L1–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L1-L61) `<module>`; [issue.json L399–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L399-L449) `<module>`; [issue.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L32-L32) `Issue`

---

<a id="e-support-etc-017"></a>

### E-SUPPORT-ETC-017 · Issue: fields 1 of 5 (naming_series, subject, customer, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Issue · confidence high

Issue has these fields: `naming_series` (choice of ISS-.YYYY.-; can be set only once; not copied to duplicates), `subject` (Data; mandatory), `customer` (link to Customer), `raised_by` (Data in e-mail format; shown only when __islocal), `status` (choice of Open, Replied, On Hold, Resolved, Closed; default Open; not copied to duplicates), `priority` (link to Issue Priority), `issue_type` (link to Issue Type).

**Evidence** [issue.json L67–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L67-L143) `<module>`; [issue.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L32-L32) `Issue`

---

<a id="e-support-etc-018"></a>

### E-SUPPORT-ETC-018 · Issue: fields 2 of 5 (description, service_level_agreement, response_by, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Issue · confidence high

Issue has these fields: `description` (Text Editor), `service_level_agreement` (link to Service Level Agreement), `response_by` (Datetime; read only; shown only when status != 'Replied' &amp;&amp; service_level_agreement), `first_responded_on` (Datetime), `lead` (link to Lead), `contact` (link to Contact), `email_account` (link to Email Account).

**Evidence** [issue.json L151–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L151-L222) `<module>`; [issue.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L32-L32) `Issue`

---

<a id="e-support-etc-019"></a>

### E-SUPPORT-ETC-019 · Issue: fields 3 of 5 (customer_name, project, company, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Issue · confidence high

Issue has these fields: `customer_name` (Data; read only), `project` (link to Project), `company` (link to Company; copied from `email_account.company` only when empty), `resolution_details` (Text Editor; not copied to duplicates; shown only when !__islocal), `opening_date` (Date; read only; default Today; not copied to duplicates), `opening_time` (Time; read only; not copied to duplicates), `content_type` (Data; hidden). The layout column that follows, `column_break1`, which holds the read-only opening date and time, is also shown only when !__islocal.

**Evidence** [issue.json L227–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L227-L297) `<module>`; [issue.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L32-L32) `Issue`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-020"></a>

### E-SUPPORT-ETC-020 · Issue: fields 4 of 5 (attachment, via_customer_portal, service_level_agreement_creation, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Issue · confidence high

Issue has these fields: `attachment` (Attach; hidden), `via_customer_portal` (Check; default 0), `service_level_agreement_creation` (Datetime; read only; hidden), `issue_split_from` (link to Issue; read only), `avg_response_time` (Duration; read only), `resolution_time` (Duration; read only), `user_resolution_time` (Duration; read only).

**Evidence** [issue.json L298–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L298-L352) `<module>`; [issue.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L32-L32) `Issue`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-021"></a>

### E-SUPPORT-ETC-021 · Issue: fields 5 of 5 (on_hold_since, total_hold_time, agreement_status, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Issue · confidence high

Issue has these fields: `on_hold_since` (Datetime; read only; hidden), `total_hold_time` (Duration; read only), `agreement_status` (choice of First Response Due, Resolution Due, Fulfilled, Failed; read only; default First Response Due; shown only when service_level_agreement), `first_response_time` (Duration; read only), `sla_resolution_by` (Datetime; read only; shown only when status != 'Replied' &amp;&amp; service_level_agreement), `sla_resolution_date` (Datetime; read only; not copied to duplicates; shown only when !__islocal). It also has the button `reset_service_level_agreement`, shown only when service_level_agreement.

**Evidence** [issue.json L353–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L353-L398) `<module>`; [issue.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L32-L32) `Issue`; [issue.json L317–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L317-L327) `<module>`

---

<a id="e-support-etc-022"></a>

### E-SUPPORT-ETC-022 · Issue: role permissions

`permission` · trigger `every access (document type definition)` · applies to Issue · confidence high

Access to Issue is granted by role: Support Team may read, write, create, delete, report, share, print, email; HR Manager may select; HR User may select; Projects User may select. A role that is not listed gets no access from this table.

**Evidence** [issue.json L409–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.json#L409-L433) `<module>`; [issue.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L32-L32) `Issue`

---

<a id="e-support-etc-023"></a>

### E-SUPPORT-ETC-023 · Issue Priority: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Issue Priority · confidence high

Issue Priority: The user types the record name when creating it. In addition, it cannot be submitted; changes are tracked; quick entry is allowed; names are translatable; lists sort by `creation` ASC.

**Evidence** [issue_priority.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_priority/issue_priority.json#L1-L11) `<module>`; [issue_priority.json L17–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_priority/issue_priority.json#L17-L49) `<module>`; [issue_priority.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_priority/issue_priority.py#L8-L8) `IssuePriority`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-024"></a>

### E-SUPPORT-ETC-024 · Issue Priority: fields (description)

`data-model` · trigger `validate and form (document type definition)` · applies to Issue Priority · confidence high

Issue Priority has these fields: `description` (Small Text).

**Evidence** [issue_priority.json L12–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_priority/issue_priority.json#L12-L16) `<module>`; [issue_priority.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_priority/issue_priority.py#L8-L8) `IssuePriority`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-025"></a>

### E-SUPPORT-ETC-025 · Issue Priority: role permissions

`permission` · trigger `every access (document type definition)` · applies to Issue Priority · confidence high

Access to Issue Priority is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Support Team may select. A role that is not listed gets no access from this table.

**Evidence** [issue_priority.json L25–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_priority/issue_priority.json#L25-L42) `<module>`; [issue_priority.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_priority/issue_priority.py#L8-L8) `IssuePriority`

---

<a id="e-support-etc-026"></a>

### E-SUPPORT-ETC-026 · Issue Type: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Issue Type · confidence high

Issue Type: The user types the record name when creating it. In addition, it cannot be submitted; changes are tracked; quick entry is allowed; records may be renamed; data import is allowed; lists sort by `creation` DESC.

**Evidence** [issue_type.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_type/issue_type.json#L1-L16) `<module>`; [issue_type.json L22–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_type/issue_type.json#L22-L61) `<module>`; [issue_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_type/issue_type.py#L8-L8) `IssueType`

---

<a id="e-support-etc-027"></a>

### E-SUPPORT-ETC-027 · Issue Type: fields (description)

`data-model` · trigger `validate and form (document type definition)` · applies to Issue Type · confidence high

The Issue Type record, used to group issues, has these fields: `description` (Small Text).

**Evidence** [issue_type.json L17–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_type/issue_type.json#L17-L21) `<module>`; [issue_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_type/issue_type.py#L8-L8) `IssueType`

---

<a id="e-support-etc-028"></a>

### E-SUPPORT-ETC-028 · Issue Type: role permissions

`permission` · trigger `every access (document type definition)` · applies to Issue Type · confidence high

Access to Issue Type is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Support Team may read, write, create, delete, report, export, share, print, email. A role that is not listed gets no access from this table.

**Evidence** [issue_type.json L30–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_type/issue_type.json#L30-L55) `<module>`; [issue_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue_type/issue_type.py#L8-L8) `IssueType`

---

<a id="e-support-etc-029"></a>

### E-SUPPORT-ETC-029 · Maintenance Schedule: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Maintenance Schedule · confidence high

Maintenance Schedule: Records are named from the series chosen in `naming_series`. In addition, it has draft, submitted and cancelled states; searches also look at `status`, `customer`, `customer_name`; the timeline is also shown on the record in `customer`; lists sort by `creation` DESC. The form lists related records of Maintenance Visit (through `maintenance_schedule`).

**Evidence** [maintenance_schedule.json L1–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.json#L1-L36) `<module>`; [maintenance_schedule.json L232–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.json#L232-L274) `<module>`; [maintenance_schedule.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L15-L15) `MaintenanceSchedule`

---

<a id="e-support-etc-030"></a>

### E-SUPPORT-ETC-030 · Maintenance Schedule: fields 1 of 3 (naming_series, customer, status, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Schedule · confidence high

Maintenance Schedule has these fields: `naming_series` (choice of MAT-MSH-.YYYY.-; mandatory; can be set only once; not copied to duplicates), `customer` (link to Customer), `status` (choice of blank, Draft, Submitted, Cancelled; mandatory; read only; default Draft; not copied to duplicates), `transaction_date` (Date; mandatory), `items` (child rows of Maintenance Schedule Item; mandatory), `schedules` (child rows of Maintenance Schedule Detail), `customer_name` (Data; read only; shown only when customer). It also has the button `generate_schedule`.

**Evidence** [maintenance_schedule.json L43–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.json#L43-L142) `<module>`; [maintenance_schedule.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L15-L15) `MaintenanceSchedule`

---

<a id="e-support-etc-031"></a>

### E-SUPPORT-ETC-031 · Maintenance Schedule: fields 2 of 3 (contact_person, contact_mobile, contact_email, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Schedule · confidence high

Maintenance Schedule has these fields: `contact_person` (link to Contact; shown only when customer), `contact_mobile` (Data; read only; hidden; shown only when customer), `contact_email` (Data; read only; hidden; shown only when customer), `contact_display` (Small Text; read only; hidden), `customer_address` (link to Address; shown only when customer), `address_display` (Text Editor; read only; hidden), `territory` (link to Territory; shown only when customer).

**Evidence** [maintenance_schedule.json L143–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.json#L143-L205) `<module>`; [maintenance_schedule.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L15-L15) `MaintenanceSchedule`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-032"></a>

### E-SUPPORT-ETC-032 · Maintenance Schedule: fields 3 of 3 (customer_group, company, amended_from)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Schedule · confidence high

Maintenance Schedule has these fields: `customer_group` (link to Customer Group; shown only when customer), `company` (link to Company; mandatory), `amended_from` (link to Maintenance Schedule; read only; not copied to duplicates).

**Evidence** [maintenance_schedule.json L206–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.json#L206-L231) `<module>`; [maintenance_schedule.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L15-L15) `MaintenanceSchedule`

---

<a id="e-support-etc-033"></a>

### E-SUPPORT-ETC-033 · Maintenance Schedule: role permissions

`permission` · trigger `every access (document type definition)` · applies to Maintenance Schedule · confidence high

Access to Maintenance Schedule is granted by role: Maintenance Manager may read, write, create, delete, submit, cancel, amend, report, share, print, email; Maintenance User may read. A role that is not listed gets no access from this table.

**Evidence** [maintenance_schedule.json L249–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.json#L249-L268) `<module>`; [maintenance_schedule.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L15-L15) `MaintenanceSchedule`

---

<a id="e-support-etc-034"></a>

### E-SUPPORT-ETC-034 · Maintenance Schedule Detail: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Maintenance Schedule Detail · confidence high

Maintenance Schedule Detail: It is a child table kept inside a parent document and its rows are named by the rule hash. In addition, changes are tracked; lists sort by `creation` DESC.

**Evidence** [maintenance_schedule_detail.json L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.json#L1-L23) `<module>`; [maintenance_schedule_detail.json L125–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.json#L125-L140) `<module>`; [maintenance_schedule_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.py#L8-L8) `MaintenanceScheduleDetail`

---

<a id="e-support-etc-035"></a>

### E-SUPPORT-ETC-035 · Maintenance Schedule Detail: fields 1 of 2 (item_code, item_name, scheduled_date, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Schedule Detail · confidence high

Maintenance Schedule Detail has these fields: `item_code` (link to Item; read only), `item_name` (Data; read only), `scheduled_date` (Date; mandatory), `actual_date` (Date; read only; not copied to duplicates), `sales_person` (link to Sales Person; editable after submission; read only when completion_status != "Pending"), `serial_no` (Small Text; read only), `completion_status` (choice of Pending, Partially Completed, Fully Completed; default Pending; editable after submission).

**Evidence** [maintenance_schedule_detail.json L24–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.json#L24-L100) `<module>`; [maintenance_schedule_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.py#L8-L8) `MaintenanceScheduleDetail`

---

<a id="e-support-etc-036"></a>

### E-SUPPORT-ETC-036 · Maintenance Schedule Detail: fields 2 of 2 (item_reference)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Schedule Detail · confidence high

Maintenance Schedule Detail has these fields: `item_reference` (link to Maintenance Schedule Item; read only; hidden).

**Evidence** [maintenance_schedule_detail.json L117–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.json#L117-L124) `<module>`; [maintenance_schedule_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.py#L8-L8) `MaintenanceScheduleDetail`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-037"></a>

### E-SUPPORT-ETC-037 · Maintenance Schedule Item: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Maintenance Schedule Item · confidence high

Maintenance Schedule Item: It is a child table kept inside a parent document and its rows are named by the rule hash. In addition, lists sort by `creation` DESC.

**Evidence** [maintenance_schedule_item.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_item/maintenance_schedule_item.json#L1-L27) `<module>`; [maintenance_schedule_item.json L163–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_item/maintenance_schedule_item.json#L163-L177) `<module>`; [maintenance_schedule_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_item/maintenance_schedule_item.py#L8-L8) `MaintenanceScheduleItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-038"></a>

### E-SUPPORT-ETC-038 · Maintenance Schedule Item: fields 1 of 2 (item_code, item_name, description, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Schedule Item · confidence high

Maintenance Schedule Item has these fields: `item_code` (link to Item; mandatory), `item_name` (Data; read only; copied from `item_code.item_name`), `description` (Text Editor; read only; copied from `item_code.description`), `start_date` (Date; mandatory), `end_date` (Date; mandatory), `periodicity` (choice of blank, Weekly, Monthly, Quarterly, Half Yearly, Yearly, Random), `no_of_visits` (Int; mandatory).

**Evidence** [maintenance_schedule_item.json L28–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_item/maintenance_schedule_item.json#L28-L107) `<module>`; [maintenance_schedule_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_item/maintenance_schedule_item.py#L8-L8) `MaintenanceScheduleItem`

---

<a id="e-support-etc-039"></a>

### E-SUPPORT-ETC-039 · Maintenance Schedule Item: fields 2 of 2 (sales_person, serial_no, sales_order, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Schedule Item · confidence high

Maintenance Schedule Item has these fields: `sales_person` (link to Sales Person), `serial_no` (Small Text; read only), `sales_order` (link to Sales Order; read only; not copied to duplicates), `serial_and_batch_bundle` (link to Serial and Batch Bundle; not copied to duplicates).

**Evidence** [maintenance_schedule_item.json L108–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_item/maintenance_schedule_item.json#L108-L162) `<module>`; [maintenance_schedule_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_item/maintenance_schedule_item.py#L8-L8) `MaintenanceScheduleItem`

---

<a id="e-support-etc-040"></a>

### E-SUPPORT-ETC-040 · Maintenance Visit: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Maintenance Visit · confidence high

Maintenance Visit: Records are named from the series chosen in `naming_series`. In addition, it has draft, submitted and cancelled states; the title shown is `customer_name`; searches also look at `status`, `maintenance_type`, `customer`, `customer_name`, `mntc_date`, `company`; the timeline is also shown on the record in `customer`; lists sort by `creation` DESC.

**Evidence** [maintenance_visit.json L1–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L1-L44) `<module>`; [maintenance_visit.json L295–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L295-L336) `<module>`; [maintenance_visit.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L19-L19) `MaintenanceVisit`

---

<a id="e-support-etc-041"></a>

### E-SUPPORT-ETC-041 · Maintenance Visit: fields 1 of 4 (naming_series, customer, customer_name, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Visit · confidence high

Maintenance Visit has these fields: `naming_series` (choice of MAT-MVS-.YYYY.-; mandatory; can be set only once; not copied to duplicates), `customer` (link to Customer; mandatory), `customer_name` (Data; read only; hidden), `address_display` (Text Editor; read only; hidden), `contact_display` (Small Text; read only; hidden), `contact_mobile` (Data; read only; hidden), `contact_email` (Data; read only; hidden).

**Evidence** [maintenance_visit.json L56–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L56-L116) `<module>`; [maintenance_visit.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L19-L19) `MaintenanceVisit`

---

<a id="e-support-etc-042"></a>

### E-SUPPORT-ETC-042 · Maintenance Visit: fields 2 of 4 (mntc_date, mntc_time, completion_status, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Visit · confidence high

Maintenance Visit has these fields: `mntc_date` (Date; mandatory; default Today; not copied to duplicates), `mntc_time` (Time; not copied to duplicates), `completion_status` (choice of blank, Partially Completed, Fully Completed; mandatory), `maintenance_type` (choice of blank, Scheduled, Unscheduled, Breakdown; mandatory; default Unscheduled), `purposes` (child rows of Maintenance Visit Purpose), `customer_feedback` (Small Text), `status` (choice of blank, Draft, Cancelled, Submitted; mandatory; read only; default Draft; not copied to duplicates).

**Evidence** [maintenance_visit.json L123–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L123-L217) `<module>`; [maintenance_visit.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L19-L19) `MaintenanceVisit`

---

<a id="e-support-etc-043"></a>

### E-SUPPORT-ETC-043 · Maintenance Visit: fields 3 of 4 (amended_from, company, customer_address, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Visit · confidence high

Maintenance Visit has these fields: `amended_from` (link to Maintenance Visit; read only; not copied to duplicates), `company` (link to Company; mandatory), `customer_address` (link to Address), `contact_person` (link to Contact), `territory` (link to Territory), `customer_group` (link to Customer Group), `maintenance_schedule` (link to Maintenance Schedule; read only).

**Evidence** [maintenance_visit.json L218–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L218-L287) `<module>`; [maintenance_visit.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L19-L19) `MaintenanceVisit`

---

<a id="e-support-etc-044"></a>

### E-SUPPORT-ETC-044 · Maintenance Visit: fields 4 of 4 (maintenance_schedule_detail)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Visit · confidence high

Maintenance Visit has these fields: `maintenance_schedule_detail` (link to Maintenance Schedule Detail; hidden).

**Evidence** [maintenance_visit.json L288–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L288-L294) `<module>`; [maintenance_visit.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L19-L19) `MaintenanceVisit`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-045"></a>

### E-SUPPORT-ETC-045 · Maintenance Visit: conditionally shown sections

`data-model` · trigger `form (document type definition)` · applies to Maintenance Visit · confidence high

Maintenance Visit shows some sections only under a condition: the section `contact_info_section` when customer.

**Evidence** [maintenance_visit.json L242–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L242-L248) `<module>`; [maintenance_visit.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L19-L19) `MaintenanceVisit`

---

<a id="e-support-etc-046"></a>

### E-SUPPORT-ETC-046 · Maintenance Visit: role permissions

`permission` · trigger `every access (document type definition)` · applies to Maintenance Visit · confidence high

Access to Maintenance Visit is granted by role: Maintenance User may read, write, create, delete, submit, cancel, amend, report, share, print, email; Maintenance Manager may read, write, create, submit. A role that is not listed gets no access from this table.

**Evidence** [maintenance_visit.json L306–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L306-L328) `<module>`; [maintenance_visit.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L19-L19) `MaintenanceVisit`

---

<a id="e-support-etc-047"></a>

### E-SUPPORT-ETC-047 · Maintenance Visit Purpose: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Maintenance Visit Purpose · confidence high

Maintenance Visit Purpose: It is a child table kept inside a parent document and its rows are named by the rule hash. In addition, changes are tracked; lists sort by `creation` DESC.

**Evidence** [maintenance_visit_purpose.json L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.json#L1-L23) `<module>`; [maintenance_visit_purpose.json L116–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.json#L116-L131) `<module>`; [maintenance_visit_purpose.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.py#L8-L8) `MaintenanceVisitPurpose`

---

<a id="e-support-etc-048"></a>

### E-SUPPORT-ETC-048 · Maintenance Visit Purpose: fields 1 of 2 (item_code, item_name, serial_no, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Visit Purpose · confidence high

Maintenance Visit Purpose has these fields: `item_code` (link to Item), `item_name` (Data; read only; copied from `item_code.item_name`), `serial_no` (link to Serial No), `description` (Text Editor; copied from `item_code.description` only when empty), `service_person` (link to Sales Person; mandatory), `work_done` (Small Text; mandatory), `prevdoc_doctype` (link to DocType; hidden).

**Evidence** [maintenance_visit_purpose.json L24–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.json#L24-L93) `<module>`; [maintenance_visit_purpose.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.py#L8-L8) `MaintenanceVisitPurpose`

---

<a id="e-support-etc-049"></a>

### E-SUPPORT-ETC-049 · Maintenance Visit Purpose: fields 2 of 2 (prevdoc_docname, maintenance_schedule_detail)

`data-model` · trigger `validate and form (document type definition)` · applies to Maintenance Visit Purpose · confidence high

Maintenance Visit Purpose has these fields: `prevdoc_docname` (link whose document type is given by `prevdoc_doctype`; hidden), `maintenance_schedule_detail` (Data; hidden).

**Evidence** [maintenance_visit_purpose.json L94–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.json#L94-L115) `<module>`; [maintenance_visit_purpose.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.py#L8-L8) `MaintenanceVisitPurpose`

---

<a id="e-support-etc-050"></a>

### E-SUPPORT-ETC-050 · Non Conformance: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Non Conformance · confidence high

Non Conformance: Records are named by the pattern `format:QA-NC-{#####}`. In addition, it cannot be submitted; changes are tracked; lists sort by `creation` DESC.

**Evidence** [non_conformance.json L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.json#L1-L22) `<module>`; [non_conformance.json L83–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.json#L83-L128) `<module>`; [non_conformance.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.py#L9-L9) `NonConformance`

---

<a id="e-support-etc-051"></a>

### E-SUPPORT-ETC-051 · Non Conformance: fields 1 of 2 (subject, procedure, status, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Non Conformance · confidence high

Non Conformance has these fields: `subject` (Data; mandatory), `procedure` (link to Quality Procedure; mandatory), `status` (choice of Open, Resolved, Cancelled; mandatory), `details` (Text Editor), `process_owner` (Data; read only; copied from `procedure.process_owner`), `full_name` (Data; read only; copied from `procedure.process_owner_full_name`), `corrective_action` (Text Editor).

**Evidence** [non_conformance.json L23–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.json#L23-L77) `<module>`; [non_conformance.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.py#L9-L9) `NonConformance`

---

<a id="e-support-etc-052"></a>

### E-SUPPORT-ETC-052 · Non Conformance: fields 2 of 2 (preventive_action)

`data-model` · trigger `validate and form (document type definition)` · applies to Non Conformance · confidence high

Non Conformance has these fields: `preventive_action` (Text Editor).

**Evidence** [non_conformance.json L78–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.json#L78-L82) `<module>`; [non_conformance.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.py#L9-L9) `NonConformance`

---

<a id="e-support-etc-053"></a>

### E-SUPPORT-ETC-053 · Non Conformance: role permissions

`permission` · trigger `every access (document type definition)` · applies to Non Conformance · confidence high

Access to Non Conformance is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Employee may read, write, create, delete, report, export, share, print, email; Quality Manager may read, write, create. A role that is not listed gets no access from this table.

**Evidence** [non_conformance.json L92–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.json#L92-L123) `<module>`; [non_conformance.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/non_conformance/non_conformance.py#L9-L9) `NonConformance`

---

<a id="e-support-etc-054"></a>

### E-SUPPORT-ETC-054 · Pause SLA On Status: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Pause SLA On Status · confidence high

Pause SLA On Status: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [pause_sla_on_status.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/pause_sla_on_status/pause_sla_on_status.json#L1-L10) `<module>`; [pause_sla_on_status.json L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/pause_sla_on_status/pause_sla_on_status.json#L18-L32) `<module>`; [pause_sla_on_status.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/pause_sla_on_status/pause_sla_on_status.py#L9-L9) `PauseSLAOnStatus`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-055"></a>

### E-SUPPORT-ETC-055 · Pause SLA On Status: fields (status)

`data-model` · trigger `validate and form (document type definition)` · applies to Pause SLA On Status · confidence high

Pause SLA On Status has these fields: `status` (choice of blank; mandatory).

**Evidence** [pause_sla_on_status.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/pause_sla_on_status/pause_sla_on_status.json#L11-L17) `<module>`; [pause_sla_on_status.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/pause_sla_on_status/pause_sla_on_status.py#L9-L9) `PauseSLAOnStatus`

---

<a id="e-support-etc-056"></a>

### E-SUPPORT-ETC-056 · Quality Action: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Action · confidence high

Quality Action: Records are named by the pattern `format:QA-ACT-{#####}`. In addition, it cannot be submitted; changes are tracked; lists sort by `creation` DESC.

**Evidence** [quality_action.json L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.json#L1-L22) `<module>`; [quality_action.json L95–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.json#L95-L140) `<module>`; [quality_action.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.py#L8-L8) `QualityAction`

---

<a id="e-support-etc-057"></a>

### E-SUPPORT-ETC-057 · Quality Action: fields 1 of 2 (goal, date, procedure, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Action · confidence high

Quality Action has these fields: `goal` (link to Quality Goal; copied from `review.goal`), `date` (Date; read only; default Today), `procedure` (link to Quality Procedure; copied from `review.procedure` only when empty), `status` (choice of Open, Completed; read only; default Open), `corrective_preventive` (choice of Corrective, Preventive; mandatory; default Corrective), `resolutions` (child rows of Quality Action Resolution), `review` (link to Quality Review).

**Evidence** [quality_action.json L23–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.json#L23-L88) `<module>`; [quality_action.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.py#L8-L8) `QualityAction`

---

<a id="e-support-etc-058"></a>

### E-SUPPORT-ETC-058 · Quality Action: fields 2 of 2 (feedback)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Action · confidence high

Quality Action has these fields: `feedback` (link to Quality Feedback).

**Evidence** [quality_action.json L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.json#L89-L94) `<module>`; [quality_action.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.py#L8-L8) `QualityAction`

---

<a id="e-support-etc-059"></a>

### E-SUPPORT-ETC-059 · Quality Action: role permissions

`permission` · trigger `every access (document type definition)` · applies to Quality Action · confidence high

Access to Quality Action is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Quality Manager may read, write, create, delete, report, export, share, print, email; Desk User may read, report, print. A role that is not listed gets no access from this table.

**Evidence** [quality_action.json L104–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.json#L104-L135) `<module>`; [quality_action.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.py#L8-L8) `QualityAction`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-060"></a>

### E-SUPPORT-ETC-060 · Quality Action Resolution: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Action Resolution · confidence high

Quality Action Resolution: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [quality_action_resolution.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action_resolution/quality_action_resolution.json#L1-L14) `<module>`; [quality_action_resolution.json L47–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action_resolution/quality_action_resolution.json#L47-L62) `<module>`; [quality_action_resolution.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action_resolution/quality_action_resolution.py#L9-L9) `QualityActionResolution`

---

<a id="e-support-etc-061"></a>

### E-SUPPORT-ETC-061 · Quality Action Resolution: fields (problem, resolution, status, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Action Resolution · confidence high

Quality Action Resolution has these fields: `problem` (Long Text), `resolution` (Text Editor), `status` (choice of Open, Completed), `responsible` (link to User), `completion_by` (Date).

**Evidence** [quality_action_resolution.json L15–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action_resolution/quality_action_resolution.json#L15-L46) `<module>`; [quality_action_resolution.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action_resolution/quality_action_resolution.py#L9-L9) `QualityActionResolution`

---

<a id="e-support-etc-062"></a>

### E-SUPPORT-ETC-062 · Quality Feedback: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Feedback · confidence high

Quality Feedback: Records are named by the pattern `format:QA-FB-{#####}`. In addition, it cannot be submitted; changes are tracked; lists sort by `creation` DESC. The form lists related records of Quality Action (through `feedback`).

**Evidence** [quality_feedback.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.json#L1-L18) `<module>`; [quality_feedback.json L58–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.json#L58-L108) `<module>`; [quality_feedback.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L10-L10) `QualityFeedback`

---

<a id="e-support-etc-063"></a>

### E-SUPPORT-ETC-063 · Quality Feedback: fields (template, parameters, document_type, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Feedback · confidence high

Quality Feedback has these fields: `template` (link to Quality Feedback Template; mandatory), `parameters` (child rows of Quality Feedback Parameter; copied from `template.feedback_values`), `document_type` (choice of User, Customer; mandatory), `document_name` (link whose document type is given by `document_type`; mandatory).

**Edge cases**

- The definition asks for `parameters` to be copied from `template.feedback_values`, but the rows of a template are held in its `parameters` field, so this automatic copy is not expected to fill anything.

**Evidence** [quality_feedback.json L19–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.json#L19-L57) `<module>`; [quality_feedback.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L10-L10) `QualityFeedback`; [quality_feedback_template.json L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.json#L27-L37) `<module>`

---

<a id="e-support-etc-064"></a>

### E-SUPPORT-ETC-064 · Quality Feedback: role permissions

`permission` · trigger `every access (document type definition)` · applies to Quality Feedback · confidence high

Access to Quality Feedback is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Quality Manager may read, write, create, delete, report, export, share, print, email; Desk User may read, report, print. A role that is not listed gets no access from this table.

**Evidence** [quality_feedback.json L72–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.json#L72-L103) `<module>`; [quality_feedback.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L10-L10) `QualityFeedback`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-065"></a>

### E-SUPPORT-ETC-065 · Quality Feedback Parameter: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Feedback Parameter · confidence high

Quality Feedback Parameter: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [quality_feedback_parameter.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_parameter/quality_feedback_parameter.json#L1-L14) `<module>`; [quality_feedback_parameter.json L43–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_parameter/quality_feedback_parameter.json#L43-L58) `<module>`; [quality_feedback_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_parameter/quality_feedback_parameter.py#L9-L9) `QualityFeedbackParameter`

---

<a id="e-support-etc-066"></a>

### E-SUPPORT-ETC-066 · Quality Feedback Parameter: fields (parameter, rating, feedback)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Feedback Parameter · confidence high

Quality Feedback Parameter has these fields: `parameter` (Data; read only), `rating` (choice of blank, 1, 2, 3, 4, 5), `feedback` (Text Editor).

**Evidence** [quality_feedback_parameter.json L15–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_parameter/quality_feedback_parameter.json#L15-L42) `<module>`; [quality_feedback_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_parameter/quality_feedback_parameter.py#L9-L9) `QualityFeedbackParameter`

---

<a id="e-support-etc-067"></a>

### E-SUPPORT-ETC-067 · Quality Feedback Template: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Feedback Template · confidence high

Quality Feedback Template: Records are named by the value of `template`. In addition, it cannot be submitted; changes are tracked; quick entry is allowed; lists sort by `creation` DESC. The form lists related records of Quality Feedback (through `template`).

**Evidence** [quality_feedback_template.json L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.json#L1-L15) `<module>`; [quality_feedback_template.json L35–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.json#L35-L72) `<module>`; [quality_feedback_template.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.py#L9-L9) `QualityFeedbackTemplate`

---

<a id="e-support-etc-068"></a>

### E-SUPPORT-ETC-068 · Quality Feedback Template: fields (template, parameters)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Feedback Template · confidence high

Quality Feedback Template has these fields: `template` (Data; mandatory; unique), `parameters` (child rows of Quality Feedback Template Parameter; mandatory).

**Evidence** [quality_feedback_template.json L16–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.json#L16-L34) `<module>`; [quality_feedback_template.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.py#L9-L9) `QualityFeedbackTemplate`

---

<a id="e-support-etc-069"></a>

### E-SUPPORT-ETC-069 · Quality Feedback Template: role permissions

`permission` · trigger `every access (document type definition)` · applies to Quality Feedback Template · confidence high

Access to Quality Feedback Template is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Quality Manager may read. A role that is not listed gets no access from this table.

**Evidence** [quality_feedback_template.json L49–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.json#L49-L66) `<module>`; [quality_feedback_template.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.py#L9-L9) `QualityFeedbackTemplate`

---

<a id="e-support-etc-070"></a>

### E-SUPPORT-ETC-070 · Quality Feedback Template Parameter: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Feedback Template Parameter · confidence high

Quality Feedback Template Parameter: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [quality_feedback_template_parameter.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template_parameter/quality_feedback_template_parameter.json#L1-L10) `<module>`; [quality_feedback_template_parameter.json L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template_parameter/quality_feedback_template_parameter.json#L18-L32) `<module>`; [quality_feedback_template_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template_parameter/quality_feedback_template_parameter.py#L9-L9) `QualityFeedbackTemplateParameter`

---

<a id="e-support-etc-071"></a>

### E-SUPPORT-ETC-071 · Quality Feedback Template Parameter: fields (parameter)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Feedback Template Parameter · confidence high

Quality Feedback Template Parameter has these fields: `parameter` (Data; mandatory).

**Evidence** [quality_feedback_template_parameter.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template_parameter/quality_feedback_template_parameter.json#L11-L17) `<module>`; [quality_feedback_template_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template_parameter/quality_feedback_template_parameter.py#L9-L9) `QualityFeedbackTemplateParameter`

---

<a id="e-support-etc-072"></a>

### E-SUPPORT-ETC-072 · Quality Goal: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Goal · confidence high

Quality Goal: Records are named by the value of `goal`. In addition, it cannot be submitted; changes are tracked; lists sort by `creation` DESC. The form lists related records of Quality Review (through `goal`).

**Evidence** [quality_goal.json L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal/quality_goal.json#L1-L20) `<module>`; [quality_goal.json L72–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal/quality_goal.json#L72-L123) `<module>`; [quality_goal.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal/quality_goal.py#L8-L8) `QualityGoal`

---

<a id="e-support-etc-073"></a>

### E-SUPPORT-ETC-073 · Quality Goal: fields (frequency, procedure, date, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Goal · confidence high

Quality Goal has these fields: `frequency` (choice of None, Daily, Weekly, Monthly, Quarterly; default None), `procedure` (link to Quality Procedure), `date` (choice of 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31; shown only when frequency == 'Monthly' || frequency == 'Quarterly'), `weekday` (choice of Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday; shown only when frequency == 'Weekly'), `objectives` (child rows of Quality Goal Objective), `goal` (Data; mandatory; unique).

**Evidence** [quality_goal.json L21–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal/quality_goal.json#L21-L71) `<module>`; [quality_goal.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal/quality_goal.py#L8-L8) `QualityGoal`

---

<a id="e-support-etc-074"></a>

### E-SUPPORT-ETC-074 · Quality Goal: role permissions

`permission` · trigger `every access (document type definition)` · applies to Quality Goal · confidence high

Access to Quality Goal is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Quality Manager may read, write, create, delete, report, export, share, print, email; Desk User may read, report, print. A role that is not listed gets no access from this table.

**Evidence** [quality_goal.json L87–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal/quality_goal.json#L87-L118) `<module>`; [quality_goal.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal/quality_goal.py#L8-L8) `QualityGoal`

---

<a id="e-support-etc-075"></a>

### E-SUPPORT-ETC-075 · Quality Goal Objective: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Goal Objective · confidence high

Quality Goal Objective: It is a child table kept inside a parent document and its rows are named by the rule format:&#123;####&#125;. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [quality_goal_objective.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal_objective/quality_goal_objective.json#L1-L14) `<module>`; [quality_goal_objective.json L39–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal_objective/quality_goal_objective.json#L39-L54) `<module>`; [quality_goal_objective.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal_objective/quality_goal_objective.py#L9-L9) `QualityGoalObjective`

---

<a id="e-support-etc-076"></a>

### E-SUPPORT-ETC-076 · Quality Goal Objective: fields (objective, target, uom)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Goal Objective · confidence high

Quality Goal Objective has these fields: `objective` (Text; mandatory), `target` (Data), `uom` (link to UOM).

**Evidence** [quality_goal_objective.json L15–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal_objective/quality_goal_objective.json#L15-L34) `<module>`; [quality_goal_objective.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_goal_objective/quality_goal_objective.py#L9-L9) `QualityGoalObjective`

---

<a id="e-support-etc-077"></a>

### E-SUPPORT-ETC-077 · Quality Meeting: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Meeting · confidence high

Quality Meeting: Records are named by the pattern `QA-MEET-.YY.-.MM.-.DD.-.###`. In addition, it cannot be submitted; changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [quality_meeting.json L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.json#L1-L18) `<module>`; [quality_meeting.json L50–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.json#L50-L96) `<module>`; [quality_meeting.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.py#L8-L8) `QualityMeeting`

---

<a id="e-support-etc-078"></a>

### E-SUPPORT-ETC-078 · Quality Meeting: fields (status, minutes, agenda)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Meeting · confidence high

Quality Meeting has these fields: `status` (choice of Open, Closed; default Open), `minutes` (child rows of Quality Meeting Minutes), `agenda` (child rows of Quality Meeting Agenda).

**Evidence** [quality_meeting.json L19–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.json#L19-L45) `<module>`; [quality_meeting.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.py#L8-L8) `QualityMeeting`

---

<a id="e-support-etc-079"></a>

### E-SUPPORT-ETC-079 · Quality Meeting: role permissions

`permission` · trigger `every access (document type definition)` · applies to Quality Meeting · confidence high

Access to Quality Meeting is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Quality Manager may read, write, create, delete, report, export, share, print, email; Desk User may read, report, print. A role that is not listed gets no access from this table.

**Evidence** [quality_meeting.json L59–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.json#L59-L90) `<module>`; [quality_meeting.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.py#L8-L8) `QualityMeeting`

---

<a id="e-support-etc-080"></a>

### E-SUPPORT-ETC-080 · Quality Meeting Agenda: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Meeting Agenda · confidence high

Quality Meeting Agenda: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` ASC.

**Evidence** [quality_meeting_agenda.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_agenda/quality_meeting_agenda.json#L1-L10) `<module>`; [quality_meeting_agenda.json L17–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_agenda/quality_meeting_agenda.json#L17-L31) `<module>`; [quality_meeting_agenda.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_agenda/quality_meeting_agenda.py#L9-L9) `QualityMeetingAgenda`

---

<a id="e-support-etc-081"></a>

### E-SUPPORT-ETC-081 · Quality Meeting Agenda: fields (agenda)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Meeting Agenda · confidence high

Quality Meeting Agenda has these fields: `agenda` (Text Editor).

**Evidence** [quality_meeting_agenda.json L11–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_agenda/quality_meeting_agenda.json#L11-L16) `<module>`; [quality_meeting_agenda.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_agenda/quality_meeting_agenda.py#L9-L9) `QualityMeetingAgenda`

---

<a id="e-support-etc-082"></a>

### E-SUPPORT-ETC-082 · Quality Meeting Minutes: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Meeting Minutes · confidence high

Quality Meeting Minutes: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [quality_meeting_minutes.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_minutes/quality_meeting_minutes.json#L1-L14) `<module>`; [quality_meeting_minutes.json L44–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_minutes/quality_meeting_minutes.json#L44-L58) `<module>`; [quality_meeting_minutes.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_minutes/quality_meeting_minutes.py#L9-L9) `QualityMeetingMinutes`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-083"></a>

### E-SUPPORT-ETC-083 · Quality Meeting Minutes: fields (minute, document_type, document_name)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Meeting Minutes · confidence high

Quality Meeting Minutes has these fields: `minute` (Text Editor), `document_type` (choice of Quality Review, Quality Action, Quality Feedback; mandatory), `document_name` (link whose document type is given by `document_type`).

**Evidence** [quality_meeting_minutes.json L19–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_minutes/quality_meeting_minutes.json#L19-L43) `<module>`; [quality_meeting_minutes.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting_minutes/quality_meeting_minutes.py#L9-L9) `QualityMeetingMinutes`

---

<a id="e-support-etc-084"></a>

### E-SUPPORT-ETC-084 · Quality Procedure: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Procedure · confidence high

Quality Procedure: Records are named by the value of `quality_procedure_name`. In addition, it cannot be submitted; it is a tree whose parent is held in `parent_quality_procedure`; changes are tracked; records may be renamed; lists sort by `creation` DESC. The form lists related records of Quality Review (through `procedure`), Quality Goal (through `procedure`), Quality Action (through `procedure`), Non Conformance (through `procedure`).

**Evidence** [quality_procedure.json L1–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.json#L1-L24) `<module>`; [quality_procedure.json L97–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.json#L97-L164) `<module>`; [quality_procedure.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L10-L10) `QualityProcedure`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-085"></a>

### E-SUPPORT-ETC-085 · Quality Procedure: fields 1 of 2 (parent_quality_procedure, is_group, lft, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Procedure · confidence high

Quality Procedure has these fields: `parent_quality_procedure` (link to Quality Procedure), `is_group` (Check; read only; default 0), `lft` (Int; read only; hidden), `rgt` (Int; read only; hidden), `old_parent` (Data; read only; hidden), `processes` (child rows of Quality Procedure Process), `quality_procedure_name` (Data; mandatory; unique).

**Evidence** [quality_procedure.json L25–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.json#L25-L78) `<module>`; [quality_procedure.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L10-L10) `QualityProcedure`

---

<a id="e-support-etc-086"></a>

### E-SUPPORT-ETC-086 · Quality Procedure: fields 2 of 2 (process_owner, process_owner_full_name)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Procedure · confidence high

Quality Procedure has these fields: `process_owner` (link to User), `process_owner_full_name` (Data; hidden; copied from `process_owner.full_name`).

**Evidence** [quality_procedure.json L79–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.json#L79-L96) `<module>`; [quality_procedure.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L10-L10) `QualityProcedure`

---

<a id="e-support-etc-087"></a>

### E-SUPPORT-ETC-087 · Quality Procedure: role permissions

`permission` · trigger `every access (document type definition)` · applies to Quality Procedure · confidence high

Access to Quality Procedure is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Quality Manager may read, write, create, delete, report, export, share, print, email; Desk User may read, report, print. A role that is not listed gets no access from this table.

**Evidence** [quality_procedure.json L128–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.json#L128-L159) `<module>`; [quality_procedure.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L10-L10) `QualityProcedure`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-088"></a>

### E-SUPPORT-ETC-088 · Quality Procedure Process: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Procedure Process · confidence high

Quality Procedure Process: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [quality_procedure_process.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure_process/quality_procedure_process.json#L1-L11) `<module>`; [quality_procedure_process.json L27–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure_process/quality_procedure_process.json#L27-L42) `<module>`; [quality_procedure_process.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure_process/quality_procedure_process.py#L9-L9) `QualityProcedureProcess`

---

<a id="e-support-etc-089"></a>

### E-SUPPORT-ETC-089 · Quality Procedure Process: fields (process_description, procedure)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Procedure Process · confidence high

Quality Procedure Process has these fields: `process_description` (Text Editor), `procedure` (link to Quality Procedure).

**Evidence** [quality_procedure_process.json L12–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure_process/quality_procedure_process.json#L12-L26) `<module>`; [quality_procedure_process.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure_process/quality_procedure_process.py#L9-L9) `QualityProcedureProcess`

---

<a id="e-support-etc-090"></a>

### E-SUPPORT-ETC-090 · Quality Review: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Review · confidence high

Quality Review: Records are named by the pattern `format:QA-REV-{#####}`. In addition, it cannot be submitted; changes are tracked; the title shown is `goal`; lists sort by `creation` DESC. The form lists related records of Quality Action (through `review`).

**Evidence** [quality_review.json L1–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.json#L1-L21) `<module>`; [quality_review.json L80–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.json#L80-L132) `<module>`; [quality_review.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L11-L11) `QualityReview`

---

<a id="e-support-etc-091"></a>

### E-SUPPORT-ETC-091 · Quality Review: fields (date, procedure, additional_information, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Review · confidence high

Quality Review has these fields: `date` (Date; read only; default Today), `procedure` (link to Quality Procedure; read only; copied from `goal.procedure`), `additional_information` (Text), `reviews` (child rows of Quality Review Objective), `status` (choice of Open, Passed, Failed; read only; default Open), `goal` (link to Quality Goal; mandatory).

**Evidence** [quality_review.json L22–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.json#L22-L79) `<module>`; [quality_review.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L11-L11) `QualityReview`

---

<a id="e-support-etc-092"></a>

### E-SUPPORT-ETC-092 · Quality Review: role permissions

`permission` · trigger `every access (document type definition)` · applies to Quality Review · confidence high

Access to Quality Review is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Quality Manager may read, write, create, delete, report, export, share, print, email; Desk User may read, report, print. A role that is not listed gets no access from this table.

**Evidence** [quality_review.json L95–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.json#L95-L126) `<module>`; [quality_review.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L11-L11) `QualityReview`

---

<a id="e-support-etc-093"></a>

### E-SUPPORT-ETC-093 · Quality Review Objective: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Quality Review Objective · confidence high

Quality Review Objective: It is a child table kept inside a parent document. In addition, changes are tracked; lists sort by `creation` DESC.

**Evidence** [quality_review_objective.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review_objective/quality_review_objective.json#L1-L16) `<module>`; [quality_review_objective.json L67–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review_objective/quality_review_objective.json#L67-L81) `<module>`; [quality_review_objective.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review_objective/quality_review_objective.py#L9-L9) `QualityReviewObjective`

---

<a id="e-support-etc-094"></a>

### E-SUPPORT-ETC-094 · Quality Review Objective: fields (objective, target, uom, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Quality Review Objective · confidence high

Quality Review Objective has these fields: `objective` (Text; read only), `target` (Data; read only), `uom` (link to UOM; read only; copied from `target_unit`), `review` (Text Editor), `status` (choice of Open, Passed, Failed; default Open).

**Edge cases**

- `uom` is declared as copied from `target_unit` without naming a link field, and the definition has no field of that name.

**Evidence** [quality_review_objective.json L17–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review_objective/quality_review_objective.json#L17-L66) `<module>`; [quality_review_objective.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review_objective/quality_review_objective.py#L9-L9) `QualityReviewObjective`

---

<a id="e-support-etc-095"></a>

### E-SUPPORT-ETC-095 · SLA Fulfilled On Status: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to SLA Fulfilled On Status · confidence high

SLA Fulfilled On Status: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [sla_fulfilled_on_status.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/sla_fulfilled_on_status/sla_fulfilled_on_status.json#L1-L10) `<module>`; [sla_fulfilled_on_status.json L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/sla_fulfilled_on_status/sla_fulfilled_on_status.json#L18-L32) `<module>`; [sla_fulfilled_on_status.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/sla_fulfilled_on_status/sla_fulfilled_on_status.py#L8-L8) `SLAFulfilledOnStatus`

---

<a id="e-support-etc-096"></a>

### E-SUPPORT-ETC-096 · SLA Fulfilled On Status: fields (status)

`data-model` · trigger `validate and form (document type definition)` · applies to SLA Fulfilled On Status · confidence high

SLA Fulfilled On Status has these fields: `status` (choice of blank; mandatory).

**Evidence** [sla_fulfilled_on_status.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/sla_fulfilled_on_status/sla_fulfilled_on_status.json#L11-L17) `<module>`; [sla_fulfilled_on_status.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/sla_fulfilled_on_status/sla_fulfilled_on_status.py#L8-L8) `SLAFulfilledOnStatus`

---

<a id="e-support-etc-097"></a>

### E-SUPPORT-ETC-097 · Service Day: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Service Day · confidence high

Service Day: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [service_day.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_day/service_day.json#L1-L14) `<module>`; [service_day.json L45–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_day/service_day.json#L45-L59) `<module>`; [service_day.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_day/service_day.py#L9-L9) `ServiceDay`

---

<a id="e-support-etc-098"></a>

### E-SUPPORT-ETC-098 · Service Day: fields (workday, start_time, end_time)

`data-model` · trigger `validate and form (document type definition)` · applies to Service Day · confidence high

Service Day has these fields: `workday` (choice of Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday; mandatory), `start_time` (Time; mandatory), `end_time` (Time; mandatory).

**Evidence** [service_day.json L15–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_day/service_day.json#L15-L44) `<module>`; [service_day.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_day/service_day.py#L9-L9) `ServiceDay`

---

<a id="e-support-etc-099"></a>

### E-SUPPORT-ETC-099 · Service Level Agreement: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Service Level Agreement · confidence high

Service Level Agreement: Records are named by the pattern `format:SLA-{document_type}-{service_level}`. In addition, it cannot be submitted; changes are tracked; lists sort by `creation` DESC.

**Evidence** [service_level_agreement.json L1–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L1-L37) `<module>`; [service_level_agreement.json L195–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L195-L226) `<module>`; [service_level_agreement.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L33-L33) `ServiceLevelAgreement`

---

<a id="e-support-etc-100"></a>

### E-SUPPORT-ETC-100 · Service Level Agreement: fields 1 of 3 (service_level, holiday_list, start_date, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Service Level Agreement · confidence high

Service Level Agreement has these fields: `service_level` (Data; mandatory; can be set only once), `holiday_list` (link to Holiday List; mandatory), `start_date` (Date), `end_date` (Date), `support_and_resolution` (child rows of Service Day; mandatory), `priorities` (child rows of Service Level Priority; mandatory), `entity` (link whose document type is given by `entity_type`; shown only when !default_service_level_agreement).

**Evidence** [service_level_agreement.json L38–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L38-L111) `<module>`; [service_level_agreement.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L33-L33) `ServiceLevelAgreement`

---

<a id="e-support-etc-101"></a>

### E-SUPPORT-ETC-101 · Service Level Agreement: fields 2 of 3 (entity_type, default_service_level_agreement, default_priority, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Service Level Agreement · confidence high

Service Level Agreement has these fields: `entity_type` (choice of blank, Customer, Customer Group, Territory; shown only when !default_service_level_agreement), `default_service_level_agreement` (Check; default 0), `default_priority` (link to Issue Priority; read only), `pause_sla_on` (child rows of Pause SLA On Status), `document_type` (link to DocType; mandatory; can be set only once), `enabled` (Check; default 1), `sla_fulfilled_on` (child rows of SLA Fulfilled On Status; mandatory).

**Evidence** [service_level_agreement.json L112–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L112-L165) `<module>`; [service_level_agreement.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L33-L33) `ServiceLevelAgreement`

---

<a id="e-support-etc-102"></a>

### E-SUPPORT-ETC-102 · Service Level Agreement: fields 3 of 3 (apply_sla_for_resolution, condition)

`data-model` · trigger `validate and form (document type definition)` · applies to Service Level Agreement · confidence high

Service Level Agreement has these fields: `apply_sla_for_resolution` (Check; default 1), `condition` (Code; shown only when !default_service_level_agreement).

**Evidence** [service_level_agreement.json L166–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L166-L190) `<module>`; [service_level_agreement.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L33-L33) `ServiceLevelAgreement`

---

<a id="e-support-etc-103"></a>

### E-SUPPORT-ETC-103 · Service Level Agreement: conditionally shown sections

`data-model` · trigger `form (document type definition)` · applies to Service Level Agreement · confidence high

Service Level Agreement shows some sections only under a condition: the section `agreement_details_section` when document_type; the section `status_details` when document_type; the section `filters_section` when document_type.

**Edge cases**

- The layout column `column_break_7` is shown when !default_contract; the definition has no field `default_contract`, so the condition is always true.

**Evidence** [service_level_agreement.json L58–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L58-L63) `<module>`; [service_level_agreement.json L153–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L153-L158) `<module>`; [service_level_agreement.json L172–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L172-L177) `<module>`; [service_level_agreement.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L33-L33) `ServiceLevelAgreement`; [service_level_agreement.json L68–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L68-L73) `<module>`

---

<a id="e-support-etc-104"></a>

### E-SUPPORT-ETC-104 · Service Level Agreement: role permissions

`permission` · trigger `every access (document type definition)` · applies to Service Level Agreement · confidence high

Access to Service Level Agreement is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Desk User may read. A role that is not listed gets no access from this table.

**Evidence** [service_level_agreement.json L204–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.json#L204-L221) `<module>`; [service_level_agreement.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.py#L33-L33) `ServiceLevelAgreement`

---

<a id="e-support-etc-105"></a>

### E-SUPPORT-ETC-105 · Service Level Priority: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Service Level Priority · confidence high

Service Level Priority: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [service_level_priority.json L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_priority/service_level_priority.json#L1-L16) `<module>`; [service_level_priority.json L64–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_priority/service_level_priority.json#L64-L78) `<module>`; [service_level_priority.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_priority/service_level_priority.py#L9-L9) `ServiceLevelPriority`

---

<a id="e-support-etc-106"></a>

### E-SUPPORT-ETC-106 · Service Level Priority: fields (priority, resolution_time, default_priority, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Service Level Priority · confidence high

Service Level Priority has these fields: `priority` (link to Issue Priority; mandatory), `resolution_time` (Duration), `default_priority` (Check; default 0), `response_time` (Duration; mandatory). Both durations are entered without day and second units (`hide_days`, `hide_seconds`).

**Evidence** [service_level_priority.json L17–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_priority/service_level_priority.json#L17-L63) `<module>`; [service_level_priority.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_priority/service_level_priority.py#L9-L9) `ServiceLevelPriority`

---

<a id="e-support-etc-107"></a>

### E-SUPPORT-ETC-107 · Support Search Source: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Support Search Source · confidence high

Support Search Source: It is a child table kept inside a parent document. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [support_search_source.json L1–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L1-L29) `<module>`; [support_search_source.json L137–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L137-L151) `<module>`; [support_search_source.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.py#L8-L8) `SupportSearchSource`

---

<a id="e-support-etc-108"></a>

### E-SUPPORT-ETC-108 · Support Search Source: fields 1 of 2 (source_name, source_type, base_url, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Support Search Source · confidence high

Support Search Source has these fields: `source_name` (Data), `source_type` (choice of API, Link; mandatory), `base_url` (Data), `query_route` (Data), `search_term_param_name` (Data), `response_result_key_path` (Data), `post_route` (Data).

**Evidence** [support_search_source.json L30–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L30-L90) `<module>`; [support_search_source.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.py#L8-L8) `SupportSearchSource`

---

<a id="e-support-etc-109"></a>

### E-SUPPORT-ETC-109 · Support Search Source: fields 2 of 2 (post_route_key_list, post_title_key, post_description_key, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Support Search Source · confidence high

Support Search Source has these fields: `post_route_key_list` (Data), `post_title_key` (Data), `post_description_key` (Data), `source_doctype` (link to DocType), `result_title_field` (Data), `result_preview_field` (Data), `result_route_field` (Data).

**Evidence** [support_search_source.json L91–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L91-L136) `<module>`; [support_search_source.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.py#L8-L8) `SupportSearchSource`

---

<a id="e-support-etc-110"></a>

### E-SUPPORT-ETC-110 · Support Search Source: conditionally shown sections

`data-model` · trigger `form (document type definition)` · applies to Support Search Source · confidence high

Support Search Source shows some sections only under a condition: the section `api_sb` when source_type=="API"; the section `query_options_sb` when source_type=="API"; the section `response_options_sb` when source_type=="API"; the section `link_options_sb` when source_type=="Link".

**Evidence** [support_search_source.json L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L44-L49) `<module>`; [support_search_source.json L55–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L55-L60) `<module>`; [support_search_source.json L75–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L75-L80) `<module>`; [support_search_source.json L110–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.json#L110-L115) `<module>`; [support_search_source.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_search_source/support_search_source.py#L8-L8) `SupportSearchSource`

---

<a id="e-support-etc-111"></a>

### E-SUPPORT-ETC-111 · Support Settings: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Support Settings · confidence high

Support Settings: It is a single settings record with no name of its own. In addition, changes are tracked; quick entry is allowed; lists sort by `creation` DESC.

**Evidence** [support_settings.json L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.json#L1-L33) `<module>`; [support_settings.json L158–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.json#L158-L188) `<module>`; [support_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.py#L8-L8) `SupportSettings`

---

<a id="e-support-etc-112"></a>

### E-SUPPORT-ETC-112 · Support Settings: fields 1 of 3 (close_issue_after_days, get_started_sections, show_latest_forum_posts, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Support Settings · confidence high

Support Settings has these fields: `close_issue_after_days` (Int; default 7; not negative), `get_started_sections` (Code), `show_latest_forum_posts` (Check; default 0), `forum_url` (Data), `get_latest_query` (Data), `response_key_list` (Data), `post_title_key` (Data).

**Evidence** [support_settings.json L39–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.json#L39-L92) `<module>`; [support_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.py#L8-L8) `SupportSettings`

---

<a id="e-support-etc-113"></a>

### E-SUPPORT-ETC-113 · Support Settings: fields 2 of 3 (post_description_key, post_route_key, post_route_string, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Support Settings · confidence high

Support Settings has these fields: `post_description_key` (Data), `post_route_key` (Data), `post_route_string` (Data), `search_apis` (child rows of Support Search Source), `track_service_level_agreement` (Check; default 0), `allow_resetting_service_level_agreement` (Check; default 0; shown only when track_service_level_agreement), `greeting_title` (Data; default We're here to help).

**Evidence** [support_settings.json L93–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.json#L93-L142) `<module>`; [support_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.py#L8-L8) `SupportSettings`

---

<a id="e-support-etc-114"></a>

### E-SUPPORT-ETC-114 · Support Settings: fields 3 of 3 (greeting_subtitle)

`data-model` · trigger `validate and form (document type definition)` · applies to Support Settings · confidence high

Support Settings has these fields: `greeting_subtitle` (Data; default Browse help topics).

**Evidence** [support_settings.json L147–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.json#L147-L152) `<module>`; [support_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.py#L8-L8) `SupportSettings`

---

<a id="e-support-etc-115"></a>

### E-SUPPORT-ETC-115 · Support Settings: conditionally shown sections

`data-model` · trigger `form (document type definition)` · applies to Support Settings · confidence high

Support Settings shows some sections only under a condition: the section `forum_sb` when show_latest_forum_posts.

**Evidence** [support_settings.json L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.json#L63-L68) `<module>`; [support_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.py#L8-L8) `SupportSettings`

---

<a id="e-support-etc-116"></a>

### E-SUPPORT-ETC-116 · Support Settings: role permissions

`permission` · trigger `every access (document type definition)` · applies to Support Settings · confidence high

Access to Support Settings is granted by role: System Manager may read, write, create, delete, share, print, email. A role that is not listed gets no access from this table.

**Evidence** [support_settings.json L169–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.json#L169-L180) `<module>`; [support_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/support_settings/support_settings.py#L8-L8) `SupportSettings`

---

<a id="e-support-etc-117"></a>

### E-SUPPORT-ETC-117 · Telephony Call Type: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Telephony Call Type · confidence high

Telephony Call Type: Records are named by the value of `call_type`. In addition, it has draft, submitted and cancelled states; records may be renamed; lists sort by `creation` DESC.

**Evidence** [telephony_call_type.json L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/telephony_call_type/telephony_call_type.json#L1-L14) `<module>`; [telephony_call_type.json L32–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/telephony_call_type/telephony_call_type.json#L32-L67) `<module>`; [telephony_call_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/telephony_call_type/telephony_call_type.py#L8-L8) `TelephonyCallType`

---

<a id="e-support-etc-118"></a>

### E-SUPPORT-ETC-118 · Telephony Call Type: fields (call_type, amended_from)

`data-model` · trigger `validate and form (document type definition)` · applies to Telephony Call Type · confidence high

Telephony Call Type has these fields: `call_type` (Data; mandatory; unique), `amended_from` (link to Telephony Call Type; read only; not copied to duplicates).

**Evidence** [telephony_call_type.json L15–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/telephony_call_type/telephony_call_type.json#L15-L31) `<module>`; [telephony_call_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/telephony_call_type/telephony_call_type.py#L8-L8) `TelephonyCallType`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-119"></a>

### E-SUPPORT-ETC-119 · Telephony Call Type: role permissions

`permission` · trigger `every access (document type definition)` · applies to Telephony Call Type · confidence high

Access to Telephony Call Type is granted by role: System Manager may read, write, create, delete, submit, cancel, report, export, share, print, email; Employee may select, read. A role that is not listed gets no access from this table.

**Evidence** [telephony_call_type.json L43–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/telephony_call_type/telephony_call_type.json#L43-L63) `<module>`; [telephony_call_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/telephony_call_type/telephony_call_type.py#L8-L8) `TelephonyCallType`

---

<a id="e-support-etc-120"></a>

### E-SUPPORT-ETC-120 · Voice Call Settings: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Voice Call Settings · confidence high

Voice Call Settings: Records are named by the value of `user`. In addition, it cannot be submitted; changes are tracked; lists sort by `creation` DESC.

**Evidence** [voice_call_settings.json L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.json#L1-L17) `<module>`; [voice_call_settings.json L54–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.json#L54-L121) `<module>`; [voice_call_settings.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L11-L11) `VoiceCallSettings`

---
