---
title: "E-CRM: rules 241 to 360"
description: "Rule catalogue for CRM, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [CRM](/kb/setup-crm/e-crm/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-crm-241"></a>

### E-CRM-241 · Linking the contact to the new lead

`automation` · trigger `after_insert, create_prospect_and_contact` · applies to Lead, Contact · confidence high

If a contact was chosen or created, a link row to the lead is appended and the contact saved.

**Evidence** [lead.py L132–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L132-L133) `Lead.after_insert`; [lead.py L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L211-L217) `Lead.link_to_contact`

---

<a id="e-crm-242"></a>

### E-CRM-242 · Prospect row kept in step with the lead

`automation` · trigger `on_update, stored status changes` · applies to Lead, Prospect · confidence high

If the lead appears in a Prospect Lead row, the first such row is updated directly with lead name, e-mail, mobile, owner and status.

**Edge cases**

- Only one row is updated when a lead is listed in several prospects.

**Evidence** [lead.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L135-L136) `Lead.on_update`; [lead.py L219–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L219-L232) `Lead.update_prospect`

---

<a id="e-crm-243"></a>

### E-CRM-243 · Deleting a lead

`state` · trigger `on_trash` · applies to Lead, Issue, Contact, Address, Prospect · confidence high

Issues referring to the lead have `lead` cleared, the lead\u2019s contacts and addresses are unlinked or deleted, and the lead is removed from prospects.

**Evidence** [lead.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L138-L141) `Lead.on_trash`

---

<a id="e-crm-244"></a>

### E-CRM-244 · Contacts and addresses of a deleted lead

`state` · trigger `on_trash` · applies to Contact, Address · confidence high

Every Contact and Address linked to the lead is processed, without permission checks: one whose only link is this lead is deleted; otherwise just the lead link is removed and the record saved.

**Evidence** [lead.py L143–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L143-L154) `Lead.delete_contact_and_address`; [lead.py L156–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L156-L163) `Lead.unlink_or_delete`

---

<a id="e-crm-245"></a>

### E-CRM-245 · Removing a deleted lead from prospects

`state` · trigger `on_trash of Lead` · applies to Prospect · confidence high

For every prospect listing the lead, its rows for the lead are removed and the prospect saved ignoring permissions and mandatory checks.

**Evidence** [lead.py L234–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L234-L241) `Lead.remove_link_from_prospect`; [lead.py L243–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L243-L248) `Lead.get_linked_prospects`

---

<a id="e-crm-246"></a>

### E-CRM-246 · Lead full name

`defaulting` · trigger `validate, create_contact` · applies to Lead · confidence high

When `first_name` is present, `lead_name` is rebuilt from the non-empty salutation, first, middle and last name separated by spaces. Without a first name it is left as it is.

**Evidence** [lead.py L165–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L165-L169) `Lead.set_full_name`

---

<a id="e-crm-247"></a>

### E-CRM-247 · Fallback lead name

`defaulting` · trigger `validate, create_contact` · applies to Lead · confidence high

If there is still no `lead_name`: with neither company name nor e-mail (and mandatory checks not being ignored) the save is refused; else the company name is used, else the part of the e-mail before the at sign.

**Refused when**

- Neither a person name, an organisation name nor an e-mail is available: the user is told a lead needs a name.

**Evidence** [lead.py L171–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L171-L179) `Lead.set_lead_name`

---

<a id="e-crm-248"></a>

### E-CRM-248 · Lead title

`defaulting` · trigger `validate` · applies to Lead · confidence high

The title is the company name, or the lead name when there is no company.

**Evidence** [lead.py L181–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L181-L182) `Lead.set_title`

---

<a id="e-crm-249"></a>

### E-CRM-249 · Unique lead e-mail

`validation` · trigger `validate` · applies to Lead · confidence high

Unless CRM Settings `allow_lead_duplication_based_on_emails` is on, another lead with the same `email_id` blocks the save with a duplicate error listing the other leads.

**Settings**

- CRM Settings `allow_lead_duplication_based_on_emails`.

**Refused when**

- The e-mail address is already used by another lead: refused.

**Evidence** [lead.py L184–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L184-L201) `Lead.check_email_id_is_unique`

---

<a id="e-crm-250"></a>

### E-CRM-250 · Lead e-mail validity and owner

`validation` · trigger `validate` · applies to Lead · confidence high

A given `email_id` must be a valid address unless the caller set the flag to ignore e-mail validation, and it must not equal the lead owner.

**Refused when**

- The e-mail address is malformed: refused.
- The lead owner is the same as the lead e-mail: refused.

**Evidence** [lead.py L203–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L203-L209) `Lead.validate_email_id`

---

<a id="e-crm-251"></a>

### E-CRM-251 · Creating contact and prospect from a lead

`integration` · trigger `api: Lead.create_prospect_and_contact (called from the Create Opportunity dialog)` · applies to Lead, Contact, Prospect · confidence high

The caller needs write permission on the lead. If requested a contact is created and linked; if a prospect is requested the caller also needs create permission on Prospect and one is created with the given name.

**Refused when**

- No write permission on the lead: refused.
- No create permission on Prospect when a prospect is requested: refused.

**Evidence** [lead.py L265–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L265-L275) `Lead.create_prospect_and_contact`

---

<a id="e-crm-252"></a>

### E-CRM-252 · Contact built from a lead

`defaulting` · trigger `called-by: before_insert, create_prospect_and_contact` · applies to Contact · confidence high

The lead name is derived first if missing. The contact takes first name (else lead name), last name, salutation, gender, job title as designation and company name; the e-mail as primary, the phone as primary phone and the mobile as primary mobile. It is inserted ignoring permissions and reloaded.

**Evidence** [lead.py L277–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L277-L306) `Lead.create_contact`

---

<a id="e-crm-253"></a>

### E-CRM-253 · Prospect built from a lead

`defaulting` · trigger `called-by: create_prospect_and_contact` · applies to Prospect · confidence high

The prospect takes the given company name (else the lead company), employee count, industry, market segment, annual revenue, territory, fax, website, the lead owner as prospect owner, company and notes, and one lead row for this lead. It is saved ignoring permissions and mandatory checks.

**Refused when**

- A prospect of that name already exists: the user is told so.

**Evidence** [lead.py L308–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L308-L339) `Lead.create_prospect`

---

<a id="e-crm-254"></a>

