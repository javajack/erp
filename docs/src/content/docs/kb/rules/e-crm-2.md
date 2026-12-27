---
title: "E-CRM: rules 121 to 240"
description: "Rule catalogue for CRM, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [CRM](/kb/setup-crm/e-crm/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-crm-121"></a>

### E-CRM-121 · Confirmation e-mail after verification

`integration` · trigger `on_update (email just verified)` · applies to Appointment · confidence high

When a portal booking is verified, the customer receives the template `appointment_confirmed` showing the formatted scheduled time; the mail is linked to the appointment record.

**Evidence** [appointment.py L231–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L231-L238) `Appointment.send_appointment_confirmed_email`

---

<a id="e-crm-122"></a>

### E-CRM-122 · Verification link and key storage

`integration` · trigger `called-by: send_confirmation_email` · applies to Appointment · confidence high

A random key is generated; only its SHA-256 hash is stored in `verification_token` (without touching the modification time) and the raw key appears only in the link to the page `/book_appointment/verify`. The link is built from the configured site address, not from request headers.

**Evidence** [appointment.py L436–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L436-L438) `Appointment._get_verify_url`; [appointment.py L440–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L440-L444) `Appointment.generate_verification_key`

---

<a id="e-crm-123"></a>

### E-CRM-123 · Verification page outcomes

`integration` · trigger `api: /book_appointment/verify page` · applies to Appointment · confidence high

Opening the verification link finds the appointment by the hash of the key; no key or no match shows failure. A Closed appointment reports that it was closed; an Open one reports that it is already verified. Otherwise it fails when now is later than creation plus the link expiry minutes, or when the appointment time has passed. Else the appointment is verified; a validation error from saving is shown as the page message and the change is not committed.

**Edge cases**

- An expiry setting of 0 makes every unverified link count as expired immediately on this page.

