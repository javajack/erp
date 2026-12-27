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

If a contact was chosen or created, a link row to the lead, titled with `lead_name`, is appended and the contact is saved normally. This function sets no permission bypass of its own.

**Evidence** [lead.py L132–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L132-L133) `Lead.after_insert`; [lead.py L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L211-L217) `Lead.link_to_contact`

---

<a id="e-crm-242"></a>

### E-CRM-242 · Prospect row kept in step with the lead

`automation` · trigger `on_update, set_status(update), Customer.update_lead_status` · applies to Lead, Prospect · confidence high

If the lead appears in a Prospect Lead row, the first such row is updated directly with lead name, e-mail, mobile, owner and status; the parent Prospect is not saved. This happens on every lead update, on a stored status refresh and when a Customer is created from the lead.

**Edge cases**

- Only one row is updated when a lead is listed in several prospects.

**Evidence** [lead.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L135-L136) `Lead.on_update`; [lead.py L219–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L219-L232) `Lead.update_prospect`; [customer.py L412–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L412-L414) `Customer.update_lead_status`; [lead.py L110–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L110-L112) `Lead.set_status`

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

**Edge cases**

- When mandatory checks are ignored and there is neither company name nor e-mail, the lead name simply stays empty.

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

`integration` · trigger `api: Lead.create_prospect_and_contact (called from the Create Opportunity dialog of the Lead form)` · applies to Lead, Contact, Prospect · confidence high

