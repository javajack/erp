---
title: "E-SUPPORT-ETC: rules 361 to 365"
description: "Rule catalogue for Support, maintenance, quality and telephony, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Support, maintenance, quality and telephony](/kb/setup-crm/e-support-etc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-support-etc-361"></a>

### E-SUPPORT-ETC-361 · Incoming Call Settings form: schedule check in the browser

`validation` · trigger `client` · applies to Incoming Call Settings · confidence medium

Before saving, the browser repeats both schedule checks on the times split at colons into seconds. It reports bad rows by their zero-based position in the table, unlike the server. Its sort of the slots subtracts whole pairs and so does not reorder them; neighbouring rows are compared in table order, which can miss an overlap between rows that are not next to each other. The server check still applies.

**Refused when**

- Refused in the browser when a row has a start time at or after its end time.
- Refused in the browser when two compared slots of a day overlap.

**Evidence** [incoming_call_settings.js L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L4-L19) `<module>`; [incoming_call_settings.js L34–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L34-L97) `<module>`; [incoming_call_settings.js L99–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L99-L103) `<module>`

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

**Edge cases**

- An item row match is optional, so a visit row with no matching item row is still listed with an empty sales order.
- When a visit row has no `item_reference` and several item rows carry the same item code, the visit row is repeated once per matching item row.

**Porting notes**

- The report definition lists no roles of its own in `roles`, and the query applies no record-level permission filter.

**Open questions**

- Whether the framework restricts who may run a query report through the permissions of its reference document type was not established.

**Evidence** [maintenance_schedules.json L2–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/report/maintenance_schedules/maintenance_schedules.json#L2-L25) `<module>`; [maintenance_schedule.py L52–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L52-L71) `MaintenanceSchedule.generate_schedule`

---