**Evidence** [index.py L9–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/verify/index.py#L9-L58) `get_context`; [appointment.py L440–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L440-L444) `Appointment.generate_verification_key`

---

<a id="e-crm-124"></a>

### E-CRM-124 · Verifying a portal booking opens the appointment

`state` · trigger `api: /book_appointment/verify page` · applies to Appointment · confidence high

A successful verification sets `email_verified` and status Open and saves ignoring permissions, which re-runs the status and capacity validations and then links the party, assigns an agent, creates the event and sends the confirmation mail. The linking, assignment and event step is described in [E-CRM-125](/kb/rules/e-crm-2/#e-crm-125), and the confirmation mail in [E-CRM-121](/kb/rules/e-crm-2/#e-crm-121).

**Evidence** [index.py L60–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/verify/index.py#L60-L65) `verify_appointment`; [appointment.py L197–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L197-L208) `Appointment.on_update`

---

<a id="e-crm-125"></a>

### E-CRM-125 · Materialising and maintaining the appointment on update

`automation` · trigger `on_update` · applies to Appointment · confidence high

This step does nothing while the framework reports the record as new, or for a portal booking whose e-mail is not verified. The record is no longer marked as new once its row is inserted, so the step also runs during the update hooks of an insert. When there is no `calendar_event` yet, the party is linked, an agent is assigned and the event is created. In all these cases the event time is then synchronised and the agent reconsidered if the time changed.

**Evidence** [appointment.py L249–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L249-L260) `Appointment.link_auto_assign_and_create_calendar_event`; [document.py L2956–2956](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2956-L2956) `<module>`

---

<a id="e-crm-126"></a>

### E-CRM-126 · Reassign the agent when rescheduling into a conflict

`automation` · trigger `on_update` · applies to Appointment · confidence high

Only when `scheduled_time` changed and the appointment already has assignees: if none of the assignees is busy at the new time nothing happens. Otherwise, if a free agent exists, all current assignments are cleared (ignoring permissions) and the free agent is assigned. If no agent is free the current assignment is left in place.

**Evidence** [appointment.py L262–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L262-L277) `Appointment.reassign_if_agent_busy`

---

<a id="e-crm-127"></a>

### E-CRM-127 · Calendar event follows a reschedule

`automation` · trigger `on_update` · applies to Appointment, Event · confidence high

When the appointment has a calendar event and `scheduled_time` changed, the event `starts_on` is set to the new time and the event saved ignoring permissions.

**Evidence** [appointment.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L279-L285) `Appointment.sync_calendar_event`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-128"></a>

### E-CRM-128 · Closing or reopening the event and to-dos

`state` · trigger `on_update (status changed)` · applies to Appointment, Event, ToDo · confidence high

For a status change to anything other than Unverified, the target status is Closed when the appointment is Closed and Open otherwise. The linked Event takes that status. To-dos of the appointment are moved only between Open and Closed (those currently in the opposite status); Cancelled to-dos are never touched.

**Edge cases**

- A staff-created appointment saved directly as Closed gets an Open event and Open assignment. Its nested save replaces the stored snapshot, so the status appears unchanged afterwards and they appear not to be closed by the insert.

**Evidence** [appointment.py L287–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L287-L304) `Appointment.update_event_and_assignments_status`; [appointment.py L412–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L412-L425) `Appointment.create_calendar_event`; [appointment.py L200–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L200-L211) `Appointment.on_update`

---

<a id="e-crm-129"></a>

### E-CRM-129 · Linking an appointment to a customer or lead

`defaulting` · trigger `before_insert (staff) or on_update (first materialisation)` · applies to Appointment, Customer, Lead · confidence high

If `party` is empty, the system searches for a Customer by the customer e-mail; `appointment_with` becomes Customer if one is found and Lead otherwise, and `party` is the customer or, failing that, a Lead found by the same e-mail. If still no party exists a Lead is created. A party already chosen is kept unchanged. When the search runs, it also overwrites any `appointment_with` the user had chosen without a party.

**Edge cases**

- A party that was typed in without `appointment_with` is left as entered.

**Evidence** [appointment.py L306–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L306-L312) `Appointment.link_customer_lead`

---

<a id="e-crm-130"></a>

### E-CRM-130 · Finding a party by e-mail

`defaulting` · trigger `called-by: link_customer_lead` · applies to Appointment, Customer, Lead, Contact · confidence high

For a party type, the first record whose `email_id` equals the appointment `customer_email` is taken. If none, the contacts owning that address (Contact Email rows of Contact) are collected and the first Dynamic Link from those contacts to the party type gives the party; with no contact or link there is no match. No ordering is specified beyond the framework default.

**Evidence** [appointment.py L314–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L314-L316) `Appointment.find_party_by_email`; [appointment.py L318–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L318-L333) `Appointment.find_party_by_contact_email`

---

<a id="e-crm-131"></a>

### E-CRM-131 · Creating a lead from an appointment

`automation` · trigger `called-by: link_customer_lead` · applies to Appointment, Lead · confidence high

When there is no party, a Lead is inserted ignoring permissions with `lead_name` from the customer name, `email_id` from the e-mail and `phone` from the phone number. If `customer_details` is filled it is added as an HTML-escaped note with the current user and time. The new lead becomes the appointment party. The lead goes through its normal insert rules, so an error there stops the appointment save.

**Evidence** [appointment.py L335–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L335-L359) `Appointment.create_lead_and_link`

---

<a id="e-crm-132"></a>

### E-CRM-132 · Assignees are read from the database

`data-model` · trigger `called-by: auto_assign, reassign_if_agent_busy, get_event_participants` · applies to Appointment · confidence high

The users an appointment is assigned to are read from the stored `_assign` list of the record, not from the in-memory document; an empty value means no assignees.

**Evidence** [appointment.py L361–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L361-L365) `Appointment.get_assigned_agents`

---

<a id="e-crm-133"></a>

### E-CRM-133 · Automatic assignment only when unassigned

`automation` · trigger `after_insert / on_update` · applies to Appointment · confidence high

If the appointment already has any assignee nothing happens. Otherwise a free agent for the scheduled time is chosen, excluding this appointment from the busy calculation, and assigned; if none is free the appointment stays unassigned.

**Evidence** [appointment.py L367–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L367-L372) `Appointment.auto_assign`

---

<a id="e-crm-134"></a>

### E-CRM-134 · Choosing the agent

`calculation` · trigger `called-by: auto_assign, reassign_if_agent_busy` · applies to Appointment · confidence high

The preferred agent is the assignee of the latest opportunity of the party, if that user is not busy. Otherwise the agents are taken from least to most loaded on the date of the appointment and the first one not busy is returned; none if all are busy. The opportunity preference applies only when the party is an existing Lead and the user may read Opportunity ([E-CRM-135](/kb/rules/e-crm-2/#e-crm-135)); otherwise the workload order is used directly.

**Edge cases**

- The preferred assignee need not be in the configured agent list.

**Evidence** [appointment.py L374–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L374-L381) `Appointment.get_free_agent`; [appointment.py L383–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L383-L397) `Appointment.get_assignee_from_latest_opportunity`

---

<a id="e-crm-135"></a>

### E-CRM-135 · Assignee of the latest opportunity

`defaulting` · trigger `called-by: get_free_agent` · applies to Appointment, Opportunity · confidence medium

This applies only when the party is an existing Lead and the current user may read Opportunity (the listing is permission filtered). The most recently created opportunity with that `party_name` is read and its first assignee returned; with no opportunity or assignee nothing is returned.

**Edge cases**

- Customer parties never get a preferred agent. A Guest verifying a booking normally lacks read permission, so no preference applies.

**Open questions**

- Guest permissions on Opportunity are configuration dependent.

**Evidence** [appointment.py L383–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L383-L397) `Appointment.get_assignee_from_latest_opportunity`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-136"></a>

### E-CRM-136 · Assigning an agent

`automation` · trigger `called-by: auto_assign, reassign_if_agent_busy` · applies to Appointment · confidence high

If the chosen agent has no permission on the appointment, the record is shared with them first. The assignment is then added ignoring permissions, since the acting user may be a Guest verifying a portal booking.

**Evidence** [appointment.py L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L399-L406) `Appointment.assign_agent`

---

<a id="e-crm-137"></a>

### E-CRM-137 · Calendar event creation

`automation` · trigger `after_insert / on_update` · applies to Appointment, Event · confidence high

If no event is linked yet, a public Open Event is inserted ignoring permissions with a subject naming the customer, starting at `scheduled_time`, with `send_reminder` taken from the settings `email_reminders` and with the participants of the appointment. Its name is stored in `calendar_event` (and flagged as system created) and the appointment is saved again ignoring permissions.

**Settings**

- Appointment Booking Settings `email_reminders`.

**Porting notes**

- The nested save re-runs validation and update hooks of the appointment.

**Evidence** [appointment.py L408–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L408-L425) `Appointment.create_calendar_event`

---

<a id="e-crm-138"></a>

### E-CRM-138 · Event participants

`defaulting` · trigger `called-by: create_calendar_event` · applies to Appointment, Event · confidence high

The event participants are the appointment party (with `appointment_with` as its type) and, for every assigned user who is linked to an Employee through `user_id`, that employee. Users without an employee record are omitted.

**Evidence** [appointment.py L427–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L427-L434) `Appointment.get_event_participants`; [appointment.py L568–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L568-L570) `_get_employee_from_user`

---

<a id="e-crm-139"></a>

### E-CRM-139 · Link expiry and duration settings are integers

`data-model` · trigger `called-by: appointment checks and the verification mail` · applies to Appointment Booking Settings · confidence high

The verification link expiry window in minutes is `verification_link_expiry_duration` and the appointment duration in minutes is `appointment_duration`, both read from the cached booking settings and coerced to integers, so a missing value is 0.

**Evidence** [appointment.py L462–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L462-L464) `get_verification_link_expiry`; [appointment.py L564–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L564-L565) `_get_appointment_duration`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-140"></a>

### E-CRM-140 · Expired unverified appointments are closed or deleted

`automation` · trigger `scheduler: hourly_maintenance` · applies to Appointment · confidence high

The job does nothing when the link expiry setting is 0. Otherwise it selects appointments with status Unverified created before now minus the expiry minutes. The setting `action_for_expired_unverified_appointments` defaults to Mark as Closed, which writes status Closed directly to all of them without running document hooks; Delete Permanently deletes each one ignoring permissions; any other value does nothing.

**Settings**

- Appointment Booking Settings `action_for_expired_unverified_appointments`.

**Evidence** [appointment.py L492–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L492-L506) `handle_expired_unverified_appointments`; [hooks.py L557–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L557-L559) `<module>`

---

<a id="e-crm-141"></a>

### E-CRM-141 · Agents ordered by workload for a date

`calculation` · trigger `called-by: get_free_agent` · applies to Appointment, Appointment Booking Settings · confidence high

Every user in the settings `agent_list` starts with a count equal to the number of times listed (normally 1). Appointments of that calendar date that have an assignment add 1 to their first assignee if that user is in the list; appointments of any status are counted. Agents are returned from lowest to highest count; because the order is the reverse of the most common order, agents with equal counts come out in reverse of their configured order.

**Formula**

load(agent) = listings in agent_list + appointments on that date whose first assignee is the agent

**Evidence** [appointment.py L509–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L509-L528) `_get_agents_sorted_by_asc_workload`

---

<a id="e-crm-142"></a>

### E-CRM-142 · Which agents are busy at a time

`calculation` · trigger `called-by: auto_assign, reassign_if_agent_busy, _check_agent_availability` · applies to Appointment · confidence high

A user is busy at time T if assigned to any appointment whose status is not Closed (Unverified counts), other than an optionally excluded one, with `scheduled_time` strictly between T minus and T plus the appointment duration. All assignees of those appointments are busy.

**Formula**

busy = assignees of non-Closed appointments with T - D &lt; scheduled_time &lt; T + D

**Evidence** [appointment.py L531–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L531-L544) `get_busy_agents`

---

<a id="e-crm-143"></a>

### E-CRM-143 · Single agent availability

`calculation` · trigger `called-by: tests only in the searched code` · applies to Appointment · confidence high

`_check_agent_availability` reports an agent as available at a time when the agent e-mail is not in the set of busy agents for that time.

**Evidence** [appointment.py L547–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L547-L548) `_check_agent_availability`

---

<a id="e-crm-144"></a>

### E-CRM-144 · Booked times used by the portal

`calculation` · trigger `called-by: book_appointment page get_booked_slot_times_for` · applies to Appointment · confidence high

The booked times are the `scheduled_time` values of appointments strictly between two bounds whose status is neither Closed nor Unverified.

**Evidence** [appointment.py L551–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L551-L561) `get_booked_slot_times`

---

<a id="e-crm-145"></a>

### E-CRM-145 · Portal slot listing

`calculation` · trigger `api: erpnext.www.book_appointment.index.get_appointment_slots (guest, 60 requests per 60 seconds)` · applies to Appointment, Appointment Booking Settings · confidence high

For a requested date in the visitor time zone, the server converts the day to system time and builds slot start times every appointment duration inside each availability row of the relevant weekdays while the whole slot fits. A slot on a full-day holiday is unavailable (half days are bookable). Otherwise it is available when fewer overlapping booked times exist than the number of agents (unlimited when 0) and it is not in the past. Only slots falling on the requested date in the visitor time zone are returned. The named Holiday List is loaded unconditionally, so the listing fails when none is configured. Both the start and the end of the requested day are converted, and rows of either system weekday are used.

**Evidence** [index.py L54–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L54-L93) `get_appointment_slots`; [index.py L96–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L96-L111) `get_available_slots_between`; [index.py L187–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L187-L197) `is_slot_available`; [index.py L200–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L200-L202) `_is_holiday`; [index.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L11-L11) `<module>`; [appointment.py L551–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L551-L561) `get_booked_slot_times`

---

<a id="e-crm-146"></a>

### E-CRM-146 · Portal booking creates an unverified appointment

`integration` · trigger `api: erpnext.www.book_appointment.index.create_appointment (guest POST, 5 per 300 seconds)` · applies to Appointment · confidence high

The portal must be enabled and the time zone valid. The given date and time are converted to system time; an appointment with customer name, phone, Skype, notes and e-mail from the submitted contact is inserted ignoring permissions with `created_through_portal` set.

**Settings**

- Appointment Booking Settings `enable_appointment_portal`.

**Refused when**

- The booking portal is disabled: the visitor is redirected with a disabled notice.
- The time zone name is not valid: refused.
- The submitted date and time do not parse in the year-month-day hour:minute:second form: refused.

**Evidence** [index.py L114–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L114-L136) `create_appointment`; [index.py L139–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L139-L143) `validate_timezone`; [index.py L23–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L23-L32) `handle_appointment_booking_disabled`; [appointment.py L180–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L180-L184) `Appointment.before_insert`; [index.py L146–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/www/book_appointment/index.py#L146-L150) `parse_datetime`

---

<a id="e-crm-147"></a>

### E-CRM-147 · Booking settings save order and agent count

`validation` · trigger `validate` · applies to Appointment Booking Settings · confidence high

Saving the booking settings sets `number_of_agents` to the number of rows in `agent_list`, then validates the appointment duration, the scheduling requirements and the portal requirements.

**Edge cases**

- Duplicate agent rows each count towards capacity.

**Evidence** [appointment_booking_settings.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L42-L46) `AppointmentBookingSettings.validate`

---

<a id="e-crm-148"></a>

### E-CRM-148 · Appointment duration must be positive

`validation` · trigger `validate` · applies to Appointment Booking Settings · confidence high

The `appointment_duration`, coerced to an integer, must be greater than 0 minutes. This applies even when scheduling is disabled.

**Refused when**

- Duration is zero, negative or empty: the user is told it must be greater than 0 minutes.

**Evidence** [appointment_booking_settings.py L48–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L48-L50) `AppointmentBookingSettings.validate_appointment_duration`

---

<a id="e-crm-149"></a>

### E-CRM-149 · Requirements for enabling scheduling

`validation` · trigger `validate (enable_scheduling set)` · applies to Appointment Booking Settings · confidence high

Only when `enable_scheduling` is set are the availability slots, holiday list and advance booking days validated.

**Evidence** [appointment_booking_settings.py L52–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L52-L58) `AppointmentBookingSettings.validate_appointment_scheduling`

---

<a id="e-crm-150"></a>

### E-CRM-150 · Availability slot rows

`validation` · trigger `validate (scheduling enabled)` · applies to Appointment Booking Settings · confidence high

At least one availability row is required. For each row, the from and to times are read as times of day and checked for order and for being a whole number of appointment durations apart; after all rows, overlap between rows is checked.

**Refused when**

- The availability table is empty while scheduling is enabled: the user is asked to fill it.

**Evidence** [appointment_booking_settings.py L60–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L60-L73) `AppointmentBookingSettings.validate_availability_of_slots`

---

<a id="e-crm-151"></a>

### E-CRM-151 · Availability rows of a weekday must not overlap

`validation` · trigger `validate (scheduling enabled)` · applies to Appointment Booking Settings · confidence high

Rows are sorted by weekday name and start time. For each adjacent pair on the same day, the later row must not start before the earlier one ends; touching rows are allowed.

**Refused when**

- Two rows of one weekday overlap: the user is told the day and the two row numbers.

**Edge cases**

- Only adjacent rows in the sorted order are compared, which is sufficient unless an earlier row contains several later ones; in that case the first adjacent pair already fails.

**Evidence** [appointment_booking_settings.py L75–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L75-L86) `AppointmentBookingSettings.validate_no_overlapping_slots`

---

<a id="e-crm-152"></a>

### E-CRM-152 · Slot start must not be after slot end

`validation` · trigger `validate (scheduling enabled)` · applies to Appointment Booking Settings · confidence high

A row whose from time is later than its to time is refused; equal times pass this check.

**Refused when**

- From Time is later than To Time for a weekday: refused.

**Evidence** [appointment_booking_settings.py L88–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L88-L93) `AppointmentBookingSettings.validate_from_and_to_time`

---

<a id="e-crm-153"></a>

### E-CRM-153 · Slot length must be a multiple of the duration

`validation` · trigger `validate (scheduling enabled)` · applies to Appointment Booking Settings · confidence high

The length of each row in seconds must be divisible by `appointment_duration` times 60 without remainder. A zero-length row passes.

**Refused when**

- The row length is not a multiple of the appointment duration: refused.

**Evidence** [appointment_booking_settings.py L95–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L95-L98) `AppointmentBookingSettings.duration_is_divisible`

---

<a id="e-crm-154"></a>

### E-CRM-154 · Holiday list for scheduling

`validation` · trigger `validate (scheduling enabled)` · applies to Appointment Booking Settings · confidence high

A `holiday_list` is mandatory and today must lie between its `from_date` and `to_date`, both inclusive.

**Refused when**

- No holiday list is selected: refused.
- The holiday list does not cover today: refused.

**Evidence** [appointment_booking_settings.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L100-L110) `AppointmentBookingSettings.validate_holiday_list`

---

<a id="e-crm-155"></a>

### E-CRM-155 · Advance booking days are mandatory

`validation` · trigger `validate (scheduling enabled)` · applies to Appointment Booking Settings · confidence high

With scheduling enabled, `advance_booking_days` must have a non-zero value.

**Refused when**

- Advance booking days is zero or empty: the user is told it is mandatory.

**Evidence** [appointment_booking_settings.py L112–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L112-L114) `AppointmentBookingSettings.validate_advance_booking_days`

---

<a id="e-crm-156"></a>

### E-CRM-156 · Portal booking requires scheduling

`validation` · trigger `validate (enable_appointment_portal set)` · applies to Appointment Booking Settings · confidence high

When the appointment portal is enabled, scheduling must also be enabled, and the verification link expiry is then validated. With the portal disabled neither check runs.

**Refused when**

- The portal is enabled while scheduling is disabled: refused.

**Evidence** [appointment_booking_settings.py L116–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L116-L125) `AppointmentBookingSettings.validate_portal_booking`

---

<a id="e-crm-157"></a>

### E-CRM-157 · Verification link expiry between 15 and 60 minutes

`validation` · trigger `validate (portal enabled)` · applies to Appointment Booking Settings · confidence high

The `verification_link_expiry_duration` must be present and between 15 and 60 minutes inclusive.

**Refused when**

- The expiry is empty, below 15 or above 60: the user is told the allowed range.

**Evidence** [appointment_booking_settings.py L127–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L127-L133) `AppointmentBookingSettings.validate_link_expiry_duration`

---

<a id="e-crm-158"></a>

### E-CRM-158 · Campaign naming

`naming` · trigger `autoname` · applies to Campaign · confidence high

When the global default `campaign_naming_by` is anything other than Naming Series, a campaign is named by its `campaign_name`; when it is Naming Series the name is generated from the naming series.

**Evidence** [campaign.py L63–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L63-L67) `Campaign.autoname`

---

<a id="e-crm-159"></a>

### E-CRM-159 · Campaign changes are mirrored to UTM Campaign

`automation` · trigger `after_insert, on_change` · applies to Campaign, UTM Campaign · confidence high

After a campaign is inserted and whenever it changes (except while it is being deleted) its UTM Campaign mirror is synchronised.

**Evidence** [campaign.py L28–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L28-L29) `Campaign.after_insert`; [campaign.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L31-L33) `Campaign.on_change`

---

<a id="e-crm-160"></a>

### E-CRM-160 · Deleting a campaign keeps the mirror but unlinks it

`state` · trigger `on_trash` · applies to Campaign, UTM Campaign · confidence high

When a campaign is deleted, its UTM Campaign is not deleted, because leads and transactions use it; only its `crm_campaign` link is cleared.

**Evidence** [campaign.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L35-L37) `Campaign.on_trash`

---

<a id="e-crm-161"></a>

### E-CRM-161 · Content of the campaign mirror

`integration` · trigger `called-by: after_insert, on_change` · applies to Campaign, UTM Campaign · confidence high

The mirror takes the campaign `description` as `campaign_description`, stores the campaign document name in `crm_campaign` and is saved ignoring permissions.

**Evidence** [campaign.py L39–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L39-L44) `Campaign.sync_utm_campaign`

---

<a id="e-crm-162"></a>

### E-CRM-162 · Which UTM Campaign mirrors a campaign

`defaulting` · trigger `called-by: sync_utm_campaign` · applies to Campaign, UTM Campaign · confidence high

The mirror already linked through `crm_campaign` is used, so renaming the display name keeps it. Otherwise a UTM Campaign named like `campaign_name` is reused if it has no owner or is owned by this campaign. Otherwise a new one is created, named by the campaign document name when the display name is already taken and by the display name when it is free.

**Evidence** [campaign.py L46–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L46-L61) `Campaign.get_utm_campaign_mirror`

---

<a id="e-crm-163"></a>

### E-CRM-163 · UTM Campaign lookup for a campaign

`permission` · trigger `api: erpnext.crm.doctype.campaign.campaign.get_utm_campaign` · applies to Campaign, UTM Campaign · confidence high

The caller must have read permission on the named Campaign. The method returns the UTM Campaign linked to it, or the campaign name itself when there is none.

**Refused when**

- The user may not read the campaign: a permission error is raised.

**Evidence** [campaign.py L71–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L71-L74) `get_utm_campaign`

---

<a id="e-crm-164"></a>

### E-CRM-164 · Contract validation order

`validation` · trigger `validate` · applies to Contract · confidence high

On save of a draft or on submit, the contract fills missing values, checks the dates, the signature details and the party of the linked document, then derives `status` and `fulfilment_status`.

**Evidence** [contract.py L58–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L58-L64) `Contract.validate`

---

<a id="e-crm-165"></a>

### E-CRM-165 · Party full name

`defaulting` · trigger `validate` · applies to Contract, Customer, Supplier, Employee · confidence high

When `party_full_name` is empty, or `party_name` or `party_type` changed, the name field of the party is read (the field called after the lower-cased party type followed by `_name`) and stored in `party_full_name`. If the party has no value the existing full name is kept.

**Evidence** [contract.py L66–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L66-L74) `Contract.set_missing_values`

---

<a id="e-crm-166"></a>

### E-CRM-166 · Template applied only when terms are empty

`defaulting` · trigger `validate` · applies to Contract, Contract Template · confidence high

If a `contract_template` is chosen and `contract_terms` is empty, the template details are applied on the server, mirroring what the form does. Filled terms mean the template was already applied and nothing is changed.

**Evidence** [contract.py L76–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L76-L77) `Contract.set_missing_values`

---

<a id="e-crm-167"></a>

### E-CRM-167 · Applying a contract template

`defaulting` · trigger `validate (template set, terms empty)` · applies to Contract, Contract Template · confidence high

Unless permissions are being ignored, the user must have permission on the template. `requires_fulfilment` is taken from the template only when it is not already set. If fulfilment is required and the contract has no fulfilment terms, one row is added per template term copying its `requirement`. If the template has terms text, it is rendered against the contract values into `contract_terms`.

**Refused when**

- The user lacks permission on the template: a permission error is raised.

**Evidence** [contract.py L79–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L79-L95) `Contract.set_template_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-168"></a>

### E-CRM-168 · Submitting records the company signatory

`defaulting` · trigger `before_submit` · applies to Contract · confidence high

Before submission `signed_by_company` is set to the current user.

**Evidence** [contract.py L97–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L97-L98) `Contract.before_submit`

---

<a id="e-crm-169"></a>

### E-CRM-169 · Cancelled or discarded contracts

`state` · trigger `on_cancel, on_discard` · applies to Contract · confidence high

Discarding a draft and cancelling a submitted contract both write status Cancelled directly to the record.

**Evidence** [contract.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L100-L101) `Contract.on_discard`; [contract.py L103–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L103-L104) `Contract.on_cancel`

---

<a id="e-crm-170"></a>

### E-CRM-170 · Checks on update after submission

`validation` · trigger `before_update_after_submit` · applies to Contract · confidence high

Every change to a submitted contract re-checks the signature details, forbids altering an existing signature, forbids adding or removing fulfilment rows, and then recomputes the contract status and fulfilment status.

**Evidence** [contract.py L106–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L106-L111) `Contract.before_update_after_submit`

---

<a id="e-crm-171"></a>

### E-CRM-171 · Contract party must match the linked document

`validation` · trigger `validate` · applies to Contract · confidence high

The check runs only when both `document_type` and `document_name` are set and the party type is not Employee. If a party can be derived from the linked document and it differs from `party_name`, the save is refused. If none can be derived it passes.

**Refused when**

- The linked document belongs to another party: the user is told which party it is for.

**Edge cases**

- This check is not repeated on update after submission.

**Evidence** [contract.py L113–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L113-L127) `Contract.validate_document_party`

---

<a id="e-crm-172"></a>

### E-CRM-172 · Deriving the party of the linked document

`calculation` · trigger `called-by: validate_document_party` · applies to Contract · confidence high

For a Quotation the party is its `party_name`, only if `quotation_to` equals the contract party type; otherwise there is none. For any other document type the field named after the party type is read if the document type has such a field.

**Evidence** [contract.py L129–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L129-L138) `Contract.get_document_party`

---

<a id="e-crm-173"></a>

### E-CRM-173 · Signed contracts need signee and date

`validation` · trigger `validate, before_update_after_submit` · applies to Contract · confidence high

If `is_signed` is set, both `signee` and `signed_on` must have values.

**Refused when**

- The contract is marked signed without signee or signing time: refused.

**Evidence** [contract.py L140–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L140-L142) `Contract.validate_signature`

---

<a id="e-crm-174"></a>

### E-CRM-174 · An existing signature cannot be changed

`validation` · trigger `before_update_after_submit` · applies to Contract · confidence high

If the stored version was signed, the save is refused when the contract is now unsigned, when a previously filled `signee` changes, or when a previously filled `signed_on` changes (compared as date-times). Details that were empty on an older signed contract may still be filled in, and an unsigned submitted contract may be signed later.

**Refused when**

- A signed contract is unsigned or re-signed: the user is told to amend the contract.

**Evidence** [contract.py L144–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L144-L159) `Contract.validate_signature_unchanged`

---

<a id="e-crm-175"></a>

### E-CRM-175 · Fulfilment rows are fixed after submission

`validation` · trigger `before_update_after_submit` · applies to Contract · confidence high

The set of fulfilment row identifiers must equal that of the stored version. Rows can be ticked as fulfilled but not added or removed.

**Refused when**

- A fulfilment row was added or removed on a submitted contract: refused.

**Evidence** [contract.py L161–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L161-L170) `Contract.validate_fulfilment_terms_unchanged`

---

<a id="e-crm-176"></a>

### E-CRM-176 · Contract end date not before start date

`validation` · trigger `validate` · applies to Contract · confidence high

When both dates are set, `end_date` earlier than `start_date` is refused; equal dates are allowed.

**Refused when**

- End date before start date: refused.

**Edge cases**

- Not re-checked on update after submission.

**Evidence** [contract.py L172–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L172-L174) `Contract.validate_dates`

---

<a id="e-crm-177"></a>

### E-CRM-177 · Contract status

`state` · trigger `validate, before_update_after_submit` · applies to Contract · confidence high

An unsigned contract has status Unsigned. A signed one takes the status computed from its start and end dates. The date comparison is given in [E-CRM-178](/kb/rules/e-crm-2/#e-crm-178).

**Evidence** [contract.py L176–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L176-L180) `Contract.update_contract_status`

---

<a id="e-crm-178"></a>

### E-CRM-178 · Active or Inactive from the dates

`calculation` · trigger `called-by: update_contract_status, update_status_for_contracts` · applies to Contract · confidence high

The status is Inactive when the start date is after today or the end date is before today; otherwise Active. An empty start date does not make it inactive and an empty end date means open ended. Both boundary days count as Active.

**Evidence** [contract.py L266–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L266-L286) `get_status`

---

<a id="e-crm-179"></a>

### E-CRM-179 · Fulfilment status

`state` · trigger `validate, before_update_after_submit` · applies to Contract · confidence high

Without `requires_fulfilment` the status is N/A. With it, no ticked row gives Unfulfilled, fewer ticked rows than all gives Partially Fulfilled, all gives Fulfilled. If it is not Fulfilled and a `fulfilment_deadline` exists that is before today, the status is Lapsed.

**Edge cases**

- With fulfilment required but no rows the progress is 0 and the status is Unfulfilled. The deadline day itself is not lapsed.

**Evidence** [contract.py L182–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L182-L202) `Contract.update_fulfilment_status`

---

<a id="e-crm-180"></a>

### E-CRM-180 · Fulfilment progress

`calculation` · trigger `called-by: update_fulfilment_status` · applies to Contract · confidence high

Progress is the number of fulfilment rows ticked as `fulfilled`.

**Evidence** [contract.py L204–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L204-L205) `Contract.get_fulfilment_progress`

---

<a id="e-crm-181"></a>

### E-CRM-181 · Which party types a user sees

`permission` · trigger `called-by: contract permission checks` · applies to Contract · confidence high

The limits are built from the user (or the current user), the options of the `party_type` field and, for each party type open to the user, the list of permitted parties.

**Evidence** [contract.py L211–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L211-L218) `ContractPartyAccess.__init__`

---

<a id="e-crm-182"></a>

### E-CRM-182 · Party types by role

`permission` · trigger `called-by: contract permission checks` · applies to Contract · confidence high

The roles that grant the user permission on Contract are collected. Administrator, a user with no such role, or a user with any role other than Sales Manager, Purchase Manager and HR Manager may see all party types. Otherwise Sales Manager gives Customer, Purchase Manager gives Supplier and HR Manager gives Employee contracts, kept in the order of the field options.

**Evidence** [contract.py L249–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L249-L256) `ContractPartyAccess.get_party_types`; [contract.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L17-L17) `<module>`

---

<a id="e-crm-183"></a>

### E-CRM-183 · Permitted parties from user permissions

`permission` · trigger `called-by: contract permission checks` · applies to Contract · confidence high

If the `party_name` field ignores user permissions there is no restriction. Otherwise the user permissions recorded for the party type that apply to Contract give the permitted party names; an empty list means unrestricted.

**Evidence** [contract.py L258–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L258-L263) `ContractPartyAccess.get_allowed_parties`

---

<a id="e-crm-184"></a>

### E-CRM-184 · Access to a single contract

`permission` · trigger `permission hook has_permission` · applies to Contract · confidence high

A contract without party type is accessible. Otherwise the party type must be among those open to the user, and when the user has a permitted-party list and the contract names a party, the party must be in the list.

**Evidence** [contract.py L220–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L220-L228) `ContractPartyAccess.has_access`; [contract.py L324–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L324-L325) `has_permission`; [hooks.py L372–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L372-L374) `<module>`

---

<a id="e-crm-185"></a>

### E-CRM-185 · Contract list filtering

`permission` · trigger `permission hook get_permission_query_conditions` · applies to Contract · confidence high

No filter is added when the user sees all party types and has no party restriction. A user with no party types sees nothing. Otherwise the list shows contracts matching any of the open party types, each further limited to the permitted parties where such a list exists.

**Edge cases**

- Contracts without a party type are excluded from restricted lists although direct access to them is allowed.

**Evidence** [contract.py L230–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L230-L240) `ContractPartyAccess.get_criterion`; [contract.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L242-L247) `ContractPartyAccess.get_party_criterion`; [contract.py L328–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L328-L331) `get_permission_query_conditions`; [hooks.py L350–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L350-L353) `<module>`

---

<a id="e-crm-186"></a>

### E-CRM-186 · Daily contract status refresh

`automation` · trigger `scheduler: daily_maintenance` · applies to Contract · confidence high

For every submitted and signed contract the status is recomputed from its dates and written directly, without document hooks. Lapsed fulfilment is then marked. Which contracts become Lapsed is given in [E-CRM-187](/kb/rules/e-crm-2/#e-crm-187).

**Evidence** [contract.py L289–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L289-L306) `update_status_for_contracts`; [hooks.py L569–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L581) `<module>`

---

<a id="e-crm-187"></a>

### E-CRM-187 · Marking lapsed fulfilment

`automation` · trigger `called-by: update_status_for_contracts` · applies to Contract · confidence high

All submitted contracts with `requires_fulfilment` whose `fulfilment_deadline` is before today and whose `fulfilment_status` is neither Fulfilled nor Lapsed are set to Lapsed directly.

**Evidence** [contract.py L309–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L309-L321) `set_lapsed_fulfilment_status`

---

<a id="e-crm-188"></a>

### E-CRM-188 · Contract template text is validated

`validation` · trigger `validate` · applies to Contract Template · confidence high

If the template has `contract_terms`, it must be a valid template under restricted globals; an invalid one is refused by the framework validator.

**Evidence** [contract_template.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.py#L31-L33) `ContractTemplate.validate`

---

<a id="e-crm-189"></a>

### E-CRM-189 · Fetching a contract template for the form

`integration` · trigger `api: erpnext.crm.doctype.contract_template.contract_template.get_contract_template (called from the Contract form)` · applies to Contract Template, Contract · confidence high

The method accepts the contract as data or JSON text, loads the template, requires permission on it, renders its terms against the contract values when it has terms, and returns the template together with the rendered text (empty when there are no terms).

**Refused when**

- The user lacks permission on the template: a permission error is raised.

**Evidence** [contract_template.py L37–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.py#L37-L48) `get_contract_template`

---

<a id="e-crm-190"></a>

### E-CRM-190 · Values available to the contract terms

`defaulting` · trigger `called-by: get_contract_template, set_template_details` · applies to Contract, Contract Template · confidence high

Every field of the document type (Contract when not stated) starts as an empty string and is overwritten by each value of the passed data that is not empty, so that missing fields do not render as None or as the placeholder.

**Evidence** [contract_template.py L51–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.py#L51-L55) `get_render_context`

---

<a id="e-crm-191"></a>

### E-CRM-191 · Rendering contract terms

`calculation` · trigger `called-by: get_contract_template, set_template_details` · applies to Contract, Contract Template · confidence high

If the terms text looks like a file path, a newline is appended so it is treated as content. It is then rendered as a template with restricted globals.

**Evidence** [contract_template.py L58–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.py#L58-L64) `render_contract_terms`

---

<a id="e-crm-192"></a>

### E-CRM-192 · Saving CRM settings

`validation` · trigger `validate` · applies to CRM Settings · confidence high

Saving CRM Settings stores `campaign_naming_by` as a global default (empty when unset), then checks the default quotation validity, the Contact Us opportunity option and the allowed users.

**Evidence** [crm_settings.py L35–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L35-L39) `CRMSettings.validate`

---

<a id="e-crm-193"></a>

### E-CRM-193 · Default quotation validity must be a whole number

`validation` · trigger `validate` · applies to CRM Settings · confidence high

A non-empty `default_valid_till` must consist only of digits after trimming, that is a whole number of days of 0 or more.

**Refused when**

- Text, a negative or a fractional value: refused.

**Evidence** [crm_settings.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L41-L43) `CRMSettings.validate_default_valid_till`

---

<a id="e-crm-194"></a>

### E-CRM-194 · Contact Us opportunity creation needs the Contact Us form

`validation` · trigger `validate` · applies to CRM Settings, Contact Us Settings · confidence high

`enable_opportunity_creation_from_contact_us` cannot be enabled while Contact Us Settings has `is_disabled` set.

**Refused when**

- The option is enabled while the Contact Us form is disabled: refused.

**Evidence** [crm_settings.py L45–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L45-L53) `CRMSettings.validate_enable_opportunity_creation_from_contact_us`

---

<a id="e-crm-195"></a>

### E-CRM-195 · Allowed users for Frappe CRM synchronisation

`validation` · trigger `validate` · applies to CRM Settings · confidence high

With `enable_frappe_crm_data_synchronization` on: if the CRM application is not installed on the site, at least one `allowed_users` row is required; if it is installed, the list must be empty.

**Refused when**

- Synchronisation enabled for a separate CRM site without any allowed user: refused.
- Allowed users listed although the CRM application is installed: refused.

**Evidence** [crm_settings.py L55–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L55-L64) `CRMSettings.validate_allowed_users`

---

<a id="e-crm-196"></a>

### E-CRM-196 · Allowed users cleared when synchronisation is off

`state` · trigger `before_save` · applies to CRM Settings · confidence high

Before saving, the allowed users list is emptied when data synchronisation is disabled.

**Evidence** [crm_settings.py L66–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L66-L67) `CRMSettings.before_save`; [crm_settings.py L72–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L72-L74) `CRMSettings.clear_allowed_users`

---

<a id="e-crm-197"></a>

### E-CRM-197 · Deal fields created when synchronisation is enabled

`automation` · trigger `on_update` · applies to CRM Settings, Quotation, Customer · confidence high

After saving with synchronisation enabled, the custom fields are created (or updated) without field validation. Disabling synchronisation does not remove them.

**Evidence** [crm_settings.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L69-L70) `CRMSettings.on_update`; [crm_settings.py L76–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L76-L80) `CRMSettings.custom_fields_for_frappe_crm_data_sync`

---

<a id="e-crm-198"></a>

### E-CRM-198 · Definition of the deal reference fields

`data-model` · trigger `called-by: custom_fields_for_frappe_crm_data_sync, the v16_0 patch remove_frappe_crm_custom_fields` · applies to Quotation, Customer · confidence high

Both Quotation and Customer get a text field `crm_deal` labelled as the Frappe CRM deal, placed after `party_name` on Quotation and after `prospect_name` on Customer. A migration patch deletes these two fields again when synchronisation is off and no Quotation or Customer holds a `crm_deal` value.

**Evidence** [crm_settings.py L83–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L83-L103) `CRMSettings.get_frappe_crm_custom_fields`; [remove_frappe_crm_custom_fields.py L7–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/remove_frappe_crm_custom_fields.py#L7-L28) `execute`

---

<a id="e-crm-199"></a>

### E-CRM-199 · Email campaign validation order

`validation` · trigger `validate` · applies to Email Campaign · confidence high

Saving an email campaign computes the dates, checks the recipient, refuses a duplicate running campaign for the recipient and then updates the status.

**Evidence** [email_campaign.py L31–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L31-L35) `EmailCampaign.validate`

---

<a id="e-crm-200"></a>

### E-CRM-200 · Start date and end date of an email campaign

`calculation` · trigger `validate` · applies to Email Campaign · confidence high

When the record is new or `start_date` changed, a start date before today is refused. `end_date` is recomputed on every save from the current campaign schedule; if the campaign has no schedule rows the save is refused.

**Refused when**

- A new or changed start date lies in the past: refused.
- The campaign has no schedule, so no end date exists: the user is told to set up the campaign schedule.

**Evidence** [email_campaign.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L46-L55) `EmailCampaign.set_date`

---

<a id="e-crm-201"></a>

### E-CRM-201 · End date formula

`calculation` · trigger `called-by: set_date, refresh_end_date` · applies to Email Campaign, Campaign · confidence high

The end date is `start_date` plus the largest `send_after_days` of the campaign schedule rows; without rows there is no end date.

**Formula**

end_date = start_date + max(send_after_days)

**Evidence** [email_campaign.py L57–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L57-L62) `EmailCampaign.get_end_date`

---

<a id="e-crm-202"></a>

### E-CRM-202 · Refreshing the end date from the schedule

`automation` · trigger `called-by: set_email_campaign_status` · applies to Email Campaign · confidence high

If the recomputed end date exists and differs from the stored one, `end_date` is updated directly without changing the modification time. If the schedule has become empty the old end date is kept.

**Evidence** [email_campaign.py L64–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L64-L67) `EmailCampaign.refresh_end_date`

---

<a id="e-crm-203"></a>

### E-CRM-203 · Recipient checks by audience type

`validation` · trigger `validate` · applies to Email Campaign · confidence high

When a `recipient` is set, the Lead check applies if `email_campaign_for` is Lead and the Contact check if it is Contact. Other audiences, such as an email group, are not checked here.

**Evidence** [email_campaign.py L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L37-L44) `EmailCampaign.validate_recipient_email`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-204"></a>

### E-CRM-204 · Lead recipient needs an e-mail

`validation` · trigger `validate` · applies to Email Campaign, Lead · confidence high

The recipient lead must have an `email_id`; the unsubscribe rule is then applied. The unsubscribe refusal applies only to a new campaign ([E-CRM-206](/kb/rules/e-crm-2/#e-crm-206)).

**Refused when**

- The lead has no e-mail address: the user is asked to set one.

**Evidence** [email_campaign.py L69–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L69-L75) `EmailCampaign.validate_lead`

---

<a id="e-crm-205"></a>

### E-CRM-205 · Contact recipient needs an e-mail

`validation` · trigger `validate` · applies to Email Campaign, Contact · confidence high

If the recipient contact exists it must have a primary `email_id`; the unsubscribe rule is then applied. The unsubscribe refusal applies only to a new campaign ([E-CRM-206](/kb/rules/e-crm-2/#e-crm-206)).

**Refused when**

- The contact has no primary e-mail address: refused.

**Evidence** [email_campaign.py L77–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L77-L85) `EmailCampaign.validate_contact`

---

<a id="e-crm-206"></a>

### E-CRM-206 · Unsubscribed recipients cannot get a new campaign

`validation` · trigger `validate (new record)` · applies to Email Campaign · confidence high

A new campaign is refused when the lead or contact has `unsubscribed` set. Existing campaigns are not refused on later saves.

**Refused when**

- A new campaign targets an unsubscribed recipient: refused.

**Evidence** [email_campaign.py L87–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L87-L93) `EmailCampaign.validate_not_unsubscribed`

---

<a id="e-crm-207"></a>

### E-CRM-207 · One running campaign per recipient

`validation` · trigger `validate` · applies to Email Campaign · confidence high

The save is refused when another Email Campaign with the same `campaign_name` and `recipient` has status In Progress or Scheduled.

**Refused when**

- A scheduled or running campaign of the same name already exists for the recipient.

**Evidence** [email_campaign.py L95–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L95-L110) `EmailCampaign.validate_email_campaign_already_exists`

---

<a id="e-crm-208"></a>

### E-CRM-208 · Email campaign status

`state` · trigger `validate, set_email_campaign_status` · applies to Email Campaign · confidence high

Unsubscribed is final and never recomputed. Otherwise the status is Scheduled when the start date is after today, In Progress when the end date is today or later, and Completed otherwise. A changed status is written directly without touching the modification time.

**Evidence** [email_campaign.py L112–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L112-L128) `EmailCampaign.update_status`

---

<a id="e-crm-209"></a>

### E-CRM-209 · Daily campaign mail run

`automation` · trigger `scheduler: daily_maintenance` · applies to Email Campaign · confidence high

The job first refreshes end dates and statuses, then takes all campaigns not Unsubscribed whose `start_date` is today or earlier and `end_date` today or later. A missing Campaign is logged and skipped. For each schedule row whose date (start date plus `send_after_days`) is today and that was not already sent, a mail is sent; a failure is logged and the run continues. Sending can still be skipped for a recipient without an e-mail, an unsubscribed one or an empty list ([E-CRM-211](/kb/rules/e-crm-2/#e-crm-211), [E-CRM-212](/kb/rules/e-crm-2/#e-crm-212)); the already-sent test is [E-CRM-210](/kb/rules/e-crm-2/#e-crm-210).

**Edge cases**

- A step whose day was missed is not sent later.

**Evidence** [email_campaign.py L132–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L132-L173) `send_email_to_leads_or_contacts`; [hooks.py L569–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L586) `<module>`

---

<a id="e-crm-210"></a>

### E-CRM-210 · Detecting a step already sent

`calculation` · trigger `called-by: send_email_to_leads_or_contacts` · applies to Email Campaign, Communication · confidence high

A schedule step counts as sent when a Communication referencing the email campaign with the same `email_template` and a `communication_date` on or after the day exists.

**Edge cases**

- Two schedule rows using one template on the same day send only once.

**Evidence** [email_campaign.py L176–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L176-L187) `is_step_sent`

---

<a id="e-crm-211"></a>

### E-CRM-211 · Campaign mail recipients

`calculation` · trigger `called-by: send_email_to_leads_or_contacts` · applies to Email Campaign, Email Group · confidence high

For an Email Group the recipients are its members not unsubscribed. For a lead or contact the record e-mail is used; with no e-mail or with `unsubscribed` set an error is logged and nothing is sent. An empty recipient list is logged and nothing is sent.

**Evidence** [email_campaign.py L190–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L190-L224) `send_mail`

---

<a id="e-crm-212"></a>

### E-CRM-212 · Composing and sending a campaign mail

`integration` · trigger `called-by: send_email_to_leads_or_contacts` · applies to Email Campaign, Communication · confidence medium

The sender is the e-mail of the `sender` user when set. Subject and body of the template are rendered with the recipient record, both as top level fields and as `doc`, under restricted globals. A sent Communication is created on the email campaign, then the mail is queued separately per recipient with an unsubscribe link. Errors in creating or sending are logged.

**Edge cases**

- For an Email Group the recipient record is the group itself. If creating the communication fails, the final return refers to an unset value and raises, which the job catches and logs.

**Evidence** [email_campaign.py L226–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L226-L266) `send_mail`

---

<a id="e-crm-213"></a>

### E-CRM-213 · Unsubscribing from a campaign

`state` · trigger `after_insert of Email Unsubscribe` · applies to Email Campaign, Email Unsubscribe, Email Group · confidence high

Only unsubscriptions referencing an Email Campaign are handled. For an Email Group campaign the matching group member (group and e-mail) is marked unsubscribed, when an e-mail is given. For a lead or contact campaign the campaign status becomes Unsubscribed; the lead or contact record itself is not changed here.

**Evidence** [email_campaign.py L270–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L270-L286) `unsubscribe_recipient`; [hooks.py L507–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L507-L509) `<module>`

---

<a id="e-crm-214"></a>

### E-CRM-214 · Daily email campaign status refresh

`automation` · trigger `scheduler: daily_maintenance; also before the mail run` · applies to Email Campaign · confidence high

For every campaign not Unsubscribed the end date is refreshed from the schedule and the status recomputed.

**Evidence** [email_campaign.py L290–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L290-L300) `set_email_campaign_status`; [hooks.py L569–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L587) `<module>`

---

<a id="e-crm-215"></a>

### E-CRM-215 · Latest issue of a customer

`report` · trigger `called-by: helper with no caller found` · applies to Issue, Customer · confidence high

The helper returns the `name`, `subject` and `customer` of one Issue: among the Issues whose `customer` equals the given customer name, the one with the latest `creation`. It returns nothing when the customer has no Issue. No status filter and no permission filter is applied.

**Evidence** [utils.py L8–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L8-L17) `get_last_issue_from_customer`

---

<a id="e-crm-216"></a>

### E-CRM-216 · Employees to notify of an incoming call

`calculation` · trigger `called-by: CallLog.trigger_call_popup (incoming calls only)` · applies to Communication Medium, Employee Group, Employee · confidence high

The helper returns the users who are on duty for a Communication Medium. With no medium given, or a medium that is `disabled`, nobody is returned. Otherwise it takes the `employee_group` of every timeslot of the medium whose `day_of_week` is today and whose `from_time` &lt;= current time &lt;= `to_time`; when there is none, the `catch_all` group of the medium is used. The result is the set of `user_id` values of employees of those groups whose `status` is Active and whose user id is not empty. The call popup is then shown only to users in this set who also belong to an employee matching the called number.

**Edge cases**

- With no medium or a disabled medium an empty list is returned; with no group at all an empty set is returned.
- A medium name that has no Communication Medium record is not treated as disabled; its timeslots are still searched and there is no catch-all group.

**Evidence** [utils.py L20–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L20-L61) `get_scheduled_employees_for_popup`; [call_log.py L119–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L119-L128) `CallLog.trigger_call_popup`

---

<a id="e-crm-217"></a>

### E-CRM-217 · Phone number normalisation

`calculation` · trigger `called-by: phone matching` · applies to Lead, Contact, Call Log · confidence high

A phone number is normalised by keeping only its digit characters and then removing leading zeros. A missing or empty number gives nothing; a number with no digits, or only zeros, gives an empty string.

**Evidence** [utils.py L64–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L64-L71) `strip_number`

---

<a id="e-crm-218"></a>

### E-CRM-218 · Phone matching key and pattern

`calculation` · trigger `called-by: phone matching` · applies to Lead, Contact, Call Log, Employee · confidence high

Numbers are compared on their last 10 digits; a number with fewer than 7 digits after normalisation is not matched. The database pre-filter pattern allows any characters between the last 7 digits of the key.

**Formula**

key = last 10 digits of the number; pattern = the last 7 digits of the key separated by wildcards

**Evidence** [utils.py L74–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L74-L79) `get_phone_number_key`; [utils.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L82-L84) `get_phone_number_like_pattern`; [utils.py L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L4-L5) `<module>`

---

<a id="e-crm-219"></a>

### E-CRM-219 · Contacts with a phone number

`calculation` · trigger `called-by: CallLog.before_insert` · applies to Contact · confidence high

To find contacts for a number, the number is turned into its comparison key ([E-CRM-218](/kb/rules/e-crm-2/#e-crm-218)); without a key the result is empty. Contact Phone rows of Contacts whose `phone` matches the broad pattern are fetched, and only rows whose own key equals the searched key are kept. Each parent contact is returned once, in the order first found. No ordering or permission filter is set on the query.

**Evidence** [utils.py L87–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/utils.py#L87-L97) `get_contacts_with_phone_number`; [call_log.py L60–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L60-L66) `CallLog.before_insert`

---

<a id="e-crm-220"></a>

### E-CRM-220 · Creating a prospect from a Frappe CRM deal

`integration` · trigger `api: erpnext.crm.frappe_crm_api.create_prospect_against_crm_deal` · applies to Prospect · confidence high

After the synchronisation check `validate_frappe_crm_sync` passes, a new prospect is built from the request values: `company_name` is `organization` or else `lead_name`, `prospect_owner` is `deal_owner`, `company` is `erpnext_company`, and `no_of_employees`, `crm_deal`, `territory`, `industry`, `website` and `annual_revenue` are copied. If a Prospect with that `company_name` exists it is reused unchanged; otherwise the new one is inserted with the caller's normal permissions. An error in the lookup or insert is logged and swallowed. The `contacts` JSON, when present and not empty, is then processed ([E-CRM-221](/kb/rules/e-crm-2/#e-crm-221)) with link type Prospect, the address is processed ([E-CRM-223](/kb/rules/e-crm-2/#e-crm-223)), and the prospect name is put in the response message.

**Edge cases**

- An existing prospect is not updated with the new values.
- If the insert failed, contacts and address are processed with an empty link name. An error in the contacts or address step outside their own handling is not caught here.

**Evidence** [frappe_crm_api.py L8–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L8-L39) `create_prospect_against_crm_deal`

---

<a id="e-crm-221"></a>

### E-CRM-221 · Contacts created for a CRM organisation

`integration` · trigger `called-by: create_prospect_against_crm_deal, create_customer` · applies to Contact · confidence high

The caller's write access to the target is checked first ([E-CRM-224](/kb/rules/e-crm-2/#e-crm-224)). For each supplied contact an existing Contact is looked for by `email` or `mobile_no` ([E-CRM-222](/kb/rules/e-crm-2/#e-crm-222)) and loaded; otherwise a new Contact is built with `full_name` as `first_name`, the given `gender`, the organisation as `company_name`, the e-mail as the primary e-mail and the mobile as the primary mobile number, the last two only when supplied. The contact is linked to the prospect or customer ([E-CRM-225](/kb/rules/e-crm-2/#e-crm-225)) and saved; permissions are ignored only when the `crm` application is not installed on the site. An existing contact gets only the link; its other values are not updated.

**Evidence** [frappe_crm_api.py L42–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L42-L67) `create_contacts`; [frappe_crm_api.py L199–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L199-L200) `is_crm_installed`

---

<a id="e-crm-222"></a>

### E-CRM-222 · Matching an existing contact

`calculation` · trigger `called-by: create_contacts` · applies to Contact · confidence high

An existing contact is searched by exact e-mail in Contact Email and by exact mobile number in Contact Phone. The e-mail match wins over the mobile match, and the parent contact of the matched row is returned; with no match the result is false.

**Edge cases**

- Matching is exact, without phone number normalisation.
- Both lookups run even when the value passed is missing.

**Open questions**

- What a lookup with a missing e-mail or mobile number matches depends on the database layer and was not established.

**Evidence** [frappe_crm_api.py L122–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L122-L132) `contact_exists`

---

<a id="e-crm-223"></a>

### E-CRM-223 · Address created for a CRM party

`integration` · trigger `called-by: create_prospect_against_crm_deal, create_customer` · applies to Address · confidence high

With no address data nothing happens. A text value is read as JSON, and the caller's write access to the party is checked ([E-CRM-224](/kb/rules/e-crm-2/#e-crm-224)). An Address is then looked up by the supplied `name`. If none is found, a new one takes `address_title`, `address_type`, `address_line1`, `address_line2`, `city`, `county`, `state`, `pincode` and `country` where given, is linked to the party and is inserted without mandatory checks, under the caller's normal permissions. An existing address is linked to the party ([E-CRM-225](/kb/rules/e-crm-2/#e-crm-225)) and saved, ignoring permissions only when the `crm` application is not installed. The address name is returned; errors in lookup, insert or save are logged and swallowed.

**Edge cases**

- The JSON reading and the permission check are outside the error handling, so their errors reach the caller.
- The other fields of an existing address are not updated.

**Open questions**

- What the lookup returns when the data has no address name depends on the database layer and was not established.

**Evidence** [frappe_crm_api.py L70–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L70-L103) `create_address`; [frappe_crm_api.py L199–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L199-L200) `is_crm_installed`

---

<a id="e-crm-224"></a>

### E-CRM-224 · Write permission on the link target

`permission` · trigger `called-by: create_contacts, create_address, create_customer` · applies to Customer, Prospect · confidence high

When the `crm` application is installed on the site and a target name exists, the caller must have `write` permission on that Prospect or Customer. When `crm` is not installed (the CRM runs on another site), or there is no target name, nothing is checked here.

**Refused when**

- The caller lacks write permission on the target record: permission error.

**Evidence** [frappe_crm_api.py L106–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L106-L109) `check_link_permission`; [frappe_crm_api.py L199–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L199-L200) `is_crm_installed`

---

<a id="e-crm-225"></a>

### E-CRM-225 · Linking a contact or address once

`data-model` · trigger `called-by: create_contacts, create_address` · applies to Contact, Address · confidence high

A link row to the party is appended only if the document does not already link to the same type and name.

**Evidence** [frappe_crm_api.py L112–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L112-L119) `link_doc`

---

<a id="e-crm-226"></a>

### E-CRM-226 · Creating a customer from a Frappe CRM deal

`integration` · trigger `api: erpnext.crm.frappe_crm_api.create_customer` · applies to Customer · confidence high

The request data is the given `customer_data`, else the request form values. After the synchronisation check ([E-CRM-227](/kb/rules/e-crm-2/#e-crm-227)), a Customer with the same `customer_name` is looked for and write access on it is checked ([E-CRM-224](/kb/rules/e-crm-2/#e-crm-224)). If none exists, a new one is created from only the allowed fields `customer_name`, `customer_group`, `customer_type`, `territory`, `default_currency`, `industry`, `website` and `crm_deal` whose supplied value is not null, ignoring permissions only when the `crm` application is not installed. The `contacts` JSON is then processed ([E-CRM-221](/kb/rules/e-crm-2/#e-crm-221)) and the `address` ([E-CRM-223](/kb/rules/e-crm-2/#e-crm-223)), also for a customer that already existed, and the customer name is returned. Any error from creation onwards is logged and swallowed, and the call returns nothing.

**Edge cases**

- Missing `contacts` data makes the JSON parsing fail after the customer was inserted; the error is swallowed and no name or address is processed further.
- An existing customer's fields are not updated.
- The check and permission test before creation are outside the error handling, so their refusals reach the caller.

**Evidence** [frappe_crm_api.py L148–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L148-L174) `create_customer`; [frappe_crm_api.py L135–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L135-L144) `<module>`; [frappe_crm_api.py L199–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L199-L200) `is_crm_installed`

---

<a id="e-crm-227"></a>

### E-CRM-227 · Who may synchronise from Frappe CRM

`permission` · trigger `called-by: create_prospect_against_crm_deal, create_customer` · applies to CRM Settings · confidence high

Synchronisation must be enabled. If the CRM application is installed on the site no further check applies; otherwise the session user must be in `allowed_users`.

**Refused when**

- Synchronisation is not enabled: refused.
- The user is not in the allowed list (separate CRM site): permission error.

**Evidence** [frappe_crm_api.py L177–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L177-L196) `validate_frappe_crm_sync`

---

<a id="e-crm-228"></a>

### E-CRM-228 · Detecting a same-site CRM application

`data-model` · trigger `called-by: sync checks` · applies to CRM Settings · confidence high

Frappe CRM counts as installed when the app crm is among the installed applications.

**Evidence** [frappe_crm_api.py L199–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L199-L200) `is_crm_installed`

---

<a id="e-crm-229"></a>

### E-CRM-229 · Installing CRM clears allowed users

`automation` · trigger `after_app_install (app crm); upgrade patch crm_settings_handle_allowed_users_for_frappe_crm when crm is installed` · applies to CRM Settings · confidence high

When the CRM application is installed and synchronisation is enabled, the allowed users list is emptied and the settings saved; a failure only prints a message.

**Evidence** [frappe_crm_api.py L203–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L203-L216) `remove_allowed_users_on_crm_install`; [install.py L514–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L514-L518) `after_app_install`; [crm_settings_handle_allowed_users_for_frappe_crm.py L4–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/crm_settings_handle_allowed_users_for_frappe_crm.py#L4-L10) `execute`

---

<a id="e-crm-230"></a>

### E-CRM-230 · Uninstalling CRM disables synchronisation

`automation` · trigger `after_app_uninstall (app crm)` · applies to CRM Settings · confidence high

When the CRM application is removed and synchronisation is enabled, it is switched off and the settings saved (then committed by the caller); a failure only prints a message.

**Evidence** [frappe_crm_api.py L219–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/frappe_crm_api.py#L219-L232) `disable_frappe_crm_data_synchronization_on_crm_uninstall`; [install.py L521–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L521-L527) `after_app_uninstall`

---

<a id="e-crm-231"></a>

### E-CRM-231 · Lead form data on load

`integration` · trigger `onload` · applies to Lead, Customer, Prospect · confidence high

When a lead is opened, the client receives whether a Customer was created from it (`lead_name` link), its addresses and contacts, and the prospects that list it.

**Evidence** [lead.py L89–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L89-L93) `Lead.onload`

---

<a id="e-crm-232"></a>

### E-CRM-232 · Lead validation order and Guest owner

`validation` · trigger `validate` · applies to Lead · confidence high

A lead owner of Guest is cleared. Then the full name, fallback lead name, title and status are set, e-mail uniqueness and validity are checked, and note authors are filled in.

**Evidence** [lead.py L95–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L95-L104) `Lead.validate`

---

<a id="e-crm-233"></a>

### E-CRM-233 · Do Not Contact is kept by the automatic status calculation

`state` · trigger `validate; set_status(update) from Quotation and Opportunity` · applies to Lead · confidence high

The lead's own status calculation does nothing when the status is Do Not Contact, both on save and when quotations or opportunities ask for a refresh. Otherwise the standard calculation runs, and when the caller asks for the result to be stored the linked prospect row is updated as well. The protection does not cover direct writes: creating a Customer from the lead stores status Converted on the lead even if it was Do Not Contact.

**Evidence** [lead.py L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L106-L112) `Lead.set_status`; [customer.py L404–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L404-L414) `Customer.update_lead_status`; [quotation.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L268-L270) `Quotation.update_lead`; [opportunity.py L175–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L175-L177) `Opportunity.update_lead_status`

---

<a id="e-crm-234"></a>

### E-CRM-234 · Automatic lead status

`state` · trigger `validate, set_status called by linked documents` · applies to Lead · confidence high

For an existing lead the conditions are tried in this order and the first true one wins: a Customer made from the lead gives Converted; a submitted quotation not Lost gives Quotation; an opportunity not Lost gives Opportunity; a submitted Lost quotation gives Lost Quotation; a current status of Opportunity, Quotation or Lost Quotation with none of the above returns to Open. Otherwise the status is kept. A new record is not evaluated unless amended. A change adds a label comment. An opportunity counts when its status is not Lost, and quotations count only when submitted.

**Edge cases**

- A manually chosen status such as Interested is kept as long as no linked document condition applies.

**Evidence** [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`; [status_updater.py L252–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L252-L268) `StatusUpdater.get_status`; [status_updater.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L25-L31) `<module>`; [lead.py L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L106-L112) `Lead.set_status`; [lead.py L250–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L250-L262) `Lead.has_customer`

---

<a id="e-crm-235"></a>

### E-CRM-235 · Lead linked to a customer

`calculation` · trigger `called-by: lead status` · applies to Lead, Customer · confidence high

A lead counts as converted when a Customer whose `lead_name` is this lead exists.

**Evidence** [lead.py L250–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L250-L251) `Lead.has_customer`

---

<a id="e-crm-236"></a>

### E-CRM-236 · Lead has a live opportunity

`calculation` · trigger `called-by: lead status` · applies to Lead, Opportunity · confidence high

The test returns an Opportunity whose `party_name` equals the lead name and whose `status` is not Lost; a non-empty result counts as true. The kind of party the opportunity was raised from is not filtered, so Open, Replied, Quotation, Converted and Closed opportunities all count.

**Evidence** [lead.py L253–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L253-L254) `Lead.has_opportunity`

---

<a id="e-crm-237"></a>

### E-CRM-237 · Lead has a live quotation

`calculation` · trigger `called-by: lead status` · applies to Lead, Quotation · confidence high

The test returns a submitted Quotation (`docstatus` 1) whose `party_name` equals the lead name and whose `status` is not Lost. The kind of party quoted is not filtered, and draft and cancelled quotations do not count.

**Evidence** [lead.py L256–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L256-L259) `Lead.has_quotation`

---

<a id="e-crm-238"></a>

### E-CRM-238 · Lead has a lost quotation

`calculation` · trigger `called-by: lead status` · applies to Lead, Quotation · confidence high

The test returns a submitted Quotation (`docstatus` 1) whose `party_name` equals the lead name and whose `status` is Lost. The kind of party quoted is not filtered.

**Evidence** [lead.py L261–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L261-L262) `Lead.has_lost_quotation`

---

<a id="e-crm-239"></a>

### E-CRM-239 · Contact handling before a lead is inserted

`automation` · trigger `before_insert` · applies to Lead, Contact · confidence high

Only when CRM Settings `auto_creation_of_contact` is on: if `utm_source` is Existing Customer and a `customer` is chosen and that customer has a linked contact, the first such contact is reused. Otherwise a new contact is created from the lead. This runs before the lead is validated, and building a new contact first fills the lead name if it is missing, which can itself refuse the insert.

**Settings**

- CRM Settings `auto_creation_of_contact`.

**Evidence** [lead.py L114–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L114-L126) `Lead.before_insert`; [lead.py L277–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L277-L280) `Lead.create_contact`; [document.py L733–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L733-L739) `Document.insert`

---

<a id="e-crm-240"></a>

### E-CRM-240 · Name parts from a full name

`defaulting` · trigger `before_insert` · applies to Lead · confidence high

Before insert, when `lead_name` is set but first, middle and last name are all empty, the full name is parsed into the three parts. This happens after contact handling, and it is skipped when an existing customer contact was found and reused, because the hook returns at that point. The name is split on whitespace: the first word is the first name, the last word is the last name when there are at least two words, and any words between form the middle name.

**Evidence** [lead.py L114–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L114-L130) `Lead.before_insert`; [customer.py L1223–1230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1223-L1230) `parse_full_name`

---