The caller needs `write` permission on the lead. When `create_contact` is set, a contact is built from the lead ([E-CRM-252](/kb/rules/e-crm-3/#e-crm-252)) and the lead is added to its links. When `create_prospect` is set, the caller also needs `create` permission on Prospect, and a prospect is created with `prospect_name` as company name ([E-CRM-253](/kb/rules/e-crm-3/#e-crm-253)). When neither is set nothing is created. The contact is handled before the Prospect permission is checked.

**Refused when**

- No write permission on the lead: refused.
- No create permission on Prospect when a prospect is requested: refused.

**Porting notes**

- A refusal on the Prospect permission comes after the contact insert; undoing it relies on the request transaction being rolled back.

**Evidence** [lead.py L265–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L265-L275) `Lead.create_prospect_and_contact`; [lead.py L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L211-L217) `Lead.link_to_contact`; [lead.js L163–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.js#L163-L178) `<module>`

---

<a id="e-crm-252"></a>

### E-CRM-252 · Contact built from a lead

`defaulting` · trigger `called-by: before_insert, create_prospect_and_contact` · applies to Contact · confidence high

If the lead has no `lead_name`, it is first derived from the name parts, else the company name, else the part of the e-mail before the at sign. The contact takes `first_name` (else the lead name), `last_name`, `salutation`, `gender`, `job_title` as `designation` and `company_name`. It gets `email_id` as primary e-mail, `phone` as primary phone and `mobile_no` as primary mobile number, each only when present. It is inserted ignoring permissions and then reloaded, so that changes made by hooks on Contact are picked up.

**Refused when**

- The lead has no name of any kind, no company name, no e-mail and mandatory checks are not switched off: a lead requires a person or organization name.

**Evidence** [lead.py L277–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L277-L306) `Lead.create_contact`; [lead.py L165–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L165-L169) `Lead.set_full_name`; [lead.py L171–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L171-L179) `Lead.set_lead_name`

---

<a id="e-crm-253"></a>

### E-CRM-253 · Prospect built from a lead

`defaulting` · trigger `called-by: create_prospect_and_contact` · applies to Prospect · confidence high

A new Prospect takes the given company name, else the lead's `company_name`; the lead's `no_of_employees`, `industry`, `market_segment`, `annual_revenue`, `territory`, `fax`, `website`, `company` and `notes`; `lead_owner` as `prospect_owner`; and one lead row with this lead's name, e-mail, mobile, owner and status. It is saved ignoring permissions and mandatory checks. The record is named after its `company_name`.

**Refused when**

- Saving raises a duplicate-entry error: the user is told that the prospect of that name already exists.

**Edge cases**

- Other refusals of the save, such as the lead already being in another prospect ([E-CRM-324](/kb/rules/e-crm-3/#e-crm-324)), are passed on unchanged.

**Evidence** [lead.py L308–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L308-L339) `Lead.create_prospect`; [prospect.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.json#L5-L5) `<module>`

---

<a id="e-crm-254"></a>

### E-CRM-254 · Making a customer from a lead

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_customer; Lead form` · applies to Lead, Customer · confidence high

The call is refused for a disabled lead ([E-CRM-259](/kb/rules/e-crm-3/#e-crm-259)). Otherwise an unsaved Customer is mapped from the lead ([E-CRM-255](/kb/rules/e-crm-3/#e-crm-255)) without ignoring permissions, so the caller needs create access on Customer and read access on the lead.

**Evidence** [lead.py L343–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L343-L345) `make_customer`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-255"></a>

### E-CRM-255 · Customer mapped from a lead

`defaulting` · trigger `called-by: make_customer; create_customer_from_lead (Quotation conversion, may ignore permissions)` · applies to Customer · confidence high

Fields with the same name are copied from the Lead, except `disabled` and fields marked not to be copied. The lead record name goes to `lead_name`, `company_name` to `customer_name`, `contact_no` to `phone_1` and `fax` to `fax_1`. With a `company_name` the `customer_type` is Company and the customer is named after it; otherwise the type is Individual and the name is the lead's `lead_name`. An empty `customer_group` takes the default Customer Group, and the default address and default contact of the lead, when they exist, become the primary address and primary contact.

**Evidence** [lead.py L348–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L348-L387) `_make_customer`; [lead.py L349–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L349-L365) `_make_customer.set_missing_values`; [mapper.py L192–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L219) `map_fields`; [quotation.py L698–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L698-L707) `create_customer_from_lead`

---

<a id="e-crm-256"></a>

### E-CRM-256 · Making an opportunity from a lead

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_opportunity; Lead form; Opportunity form when a Lead is chosen as party` · applies to Lead, Opportunity · confidence high

A disabled lead is refused ([E-CRM-259](/kb/rules/e-crm-3/#e-crm-259)). An unsaved Opportunity is mapped, with same-named fields copied: the source document type goes to `opportunity_from`, the lead record name to `party_name`, `lead_name` to `contact_display`, `company_name` to `customer_name`, `email_id` to `contact_email`, `mobile_no` to `contact_mobile`, `lead_owner` to `opportunity_owner`, and the `notes` rows are carried over. The linked address and contact of the lead are then filled in ([E-CRM-258](/kb/rules/e-crm-3/#e-crm-258)). The caller needs create access on Opportunity and read access on the lead.

**Evidence** [lead.py L391–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L391-L419) `make_opportunity`; [lead.py L394–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L394-L395) `make_opportunity.set_missing_values`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`; [mapper.py L192–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L219) `map_fields`; [opportunity.js L36–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L36-L48) `<module>`

---

<a id="e-crm-257"></a>

### E-CRM-257 · Making a quotation from a lead

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_quotation; Lead form` · applies to Lead, Quotation · confidence high

A disabled lead is refused ([E-CRM-259](/kb/rules/e-crm-3/#e-crm-259)). An unsaved Quotation is mapped from the lead, with same-named fields copied and the lead record name as `party_name`, and the lead's linked address and contact are filled in ([E-CRM-258](/kb/rules/e-crm-3/#e-crm-258)). `quotation_to` is then set to Lead, after which the quotation runs, in order, `set_missing_values`, `set_other_charges` and `calculate_taxes_and_totals`. The caller needs create access on Quotation and read access on the lead.

**Evidence** [lead.py L423–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L423-L442) `make_quotation`; [lead.py L426–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L426-L427) `make_quotation.set_missing_values`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`

---

<a id="e-crm-258"></a>

### E-CRM-258 · Address and contact of a mapped document

`defaulting` · trigger `called-by: make_opportunity, make_quotation` · applies to Opportunity, Quotation · confidence high

One Address and one Contact dynamically linked to the source record are looked up, each with a limit of 1 and no ordering given. When found, the address goes to `customer_address` and the contact to `contact_person`; when not found the target fields are left as they are.

**Evidence** [lead.py L445–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L445-L472) `_set_missing_values`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-259"></a>

### E-CRM-259 · Disabled lead cannot start documents

`validation` · trigger `called-by: make_customer, make_opportunity, make_quotation (lead), Opportunity.validate_lead, Quotation.validate_lead` · applies to Lead, Opportunity, Quotation, Customer · confidence high

If the lead has `disabled` set, creating a customer, opportunity or quotation from it is refused with a party disabled error.

**Refused when**

- The lead is disabled: the user is told to enable it first.

**Edge cases**

- Quotation validation applies the check only to a new quotation to a Lead that is not an amendment; the Opportunity applies it only when the party changes ([E-CRM-301](/kb/rules/e-crm-3/#e-crm-301)).

**Evidence** [lead.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L475-L480) `validate_lead_is_enabled`; [quotation.py L183–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L183-L187) `Quotation.validate_lead`

---

<a id="e-crm-260"></a>

### E-CRM-260 · Lead details for transactions

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.get_lead_details; Quotation form; selling controller when filling missing values of a transaction with a lead` · applies to Quotation, Lead · confidence high

Without a lead an empty result is returned. The caller needs permission on the lead. The result holds `territory`, `customer_name` (company name else lead name), `contact_display` (the lead name), `contact_email`, `contact_mobile` and `contact_phone`. It also holds the lead's default address as `customer_address` with its display text, the shipping address and its display text, and the company address. The tax template found for the posting date, company and those addresses is returned as `taxes_and_charges` only when one is found ([E-CRM-449](/kb/rules/e-crm-4/#e-crm-449)).

**Refused when**

- No permission on the lead: refused.

**Edge cases**

- A selling transaction only fills fields that are still empty with these values (`update_if_missing`).

**Evidence** [lead.py L484–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L484-L520) `get_lead_details`; [party.py L255–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L255-L299) `set_address_details`; [selling_controller.py L206–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L206-L217) `SellingController.set_missing_lead_customer_details`

---

<a id="e-crm-261"></a>

### E-CRM-261 · Lead created from an e-mail or call

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.make_lead_from_communication (POST); Communication form and opportunity creation` · applies to Lead, Communication · confidence high

The caller needs permission on the communication and `create` permission on Lead, also when an existing lead is reused. A lead is matched first by `email_id` equal to the sender, then by `mobile_no` equal to the communication's `phone_no`. If neither matches, a Lead is inserted with `sender_full_name` as `lead_name`, the sender as e-mail and the phone number as mobile, with mandatory checks off but permissions on. Unless `ignore_communication_links` is set, the communication is given the lead as its reference, its status becomes Linked and it is saved ignoring permissions; when the flag is set the communication is not changed. The lead name is returned.

**Refused when**

- No permission on the communication: refused.
- No permission to create leads: refused.

**Evidence** [lead.py L524–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L524-L556) `make_lead_from_communication`; [inbox.py L129–134](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/email/inbox.py#L129-L134) `link_communication_to_document`

---

<a id="e-crm-262"></a>

### E-CRM-262 · Finding leads by phone number

`calculation` · trigger `called-by: CallLog.before_insert` · applies to Lead · confidence high

Leads whose phone, WhatsApp or mobile number matches the broad pattern are read newest first and only those with a field whose comparison key equals the searched key are returned. A number too short to have a key matches nothing.

**Evidence** [lead.py L559–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L559-L574) `get_leads_with_phone_number`; [call_log.py L62–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L62-L69) `CallLog.before_insert`

---

<a id="e-crm-263"></a>

### E-CRM-263 · Adding a lead to an existing prospect

`integration` · trigger `api: erpnext.crm.doctype.lead.lead.add_lead_to_prospect (POST); Lead form` · applies to Lead, Prospect · confidence high

When a lead is given, the caller needs `read` permission on it. A row holding only the `lead` is appended to the prospect, which is saved with normal permissions and full validation, so a repeated lead or a lead of another prospect is refused ([E-CRM-324](/kb/rules/e-crm-3/#e-crm-324)). The row's name, status, e-mail, mobile and owner come from the fetch rules of the row definition. When `carry_forward_communication_and_comments` is on, the lead's comments are copied and its communications linked to the prospect; open events of the lead are always linked, in either case only if the user may read the lead. A success message is shown.

**Settings**

- CRM Settings `carry_forward_communication_and_comments`.

**Refused when**

- No read permission on the lead: refused.

**Evidence** [lead.py L578–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L578-L599) `add_lead_to_prospect`; [prospect_lead.json L28–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect_lead/prospect_lead.json#L28-L74) `<module>`; [utils.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L211-L213) `can_read_source`

---

<a id="e-crm-264"></a>

### E-CRM-264 · Lead dashboard links

`report` · trigger `form dashboard` · applies to Lead · confidence high

The lead dashboard lists Opportunity, Quotation and Prospect records. The default linking field is `lead`; Quotation and Opportunity are matched by `party_name`, and the declaration ties `party_name` to the lead type through the `quotation_to` field.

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

The party's contact list and address list are loaded, and the opportunity's own entries that are not already in them are appended at the end. The merged lists replace the opportunity's lists sent to the form.

**Evidence** [opportunity.py L110–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L110-L118) `Opportunity.add_party_address_and_contact`

---

<a id="e-crm-268"></a>

### E-CRM-268 · After a new opportunity is created

`automation` · trigger `after_insert` · applies to Opportunity, Lead, Prospect · confidence high

For a Lead opportunity, the lead status is recalculated and stored (a lead with status Do Not Contact is left unchanged), then the lead's open ToDos are moved to the opportunity and the opportunity is added as a participant of the lead's open events. Both are skipped unless the ignore-permissions flag is set or the user may read the lead. For Lead and Prospect opportunities the history is then carried forward ([E-CRM-269](/kb/rules/e-crm-3/#e-crm-269)). Nothing of this happens for a Customer opportunity. Storing the lead status also refreshes the lead row in its prospect ([E-CRM-242](/kb/rules/e-crm-3/#e-crm-242)); for a Do Not Contact lead neither happens.

**Evidence** [opportunity.py L120–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L120-L129) `Opportunity.after_insert`; [lead.py L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L106-L112) `Lead.set_status`; [utils.py L152–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L152-L162) `link_open_tasks`; [utils.py L165–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L165-L173) `link_open_events`; [utils.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L211-L213) `can_read_source`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-crm-269"></a>

### E-CRM-269 · Carry forward of comments and communications

`automation` · trigger `after_insert` · applies to Opportunity · confidence high

Only when CRM Settings `carry_forward_communication_and_comments` is on: every comment of type Comment on the source lead or prospect is inserted again as a copy on the opportunity, and every communication that references the source, or is linked to it, gets an added link to the opportunity. Each step is skipped unless the ignore-permissions flag is set or the user may read the source.

**Settings**

- CRM Settings `carry_forward_communication_and_comments`.

**Evidence** [opportunity.py L131–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L131-L135) `Opportunity.carry_forward_communication`; [utils.py L52–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L52-L66) `copy_comments`; [utils.py L69–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L69-L77) `link_communications`; [utils.py L80–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L80-L90) `get_linked_communication_list`; [utils.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L211-L213) `can_read_source`

---

<a id="e-crm-270"></a>

### E-CRM-270 · Opportunity validation sequence

`validation` · trigger `validate` · applies to Opportunity · confidence high

Validation runs in this order: default type; disabled lead check; finding or creating a party from the contact e-mail; party type check; item details; whole-number units; customer name; frozen or disabled customer check; address and contact defaults; address and contact link check; refresh of party fields; restricted items; copying of empty fields from the party; quantities; status; lost date; exchange rate; note authors; title; totals. The first refusal stops the rest.

**Refused when**

- A quantity with a fraction is entered for a unit that must be a whole number: refused with the row and unit.

**Edge cases**

- The whole-number check covers every child row holding a `uom`: a `qty` that is not whole, at the field precision, is refused for a unit marked `must_be_whole_number`; empty or zero quantities pass this check. The same routine also refuses disabled units.

**Evidence** [opportunity.py L137–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L137-L160) `Opportunity.validate`; [transaction_base.py L785–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L785-L795) `validate_uom_is_integer`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`; [transaction_base.py L825–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L839) `validate_qty_is_integer`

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

After every save, including the first, the prospect opportunity row is synchronised ([E-CRM-291](/kb/rules/e-crm-3/#e-crm-291)). When `status` changed in this save, the source lead status is also recalculated ([E-CRM-275](/kb/rules/e-crm-3/#e-crm-275)).

**Evidence** [opportunity.py L162–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L162-L165) `Opportunity.on_update`

---

<a id="e-crm-273"></a>

### E-CRM-273 · Lead status after deletion

`automation` · trigger `after_delete` · applies to Opportunity, Lead · confidence high

After an opportunity is deleted the source lead status is recalculated. The recalculation and its guards are in [E-CRM-275](/kb/rules/e-crm-3/#e-crm-275).

**Evidence** [opportunity.py L167–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L167-L168) `Opportunity.after_delete`

---

<a id="e-crm-274"></a>

### E-CRM-274 · Source leads of an opportunity

`data-model` · trigger `called-by: CRMNote.get_lead_notes (note authorship)` · applies to Opportunity · confidence high

The source lead list of an opportunity is its party when it comes from a Lead and has a party, and empty otherwise. It is used so that a note copied from that lead keeps the author and time it had there.

**Evidence** [opportunity.py L170–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L170-L173) `Opportunity.get_source_leads`; [utils.py L329–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L329-L339) `CRMNote.get_lead_notes`

---

<a id="e-crm-275"></a>

### E-CRM-275 · Recalculating the source lead

`automation` · trigger `called-by: on_update, after_delete` · applies to Opportunity, Lead · confidence high

Only for a Lead opportunity whose lead still exists, the lead status is recalculated and stored. A lead with status Do Not Contact is not changed. Storing the status also refreshes the lead row in its prospect ([E-CRM-242](/kb/rules/e-crm-3/#e-crm-242)).

**Evidence** [opportunity.py L175–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L175-L177) `Opportunity.update_lead_status`; [lead.py L106–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L106-L108) `Lead.set_status`; [lead.py L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L106-L112) `Lead.set_status`

---

<a id="e-crm-276"></a>

### E-CRM-276 · Items restricted for the customer

`validation` · trigger `validate` · applies to Opportunity, Customer, Party Specific Item · confidence high

Only for a Customer opportunity with a party. The restriction comes from the Party Specific Item rules for the customer itself and for its customer group and every group above it, read ignoring permissions; with no rule nothing is checked. An item is allowed if any rule covers it: the item or the template it is a variant of is named, its item group is a named group or below one, or its brand is named. Every row with an `item_code` must be an allowed item.

**Refused when**

- A row holds an item not allowed for the customer: refused with the row number, item and customer.

**Evidence** [opportunity.py L179–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L179-L207) `Opportunity.validate_party_specific_items`; [party_specific_item.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L46-L48) `get_allowed_items_condition`; [party_specific_item.py L173–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L173-L189) `get_party_rules`; [party_specific_item.py L65–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L65-L79) `get_rules_condition`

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

Nothing is checked for a new opportunity or when `status` did not change. Otherwise the new status is checked against the linked quotations ([E-CRM-281](/kb/rules/e-crm-3/#e-crm-281)); when it passes and the previous status was Lost, `lost_reasons` is emptied and `order_lost_reason` is cleared.

**Edge cases**

- A newly inserted opportunity may carry any status.
- The competitor rows are not cleared when an opportunity leaves Lost.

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

**Edge cases**

- While an active quotation implies Quotation (and none is ordered), the statuses Open, Replied and Closed are still accepted.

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

When `status` changed in this save, including on first insert, `lost_on` is set to today for status Lost and cleared otherwise. When the status did not change, `lost_on` is left as it is.

**Evidence** [opportunity.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L256-L258) `Opportunity.set_lost_on`; [opportunity.py L260–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L260-L261) `Opportunity.get_lost_on`

---

<a id="e-crm-284"></a>

### E-CRM-284 · Lost date on status updates from quotations

`state` · trigger `set_status with update, called by linked documents such as Quotation` · applies to Opportunity · confidence high

When a status update that writes to the database changes the status, `lost_on` is also written at once: today for Lost, empty otherwise. Without `update`, or with an unchanged status, `lost_on` is not touched.

**Evidence** [opportunity.py L263–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L263-L268) `Opportunity.set_status`; [quotation.py L293–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L293-L298) `Quotation.update_opportunity_status`

---

<a id="e-crm-285"></a>

### E-CRM-285 · Automatic opportunity status

`state` · trigger `set_status called by linked documents (Quotation submit, cancel, loss, order and expiry paths)` · applies to Opportunity · confidence high

For an existing record the conditions are tried in this order and the first true one wins: a status of Closed stays Closed; an ordered quotation gives Converted; an active quotation gives Quotation; a lost quotation with no active one gives Lost; a status of Lost stays Lost; a status of Quotation with none of the above returns to Open. Otherwise the status is unchanged. The status passed by the caller is applied before the test. A change adds a comment to the opportunity, and is written to the database only when `update` is set.

**Edge cases**

- A new record is not evaluated.

**Evidence** [status_updater.py L252–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L252-L268) `StatusUpdater.get_status`; [status_updater.py L32–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L32-L39) `<module>`; [opportunity.py L263–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L263-L268) `Opportunity.set_status`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`; [quotation.py L285–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L285-L298) `Quotation.update_opportunity`

---

<a id="e-crm-286"></a>

### E-CRM-286 · Copying party fields onto the opportunity

`defaulting` · trigger `validate` · applies to Opportunity · confidence high

For every stored column of the opportunity whose value is empty or zero and whose name is also a field of the source document type, the value is read from the party record and set. An error for one field is ignored and the next field is processed.

**Evidence** [opportunity.py L270–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L270-L277) `Opportunity.map_fields`

---

<a id="e-crm-287"></a>

### E-CRM-287 · Default opportunity type

`defaulting` · trigger `validate` · applies to Opportunity · confidence high

A new opportunity saved without an `opportunity_type` is given the type Sales; existing records are not changed.

**Evidence** [opportunity.py L279–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L279-L281) `Opportunity.set_opportunity_type`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-288"></a>

### E-CRM-288 · Exchange rate of an opportunity

`calculation` · trigger `validate` · applies to Opportunity · confidence high

When the opportunity `currency` equals the company default currency, `conversion_rate` is 1.0. Otherwise a `for_selling` rate at the `transaction_date` is fetched when the rate is empty or zero, equals 1.0, or the currency of an existing record changed without the rate changing; any other entered rate is kept.

**Edge cases**

- The fetch may return 0.00 when no stored rate exists and the Currency Exchange Settings are disabled, leaving a zero rate and zero company-currency amounts.

**Evidence** [opportunity.py L283–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L283-L292) `Opportunity.set_exchange_rate`; [utils.py L124–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L124-L137) `get_exchange_rate`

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

For each item row, `amount` is `rate` times `qty`, `base_rate` is `conversion_rate` times `rate` and `base_amount` is `conversion_rate` times `amount`; missing values count as 0. `total` and `base_total` are the sums of `amount` and `base_amount`, and `base_opportunity_amount` is `opportunity_amount` times `conversion_rate`. No precision is applied. `opportunity_amount` itself is not derived from the items.

**Formula**

base_amount = conversion_rate * rate * qty; base_opportunity_amount = opportunity_amount * conversion_rate

**Evidence** [opportunity.py L301–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L301-L312) `Opportunity.calculate_totals`

---

<a id="e-crm-291"></a>

### E-CRM-291 · Prospect opportunity row

`automation` · trigger `on_update` · applies to Opportunity, Prospect · confidence high

The prospect is the party itself for Prospect opportunities or the prospect listing the lead. After removing a row left for a previous party, the row for this opportunity is updated in place or appended with amount, stage, owner, probability, expected closing, currency and contact; appending saves the prospect ignoring permissions and mandatory checks.

**Edge cases**

- Updating an existing row writes the row directly without saving or validating the prospect.
- Appending saves the whole prospect, so its own validations ([E-CRM-324](/kb/rules/e-crm-3/#e-crm-324)) can still refuse the save.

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

Only when `party_name` is empty and `contact_email` is set. Contacts with that `email_id` that carry a Customer link are searched; if the first result has a customer name, that customer becomes the party and `opportunity_from` becomes Customer. Otherwise a Lead with that `email_id` is used, or one is created ([E-CRM-294](/kb/rules/e-crm-3/#e-crm-294)), and `opportunity_from` becomes Lead. Any `opportunity_from` given earlier is overwritten.

**Porting notes**

- The customer query states no ordering, so with several matching customers the one chosen is undefined.

**Evidence** [opportunity.py L357–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L357-L380) `Opportunity.make_new_lead_if_required`; [opportunity.py L401–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L401-L403) `Opportunity.make_new_lead_if_required`

---

<a id="e-crm-294"></a>

### E-CRM-294 · Name of an automatically created lead

`defaulting` · trigger `called-by: make_new_lead_if_required` · applies to Lead · confidence high

The lead name is the full name of the user with that e-mail address; a result equal to the address counts as no name. When there is no name and the address contains an at sign, the part before it is split on dots, each piece is capitalised and followed by a space. If still empty the name is Unknown. The Lead is inserted ignoring permissions and e-mail validation; its other validations apply.

**Evidence** [opportunity.py L380–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L380-L400) `Opportunity.make_new_lead_if_required`

---

<a id="e-crm-295"></a>

### E-CRM-295 · Declaring an opportunity lost

`state` · trigger `api: Opportunity.declare_enquiry_lost (form and kanban)` · applies to Opportunity · confidence high

The action is refused while an active quotation exists ([E-CRM-296](/kb/rules/e-crm-3/#e-crm-296)), before anything else is looked at. Otherwise at least one lost reason is required. The status becomes Lost, the lost reason and competitor rows are replaced by those given, `order_lost_reason` is set when a detailed reason is given, and the opportunity is saved, so save permissions and validations apply.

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

An active quotation is a submitted quotation (`docstatus` 1) linked to the opportunity ([E-CRM-298](/kb/rules/e-crm-3/#e-crm-298)) whose status is not Lost, Cancelled or Expired. Ordered and partially ordered quotations therefore count as active.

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

Only for a Customer opportunity, and not when the global flag `ignore_party_validation` is set or there is no party. A disabled customer is refused. A frozen customer is refused unless the user holds the role named in the company setting `role_allowed_for_frozen_entries`.

**Settings**

- Company `role_allowed_for_frozen_entries`.

**Refused when**

- The customer is disabled: refused.
- The customer is frozen and the user lacks the allowed role: refused.

**Evidence** [opportunity.py L473–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L473-L475) `Opportunity.validate_party`; [party.py L954–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L954-L967) `validate_party_frozen_disabled`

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

**Edge cases**

- With no party, or another source type, `customer_name` is left as it is.

**Evidence** [opportunity.py L536–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L536-L550) `Opportunity.validate_cust_name`

---

<a id="e-crm-308"></a>

### E-CRM-308 · Item details on opportunity rows

`defaulting` · trigger `validate` · applies to Opportunity, Item · confidence high

For rows with an item code, empty item name, description, item group, brand and unit (from `stock_uom`) are filled from the item. Rows without a code and empty tables are skipped.

**Edge cases**

- The item is read without an existence check, so an unknown item code fails at this step with a program error rather than a message.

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

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.get_item_details; client: item code change on the Opportunity form` · applies to Opportunity, Item · confidence high

Read permission on the item is required when the item exists. The call returns `item_name`, `uom` (the stock unit), `description`, `image`, `item_group` and `brand`, each an empty string when missing. The form writes every returned value onto the row, replacing what was there.

**Refused when**

- No read permission on the item: refused.

**Evidence** [opportunity.py L585–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L585-L602) `get_item_details`; [opportunity.js L379–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.js#L379-L395) `<module>`

---

<a id="e-crm-312"></a>

### E-CRM-312 · Making a quotation from an opportunity

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_quotation (opportunity and quotation forms)` · applies to Opportunity, Quotation · confidence high

Same-named fields are copied from the opportunity. The source type goes to `quotation_to` and the opportunity name to `enq_no`. Item rows map with the opportunity name as `prevdoc_docname`, `parenttype` as `prevdoc_doctype` and `uom` as `stock_uom`, and are added only when the target had no item rows. Because the quotation has a link field to Opportunity and nothing else fills it, the mapper also sets it to this opportunity when the target field is empty. The quotation defaults of [E-CRM-313](/kb/rules/e-crm-3/#e-crm-313) then apply. The caller needs create access on Quotation and read access on the opportunity.

**Evidence** [opportunity.py L606–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L606-L655) `make_quotation`; [mapper.py L192–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L219) `map_fields`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`

---

<a id="e-crm-313"></a>

### E-CRM-313 · Defaults of the mapped quotation

`defaulting` · trigger `called-by: make_quotation` · applies to Quotation · confidence high

The `conversion_rate` is 1 when the quotation currency equals the company currency, else the `for_selling` rate at the quotation's `transaction_date`. The company's default sales tax template and its rows are applied when the template has rows, then `set_missing_values` and `calculate_taxes_and_totals` run. When the opportunity has no item rows the header `opportunity` is set explicitly to the opportunity (with items, see [E-CRM-312](/kb/rules/e-crm-3/#e-crm-312) for how it is still filled).

**Evidence** [opportunity.py L607–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L607-L631) `make_quotation.set_missing_values`

---

<a id="e-crm-314"></a>

### E-CRM-314 · Making a request for quotation

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_request_for_quotation` · applies to Opportunity, Request for Quotation · confidence high

An unsaved Request for Quotation is mapped with same-named fields copied. Each item row takes the opportunity item row as `opportunity_item`, the opportunity as `opportunity`, and the `uom`, and gets the `conversion_factor` of that item and unit: 1.0 for the stock unit, else the factor listed on the item or its variant template, else the general unit conversion, else 1.0. The caller needs create access on the target and read access on the opportunity.

**Evidence** [opportunity.py L659–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L659-L677) `make_request_for_quotation`; [opportunity.py L660–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L660-L661) `make_request_for_quotation.update_item`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`

---

<a id="e-crm-315"></a>

### E-CRM-315 · Making a customer from an opportunity

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_customer` · applies to Opportunity, Customer · confidence high

An unsaved Customer is mapped with same-named fields copied, `currency` as `default_currency` and `customer_name`, after which [E-CRM-316](/kb/rules/e-crm-3/#e-crm-316) applies. The caller needs create access on Customer and read access on the opportunity.

**Evidence** [opportunity.py L681–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L681-L702) `make_customer`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`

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

**Edge cases**

- For a Prospect opportunity no check is made for a customer already created from the prospect; only `opportunity_name` is searched.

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

The list of names is read from JSON text. Each opportunity is loaded, given the new status and saved, so save permissions and the status validations apply to each one. The first error stops the loop.

**Edge cases**

- A names value that is already a list is not accepted by the JSON parsing.

**Porting notes**

- Whether earlier saves are undone after a later failure relies on the request transaction.

**Evidence** [opportunity.py L737–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L737-L742) `set_multiple_status`

---

<a id="e-crm-320"></a>

### E-CRM-320 · Auto closing replied opportunities

`automation` · trigger `scheduler: daily_maintenance` · applies to Opportunity · confidence high

The number of days N is CRM Settings `close_opportunity_after_days` (definition default 15), with 15 also used when the value is empty or zero. Every Opportunity with status Replied whose `modified` time is earlier than now minus N days is set to Closed by one direct database update, without document validation or hooks, so lead status and prospect rows are not refreshed.

**Settings**

- CRM Settings `close_opportunity_after_days`.

**Evidence** [opportunity.py L745–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L745-L759) `auto_close_opportunity`; [hooks.py L569–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L571) `<module>`; [crm_settings.json L70–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/crm_settings/crm_settings.json#L70-L74) `<module>`

---

<a id="e-crm-321"></a>

### E-CRM-321 · Opportunity from an e-mail

`integration` · trigger `api: erpnext.crm.doctype.opportunity.opportunity.make_opportunity_from_communication (POST)` · applies to Opportunity, Lead, Communication · confidence high

The caller needs permission on the communication. When it already references an Opportunity, that name is returned and nothing else happens. Otherwise the referenced Lead is used, or a lead is found or created from the communication ([E-CRM-261](/kb/rules/e-crm-3/#e-crm-261), which then needs `create` permission on Lead) without touching the communication. An Opportunity from that Lead for the chosen company is inserted with normal permissions and validations. Unless `ignore_communication_links` is set, the communication is then re-referenced to the opportunity, marked Linked and saved ignoring permissions.

**Refused when**

- No permission on the communication: refused.

**Edge cases**

- A lead that is disabled is refused at insert, because the party of a new opportunity counts as changed ([E-CRM-301](/kb/rules/e-crm-3/#e-crm-301)).

**Evidence** [opportunity.py L763–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L763-L794) `make_opportunity_from_communication`; [inbox.py L129–134](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/email/inbox.py#L129-L134) `link_communication_to_document`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-322"></a>

### E-CRM-322 · Prospect form data on load

`integration` · trigger `onload` · applies to Prospect · confidence high

When a prospect form is opened, the addresses and contacts linked to the prospect are loaded and sent to the client.

**Evidence** [prospect.py L44–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L44-L45) `Prospect.onload`

**Audit** round 3 (after the re-read): faithful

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

After every save of a prospect, for each lead row, every document that holds a dynamic link to that lead (normally contacts and addresses) gets an added link to the prospect if it has none, and is saved ignoring permissions. Links are not removed when a lead row is removed.

**Evidence** [prospect.py L71–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L71-L72) `Prospect.on_update`; [prospect.py L96–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L96-L113) `Prospect.link_with_lead_contact_and_address`

---

<a id="e-crm-328"></a>

### E-CRM-328 · Deleting a prospect

`state` · trigger `on_trash` · applies to Prospect, Contact, Address · confidence high

Each contact and address linked to the prospect is deleted when the prospect is its only link; otherwise only the first link to the prospect is removed and the record is saved. No permission bypass is used.

**Evidence** [prospect.py L74–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L74-L75) `Prospect.on_trash`; [address_and_contact.py L142–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L142-L161) `delete_contact_and_address`

---

<a id="e-crm-329"></a>

### E-CRM-329 · History carried to a new prospect

`automation` · trigger `after_insert` · applies to Prospect, Lead, Opportunity · confidence high

For each lead row and each opportunity row, open events are linked to the prospect; comments and communications are also carried forward only when CRM Settings `carry_forward_communication_and_comments` is on. The ignore-permissions flag of the insert is honoured. Events, and with the setting on comments and communications, are handled only when the ignore-permissions flag is set or the user may read the source lead or opportunity ([E-CRM-417](/kb/rules/e-crm-4/#e-crm-417), [E-CRM-418](/kb/rules/e-crm-4/#e-crm-418), [E-CRM-425](/kb/rules/e-crm-4/#e-crm-425), [E-CRM-431](/kb/rules/e-crm-4/#e-crm-431)).

**Settings**

- CRM Settings `carry_forward_communication_and_comments`.

**Evidence** [prospect.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L77-L94) `Prospect.after_insert`; [utils.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L211-L213) `can_read_source`

---

<a id="e-crm-330"></a>

### E-CRM-330 · Making a customer from a prospect

`integration` · trigger `api: erpnext.crm.doctype.prospect.prospect.make_customer; Prospect form; Quotation conversion for a Prospect party (which inserts the result)` · applies to Prospect, Customer · confidence high

After the conversion checks ([E-CRM-332](/kb/rules/e-crm-3/#e-crm-332)), an unsaved Customer is mapped with same-named fields copied, `company_name` to `customer_name`, `currency` to `default_currency` and `fax`, without ignoring permissions. The values of [E-CRM-331](/kb/rules/e-crm-3/#e-crm-331) are then set.

**Edge cases**

- The conversion checks also apply when a quotation conversion calls this, even if that caller ignores permissions for the insert.

**Evidence** [prospect.py L117–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L117-L142) `make_customer`; [quotation.py L711–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L711-L718) `create_customer_from_prospect`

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

`integration` · trigger `api: erpnext.crm.doctype.prospect.prospect.make_opportunity; Prospect form` · applies to Prospect, Opportunity · confidence high

An unsaved Opportunity is mapped from the prospect with same-named fields copied, the prospect name as `party_name` and `prospect_owner` as `opportunity_owner`, using normal permissions. No check is made for an earlier opportunity or for conversion to a customer. The mapping also sets the source type, the customer name and the customer group as described in [E-CRM-334](/kb/rules/e-crm-3/#e-crm-334).

**Evidence** [prospect.py L162–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L162-L182) `make_opportunity`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-crm-334"></a>

### E-CRM-334 · Defaults of the opportunity from a prospect

`defaulting` · trigger `called-by: prospect make_opportunity` · applies to Opportunity · confidence high

The source type is Prospect, the customer name is the company name and the customer group is the prospect group or the default.

**Evidence** [prospect.py L163–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L163-L166) `make_opportunity.set_missing_values`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-crm-335"></a>

### E-CRM-335 · Opportunities of a prospect

`report` · trigger `api: erpnext.crm.doctype.prospect.prospect.get_opportunities` · applies to Prospect, Opportunity · confidence high

Returns the permission-filtered opportunities whose source is this prospect, with owner, stage, status, expected closing, probability, amount, currency, contact details, creation and name.

**Edge cases**

- No ordering is specified. No caller was found in the application code.

**Evidence** [prospect.py L186–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/prospect/prospect.py#L186-L204) `get_opportunities`

---

<a id="e-crm-336"></a>

### E-CRM-336 · Report date range check

`validation` · trigger `report execution` · applies to Campaign Efficiency, First Response Time for Opportunity, Lead Conversion Time, Lead Details, Lead Owner Efficiency, Lost Opportunity, Opportunity Summary by Sales Stage, Sales Pipeline Analytics · confidence high

When filters are given and carry both `from_date` and `to_date`, and the from date is later than the to date, the report is refused. With no filters or either date missing the check is skipped; equal dates are accepted. The Prospects Engaged But Not Converted report does not use this check.

**Refused when**

- From Date is after To Date: refused.

**Evidence** [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [campaign_efficiency.py L13–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L13-L19) `execute`; [sales_pipeline_analytics.py L19–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/sales_pipeline_analytics/sales_pipeline_analytics.py#L19-L22) `execute`

---

<a id="e-crm-337"></a>

### E-CRM-337 · Campaign efficiency report

`report` · trigger `report:Campaign Efficiency` · applies to Campaign Efficiency · confidence high

After the date range check the report lists one row per UTM campaign value with its columns of counts, order value and ratios. The date range check is the conditional one of [E-CRM-336](/kb/rules/e-crm-3/#e-crm-336).

**Evidence** [campaign_efficiency.py L13–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L13-L19) `execute`; [campaign_efficiency.py L22–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L22-L33) `get_columns`

---

<a id="e-crm-338"></a>

### E-CRM-338 · Campaign efficiency figures

`calculation` · trigger `report:Campaign Efficiency` · applies to Campaign Efficiency · confidence high

Permission-filtered leads with `utm_campaign` set, created from `from_date` and before the day after `to_date`, are grouped by campaign. Per group: lead count; quotations, opportunities and ordered quotations of the leads and of customers made from them; order value (0 if none). Ratios are opportunities/leads, quotations/leads and ordered/quotations times 100, using 1 for a zero denominator.

**Edge cases**

- The ratios can exceed 100 because one lead can have several documents, and `order_count` and `quot_count` are filtered differently ([E-CRM-340](/kb/rules/e-crm-3/#e-crm-340), [E-CRM-342](/kb/rules/e-crm-3/#e-crm-342)).
- The lead query sets no ordering of its own, so the row order is not defined by the report.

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

Counts submitted quotations made to the leads or their customers. The counting, which applies no user permission filter, is described in [E-CRM-343](/kb/rules/e-crm-3/#e-crm-343).

**Evidence** [campaign_efficiency.py L76–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L76-L77) `get_lead_quotation_count`; [campaign_efficiency.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L94-L101) `count_by_party`

---

<a id="e-crm-341"></a>

### E-CRM-341 · Opportunity count of a campaign

`calculation` · trigger `called-by: get_lead_data` · applies to Campaign Efficiency · confidence high

Counts opportunities from the leads or their customers, in any state. The counting, which applies no user permission filter, is described in [E-CRM-343](/kb/rules/e-crm-3/#e-crm-343).

**Evidence** [campaign_efficiency.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L80-L81) `get_lead_opp_count`; [campaign_efficiency.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L94-L101) `count_by_party`

---

<a id="e-crm-342"></a>

### E-CRM-342 · Ordered quotation count of a campaign

`calculation` · trigger `called-by: get_lead_data` · applies to Campaign Efficiency · confidence high

Counts quotations of the leads or their customers with status Ordered or Partially Ordered; no document status filter is added. The counting, which applies no user permission filter, is described in [E-CRM-343](/kb/rules/e-crm-3/#e-crm-343).

**Evidence** [campaign_efficiency.py L84–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L84-L91) `get_quotation_ordered_count`; [campaign_efficiency.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L94-L101) `count_by_party`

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

**Edge cases**

- The quotations are not filtered by their own status or document status; only the Sales Order Item rows must be submitted.
- When no rows match the sum is empty and the caller shows 0.

**Evidence** [campaign_efficiency.py L104–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L104-L121) `get_order_amount`; [campaign_efficiency.py L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L60-L60) `get_lead_data`

---

<a id="e-crm-345"></a>

### E-CRM-345 · First response time report

`report` · trigger `report:First Response Time for Opportunity` · applies to First Response Time for Opportunity · confidence high

For opportunities created between `from_date` and `to_date` with `first_response_time` above 0 and that the user may see, the report shows per creation date the average first response time (a duration), newest date first. The date range check is the conditional one of [E-CRM-336](/kb/rules/e-crm-3/#e-crm-336).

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

One row per converted lead gives customer, number of interactions, days of conversion and support tickets, followed by an Average row with the arithmetic mean of each figure. With no rows a message says nothing was found. The date range check is the conditional one of [E-CRM-336](/kb/rules/e-crm-3/#e-crm-336).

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

The earliest submitted Sales Invoice (`docstatus` 1) whose `contact_email` equals the opportunity's contact e-mail and whose `posting_date` lies between the filter dates is required. Interactions is the number of all communications whose `sender` is that address and whose communication date is on or before that posting date, with no lower date limit; it must not be 0. A first contact date is also required ([E-CRM-352](/kb/rules/e-crm-3/#e-crm-352)). The row then gives the opportunity's `customer_name`, the interaction count, the days from first contact to invoice date, and the number of all Issues whose `raised_by` is the address. A missing requirement drops the opportunity.

**Edge cases**

- A negative duration is possible if the first mail to the address is dated after the invoice.
- The invoice is not filtered by company, and returns are not excluded.
- None of these lookups applies the user's permissions.

**Open questions**

- An opportunity without a contact e-mail is not skipped explicitly; what the lookups then match depends on the database layer.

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

After the date range check the report returns its columns and the lead rows built by the report query. The date range check is the conditional one of [E-CRM-336](/kb/rules/e-crm-3/#e-crm-336).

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

After the date range check the same lead statistics as the campaign efficiency report are computed, grouped by `lead_owner` (the group label Lead Owner is converted to that field). Leads without an owner are excluded. The date range check is the conditional one of [E-CRM-336](/kb/rules/e-crm-3/#e-crm-336).

**Evidence** [lead_owner_efficiency.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_owner_efficiency/lead_owner_efficiency.py#L11-L17) `execute`; [campaign_efficiency.py L36–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L36-L52) `get_lead_data`; [campaign_efficiency.py L53–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/campaign_efficiency/campaign_efficiency.py#L53-L69) `get_lead_data`; [lead_owner_efficiency.py L20–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_owner_efficiency/lead_owner_efficiency.py#L20-L28) `get_columns`

---

<a id="e-crm-360"></a>

### E-CRM-360 · Lead owner efficiency columns

`report` · trigger `report:Lead Owner Efficiency` · applies to Lead Owner Efficiency · confidence high

Columns are lead owner, lead count, opportunity count, quotation count, order count, order value and the three percentages opportunities per lead, quotations per lead and orders per quotation.

**Evidence** [lead_owner_efficiency.py L20–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/report/lead_owner_efficiency/lead_owner_efficiency.py#L20-L37) `get_columns`

---