### E-CRM-254 · Making a customer from a lead

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_customer; Lead form` · applies to Lead, Customer · confidence high

A disabled lead is refused; otherwise an unsaved Customer is mapped from the lead.

**Evidence** [lead.py L343–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L343-L345) `make_customer`

---

<a id="e-crm-255"></a>

### E-CRM-255 · Customer mapped from a lead

`defaulting` · trigger `called-by: make_customer; Quotation conversion (ignoring permissions)` · applies to Customer · confidence high

The lead name goes to `lead_name`, fax and contact number are mapped, `disabled` is not copied. With a company name the customer type is Company with that name, else Individual with the lead name. An empty customer group takes the default, and the default address and contact of the lead become primary.

**Evidence** [lead.py L348–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L348-L387) `_make_customer`; [lead.py L349–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L349-L365) `_make_customer.set_missing_values`

---

<a id="e-crm-256"></a>

### E-CRM-256 · Making an opportunity from a lead

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_opportunity; Lead form` · applies to Lead, Opportunity · confidence high

A disabled lead is refused. An unsaved Opportunity is mapped: source document type to `opportunity_from`, lead to `party_name`, lead name to contact display, company to customer name, e-mail, mobile, owner and notes; then the linked address and contact are filled.

**Evidence** [lead.py L391–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L391-L419) `make_opportunity`; [lead.py L394–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L394-L395) `make_opportunity.set_missing_values`

---

<a id="e-crm-257"></a>

### E-CRM-257 · Making a quotation from a lead

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_quotation; Lead form` · applies to Lead, Quotation · confidence high

A disabled lead is refused. An unsaved Quotation is mapped with `party_name` set to the lead and `quotation_to` Lead, linked address and contact filled, then the quotation fills missing values, other charges and calculates taxes and totals.

**Evidence** [lead.py L423–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L423-L442) `make_quotation`; [lead.py L426–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L426-L427) `make_quotation.set_missing_values`

---

<a id="e-crm-258"></a>

### E-CRM-258 · Address and contact of a mapped document

`defaulting` · trigger `called-by: make_opportunity, make_quotation` · applies to Opportunity, Quotation · confidence high

The first address and the first contact dynamically linked to the source record are placed in `customer_address` and `contact_person`; no ordering is specified.

**Evidence** [lead.py L445–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L445-L472) `_set_missing_values`

---

<a id="e-crm-259"></a>

### E-CRM-259 · Disabled lead cannot start documents

`validation` · trigger `called-by: make_customer, make_opportunity, make_quotation, Opportunity.validate, Quotation validation` · applies to Lead, Opportunity, Quotation, Customer · confidence high

If the lead has `disabled` set, creating a customer, opportunity or quotation from it is refused with a party disabled error.

**Refused when**

- The lead is disabled: the user is told to enable it first.

**Evidence** [lead.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L475-L480) `validate_lead_is_enabled`

---

<a id="e-crm-260"></a>

### E-CRM-260 · Lead details for transactions

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.get_lead_details; Quotation form and selling controller` · applies to Quotation, Lead · confidence high

Without a lead an empty result is returned. With read permission on the lead the result gives territory, customer name (company else lead name), contact display, e-mail, mobile and phone, address details for the company and document type, and the tax template determined for the posting date and addresses when there is one.

**Refused when**

- No permission on the lead: refused.

**Evidence** [lead.py L484–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L484-L520) `get_lead_details`

---

<a id="e-crm-261"></a>

### E-CRM-261 · Lead created from an e-mail or call

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_lead_from_communication (POST); Communication form and opportunity creation` · applies to Lead, Communication · confidence high

The caller needs permission on the communication and create permission on Lead. An existing lead is matched by sender e-mail, else by mobile number; otherwise one is inserted with sender name, e-mail and phone, ignoring mandatory fields but not permissions. The communication is linked to the lead, optionally ignoring existing communication links, and the lead name returned.

**Refused when**

- No permission on the communication: refused.
- No permission to create leads: refused.

**Evidence** [lead.py L524–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L524-L556) `make_lead_from_communication`

---

<a id="e-crm-262"></a>

### E-CRM-262 · Finding leads by phone number

`calculation` · trigger `called-by: Call Log (telephony)` · applies to Lead · confidence high

Leads whose phone, WhatsApp or mobile number matches the broad pattern are read newest first and only those with a field whose comparison key equals the searched key are returned. A number too short to have a key matches nothing.

**Evidence** [lead.py L559–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L559-L574) `get_leads_with_phone_number`

---

<a id="e-crm-263"></a>

### E-CRM-263 · Adding a lead to an existing prospect

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.add_lead_to_prospect (POST); Lead form` · applies to Lead, Prospect · confidence high

Read permission on the lead is required. A lead row is appended to the prospect, which is saved with normal permissions and validations. When `carry_forward_communication_and_comments` is on, the lead comments and communications are copied to the prospect; open events are always linked.

**Settings**

- CRM Settings `carry_forward_communication_and_comments`.

**Refused when**

- No read permission on the lead: refused.

**Evidence** [lead.py L578–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L578-L599) `add_lead_to_prospect`

---

<a id="e-crm-264"></a>

### E-CRM-264 · Lead dashboard links

`report` · trigger `form dashboard` · applies to Lead · confidence high

The lead dashboard shows Opportunity, Quotation and Prospect records; quotations and opportunities are matched by `party_name`, quotations only where `quotation_to` is Lead.

