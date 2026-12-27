---
title: "CRM"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 2
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (5,744 lines of logic in 82 files). **450 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **25 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Source: ERPNext, `erpnext/crm` and the files that feed it. Rules: `research/kb/rules/E-CRM.jsonl`. Numbers such as [E-CRM-101](/kb/rules/e-crm-1/#e-crm-101) refer to those rules.

## Purpose and scope

This area covers the work done before a sale: capturing leads, grouping them into prospects, tracking opportunities until they are won or lost, running e-mail campaigns, booking appointments (including a public booking page), keeping contracts, and reporting on the pipeline. It also covers the link with a separate Frappe CRM product, which creates prospects and customers here.

None of these documents posts to the general, stock or any other ledger. Only Contract and Contract Fulfilment Checklist are marked submittable ([E-CRM-100](/kb/rules/e-crm-1/#e-crm-100)), although Opportunity also defines an `amended_from` field ([E-CRM-040](/kb/rules/e-crm-1/#e-crm-040)).

Quotation, Sales Order, Sales Invoice, Customer, Contact, Address, Communication, Event, ToDo and Issue belong to other areas or to the framework. They appear here only where CRM reads or changes them.

## Entities

Change tracking per document type is listed in [E-CRM-100](/kb/rules/e-crm-1/#e-crm-100).

| Entity | What it represents | Key data | Relations | Lifecycle and rules |
|---|---|---|---|---|
| Lead | A person or organisation that may become a customer | name parts, company, `email_id`, phones, `status`, `lead_owner`, qualification, `utm_*` marketing fields, notes | source of Customer, Opportunity, Quotation; listed in a Prospect | status, not submittable ([E-CRM-033](/kb/rules/e-crm-1/#e-crm-033) to 037, 062) |
| Prospect | An organisation grouping leads and opportunities | unique `company_name`, company, industry, territory, customer group, owner | Prospect Lead and Prospect Opportunity rows | no status ([E-CRM-049](/kb/rules/e-crm-1/#e-crm-049), 050, 067) |
| Prospect Lead | Child row of a Prospect naming a lead | lead, name, status, e-mail, mobile, owner | copy of lead data | [E-CRM-051](/kb/rules/e-crm-1/#e-crm-051) |
| Prospect Opportunity | Child row of a Prospect naming an opportunity | amount, stage, probability, closing date, currency, owner, contact | copy of opportunity data | [E-CRM-052](/kb/rules/e-crm-1/#e-crm-052) |
| Opportunity | A possible sale | `opportunity_from`, `party_name`, company, date, `status`, `sales_stage`, `probability`, amounts, currency, lost reasons, competitors | Opportunity Item rows; linked quotations | status ([E-CRM-040](/kb/rules/e-crm-1/#e-crm-040) to 044, 064) |
| Opportunity Item | Item line of an opportunity | item, quantity, unit, rate, amount, company-currency rate and amount | child of Opportunity | [E-CRM-045](/kb/rules/e-crm-1/#e-crm-045) |
| Opportunity Type | Classification of opportunities | name, description | linked from Opportunity | [E-CRM-048](/kb/rules/e-crm-1/#e-crm-048), 066 |
| Sales Stage | Pipeline step | unique `stage_name` | linked from Opportunity | [E-CRM-053](/kb/rules/e-crm-1/#e-crm-053), 068 |
| Opportunity Lost Reason | Master list of loss reasons | unique `lost_reason` | used by lost rows | [E-CRM-046](/kb/rules/e-crm-1/#e-crm-046), 065 |
| Opportunity Lost Reason Detail | Child row naming a loss reason on an opportunity | lost reason | child of Opportunity | [E-CRM-047](/kb/rules/e-crm-1/#e-crm-047) |
| Lost Reason Detail | Another child row linking an Opportunity Lost Reason (link not mandatory) | `lost_reason` | child table | [E-CRM-038](/kb/rules/e-crm-1/#e-crm-038) |
| Competitor | A competing company | unique name, website | listed on opportunities | [E-CRM-017](/kb/rules/e-crm-1/#e-crm-017), 058 |
| Competitor Detail | Child row naming a competitor | `competitor` | child table | [E-CRM-018](/kb/rules/e-crm-1/#e-crm-018) |
| Market Segment | Classification master | unique `market_segment` | Lead, Prospect, Opportunity | [E-CRM-039](/kb/rules/e-crm-1/#e-crm-039), 063 |
| CRM Note | Note row on a lead, opportunity or prospect | text, `added_by`, `added_on` | child table | [E-CRM-009](/kb/rules/e-crm-1/#e-crm-009) |
| CRM Settings | Single settings record for CRM | naming, lead duplication, auto contact, auto close days, carry forward, Frappe CRM sync | read across the area | [E-CRM-010](/kb/rules/e-crm-1/#e-crm-010) to 012, 056 |
| Frappe CRM Allowed User | Child row naming a user allowed to synchronise | user | child of CRM Settings | [E-CRM-032](/kb/rules/e-crm-1/#e-crm-032) |
| Campaign | A marketing campaign with a mail schedule | name, series, schedule rows, description | mirrored to UTM Campaign | [E-CRM-014](/kb/rules/e-crm-1/#e-crm-014), 057 |
| Campaign Email Schedule | One step of a campaign | `send_after_days`, Email Template | child of Campaign | [E-CRM-016](/kb/rules/e-crm-1/#e-crm-016) |
| Email Campaign | One campaign run for one recipient or group | campaign, `start_date`, `end_date`, recipient type and recipient, sender, `status` | Campaign, Lead, Contact or Email Group | status ([E-CRM-029](/kb/rules/e-crm-1/#e-crm-029), 030, 061) |
| Appointment | A booked meeting | customer name and e-mail, `scheduled_time`, `status`, party, calendar event, portal and verification fields | Customer or Lead, Event, ToDo | status ([E-CRM-001](/kb/rules/e-crm-1/#e-crm-001) to 003, 054) |
| Appointment Booking Settings | Single settings record for booking | duration, agents, slots, holiday list, advance days, portal options | read by Appointment and the booking page | [E-CRM-004](/kb/rules/e-crm-1/#e-crm-004), 005, 055 |
| Appointment Booking Slots | Weekly time window row | weekday, from, to | child table | [E-CRM-007](/kb/rules/e-crm-1/#e-crm-007) |
| Availability Of Slots | Weekly availability window row | weekday, from, to | child of the booking settings | [E-CRM-008](/kb/rules/e-crm-1/#e-crm-008) |
| Contract | Agreement with a customer, supplier or employee | party, dates, terms, signature, fulfilment, linked document | optional template and linked document | submittable ([E-CRM-019](/kb/rules/e-crm-1/#e-crm-019) to 022, 059) |
| Contract Fulfilment Checklist | Obligation row of a contract | requirement, notes, `fulfilled` | child of Contract | [E-CRM-026](/kb/rules/e-crm-1/#e-crm-026) |
| Contract Template | Reusable contract text | title, terms, fulfilment flag and terms | used by Contract | [E-CRM-027](/kb/rules/e-crm-1/#e-crm-027), 060 |
| Contract Template Fulfilment Terms | Obligation row of a template | `requirement` | child of Contract Template | [E-CRM-028](/kb/rules/e-crm-1/#e-crm-028) |

## Lifecycle and states

### Lead status

Values: Lead, Open, Replied, Opportunity, Quotation, Lost Quotation, Interested, Converted, Do Not Contact ([E-CRM-035](/kb/rules/e-crm-1/#e-crm-035)).

- Do Not Contact is never recalculated ([E-CRM-233](/kb/rules/e-crm-2/#e-crm-233)). Direct writes are not protected: creating a Customer from the lead stores Converted even on a Do Not Contact lead.
- Otherwise, for an existing (or amended) lead the first true condition wins ([E-CRM-234](/kb/rules/e-crm-2/#e-crm-234)): a customer made from the lead gives Converted ([E-CRM-235](/kb/rules/e-crm-2/#e-crm-235)); a submitted quotation that is not Lost gives Quotation ([E-CRM-237](/kb/rules/e-crm-2/#e-crm-237)); an opportunity that is not Lost gives Opportunity ([E-CRM-236](/kb/rules/e-crm-2/#e-crm-236)); a submitted Lost quotation gives Lost Quotation ([E-CRM-238](/kb/rules/e-crm-2/#e-crm-238)); a status of Opportunity, Quotation or Lost Quotation with none of these returns to Open. Other statuses stay.
- An Open event starting today sets Open, only from Lead, Replied or Interested ([E-CRM-434](/kb/rules/e-crm-4/#e-crm-434)).
- On the board, cards cannot be dragged into or out of the document-driven statuses ([E-CRM-076](/kb/rules/e-crm-1/#e-crm-076)).

### Opportunity status

Values: Open, Quotation, Converted, Lost, Replied, Closed ([E-CRM-040](/kb/rules/e-crm-1/#e-crm-040)).

| Cause | Result | Rules |
|---|---|---|
| Recalculation from linked documents, first match wins | stays Closed; ordered quotation gives Converted; active quotation gives Quotation; lost quotation and no active one gives Lost; stays Lost; Quotation with no support returns to Open | [E-CRM-285](/kb/rules/e-crm-3/#e-crm-285), 296 to 299 |
| Status changed by hand on an existing record | must agree with the quotations; leaving Lost clears the lost reasons | [E-CRM-280](/kb/rules/e-crm-3/#e-crm-280) to 282 |
| Declaring it lost | needs a reason and no active quotation | [E-CRM-295](/kb/rules/e-crm-3/#e-crm-295), 077, 087 |
| Close and Reopen buttons, list actions | Closed or Open | [E-CRM-080](/kb/rules/e-crm-1/#e-crm-080), 088, 319 |
| Daily job | Replied and untouched for too long becomes Closed | [E-CRM-320](/kb/rules/e-crm-3/#e-crm-320) |
| Event starting today | Replied becomes Open | [E-CRM-434](/kb/rules/e-crm-4/#e-crm-434) |

The lost date (`lost_on`) is today when the status becomes Lost and empty when it changes to anything else ([E-CRM-283](/kb/rules/e-crm-3/#e-crm-283), 284). An unchanged status leaves the date alone. A new opportunity may be inserted with any status, competitor rows stay when an opportunity leaves Lost, and while an active (not yet ordered) quotation exists the statuses Open, Replied and Closed are still accepted by hand ([E-CRM-280](/kb/rules/e-crm-3/#e-crm-280), 281).

### Email Campaign status

Unsubscribed is final. Otherwise: Scheduled if the start date is in the future, In Progress while the end date is today or later, Completed after that ([E-CRM-208](/kb/rules/e-crm-2/#e-crm-208), 213).

### Appointment status

Values: Open, Unverified, Closed ([E-CRM-001](/kb/rules/e-crm-1/#e-crm-001)).

- Staff-created appointments can never be Unverified ([E-CRM-107](/kb/rules/e-crm-1/#e-crm-107)).
- Portal appointments start as Unverified ([E-CRM-116](/kb/rules/e-crm-1/#e-crm-116)). Only e-mail verification can open them, and once verified they cannot go back to Unverified ([E-CRM-108](/kb/rules/e-crm-1/#e-crm-108), 124).
- Expired unverified bookings are closed or deleted by an hourly job ([E-CRM-140](/kb/rules/e-crm-2/#e-crm-140)).
- Unverified and Closed appointments do not count against capacity ([E-CRM-103](/kb/rules/e-crm-1/#e-crm-103), 115). An Unverified one still makes its assignees busy ([E-CRM-142](/kb/rules/e-crm-2/#e-crm-142)).

### Contract

Draft, then submitted, then possibly cancelled. Two hidden fields are derived:

- `status`: Unsigned until signed, then Active or Inactive from the dates; both boundary days count as Active ([E-CRM-177](/kb/rules/e-crm-2/#e-crm-177), 178). Discard or cancel writes Cancelled ([E-CRM-169](/kb/rules/e-crm-2/#e-crm-169)).
- `fulfilment_status`: N/A, Unfulfilled, Partially Fulfilled, Fulfilled or Lapsed ([E-CRM-179](/kb/rules/e-crm-2/#e-crm-179), 180).

## Main flows

### Lead capture

1. A lead is entered by hand, created from an e-mail or call ([E-CRM-261](/kb/rules/e-crm-3/#e-crm-261)), from an appointment ([E-CRM-131](/kb/rules/e-crm-2/#e-crm-131)), or from a contact e-mail on an opportunity ([E-CRM-293](/kb/rules/e-crm-3/#e-crm-293), 294).
2. Before insert, if auto creation is on, a contact is reused or created ([E-CRM-239](/kb/rules/e-crm-2/#e-crm-239), 252) and linked after insert ([E-CRM-241](/kb/rules/e-crm-3/#e-crm-241)). Name parts are then derived from a full name when needed; this is skipped when an existing customer contact was reused ([E-CRM-240](/kb/rules/e-crm-2/#e-crm-240)).
3. On validation a Guest owner is cleared, names and title are built, status is set, e-mail is checked and notes are stamped ([E-CRM-232](/kb/rules/e-crm-2/#e-crm-232), 246 to 250, 438).
4. Later changes are copied to the lead's Prospect Lead row ([E-CRM-242](/kb/rules/e-crm-3/#e-crm-242)). Contact phone numbers flow back to the lead and past calls are linked ([E-CRM-413](/kb/rules/e-crm-4/#e-crm-413) to 416).

### Lead to prospect, opportunity, quotation and customer

1. The lead form offers these actions for a saved lead ([E-CRM-070](/kb/rules/e-crm-1/#e-crm-070) to 075).
2. A contact and prospect can be created from the lead ([E-CRM-251](/kb/rules/e-crm-3/#e-crm-251), 253), or the lead added to an existing prospect ([E-CRM-263](/kb/rules/e-crm-3/#e-crm-263)).
3. Opportunity, Quotation and Customer are produced as unsaved mapped documents ([E-CRM-254](/kb/rules/e-crm-3/#e-crm-254) to 258). A disabled lead is refused ([E-CRM-259](/kb/rules/e-crm-3/#e-crm-259)). Making the Customer stores status Converted on the lead ([E-CRM-233](/kb/rules/e-crm-2/#e-crm-233), 242).
4. Selling documents can fetch lead details ([E-CRM-260](/kb/rules/e-crm-3/#e-crm-260)), including a sales tax template chosen by the tax rules from the lead's addresses ([E-CRM-449](/kb/rules/e-crm-4/#e-crm-449)).

### Opportunity

1. Created from a lead, prospect ([E-CRM-333](/kb/rules/e-crm-3/#e-crm-333), 334), e-mail ([E-CRM-321](/kb/rules/e-crm-3/#e-crm-321)) or typed in. The form loads party data and applies defaults and filters ([E-CRM-078](/kb/rules/e-crm-1/#e-crm-078), 084 to 086, 266, 267, 445). A new record without a type gets Sales ([E-CRM-287](/kb/rules/e-crm-3/#e-crm-287)). On a party change the server sets the party's default address and contact and rebuilds the address text and contact details, keeping values the caller supplied ([E-CRM-447](/kb/rules/e-crm-4/#e-crm-447), 448).
2. Validation runs in a fixed order ([E-CRM-270](/kb/rules/e-crm-3/#e-crm-270)): type, lead check, party creation, party type, item details, whole-number units, customer name, frozen or disabled party, contact and address, party field refresh, restricted items, party field copy, quantities, status, lost date, exchange rate, notes, title and totals.
3. After insert of a Lead opportunity, the lead status is recalculated (refreshing its prospect row, [E-CRM-242](/kb/rules/e-crm-3/#e-crm-242)), its open tasks move to the opportunity and its open events gain it as a participant. For Lead and Prospect opportunities, comments and communications are carried forward if enabled. A Customer opportunity does none of this ([E-CRM-268](/kb/rules/e-crm-3/#e-crm-268), 269, 424, 425).
4. On every update the Prospect Opportunity row is kept in step and removed from a previous prospect ([E-CRM-272](/kb/rules/e-crm-3/#e-crm-272), 291, 292, 309). Deleting removes the rows and recalculates the lead ([E-CRM-273](/kb/rules/e-crm-3/#e-crm-273), 275, 277).
5. From it users create a Quotation ([E-CRM-312](/kb/rules/e-crm-3/#e-crm-312), 313), Request for Quotation ([E-CRM-314](/kb/rules/e-crm-3/#e-crm-314)), Supplier Quotation ([E-CRM-318](/kb/rules/e-crm-3/#e-crm-318)) or Customer ([E-CRM-315](/kb/rules/e-crm-3/#e-crm-315) to 317). The mapped quotation gets its header link to the opportunity even when it has items ([E-CRM-312](/kb/rules/e-crm-3/#e-crm-312), 313). Declaring it lost goes through a dialog ([E-CRM-442](/kb/rules/e-crm-4/#e-crm-442)).

### Prospect

1. Validation allows a lead in only one prospect, once ([E-CRM-323](/kb/rules/e-crm-3/#e-crm-323) to 325).
2. After insert, events of its leads and opportunities are linked and history is carried if enabled ([E-CRM-329](/kb/rules/e-crm-3/#e-crm-329)).
3. On update, contacts and addresses of its leads are also linked to the prospect ([E-CRM-327](/kb/rules/e-crm-3/#e-crm-327)).
4. Conversion to customer is allowed once ([E-CRM-330](/kb/rules/e-crm-3/#e-crm-330) to 332). The form offers the actions ([E-CRM-089](/kb/rules/e-crm-1/#e-crm-089)).

### History and activities

- Comments are copied, communications gain an extra link, open events gain a participant and open tasks are moved, only when the source may be read ([E-CRM-417](/kb/rules/e-crm-4/#e-crm-417) to 419, 424, 425, 431). Opening tasks and events for a record uses [E-CRM-426](/kb/rules/e-crm-4/#e-crm-426) to 430, 432, 433.
- New communications are also linked to the prospect, and received mail can refresh the lead or opportunity timestamp ([E-CRM-420](/kb/rules/e-crm-4/#e-crm-420) to 422). New events include the prospect ([E-CRM-423](/kb/rules/e-crm-4/#e-crm-423)).
- Notes are added, edited and deleted through the document ([E-CRM-435](/kb/rules/e-crm-4/#e-crm-435) to 437). Adding a note notifies mentioned users; editing one does not ([E-CRM-435](/kb/rules/e-crm-4/#e-crm-435), 436). Author and time are set by the server, except for rows copied from source leads ([E-CRM-438](/kb/rules/e-crm-4/#e-crm-438) to 441, 274, 326, 428).

### Campaigns

1. A campaign is named ([E-CRM-158](/kb/rules/e-crm-2/#e-crm-158)) and mirrored to a UTM Campaign used by leads and transactions ([E-CRM-159](/kb/rules/e-crm-2/#e-crm-159) to 163, 015).
2. An Email Campaign is saved: dates, recipient, duplicate check, status ([E-CRM-199](/kb/rules/e-crm-2/#e-crm-199) to 208).
3. The daily job refreshes dates and statuses, then sends the steps due today ([E-CRM-209](/kb/rules/e-crm-2/#e-crm-209) to 212, 214).
4. An unsubscribe marks the group member or the campaign ([E-CRM-213](/kb/rules/e-crm-2/#e-crm-213)).

### Appointment booking

1. The public page lists slots ([E-CRM-145](/kb/rules/e-crm-2/#e-crm-145), 144) and creates an Unverified appointment ([E-CRM-146](/kb/rules/e-crm-2/#e-crm-146), 116).
2. A verification link is mailed; only a hash of its key is stored ([E-CRM-117](/kb/rules/e-crm-1/#e-crm-117), 120, 122).
3. Opening the link verifies and opens the appointment ([E-CRM-123](/kb/rules/e-crm-2/#e-crm-123), 124), which re-checks capacity.
4. On materialisation the party is found or created ([E-CRM-129](/kb/rules/e-crm-2/#e-crm-129) to 131), an agent is assigned ([E-CRM-133](/kb/rules/e-crm-2/#e-crm-133) to 136, 141, 142) and a calendar event is created ([E-CRM-137](/kb/rules/e-crm-2/#e-crm-137), 138). A confirmation mail follows ([E-CRM-121](/kb/rules/e-crm-2/#e-crm-121)).
5. Rescheduling moves the event and may reassign the agent ([E-CRM-118](/kb/rules/e-crm-1/#e-crm-118), 125 to 127). Status changes close or reopen the event and tasks ([E-CRM-128](/kb/rules/e-crm-2/#e-crm-128)). Deleting removes the event ([E-CRM-119](/kb/rules/e-crm-1/#e-crm-119)).

Staff-created appointments find the party before insert and are assigned right after it ([E-CRM-116](/kb/rules/e-crm-1/#e-crm-116), 117).

### Contract

1. Choose a party and optionally a template ([E-CRM-023](/kb/rules/e-crm-1/#e-crm-023), 024, 165 to 167, 189 to 191).
2. Save: fill values, check dates, signature and linked party, derive statuses ([E-CRM-164](/kb/rules/e-crm-2/#e-crm-164)).
3. Submit records the company signatory ([E-CRM-168](/kb/rules/e-crm-2/#e-crm-168)). Afterwards the contract may be signed and checklist rows ticked, within limits ([E-CRM-170](/kb/rules/e-crm-2/#e-crm-170)).
4. A daily job refreshes statuses ([E-CRM-186](/kb/rules/e-crm-2/#e-crm-186), 187).

### Frappe CRM synchronisation

1. Enabling it creates `crm_deal` fields on Quotation and Customer ([E-CRM-197](/kb/rules/e-crm-2/#e-crm-197), 198).
2. The remote product creates a prospect or customer with contacts and address ([E-CRM-220](/kb/rules/e-crm-2/#e-crm-220) to 227).
3. Installing or removing the crm application adjusts the settings ([E-CRM-228](/kb/rules/e-crm-2/#e-crm-228) to 230).

### Deletion

| Deleted | Effect | Rules |
|---|---|---|
| Lead | issues cleared, contacts and addresses unlinked or deleted, prospect rows removed | [E-CRM-243](/kb/rules/e-crm-3/#e-crm-243) to 245 |
| Prospect | contacts and addresses unlinked or deleted | [E-CRM-328](/kb/rules/e-crm-3/#e-crm-328) |
| Opportunity | prospect rows removed, lead status recalculated | [E-CRM-277](/kb/rules/e-crm-3/#e-crm-277), 273 |
| Campaign | UTM Campaign kept, link cleared | [E-CRM-160](/kb/rules/e-crm-2/#e-crm-160) |
| Appointment | calendar event deleted | [E-CRM-119](/kb/rules/e-crm-1/#e-crm-119) |

## Calculations

### Opportunity amounts

- Per row: amount = rate x quantity; company-currency rate = conversion rate x rate; company-currency amount = conversion rate x amount ([E-CRM-290](/kb/rules/e-crm-3/#e-crm-290)). `total` and `base_total` are sums. `base_opportunity_amount` = `opportunity_amount` x conversion rate. The server applies no explicit rounding.
- Exchange rate: 1 for the company currency; otherwise the selling rate on the transaction date is fetched when the rate is empty or zero, equals 1, or the currency of an existing record changed without a new rate. Any other typed rate is kept ([E-CRM-288](/kb/rules/e-crm-3/#e-crm-288), 289). The fetch can return zero, which zeroes the company-currency amounts.
- The form recalculates rows and totals only when quantity or rate changes, not on a currency or rate change ([E-CRM-083](/kb/rules/e-crm-1/#e-crm-083)). It separately recomputes the base opportunity amount when the currency or opportunity amount changes; on a currency change this happens before the fetched rate arrives, so the previous rate is used until the next recomputation or save ([E-CRM-081](/kb/rules/e-crm-1/#e-crm-081), 082, 290).

### Party values on an opportunity

Empty fields are filled from the party ([E-CRM-286](/kb/rules/e-crm-3/#e-crm-286)). After a party change, values that were inherited from the old party and not edited are replaced ([E-CRM-304](/kb/rules/e-crm-3/#e-crm-304) to 306, 310). Customer name depends on party type ([E-CRM-307](/kb/rules/e-crm-3/#e-crm-307)); item fields come from the item ([E-CRM-308](/kb/rules/e-crm-3/#e-crm-308), 311); title defaults to customer name ([E-CRM-271](/kb/rules/e-crm-3/#e-crm-271)).

### Campaign end date

End date = start date + the largest `send_after_days` in the schedule ([E-CRM-200](/kb/rules/e-crm-2/#e-crm-200) to 202).

### Appointment capacity and agents

With D = duration in minutes and T = requested time:

- Capacity: count other appointments that are neither Closed nor Unverified with T - D &lt; scheduled time &lt; T + D. Refuse when the count is at least the number of agents. Zero agents means unlimited ([E-CRM-114](/kb/rules/e-crm-1/#e-crm-114), 115).
- Busy agents: assignees of non-Closed appointments (Unverified included) in the same open interval ([E-CRM-142](/kb/rules/e-crm-2/#e-crm-142), 143).
- Agent choice: the assignee of the party's latest opportunity if free (only for a lead party, subject to the user's permission), else the least loaded free agent that day ([E-CRM-134](/kb/rules/e-crm-2/#e-crm-134), 135, 141). Equal loads come out in reverse of the configured order.
- Assignees are read from the stored assignment list ([E-CRM-132](/kb/rules/e-crm-2/#e-crm-132)).
- Portal slots are built every D minutes inside each availability row, converted between the visitor's time zone and system time ([E-CRM-145](/kb/rules/e-crm-2/#e-crm-145)). Duration and link lifetime are read as integers ([E-CRM-139](/kb/rules/e-crm-2/#e-crm-139)).

### Contract

Status from dates ([E-CRM-178](/kb/rules/e-crm-2/#e-crm-178)); fulfilment from the number of ticked rows, then Lapsed if past the deadline ([E-CRM-179](/kb/rules/e-crm-2/#e-crm-179), 180); linked party from the linked document ([E-CRM-172](/kb/rules/e-crm-2/#e-crm-172)).

### Phone matching

Keep digits only and drop leading zeros; compare the last 10 digits; numbers with fewer than 7 digits never match; a wildcard pattern on the last 7 digits pre-filters ([E-CRM-217](/kb/rules/e-crm-2/#e-crm-217) to 219, 262). Which contact numbers reach the lead: [E-CRM-414](/kb/rules/e-crm-4/#e-crm-414), 415.

### Incoming call routing

The employee groups of today's current timeslot of the communication medium, else its catch-all group, give the active employees' users to notify ([E-CRM-216](/kb/rules/e-crm-2/#e-crm-216)).

## Ledger postings

| Document | Ledger | Posting |
|---|---|---|
| All CRM documents | none | No debit, credit or stock movement is created by this package. |

## Validations by document

### Appointment

| Check | Rules |
|---|---|
| Lock taken first, then fixed order of checks | [E-CRM-101](/kb/rules/e-crm-1/#e-crm-101) to 103 |
| Past time refused; other schedule checks only when scheduling is on | [E-CRM-104](/kb/rules/e-crm-1/#e-crm-104), 109 |
| Party type Customer or Lead | [E-CRM-105](/kb/rules/e-crm-1/#e-crm-105) |
| Calendar event not settable by hand | [E-CRM-106](/kb/rules/e-crm-1/#e-crm-106) |
| Status rules | [E-CRM-107](/kb/rules/e-crm-1/#e-crm-107), 108 |
| Advance window, holiday, availability slot, portal grid | [E-CRM-110](/kb/rules/e-crm-1/#e-crm-110) to 113 |
| Capacity | [E-CRM-114](/kb/rules/e-crm-1/#e-crm-114) |

### Appointment Booking Settings

Agent count and order of checks ([E-CRM-147](/kb/rules/e-crm-2/#e-crm-147)); positive duration (148); scheduling requirements (149, 150); no overlapping rows, from not after to, length a multiple of the duration (151 to 153); holiday list covering today (154); advance days (155); portal needs scheduling and a link lifetime of 15 to 60 minutes (156, 157). All ids are E-CRM. The form also checks row times ([E-CRM-006](/kb/rules/e-crm-1/#e-crm-006)).

### CRM Settings

Save checks ([E-CRM-192](/kb/rules/e-crm-2/#e-crm-192)): validity days are digits only ([E-CRM-193](/kb/rules/e-crm-2/#e-crm-193)), Contact Us option needs the form enabled ([E-CRM-194](/kb/rules/e-crm-2/#e-crm-194)), allowed users required or forbidden according to whether CRM is installed ([E-CRM-195](/kb/rules/e-crm-2/#e-crm-195), 196, 013).

### Lead

[E-CRM-247](/kb/rules/e-crm-3/#e-crm-247) (no name, company or e-mail), 249 (duplicate e-mail), 250 (invalid e-mail, or equal to owner), 259 (disabled lead), 069 (form requires first name).

### Prospect

One lead, one prospect, listed once ([E-CRM-324](/kb/rules/e-crm-3/#e-crm-324), 325). One customer per prospect, with permissions ([E-CRM-332](/kb/rules/e-crm-3/#e-crm-332)).

### Opportunity

| Check | Rules |
|---|---|
| Source must be Lead, Customer or Prospect | [E-CRM-278](/kb/rules/e-crm-3/#e-crm-278) |
| Quantity above zero | [E-CRM-279](/kb/rules/e-crm-3/#e-crm-279) |
| Status consistent with quotations; lost rules | [E-CRM-281](/kb/rules/e-crm-3/#e-crm-281), 295, 077 |
| Frozen or disabled customer | [E-CRM-300](/kb/rules/e-crm-3/#e-crm-300) |
| Fractional quantity for a whole-number unit, or a disabled unit | [E-CRM-270](/kb/rules/e-crm-3/#e-crm-270) |
| Disabled lead on a new party link | [E-CRM-301](/kb/rules/e-crm-3/#e-crm-301) |
| Contact and address belong to the party | [E-CRM-302](/kb/rules/e-crm-3/#e-crm-302), 303 |
| Items restricted for the customer | [E-CRM-276](/kb/rules/e-crm-3/#e-crm-276) |
| One customer per opportunity or lead | [E-CRM-317](/kb/rules/e-crm-3/#e-crm-317) |

### Email Campaign

No past start date and a non-empty schedule ([E-CRM-200](/kb/rules/e-crm-2/#e-crm-200)); recipient has an e-mail (203 to 205); unsubscribed recipient cannot get a new campaign (206); one running campaign per recipient and campaign (207).

### Contract and Contract Template

Linked party matches ([E-CRM-171](/kb/rules/e-crm-2/#e-crm-171)); signed needs signee and date (173); signature immutable once given (174); checklist rows fixed after submit (175); end not before start (176); template text must be a valid template (188).

### Reports

Date order ([E-CRM-336](/kb/rules/e-crm-3/#e-crm-336)); company required for amount views ([E-CRM-366](/kb/rules/e-crm-4/#e-crm-366), 391).

## Permissions

Role permissions per document type are [E-CRM-054](/kb/rules/e-crm-1/#e-crm-054) to 068. Contract adds party-type restrictions: Sales Manager, Purchase Manager and HR Manager, when holding no other qualifying role, see only Customer, Supplier and Employee contracts respectively, further limited by user permissions on parties ([E-CRM-181](/kb/rules/e-crm-2/#e-crm-181) to 185). Read access to the source decides whether history is carried ([E-CRM-431](/kb/rules/e-crm-4/#e-crm-431)). Frappe CRM calls use [E-CRM-224](/kb/rules/e-crm-2/#e-crm-224) and 227.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| CRM Settings `campaign_naming_by` | campaign named by name or series | [E-CRM-158](/kb/rules/e-crm-2/#e-crm-158), 192, 015 |
| CRM Settings `allow_lead_duplication_based_on_emails` | allows shared lead e-mails | [E-CRM-249](/kb/rules/e-crm-3/#e-crm-249), 010 |
| CRM Settings `auto_creation_of_contact` | contact made with a new lead (default on) | [E-CRM-239](/kb/rules/e-crm-2/#e-crm-239) |
| CRM Settings `close_opportunity_after_days` | auto close age; 15 if empty or zero | [E-CRM-320](/kb/rules/e-crm-3/#e-crm-320), 011 |
| CRM Settings `carry_forward_communication_and_comments` | copy history forward | [E-CRM-263](/kb/rules/e-crm-3/#e-crm-263), 269, 329 |
| CRM Settings `update_timestamp_on_new_communication` | received mail touches the record | [E-CRM-421](/kb/rules/e-crm-4/#e-crm-421) |
| CRM Settings `enable_opportunity_creation_from_contact_us` | needs Contact Us enabled; switched off with it | [E-CRM-194](/kb/rules/e-crm-2/#e-crm-194), 412 |
| CRM Settings `default_valid_till` | quotation validity days (validated here) | [E-CRM-193](/kb/rules/e-crm-2/#e-crm-193) |
| CRM Settings `enable_frappe_crm_data_synchronization`, `allowed_users` | remote CRM access | [E-CRM-012](/kb/rules/e-crm-1/#e-crm-012), 195 to 197, 227 |
| Appointment Booking Settings `enable_scheduling` | advance, holiday and slot checks | [E-CRM-104](/kb/rules/e-crm-1/#e-crm-104), 149 |
| `advance_booking_days` | how far ahead; zero disables the check | [E-CRM-110](/kb/rules/e-crm-1/#e-crm-110), 155 |
| `holiday_list`, `availability_of_slots` | bookable days and hours | [E-CRM-111](/kb/rules/e-crm-1/#e-crm-111), 112, 154 |
| `success_redirect_url` | where the portal goes after booking; read with the other portal settings | [E-CRM-005](/kb/rules/e-crm-1/#e-crm-005), 446 |
| Company `role_allowed_for_frozen_entries` | who may use a frozen customer | [E-CRM-300](/kb/rules/e-crm-3/#e-crm-300) |
| `appointment_duration` | slot length | [E-CRM-112](/kb/rules/e-crm-1/#e-crm-112) to 115, 148 |
| `agent_list` (`number_of_agents`) | capacity and assignment | [E-CRM-102](/kb/rules/e-crm-1/#e-crm-102), 141, 147 |
| `email_reminders` | reminder on the calendar event | [E-CRM-137](/kb/rules/e-crm-2/#e-crm-137) |
| `enable_appointment_portal` | public booking | [E-CRM-146](/kb/rules/e-crm-2/#e-crm-146), 156 |
| `verification_link_expiry_duration` | link lifetime | [E-CRM-123](/kb/rules/e-crm-2/#e-crm-123), 157 |
| `action_for_expired_unverified_appointments` | close or delete | [E-CRM-140](/kb/rules/e-crm-2/#e-crm-140) |
| Contact Us Settings `is_disabled` | turns off opportunity creation | [E-CRM-412](/kb/rules/e-crm-4/#e-crm-412) |

## Scheduled and background work

| When | Job | Rules |
|---|---|---|
| Hourly | close or delete expired unverified appointments | [E-CRM-140](/kb/rules/e-crm-2/#e-crm-140) |
| Daily | refresh contract status and mark lapsed | [E-CRM-186](/kb/rules/e-crm-2/#e-crm-186), 187 |
| Daily | refresh email campaign end date and status, then send due mails | [E-CRM-214](/kb/rules/e-crm-2/#e-crm-214), 209 to 212 |
| Daily | close old Replied opportunities | [E-CRM-320](/kb/rules/e-crm-3/#e-crm-320) |
| Daily | reopen leads and opportunities with an event today | [E-CRM-434](/kb/rules/e-crm-4/#e-crm-434) |

Event-driven automation: Contact validation ([E-CRM-413](/kb/rules/e-crm-4/#e-crm-413)), Communication insert (420, 421), Event insert (423), Email Unsubscribe insert (213), Contact Us Settings update (412), app install and uninstall (229, 230).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `/book_appointment/verify` page | verify a portal booking | [E-CRM-123](/kb/rules/e-crm-2/#e-crm-123), 124 |
| booking page settings and time zone lists (guest) | portal page data, refused when the portal is off | [E-CRM-446](/kb/rules/e-crm-4/#e-crm-446) |
| `get_appointment_slots` (guest, rate limited) | list portal slots | [E-CRM-145](/kb/rules/e-crm-2/#e-crm-145) |
| `create_appointment` (guest, rate limited) | book from the portal | [E-CRM-146](/kb/rules/e-crm-2/#e-crm-146) |
| `get_utm_campaign` | mirror of a campaign | [E-CRM-163](/kb/rules/e-crm-2/#e-crm-163) |
| `get_contract_template` | template with rendered terms | [E-CRM-189](/kb/rules/e-crm-2/#e-crm-189) |
| `create_prospect_against_crm_deal` | Frappe CRM prospect | [E-CRM-220](/kb/rules/e-crm-2/#e-crm-220) to 225 |
| `create_customer` | Frappe CRM customer | [E-CRM-226](/kb/rules/e-crm-2/#e-crm-226) |
| `Lead.create_prospect_and_contact` | contact and prospect from a lead | [E-CRM-251](/kb/rules/e-crm-3/#e-crm-251) |
| lead `make_customer`, `make_opportunity`, `make_quotation` | mapped documents | [E-CRM-254](/kb/rules/e-crm-3/#e-crm-254) to 257 |
| `get_lead_details` | lead data for transactions | [E-CRM-260](/kb/rules/e-crm-3/#e-crm-260) |
| `make_lead_from_communication` | lead from e-mail or call | [E-CRM-261](/kb/rules/e-crm-3/#e-crm-261) |
| `add_lead_to_prospect` | add a lead row | [E-CRM-263](/kb/rules/e-crm-3/#e-crm-263) |
| `Opportunity.declare_enquiry_lost` | mark lost | [E-CRM-295](/kb/rules/e-crm-3/#e-crm-295) |
| opportunity `get_item_details` | item data | [E-CRM-311](/kb/rules/e-crm-3/#e-crm-311) |
| opportunity `make_quotation`, `make_request_for_quotation`, `make_supplier_quotation`, `make_customer` | mapped documents | [E-CRM-312](/kb/rules/e-crm-3/#e-crm-312) to 318 |
| `set_multiple_status` | bulk status change | [E-CRM-319](/kb/rules/e-crm-3/#e-crm-319) |
| `make_opportunity_from_communication` | opportunity from e-mail | [E-CRM-321](/kb/rules/e-crm-3/#e-crm-321) |
| prospect `make_customer`, `make_opportunity`, `get_opportunities` | conversion and listing | [E-CRM-330](/kb/rules/e-crm-3/#e-crm-330) to 335 |
| `get_open_activities` | tasks and events of a record | [E-CRM-426](/kb/rules/e-crm-4/#e-crm-426) |
| `CRMNote.add_note`, `edit_note`, `delete_note` | notes | [E-CRM-435](/kb/rules/e-crm-4/#e-crm-435) to 437 |

Form load hooks add related data: lead ([E-CRM-231](/kb/rules/e-crm-2/#e-crm-231)), opportunity ([E-CRM-266](/kb/rules/e-crm-3/#e-crm-266)), prospect ([E-CRM-322](/kb/rules/e-crm-3/#e-crm-322)). Dashboards: [E-CRM-264](/kb/rules/e-crm-3/#e-crm-264), 265. A helper for a customer's latest issue has no caller found ([E-CRM-215](/kb/rules/e-crm-2/#e-crm-215)). List and form behaviour that exists only in the browser: [E-CRM-025](/kb/rules/e-crm-1/#e-crm-025), 031, 079, 082, 088, 090, 442 to 445 (lost dialog, naming series visibility, lead list colour, opportunity panels).

## India-specific behaviour

None found in this package.

## Reports

The nine reports are given to Sales User and Sales Manager; the four Lead-based ones also to System Manager ([E-CRM-450](/kb/rules/e-crm-4/#e-crm-450)).

### Campaign Efficiency

- Answers: how well each marketing campaign turns leads into quotations, opportunities and orders.
- Filters: from and to date, defaulting to the fiscal year ([E-CRM-091](/kb/rules/e-crm-1/#e-crm-091), 336).
- Columns and figures: one row per `utm_campaign` with lead, opportunity, quotation and ordered-quotation counts, order value and three percentages ([E-CRM-337](/kb/rules/e-crm-3/#e-crm-337), 338). Leads are those created in the range that the user may see. Customers made from them are included (339, 343). Quotations counted are submitted ones (340); opportunities in any state (341); ordered means status Ordered or Partially Ordered (342); order value is company-currency net amount of submitted sales order rows from those quotations (344). A zero denominator is treated as 1. Note that the column shown as order count counts quotations.

### Lead Owner Efficiency

- Same figures, grouped by `lead_owner`; leads without an owner are left out ([E-CRM-359](/kb/rules/e-crm-3/#e-crm-359)). Filters: [E-CRM-092](/kb/rules/e-crm-1/#e-crm-092). Columns: [E-CRM-360](/kb/rules/e-crm-3/#e-crm-360).

### First Response Time for Opportunity

- Answers: average first response time by creation day.
- Filters: company, from and to date (last 30 days), with a line chart ([E-CRM-093](/kb/rules/e-crm-1/#e-crm-093), 336).
- Figures: only opportunities with a response time above zero that the user may see; newest date first ([E-CRM-345](/kb/rules/e-crm-3/#e-crm-345), 346).

### Lead Conversion Time

- Answers: how long and how many interactions it took to invoice a lead.
- Filters: from and to date, last 30 days ([E-CRM-094](/kb/rules/e-crm-1/#e-crm-094), 336).
- Columns: customer, interactions, days, support tickets, then an unrounded Average row ([E-CRM-347](/kb/rules/e-crm-3/#e-crm-347), 348).
- Figures: one row per lead from its Lead opportunities (349, 350). Needs a submitted Sales Invoice in the range with the contact e-mail, communications from that address up to its date (no earlier limit), and a first contact date. Support tickets are all Issues raised by the address, with no date limit. Days run from first contact to invoice date (351 to 353).

### Lead Details

- Answers: a contact list of leads with addresses.
- Filters: company, dates (last 12 months), status, territory including descendants ([E-CRM-095](/kb/rules/e-crm-1/#e-crm-095), 336, 357).
- Columns: [E-CRM-355](/kb/rules/e-crm-3/#e-crm-355). Rows: leads by creation date with one address, primary preferred else oldest (354, 356, 358). The query applies no user permissions.

### Lost Opportunity

- Answers: which opportunities were lost and why.
- Filters: company, lost date range, reason, territory with descendants, party type and party ([E-CRM-096](/kb/rules/e-crm-1/#e-crm-096), 364).
- Columns: [E-CRM-362](/kb/rules/e-crm-4/#e-crm-362). One row per opportunity with all reasons joined (361, 363). No user permission filter.

### Opportunity Summary by Sales Stage

- Answers: count or value of opportunities per stage, by owner, source or type.
- Filters: grouping, Number or Amount, statuses, dates, source, type, company (required for Amount) ([E-CRM-097](/kb/rules/e-crm-1/#e-crm-097), 365, 366, 377).
- Columns: the grouping value, then one per stage, with Not Set when needed (367, 368, 372).
- Figures: counts (370) or amounts converted to company currency without rounding (371, 379, 380), accumulated per cell (369, 376). By owner each assignee receives the full value (374); by source or type the stored value is the key (375). Rows: 373. Chart: 378, not multiplied by assignee count.

### Prospects Engaged But Not Converted

- Answers: unconverted leads that have written to us, with their latest messages.
- Filters: lead, number of interactions (default 1), minimum lead age in days (default 60) ([E-CRM-098](/kb/rules/e-crm-1/#e-crm-098), 382).
- Columns: [E-CRM-383](/kb/rules/e-crm-4/#e-crm-383).
- Figures: leads not Converted and old enough (388, 389); messages referring to the lead, its opportunities, quotations and open issues that the user can read (385, 387); newest received messages up to the limit, one row each (381, 384, 386).

### Sales Pipeline Analytics

- Answers: expected pipeline by month or quarter of expected closing.
- Filters: by Owner or Sales Stage, Monthly or Quarterly, Number or Amount, from and to dates (mandatory on the server, though the form does not mark them), company (required for Amount), assignee, status (Lost and Closed excluded when none chosen), source, type ([E-CRM-099](/kb/rules/e-crm-1/#e-crm-099), 390, 391, 399).
- Columns: pipeline value, then one per period (393 to 395, 404 to 406).
- Figures: counts (397) or converted amounts (398, 410, 411), placed in periods (396, 407) and pivoted (401, 409). With several assignees each gets the full value; an assignee filter limits it to that user (402, 403). Chart: one series of period totals (400, 408). Sequence: 392.

All ids in this section are E-CRM rules.

## Porting notes

- **Locking.** Capacity checks serialise on a row lock of the agent-count setting, taken before the framework locks the appointment row, to avoid deadlocks ([E-CRM-101](/kb/rules/e-crm-1/#e-crm-101), 102, 114). The new design needs an equivalent single lock or a database constraint.
- **Nested saves.** Appointment follow-up saves the record again, re-running validation; change flags are captured first ([E-CRM-118](/kb/rules/e-crm-1/#e-crm-118), 137).
- **Direct writes.** Several jobs and hooks write fields without running document hooks: appointment expiry (140), contract refresh (186, 187), campaign dates and status (202, 208), opportunity auto close (320), event reopening (434), lead phone sync (413, 416). Decide which side effects those paths should have.
- **Exact-day sending.** A campaign step is sent only on its exact day, so a missed run loses it ([E-CRM-209](/kb/rules/e-crm-2/#e-crm-209), 210).
- **Permission gaps.** Lead Details and Lost Opportunity bypass record permissions ([E-CRM-356](/kb/rules/e-crm-3/#e-crm-356), 363), and several activity queries do not filter by permission (419, 432).
- **Database features.** Lost Opportunity relies on string aggregation ([E-CRM-363](/kb/rules/e-crm-4/#e-crm-363)).
- **Client-only checks.** Opportunity lost reasons on plain save, first name on a lead and line recalculation exist in the form ([E-CRM-069](/kb/rules/e-crm-1/#e-crm-069), 077, 083).
- **Fragile areas.** Frappe CRM calls log and swallow errors, so a partial result is possible ([E-CRM-220](/kb/rules/e-crm-2/#e-crm-220), 223, 226). The appointment form offers a button for a lead field that does not exist ([E-CRM-090](/kb/rules/e-crm-1/#e-crm-090)). Opportunity assignee grouping can make row totals exceed the true total ([E-CRM-374](/kb/rules/e-crm-4/#e-crm-374), 402).
- **Lock order.** The capacity lock is taken before the appointment row on inserts as well as updates ([E-CRM-101](/kb/rules/e-crm-1/#e-crm-101)).
- **Duplicate participants.** Events gain the prospect or opportunity without checking whether it already takes part ([E-CRM-423](/kb/rules/e-crm-4/#e-crm-423), 425, 433).
- **Definition gaps.** Prospect `annual_revenue` names a currency field that the definition lacks ([E-CRM-049](/kb/rules/e-crm-1/#e-crm-049)).
- **Framework assumptions.** Naming series, dynamic links, assignment lists stored on the record, sharing, communications and calendar events are all used.

## Open questions

- A staff appointment inserted directly as Closed seems to keep an open event and assignment; this was inferred from framework behaviour, not run ([E-CRM-128](/kb/rules/e-crm-2/#e-crm-128)).
- The settings definition declares 15 to 60 minutes for the link lifetime, but no framework enforcement of those limits was found; the check that was found applies only with the portal on ([E-CRM-005](/kb/rules/e-crm-1/#e-crm-005), 157).
- How the holiday helper treats half days is decided outside this package; the portal treats them as bookable ([E-CRM-111](/kb/rules/e-crm-1/#e-crm-111), 145).
- What a Guest may do on Opportunity depends on configuration, which affects the preferred-agent lookup ([E-CRM-135](/kb/rules/e-crm-2/#e-crm-135)).
- A link lifetime of 0 makes every unverified link expired on the verification page while the cleanup job does nothing; settings validation only allows 15 to 60 when the portal is on ([E-CRM-123](/kb/rules/e-crm-2/#e-crm-123), 140, 157).
- A failed campaign communication may leave the send helper failing on an unset value; the error is caught by the daily run ([E-CRM-209](/kb/rules/e-crm-2/#e-crm-209), 212).
- Lead conversion time counts messages sent by the contact but dates first contact from mail addressed to the contact. Whether that is intended is unknown ([E-CRM-351](/kb/rules/e-crm-3/#e-crm-351), 352).
- In the summary report, an empty source or type stays empty on the Number basis but is Not Assigned on the Amount basis ([E-CRM-371](/kb/rules/e-crm-4/#e-crm-371), 375).
- Agents with equal workload are chosen in reverse of the configured order; intent is unknown ([E-CRM-141](/kb/rules/e-crm-2/#e-crm-141)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-crm-1/) | E-CRM-001 to E-CRM-120 |
| [Part 2](/kb/rules/e-crm-2/) | E-CRM-121 to E-CRM-240 |
| [Part 3](/kb/rules/e-crm-3/) | E-CRM-241 to E-CRM-360 |
| [Part 4](/kb/rules/e-crm-4/) | E-CRM-361 to E-CRM-450 |
