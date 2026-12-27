---
title: "E-SUPPORT-ETC: rules 121 to 242"
description: "Rule catalogue for Support, maintenance, quality and telephony, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Support, maintenance, quality and telephony](/kb/setup-crm/e-support-etc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-support-etc-121"></a>

### E-SUPPORT-ETC-121 · Voice Call Settings: fields (user, greeting_message, agent_busy_message, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Voice Call Settings · confidence high

Voice Call Settings has these fields: `user` (link to User; mandatory; unique; protected at permission level 1), `greeting_message` (Data), `agent_busy_message` (Data), `agent_unavailable_message` (Data), `call_receiving_device` (choice of Computer, Phone; default Computer).

**Evidence** [voice_call_settings.json L18–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.json#L18-L49) `<module>`; [voice_call_settings.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L11-L11) `VoiceCallSettings`

---

<a id="e-support-etc-122"></a>

### E-SUPPORT-ETC-122 · Voice Call Settings: role permissions

`permission` · trigger `every access (document type definition)` · applies to Voice Call Settings · confidence high

Access to Voice Call Settings is granted by role: Desk User may read, write, create, report, export, print, email; System Manager may read, write, create, delete, report, export, print, email; System Manager at permission level 1 may read, write, delete, report, export, share, print, email; System Manager at permission level 2 may read, write, delete, report, export, share, print, email; Desk User at permission level 2 may read, report, export, print, email. A role that is not listed gets no access from this table.

**Evidence** [voice_call_settings.json L63–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.json#L63-L116) `<module>`; [voice_call_settings.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L11-L11) `VoiceCallSettings`

---

<a id="e-support-etc-123"></a>

### E-SUPPORT-ETC-123 · Warranty Claim: record kind and naming

`naming` · trigger `record creation and lists (document type definition)` · applies to Warranty Claim · confidence high

Warranty Claim: Records are named from the series chosen in `naming_series`. In addition, it cannot be submitted; data import is allowed; the title shown is `customer_name`; searches also look at `status`, `customer`, `customer_name`, `territory`; the timeline is also shown on the record in `customer`; lists sort by `creation` DESC.

**Evidence** [warranty_claim.json L1–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L1-L51) `<module>`; [warranty_claim.json L380–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L380-L410) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

---

<a id="e-support-etc-124"></a>

### E-SUPPORT-ETC-124 · Warranty Claim: fields 1 of 5 (naming_series, status, complaint_date, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Warranty Claim · confidence high

Warranty Claim has these fields: `naming_series` (choice of SER-WRN-.YYYY.-; mandatory; can be set only once; not copied to duplicates), `status` (choice of blank, Open, Closed, Work In Progress, Cancelled; mandatory; default Open; not copied to duplicates), `complaint_date` (Date; mandatory; default Today), `serial_no` (link to Serial No), `customer` (link to Customer; mandatory), `complaint` (Text Editor; mandatory; not copied to duplicates), `item_code` (link to Item; copied from `serial_no.item_code` only when empty).

**Evidence** [warranty_claim.json L52–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L52-L145) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-125"></a>

### E-SUPPORT-ETC-125 · Warranty Claim: fields 2 of 5 (item_name, description, warranty_amc_status, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Warranty Claim · confidence high

Warranty Claim has these fields: `item_name` (Data; read only; copied from `item_code.item_name`; shown only when item_code), `description` (Small Text; read only; copied from `item_code.description`; shown only when item_code), `warranty_amc_status` (choice of blank, Under Warranty, Out of Warranty, Under AMC, Out of AMC; copied from `serial_no.maintenance_status` only when empty), `warranty_expiry_date` (Date; copied from `serial_no.warranty_expiry_date` only when empty), `amc_expiry_date` (Date; copied from `serial_no.amc_expiry_date` only when empty), `resolution_date` (Datetime; not copied to duplicates), `resolved_by` (link to User; not copied to duplicates).

**Evidence** [warranty_claim.json L146–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L146-L222) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

---

<a id="e-support-etc-126"></a>

### E-SUPPORT-ETC-126 · Warranty Claim: fields 3 of 5 (resolution_details, customer_name, contact_person, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Warranty Claim · confidence high

Warranty Claim has these fields: `resolution_details` (Text; not copied to duplicates), `customer_name` (Data; read only; copied from `customer.customer_name`; shown only when customer), `contact_person` (link to Contact), `contact_display` (Small Text; read only; shown only when customer), `contact_mobile` (Data; read only; shown only when customer), `contact_email` (Data; read only; shown only when customer), `territory` (link to Territory; read only; shown only when customer).

**Evidence** [warranty_claim.json L223–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L223-L291) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

---

<a id="e-support-etc-127"></a>

### E-SUPPORT-ETC-127 · Warranty Claim: fields 4 of 5 (customer_group, customer_address, address_display, more)

`data-model` · trigger `validate and form (document type definition)` · applies to Warranty Claim · confidence high

Warranty Claim has these fields: `customer_group` (link to Customer Group; read only; shown only when customer), `customer_address` (link to Address), `address_display` (Text Editor; read only; shown only when customer), `service_address` (Small Text; shown only when customer), `company` (link to Company; mandatory), `complaint_raised_by` (Data), `from_company` (Data).

**Evidence** [warranty_claim.json L292–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L292-L366) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

---

<a id="e-support-etc-128"></a>

### E-SUPPORT-ETC-128 · Warranty Claim: fields 5 of 5 (amended_from)

`data-model` · trigger `validate and form (document type definition)` · applies to Warranty Claim · confidence high

Warranty Claim has these fields: `amended_from` (link to Warranty Claim; hidden; not copied to duplicates).

**Evidence** [warranty_claim.json L367–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L367-L379) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

---

<a id="e-support-etc-129"></a>

### E-SUPPORT-ETC-129 · Warranty Claim: conditionally shown sections

`data-model` · trigger `form (document type definition)` · applies to Warranty Claim · confidence high

Warranty Claim shows some sections only under a condition: the section `contact_info` when customer.

**Evidence** [warranty_claim.json L231–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L231-L238) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

---

<a id="e-support-etc-130"></a>

### E-SUPPORT-ETC-130 · Warranty Claim: role permissions

`permission` · trigger `every access (document type definition)` · applies to Warranty Claim · confidence high

Access to Warranty Claim is granted by role: Maintenance User may read, write, create, delete, report, share, print, email. A role that is not listed gets no access from this table.

**Evidence** [warranty_claim.json L390–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L390-L402) `<module>`; [warranty_claim.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L12-L12) `WarrantyClaim`

---

<a id="e-support-etc-131"></a>

### E-SUPPORT-ETC-131 · Maintenance schedule form pickers

`defaulting` · trigger `form or list events (client script)` · applies to Maintenance Schedule · confidence high

The contact, address and customer pickers use the standard party queries. On item rows the `serial_and_batch_bundle` picker offers only bundles of the row item with voucher type Maintenance Schedule, transaction type Maintenance and the company of the document.

**Evidence** [maintenance_schedule.js L6–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.js#L6-L23) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-132"></a>

### E-SUPPORT-ETC-132 · Maintenance schedule form defaults

`defaulting` · trigger `form or list events (client script)` · applies to Maintenance Schedule · confidence high

When the form loads, an empty `status` is set to Draft, and a new unsaved schedule gets today as `transaction_date`. Choosing a customer, address or contact fetches the party details, address display and contact details.

**Evidence** [maintenance_schedule.js L24–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.js#L24-L46) `<module>`

---

<a id="e-support-etc-133"></a>

### E-SUPPORT-ETC-133 · Generating the schedule from the form

`integration` · trigger `form or list events (client script)` · applies to Maintenance Schedule · confidence high

The generate button is shown only for a saved draft and the schedule table only for a saved record. Pressing it on an unsaved document shows a request to save first; otherwise the server method `generate_schedule` is called.

**Evidence** [maintenance_schedule.js L32–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.js#L32-L37) `<module>`; [maintenance_schedule.js L47–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.js#L47-L53) `<module>`

---

<a id="e-support-etc-134"></a>

### E-SUPPORT-ETC-134 · Pulling a sales order into a maintenance schedule

`integration` · trigger `form or list events (client script)` · applies to Maintenance Schedule, Sales Order · confidence high

A draft schedule offers to get items from a Sales Order. Only submitted sales orders of the same company are offered, preset to the chosen customer when there is one.

**Evidence** [maintenance_schedule.js L63–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.js#L63-L81) `<module>`

---

<a id="e-support-etc-135"></a>

### E-SUPPORT-ETC-135 · Creating a visit from a submitted schedule

`integration` · trigger `form or list events (client script)` · applies to Maintenance Schedule, Maintenance Visit · confidence high

A submitted schedule with at least one schedule row whose `completion_status` is Pending offers to create a Maintenance Visit. The dialog lists pending items, then the pending dates of the chosen item, obtains the matching schedule row id and calls the visit creation method with item, row id and schedule, then opens the unsaved visit.

**Evidence** [maintenance_schedule.js L82–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.js#L82-L163) `<module>`

---

<a id="e-support-etc-136"></a>

### E-SUPPORT-ETC-136 · Maintenance visit form pickers for serial numbers

`defaulting` · trigger `form or list events (client script)` · applies to Maintenance Visit · confidence high

For a Scheduled visit with an item on the first purpose row, the serial numbers of that item on the linked schedule are fetched; the `serial_no` picker is limited to them when any exist, else to the item. For other maintenance types the picker is limited to the item of the row.

**Edge cases**

- The load handler reads the first row of `purposes` for a Scheduled visit without checking that any row exists, so a Scheduled visit with an empty table raises a browser error.

**Evidence** [maintenance_visit.js L11–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.js#L11-L53) `<module>`

---

<a id="e-support-etc-137"></a>

### E-SUPPORT-ETC-137 · Maintenance visit form defaults and party lookups

`defaulting` · trigger `form or list events (client script)` · applies to Maintenance Visit · confidence high

An empty `status` becomes Draft and a new visit gets today as `mntc_date`. The contact, address and customer pickers use standard party queries and choosing them fetches party, address and contact details.

**Evidence** [maintenance_visit.js L6–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.js#L6-L10) `<module>`; [maintenance_visit.js L54–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.js#L54-L69) `<module>`

---

<a id="e-support-etc-138"></a>

### E-SUPPORT-ETC-138 · Pulling a maintenance schedule into a visit

`integration` · trigger `form or list events (client script)` · applies to Maintenance Visit, Maintenance Schedule · confidence high

A draft visit offers items from a Maintenance Schedule. A customer must be chosen first; only submitted schedules of that customer and company are offered. The chosen schedules are mapped one after another into the current visit by `make_maintenance_visit`, with no row id or item name, so every row of each schedule that is not Fully Completed is added ([E-SUPPORT-ETC-198](/kb/rules/e-support-etc-2/#e-support-etc-198), [E-SUPPORT-ETC-199](/kb/rules/e-support-etc-2/#e-support-etc-199)). Each call receives the visit returned by the one before, so the header values of the last schedule, including `maintenance_schedule`, win.

**Evidence** [maintenance_visit.js L79–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.js#L79-L101) `<module>`; [utils.js L1169–1182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1169-L1182) `<module>`; [mapper.py L52–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L52-L55) `map_docs`; [maintenance_schedule.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L546-L551) `make_maintenance_visit`; [maintenance_schedule.py L572–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L572-L575) `make_maintenance_visit`; [mapper.py L225–233](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L225-L233) `map_fields`

---

<a id="e-support-etc-140"></a>

### E-SUPPORT-ETC-140 · Pulling a sales order into a visit

`integration` · trigger `form or list events (client script)` · applies to Maintenance Visit, Sales Order · confidence high

A draft visit offers items from a Sales Order. A customer must be chosen first; only submitted orders of that customer and company with the same `order_type` as the visit are offered.

**Edge cases**

- Maintenance Visit has no `order_type` field in its definition, so the order type filter is sent with no value.

**Evidence** [maintenance_visit.js L121–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.js#L121-L143) `<module>`; [maintenance_visit.json L162–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L162-L172) `<module>`

---

<a id="e-support-etc-141"></a>

### E-SUPPORT-ETC-141 · Maintenance visit list indicator

`report` · trigger `form or list events (client script)` · applies to Maintenance Visit · confidence high

The list shows `completion_status`, Pending when empty, coloured blue for Pending, orange for Partially Completed and green for Fully Completed.

**Evidence** [maintenance_visit_list.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit_list.js#L1-L15) `<module>`

---

<a id="e-support-etc-142"></a>

### E-SUPPORT-ETC-142 · Loading quality feedback parameters

`integration` · trigger `form or list events (client script)` · applies to Quality Feedback · confidence high

Choosing a feedback `template` calls the server method `set_parameters` to fill the parameter rows.

**Evidence** [quality_feedback.js L4–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.js#L4-L10) `<module>`

---

<a id="e-support-etc-143"></a>

### E-SUPPORT-ETC-143 · Quality meeting list indicator

`report` · trigger `form or list events (client script)` · applies to Quality Meeting · confidence high

Meetings are shown red when `status` is Open and green when it is Close.

**Edge cases**

- The status choices of a meeting are Open and Closed, but the list tests for Close, so a Closed meeting gets no indicator from this script.

**Evidence** [quality_meeting_list.js L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting_list.js#L1-L10) `<module>`; [quality_meeting.json L19–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_meeting/quality_meeting.json#L19-L29) `<module>`

---

<a id="e-support-etc-144"></a>

### E-SUPPORT-ETC-144 · Quality procedure form pickers

`defaulting` · trigger `form or list events (client script)` · applies to Quality Procedure · confidence high

A child process may link any procedure except the current one and its parent; when no parent is set only the current one is excluded. The parent picker offers group procedures other than the current one.

**Evidence** [quality_procedure.js L5–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.js#L5-L24) `<module>`

---

<a id="e-support-etc-145"></a>

### E-SUPPORT-ETC-145 · Quality procedure tree

`integration` · trigger `form or list events (client script)` · applies to Quality Procedure · confidence high

The tree view loads nodes with `get_children` and adds nodes with `add_node`, can be filtered by a group procedure, disables the direct add button, and offers a new procedure menu entry to users who may create one.

**Evidence** [quality_procedure_tree.js L1–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure_tree.js#L1-L34) `<module>`

---

<a id="e-support-etc-146"></a>

### E-SUPPORT-ETC-146 · Copying goal objectives into a review

`defaulting` · trigger `form or list events (client script)` · applies to Quality Review, Quality Goal · confidence high

Choosing a `goal` on a review clears the review rows and adds one per objective of the goal with its objective, target and unit of measure.

**Evidence** [quality_review.js L5–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.js#L5-L21) `<module>`

---

<a id="e-support-etc-147"></a>

### E-SUPPORT-ETC-147 · Quality review list indicator

`report` · trigger `form or list events (client script)` · applies to Quality Review · confidence high

Reviews are shown green when `action` is No Action and red when it is Action Initialised.

**Edge cases**

- Quality Review has no `action` field in its definition (it has `status`), so neither indicator is expected to appear.

**Evidence** [quality_review_list.js L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review_list.js#L1-L10) `<module>`; [quality_review.json L64–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.json#L64-L74) `<module>`

---

<a id="e-support-etc-148"></a>

### E-SUPPORT-ETC-148 · Issue form service level visibility

`defaulting` · trigger `form or list events (client script)` · applies to Issue, Support Settings · confidence high

When an issue form loads, `raised_by` is the e-mail field. The service level section is hidden when Support Settings has tracking off, and the reset button is hidden when resetting is not allowed.

**Evidence** [issue.js L2–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.js#L2-L18) `<module>`

---

<a id="e-support-etc-149"></a>

### E-SUPPORT-ETC-149 · Closing, reopening and creating tasks from an issue

`state` · trigger `form or list events (client script)` · applies to Issue · confidence high

An issue not Closed offers Close (sets status Closed and saves) and creating a Task from it through `make_task`. A Closed issue offers Reopen, which sets status Open and saves.

**Evidence** [issue.js L20–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.js#L20-L44) `<module>`

---

<a id="e-support-etc-150"></a>

### E-SUPPORT-ETC-150 · Resetting the service level agreement from an issue

`integration` · trigger `form or list events (client script)` · applies to Issue, Service Level Agreement · confidence high

The reset action asks for a mandatory reason and calls the reset method with the reason, document type and name, then refreshes the form and reports success.

**Evidence** [issue.js L46–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.js#L46-L85) `<module>`

---

<a id="e-support-etc-151"></a>

### E-SUPPORT-ETC-151 · Splitting an issue from its timeline

`integration` · trigger `form or list events (client script)` · applies to Issue · confidence high

Each communication in the timeline offers Split Issue. A mandatory subject is asked, the `split_issue` method is called with the subject and the communication id (that message and those above it move to a new issue), and the form reloads with a link to the new issue.

**Evidence** [issue.js L87–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.js#L87-L137) `<module>`

---

<a id="e-support-etc-152"></a>

### E-SUPPORT-ETC-152 · Issue list defaults and actions

`report` · trigger `form or list events (client script)` · applies to Issue · confidence high

The list defaults to Open issues and offers bulk Set as Open and Set as Closed through `set_multiple_status`. Open issues are coloured by priority (Low yellow, Medium orange, High or other red), Closed green and other statuses gray.

**Evidence** [issue_list.js L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue_list.js#L1-L30) `<module>`

---

<a id="e-support-etc-153"></a>

### E-SUPPORT-ETC-153 · Priority grid columns of a service level agreement

`defaulting` · trigger `form or list events (client script)` · applies to Service Level Agreement · confidence high

The priority grid shows default flag, priority and response time, and also the resolution time when `apply_sla_for_resolution` is 1.

**Evidence** [service_level_agreement.js L5–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.js#L5-L20) `<module>`

---

<a id="e-support-etc-154"></a>

### E-SUPPORT-ETC-154 · Resolution time requirement in the form

`validation` · trigger `form or list events (client script)` · applies to Service Level Agreement · confidence high

When `apply_sla_for_resolution` is 1 the `resolution_time` column of priorities is shown and mandatory; otherwise it is hidden and optional.

**Evidence** [service_level_agreement.js L99–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.js#L99-L113) `<module>`

---

<a id="e-support-etc-155"></a>

### E-SUPPORT-ETC-155 · Service level agreement descriptions and entity reset

`defaulting` · trigger `form or list events (client script)` · applies to Service Level Agreement · confidence high

The form explains whether the agreement is the default for every record of `document_type`, and when an entity is set, that it applies to that entity (with its descendants unless the entity type is Customer). Changing `entity_type` clears `entity`.

**Evidence** [service_level_agreement.js L29–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.js#L29-L62) `<module>`

---

<a id="e-support-etc-156"></a>

### E-SUPPORT-ETC-156 · Statuses offered for pausing and fulfilment

`defaulting` · trigger `form or list events (client script)` · applies to Service Level Agreement · confidence high

The status options come from the status field of the chosen document type. Pause statuses exclude Open and Closed; fulfilment statuses exclude only Open. Both lists start with a blank entry.

**Edge cases**

- A document type without a `status` field is not guarded against: the script reads the options of the missing field and fails.

**Evidence** [service_level_agreement.js L64–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.js#L64-L97) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-157"></a>

### E-SUPPORT-ETC-157 · Document types eligible for a service level agreement

`validation` · trigger `form or list events (client script)` · applies to Service Level Agreement · confidence high

The `document_type` picker excludes single, child and submittable types, core types, the agreement itself, Cost Center and Company, and types of the Email, Core, Custom, Event Streaming, Social, Data Migration, Geo and Desk modules.

**Evidence** [service_level_agreement.js L115–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/service_level_agreement/service_level_agreement.js#L115-L144) `<module>`

---

<a id="e-support-etc-158"></a>

### E-SUPPORT-ETC-158 · Warranty claim form pickers and default status

`defaulting` · trigger `form or list events (client script)` · applies to Warranty Claim · confidence high

Party pickers use the standard queries. The `serial_no` picker is limited to the company and, when chosen, the item; `item_code` offers only enabled items. An empty status becomes Open.

**Evidence** [warranty_claim.js L7–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.js#L7-L37) `<module>`

---

<a id="e-support-etc-159"></a>

### E-SUPPORT-ETC-159 · Maintenance visit from a warranty claim

`integration` · trigger `form or list events (client script)` · applies to Warranty Claim, Maintenance Visit · confidence high

A saved claim with status Open or Work In Progress offers to create a Maintenance Visit. Choosing customer, address or contact fetches their details.

**Evidence** [warranty_claim.js L39–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.js#L39-L66) `<module>`

---

<a id="e-support-etc-160"></a>

### E-SUPPORT-ETC-160 · Warranty claim list

`report` · trigger `form or list events (client script)` · applies to Warranty Claim · confidence high

The list of claims is filtered to status Open by default and loads status, customer and item.

**Evidence** [warranty_claim_list.js L1–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim_list.js#L1-L4) `<module>`

---

<a id="e-support-etc-161"></a>

### E-SUPPORT-ETC-161 · First response time report filters and chart

`report` · trigger `form or list events (client script)` · applies to First Response Time for Issues · confidence high

Filters are company (optional), and mandatory from and to dates defaulting to 30 days ago and today. The chart is a line of first response time by creation date, formatted as durations.

**Evidence** [first_response_time_for_issues.js L5–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/first_response_time_for_issues/first_response_time_for_issues.js#L5-L49) `<module>`

---

<a id="e-support-etc-162"></a>

### E-SUPPORT-ETC-162 · Issue analytics report filters

`report` · trigger `form or list events (client script)` · applies to Issue Analytics · confidence high

Company, grouping (Customer, Issue Type, Issue Priority or Assigned To, default Customer), from and to dates (default the fiscal year start and end) and period range (Weekly, Monthly, Quarterly, Yearly, default Monthly) are mandatory. Status, priority, customer, project and assignee are optional. The status choices are blank, Open, Replied, Resolved and Closed; On Hold is not offered. Company defaults to the user default company.

**Evidence** [issue_analytics.js L5–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.js#L5-L85) `<module>`

---

<a id="e-support-etc-163"></a>

### E-SUPPORT-ETC-163 · Issue analytics chart selection

`report` · trigger `form or list events (client script)` · applies to Issue Analytics · confidence high

Rows have check boxes; the first row is ticked after rendering. Ticking or unticking a row adds or removes its period values as a series of the chart.

**Evidence** [issue_analytics.js L86–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.js#L86-L139) `<module>`

---

<a id="e-support-etc-164"></a>

### E-SUPPORT-ETC-164 · Issue summary report filters

`report` · trigger `form or list events (client script)` · applies to Issue Summary · confidence high

Company, grouping (default Customer) and from and to dates (default fiscal year) are mandatory; status (Open, Replied, On Hold, Resolved, Closed), priority, customer, project and assignee are optional.

**Evidence** [issue_summary.js L5–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_summary/issue_summary.js#L5-L73) `<module>`

---

<a id="e-support-etc-165"></a>

### E-SUPPORT-ETC-165 · Support hour distribution filters

`report` · trigger `form or list events (client script)` · applies to Support Hour Distribution · confidence high

From and to dates are mandatory and default to today; company is optional.

**Evidence** [support_hour_distribution.js L5–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.js#L5-L26) `<module>`

---

<a id="e-support-etc-167"></a>

### E-SUPPORT-ETC-167 · Call handling schedule validation on save

`validation` · trigger `form or list events (client script)` · applies to Incoming Call Settings · confidence high

Before saving, every row of `call_handling_schedule` must have a from time strictly earlier than its to time (compared in seconds), and then the rows of each day must not overlap. The browser lists bad rows by their zero-based position in the table. The server validation of Incoming Call Settings repeats both checks on save.

**Refused when**

- A row ends at or before its start: the rows are listed and the save is stopped.

**Evidence** [incoming_call_settings.js L43–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L43-L66) `<module>`; [incoming_call_settings.js L99–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L99-L103) `<module>`; [incoming_call_settings.py L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.py#L33-L39) `IncomingCallSettings.validate`

---

<a id="e-support-etc-168"></a>

### E-SUPPORT-ETC-168 · Overlap test for call handling slots

`calculation` · trigger `form or list events (client script)` · applies to Incoming Call Settings · confidence high

Slots are grouped by `day_of_week`; with two or more slots they are converted to seconds and passed through `number_sort`, then each adjacent pair is tested. Two slots do not overlap when the first ends at or before the second starts, or starts at or after the second ends.

**Refused when**

- Slots of one day overlap: the user is told to fix them.

**Edge cases**

- The sort compares whole two-number slots with a numeric subtraction, which does not yield a number, so the slots stay in entry order. Only rows next to each other are compared, so an overlap between non-adjacent rows of a day can be missed.

**Porting notes**

- Sort by start time before comparing neighbours, and enforce the check on the server too.

**Evidence** [incoming_call_settings.js L68–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L68-L97) `<module>`; [incoming_call_settings.js L34–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L34-L41) `<module>`; [incoming_call_settings.js L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/incoming_call_settings/incoming_call_settings.js#L4-L19) `<module>`

---

<a id="e-support-etc-169"></a>

### E-SUPPORT-ETC-169 · Issues web form client script

`integration` · trigger `form or list events (client script)` · applies to Issue · confidence high

The customer portal web form for issues has a ready handler with no behaviour of its own.

**Evidence** [issues.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/web_form/issues/issues.js#L1-L3) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-170"></a>

### E-SUPPORT-ETC-170 · Claim status by visit completion

`state` · trigger `module load and use by the functions of the module` · applies to Maintenance Visit, Warranty Claim · confidence high

A visit completion of Fully Completed maps the warranty claim status to Closed, and Partially Completed maps it to Work In Progress.

**Evidence** [maintenance_visit.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L16-L16) `<module>`

---

<a id="e-support-etc-171"></a>

### E-SUPPORT-ETC-171 · Resolved issue statuses

`data-model` · trigger `module load and use by the functions of the module` · applies to Issue · confidence high

Issues count as resolved in the statuses Resolved and Closed.

**Evidence** [issue.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L29-L29) `<module>`

---

<a id="e-support-etc-172"></a>

### E-SUPPORT-ETC-172 · Hour bands of the support distribution

`data-model` · trigger `module load and use by the functions of the module` · applies to Support Hour Distribution · confidence high

The Support Hour Distribution report divides a day into eight fixed three hour bands, held in the module table `time_slots` with the start time of each: 00:00, 03:00, 06:00, 09:00, 12:00, 15:00, 18:00 and 21:00.

**Evidence** [support_hour_distribution.py L12–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/support_hour_distribution/support_hour_distribution.py#L12-L21) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-173"></a>

### E-SUPPORT-ETC-173 · Call status groups and restricted role

`data-model` · trigger `module load and use by the functions of the module` · applies to Call Log · confidence high

Calls with status No Answer, Completed, Busy or Failed are ended; Ringing and In Progress are ongoing. The role Employee is the restricted role for call log access.

**Evidence** [call_log.py L21–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L21-L23) `<module>`

---

<a id="e-support-etc-174"></a>

### E-SUPPORT-ETC-174 · Voice call settings administrator role

`permission` · trigger `module load and use by the functions of the module` · applies to Voice Call Settings · confidence high

System Manager is the administrator role for voice call settings.

**Evidence** [voice_call_settings.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/voice_call_settings/voice_call_settings.py#L8-L8) `<module>`

---

<a id="e-support-etc-175"></a>

### E-SUPPORT-ETC-175 · Support module installation documents

`data-model` · trigger `module load and use by the functions of the module` · applies to Issue Type · confidence high

The support module declares, in the list `install_docs`, the roles it installs: Support Team, Maintenance User and Maintenance Manager.

**Evidence** [__init__.py L1–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/__init__.py#L1-L6) `<module>`

---

<a id="e-support-etc-176"></a>

### E-SUPPORT-ETC-176 · Maintenance schedule validation order

`validation` · trigger `validate` · applies to Maintenance Schedule · confidence high

On every validation of a Maintenance Schedule the controller runs, in order: customer detail defaults (`set_customer_details`), end date and visit count per periodicity, the mandatory checks on item rows, the duplicate sales order check, the serial bundle voucher type check, and finally schedule regeneration when needed. The first refusal stops the chain, so later checks are not reported together with it.

**Porting notes**

- The order matters because the end date and visit count may be filled by the second step before the mandatory checks of the third step run.

**Evidence** [maintenance_schedule.py L267–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L267-L274) `MaintenanceSchedule.validate`

---

<a id="e-support-etc-177"></a>

### E-SUPPORT-ETC-177 · Customer details defaulted on a maintenance document

`defaulting` · trigger `validate` · applies to Maintenance Schedule, Maintenance Visit · confidence high

On validation of a Maintenance Schedule or Maintenance Visit, when the customer is set and has changed, the customer name, territory and customer group are read from the Customer record and written only into fields the caller did not send. Whether or not the customer changed, the address and contact step (`set_party_address_and_contact`) then runs; it is described by [E-SUPPORT-ETC-366](/kb/rules/e-support-etc-3/#e-support-etc-366).

**Conditions**

- The name, territory and group step needs a customer that is set and changed; the address and contact step is always called.

**Evidence** [transaction_base.py L316–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L316-L325) `TransactionBase.set_customer_details`; [maintenance_schedule.py L268–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L268-L268) `MaintenanceSchedule.validate`; [maintenance_visit.py L174–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L174-L174) `MaintenanceVisit.validate`; [transaction_base.py L302–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L302-L314) `TransactionBase.set_values_not_sent`

---

<a id="e-support-etc-178"></a>

### E-SUPPORT-ETC-178 · End date and number of visits from periodicity

`calculation` · trigger `validate; api:generate end date check (validate_end_date_visits)` · applies to Maintenance Schedule · confidence high

For each item row that has a `start_date` and a `periodicity` other than Random, the period length is Weekly 7, Monthly 30, Quarterly 91, Half Yearly 182 or Yearly 365 days. A missing `end_date` is set to the start date plus (`no_of_visits`, or 1 when empty) times the period length. The expected visit count is the day difference end minus start plus one, divided by the period length and rounded to a whole number. An empty `no_of_visits` takes that count; a different entered count is refused, naming the end date that would fit the entered count. Rows with periodicity Random or blank, or without a start date, are not touched.

**Refused when**

- The entered number of visits differs from the expected count for the dates and periodicity; the message names the row, the count, the periodicity and the end date required.

**Edge cases**

- Rounding is Python rounding (halves go to the even number).
- A computed count of zero is stored as zero and then refused by the mandatory visit check.

**Formula**

expected = round((end - start + 1 day) / period length), in days

**Evidence** [maintenance_schedule.py L73–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L73-L95) `MaintenanceSchedule.validate_end_date_visits`

**Tests cited** `TestMaintenanceSchedule.test_typed_end_date_must_fit_visits`, `TestMaintenanceSchedule.test_calendar_quarter_fits_one_quarterly_visit`

---

<a id="e-support-etc-179"></a>

### E-SUPPORT-ETC-179 · Mandatory and date checks on maintenance item rows

`validation` · trigger `validate; called-by: generate_schedule` · applies to Maintenance Schedule · confidence high

A schedule needs at least one item row. Every row needs an item code, both a start date and an end date, and a non-zero `no_of_visits`; the start date must be strictly earlier than the end date; and the number of visits may not exceed the number of days between start and end. Rows are checked one at a time and the first failure stops the save.

**Refused when**

- No item row exists.
- A row has no item code.
- A row lacks the start date or the end date.
- A row has no number of visits.
- The start date is not before the end date.
- The number of visits exceeds the days between start and end date.

**Edge cases**

- A negative `no_of_visits` is not zero and does not exceed the day count, so these checks let it pass.

**Evidence** [maintenance_schedule.py L210–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L210-L230) `MaintenanceSchedule.validate_maintenance_detail`

**Tests cited** `TestMaintenanceSchedule.test_visits_cannot_exceed_days_in_range`

---

<a id="e-support-etc-180"></a>

### E-SUPPORT-ETC-180 · One submitted maintenance schedule per sales order

`validation` · trigger `validate` · applies to Maintenance Schedule · confidence high

For each item row carrying a `sales_order`, the save is refused if any submitted Maintenance Schedule already has an item row against the same sales order. Draft and cancelled schedules do not count. The check is by sales order alone, not by item.

**Refused when**

- A submitted maintenance schedule already exists for the sales order; its name is shown.

**Porting notes**

- There is no lock or unique constraint, so two concurrent submissions could both pass.

**Evidence** [maintenance_schedule.py L232–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L232-L242) `MaintenanceSchedule.validate_sales_order`

---

<a id="e-support-etc-181"></a>

### E-SUPPORT-ETC-181 · Serial bundles on a schedule must be of the maintenance type

`validation` · trigger `validate` · applies to Maintenance Schedule · confidence high

All `serial_and_batch_bundle` links on item rows are read together, and each must have voucher type Maintenance Schedule. Rows without a bundle are skipped.

**Refused when**

- A linked serial and batch bundle has another voucher type.

**Evidence** [maintenance_schedule.py L276–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L276-L291) `MaintenanceSchedule.validate_serial_no_bundle`

---

<a id="e-support-etc-182"></a>

### E-SUPPORT-ETC-182 · When the visit schedule is regenerated on save

`automation` · trigger `validate` · applies to Maintenance Schedule · confidence high

A save rebuilds the schedule rows when there are none, when an item row differs from the previously saved version, or when the number of schedule rows differs from the total of `no_of_visits` over the item rows. Otherwise the existing schedule rows, including manual changes to them, are kept. Row comparison is skipped for a new document.

**Steps**

1. Compare old and new item rows pairwise by position, over the shorter of the two lists.
2. A difference, compared as text, in item code, start date, end date, periodicity, sales person, visit count or serial number marks the table as changed.

**Edge cases**

- Added or removed rows at the end are not seen by the comparison and are only caught by the visit total.
- A change of customer or of the serial bundle does not by itself regenerate the schedule.
- Regeneration discards manual edits to scheduled dates and sales persons.

**Evidence** [maintenance_schedule.py L273–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L273-L274) `MaintenanceSchedule.validate`; [maintenance_schedule.py L264–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L264-L265) `MaintenanceSchedule.validate_no_of_visits`; [maintenance_schedule.py L244–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L244-L262) `MaintenanceSchedule.validate_items_table_change`

---

<a id="e-support-etc-183"></a>

### E-SUPPORT-ETC-183 · Generating schedule rows

`automation` · trigger `api: generate_schedule (form button); called-by: validate` · applies to Maintenance Schedule · confidence high

Schedule generation works only on a draft document and does nothing otherwise. It clears the schedule table, then for each item row re-runs the mandatory row checks, computes the visit dates, and appends one row per visit with the item code and name, the scheduled date, the serial number text of the item row when present, the sales person, completion status Pending and a link (`item_reference`) to the item row. Rows are numbered consecutively across all items.

**Conditions**

- The document status is draft (`docstatus` 0).

**Edge cases**

- The result of the whitelisted call is applied to the document in the form; the method itself does not save.
- If the date calculation returns fewer dates than `no_of_visits`, reading the missing date fails with a technical error.

**Evidence** [maintenance_schedule.py L50–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L50-L71) `MaintenanceSchedule.generate_schedule`; [maintenance_schedule.py L273–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L273-L274) `MaintenanceSchedule.validate`

---

<a id="e-support-etc-184"></a>

### E-SUPPORT-ETC-184 · Spacing of visit dates

`calculation` · trigger `called-by: generate_schedule` · applies to Maintenance Schedule · confidence high

The interval between visits is the number of days from start to end divided by the number of visits, which may be fractional. Starting from the start date, each visit adds the interval to the running date (only while the running date is before the end date), moves it off holidays, and keeps at most `no_of_visit` dates. The first visit therefore falls one interval after the start, not on the start date.

**Edge cases**

- The framework helper `add_days` passes the possibly fractional interval as `days` to a `relativedelta` shift. When the running date is held as text, the helper returns a date-only text, so no time of day is carried to the next step. How `relativedelta` treats a fraction of a day is decided by a third-party library.
- The running date keeps its unadjusted value; holiday shifts do not carry into the next visit.

**Open questions**

- The treatment of a fractional number of days inside the third-party `relativedelta` class, whose source is not in the repository.

**Formula**

interval = (end - start, in days) / number of visits; each running date = previous running date + interval

**Evidence** [maintenance_schedule.py L163–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L163-L186) `MaintenanceSchedule.create_schedule_list`; [data.py L297–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L297-L322) `add_to_date`; [data.py L325–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L327) `add_days`

---

<a id="e-support-etc-185"></a>

### E-SUPPORT-ETC-185 · A visit date falling past the end date

`validation` · trigger `called-by: generate_schedule` · applies to Maintenance Schedule · confidence high

After the holiday adjustment, a visit date later than the end date is accepted only if the adjustment did not move it: in that case it is pulled back to the end date. If holidays pushed it past the end date, generation is refused because every day of the range is a holiday for the sales person.

**Refused when**

- Every day between start and end is a holiday for the sales person.

**Evidence** [maintenance_schedule.py L173–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L173-L184) `MaintenanceSchedule.create_schedule_list`

**Tests cited** `TestMaintenanceSchedule.test_schedule_refused_when_every_day_is_a_holiday`

---

<a id="e-support-etc-186"></a>

### E-SUPPORT-ETC-186 · Holiday adjustment of visit dates

`calculation` · trigger `called-by: create_schedule_list` · applies to Maintenance Schedule · confidence high

The holiday list is that of the Employee linked to the sales person (`get_holiday_list_for_employee`: the list of the employee, else the `default_holiday_list` of the employee company, with no error when both are empty), or, when the sales person has no employee, the `default_holiday_list` of the company. All dates of that list count, weekly offs included. A visit date on a holiday moves back one day at a time until a working day; if that goes before the start date, it instead moves forward from the original date until a working day.

**Edge cases**

- With no holiday list at all, no date is moved.
- An installed application may replace the employee holiday list lookup through the `employee_holiday_list` hook.

**Evidence** [maintenance_schedule.py L188–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L188-L208) `MaintenanceSchedule.validate_schedule_date_for_holiday_list`; [employee.py L427–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L446) `get_holiday_list_for_employee`

**Tests cited** `TestMaintenanceSchedule.test_holiday_shift_does_not_move_before_start_date`

---

<a id="e-support-etc-187"></a>

### E-SUPPORT-ETC-187 · Submit requires a generated schedule covering every item

`validation` · trigger `on_submit` · applies to Maintenance Schedule · confidence high

Submission is refused when the schedule table is empty, when an item row that has a serial number text has a schedule row of the same item without one, or when the set of item codes on the schedule rows does not cover the set of item codes on the item rows.

**Refused when**

- No schedule rows exist.
- A serialised item has a schedule row without its serial number; the schedule must be regenerated.
- The number of distinct items on the schedule differs from that on the item rows.
- An item of the item rows has no schedule row.

**Evidence** [maintenance_schedule.py L97–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L97-L101) `MaintenanceSchedule.on_submit`; [maintenance_schedule.py L403–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L403-L416) `MaintenanceSchedule.check_serial_no_added`; [maintenance_schedule.py L381–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L381-L401) `MaintenanceSchedule.validate_schedule`

---

<a id="e-support-etc-188"></a>

### E-SUPPORT-ETC-188 · Serial numbers verified and maintenance expiry written on submit

`state` · trigger `on_submit` · applies to Maintenance Schedule, Serial No · confidence high

For each item row with a serial and batch bundle that lists serial numbers, the serials are validated against the item and the row start date, and then each Serial No record gets its `amc_expiry_date` set to the row end date and is saved without permission checks. Serial numbers typed only in the row text field `serial_no` are neither validated nor stamped.

**Porting notes**

- Saving the serial record runs its own validations, one record at a time.

**Evidence** [maintenance_schedule.py L103–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L103-L112) `MaintenanceSchedule.on_submit`; [maintenance_schedule.py L296–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L296-L300) `MaintenanceSchedule.update_amc_date`

---

<a id="e-support-etc-189"></a>

### E-SUPPORT-ETC-189 · Eligibility of a serial number for a maintenance contract

`validation` · trigger `called-by: on_submit` · applies to Maintenance Schedule · confidence high

Each serial must exist and belong to the row item. It is refused when its warranty expiry date or its existing maintenance contract expiry date is on or after the contract start date, when it is still in a warehouse, or when the contract starts on or before its delivery date. A serial recorded against a different customer only produces a warning.

**Refused when**

- The serial number does not exist.
- The serial number belongs to another item.
- The serial number is under warranty on or after the start date.
- The serial number is under a maintenance contract on or after the start date.
- The serial number is still in stock in a warehouse.
- The start date is not after the delivery date of the serial number.

**Edge cases**

- A serial with no expiry dates, no customer and no delivery record passes.

**Evidence** [maintenance_schedule.py L302–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L302-L354) `MaintenanceSchedule.validate_serial_no`; [maintenance_schedule.py L486–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L486-L502) `validate_serial_no_for_customer`

---

<a id="e-support-etc-190"></a>

### E-SUPPORT-ETC-190 · Delivery date of serial numbers

`calculation` · trigger `called-by: validate_serial_no` · applies to Maintenance Schedule · confidence high

The delivery date of each serial is the latest posting time of a submitted, not cancelled, outward serial and batch bundle of that item for a Delivery Note or Sales Invoice. Serials with none are looked up in non-cancelled Stock Ledger Entries of the item with negative quantity and the same voucher types; the text of each entry is split into serials so that only exact numbers count, and the latest time is kept.

**Porting notes**

- The legacy lookup uses substring matching on a text column and is slow on large ledgers.

**Evidence** [maintenance_schedule.py L356–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L356-L379) `MaintenanceSchedule.get_delivery_dates`; [maintenance_schedule.py L505–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L505-L524) `get_legacy_delivery_dates`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestMaintenanceSchedule.test_amc_start_checked_against_serial_delivery_date`, `TestMaintenanceSchedule.test_start_date_checked_against_delivery_before_bundles`

---

<a id="e-support-etc-191"></a>

### E-SUPPORT-ETC-191 · Calendar events for scheduled visits

`automation` · trigger `on_submit` · applies to Maintenance Schedule, Event, Sales Person · confidence high

On submit, for every item row and every schedule row linked to it, a private Event is created at 10:00:00 on the scheduled date. Its subject and description name the schedule, item code and customer; the schedule is a participant, and the sales person of the item row (not the one on the schedule row) is added as a participant with an e-mail address when one could be resolved. Events are inserted without permission checks, and the schedule status is then set to Submitted.

**Edge cases**

- An item row without a sales person still gets events, without a person participant.

**Evidence** [maintenance_schedule.py L129–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L129-L161) `MaintenanceSchedule.on_submit`; [maintenance_schedule.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L115-L118) `MaintenanceSchedule.on_submit`

---

<a id="e-support-etc-192"></a>

### E-SUPPORT-ETC-192 · Sales person without a user account

`automation` · trigger `on_submit` · applies to Maintenance Schedule, Sales Person · confidence high

The e-mail of a sales person is that of the user of the linked Employee, falling back to the user id. When the employee has no user, the resulting error is caught, the person is listed in an informational message saying events are set to the schedule owner, and submission continues. A sales person with no employee yields no e-mail and no message.

**Edge cases**

- The code does not itself assign the events to the owner; they are simply created without the sales person participant.
- A sales person whose lookup failed is not remembered, so the lookup and the message repeat for each further item row with that person.

**Evidence** [maintenance_schedule.py L114–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L114-L127) `MaintenanceSchedule.on_submit`; [sales_person.py L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L135-L141) `SalesPerson.get_email_id`

---

<a id="e-support-etc-193"></a>

### E-SUPPORT-ETC-193 · Draft status on every draft save

`state` · trigger `on_update` · applies to Maintenance Schedule · confidence high

After a save of the draft, the schedule `status` is written as Draft directly to the database.

**Evidence** [maintenance_schedule.py L293–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L293-L294) `MaintenanceSchedule.on_update`

---

<a id="e-support-etc-194"></a>

### E-SUPPORT-ETC-194 · Cancelling a maintenance schedule

`state` · trigger `on_cancel` · applies to Maintenance Schedule, Serial No, Event · confidence high

Cancelling restores serial maintenance expiry, sets the status to Cancelled and deletes the calendar events in which the schedule is a participant. For each item row with a bundle, each serial gets as `amc_expiry_date` the latest end date it has on another submitted schedule of the same item, or no date when there is none.

**Edge cases**

- Only other schedules whose rows carry a serial bundle are considered; typed serial texts are ignored.

**Evidence** [maintenance_schedule.py L418–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L418-L431) `MaintenanceSchedule.on_cancel`; [maintenance_schedule.py L433–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L433-L455) `MaintenanceSchedule.get_other_amc_expiry_dates`; [transaction_base.py L749–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L749-L767) `delete_events`; [serial_no.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L170-L178) `get_serial_nos_from_sle_list`

**Tests cited** `TestMaintenanceSchedule.test_cancelling_renewal_restores_earlier_amc_date`, `TestMaintenanceSchedule.test_events_should_be_created_and_deleted`

---

<a id="e-support-etc-195"></a>

### E-SUPPORT-ETC-195 · Deleting a maintenance schedule removes its events

`automation` · trigger `on_trash` · applies to Maintenance Schedule, Event · confidence high

Deleting a Maintenance Schedule deletes every Event that lists it as a participant.

**Evidence** [maintenance_schedule.py L457–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L457-L458) `MaintenanceSchedule.on_trash`; [transaction_base.py L749–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L749-L767) `delete_events`

---

<a id="e-support-etc-196"></a>

### E-SUPPORT-ETC-196 · Pending items, dates and row id for the visit dialog

`integration` · trigger `api: get_pending_data (form dialog)` · applies to Maintenance Schedule · confidence high

The method returns one of three things from the schedule rows with completion status Pending. For items, it lists the item name of every item row that has a pending schedule row, one per line. For dates, it lists the scheduled dates of pending rows of the chosen item name, formatted day, month, year. For id, it returns the name of the first pending row of that item whose formatted date equals the chosen one. An unknown request type returns nothing.

**Edge cases**

- Two item rows with the same item name are both listed.
- The date list and the date match are written with differently capitalised month patterns, but the framework formatter turns `mm` into `MM` before formatting, so both give the same text.

**Evidence** [maintenance_schedule.py L460–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L460-L483) `MaintenanceSchedule.get_pending_data`; [data.py L727–742](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L727-L742) `format_date`

---

<a id="e-support-etc-197"></a>

### E-SUPPORT-ETC-197 · Serial numbers of a schedule item for the visit form

`integration` · trigger `api: get_serial_nos_from_schedule` · applies to Maintenance Visit, Maintenance Schedule · confidence high

Given a schedule and an item code, the caller must have read access to that schedule; the serial number text of the first item row with that item is split on line breaks and commas and returned. Without a schedule an empty list is returned.

**Refused when**

- The user lacks read permission on the schedule.

**Edge cases**

- Serial numbers held only in a serial bundle are not returned.

**Evidence** [maintenance_schedule.py L527–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L527-L539) `get_serial_nos_from_schedule`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-support-etc-198"></a>

### E-SUPPORT-ETC-198 · Creating a maintenance visit from a schedule

`integration` · trigger `api: make_maintenance_visit` · applies to Maintenance Schedule, Maintenance Visit · confidence high

A visit is mapped from a submitted schedule: the schedule name becomes `maintenance_schedule`, the visit type is set to Scheduled, and schedule rows become purpose rows with the sales person as `service_person` and the row name as `maintenance_schedule_detail`. When a row id (`s_id`) is given only that row is taken, whatever its status; otherwise rows not Fully Completed are taken, limited to the chosen item name when given. The framework mapper also copies every same-named, non-empty field: from the schedule header to the visit (for example `customer`, `customer_name`, `company`, `customer_address`, `address_display`, `contact_person`, `contact_display`, `contact_mobile`, `contact_email`, `territory` and `customer_group`), and from each schedule row to its purpose row (`item_code`, `item_name` and `serial_no`). Fields marked `no_copy` in the source, such as the schedule `status` and `naming_series`, are not copied. When the caller passes `target_doc`, the schedule is mapped into that visit instead of a new one.

**Conditions**

- The schedule is submitted.

**Refused when**

- The source schedule is not submitted (enforced by the mapper).
- Refused by the framework when the user may not create the Maintenance Visit.
- Refused by the framework when the user may not read the Maintenance Schedule.

**Edge cases**

- The new visit is returned unsaved.
- When an existing visit is the target, non-empty schedule values overwrite its header fields and the new purpose rows are appended after its existing ones, without a duplicate check.
- Fields declared as fetched from a linked record, such as the purpose row `description` from `item_code`, are then filled when empty.

**Evidence** [maintenance_schedule.py L542–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L542-L554) `make_maintenance_visit`; [maintenance_schedule.py L568–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L568-L591) `make_maintenance_visit`; [maintenance_schedule.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L546-L551) `make_maintenance_visit.condition`; [mapper.py L70–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L70-L101) `get_mapped_doc`; [mapper.py L193–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L193-L243) `map_fields`; [mapper.py L246–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L246-L265) `map_fetch_fields`; [mapper.py L268–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L268-L277) `map_child_doc`; [maintenance_visit.json L67–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L67-L115) `<module>`; [maintenance_visit.json L232–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.json#L232-L280) `<module>`; [maintenance_visit_purpose.json L25–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.json#L25-L56) `<module>`; [maintenance_schedule.json L44–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.json#L44-L75) `<module>`

---

<a id="e-support-etc-199"></a>

### E-SUPPORT-ETC-199 · Serial number on mapped visit rows

`defaulting` · trigger `called-by: make_maintenance_visit` · applies to Maintenance Visit · confidence high

When the schedule row refers to an item row that has a serial and batch bundle, the purpose row gets that serial if the bundle holds exactly one serial number, and a blank serial number otherwise. When the schedule row has no such item row or the item row has no bundle, the serial field is not touched by this step, so the non-empty `serial_no` text that the framework mapper copied from the schedule row stays on the visit row.

**Edge cases**

- The copied text may hold several serial numbers, although `serial_no` on the visit row is a link to a single Serial No.

**Evidence** [maintenance_schedule.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L556-L566) `make_maintenance_visit`; [maintenance_schedule.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L556-L566) `make_maintenance_visit.update_serial`; [mapper.py L193–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L193-L243) `map_fields`; [maintenance_schedule_detail.json L81–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule_detail/maintenance_schedule_detail.json#L81-L89) `<module>`; [maintenance_visit_purpose.json L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit_purpose/maintenance_visit_purpose.json#L45-L50) `<module>`

---

<a id="e-support-etc-200"></a>

### E-SUPPORT-ETC-200 · Maintenance visit validation order

`validation` · trigger `validate` · applies to Maintenance Visit · confidence high

A visit is validated in this order: customer detail defaults, serial numbers, schedule linkage, warranty claim ownership, visit date against the contract period, and presence of purpose rows. The first refusal stops the save.

**Evidence** [maintenance_visit.py L173–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L173-L179) `MaintenanceVisit.validate`

---

<a id="e-support-etc-201"></a>

### E-SUPPORT-ETC-201 · Serial numbers on visit rows

`validation` · trigger `validate` · applies to Maintenance Visit · confidence high

Each purpose row with a serial number must name an existing Serial No. A serial that is back in a warehouse is accepted if it was ever delivered to this customer, for instance returned for repair. Otherwise a serial in stock is refused and a serial sold to a different customer produces a warning only. Rows without a serial are skipped.

**Refused when**

- The serial number does not exist.
- The serial number is still in stock and was never delivered to this customer.

**Evidence** [maintenance_visit.py L56–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L56-L67) `MaintenanceVisit.validate_serial_no`; [maintenance_schedule.py L486–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L486-L502) `validate_serial_no_for_customer`

---

<a id="e-support-etc-202"></a>

### E-SUPPORT-ETC-202 · Whether a serial number was delivered to the customer

`calculation` · trigger `called-by: validate_serial_no` · applies to Maintenance Visit · confidence high

Deliveries of the serial are gathered from submitted, not cancelled, outward serial bundle entries and from older Stock Ledger Entries of the item with negative quantity whose serial text contains the exact number; only Delivery Note and Sales Invoice vouchers count. The serial was delivered to the customer when any of those vouchers has that customer.

**Evidence** [maintenance_visit.py L352–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L352-L356) `was_delivered_to`; [maintenance_visit.py L359–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L359-L364) `has_delivery_to`; [maintenance_visit.py L367–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L367-L379) `get_bundle_deliveries`; [maintenance_visit.py L382–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L382-L395) `get_legacy_deliveries`

---

<a id="e-support-etc-203"></a>

### E-SUPPORT-ETC-203 · A visit needs purpose rows

`validation` · trigger `validate` · applies to Maintenance Visit · confidence high

A Maintenance Visit with an empty `purposes` table cannot be saved.

**Refused when**

- The purpose table is empty.

**Evidence** [maintenance_visit.py L69–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L69-L71) `MaintenanceVisit.validate_purpose_table`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-204"></a>

### E-SUPPORT-ETC-204 · Which schedule rows a visit refers to

`data-model` · trigger `called-by: validation and schedule status updates` · applies to Maintenance Visit · confidence high

A visit that has a header `maintenance_schedule_detail` refers to that single schedule row. Otherwise it refers to all non-empty `maintenance_schedule_detail` values of its purpose rows. A visit with neither has no schedule linkage checks or updates.

**Evidence** [maintenance_visit.py L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L73-L80) `MaintenanceVisit.get_schedule_details`; [maintenance_visit.py L98–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L98-L102) `MaintenanceVisit.validate_schedule_details`

---

<a id="e-support-etc-205"></a>

### E-SUPPORT-ETC-205 · Scheduled visit must match its schedule

`validation` · trigger `validate` · applies to Maintenance Visit · confidence high

When the visit refers to schedule rows, the schedule named in `maintenance_schedule` must exist and be submitted, and its customer and company must equal those of the visit.

**Refused when**

- No submitted maintenance schedule is selected.
- The customer differs from that of the schedule.
- The company differs from that of the schedule.

**Evidence** [maintenance_visit.py L98–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L98-L102) `MaintenanceVisit.validate_schedule_details`; [maintenance_visit.py L104–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L104-L124) `MaintenanceVisit.validate_schedule_customer`

---

<a id="e-support-etc-206"></a>

### E-SUPPORT-ETC-206 · Schedule rows and items of a visit must belong to the schedule

`validation` · trigger `validate` · applies to Maintenance Visit · confidence high

Every referenced schedule row must be a row of the chosen schedule, and the item of each purpose row must equal the item of its schedule row (the header schedule row, when set, applies to every purpose row). Purpose rows without a schedule row are not compared.

**Refused when**

- A referenced schedule row does not belong to the schedule.
- The item of a purpose row differs from the item of its schedule row.

**Evidence** [maintenance_visit.py L149–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L149-L171) `MaintenanceVisit.validate_schedule_rows`

---

<a id="e-support-etc-207"></a>

### E-SUPPORT-ETC-207 · Warranty claims on a visit must belong to the customer and company

`validation` · trigger `validate` · applies to Maintenance Visit, Warranty Claim · confidence high

All Warranty Claims referenced by purpose rows must have the same customer and company as the visit. The claim status is not checked here.

**Refused when**

- A referenced warranty claim belongs to another customer or company.

**Evidence** [maintenance_visit.py L126–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L126-L147) `MaintenanceVisit.validate_warranty_claims`

---

<a id="e-support-etc-208"></a>

### E-SUPPORT-ETC-208 · Visit date within the contract period

`validation` · trigger `validate` · applies to Maintenance Visit · confidence high

For each referenced schedule row that is linked to a schedule item row, the visit date (`mntc_date`) must lie between that item row start date and end date, both inclusive.

**Refused when**

- The visit date is before the start date or after the end date of the schedule item.

**Evidence** [maintenance_visit.py L82–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L82-L96) `MaintenanceVisit.validate_maintenance_date`

---

<a id="e-support-etc-209"></a>

### E-SUPPORT-ETC-209 · Submitting a maintenance visit

`state` · trigger `on_submit` · applies to Maintenance Visit · confidence high

Submission updates the linked warranty claims from this visit, sets the visit status to Submitted, and then refreshes the completion status of the referenced schedule rows.

**Evidence** [maintenance_visit.py L332–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L332-L335) `MaintenanceVisit.on_submit`

---

<a id="e-support-etc-210"></a>

### E-SUPPORT-ETC-210 · Cancelling a maintenance visit

`state` · trigger `on_cancel` · applies to Maintenance Visit · confidence high

Cancellation first applies the latest-visit guard for warranty claims (which also rolls the claim back), then sets the visit status to Cancelled and recomputes the referenced schedule rows.

**Evidence** [maintenance_visit.py L337–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L337-L340) `MaintenanceVisit.on_cancel`

---

<a id="e-support-etc-211"></a>

### E-SUPPORT-ETC-211 · Schedule row completion status and actual date

`state` · trigger `on_submit, on_cancel of a visit` · applies to Maintenance Visit, Maintenance Schedule · confidence high

For each referenced schedule row, the submitted visits that refer to it are read. The newest Fully Completed one decides; if there is none, the newest submitted visit of any status. The row takes its completion status and visit date as `completion_status` and `actual_date`; with no visit the row returns to Pending with no actual date. The values are written directly to the row.

**Steps**

1. Submitted visits are matched by the header schedule row or a purpose row schedule row.
2. They are ordered by visit date, then creation time, both newest first, and locked for update.
3. A header schedule row overrides the purpose row value.

**Porting notes**

- The row lock is there so that concurrent cancellations see each other.

**Evidence** [maintenance_visit.py L181–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L181-L198) `MaintenanceVisit.update_status_and_actual_date`; [maintenance_visit.py L200–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L200-L228) `MaintenanceVisit.get_submitted_schedule_visits`

**Tests cited** `TestMaintenanceVisit.test_schedule_row_keeps_status_of_its_completing_visit`

---

<a id="e-support-etc-212"></a>

### E-SUPPORT-ETC-212 · Warranty claim updated when a visit is submitted

`state` · trigger `on_submit` · applies to Maintenance Visit, Warranty Claim · confidence high

This applies only to visits without a maintenance schedule. For every purpose row referring to a Warranty Claim, the claim gets the visit date as resolution date, the user of the row service person as resolver, the row work done as resolution details, and status Closed for a Fully Completed visit, Work In Progress for Partially Completed, otherwise Open. The claim is written directly, without its validations.

**Edge cases**

- The resolver is empty when there is no sales person, employee or user.

**Evidence** [maintenance_visit.py L230–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L230-L240) `MaintenanceVisit.update_customer_issue`; [maintenance_visit.py L272–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L272-L282) `MaintenanceVisit.update_customer_issue`; [maintenance_visit.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L16-L16) `<module>`; [maintenance_visit.py L346–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L346-L349) `get_user_of_sales_person`

---

<a id="e-support-etc-213"></a>

### E-SUPPORT-ETC-213 · A later partial visit does not reopen a completed claim

`state` · trigger `on_submit, on_cancel of a visit` · applies to Maintenance Visit, Warranty Claim · confidence high

When the visit being submitted or cancelled is not Fully Completed and another submitted Fully Completed visit exists for the same claim, the claim is left unchanged.

**Evidence** [maintenance_visit.py L284–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L284-L305) `MaintenanceVisit.is_superseded_by_completed_visit`; [maintenance_visit.py L233–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L233-L235) `MaintenanceVisit.update_customer_issue`

**Tests cited** `TestMaintenanceVisit.test_cancelling_partial_visit_keeps_claim_closed_by_full_visit`

---

<a id="e-support-etc-214"></a>

### E-SUPPORT-ETC-214 · Warranty claim rolled back when a visit is cancelled

`state` · trigger `on_cancel` · applies to Maintenance Visit, Warranty Claim · confidence high

On cancellation of a visit without a schedule, each referenced claim takes its resolution from one other submitted visit for it, chosen by the highest document name rather than by visit date: its date, service person, work done and the status mapped from its completion, defaulting to Open. With no other visit the claim returns to Open with date, resolver and details cleared.

**Edge cases**

- Choosing by document name can differ from the latest visit date when naming series or amendments break the order.

**Evidence** [maintenance_visit.py L241–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L241-L282) `MaintenanceVisit.update_customer_issue`

---

<a id="e-support-etc-215"></a>

### E-SUPPORT-ETC-215 · Only the latest warranty visit may be cancelled

`validation` · trigger `on_cancel` · applies to Maintenance Visit, Warranty Claim · confidence high

For the warranty claim referenced by the visit (the last such purpose row if several), cancellation is refused when another submitted visit for that claim has a later visit date, or the same date and a later time. Otherwise the claim is rolled back. Visits referring to no warranty claim are cancelled without this check and no claim is touched.

**Refused when**

- A later submitted visit exists for the same warranty claim and must be cancelled first; the visit names are listed.
- The cancellation is aborted by the same refusal; a further unconditional raise after it is never reached.

**Edge cases**

- Only one claim of the visit is checked and, because the rollback runs only when a claim row exists, it then covers all claim rows.
- A comparison of an empty visit time never counts as later.
- The later-visit check also runs for visits linked to a maintenance schedule that carry a warranty claim row, although the rollback itself does nothing for them.

**Evidence** [maintenance_visit.py L307–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.py#L307-L330) `MaintenanceVisit.check_if_last_visit`

---

<a id="e-support-etc-216"></a>

### E-SUPPORT-ETC-216 · Communication medium time slots must be forward

`validation` · trigger `validate` · applies to Communication Medium · confidence high

Every time slot row of a Communication Medium must have a `to_time` strictly later than its `from_time`. Overnight coverage has to be split into one slot per day.

**Refused when**

- A slot row ends at or before its start time; the row number is named.

**Edge cases**

- Overlaps between slots are not checked.

**Evidence** [communication_medium.py L32–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.py#L32-L33) `CommunicationMedium.validate`; [communication_medium.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/communication/doctype/communication_medium/communication_medium.py#L35-L42) `CommunicationMedium.validate_timeslots`

**Tests cited** `TestCommunicationMedium.test_reversed_timeslot_is_refused`

---

<a id="e-support-etc-217"></a>

### E-SUPPORT-ETC-217 · Quality action status from its resolutions

`state` · trigger `validate` · applies to Quality Action · confidence high

On each save the status of a Quality Action is Completed only when it has at least one resolution row and every row has status Completed; otherwise it is Open. A status set by the user is overwritten.

**Evidence** [quality_action.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_action/quality_action.py#L31-L33) `QualityAction.validate`

**Tests cited** `TestQualityAction.test_action_without_resolutions_is_open`

---

<a id="e-support-etc-218"></a>

### E-SUPPORT-ETC-218 · Feedback parameters copied from the template

`defaulting` · trigger `api: set_parameters (template change); called-by: validate` · applies to Quality Feedback, Quality Feedback Template · confidence high

When a template is set, the parameter rows of a Quality Feedback are replaced by one row per parameter of the template, carrying only the parameter name. Without a template nothing happens. On save this runs only when the feedback has no parameter rows.

**Evidence** [quality_feedback.py L29–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L29-L36) `QualityFeedback.set_parameters`; [quality_feedback.py L43–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L43-L44) `QualityFeedback.validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-219"></a>

### E-SUPPORT-ETC-219 · Default subject of quality feedback

`defaulting` · trigger `validate` · applies to Quality Feedback · confidence high

A feedback saved without a `document_name` is attributed to the current session user, with `document_type` User.

**Edge cases**

- A feedback saved with `document_type` Customer but no name is silently changed to the session user.

**Evidence** [quality_feedback.py L38–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L38-L41) `QualityFeedback.validate`

---

<a id="e-support-etc-220"></a>

### E-SUPPORT-ETC-220 · Feedback rows must belong to the template

`validation` · trigger `validate` · applies to Quality Feedback, Quality Feedback Template · confidence high

When a feedback already has parameter rows, rows are checked against the parameters of the chosen template. All rows are checked when the template changed (including a new record); otherwise only new rows and rows whose parameter changed, so rows kept from before stay valid even if the template was later edited.

**Refused when**

- A checked row has a parameter that is not part of the template.

**Evidence** [quality_feedback.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L43-L46) `QualityFeedback.validate`; [quality_feedback.py L48–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L48-L60) `QualityFeedback.validate_parameters`; [quality_feedback.py L62–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback/quality_feedback.py#L62-L67) `QualityFeedback.get_parameters_to_validate`

**Tests cited** `TestQualityFeedback.test_parameters_follow_unchanged_template`

---

<a id="e-support-etc-221"></a>

### E-SUPPORT-ETC-221 · No duplicate parameters in a feedback template

`validation` · trigger `validate` · applies to Quality Feedback Template · confidence high

A Quality Feedback Template may list each parameter only once.

**Refused when**

- A parameter is added a second time; the row number is named.

**Evidence** [quality_feedback_template.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_feedback_template/quality_feedback_template.py#L26-L33) `QualityFeedbackTemplate.validate`

---

<a id="e-support-etc-222"></a>

### E-SUPPORT-ETC-222 · A procedure with child procedures is a group and cannot adopt another parent’s child

`validation` · trigger `before_save` · applies to Quality Procedure · confidence high

Before a Quality Procedure is saved, any process row that links a child procedure sets `is_group` to 1. A child that already has a different parent is refused. Saving also skips the standard nested-set parent check (`validate_nsm_parent` does nothing), because the parent is turned into a group after saving.

**Refused when**

- A linked child procedure already has another parent procedure.

**Edge cases**

- The group flag is not cleared when the last child is removed.

**Evidence** [quality_procedure.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L36-L37) `QualityProcedure.before_save`; [quality_procedure.py L59–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L59-L73) `QualityProcedure.check_for_incorrect_child`; [quality_procedure.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L39-L41) `QualityProcedure.validate_nsm_parent`

---

<a id="e-support-etc-223"></a>

### E-SUPPORT-ETC-223 · Parent and child lists kept in step after saving a procedure

`automation` · trigger `on_update` · applies to Quality Procedure · confidence high

After the tree positions are updated, four synchronisations run. Linked children without a parent get this procedure as parent. Children removed from the process rows that still name this procedure as parent have the parent cleared. If this procedure has a parent whose rows do not list it, a row is appended to the parent with this name as procedure and description. If the parent changed, the rows naming this procedure are removed from the old parent.

**Porting notes**

- Each change saves another procedure, which re-runs these synchronisations on it; the code relies on the lists matching to stop the chain.

**Evidence** [quality_procedure.py L43–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L43-L48) `QualityProcedure.on_update`; [quality_procedure.py L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L75-L83) `QualityProcedure.set_parent`; [quality_procedure.py L85–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L85-L103) `QualityProcedure.remove_parent_from_old_child`; [quality_procedure.py L111–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L111-L118) `QualityProcedure.add_child_to_parent`; [quality_procedure.py L120–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L120-L130) `QualityProcedure.remove_child_from_old_parent`

---

<a id="e-support-etc-224"></a>

### E-SUPPORT-ETC-224 · Changing the parent of a child procedure

`state` · trigger `called-by: set_parent, remove_parent_from_old_child` · applies to Quality Procedure · confidence high

The parent of another procedure is changed by loading and saving it, and the tree positions (`lft`, `rgt`) of the current procedure are then read again from the database so that its own later writes are not stale.

**Evidence** [quality_procedure.py L105–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L105-L109) `QualityProcedure.set_parent_of_child`

---

<a id="e-support-etc-225"></a>

### E-SUPPORT-ETC-225 · Deleting a quality procedure

`automation` · trigger `on_trash` · applies to Quality Procedure · confidence high

Deleting a procedure first blanks the procedure link in every process row that refers to it, then removes it from the tree, allowing a root node to be deleted.

**Evidence** [quality_procedure.py L50–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L50-L57) `QualityProcedure.on_trash`

---

<a id="e-support-etc-226"></a>

### E-SUPPORT-ETC-226 · Children shown in the procedure tree

`integration` · trigger `api: get_children (tree view)` · applies to Quality Procedure · confidence high

For a named node the caller must have read permission on that procedure, and the linked child procedures are returned in the order of its process rows, each expandable when it is a group. For the root (no parent, or the root label All Quality Procedures) the procedures without a parent that the user may list are returned in name order.

**Refused when**

- The user may not read the parent procedure.

**Evidence** [quality_procedure.py L133–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L133-L156) `get_children`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-227"></a>

### E-SUPPORT-ETC-227 · Adding a procedure from the tree

`integration` · trigger `api: add_node (POST only)` · applies to Quality Procedure · confidence high

The tree form arguments are converted to document values; the root label All Quality Procedures means no parent; the new record is inserted with the normal permission checks.

**Evidence** [quality_procedure.py L159–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_procedure/quality_procedure.py#L159-L169) `add_node`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-support-etc-228"></a>

### E-SUPPORT-ETC-228 · Review rows copied from the goal

`defaulting` · trigger `validate` · applies to Quality Review, Quality Goal · confidence high

A Quality Review saved without review rows receives one row per objective of its goal, with the objective, target, unit of measure and status Open.

**Evidence** [quality_review.py L32–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L32-L34) `QualityReview.validate`; [quality_review.py L40–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L40-L42) `QualityReview.set_objectives`

---

<a id="e-support-etc-229"></a>

### E-SUPPORT-ETC-229 · Review rows must belong to the goal

`validation` · trigger `validate` · applies to Quality Review, Quality Goal · confidence high

When a review already has rows, their objectives must be objectives of the chosen goal. All rows are checked when the goal changed (including a new record); otherwise only new rows and rows whose objective changed.

**Refused when**

- A checked row names an objective that the goal does not have.

**Evidence** [quality_review.py L35–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L35-L36) `QualityReview.validate`; [quality_review.py L44–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L44-L56) `QualityReview.validate_objectives`; [quality_review.py L58–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L58-L63) `QualityReview.get_reviews_to_validate`

---

<a id="e-support-etc-230"></a>

### E-SUPPORT-ETC-230 · Quality review status from its rows

`state` · trigger `validate` · applies to Quality Review · confidence high

The review is Open when it has no rows or any row is neither Passed nor Failed. Otherwise it is Failed if any row is Failed, else Passed.

**Evidence** [quality_review.py L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L38-L38) `QualityReview.validate`; [quality_review.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L65-L72) `QualityReview.set_status`

---

<a id="e-support-etc-231"></a>

### E-SUPPORT-ETC-231 · Daily creation of due quality reviews

`automation` · trigger `scheduler:daily (maintenance queue)` · applies to Quality Goal, Quality Review · confidence high

A daily job looks at every Quality Goal. Daily goals are always due; Weekly goals when their `weekday` equals today; Monthly goals on their review day of the month; Quarterly goals on their review day in January, April, July and October only. Other frequencies never create a review. Each due goal gets a review dated today.

**Edge cases**

- A run missed on the due day is not caught up.

**Evidence** [quality_review.py L75–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L75-L91) `review`; [quality_review.py L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L108-L112) `get_quarter`; [hooks.py L583–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L583-L583) `<module>`

**Tests cited** `TestQualityGoal.test_quarterly_goal_reviewed_on_its_date`, `TestQualityGoal.test_month_end_and_sunday_goals_reviewed`

---

<a id="e-support-etc-232"></a>

### E-SUPPORT-ETC-232 · Review day of the month

`calculation` · trigger `called-by: review` · applies to Quality Goal · confidence high

The review day is the goal day number, limited to the last day of the current month, so that a goal set on the 30th falls on the last day of February. A goal is due when that number equals the day of today.

**Edge cases**

- An empty day number reads as zero and is never due.

**Evidence** [quality_review.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L94-L95) `is_review_date`

---

<a id="e-support-etc-233"></a>

### E-SUPPORT-ETC-233 · One review per goal and date

`automation` · trigger `called-by: review` · applies to Quality Review · confidence high

No review is created when one already exists for the goal with today as date; otherwise it is inserted without permission checks, and the validation then fills its rows and status.

**Evidence** [quality_review.py L98–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L98-L105) `create_review`; [quality_review.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/doctype/quality_review/quality_review.py#L32-L38) `QualityReview.validate`

**Tests cited** `TestQualityReview.test_review_job_runs_once_a_day`

---

<a id="e-support-etc-234"></a>

### E-SUPPORT-ETC-234 · Review report of quality actions

`report` · trigger `report: Review` · applies to Quality Action, Quality Review · confidence high

The report lists the Quality Actions that are linked to a review, restricted to what the user may list. Columns are the action name, its corrective or preventive type, the review, the date and the status. It takes no filters and computes nothing.

**Evidence** [review.py L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/report/review/review.py#L5-L6) `execute`; [review.py L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/report/review/review.py#L9-L28) `get_columns`; [review.py L31–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/quality_management/report/review/review.py#L31-L36) `get_data`

---

<a id="e-support-etc-235"></a>

### E-SUPPORT-ETC-235 · Issue defaults on validate

`defaulting` · trigger `validate` · applies to Issue · confidence high

On each save an Issue without `raised_by` takes the current session user. A new issue saved from a web form always takes the session user, overriding any submitted value. The lead, contact, customer and company are then derived from that address, and the opening time is filled.

**Evidence** [issue.py L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L85-L91) `Issue.validate`

---

<a id="e-support-etc-236"></a>

### E-SUPPORT-ETC-236 · Portal and web form users cannot set customer or status

`permission` · trigger `validate` · applies to Issue · confidence high

When the saver is a website user or the save comes from a web form, the customer and status are restored to the saved values; on a new issue the customer is cleared and the status becomes Open. This holds even though web forms save without permission checks.

**Evidence** [issue.py L81–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L81-L83) `Issue.validate`; [issue.py L109–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L109-L113) `Issue.restore_staff_only_fields`

---

<a id="e-support-etc-237"></a>

### E-SUPPORT-ETC-237 · Lead, contact, customer and company derived from the sender

`defaulting` · trigger `validate` · applies to Issue, Lead, Contact · confidence high

The address part of `raised_by` is used, and nothing is derived when it is empty. An empty `lead` takes the Lead with that e-mail. Only when both `contact` and `customer` are empty is the contact looked up through the Contact e-mail rows, and a found contact then supplies its linked customer. An empty `company` takes the company of the lead, or else the default company.

**Edge cases**

- When either `contact` or `customer` is already set, neither of the two is looked up or changed; an Issue with a contact but no customer keeps an empty customer.

**Evidence** [issue.py L126–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L126-L146) `Issue.set_lead_contact`; [issue.py L87–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L87-L90) `Issue.validate`

---

<a id="e-support-etc-238"></a>

### E-SUPPORT-ETC-238 · Opening time of an issue

`defaulting` · trigger `validate` · applies to Issue · confidence high

An empty `opening_time` is set to the time of day at which the issue was created.

**Evidence** [issue.py L115–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L115-L117) `Issue.set_opening_time`

---

<a id="e-support-etc-239"></a>

### E-SUPPORT-ETC-239 · Resolution metrics for issues without an agreement

`state` · trigger `before_save` · applies to Issue · confidence high

When an issue has no service level agreement after the agreement hook has run, the status change handling of the agreement module still runs, with resolution tracking on, no hold statuses and Resolved and Closed as the fulfilment statuses.

**Evidence** [issue.py L93–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L93-L96) `Issue.before_save`; [issue.py L119–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L119-L124) `Issue.record_resolution_metrics`; [issue.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L29-L29) `<module>`

---

<a id="e-support-etc-240"></a>

### E-SUPPORT-ETC-240 · First communication for a portal issue

`automation` · trigger `validate, on_update` · applies to Issue, Communication · confidence high

A new issue flagged as created through the customer portal gets, after saving, a received e-mail Communication on its timeline with the issue subject, its `raised_by` as sender and its description as content, marked Linked and saved without permission or mandatory checks.

**Evidence** [issue.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L78-L79) `Issue.validate`; [issue.py L98–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L98-L102) `Issue.on_update`; [issue.py L148–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L148-L166) `Issue.create_communication`

---

<a id="e-support-etc-241"></a>

### E-SUPPORT-ETC-241 · Resolving or closing an issue closes its assignments

`automation` · trigger `on_change` · applies to Issue, ToDo · confidence high

When the status changes to Resolved or Closed, all assignments of the issue are closed without permission checks. It runs after the update hooks so that assignment rules cannot reopen them.

**Evidence** [issue.py L104–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L104-L107) `Issue.on_change`

---

<a id="e-support-etc-242"></a>

### E-SUPPORT-ETC-242 · Which messages count as the timeline of an issue

`data-model` · trigger `called-by: split_issue` · applies to Issue, Communication · confidence high

The timeline consists of Communications that reference the issue and Communications joined to it only by a Communication Link row. When a split point is given, only those whose communication date and name, compared as a pair, are at or after it are selected, so that messages of the same second are separated deterministically.

**Edge cases**

- Without a split point name, everything with a date at or after the given one is selected; without a date, everything.

**Evidence** [issue.py L168–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L168-L212) `Issue.get_timeline_communications`; [issue.py L182–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L182-L185) `Issue.get_timeline_communications.at_or_after`

---