**Evidence** [lead_dashboard.py L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead_dashboard.py#L1-L9) `get_data`

---

<a id="e-crm-265"></a>

### E-CRM-265 · Opportunity dashboard links

`report` · trigger `form dashboard` · applies to Opportunity · confidence high

The opportunity dashboard shows Quotation, Request for Quotation and Supplier Quotation records that refer to the opportunity.

**Evidence** [opportunity_dashboard.py L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity_dashboard.py#L1-L7) `get_data`

---

<a id="e-crm-266"></a>

### E-CRM-266 · Opportunity form data

`integration` · trigger `onload` · applies to Opportunity · confidence high

Addresses and contacts of the opportunity are loaded. If it has a party the user may read, the party\u2019s contacts and addresses are shown first.

**Evidence** [opportunity.py L105–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L105-L108) `Opportunity.onload`

---

<a id="e-crm-267"></a>

### E-CRM-267 · Party contacts listed first

`defaulting` · trigger `onload` · applies to Opportunity · confidence high

The party\u2019s contact and address lists are taken and the opportunity\u2019s own entries not already present are appended to each.

**Evidence** [opportunity.py L110–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L110-L118) `Opportunity.add_party_address_and_contact`

---

<a id="e-crm-268"></a>

### E-CRM-268 · After a new opportunity is created

`automation` · trigger `after_insert` · applies to Opportunity, Lead, Prospect · confidence high

For a Lead opportunity the lead status is recalculated and stored, and the lead\u2019s open tasks and events are linked to the opportunity (honouring the ignore-permissions flag). For Lead and Prospect opportunities the history is then carried forward.

**Evidence** [opportunity.py L120–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L120-L129) `Opportunity.after_insert`

---

<a id="e-crm-269"></a>

### E-CRM-269 · Carry forward of comments and communications

`automation` · trigger `after_insert` · applies to Opportunity · confidence high

Only when CRM Settings `carry_forward_communication_and_comments` is on, the comments and communications of the source lead or prospect are copied or linked to the new opportunity.

**Settings**

- CRM Settings `carry_forward_communication_and_comments`.

**Evidence** [opportunity.py L131–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L131-L135) `Opportunity.carry_forward_communication`

---

<a id="e-crm-270"></a>

### E-CRM-270 · Opportunity validation sequence

`validation` · trigger `validate` · applies to Opportunity · confidence high

The order is: default type, disabled lead check, creating or finding a party from the contact e-mail, party type check, item details, whole-number units, customer name, party frozen or disabled check, address and contact defaults and linkage check, refresh of party fields, restricted items, copying of party fields, quantities, status, lost date, exchange rate, note authors, title and totals.

**Edge cases**

- The `qty` field of item rows is checked as a whole number where its `uom` requires it (rule of the shared transaction base).

**Evidence** [opportunity.py L137–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L137-L160) `Opportunity.validate`

---

<a id="e-crm-271"></a>

### E-CRM-271 · Opportunity title

`defaulting` · trigger `validate` · applies to Opportunity · confidence high

When the opportunity is validated and its `title` is empty, the title is set to the customer name; an existing title is left unchanged.

**Evidence** [opportunity.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L157-L158) `Opportunity.validate`

---

<a id="e-crm-272"></a>

### E-CRM-272 · Prospect and lead status after saving

`automation` · trigger `on_update` · applies to Opportunity, Lead, Prospect · confidence high

On every update the prospect opportunity row is synchronised, and if `status` changed the source lead status is recalculated.

**Evidence** [opportunity.py L162–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L162-L165) `Opportunity.on_update`

---

<a id="e-crm-273"></a>

### E-CRM-273 · Lead status after deletion

`automation` · trigger `after_delete` · applies to Opportunity, Lead · confidence high

After an opportunity is deleted the source lead status is recalculated.

**Evidence** [opportunity.py L167–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L167-L168) `Opportunity.after_delete`

---

<a id="e-crm-274"></a>

### E-CRM-274 · Source leads of an opportunity

`data-model` · trigger `called-by: CRM helpers` · applies to Opportunity · confidence high

The source lead list is the party when the opportunity comes from a Lead and has a party, and empty otherwise.

**Evidence** [opportunity.py L170–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L170-L173) `Opportunity.get_source_leads`

---

<a id="e-crm-275"></a>

### E-CRM-275 · Recalculating the source lead

`automation` · trigger `called-by: on_update, after_delete` · applies to Opportunity, Lead · confidence high

Only for a Lead opportunity whose lead exists, the lead status is recalculated and stored.

**Evidence** [opportunity.py L175–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L175-L177) `Opportunity.update_lead_status`

---

<a id="e-crm-276"></a>

### E-CRM-276 · Items restricted for the customer

`validation` · trigger `validate` · applies to Opportunity, Customer, Party Specific Item · confidence high

Only for Customer opportunities with a party, and only when the party specific item helper returns a restriction, every row with an item code must be among the items satisfying that restriction.

**Refused when**

- A row holds an item not allowed for the customer: refused with the row number.

**Evidence** [opportunity.py L179–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L179-L207) `Opportunity.validate_party_specific_items`

---

<a id="e-crm-277"></a>

### E-CRM-277 · Deleting an opportunity removes prospect rows

`state` · trigger `on_trash` · applies to Opportunity, Prospect · confidence high

All Prospect Opportunity rows referring to the opportunity are deleted.

**Evidence** [opportunity.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L209-L210) `Opportunity.on_trash`

---

<a id="e-crm-278"></a>

### E-CRM-278 · Allowed source document types

`validation` · trigger `validate` · applies to Opportunity · confidence high

During validation `opportunity_from` must be one of Lead, Customer or Prospect; any other source document type is refused.

**Refused when**

- Any other source type: refused.

**Evidence** [opportunity.py L212–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L212-L216) `Opportunity.validate_opportunity_from`; [opportunity.py L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L31-L31) `<module>`

---

<a id="e-crm-279"></a>

### E-CRM-279 · Item quantities must be positive

`validation` · trigger `validate` · applies to Opportunity · confidence high

Every item row, after conversion to a number (empty counts as 0), must have a quantity greater than 0.

**Refused when**

- A quantity of zero or less: refused with row number and item.

**Evidence** [opportunity.py L218–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L218-L225) `Opportunity.validate_qty`

---

<a id="e-crm-280"></a>

### E-CRM-280 · When a hand-set status is checked

`validation` · trigger `validate` · applies to Opportunity · confidence high

Only for an existing opportunity whose `status` changed, the new status is checked against the linked quotations. If the previous status was Lost, the lost reasons and lost reason detail are cleared.

**Edge cases**

- A newly inserted opportunity may carry any status.

**Evidence** [opportunity.py L227–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L227-L236) `Opportunity.validate_status`

---

<a id="e-crm-281"></a>

### E-CRM-281 · Status must not contradict quotations

`validation` · trigger `validate, via validate_status` · applies to Opportunity · confidence high

With Q the status implied by quotations (Converted, Quotation or none): Lost is refused when Q exists; Quotation or Converted is refused unless equal to Q; and when Q is Converted any other status is refused.

**Refused when**

- Declaring Lost while an active or ordered quotation exists: refused.
- Setting Quotation or Converted by hand without the matching quotations: refused.
- Changing the status while an ordered quotation exists: refused.

**Evidence** [opportunity.py L238–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L238-L248) `Opportunity.validate_status_against_quotations`

---

<a id="e-crm-282"></a>

### E-CRM-282 · Status implied by quotations

`calculation` · trigger `called-by: validate_status` · applies to Opportunity, Quotation · confidence high

Converted if any ordered quotation is linked, else Quotation if any active one is, else none.

**Evidence** [opportunity.py L250–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L250-L254) `Opportunity.get_quotation_status`

---

<a id="e-crm-283"></a>

### E-CRM-283 · Lost date on save

`state` · trigger `validate` · applies to Opportunity · confidence high

When `status` changed, `lost_on` is today for status Lost and empty otherwise.

**Evidence** [opportunity.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L256-L258) `Opportunity.set_lost_on`; [opportunity.py L260–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L260-L261) `Opportunity.get_lost_on`

---

<a id="e-crm-284"></a>

### E-CRM-284 · Lost date on status updates from quotations

`state` · trigger `set_status called by linked documents` · applies to Opportunity · confidence high

When a stored status calculation changes the status, `lost_on` is also stored as today for Lost and empty otherwise.

**Evidence** [opportunity.py L263–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L263-L268) `Opportunity.set_status`

---

<a id="e-crm-285"></a>

### E-CRM-285 · Automatic opportunity status

`state` · trigger `set_status called by linked documents` · applies to Opportunity · confidence high

For an existing record the conditions are tried in this order and the first true one wins: status already Closed stays Closed; an ordered quotation gives Converted; an active quotation gives Quotation; a lost quotation with no active one gives Lost; a status already Lost stays Lost; a status of Quotation with none of the above returns to Open. Otherwise it is unchanged.

**Evidence** [status_updater.py L252–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L252-L268) `StatusUpdater.get_status`; [status_updater.py L32–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L32-L39) `<module>`; [opportunity.py L263–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L263-L268) `Opportunity.set_status`

---

<a id="e-crm-286"></a>

### E-CRM-286 · Copying party fields onto the opportunity

`defaulting` · trigger `validate` · applies to Opportunity · confidence high

For every stored column of the opportunity that is empty and also exists on the source document type, the value is read from the party record; errors are ignored per field.

**Evidence** [opportunity.py L270–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L270-L277) `Opportunity.map_fields`

---

<a id="e-crm-287"></a>

### E-CRM-287 · Default opportunity type

`defaulting` · trigger `validate` · applies to Opportunity · confidence high

A new opportunity saved without an `opportunity_type` is given the type Sales; existing records are not changed.

**Evidence** [opportunity.py L279–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L279-L281) `Opportunity.set_opportunity_type`

---

<a id="e-crm-288"></a>

### E-CRM-288 · Exchange rate of an opportunity

`calculation` · trigger `validate` · applies to Opportunity · confidence high

If the currency equals the company currency the rate is 1.0. Otherwise the rate is fetched (selling rate at the transaction date) when it is empty, equals 1.0, or the currency changed without the rate being changed; a rate entered otherwise is kept.

**Evidence** [opportunity.py L283–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L283-L292) `Opportunity.set_exchange_rate`

---

<a id="e-crm-289"></a>

### E-CRM-289 · Currency changed without a new rate

`calculation` · trigger `called-by: set_exchange_rate` · applies to Opportunity · confidence high

True for an existing record whose `currency` changed while `conversion_rate` did not.

**Evidence** [opportunity.py L294–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L294-L299) `Opportunity.is_currency_changed_alone`

---

<a id="e-crm-290"></a>

### E-CRM-290 · Opportunity totals

`calculation` · trigger `validate` · applies to Opportunity · confidence high

For each item amount = rate times quantity, base rate = conversion rate times rate and base amount = conversion rate times amount. `total` and `base_total` are the sums, and `base_opportunity_amount` is `opportunity_amount` times the conversion rate. No explicit rounding is applied.

**Formula**

base_amount = conversion_rate * rate * qty; base_opportunity_amount = opportunity_amount * conversion_rate

**Evidence** [opportunity.py L301–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L301-L312) `Opportunity.calculate_totals`

---

<a id="e-crm-291"></a>

### E-CRM-291 · Prospect opportunity row

`automation` · trigger `on_update` · applies to Opportunity, Prospect · confidence high

The prospect is the party itself for Prospect opportunities or the prospect listing the lead. After removing a row left for a previous party, the row for this opportunity is updated in place or appended with amount, stage, owner, probability, expected closing, currency and contact; appending saves the prospect ignoring permissions and mandatory checks.

**Evidence** [opportunity.py L314–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L314-L342) `Opportunity.update_prospect`

---

<a id="e-crm-292"></a>

### E-CRM-292 · Removing the row on the previous prospect

`automation` · trigger `on_update` · applies to Opportunity, Prospect · confidence high

When the previous version pointed to a different prospect, this opportunity\u2019s rows on that prospect are deleted; rows added by hand on other prospects stay.

**Evidence** [opportunity.py L344–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L344-L355) `Opportunity.remove_from_previous_prospect`

---

<a id="e-crm-293"></a>

### E-CRM-293 · Finding or creating a party from the contact e-mail

`automation` · trigger `validate` · applies to Opportunity, Lead, Customer, Contact · confidence high

Only when there is no party and `contact_email` is set. A customer linked to a contact with that e-mail is used (first result) and the source becomes Customer. Otherwise a lead with that e-mail is used or created, and the source becomes Lead.

**Evidence** [opportunity.py L357–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L357-L380) `Opportunity.make_new_lead_if_required`; [opportunity.py L401–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L401-L403) `Opportunity.make_new_lead_if_required`

---

<a id="e-crm-294"></a>

### E-CRM-294 · Name of an automatically created lead

`defaulting` · trigger `called-by: make_new_lead_if_required` · applies to Lead · confidence high

The sender name is the user full name for the address unless that equals the address. If empty and the address contains an at sign, the part before it is split on dots and capitalised. The fallback is Unknown. The lead is inserted ignoring permissions and e-mail validation.

**Evidence** [opportunity.py L380–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L380-L400) `Opportunity.make_new_lead_if_required`

---

<a id="e-crm-295"></a>

### E-CRM-295 · Declaring an opportunity lost

`state` · trigger `api: Opportunity.declare_enquiry_lost (form and kanban)` · applies to Opportunity · confidence high

Refused when an active quotation exists. Otherwise at least one lost reason is required; the status becomes Lost, reasons and competitors are replaced by those given, the detail text is stored when given, and the document is saved.

**Refused when**

- No lost reason is selected: refused.
- An active quotation exists: refused.

**Edge cases**

- An empty detail text keeps any earlier one.

**Evidence** [opportunity.py L406–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L406-L427) `Opportunity.declare_enquiry_lost`

---

<a id="e-crm-296"></a>

### E-CRM-296 · Active quotations of an opportunity

`calculation` · trigger `called-by: status checks` · applies to Opportunity, Quotation · confidence high

Submitted quotations linked to the opportunity whose status is not Lost, Cancelled or Expired.

**Evidence** [opportunity.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L429-L433) `Opportunity.has_active_quotation`

---

<a id="e-crm-297"></a>

### E-CRM-297 · Ordered quotations of an opportunity

`calculation` · trigger `called-by: status checks` · applies to Opportunity, Quotation · confidence high

Submitted linked quotations with status Ordered or Partially Ordered.

**Evidence** [opportunity.py L435–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L435-L439) `Opportunity.has_ordered_quotation`

---

<a id="e-crm-298"></a>

### E-CRM-298 · How quotations are linked to an opportunity

`data-model` · trigger `called-by: status checks` · applies to Opportunity, Quotation · confidence high

A quotation is linked when its header `opportunity` is this record or any of its item rows has `prevdoc_docname` equal to it; each quotation is listed once.

**Evidence** [opportunity.py L441–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L441-L456) `Opportunity.get_linked_quotations`

---

<a id="e-crm-299"></a>

### E-CRM-299 · Lost quotation test

`calculation` · trigger `called-by: opportunity status` · applies to Opportunity, Quotation · confidence high

True when a submitted quotation with header `opportunity` equal to this record has status Lost and no active quotation exists. Item-level links are not considered for the lost lookup.

**Evidence** [opportunity.py L458–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L458-L471) `Opportunity.has_lost_quotation`

---

<a id="e-crm-300"></a>

### E-CRM-300 · Frozen or disabled customers

`validation` · trigger `validate` · applies to Opportunity, Customer · confidence high

For Customer opportunities the shared party check refuses frozen or disabled customers for the company.

**Evidence** [opportunity.py L473–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L473-L475) `Opportunity.validate_party`

---

<a id="e-crm-301"></a>

### E-CRM-301 · Disabled lead on a new party link

`validation` · trigger `validate` · applies to Opportunity, Lead · confidence high

Only when the party or source type changed and the source is a Lead with a party, a disabled lead is refused (helper `validate_lead_is_enabled`). This runs before a lead is created from an e-mail, so inbound mail from a disabled lead still creates an opportunity.

**Refused when**

- A disabled lead is newly chosen: refused.

**Evidence** [opportunity.py L477–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L477-L480) `Opportunity.validate_lead`; [lead.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L475-L480) `validate_lead_is_enabled`

---

<a id="e-crm-302"></a>

### E-CRM-302 · Contact and address must belong to the party

`validation` · trigger `validate` · applies to Opportunity · confidence high

With a party, a `contact_person` or `customer_address` that changed, or any such value after a party change, must have a Dynamic Link to the party.

**Refused when**

- The contact or address is not linked to the party: refused.

**Evidence** [opportunity.py L482–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L482-L497) `Opportunity.validate_party_contact_and_address`

---

<a id="e-crm-303"></a>

### E-CRM-303 · Link test between contact or address and party

`data-model` · trigger `called-by: validate_party_contact_and_address` · applies to Opportunity · confidence high

A record is linked when a Dynamic Link row of that parent exists pointing to the source type and party.

**Evidence** [opportunity.py L499–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L499-L510) `Opportunity.is_linked_to_party`

---

<a id="e-crm-304"></a>

### E-CRM-304 · Refreshing party values after a party change

`defaulting` · trigger `validate` · applies to Opportunity · confidence high

For an existing record whose party or source type changed: an untouched title equal to the old customer name follows the new one, and territory and customer group are replaced from the new party when they were not edited and still held the old party\u2019s value.

**Evidence** [opportunity.py L512–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L512-L524) `Opportunity.refresh_party_fields`; [opportunity.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L32-L32) `<module>`

---

<a id="e-crm-305"></a>

### E-CRM-305 · Detecting an inherited party value

`calculation` · trigger `called-by: refresh_party_fields` · applies to Opportunity · confidence high

A field counts as inherited when it was not changed in this save and equals the value the previous party supplies.

**Evidence** [opportunity.py L526–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L526-L531) `Opportunity.holds_previous_party_value`

---

<a id="e-crm-306"></a>

### E-CRM-306 · Party change detection

`data-model` · trigger `called-by: validation steps` · applies to Opportunity · confidence high

The party has changed when `party_name` or `opportunity_from` changed.

**Evidence** [opportunity.py L533–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L533-L534) `Opportunity.has_party_changed`

---

<a id="e-crm-307"></a>

### E-CRM-307 · Customer name of an opportunity

`defaulting` · trigger `validate` · applies to Opportunity · confidence high

With a party: a Customer gives its `customer_name`; a Lead gives the prospect that lists it, else its company name, else its lead name; a Prospect gives its own name.

**Evidence** [opportunity.py L536–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L536-L550) `Opportunity.validate_cust_name`

---

<a id="e-crm-308"></a>

### E-CRM-308 · Item details on opportunity rows

`defaulting` · trigger `validate` · applies to Opportunity, Item · confidence high

For rows with an item code, empty item name, description, item group, brand and unit (from `stock_uom`) are filled from the item. Rows without a code and empty tables are skipped.

**Evidence** [opportunity.py L552–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L552-L566) `Opportunity.validate_item_details`

---

<a id="e-crm-309"></a>

### E-CRM-309 · Prospect of an opportunity party

`calculation` · trigger `called-by: update_prospect` · applies to Opportunity, Prospect · confidence high

A Prospect party is its own prospect; a Lead party maps to the parent of a Prospect Lead row listing it; a Customer has none.

**Evidence** [opportunity.py L569–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L569-L573) `get_party_prospect`

---

<a id="e-crm-310"></a>

### E-CRM-310 · Value a party supplies for a field

`calculation` · trigger `called-by: holds_previous_party_value` · applies to Opportunity · confidence high

Nothing when there is no party or its document type lacks the field, else the party record value.

**Evidence** [opportunity.py L576–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L576-L581) `get_party_field_value`

---

<a id="e-crm-311"></a>

### E-CRM-311 · Item lookup for the opportunity form

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.get_item_details` · applies to Opportunity, Item · confidence high

Read permission is required when the item exists. It returns item name, unit, description, image, item group and brand, each an empty string when missing.

**Refused when**

- No read permission on the item: refused.

**Evidence** [opportunity.py L585–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L585-L602) `get_item_details`

---

<a id="e-crm-312"></a>

### E-CRM-312 · Making a quotation from an opportunity

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_quotation (opportunity and quotation forms)` · applies to Opportunity, Quotation · confidence high

The source type maps to `quotation_to` and the opportunity name to `enq_no`; item rows map with the opportunity as `prevdoc_docname`, its type as `prevdoc_doctype` and `uom` to `stock_uom`, and are added only if the target has no rows.

**Evidence** [opportunity.py L606–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L606-L655) `make_quotation`

---

<a id="e-crm-313"></a>

### E-CRM-313 · Defaults of the mapped quotation

`defaulting` · trigger `called-by: make_quotation` · applies to Quotation · confidence high

The conversion rate is 1 for the company currency, else the selling rate at the transaction date. Default sales taxes of the company are applied when present, then missing values and totals are computed. The header `opportunity` is set only when the opportunity has no items.

**Evidence** [opportunity.py L607–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L607-L631) `make_quotation.set_missing_values`

---

<a id="e-crm-314"></a>

### E-CRM-314 · Making a request for quotation

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_request_for_quotation` · applies to Opportunity, Request for Quotation · confidence high

A request for quotation is mapped; each item row keeps the opportunity item and opportunity references and unit, and takes the conversion factor of that item and unit.

**Evidence** [opportunity.py L659–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L659-L677) `make_request_for_quotation`; [opportunity.py L660–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L660-L661) `make_request_for_quotation.update_item`

---

<a id="e-crm-315"></a>

### E-CRM-315 · Making a customer from an opportunity

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_customer` · applies to Opportunity, Customer · confidence high

An unsaved Customer is mapped with currency as `default_currency` and the customer name.

**Evidence** [opportunity.py L681–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L681-L702) `make_customer`

---

<a id="e-crm-316"></a>

### E-CRM-316 · Extra values and guard for the mapped customer

`defaulting` · trigger `called-by: make_customer` · applies to Customer · confidence high

The existence check runs first; then `opportunity_name` is set and, for Lead opportunities, `lead_name` is the party.

**Evidence** [opportunity.py L682–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L682-L687) `make_customer.set_missing_values`

---

<a id="e-crm-317"></a>

### E-CRM-317 · One customer per opportunity or lead

`validation` · trigger `called-by: make_customer` · applies to Opportunity, Customer · confidence high

Refused when the opportunity is already for a Customer, or when a customer exists with this `opportunity_name` or, for Lead opportunities, with this lead as `lead_name`.

**Refused when**

- The opportunity already belongs to a customer: refused.
- A customer already exists for the opportunity or its lead: refused with a link to it.

**Evidence** [opportunity.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L705-L718) `validate_no_customer_exists`

---

<a id="e-crm-318"></a>

### E-CRM-318 · Making a supplier quotation

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_supplier_quotation` · applies to Opportunity, Supplier Quotation · confidence high

A supplier quotation is mapped with the opportunity reference; item unit maps to `stock_uom`.

**Evidence** [opportunity.py L722–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L722-L733) `make_supplier_quotation`

---

<a id="e-crm-319"></a>

### E-CRM-319 · Bulk status change

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.set_multiple_status (POST, list view)` · applies to Opportunity · confidence high

Each named opportunity is loaded, given the new status and saved, so permissions and status validations apply to each; an error aborts the request.

**Edge cases**

- The names are always parsed as JSON text.

**Evidence** [opportunity.py L737–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L737-L742) `set_multiple_status`

---

<a id="e-crm-320"></a>

### E-CRM-320 · Auto closing replied opportunities

`automation` · trigger `scheduler: daily_maintenance` · applies to Opportunity · confidence high

With N = CRM Settings `close_opportunity_after_days`, or 15 when empty or zero, all opportunities with status Replied not modified for more than N days are set to Closed directly, without document hooks.

**Settings**

- CRM Settings `close_opportunity_after_days`.

**Evidence** [opportunity.py L745–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L745-L759) `auto_close_opportunity`; [hooks.py L569–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L571) `<module>`

---

<a id="e-crm-321"></a>

### E-CRM-321 · Opportunity from an e-mail

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_opportunity_from_communication (POST)` · applies to Opportunity, Lead, Communication · confidence high

The caller needs permission on the communication. If it already references an opportunity that name is returned. Otherwise the referenced lead is used, or one is obtained from the communication; a Lead opportunity for the company is inserted with normal permissions and the communication linked to it.

**Refused when**

- No permission on the communication: refused.

**Evidence** [opportunity.py L763–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L763-L794) `make_opportunity_from_communication`

---

<a id="e-crm-322"></a>

### E-CRM-322 · Prospect form data on load

`integration` · trigger `onload` · applies to Prospect · confidence high

When a prospect form is opened, the addresses and contacts linked to the prospect are loaded and sent to the client.

**Evidence** [prospect.py L44–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L44-L45) `Prospect.onload`

---

<a id="e-crm-323"></a>

### E-CRM-323 · Prospect validation

`validation` · trigger `validate` · applies to Prospect · confidence high

A prospect validates its lead rows and then fills note authors.

**Evidence** [prospect.py L47–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L47-L49) `Prospect.validate`

---

<a id="e-crm-324"></a>

### E-CRM-324 · A lead belongs to one prospect, once

`validation` · trigger `validate` · applies to Prospect · confidence high

No lead may appear twice in the lead rows, and no lead may already be listed in another prospect.

**Refused when**

- A lead is added more than once: refused.
- A lead is already in another prospect: refused (message rule separate).

**Evidence** [prospect.py L51–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L51-L60) `Prospect.validate_leads`

---

<a id="e-crm-325"></a>

### E-CRM-325 · Message for a lead held by another prospect

`permission` · trigger `called-by: validate_leads` · applies to Prospect · confidence high

The save is refused. The other prospect is named in the message only when the user may read it.

**Refused when**

- The lead is already in another prospect: refused.

**Evidence** [prospect.py L65–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L65-L69) `Prospect.throw_lead_in_other_prospect`

---

<a id="e-crm-326"></a>

### E-CRM-326 · Source leads of a prospect

`data-model` · trigger `called-by: CRM helpers` · applies to Prospect · confidence high

The source leads are the non-empty `lead` values of the lead rows.

**Evidence** [prospect.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L62-L63) `Prospect.get_source_leads`

---

<a id="e-crm-327"></a>

### E-CRM-327 · Linking lead contacts and addresses to the prospect

`automation` · trigger `on_update` · applies to Prospect, Contact, Address · confidence high

For each lead row every contact or address linked to the lead gets an additional link to the prospect, if it has none, and is saved ignoring permissions.

**Evidence** [prospect.py L71–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L71-L72) `Prospect.on_update`; [prospect.py L96–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L96-L113) `Prospect.link_with_lead_contact_and_address`

---

<a id="e-crm-328"></a>

### E-CRM-328 · Deleting a prospect

`state` · trigger `on_trash` · applies to Prospect, Contact, Address · confidence high

Contacts and addresses linked to the prospect are deleted when the prospect is their only link; otherwise only the prospect link is removed and the record saved. Normal delete and save permissions apply.

**Evidence** [prospect.py L74–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L74-L75) `Prospect.on_trash`; [address_and_contact.py L142–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L142-L161) `delete_contact_and_address`

---

<a id="e-crm-329"></a>

### E-CRM-329 · History carried to a new prospect

`automation` · trigger `after_insert` · applies to Prospect, Lead, Opportunity · confidence high

For each lead row and each opportunity row, open events are linked to the prospect; comments and communications are also carried forward only when CRM Settings `carry_forward_communication_and_comments` is on. The ignore-permissions flag of the insert is honoured.

**Settings**

- CRM Settings `carry_forward_communication_and_comments`.

**Evidence** [prospect.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L77-L94) `Prospect.after_insert`

---

<a id="e-crm-330"></a>

### E-CRM-330 · Making a customer from a prospect

`integration` · trigger `api: erpnext.crm.doctype.prospect.prospect.make_customer` · applies to Prospect, Customer · confidence high

After the conversion checks an unsaved Customer is mapped: company name to customer name, currency to `default_currency`, and fax.

**Evidence** [prospect.py L117–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L117-L142) `make_customer`

---

<a id="e-crm-331"></a>

### E-CRM-331 · Defaults of the customer from a prospect

`defaulting` · trigger `called-by: prospect make_customer` · applies to Customer · confidence high

The type is Company, `company_name` is the prospect name, the group is the prospect group or the default. With exactly one lead that has no customer yet, that lead is recorded as `lead_name`.

**Evidence** [prospect.py L120–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L120-L126) `make_customer.set_missing_values`

---

<a id="e-crm-332"></a>

### E-CRM-332 · A prospect is converted once

`validation` · trigger `called-by: make_customer` · applies to Prospect, Customer · confidence high

The user needs read permission on the prospect and create permission on Customer. A customer with this `prospect_name` blocks a second conversion; it is named only when the user may read it.

**Refused when**

- No permission on the prospect or to create customers: refused.
- The prospect is already a customer: refused.

**Evidence** [prospect.py L145–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L145-L158) `validate_not_converted`

---

<a id="e-crm-333"></a>

### E-CRM-333 · Making an opportunity from a prospect

`integration` · trigger `api: erpnext.crm.doctype.prospect.prospect.make_opportunity` · applies to Prospect, Opportunity · confidence high

An unsaved Opportunity is mapped with the prospect as `party_name` and the prospect owner as opportunity owner, using normal permissions.

**Evidence** [prospect.py L162–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L162-L182) `make_opportunity`

---

<a id="e-crm-334"></a>

### E-CRM-334 · Defaults of the opportunity from a prospect

`defaulting` · trigger `called-by: prospect make_opportunity` · applies to Opportunity · confidence high

The source type is Prospect, the customer name is the company name and the customer group is the prospect group or the default.

**Evidence** [prospect.py L163–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L163-L166) `make_opportunity.set_missing_values`

---

<a id="e-crm-335"></a>

### E-CRM-335 · Opportunities of a prospect

`report` · trigger `api: erpnext.crm.doctype.prospect.prospect.get_opportunities` · applies to Prospect, Opportunity · confidence high

Returns the permission-filtered opportunities whose source is this prospect, with owner, stage, status, expected closing, probability, amount, currency, contact details, creation and name.

**Evidence** [prospect.py L186–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L186-L204) `get_opportunities`

---

<a id="e-crm-336"></a>

### E-CRM-336 · Report date range check

`validation` · trigger `report execution` · applies to Campaign Efficiency, First Response Time for Opportunity, Lead Conversion Time, Lead Details · confidence high

When filters carry both `from_date` and `to_date` and the from date is later than the to date, the report is refused; missing filters skip the check.

**Refused when**

- From Date is after To Date: refused.

**Evidence** [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [campaign_efficiency.py L13–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L13-L19) `execute`

---

<a id="e-crm-337"></a>

### E-CRM-337 · Campaign efficiency report

`report` · trigger `report:Campaign Efficiency` · applies to Campaign Efficiency · confidence high

After the date range check the report lists one row per UTM campaign value with its columns of counts, order value and ratios.

**Evidence** [campaign_efficiency.py L13–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L13-L19) `execute`; [campaign_efficiency.py L22–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L22-L33) `get_columns`

---

<a id="e-crm-338"></a>

### E-CRM-338 · Campaign efficiency figures

`calculation` · trigger `report:Campaign Efficiency` · applies to Campaign Efficiency · confidence high

Permission-filtered leads with `utm_campaign` set, created from `from_date` and before the day after `to_date`, are grouped by campaign. Per group: lead count; quotations, opportunities and ordered quotations of the leads and of customers made from them; order value (0 if none). Ratios are opportunities/leads, quotations/leads and ordered/quotations times 100, using 1 for a zero denominator.

**Formula**

opp_lead = opp_count/lead_count*100; quot_lead = quot_count/lead_count*100; order_quot = order_count/quot_count*100

**Evidence** [campaign_efficiency.py L36–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L36-L69) `get_lead_data`; [campaign_efficiency.py L13–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L13-L19) `execute`

---

<a id="e-crm-339"></a>

### E-CRM-339 · Customers converted from the grouped leads

`calculation` · trigger `called-by: get_lead_data` · applies to Campaign Efficiency · confidence high

Customers the user may list whose `lead_name` is one of the leads.

**Evidence** [campaign_efficiency.py L72–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L72-L73) `get_converted_customers`

---

<a id="e-crm-340"></a>

### E-CRM-340 · Quotation count of a campaign

`calculation` · trigger `called-by: get_lead_data` · applies to Campaign Efficiency · confidence high

Counts submitted quotations made to the leads or their customers.

**Evidence** [campaign_efficiency.py L76–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L76-L77) `get_lead_quotation_count`

---

<a id="e-crm-341"></a>

### E-CRM-341 · Opportunity count of a campaign

`calculation` · trigger `called-by: get_lead_data` · applies to Campaign Efficiency · confidence high

Counts opportunities from the leads or their customers, in any state.

**Evidence** [campaign_efficiency.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L80-L81) `get_lead_opp_count`

---

<a id="e-crm-342"></a>

### E-CRM-342 · Ordered quotation count of a campaign

`calculation` · trigger `called-by: get_lead_data` · applies to Campaign Efficiency · confidence high

Counts quotations of the leads or their customers with status Ordered or Partially Ordered; no document status filter is added.

**Evidence** [campaign_efficiency.py L84–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L84-L91) `get_quotation_ordered_count`

---

<a id="e-crm-343"></a>

### E-CRM-343 · Counting by lead or customer party

`calculation` · trigger `called-by: campaign counts` · applies to Campaign Efficiency · confidence high

Documents whose party type is Lead with a party among the leads are counted, plus those of type Customer among the converted customers; empty lists are skipped. The count is not permission filtered.

**Evidence** [campaign_efficiency.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L94-L101) `count_by_party`

---

<a id="e-crm-344"></a>

### E-CRM-344 · Order value of a campaign

`calculation` · trigger `called-by: get_lead_data` · applies to Campaign Efficiency · confidence high

The sum of `base_net_amount` (company currency) of submitted Sales Order Item rows whose `prevdoc_docname` is a quotation made to the leads or their customers.

**Evidence** [campaign_efficiency.py L104–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L104-L121) `get_order_amount`

---

<a id="e-crm-345"></a>

### E-CRM-345 · First response time report

`report` · trigger `report:First Response Time for Opportunity` · applies to First Response Time for Opportunity · confidence high

For opportunities created between `from_date` and `to_date` with `first_response_time` above 0 and that the user may see, the report shows per creation date the average first response time (a duration), newest date first.

**Evidence** [first_response_time_for_opportunity.py L13–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/first_response_time_for_opportunity/first_response_time_for_opportunity.py#L13-L42) `execute`

---

<a id="e-crm-346"></a>

### E-CRM-346 · Opportunities a user may report on

`permission` · trigger `called-by: report execute` · applies to First Response Time for Opportunity · confidence high

The opportunity set is built with permission checks on, limited to the company filter when given.

**Evidence** [first_response_time_for_opportunity.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/first_response_time_for_opportunity/first_response_time_for_opportunity.py#L45-L47) `get_permitted_opportunities`

---

<a id="e-crm-347"></a>

### E-CRM-347 · Lead conversion time report

`report` · trigger `report:Lead Conversion Time` · applies to Lead Conversion Time · confidence high

One row per converted lead gives customer, number of interactions, days of conversion and support tickets, followed by an Average row with the arithmetic mean of each figure. With no rows a message says nothing was found.

**Edge cases**

- The average is not rounded.

**Evidence** [lead_conversion_time.py L13–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.py#L13-L53) `execute`

---

<a id="e-crm-348"></a>

### E-CRM-348 · Lead conversion time columns

`report` · trigger `report:Lead Conversion Time` · applies to Lead Conversion Time · confidence high

Columns are customer, number of interactions, duration in days and support tickets.

**Evidence** [lead_conversion_time.py L56–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.py#L56-L78) `get_columns`

---

<a id="e-crm-349"></a>

### E-CRM-349 · One row per lead

`calculation` · trigger `report:Lead Conversion Time` · applies to Lead Conversion Time · confidence high

Lead opportunities are processed in creation order; once a lead has produced a row its later opportunities are skipped.

**Evidence** [lead_conversion_time.py L81–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.py#L81-L91) `get_communication_details`

---

<a id="e-crm-350"></a>

### E-CRM-350 · Opportunities considered for conversion

`calculation` · trigger `report:Lead Conversion Time` · applies to Lead Conversion Time · confidence high

Permission-filtered opportunities from a Lead, oldest first, with party, customer name and contact e-mail.

**Evidence** [lead_conversion_time.py L94–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.py#L94-L100) `get_lead_opportunities`

---

<a id="e-crm-351"></a>

### E-CRM-351 · Conversion figures of a lead

`calculation` · trigger `report:Lead Conversion Time` · applies to Lead Conversion Time · confidence high

The first submitted Sales Invoice with the contact e-mail posted within the filter dates is required, as are communications sent by that address on or before its posting date and a first contact date. Interactions is that count, duration is days from first contact to invoice date, tickets is the number of Issues raised by the address.

**Edge cases**

- A negative duration is possible if the first mail to the address is after the invoice.

**Formula**

duration = date_diff(invoice_date, first_contact_date)

**Evidence** [lead_conversion_time.py L103–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.py#L103-L144) `get_conversion_details`

---

<a id="e-crm-352"></a>

### E-CRM-352 · First contact date

`calculation` · trigger `called-by: get_conversion_details` · applies to Lead Conversion Time · confidence high

Communications whose recipients contain the address and have a date are read oldest first; the date of the first one in which the address is an exact recipient is returned.

**Evidence** [lead_conversion_time.py L147–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.py#L147-L158) `get_first_contact_date`

---

<a id="e-crm-353"></a>

### E-CRM-353 · Exact recipient match

`calculation` · trigger `called-by: get_first_contact_date` · applies to Lead Conversion Time · confidence high

The recipient list is split into addresses and compared to the e-mail ignoring letter case.

**Evidence** [lead_conversion_time.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_conversion_time/lead_conversion_time.py#L161-L162) `is_recipient`

---

<a id="e-crm-354"></a>

### E-CRM-354 · Lead details report

`report` · trigger `report:Lead Details` · applies to Lead Details · confidence high

After the date range check the report returns its columns and the lead rows built by the report query.

**Evidence** [lead_details.py L14–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_details/lead_details.py#L14-L18) `execute`

---

<a id="e-crm-355"></a>

### E-CRM-355 · Lead details columns

`report` · trigger `report:Lead Details` · applies to Lead Details · confidence high

Columns are lead, name, designation, status, owner of the lead, territory, source, e-mail, mobile, phone, record owner, company, address, postal code, city, state and country.

**Evidence** [lead_details.py L21–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_details/lead_details.py#L21-L77) `get_columns`

---

<a id="e-crm-356"></a>

### E-CRM-356 · Lead details rows

`report` · trigger `report:Lead Details` · applies to Lead Details · confidence high

Leads of the filtered company, or with no company, created between `from_date` and `to_date` (by creation date) are returned with name, designation, status, owner, territory, source, contacts and record owner, each joined to one address. Address lines 1 and 2 that are not empty are joined with a comma; postal code, city, state and country come from the same address. No user permission filter is applied by this query.

**Edge cases**

- No ordering is specified.

**Porting notes**

- The query is built directly on the tables, so record level permissions are not applied.

**Evidence** [lead_details.py L80–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_details/lead_details.py#L80-L120) `get_data`

---

<a id="e-crm-357"></a>

### E-CRM-357 · Lead details filters

`report` · trigger `report:Lead Details` · applies to Lead Details · confidence high

A `territory` filter includes that territory and all its descendants. A `status` filter requires an exact status.

**Evidence** [lead_details.py L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_details/lead_details.py#L113-L120) `get_data`

---

<a id="e-crm-358"></a>

### E-CRM-358 · Address shown for a lead

`calculation` · trigger `report:Lead Details` · applies to Lead Details · confidence high

Among the Address records dynamically linked to the lead that are not disabled, the primary address is preferred and otherwise the oldest; exactly one is used.

**Evidence** [lead_details.py L123–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_details/lead_details.py#L123-L141) `get_first_address`

---

<a id="e-crm-359"></a>

### E-CRM-359 · Lead owner efficiency report

`report` · trigger `report:Lead Owner Efficiency` · applies to Lead Owner Efficiency · confidence high

After the date range check the same lead statistics as the campaign efficiency report are computed, grouped by `lead_owner` (the group label Lead Owner is converted to that field). Leads without an owner are excluded.

**Evidence** [lead_owner_efficiency.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_owner_efficiency/lead_owner_efficiency.py#L11-L17) `execute`; [campaign_efficiency.py L36–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L36-L52) `get_lead_data`; [campaign_efficiency.py L53–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L53-L69) `get_lead_data`; [lead_owner_efficiency.py L20–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_owner_efficiency/lead_owner_efficiency.py#L20-L28) `get_columns`

---

<a id="e-crm-360"></a>

### E-CRM-360 · Lead owner efficiency columns

`report` · trigger `report:Lead Owner Efficiency` · applies to Lead Owner Efficiency · confidence high

Columns are lead owner, lead count, opportunity count, quotation count, order count, order value and the three percentages opportunities per lead, quotations per lead and orders per quotation.

**Evidence** [lead_owner_efficiency.py L20–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_owner_efficiency/lead_owner_efficiency.py#L20-L37) `get_columns`

---
