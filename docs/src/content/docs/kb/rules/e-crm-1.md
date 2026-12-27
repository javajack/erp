---
title: "E-CRM: rules 001 to 120"
description: "Rule catalogue for CRM, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [CRM](/kb/setup-crm/e-crm/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-crm-001"></a>

### E-CRM-001 · Appointment: customer and time fields

`data-model` · trigger `document definition` · applies to Appointment · confidence high

An Appointment requires `customer_name`, `scheduled_time`, `customer_email` (an email value) and a `status` of Open, Unverified or Closed. Phone number, Skype and free text details (`customer_details`) are optional. The definition gives `status` no default. None of the other listed fields is mandatory.

**Evidence** [appointment.json L36–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L36-L72) `<module>`; [appointment.json L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L85-L91) `<module>`; [appointment.py L25–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L25-L47) `<module>`

---

<a id="e-crm-002"></a>

### E-CRM-002 · Appointment: linked records and portal flags

`data-model` · trigger `document definition` · applies to Appointment · confidence high

The calendar event link is read-only and not copied. The party is a dynamic link typed by `appointment_with`. `created_through_portal` is read-only, set only once and off by default; `email_verified` is read-only, off by default and shown only for portal bookings. The `verification_token` is hidden, read-only and not copied.

**Evidence** [appointment.json L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L73-L80) `<module>`; [appointment.json L101–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L101-L120) `<module>`; [appointment.json L125–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L125-L141) `<module>`; [appointment.py L25–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L25-L47) `<module>`

---

<a id="e-crm-003"></a>

### E-CRM-003 · Appointment: naming and tracking

`naming` · trigger `document definition` · applies to Appointment · confidence high

Appointments are named from the customer name with the prefix APMT and a four digit running number. Changes are tracked and quick entry is offered; lists sort newest creation first.

**Evidence** [appointment.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L3-L3) `<module>`; [appointment.json L36–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L36-L42) `<module>`; [appointment.json L201–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L201-L206) `<module>`; [appointment.py L25–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L25-L47) `<module>`

---

<a id="e-crm-004"></a>

### E-CRM-004 · Booking settings: scheduling fields

`data-model` · trigger `document definition` · applies to Appointment Booking Settings · confidence high

This single settings record holds `appointment_duration` (required, default 60), `email_reminders` (off), the read-only `number_of_agents` and `enable_scheduling` (off). Availability slots, holiday list and `advance_booking_days` (default 7) are shown and required when scheduling is on, and the agent list is then required too. Scheduling itself is required when the appointment portal is enabled.

**Evidence** [appointment_booking_settings.json L32–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L32-L91) `<module>`; [appointment_booking_settings.json L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L166-L166) `<module>`; [appointment_booking_settings.json L218–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L218-L218) `<module>`; [appointment_booking_settings.py L14–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L14-L40) `<module>`

---

<a id="e-crm-005"></a>

### E-CRM-005 · Booking settings: portal fields

`data-model` · trigger `document definition` · applies to Appointment Booking Settings · confidence high

The portal switch `enable_appointment_portal` is off by default. The verification link lifetime (`verification_link_expiry_duration`) is non-negative, default 30, shown when scheduling is on and required when the portal is on. The redirect address is free text, and the action for expired unverified appointments is Mark as Closed (default) or Delete Permanently. These four are at permission level 1. The definition declares a lowest value of 15 and a highest value of 60 minutes for `verification_link_expiry_duration`.

**Settings**

- Appointment Booking Settings `enable_appointment_portal`.

**Open questions**

- No framework code enforcing the declared minimum and maximum was found; see the controller rules for any server check.

**Evidence** [appointment_booking_settings.json L108–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L108-L127) `<module>`; [appointment_booking_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L132-L138) `<module>`; [appointment_booking_settings.json L143–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L143-L150) `<module>`; [appointment_booking_settings.py L14–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L14-L40) `<module>`; [appointment_booking_settings.json L115–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L115-L127) `<module>`

---

<a id="e-crm-006"></a>

### E-CRM-006 · Slot time check in the settings form

`validation` · trigger `client` · applies to Appointment Booking Settings · confidence high

Before the settings are saved, the form refuses any availability row whose start time is later than its end time, naming the row number. Equal times pass this check.

**Refused when**

- Refused when a row starts after it ends.

**Evidence** [appointment_booking_settings.js L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.js#L1-L14) `<module>`

---

<a id="e-crm-007"></a>

### E-CRM-007 · Appointment Booking Slots rows

`data-model` · trigger `document definition` · applies to Appointment Booking Slots · confidence high

A row of this child table requires a weekday from Sunday to Saturday (`day_of_week`), a start time (`from_time`) and an end time (`to_time`). It has no permissions of its own and follows its parent record.

**Evidence** [appointment_booking_slots.json L13–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_slots/appointment_booking_slots.json#L13-L36) `<module>`; [appointment_booking_slots.py L9–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_slots/appointment_booking_slots.py#L9-L24) `<module>`

---

<a id="e-crm-008"></a>

### E-CRM-008 · Availability Of Slots rows

`data-model` · trigger `document definition` · applies to Availability Of Slots · confidence high

A row of this child table requires a weekday from Sunday to Saturday (`day_of_week`), a start time (`from_time`) and an end time (`to_time`). It has no permissions of its own and follows its parent record.

**Evidence** [availability_of_slots.json L13–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/availability_of_slots/availability_of_slots.json#L13-L36) `<module>`; [availability_of_slots.py L9–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/availability_of_slots/availability_of_slots.py#L9-L24) `<module>`

---

<a id="e-crm-009"></a>

### E-CRM-009 · CRM note rows

`data-model` · trigger `document definition` · applies to CRM Note · confidence high

A CRM note is a child row holding rich text (`note`), the user who added it (`added_by`) and the date and time (`added_on`). Rows are numbered automatically.

**Evidence** [crm_note.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_note/crm_note.json#L3-L3) `<module>`; [crm_note.json L14–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_note/crm_note.json#L14-L36) `<module>`; [crm_note.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_note/crm_note.py#L8-L24) `<module>`

---

<a id="e-crm-010"></a>

### E-CRM-010 · CRM settings: naming, lead and quotation options

`data-model` · trigger `document definition` · applies to CRM Settings · confidence high

CRM Settings is a single record. Campaigns are named by Campaign Name or Naming Series (`campaign_naming_by`), `default_valid_till` is stored as text, leads sharing an email are disallowed by default (`allow_lead_duplication_based_on_emails` off) and automatic contact creation (`auto_creation_of_contact`) is on by default.

**Evidence** [crm_settings.json L31–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L31-L37) `<module>`; [crm_settings.json L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L42-L46) `<module>`; [crm_settings.json L52–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L52-L63) `<module>`; [crm_settings.json L142–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L142-L142) `<module>`; [crm_settings.json L194–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L194-L194) `<module>`; [crm_settings.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L12-L33) `<module>`

---

<a id="e-crm-011"></a>

### E-CRM-011 · CRM settings: opportunity and communication options

`data-model` · trigger `document definition` · applies to CRM Settings · confidence high

`close_opportunity_after_days` defaults to 15. Carrying communications and comments forward, updating the timestamp on new communication and creating opportunities from the Contact Us form are all off by default.

**Evidence** [crm_settings.json L69–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L69-L75) `<module>`; [crm_settings.json L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L90-L96) `<module>`; [crm_settings.json L101–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L101-L113) `<module>`; [crm_settings.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L12-L33) `<module>`

---

<a id="e-crm-012"></a>

### E-CRM-012 · CRM settings: Frappe CRM synchronisation

`data-model` · trigger `document definition` · applies to CRM Settings · confidence high

Synchronisation with a remote Frappe CRM site (`enable_frappe_crm_data_synchronization`) is off by default. The list of allowed users (`allowed_users`) is hidden in the definition; both fields are at permission level 1.

**Evidence** [crm_settings.json L123–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L123-L137) `<module>`; [crm_settings.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L12-L33) `<module>`

---

<a id="e-crm-013"></a>

### E-CRM-013 · Allowed users shown when a remote CRM is synced

`validation` · trigger `client` · applies to CRM Settings · confidence high

The settings form shows and requires `allowed_users` only when data synchronisation is on and the crm application is not installed on the site; an alert is shown when the switch is turned on in that case. This requirement exists only in the form.

**Evidence** [crm_settings.js L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.js#L4-L36) `<module>`

---

<a id="e-crm-014"></a>

### E-CRM-014 · Campaign definition

`data-model` · trigger `document definition` · applies to Campaign · confidence high

A Campaign requires `campaign_name` and has a series SAL-CAM-.YYYY.- that can be set only once, a table of email schedules and a description. It may be renamed and imported.

**Evidence** [campaign.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.json#L3-L5) `<module>`; [campaign.json L28–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.json#L28-L42) `<module>`; [campaign.json L48–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.json#L48-L53) `<module>`; [campaign.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.json#L58-L66) `<module>`; [campaign.py L9–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L9-L26) `<module>`

---

<a id="e-crm-015"></a>

### E-CRM-015 · Campaign form: series visibility and lead shortcut

`automation` · trigger `client` · applies to Campaign · confidence high

On a new campaign the naming series is shown only when campaign naming is set to Naming Series. A saved campaign has a View Leads button that looks up the marketing campaign record mirroring it and opens the lead list filtered by `utm_campaign`.

**Evidence** [campaign.js L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.js#L4-L36) `<module>`

---

<a id="e-crm-016"></a>

### E-CRM-016 · Campaign email schedule rows

`data-model` · trigger `document definition` · applies to Campaign Email Schedule · confidence high

Each row of a campaign schedule requires the number of days after which to send (`send_after_days`, a whole number) and an Email Template.

**Evidence** [campaign_email_schedule.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign_email_schedule/campaign_email_schedule.json#L12-L28) `<module>`; [campaign_email_schedule.py L9–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign_email_schedule/campaign_email_schedule.py#L9-L23) `<module>`

---

<a id="e-crm-017"></a>

### E-CRM-017 · Competitor definition

`data-model` · trigger `document definition` · applies to Competitor · confidence high

A Competitor is named by its required, unique `competitor_name` and may hold a website address. It can be renamed.

**Evidence** [competitor.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor/competitor.json#L3-L4) `<module>`; [competitor.json L14–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor/competitor.json#L14-L29) `<module>`; [competitor.json L82–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor/competitor.json#L82-L82) `<module>`; [competitor.py L8–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor/competitor.py#L8-L19) `<module>`

---

<a id="e-crm-018"></a>

### E-CRM-018 · Competitor rows

`data-model` · trigger `document definition` · applies to Competitor Detail · confidence high

Competitor Detail is a child table used to list competitors on another record. Each row links one `competitor`, which is mandatory.

**Evidence** [competitor_detail.json L12–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor_detail/competitor_detail.json#L12-L22) `<module>`; [competitor_detail.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor_detail/competitor_detail.py#L8-L21) `<module>`

---

<a id="e-crm-019"></a>

### E-CRM-019 · Contract: party and status fields

`data-model` · trigger `document definition` · applies to Contract · confidence high

A Contract requires `party_type` (Customer by default, Supplier or Employee) and `party_name`. `status` (Unsigned, Active, Inactive, Cancelled) and `fulfilment_status` (N/A, Unfulfilled, Partially Fulfilled, Fulfilled, Lapsed) are hidden, not copied and changeable after submit, as is `is_signed` (off by default). The full party name is read-only. It also holds `party_user` (a link to a User) and the optional dates `start_date` and `end_date`.

**Evidence** [contract.json L47–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L47-L62) `<module>`; [contract.json L67–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L67-L102) `<module>`; [contract.json L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L108-L112) `<module>`; [contract.json L117–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L117-L121) `<module>`; [contract.json L252–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L252-L257) `<module>`; [contract.py L20–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L20-L56) `<module>`; [contract.json L75–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L75-L80) `<module>`; [contract.json L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L108-L112) `<module>`; [contract.json L117–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L117-L121) `<module>`; [contract.json L252–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L252-L257) `<module>`

---

<a id="e-crm-020"></a>

### E-CRM-020 · Contract: signature fields

`data-model` · trigger `document definition` · applies to Contract · confidence high

The signee block is shown only when the contract is signed. `signee`, `signed_on` and the read-only `ip_address` may change after submit and are not copied; there is also a company signature field and a read-only signing user (`signed_by_company`).

**Evidence** [contract.json L122–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L122-L143) `<module>`; [contract.json L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L148-L155) `<module>`; [contract.json L235–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L235-L246) `<module>`; [contract.py L20–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L20-L56) `<module>`

---

<a id="e-crm-021"></a>

### E-CRM-021 · Contract: terms, fulfilment and linked document

`data-model` · trigger `document definition` · applies to Contract · confidence high

Contract terms are required; a template is optional. With `requires_fulfilment` on (off by default) a deadline and a checklist of terms are shown, the checklist being editable after submit. A contract may point to a Quotation, Project, Sales Order, Purchase Order, Sales Invoice or Purchase Invoice. An amended contract records its source in the read-only, not copied `amended_from`.

**Evidence** [contract.json L163–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L163-L175) `<module>`; [contract.json L181–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L181-L200) `<module>`; [contract.json L207–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L207-L212) `<module>`; [contract.json L217–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L217-L234) `<module>`; [contract.py L20–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L20-L56) `<module>`; [contract.json L226–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L226-L234) `<module>`

---

<a id="e-crm-022"></a>

### E-CRM-022 · Contract: naming and lifecycle

`naming` · trigger `document definition` · applies to Contract · confidence high

Contracts are numbered CON-.YYYY.-.##### , can be submitted, track changes and views, can be renamed and imported, and are titled by party name.

**Evidence** [contract.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L3-L5) `<module>`; [contract.json L67–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L67-L74) `<module>`; [contract.json L261–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L261-L261) `<module>`; [contract.json L337–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L337-L339) `<module>`; [contract.py L20–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L20-L56) `<module>`

---

<a id="e-crm-023"></a>

### E-CRM-023 · Contract form: applying a template

`defaulting` · trigger `client` · applies to Contract · confidence high

Choosing a template fetches its rendered terms and fulfilment flag into the contract. When fulfilment is required, each template term is appended to the checklist; rows already there are not removed.

**Porting notes**

- The form script reads `requires_fulfilment` right after asking for it to be set, without awaiting that write; an implementation must make sure the template value is in place before the check.

**Evidence** [contract.js L5–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.js#L5-L32) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-crm-024"></a>

### E-CRM-024 · Contract form: party full name

`defaulting` · trigger `client` · applies to Contract · confidence high

Choosing the party fills `party_full_name` from the name field of the chosen party type (for example the customer name).

**Evidence** [contract.js L33–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.js#L33-L38) `<module>`

---

<a id="e-crm-025"></a>

### E-CRM-025 · Contract list indicators

`report` · trigger `client` · applies to Contract · confidence high

The list shows Unsigned in red, Active in green and Inactive in gray; other statuses have no custom indicator.

**Evidence** [contract_list.js L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract_list.js#L1-L12) `<module>`

---

<a id="e-crm-026"></a>

### E-CRM-026 · Contract fulfilment checklist rows

`data-model` · trigger `document definition` · applies to Contract Fulfilment Checklist · confidence high

A checklist row holds the requirement text, notes and a `fulfilled` tick (off by default). Tick and notes may be changed after submit. The child type is itself marked submittable. It also has the read-only, not copied `amended_from`. The requirement text is not mandatory.

**Evidence** [contract_fulfilment_checklist.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_fulfilment_checklist/contract_fulfilment_checklist.json#L16-L23) `<module>`; [contract_fulfilment_checklist.json L28–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_fulfilment_checklist/contract_fulfilment_checklist.json#L28-L33) `<module>`; [contract_fulfilment_checklist.json L38–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_fulfilment_checklist/contract_fulfilment_checklist.json#L38-L56) `<module>`; [contract_fulfilment_checklist.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_fulfilment_checklist/contract_fulfilment_checklist.py#L8-L24) `<module>`; [contract_fulfilment_checklist.json L45–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_fulfilment_checklist/contract_fulfilment_checklist.json#L45-L53) `<module>`

---

<a id="e-crm-027"></a>

### E-CRM-027 · Contract Template definition

`data-model` · trigger `document definition` · applies to Contract Template · confidence high

A template is named by its unique `title` and holds terms text that may use templating placeholders for contract fields, a `requires_fulfilment` flag (off) and, when on, a list of fulfilment terms.

**Evidence** [contract_template.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.json#L3-L4) `<module>`; [contract_template.json L19–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.json#L19-L29) `<module>`; [contract_template.json L34–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.json#L34-L46) `<module>`; [contract_template.json L51–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.json#L51-L56) `<module>`; [contract_template.py L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.py#L12-L29) `<module>`

---

<a id="e-crm-028"></a>

### E-CRM-028 · Contract template term rows

`data-model` · trigger `document definition` · applies to Contract Template Fulfilment Terms · confidence high

Contract Template Fulfilment Terms is a child table of a Contract Template. Each row holds the text of one fulfilment `requirement`, which is not mandatory.

**Evidence** [contract_template_fulfilment_terms.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template_fulfilment_terms/contract_template_fulfilment_terms.json#L11-L18) `<module>`; [contract_template_fulfilment_terms.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template_fulfilment_terms/contract_template_fulfilment_terms.py#L8-L21) `<module>`

---

<a id="e-crm-029"></a>

### E-CRM-029 · Email Campaign fields

`data-model` · trigger `document definition` · applies to Email Campaign · confidence high

An Email Campaign requires the Campaign, a `start_date`, the recipient type `email_campaign_for` (Lead by default, Contact or Email Group) and the `recipient`. `status` (Scheduled, In Progress, Completed, Unsubscribed) and `end_date` are read-only; the sender defaults to the current user.

**Evidence** [email_campaign.json L21–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.json#L21-L35) `<module>`; [email_campaign.json L40–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.json#L40-L74) `<module>`; [email_campaign.py L13–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L13-L29) `<module>`

---

<a id="e-crm-030"></a>

### E-CRM-030 · Email Campaign naming

`naming` · trigger `document definition` · applies to Email Campaign · confidence high

Email campaigns are named MAIL-CAMP with the year and a five digit number.

**Evidence** [email_campaign.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.json#L3-L3) `<module>`; [email_campaign.json L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.json#L21-L28) `<module>`; [email_campaign.py L13–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L13-L29) `<module>`

---

<a id="e-crm-031"></a>

### E-CRM-031 · Email Campaign form and list

`automation` · trigger `client` · applies to Email Campaign · confidence high

Changing the recipient type clears the recipient. The list colours Unsubscribed red, Scheduled blue, In Progress orange and Completed green.

**Evidence** [email_campaign.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.js#L4-L8) `<module>`; [email_campaign_list.js L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign_list.js#L1-L11) `<module>`

---

<a id="e-crm-032"></a>

### E-CRM-032 · Allowed user rows

`data-model` · trigger `document definition` · applies to Frappe CRM Allowed User · confidence high

Each row names one required User allowed to drive the remote CRM integration.

**Evidence** [frappe_crm_allowed_user.json L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/frappe_crm_allowed_user/frappe_crm_allowed_user.json#L12-L19) `<module>`; [frappe_crm_allowed_user.json L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/frappe_crm_allowed_user/frappe_crm_allowed_user.json#L23-L23) `<module>`; [frappe_crm_allowed_user.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/frappe_crm_allowed_user/frappe_crm_allowed_user.py#L8-L21) `<module>`

---

<a id="e-crm-033"></a>

### E-CRM-033 · Lead: identity and naming

`data-model` · trigger `document definition` · applies to Lead · confidence high

A Lead uses the series CRM-LEAD-.YYYY.-, set only once and not copied. `company_name` is required when there is no first name, and `first_name` when there is no company name. `lead_name` is read-only and shown only on saved records; `title` is hidden and read-only. The lead also has `salutation` (a link), `middle_name`, `last_name`, `job_title`, `gender` (a link), a hidden attached `image` and a `company` link whose last chosen value is remembered.

**Evidence** [lead.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L6-L6) `<module>`; [lead.json L88–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L88-L120) `<module>`; [lead.json L161–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L161-L172) `<module>`; [lead.json L183–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L183-L189) `<module>`; [lead.json L308–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L308-L315) `<module>`; [lead.json L322–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L322-L339) `<module>`; [lead.json L422–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L422-L428) `<module>`; [lead.json L622–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L622-L622) `<module>`; [lead.json L630–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L630-L630) `<module>`; [lead.py L22–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L22-L87) `<module>`; [lead.json L161–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L161-L166) `<module>`; [lead.json L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L329-L333) `<module>`; [lead.json L334–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L334-L339) `<module>`; [lead.json L422–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L422-L428) `<module>`; [lead.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L167-L172) `<module>`; [lead.json L183–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L183-L189) `<module>`; [lead.json L268–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L268-L276) `<module>`

---

<a id="e-crm-034"></a>

### E-CRM-034 · Lead: contact and location fields

`data-model` · trigger `document definition` · applies to Lead · confidence high

A Lead holds an email (`email_id`), mobile, phone with extension, WhatsApp number, fax, website, city, state, country and language. Address and contact panels are display areas. It also holds `territory`, a link to Territory. The two panels are read-only.

**Evidence** [lead.json L121–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L121-L131) `<module>`; [lead.json L195–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L195-L200) `<module>`; [lead.json L205–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L205-L235) `<module>`; [lead.json L277–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L277-L283) `<module>`; [lead.json L316–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L316-L321) `<module>`; [lead.json L350–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L350-L355) `<module>`; [lead.json L364–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L364-L368) `<module>`; [lead.json L491–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L491-L506) `<module>`; [lead.py L22–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L22-L87) `<module>`; [lead.json L284–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L284-L295) `<module>`; [lead.json L195–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L195-L200) `<module>`; [lead.json L205–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L205-L210) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-035"></a>

### E-CRM-035 · Lead: ownership, status and qualification

`data-model` · trigger `document definition` · applies to Lead · confidence high

`status` is required, not copied, default Lead, with values Lead, Open, Replied, Opportunity, Quotation, Lost Quotation, Interested, Converted and Do Not Contact. The owner defaults to the current user. The customer link is shown only when `utm_source` is Existing Customer. Qualification status is Unqualified, In Process or Qualified, with who and when. Disabled, unsubscribed and newsletter flags are off by default.

**Evidence** [lead.json L137–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L137-L160) `<module>`; [lead.json L173–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L173-L182) `<module>`; [lead.json L268–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L268-L276) `<module>`; [lead.json L284–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L284-L307) `<module>`; [lead.json L391–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L391-L407) `<module>`; [lead.json L481–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L481-L486) `<module>`; [lead.py L22–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L22-L87) `<module>`

---

<a id="e-crm-036"></a>

### E-CRM-036 · Lead: segmentation and campaign fields

`data-model` · trigger `document definition` · applies to Lead · confidence high

A Lead can be classed by type (Client, Channel Partner, Consultant), market segment, industry, request type, employee band from 1-10 to 1000+ and annual revenue, and carries the marketing fields `utm_source`, `utm_medium`, `utm_campaign` and `utm_content`. The notes table is hidden and not copied. The activities and notes tabs are shown only once the lead has been saved.

**Evidence** [lead.json L236–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L236-L267) `<module>`; [lead.json L340–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L340-L345) `<module>`; [lead.json L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L429-L433) `<module>`; [lead.json L473–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L473-L480) `<module>`; [lead.json L517–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L517-L545) `<module>`; [lead.py L22–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L22-L87) `<module>`; [lead.json L434–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L434-L439) `<module>`; [lead.json L375–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L375-L380) `<module>`

---

<a id="e-crm-037"></a>

### E-CRM-037 · Lead: inbound email and import behaviour

`integration` · trigger `document definition` · applies to Lead · confidence high

Leads can receive email: the sender field is `email_id` and the subject field `title`. Events show in the timeline, and records may be renamed and imported. The sender name field is `lead_name`, searches also use `lead_name`, `lead_owner` and `status`, and leads appear in global search.

**Evidence** [lead.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L3-L5) `<module>`; [lead.json L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L12-L12) `<module>`; [lead.json L121–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L121-L131) `<module>`; [lead.json L556–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L556-L556) `<module>`; [lead.json L623–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L623-L623) `<module>`; [lead.json L629–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L629-L629) `<module>`; [lead.py L22–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L22-L87) `<module>`; [lead.json L624–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L624-L624) `<module>`; [lead.json L622–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L622-L622) `<module>`; [lead.json L625–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L625-L625) `<module>`

---

<a id="e-crm-038"></a>

### E-CRM-038 · Lost Reason Detail rows

`data-model` · trigger `document definition` · applies to Lost Reason Detail · confidence high

Lost Reason Detail is a child table. Each row links one Opportunity Lost Reason through `lost_reason`, and the link is not mandatory.

**Evidence** [lost_reason_detail.json L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lost_reason_detail/lost_reason_detail.json#L11-L19) `<module>`; [lost_reason_detail.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lost_reason_detail/lost_reason_detail.py#L8-L21) `<module>`

---

<a id="e-crm-039"></a>

### E-CRM-039 · Market Segment definition

`data-model` · trigger `document definition` · applies to Market Segment · confidence high

A Market Segment is named by its unique `market_segment` text and can be renamed. Its name is shown translated.

**Evidence** [market_segment.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/market_segment/market_segment.json#L3-L4) `<module>`; [market_segment.json L13–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/market_segment/market_segment.json#L13-L18) `<module>`; [market_segment.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/market_segment/market_segment.py#L8-L18) `<module>`; [market_segment.json L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/market_segment/market_segment.json#L66-L66) `<module>`

---

<a id="e-crm-040"></a>

### E-CRM-040 · Opportunity: party and identity fields

`data-model` · trigger `document definition` · applies to Opportunity · confidence high

An Opportunity requires a series (CRM-OPP-.YYYY.-, set once), the party type `opportunity_from`, the party `party_name`, a `company` and a `transaction_date` (default today). `status` is required, not copied, default Open, with values Open, Quotation, Converted, Lost, Replied and Closed. Customer name and title are hidden. An `amended_from` field (read-only, not copied) is also defined, although the type is not marked submittable.

**Evidence** [opportunity.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L6-L6) `<module>`; [opportunity.json L102–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L102-L146) `<module>`; [opportunity.json L153–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L153-L183) `<module>`; [opportunity.json L345–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L345-L380) `<module>`; [opportunity.json L502–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L502-L507) `<module>`; [opportunity.json L704–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L704-L704) `<module>`; [opportunity.json L712–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L712-L712) `<module>`; [opportunity.py L35–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L35-L103) `<module>`; [opportunity.json L368–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L368-L380) `<module>`

---

<a id="e-crm-041"></a>

### E-CRM-041 · Opportunity: value and pipeline fields

`data-model` · trigger `document definition` · applies to Opportunity · confidence high

`sales_stage` defaults to Prospecting and `probability` to 100. The amount is in the document currency; `base_opportunity_amount`, `base_total` (company currency) and `total` are read-only. Expected closing date is not copied. The record also has the links `opportunity_type`, `opportunity_owner` (a User), `sales_stage` and `currency`, and the number `conversion_rate`; none of these is mandatory or read-only in the definition.

**Evidence** [opportunity.json L199–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L199-L205) `<module>`; [opportunity.json L211–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L211-L223) `<module>`; [opportunity.json L228–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L228-L241) `<module>`; [opportunity.json L248–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L248-L253) `<module>`; [opportunity.json L403–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L403-L410) `<module>`; [opportunity.json L416–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L416-L435) `<module>`; [opportunity.py L35–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L35-L103) `<module>`; [opportunity.json L160–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L160-L169) `<module>`; [opportunity.json L502–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L502-L507) `<module>`; [opportunity.json L211–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L211-L216) `<module>`; [opportunity.json L431–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L431-L435) `<module>`

---

<a id="e-crm-042"></a>

### E-CRM-042 · Opportunity: lost information

`data-model` · trigger `document definition` · applies to Opportunity · confidence high

The lost section is shown when status is Lost. `lost_reasons` and `competitors` are read-only lists, the detailed reason (`order_lost_reason`) is read-only and not copied, the lost date `lost_on` is hidden, and `first_response_time` is a read-only duration.

**Evidence** [opportunity.json L184–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L184-L198) `<module>`; [opportunity.json L381–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L381-L396) `<module>`; [opportunity.json L440–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L440-L445) `<module>`; [opportunity.json L450–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L450-L456) `<module>`; [opportunity.py L35–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L35-L103) `<module>`

---

<a id="e-crm-043"></a>

### E-CRM-043 · Opportunity: contact, address and profile fields

`data-model` · trigger `document definition` · applies to Opportunity · confidence high

Address and contact links are shown once a party is chosen; customer group and contact display only for a Customer party. The address link and its text are hidden. The record also keeps email, mobile, job title, company size, revenue, industry, segment, website and location.

**Evidence** [opportunity.json L260–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L260-L296) `<module>`; [opportunity.json L301–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L301-L330) `<module>`; [opportunity.json L466–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L466-L488) `<module>`; [opportunity.json L508–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L508-L512) `<module>`; [opportunity.json L571–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L571-L575) `<module>`; [opportunity.json L609–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L609-L624) `<module>`; [opportunity.py L35–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L35-L103) `<module>`

---

<a id="e-crm-044"></a>

### E-CRM-044 · Opportunity: phones, campaign, notes and inbound email

`data-model` · trigger `document definition` · applies to Opportunity · confidence high

Phone, extension, WhatsApp, language and the marketing fields `utm_source`, `utm_medium`, `utm_campaign`, `utm_content` are optional; the notes table is hidden. The record can be renamed and imported, receives email through `contact_email` and `title`, tracks views and timelines on `party_name`. The activities, notes and dashboard tabs are shown only once the record has been saved.

**Evidence** [opportunity.json L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L4-L5) `<module>`; [opportunity.json L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L13-L13) `<module>`; [opportunity.json L397–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L397-L402) `<module>`; [opportunity.json L517–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L517-L533) `<module>`; [opportunity.json L601–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L601-L608) `<module>`; [opportunity.json L629–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L629-L659) `<module>`; [opportunity.json L705–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L705-L705) `<module>`; [opportunity.json L710–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L710-L713) `<module>`; [opportunity.py L35–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L35-L103) `<module>`; [opportunity.json L565–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L565-L570) `<module>`; [opportunity.json L554–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L554-L559) `<module>`; [opportunity.json L547–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L547-L553) `<module>`

---

<a id="e-crm-045"></a>

### E-CRM-045 · Opportunity item rows

`data-model` · trigger `document definition` · applies to Opportunity Item · confidence high

An item row holds item, quantity (default 1), unit, name and description. `rate` is required; `amount`, `base_rate` and `base_amount` are required and read-only, the base ones in company currency. Group, brand and image are hidden, the image fetched from the item. The item code and quantity are not mandatory in the definition.

**Evidence** [opportunity_item.json L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L28-L36) `<module>`; [opportunity_item.json L41–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L41-L69) `<module>`; [opportunity_item.json L76–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L76-L99) `<module>`; [opportunity_item.json L104–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L104-L125) `<module>`; [opportunity_item.json L131–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L131-L139) `<module>`; [opportunity_item.json L144–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L144-L166) `<module>`; [opportunity_item.py L8–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.py#L8-L32) `<module>`; [opportunity_item.json L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L28-L36) `<module>`; [opportunity_item.json L41–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L41-L49) `<module>`

---

<a id="e-crm-046"></a>

### E-CRM-046 · Opportunity Lost Reason definition

`data-model` · trigger `document definition` · applies to Opportunity Lost Reason · confidence high

A lost reason is named by its unique `lost_reason` text and can be renamed.

**Evidence** [opportunity_lost_reason.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason/opportunity_lost_reason.json#L3-L4) `<module>`; [opportunity_lost_reason.json L13–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason/opportunity_lost_reason.json#L13-L18) `<module>`; [opportunity_lost_reason.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason/opportunity_lost_reason.py#L8-L18) `<module>`

---

<a id="e-crm-047"></a>

### E-CRM-047 · Opportunity lost reason rows

`data-model` · trigger `document definition` · applies to Opportunity Lost Reason Detail · confidence high

A child row linking one Opportunity Lost Reason, used on lost opportunities.

**Evidence** [opportunity_lost_reason_detail.json L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason_detail/opportunity_lost_reason_detail.json#L11-L19) `<module>`; [opportunity_lost_reason_detail.py L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason_detail/opportunity_lost_reason_detail.py#L9-L22) `<module>`

---

<a id="e-crm-048"></a>

### E-CRM-048 · Opportunity Type definition

`data-model` · trigger `document definition` · applies to Opportunity Type · confidence high

The name of an Opportunity Type is typed by the user; it has an optional description and can be imported. Its name is shown translated.

**Evidence** [opportunity_type.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_type/opportunity_type.json#L3-L4) `<module>`; [opportunity_type.json L15–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_type/opportunity_type.json#L15-L20) `<module>`; [opportunity_type.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_type/opportunity_type.py#L8-L18) `<module>`; [opportunity_type.json L70–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_type/opportunity_type.json#L70-L70) `<module>`

---

<a id="e-crm-049"></a>

### E-CRM-049 · Prospect fields

`data-model` · trigger `document definition` · applies to Prospect · confidence high

A Prospect is named by its unique `company_name` and requires a `company`. It holds industry, segment, customer group, territory, employee band from 1-10 to 1000+, annual revenue, fax, website and owner. It can be renamed and shows events in its timeline. The definition does not flag `company_name` as mandatory, although it names the record. `annual_revenue` takes its currency from a field called currency, which the Prospect definition does not have.

**Evidence** [prospect.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L3-L5) `<module>`; [prospect.json L45–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L45-L78) `<module>`; [prospect.json L83–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L83-L112) `<module>`; [prospect.json L141–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L141-L147) `<module>`; [prospect.json L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L269-L269) `<module>`; [prospect.py L15–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L15-L42) `<module>`; [prospect.json L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L45-L50) `<module>`; [prospect.json L89–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L89-L95) `<module>`

---

<a id="e-crm-050"></a>

### E-CRM-050 · Prospect related tables

`data-model` · trigger `document definition` · applies to Prospect · confidence high

A Prospect carries a table of leads, a table of opportunities and a hidden notes table that is not copied. The address and contact section and the activities and notes tabs are shown only once the record has been saved.

**Evidence** [prospect.json L168–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L168-L173) `<module>`; [prospect.json L183–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L183-L187) `<module>`; [prospect.json L212–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L212-L219) `<module>`; [prospect.py L15–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L15-L42) `<module>`; [prospect.json L135–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L135-L140) `<module>`; [prospect.json L157–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L157-L162) `<module>`; [prospect.json L128–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L128-L134) `<module>`

---

<a id="e-crm-051"></a>

### E-CRM-051 · Prospect lead rows

`data-model` · trigger `document definition` · applies to Prospect Lead · confidence high

Each row requires a Lead and shows its name, status, email and mobile number read-only, fetched from the lead, plus the lead owner, also fetched.

**Evidence** [prospect_lead.json L17–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_lead/prospect_lead.json#L17-L63) `<module>`; [prospect_lead.json L68–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_lead/prospect_lead.json#L68-L78) `<module>`; [prospect_lead.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_lead/prospect_lead.py#L8-L26) `<module>`

---

<a id="e-crm-052"></a>

### E-CRM-052 · Prospect opportunity rows

`data-model` · trigger `document definition` · applies to Prospect Opportunity · confidence high

Each row links an Opportunity and fetches from it the amount, sales stage, probability, expected closing date, currency, owner (`deal_owner`) and contact person. The opportunity link is not mandatory, and the fetched values are not flagged read-only.

**Evidence** [prospect_opportunity.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_opportunity/prospect_opportunity.json#L3-L3) `<module>`; [prospect_opportunity.json L20–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_opportunity/prospect_opportunity.json#L20-L67) `<module>`; [prospect_opportunity.json L72–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_opportunity/prospect_opportunity.json#L72-L89) `<module>`; [prospect_opportunity.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_opportunity/prospect_opportunity.py#L8-L29) `<module>`

---

<a id="e-crm-053"></a>

### E-CRM-053 · Sales Stage definition

`data-model` · trigger `document definition` · applies to Sales Stage · confidence high

A Sales Stage is named by its unique `stage_name` and can be renamed. Its name is shown translated.

**Evidence** [sales_stage.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/sales_stage/sales_stage.json#L3-L4) `<module>`; [sales_stage.json L15–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/sales_stage/sales_stage.json#L15-L20) `<module>`; [sales_stage.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/sales_stage/sales_stage.py#L8-L18) `<module>`; [sales_stage.json L67–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/sales_stage/sales_stage.json#L67-L67) `<module>`

---

<a id="e-crm-054"></a>

### E-CRM-054 · Appointment role permissions

`permission` · trigger `document definition` · applies to Appointment · confidence high

The role permissions of Appointment are as follows. System Manager: read, write, create, delete, report, export, print, email, share; Sales Manager: read, write, create, delete, report, export, print, email, share; Sales User: read, write, create, report, export, print, email, share; Employee: read, write, create, delete, report, export, print, email, share (only records the user owns). A right not listed for a role is not granted by this definition.

**Evidence** [appointment.json L151–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L151-L200) `<module>`; [appointment.py L25–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L25-L47) `<module>`

---

<a id="e-crm-055"></a>

### E-CRM-055 · Appointment Booking Settings role permissions

`permission` · trigger `document definition` · applies to Appointment Booking Settings · confidence high

The role permissions of Appointment Booking Settings are as follows. System Manager: read, write, create, delete, print, email, share; HR Manager: read, write, create, print, email, share; Sales Manager: read, write, create, delete, print, email, share; System Manager (fields at level 1): read, write, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [appointment_booking_settings.json L173–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L173-L212) `<module>`; [appointment_booking_settings.py L14–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.py#L14-L40) `<module>`

---

<a id="e-crm-056"></a>

### E-CRM-056 · CRM Settings role permissions

`permission` · trigger `document definition` · applies to CRM Settings · confidence high

The role permissions of CRM Settings are as follows. System Manager: read, write, create, print, email, share; Sales Manager: read, write, create, delete, print, email, share; Sales Master Manager: read, write, create, delete, print, email, share; System Manager (fields at level 1): read, write, delete, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [crm_settings.json L149–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L149-L189) `<module>`; [crm_settings.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.py#L12-L33) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-057"></a>

### E-CRM-057 · Campaign role permissions

`permission` · trigger `document definition` · applies to Campaign · confidence high

The role permissions of Campaign are as follows. Sales Manager: read, write, create, delete, report, export, import, print, email; Sales User: read, report, print, email; Sales Master Manager: read, write, create, delete, report, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [campaign.json L76–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.json#L76-L107) `<module>`; [campaign.py L9–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.py#L9-L26) `<module>`

---

<a id="e-crm-058"></a>

### E-CRM-058 · Competitor role permissions

`permission` · trigger `document definition` · applies to Competitor · confidence high

The role permissions of Competitor are as follows. Sales Master Manager: read, write, create, delete, report, export, print, email, share; Sales User: read; Sales Manager: read; Maintenance Manager: read; Maintenance User: read. A right not listed for a role is not granted by this definition.

**Evidence** [competitor.json L48–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor/competitor.json#L48-L77) `<module>`; [competitor.py L8–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor/competitor.py#L8-L19) `<module>`

---

<a id="e-crm-059"></a>

### E-CRM-059 · Contract role permissions

`permission` · trigger `document definition` · applies to Contract · confidence high

The role permissions of Contract are as follows. Sales Manager: read, write, create, delete, submit, cancel, amend, report, export, print, email, share; Purchase Manager: read, write, create, delete, submit, cancel, amend, report, export, print, email, share; HR Manager: read, write, create, delete, submit, cancel, amend, report, export, print, email, share; System Manager: read, write, create, delete, submit, cancel, amend, report, export, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [contract.json L269–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L269-L330) `<module>`; [contract.py L20–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L20-L56) `<module>`

---

<a id="e-crm-060"></a>

### E-CRM-060 · Contract Template role permissions

`permission` · trigger `document definition` · applies to Contract Template · confidence high

The role permissions of Contract Template are as follows. System Manager: read, write, create, delete, report, export, print, email, share; Sales Manager: read, report, export, print, email, share; Purchase Manager: read, report, export, print, email, share; HR Manager: read, report, export, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [contract_template.json L65–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.json#L65-L105) `<module>`; [contract_template.py L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.py#L12-L29) `<module>`

---

<a id="e-crm-061"></a>

### E-CRM-061 · Email Campaign role permissions

`permission` · trigger `document definition` · applies to Email Campaign · confidence high

The role permissions of Email Campaign are as follows. System Manager: read, write, create, delete, report, export, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [email_campaign.json L83–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.json#L83-L96) `<module>`; [email_campaign.py L13–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.py#L13-L29) `<module>`

---

<a id="e-crm-062"></a>

### E-CRM-062 · Lead role permissions

`permission` · trigger `document definition` · applies to Lead · confidence high

The role permissions of Lead are as follows. Desk User (fields at level 1): read, report; Sales User: read, write, create, report, print, email, share; Sales Manager: read, write, create, delete, report, export, import, print, email, share; System Manager: read, write, create, report, print, email, share; Sales Manager (fields at level 1): read, report; Sales User (fields at level 1): read, report; Support Team: select. A right not listed for a role is not granted by this definition.

**Evidence** [lead.json L564–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L564-L620) `<module>`; [lead.py L22–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L22-L87) `<module>`

---

<a id="e-crm-063"></a>

### E-CRM-063 · Market Segment role permissions

`permission` · trigger `document definition` · applies to Market Segment · confidence high

The role permissions of Market Segment are as follows. Sales Manager: read, write, create, delete, report, export, print, email, share; Sales User: read, report, print, email; Sales Master Manager: select, read, write, create, report, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [market_segment.json L28–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/market_segment/market_segment.json#L28-L59) `<module>`; [market_segment.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/market_segment/market_segment.py#L8-L18) `<module>`

---

<a id="e-crm-064"></a>

### E-CRM-064 · Opportunity role permissions

`permission` · trigger `document definition` · applies to Opportunity · confidence high

The role permissions of Opportunity are as follows. Sales User: read, write, create, delete, report, print, email, share; Sales Manager: read, write, create, delete, report, export, import, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [opportunity.json L677–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L677-L702) `<module>`; [opportunity.py L35–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L35-L103) `<module>`

---

<a id="e-crm-065"></a>

### E-CRM-065 · Opportunity Lost Reason role permissions

`permission` · trigger `document definition` · applies to Opportunity Lost Reason · confidence high

The role permissions of Opportunity Lost Reason are as follows. System Manager: read, write, create, delete, report, export, print, email, share; Sales User: read, write, create, delete, report, export, print, email, share; Sales Manager: read, write, create, delete, report, export, print, email, share; Sales Master Manager: read, write, create, delete, report, export, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [opportunity_lost_reason.json L27–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason/opportunity_lost_reason.json#L27-L76) `<module>`; [opportunity_lost_reason.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason/opportunity_lost_reason.py#L8-L18) `<module>`

---

<a id="e-crm-066"></a>

### E-CRM-066 · Opportunity Type role permissions

`permission` · trigger `document definition` · applies to Opportunity Type · confidence high

The role permissions of Opportunity Type are as follows. System Manager: read, write, create, delete, report, export, print, email, share; Sales Manager: read, write, create, delete, report, export, print, email, share; Sales User: read, report, export, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [opportunity_type.json L30–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_type/opportunity_type.json#L30-L64) `<module>`; [opportunity_type.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_type/opportunity_type.py#L8-L18) `<module>`

---

<a id="e-crm-067"></a>

### E-CRM-067 · Prospect role permissions

`permission` · trigger `document definition` · applies to Prospect · confidence high

The role permissions of Prospect are as follows. System Manager: read, write, create, report, export, print, email, share; Sales Manager: read, write, create, delete, report, export, print, email, share; Sales User: read, report, export, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [prospect.json L231–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L231-L264) `<module>`; [prospect.py L15–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L15-L42) `<module>`

---

<a id="e-crm-068"></a>

### E-CRM-068 · Sales Stage role permissions

`permission` · trigger `document definition` · applies to Sales Stage · confidence high

The role permissions of Sales Stage are as follows. Sales Manager: read, write, create, delete, report, export, print, email, share; Sales User: read, report, export, print, email, share; Sales Master Manager: read, report, export, print, email, share. A right not listed for a role is not granted by this definition.

**Evidence** [sales_stage.json L30–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/sales_stage/sales_stage.json#L30-L61) `<module>`; [sales_stage.py L8–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/sales_stage/sales_stage.py#L8-L18) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-069"></a>

### E-CRM-069 · Lead form: first name and owner choices

`validation` · trigger `client` · applies to Lead · confidence high

The form makes `first_name` mandatory in all cases, stricter than the definition, which allows a company name instead. The lead owner choice lists users.

**Evidence** [lead.js L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L8-L24) `<module>`

---

<a id="e-crm-070"></a>

### E-CRM-070 · Lead form: create actions

`automation` · trigger `client` · applies to Lead · confidence high

A saved lead that is not already a customer offers creating a Customer, Opportunity or Quotation. When it belongs to no prospect it also offers creating a Prospect or adding the lead to an existing one. These actions need the server-supplied load data; the same three targets (Customer, Quotation, Opportunity) are also registered as the form's document creation methods, and Customer and Quotation are opened as mapped documents built on the server.

**Evidence** [lead.js L26–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L26-L56) `<module>`; [lead.js L9–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L9-L15) `<module>`; [lead.js L89–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L89-L101) `<module>`

---

<a id="e-crm-071"></a>

### E-CRM-071 · Lead form: adding to a prospect

`automation` · trigger `client` · applies to Lead, Prospect · confidence high

The user picks a Prospect, the server method adds the lead to it and the form reloads.

**Evidence** [lead.js L57–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L57-L87) `<module>`

---

<a id="e-crm-072"></a>

### E-CRM-072 · Lead form: creating an opportunity

`automation` · trigger `client` · applies to Lead, Opportunity · confidence high

If the lead is in no prospect the dialog offers creating one, ticked by default and named from the company. If no Contact has the same first and last name it offers creating a contact, ticked by default. The chosen records are created first and then the opportunity is mapped; with nothing to ask the opportunity is mapped directly. The prospect name is shown and required only while creating a prospect is ticked. The form is reloaded before the contact search, which matches the first name, or the lead name when there is none, and the last name.

**Evidence** [lead.js L103–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L103-L191) `<module>`

---

<a id="e-crm-073"></a>

### E-CRM-073 · Lead form: prospect prefill and lead name

`defaulting` · trigger `client` · applies to Lead, Prospect · confidence high

Creating a prospect prefills company name, employee band, industry, segment, territory, fax, website, owner and notes from the lead and adds the lead as a row. Entering a company name fills an empty `lead_name` with it.

**Evidence** [lead.js L193–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L193-L218) `<module>`

---

<a id="e-crm-074"></a>

### E-CRM-074 · Lead form: notes and activities panels

`report` · trigger `client` · applies to Lead · confidence high

Notes and activities panels are drawn except on a submitted document. A saved lead also shows its addresses and contacts; on a new one that display is cleared.

**Evidence** [lead.js L220–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L220-L240) `<module>`; [lead.js L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L47-L51) `<module>`

---

<a id="e-crm-075"></a>

### E-CRM-075 · Lead list: create a prospect from selected leads

`automation` · trigger `client` · applies to Lead, Prospect · confidence high

Users who may create prospects get a list action that prefills a new Prospect from the first selected lead and adds every selected lead to it. The prefilled values are company name, employee band, industry, market segment, territory, fax, website and, as prospect owner, the lead owner.

**Evidence** [lead_list.js L10–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead_list.js#L10-L49) `<module>`

---

<a id="e-crm-076"></a>

### E-CRM-076 · Lead board: system statuses cannot be dragged

`state` · trigger `client` · applies to Lead · confidence high

On a board grouped by status a card cannot be moved into or out of Opportunity, Quotation, Lost Quotation or Converted, which are set from linked documents; a warning is shown.

**Evidence** [lead_kanban.js L1–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead_kanban.js#L1-L19) `<module>`

---

<a id="e-crm-077"></a>

### E-CRM-077 · Opportunity form: lost needs reasons

`validation` · trigger `client` · applies to Opportunity · confidence high

Choosing status Lost opens the lost dialog, and saving a Lost opportunity without lost reasons opens it again and refuses the save.

**Refused when**

- Refused when the status is Lost and no lost reason is given.

**Evidence** [opportunity.js L25–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L25-L30) `<module>`; [opportunity.js L50–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L50-L54) `<module>`

---

<a id="e-crm-078"></a>

### E-CRM-078 · Opportunity form: party selection

`defaulting` · trigger `client` · applies to Opportunity · confidence high

The party type may be Customer, Lead or Prospect, and changing it clears the party. Choosing a Customer loads the party details; choosing a Lead maps the lead into the opportunity. Choosing a Prospect loads nothing. Choosing a customer address fills the address display, and choosing a contact person loads the contact details.

**Evidence** [opportunity.js L14–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L14-L23) `<module>`; [opportunity.js L36–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L36-L71) `<module>`; [opportunity.js L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L56-L60) `<module>`

---

<a id="e-crm-079"></a>

### E-CRM-079 · Opportunity form: create actions

`automation` · trigger `client` · applies to Opportunity · confidence high

A saved opportunity whose status is not Lost offers a Supplier Quotation and a Request For Quotation (when the document has an item list), a Quotation and, unless `opportunity_from` is Customer, a Customer. Under the same condition a button to fetch the latest exchange rate appears when the currency differs from the company currency. A Lost or unsaved opportunity offers none of these.

**Evidence** [opportunity.js L78–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L78-L121) `<module>`

---

<a id="e-crm-080"></a>

### E-CRM-080 · Opportunity form: close and reopen

`state` · trigger `client` · applies to Opportunity · confidence high

On a saved draft the user can write, an Open opportunity has a Close button that sets Closed and saves; any other status has a Reopen button that clears lost reasons, sets Open and saves.

**Evidence** [opportunity.js L123–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L123-L136) `<module>`

---

<a id="e-crm-081"></a>

### E-CRM-081 · Opportunity form: exchange rate and base amount

`calculation` · trigger `client` · applies to Opportunity · confidence high

When the currency changes, or the exchange rate button is used, and the currency differs from the company currency, the form asks the server for the exchange rate without waiting for the reply. It recomputes the base opportunity amount immediately, using the rate then held in `conversion_rate`. When the reply arrives, a non-empty value is converted to a number and written to `conversion_rate`; an empty one leaves the previous rate. Writing the fetched rate does not by itself recompute the base amount in this script, so the form can show a base amount computed with the previous rate until the amount handler runs again or the server recalculates on save ([E-CRM-290](/kb/rules/e-crm-3/#e-crm-290)). When the two currencies are the same, the rate is set to 1 and hidden before the base amount is recomputed. Changing the opportunity amount recomputes the base amount with no rounding step in the form.

**Edge cases**

- After a currency change the displayed base amount can lag behind the fetched rate until it is recomputed.

**Formula**

base_opportunity_amount = opportunity_amount x conversion_rate

**Evidence** [opportunity.js L160–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L160-L196) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-crm-082"></a>

### E-CRM-082 · Opportunity form: currency labels and hidden base fields

`report` · trigger `client` · applies to Opportunity · confidence high

Amount columns are labelled with company or document currency, and base fields and the rate are hidden when both currencies are the same. The base amount, base total and rate fields are shown only when the two currencies differ, and the party field is labelled with the chosen party type.

**Evidence** [opportunity.js L198–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L198-L243) `<module>`; [opportunity.js L198–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L198-L204) `<module>`

---

<a id="e-crm-083"></a>

### E-CRM-083 · Opportunity form: line and total calculation

`calculation` · trigger `client` · applies to Opportunity, Opportunity Item · confidence high

Changing quantity or rate sets the row amount to quantity times rate, the base rate and base amount by the conversion rate, and then sums amounts into `total` and `base_total`. The recalculation is triggered only by those two fields. Missing numbers count as 0 and no rounding is applied by the script. Changing the currency or exchange rate does not recalculate existing rows.

**Porting notes**

- The row script reads the row `amount` and the totals right after asking for row values to be set, without awaiting the writes; an implementation must compute in this order: amount, company-currency values, totals.

**Formula**

amount = qty x rate; base_rate = conversion_rate x rate; base_amount = conversion_rate x amount; total = sum(amount); base_total = sum(base_amount)

**Evidence** [opportunity.js L245–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L245-L273) `<module>`

---

<a id="e-crm-084"></a>

### E-CRM-084 · Opportunity form: defaults on opening

`defaulting` · trigger `client` · applies to Opportunity · confidence high

Empty status becomes Open, and empty company and currency take the user defaults. A new record without a type gets Sales.

**Evidence** [opportunity.js L277–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L277-L293) `<module>`

---

<a id="e-crm-085"></a>

### E-CRM-085 · Opportunity form: list filters for links

`defaulting` · trigger `client` · applies to Opportunity · confidence high

Items offered are sales items, units are those of the chosen item, addresses and contacts follow the party, and parties follow the party type, a Prospect being limited to the opportunity company.

**Evidence** [opportunity.js L300–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L300-L342) `<module>`

---

<a id="e-crm-086"></a>

### E-CRM-086 · Opportunity form: item details

`defaulting` · trigger `client` · applies to Opportunity Item · confidence high

Choosing an item code calls the server and copies every returned value into the row. Several items can be added at once with quantities.

**Evidence** [opportunity.js L379–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L379-L395) `<module>`; [opportunity.js L32–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L32-L34) `<module>`

---

<a id="e-crm-087"></a>

### E-CRM-087 · Opportunity board: moving cards

`state` · trigger `client` · applies to Opportunity · confidence high

On a status board cards cannot be moved into or out of Quotation or Converted. Moving to Lost is allowed one card at a time and only through the lost dialog, which calls the server method declaring the opportunity lost; closing the dialog without declaring cancels the move.

**Evidence** [opportunity_kanban.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity_kanban.js#L1-L32) `<module>`; [opportunity_kanban.js L34–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity_kanban.js#L34-L66) `<module>`

---

<a id="e-crm-088"></a>

### E-CRM-088 · Opportunity list actions

`automation` · trigger `client` · applies to Opportunity · confidence high

The list shows Quotation in green, offers Set as Open and Set as Closed for selected records, and limits the party type filter to Customer or Lead.

**Evidence** [opportunity_list.js L1–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity_list.js#L1-L35) `<module>`

---

<a id="e-crm-089"></a>

### E-CRM-089 · Prospect form actions

`automation` · trigger `client` · applies to Prospect · confidence high

A saved prospect offers creating a Customer or an Opportunity to users allowed to create them, and shows addresses, contacts, notes and activities. The notes and activities panels are drawn on every refresh, including for a new record; addresses and contacts are cleared on a new one.

**Evidence** [prospect.js L4–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.js#L4-L56) `<module>`

---

<a id="e-crm-090"></a>

### E-CRM-090 · Appointment form

`report` · trigger `client` · applies to Appointment · confidence medium

The party type choice is limited to Customer and Lead. Buttons open the linked lead or calendar event when present.

**Porting notes**

- The definition has no lead field, so the lead button never appears.

**Evidence** [appointment.js L4–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.js#L4-L25) `<module>`

---

<a id="e-crm-091"></a>

### E-CRM-091 · Campaign Efficiency: filters

`report` · trigger `report:Campaign Efficiency` · applies to Campaign Efficiency · confidence high

The Campaign Efficiency report offers a from date and a to date, which default to the start and end of the current fiscal year.

**Evidence** [campaign_efficiency.js L3–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.js#L3-L17) `<module>`

---

<a id="e-crm-092"></a>

### E-CRM-092 · Lead Owner Efficiency: filters

`report` · trigger `report:Lead Owner Efficiency` · applies to Lead Owner Efficiency · confidence high

The Lead Owner Efficiency report offers a from date and a to date, which default to the start and end of the current fiscal year.

**Evidence** [lead_owner_efficiency.js L3–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_owner_efficiency/lead_owner_efficiency.js#L3-L17) `<module>`

---

<a id="e-crm-093"></a>

### E-CRM-093 · First Response Time for Opportunity: filters

`report` · trigger `report:First Response Time for Opportunity` · applies to First Response Time for Opportunity · confidence high

Company defaults to the user default; both dates are required, from 30 days ago to today. A line chart plots response time per creation date as a duration.

**Evidence** [first_response_time_for_opportunity.js L4–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/first_response_time_for_opportunity/first_response_time_for_opportunity.js#L4-L51) `<module>`

---

<a id="e-crm-094"></a>

### E-CRM-094 · Lead Conversion Time: filters

`report` · trigger `report:Lead Conversion Time` · applies to Lead Conversion Time · confidence high

The Lead Conversion Time report requires a from date and a to date; by default they span the 30 days up to today.

**Evidence** [lead_conversion_time.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.js#L4-L21) `<module>`

---

<a id="e-crm-095"></a>

### E-CRM-095 · Lead Details: filters

`report` · trigger `report:Lead Details` · applies to Lead Details · confidence high

Company and dates are required, the range defaulting to the last 12 months. Optional filters are lead status and territory.

**Evidence** [lead_details.js L4–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_details/lead_details.js#L4-L50) `<module>`

---

<a id="e-crm-096"></a>

### E-CRM-096 · Lost Opportunity: filters

`report` · trigger `report:Lost Opportunity` · applies to Lost Opportunity · confidence high

Company and dates are required, defaulting to the user company and the last 12 months. Optional filters are lost reason, territory, party type (Customer or Lead) and party.

**Evidence** [lost_opportunity.js L4–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lost_opportunity/lost_opportunity.js#L4-L60) `<module>`

---

<a id="e-crm-097"></a>

### E-CRM-097 · Opportunity Summary by Sales Stage: filters

`report` · trigger `report:Opportunity Summary by Sales Stage` · applies to Opportunity Summary by Sales Stage · confidence high

Rows are grouped by Opportunity Owner (default), Source or Opportunity Type, showing Number (default) or Amount. Status may be any of Open, Converted, Quotation and Replied; dates, source, type and company (user default) are optional.

**Evidence** [opportunity_summary_by_sales_stage.js L4–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/opportunity_summary_by_sales_stage/opportunity_summary_by_sales_stage.js#L4-L64) `<module>`

---

<a id="e-crm-098"></a>

### E-CRM-098 · Prospects Engaged But Not Converted: filters

`report` · trigger `report:Prospects Engaged But Not Converted` · applies to Prospects Engaged But Not Converted · confidence high

Filters are an optional lead, the number of interactions (default 1) and the minimum lead age in days (default 60).

**Evidence** [prospects_engaged_but_not_converted.js L4–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/prospects_engaged_but_not_converted/prospects_engaged_but_not_converted.js#L4-L25) `<module>`

---

<a id="e-crm-099"></a>

### E-CRM-099 · Sales Pipeline Analytics: filters

`report` · trigger `report:Sales Pipeline Analytics` · applies to Sales Pipeline Analytics · confidence high

The pipeline is shown by Owner (default) or Sales Stage, Monthly (default) or Quarterly, as Number (default) or Amount. Dates, assignee, status, company, source and type are optional. The status choice is a single value out of Open, Quotation, Converted, Replied, Lost and Closed.

**Evidence** [sales_pipeline_analytics.js L4–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.js#L4-L69) `<module>`

---

<a id="e-crm-100"></a>

### E-CRM-100 · Change tracking and submittable document types

`data-model` · trigger `document definition` · applies to Appointment, Appointment Booking Settings, Appointment Booking Slots, Availability Of Slots, CRM Note, CRM Settings, Campaign, Campaign Email Schedule, Competitor, Competitor Detail, Contract, Contract Fulfilment Checklist, Contract Template, Contract Template Fulfilment Terms, Email Campaign, Frappe CRM Allowed User, Lead, Lost Reason Detail, Market Segment, Opportunity, Opportunity Item, Opportunity Lost Reason, Opportunity Lost Reason Detail, Opportunity Type, Prospect, Prospect Lead, Prospect Opportunity, Sales Stage · confidence high

Field changes are tracked (version history) for these document types: Appointment, Appointment Booking Settings, Appointment Booking Slots, Availability Of Slots, CRM Settings, Campaign Email Schedule, Competitor, Competitor Detail, Contract, Contract Fulfilment Checklist, Contract Template, Contract Template Fulfilment Terms, Email Campaign, Lost Reason Detail, Market Segment, Opportunity Item, Opportunity Lost Reason Detail, Opportunity Type, Prospect, Prospect Lead, Sales Stage. They are not tracked for: CRM Note, Campaign, Frappe CRM Allowed User, Lead, Opportunity, Opportunity Lost Reason, Prospect Opportunity. Only Contract and Contract Fulfilment Checklist are marked submittable, and none of the CRM document types is a tree.

**Evidence** [appointment.json L206–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.json#L206-L206) `<module>`; [appointment_booking_settings.json L218–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_settings/appointment_booking_settings.json#L218-L218) `<module>`; [appointment_booking_slots.json L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment_booking_slots/appointment_booking_slots.json#L48-L48) `<module>`; [availability_of_slots.json L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/availability_of_slots/availability_of_slots.json#L48-L48) `<module>`; [crm_settings.json L194–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L194-L194) `<module>`; [campaign_email_schedule.json L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign_email_schedule/campaign_email_schedule.json#L40-L40) `<module>`; [competitor.json L82–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor/competitor.json#L82-L82) `<module>`; [competitor_detail.json L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/competitor_detail/competitor_detail.json#L33-L33) `<module>`; [contract.json L338–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L338-L338) `<module>`; [contract_fulfilment_checklist.json L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_fulfilment_checklist/contract_fulfilment_checklist.json#L68-L68) `<module>`; [contract_template.json L110–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template/contract_template.json#L110-L110) `<module>`; [contract_template_fulfilment_terms.json L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_template_fulfilment_terms/contract_template_fulfilment_terms.json#L29-L29) `<module>`; [email_campaign.json L101–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/email_campaign/email_campaign.json#L101-L101) `<module>`; [lost_reason_detail.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lost_reason_detail/lost_reason_detail.json#L31-L31) `<module>`; [market_segment.json L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/market_segment/market_segment.json#L65-L65) `<module>`; [opportunity_item.json L177–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_item/opportunity_item.json#L177-L177) `<module>`; [opportunity_lost_reason_detail.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason_detail/opportunity_lost_reason_detail.json#L31-L31) `<module>`; [opportunity_type.json L69–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_type/opportunity_type.json#L69-L69) `<module>`; [prospect.json L270–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L270-L270) `<module>`; [prospect_lead.json L89–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_lead/prospect_lead.json#L89-L89) `<module>`; [sales_stage.json L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/sales_stage/sales_stage.json#L66-L66) `<module>`; [crm_note.json L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_note/crm_note.json#L41-L41) `<module>`; [campaign.json L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/campaign/campaign.json#L74-L74) `<module>`; [frappe_crm_allowed_user.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/frappe_crm_allowed_user/frappe_crm_allowed_user.json#L28-L28) `<module>`; [lead.json L561–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.json#L561-L561) `<module>`; [opportunity.json L674–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.json#L674-L674) `<module>`; [opportunity_lost_reason.json L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity_lost_reason/opportunity_lost_reason.json#L25-L25) `<module>`; [prospect_opportunity.json L94–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_opportunity/prospect_opportunity.json#L94-L94) `<module>`; [contract.py L20–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.py#L20-L56) `<module>`; [appointment.py L25–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L25-L47) `<module>`; [contract.json L261–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract/contract.json#L261-L261) `<module>`; [contract_fulfilment_checklist.json L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/contract_fulfilment_checklist/contract_fulfilment_checklist.json#L55-L55) `<module>`

---

<a id="e-crm-101"></a>

### E-CRM-101 · Saving an appointment takes the capacity lock first

`automation` · trigger `called-by: every insert and every save of an Appointment (framework latest-version check)` · applies to Appointment · confidence high

Both when an appointment is inserted and when an existing one is saved, the framework runs its latest-version check, and the system first locks the agent capacity setting with `lock_booking_capacity` before that check loads and locks the stored appointment. Concurrent saves therefore take the two locks in the same order and cannot deadlock on overlapping rows.

**Porting notes**

- Relies on row locks held until the database transaction commits.

**Evidence** [appointment.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L49-L53) `Appointment.check_if_latest`; [document.py L725–733](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L733) `Document.insert`

---

<a id="e-crm-102"></a>

### E-CRM-102 · Agent capacity is read under a row lock

`automation` · trigger `called-by: check_if_latest, validate_available_time_slot` · applies to Appointment, Appointment Booking Settings · confidence high

`lock_booking_capacity` reads `number_of_agents` of Appointment Booking Settings with a row lock that is held until commit and returns it as an integer; a missing value becomes 0. This lock serialises all capacity checks.

**Evidence** [appointment.py L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L451-L455) `lock_booking_capacity`

---

<a id="e-crm-103"></a>

### E-CRM-103 · Appointment validation order

`validation` · trigger `validate` · applies to Appointment · confidence high

On every save of an appointment the system checks, in order, the party type (`validate_appointment_with`), the calendar event link (`validate_calendar_event`) and the status change (`validate_status_update`). The schedule checks run only when `scheduled_time` has changed (which includes a new record). The capacity check `validate_available_time_slot` runs when `scheduled_time` changed, or when the status is Open and `status` changed; unverified and closed appointments hold no capacity, so capacity is checked again when one opens. A new appointment counts as changed, so it is checked for capacity even when it is still Unverified.

**Edge cases**

- Editing other fields of an appointment whose time is now in the past does not re-run the backdating check.

**Evidence** [appointment.py L55–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L55-L66) `Appointment.validate`; [document.py L958–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L958-L961) `Document.has_value_changed`

---

<a id="e-crm-104"></a>

### E-CRM-104 · Schedule checks: past time always, booking rules only when scheduling is enabled

`validation` · trigger `validate (when scheduled_time changed)` · applies to Appointment · confidence high

For a new or moved appointment the system always refuses a past time. Only when appointment scheduling is enabled does it additionally check the advance booking window, the holiday list and the availability slots, in that order. With scheduling disabled those three checks are skipped.

**Settings**

- Appointment Booking Settings `enable_scheduling`: switches on the advance, holiday and slot checks.

**Evidence** [appointment.py L68–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L68-L74) `Appointment.validate_schedule`; [appointment.py L458–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L458-L459) `is_appointment_scheduling_enabled`

---

<a id="e-crm-105"></a>

### E-CRM-105 · Appointment party type is Customer or Lead

`validation` · trigger `validate` · applies to Appointment · confidence high

If `appointment_with` has a value it must be Customer or Lead; any other document type is refused. An empty value passes.

**Refused when**

- `appointment_with` names a type other than Customer or Lead: the user is told it must be one of the two.

**Evidence** [appointment.py L76–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L76-L78) `Appointment.validate_appointment_with`

---

<a id="e-crm-106"></a>

### E-CRM-106 · Calendar event link cannot be set by hand

`validation` · trigger `validate` · applies to Appointment · confidence high

The `calendar_event` of an appointment may be empty, may keep its previously stored value, or may be set to the event that the appointment itself created during this operation (flag `created_calendar_event`). Setting any other event is refused. Clearing the link is allowed by this check. On a new record there is no stored value, so any event supplied with it is refused.

**Refused when**

- A different calendar event is assigned by hand: the user is told the event is set by the appointment only.

**Evidence** [appointment.py L80–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L80-L92) `Appointment.validate_calendar_event`

---

<a id="e-crm-107"></a>

### E-CRM-107 · Status rules for manually created appointments

`validation` · trigger `validate (when status changed)` · applies to Appointment · confidence high

Status checks run only when `status` changes. An appointment not created through the portal (`created_through_portal` not set) can never take the status Unverified; it may move freely between the other statuses.

**Refused when**

- A manually created appointment is given status Unverified: refused.

**Evidence** [appointment.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L94-L101) `Appointment.validate_status_update`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-108"></a>

### E-CRM-108 · Status rules for portal appointments

`state` · trigger `validate (when status changed)` · applies to Appointment · confidence high

For an appointment created through the portal, a status change to Unverified is refused once `email_verified` is set, and a change to Open is refused while `email_verified` is not set: a portal booking can only be opened by e-mail verification. A change to Closed is not restricted by this check.

**Refused when**

- A verified portal appointment is moved back to Unverified: refused.
- An unverified portal appointment is set to Open without e-mail verification: refused.

**Evidence** [appointment.py L94–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L94-L109) `Appointment.validate_status_update`

---

<a id="e-crm-109"></a>

### E-CRM-109 · No booking in the past

`validation` · trigger `validate (when scheduled_time changed)` · applies to Appointment · confidence high

An appointment whose `scheduled_time` is earlier than the current date and time is refused. A time equal to now passes.

**Refused when**

- The scheduled time is in the past: the user is told appointments cannot be scheduled for a past time.

**Evidence** [appointment.py L111–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L111-L113) `Appointment.validate_backdated_booking`

---

<a id="e-crm-110"></a>

### E-CRM-110 · Advance booking window

`validation` · trigger `validate (scheduling enabled, scheduled_time changed)` · applies to Appointment · confidence high

Let N be `advance_booking_days` from Appointment Booking Settings, coerced to an integer. When N is not zero, an appointment is refused if the whole-day difference between the date of `scheduled_time` and today is greater than N; a difference equal to N is allowed. N of zero or empty disables the check.

**Settings**

- Appointment Booking Settings `advance_booking_days`.

**Refused when**

- The date is more than N days ahead: the user is told appointments can be scheduled only up to N days in advance.

**Edge cases**

- A negative number of days is not zero, so it limits bookings to dates that far in the past, which the past-time check already refuses; in effect nothing can be booked.

**Evidence** [appointment.py L115–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L115-L123) `Appointment.validate_advanced_booking`

---

<a id="e-crm-111"></a>

### E-CRM-111 · No appointment on a holiday

`validation` · trigger `validate (scheduling enabled, scheduled_time changed)` · applies to Appointment · confidence high

With scheduling enabled the settings must name a `holiday_list`, and the calendar date of `scheduled_time` must not be a holiday in that list. The `is_holiday` helper counts only Holiday rows of that list on that date with `is_half_day` 0, so a half-day holiday is bookable, as on the portal page. The settings are read from the cached settings record.

**Refused when**

- No holiday list is configured: the user is asked to add one in the booking settings.
- The appointment date is a holiday: refused.

**Evidence** [appointment.py L125–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L125-L132) `Appointment.validate_holiday`; [appointment.py L447–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L447-L448) `get_booking_settings`; [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-112"></a>

### E-CRM-112 · Appointment must fit inside an availability slot

`validation` · trigger `validate (scheduling enabled, scheduled_time changed)` · applies to Appointment · confidence high

The settings must have at least one `availability_of_slots` row. The system takes the weekday name and time of day of `scheduled_time`, and the end time is that start plus `appointment_duration` minutes (integer). At least one row for the same `day_of_week` must satisfy `from_time` &lt;= start and end &lt;= `to_time`; otherwise the appointment is refused. A portal booking must additionally pass the slot grid check of [E-CRM-113](/kb/rules/e-crm-1/#e-crm-113), so containment alone is not enough for it.

**Refused when**

- No availability slots are configured: the user is asked to add them.
- The appointment does not lie wholly inside a slot of that weekday: refused.
- A portal booking lies inside a slot but does not start on a slot grid point: refused as described in [E-CRM-113](/kb/rules/e-crm-1/#e-crm-113).

**Edge cases**

- An appointment that would run past midnight cannot fit a same-day slot.

**Evidence** [appointment.py L134–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L134-L156) `Appointment.validate_slot_timing`; [appointment.py L158–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L158-L161) `Appointment.validate_on_slot_grid`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-crm-113"></a>

### E-CRM-113 · Portal bookings must start on the slot grid

`validation` · trigger `validate (after slot containment)` · applies to Appointment · confidence high

For a portal booking with a non-zero duration, the start must lie a whole number of appointment durations after the start of at least one slot row that contains it; if for every containing row the offset leaves a remainder, the booking is refused. Appointments entered by staff may start between grid points.

**Refused when**

- A portal booking starts between two offered slots: the user is told it must start at the beginning of an available slot.

**Evidence** [appointment.py L158–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L158-L161) `Appointment.validate_on_slot_grid`; [appointment.py L154–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L154-L156) `Appointment.validate_slot_timing`

---

<a id="e-crm-114"></a>

### E-CRM-114 · Time slot capacity check

`validation` · trigger `validate (time changed, or status changed to Open)` · applies to Appointment · confidence high

The number of agents is read with a row lock; if it is zero there is no capacity limit and nothing is checked. Otherwise the system counts other Open appointments overlapping this time, locking them, and refuses the save when that count is greater than or equal to the number of agents. The appointment itself is excluded from the count.

**Settings**

- Appointment Booking Settings `number_of_agents` and `appointment_duration`.

**Refused when**

- All agents are already booked for the overlapping window: the user is told the time slot is not available.

**Porting notes**

- Capacity is serialised through a lock on the settings value because locking only Open rows would miss unverified bookings of the same slot being verified concurrently.

**Evidence** [appointment.py L163–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L163-L178) `Appointment.validate_available_time_slot`

---

<a id="e-crm-115"></a>

### E-CRM-115 · Counting overlapping appointments

`calculation` · trigger `called-by: validate_available_time_slot` · applies to Appointment · confidence high

With D the appointment duration in minutes and T the requested time, an appointment overlaps when its `scheduled_time` is strictly greater than T minus D and strictly less than T plus D, and its status is neither Closed nor Unverified. A given appointment can be excluded and the matching rows can be locked. The result is the number of matching rows.

**Edge cases**

- Appointments exactly D minutes apart do not overlap.

**Formula**

count of rows with T - D &lt; scheduled_time &lt; T + D

**Evidence** [appointment.py L467–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L467-L489) `count_overlapping_appointments`

---

<a id="e-crm-116"></a>

### E-CRM-116 · Initial state of a new appointment

`defaulting` · trigger `before_insert` · applies to Appointment · confidence high

A new appointment created through the portal is set to status Unverified and is not linked to any customer or lead yet. Any other new appointment is linked to a party immediately (`link_customer_lead`). The linking behaviour is in [E-CRM-129](/kb/rules/e-crm-2/#e-crm-129).

**Evidence** [appointment.py L180–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L180-L186) `Appointment.before_insert`

---

<a id="e-crm-117"></a>

### E-CRM-117 · After creation: assign and create event, or send verification mail

`automation` · trigger `after_insert` · applies to Appointment · confidence high

After a new appointment is stored, if it was not created through the portal and has a party, an agent is auto assigned and a calendar event is created. In every other case the confirmation e-mail with the verification link is sent. A staff-created appointment always has a party at this point because one is found or created before insert. The event creation saves the appointment again from inside this step, so the update hooks run once for that nested save and once more for the insert.

**Evidence** [appointment.py L188–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L188-L195) `Appointment.after_insert`; [appointment.py L424–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L424-L425) `Appointment.create_calendar_event`; [document.py L757–765](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L757-L765) `Document.insert`

---

<a id="e-crm-118"></a>

### E-CRM-118 · Follow-up actions when an appointment is updated

`automation` · trigger `on_update` · applies to Appointment · confidence high

On update the system first remembers whether `status` changed and whether a portal booking has just had `email_verified` set. It then links, assigns and creates or synchronises the calendar event. If the e-mail was just verified it sends the appointment confirmed e-mail, and if the status changed it closes or reopens the event and to-dos. The linking and event step has its own guards: it is skipped for a portal booking whose e-mail is not verified ([E-CRM-125](/kb/rules/e-crm-2/#e-crm-125)).

**Porting notes**

- The change flags are captured before nested saves, because those refresh the stored snapshot used to detect changes.

**Evidence** [appointment.py L197–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L197-L211) `Appointment.on_update`

---

<a id="e-crm-119"></a>

### E-CRM-119 · Deleting an appointment deletes its calendar event

`state` · trigger `on_trash` · applies to Appointment · confidence high

When an appointment with a `calendar_event` is deleted, the link is first cleared without changing the modification time and the Event is then deleted ignoring permissions. Appointments without an event need no clean up.

**Evidence** [appointment.py L213–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L213-L221) `Appointment.on_trash`

---

<a id="e-crm-120"></a>

### E-CRM-120 · Verification e-mail for a portal booking

`integration` · trigger `after_insert` · applies to Appointment · confidence high

The customer receives the template `confirm_appointment` with a verification link and the number of minutes before it expires, sent to `customer_email` with `customer_name` as the salutation and the site address. The person booking is then shown a notice to check their e-mail.

**Evidence** [appointment.py L223–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L223-L229) `Appointment.send_confirmation_email`; [appointment.py L240–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/appointment/appointment.py#L240-L247) `Appointment.send_email_to_customer`

---
