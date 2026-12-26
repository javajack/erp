---
title: "E-STK-RCPT-DLV: rules 001 to 1018"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 1 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-001"></a>

### E-STK-RCPT-DLV-001 · Shipment save checks and status

`state` · trigger `validate, on_cancel, on_discard` · applies to Shipment · confidence high

Every validation of a Shipment runs, in this order, the parcel checks, the pickup time and date checks, the party checks and the Delivery Note checks, then derives the value of goods and the total weight. When the document is a draft (document status 0) the `status` field is then set to Draft. Cancelling a submitted Shipment and discarding a draft both store the status Cancelled directly. The first failing check stops the save.

**Conditions**

- The status is reset to Draft only while the document status is 0; a validation during submission leaves it for the submission step.

**Steps**

1. Check the parcels (`validate_weight`).
2. Check the pickup window and date.
3. Check and normalise the two parties.
4. Check the Delivery Note rows.
5. Set the value of goods, then the total weight.
6. Set the status to Draft on a draft.

**Edge cases**

- An amended copy is a draft again, so its status becomes Draft.
- An edit after submission does not run this sequence; only the pickup check of [E-STK-RCPT-DLV-005](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-005) runs.
- No step of this sequence, submission or cancellation sets the statuses Booked or Completed.

**Evidence** [shipment.py L76–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L76-L84) `Shipment.validate`; [shipment.py L73–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L73-L74) `Shipment.on_discard`; [shipment.py L86–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L86-L87) `Shipment.before_update_after_submit`; [shipment.py L96–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L96-L97) `Shipment.on_cancel`

---

<a id="e-stk-rcpt-dlv-002"></a>

### E-STK-RCPT-DLV-002 · Shipment submission

`state` · trigger `on_submit` · applies to Shipment · confidence high

On submission the Shipment must have at least one parcel row, and its value of goods (`value_of_goods`, read as a number with a missing value counting as 0) must be greater than 0. The parcel check comes first. When both pass, the status Submitted is stored directly.

**Conditions**

- The normal validation of [E-STK-RCPT-DLV-001](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-001) has already run.

**Refused when**

- Submission is refused when the parcel table is empty, asking for parcel information.
- Submission is refused when the value of goods is zero or negative, stating that it must be greater than zero.

**Edge cases**

- A draft may be saved without parcels or with a zero declared value; only submission refuses it.

**Evidence** [shipment.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L89-L94) `Shipment.on_submit`

---

<a id="e-stk-rcpt-dlv-003"></a>

### E-STK-RCPT-DLV-003 · Parcel limits

`validation` · trigger `validate` · applies to Shipment · confidence high

Each parcel row is checked in row order. The weight, read as a number, must be greater than 0. The parcel count, converted to a whole number (a fraction is truncated and a missing or unreadable value becomes 0), must be at least 1. Then length, width and height are checked in that order and none may be negative; a zero or missing dimension passes. The first failure stops the validation.

**Refused when**

- A weight that is zero, negative or missing is refused.
- A count below 1 is refused, naming the row.
- A negative length, width or height is refused, naming the row and the dimension.

**Edge cases**

- A Shipment with no parcel rows passes this check; submission refuses it ([E-STK-RCPT-DLV-002](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-002)).

**Evidence** [shipment.py L99–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L99-L113) `Shipment.validate_weight`

**Tests cited** `TestShipment.test_parcel_count_and_dimensions_are_validated`

---

<a id="e-stk-rcpt-dlv-004"></a>

### E-STK-RCPT-DLV-004 · Shipment total weight

`calculation` · trigger `validate` · applies to Shipment · confidence high

On every validation the total weight (`total_weight`) is recomputed as the sum, over parcel rows whose `count` is greater than 0, of the row weight times the row count. A missing weight counts as 0. The result is not rounded and no unit is converted. Any value previously held in the field is overwritten, and with no parcels it becomes 0.

**Formula**

`total_weight` = Σ (weight × `count`) over rows with `count` &gt; 0

**Evidence** [shipment.py L115–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L115-L116) `Shipment.set_total_weight`; [shipment.py L118–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L118-L119) `Shipment.get_total_weight`

**Tests cited** `TestShipment.test_get_total_weight`

---

<a id="e-stk-rcpt-dlv-005"></a>

### E-STK-RCPT-DLV-005 · Pickup window and date

`validation` · trigger `validate, on_update_after_submit` · applies to Shipment · confidence high

When both `pickup_from` and `pickup_to` are present, the end time must be strictly later than the start time. Separately, when the Shipment is new or its `pickup_date` has changed, the pickup date must not be earlier than today. An unchanged past date is accepted, so an existing Shipment can still be saved or submitted after its pickup day. Both checks run on validation and again on every edit after submission.

**Conditions**

- The time comparison runs only when both times hold a value.
- The date comparison runs only for a new document or a changed date.

**Refused when**

- An end time equal to or earlier than the start time is refused.
- A new or changed pickup date before today is refused.

**Edge cases**

- A missing pickup date is converted to the current date by the date helper, so it passes this check (the schema separately marks the field as required).
- A new copy or amendment carrying an old pickup date is refused until the date is updated, because a new document is always checked.

**Porting notes**

- The date and time fields stay editable after submission, which is why the check is repeated at that stage.

**Evidence** [shipment.py L121–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L121-L126) `Shipment.validate_pickup_time`; [shipment.py L86–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L86-L87) `Shipment.before_update_after_submit`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`

---

<a id="e-stk-rcpt-dlv-006"></a>

### E-STK-RCPT-DLV-006 · Party selection and normalisation

`validation` · trigger `validate` · applies to Shipment · confidence high

The pickup side is processed first, then the delivery side. For each side the chosen type (`pickup_from_type` or `delivery_to_type`: Company, Customer or Supplier) decides which field must be filled (`pickup_company`, `pickup_customer`, `pickup_supplier` or the `delivery_` equivalents). The other two party fields of that side are emptied. The chosen party name is then written to `pickup` for the pickup side or `delivery_to` for the delivery side.

**Refused when**

- The save is refused when the field matching the chosen type is empty, naming the type and the side.

**Edge cases**

- Because the pickup side is completed, including its link check, before the delivery side starts, only the first problem is reported.

**Evidence** [shipment.py L128–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L128-L140) `Shipment.validate_parties`; [shipment.py L47–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L47-L56) `Shipment`

**Tests cited** `TestShipment.test_parties_addresses_and_contacts_are_validated`

---

<a id="e-stk-rcpt-dlv-007"></a>

### E-STK-RCPT-DLV-007 · Address and contact ownership

`validation` · trigger `validate` · applies to Shipment · confidence high

For a side, the address and contact links are checked when the Shipment is new or when any of that side's company, customer, supplier, address name or contact name fields has changed. The supplied address (`pickup_address_name` or `delivery_address_name`) and then the supplied contact name must each have a Dynamic Link record whose parent is that Address or Contact and whose linked type and name are the chosen party. An empty address or contact is skipped, and an unchanged side is not re-checked.

**Refused when**

- An address that is not linked to the chosen party is refused, naming both.
- A contact that is not linked to the chosen party is refused, naming both.

**Edge cases**

- The rule applies to company parties as well as customers and suppliers.
- Only the existence of the link is tested; this check does not look at whether the address is disabled or at its address type.
- The pickup contact person (a user) is not checked here.

**Evidence** [shipment.py L139–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L139-L140) `Shipment.validate_parties`; [shipment.py L142–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L142-L146) `Shipment.has_party_details_changed`; [shipment.py L148–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L148-L156) `Shipment.validate_party_links`; [shipment.py L208–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L208-L214) `is_linked_to_party`; [shipment.py L31–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L31-L46) `Shipment`

**Tests cited** `TestShipment.test_parties_addresses_and_contacts_are_validated`

---

<a id="e-stk-rcpt-dlv-008"></a>

### E-STK-RCPT-DLV-008 · Duplicate Delivery Note rows

`validation` · trigger `validate` · applies to Shipment · confidence high

The Delivery Note rows are processed in order. A row whose `delivery_note` already appeared on an earlier row of the same Shipment is refused. Otherwise the name is remembered and that row is validated ([E-STK-RCPT-DLV-009](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-009)) before the next row is looked at. The same Delivery Note may appear in several Shipments, and no check compares the Delivery Note customer with the delivery party.

**Refused when**

- A repeated Delivery Note is refused, naming the row and the note.

**Edge cases**

- A Shipment without Delivery Note rows passes.

**Evidence** [shipment.py L158–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L158-L169) `Shipment.validate_delivery_notes`; [shipment.py L171–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L171-L174) `Shipment.validate_delivery_note_row`

**Tests cited** `TestShipment.test_delivery_note_rows_are_validated`, `TestShipment.test_delivery_note_in_more_than_one_shipment`

---

<a id="e-stk-rcpt-dlv-009"></a>

### E-STK-RCPT-DLV-009 · Delivery Note state and row total

`validation` · trigger `validate` · applies to Shipment · confidence high

For each row the Delivery Note's document status and `base_grand_total` (its total in company currency) are read on every validation. The note must be submitted (status 1). The row's `grand_total` is then overwritten with `base_grand_total`, whatever was entered before. When the Shipment itself is being submitted (its document status is already 1) the read also locks the Delivery Note row until the transaction ends, so the note cannot be cancelled at the same time.

**Refused when**

- A Delivery Note that is a draft or cancelled is refused, naming the row and the note.

**Edge cases**

- This check does not test whether the Delivery Note is a return, so a submitted return note added by hand is accepted and contributes its total; the automated test about returns only covers creating a Shipment from a return note.
- No currency conversion or rounding is applied here.

**Porting notes**

- Keep the lock until commit to serialise submission against cancellation of the Delivery Note.

**Evidence** [shipment.py L171–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L171-L186) `Shipment.validate_delivery_note_row`

**Tests cited** `TestShipment.test_delivery_note_rows_are_validated`, `TestShipment.test_shipment_to_other_customer_than_delivery_note`

---

<a id="e-stk-rcpt-dlv-010"></a>

### E-STK-RCPT-DLV-010 · Declared value of goods

`calculation` · trigger `validate` · applies to Shipment · confidence high

The value of goods (`value_of_goods`) is replaced by the sum of the Delivery Note row totals (`grand_total`, missing counting as 0) in two cases. The first is that the current value is zero or empty. The second is that a saved previous version exists, the value was not changed in this save, and the previous value equals the sum of the previous version's row totals when both are rounded to the precision of `value_of_goods`. In every other case the entered value is kept, so a user can declare only part of the goods.

**Steps**

1. Run after the row totals have been refreshed from the Delivery Notes ([E-STK-RCPT-DLV-009](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-009)).
2. Decide whether the value is empty or still the calculated one.
3. Write the unrounded sum of the current rows.

**Edge cases**

- A new Shipment has no previous version, so any non-zero value on it, including one copied from another Shipment, is kept.
- A user value that happens to equal the calculated sum is treated as calculated on later saves and follows changes of the rows.
- With no Delivery Note rows a recalculated value is 0, which blocks submission ([E-STK-RCPT-DLV-002](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-002)).
- A negative non-zero value is kept on save.

**Formula**

`value_of_goods` = Σ `grand_total` over the Delivery Note rows, when recalculated

**Evidence** [shipment.py L188–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L188-L193) `Shipment.set_value_of_goods`; [shipment.py L195–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L195-L201) `Shipment.is_value_of_goods_calculated`; [shipment.py L204–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L204-L205) `get_delivery_notes_value`; [shipment.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L80-L81) `Shipment.validate`

**Tests cited** `TestShipment.test_calculated_value_of_goods_follows_delivery_notes`

---

<a id="e-stk-rcpt-dlv-011"></a>

### E-STK-RCPT-DLV-011 · Shipping address lookup

`permission` · trigger `api:erpnext.stock.doctype.shipment.shipment.get_address_name` · applies to Shipment · confidence high

The caller needs the select right on the record named by `ref_doctype` and `docname`; the type is not limited to party types. The lookup then takes addresses linked to that record that are not disabled and either have the shipping flag (`is_shipping_address` = 1) or the address type Shipping, sorted with flagged ones first. It returns the first address when that one is flagged, otherwise the only candidate when there is exactly one, otherwise nothing.

**Refused when**

- A caller without the select right on the named record is refused.

**Edge cases**

- Two or more unflagged Shipping-type addresses give no result.
- Which of several flagged addresses is returned is not fixed by any further ordering.
- The address query itself does not apply user permissions.

**Evidence** [shipment.py L217–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L217-L220) `get_address_name`; [party.py L1113–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1113-L1133) `get_party_shipping_address`; [shipment.js L354–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L354-L377) `<module>`

---

<a id="e-stk-rcpt-dlv-012"></a>

### E-STK-RCPT-DLV-012 · Party contact lookup

`permission` · trigger `api:erpnext.stock.doctype.shipment.shipment.get_contact_name` · applies to Shipment · confidence high

The caller needs the select right on the record named by `ref_doctype` and `docname`. All Contact links (Dynamic Link rows with parent type Contact) pointing at that record are read. The first one whose contact is marked primary (`is_primary_contact`) is returned, otherwise the first row, otherwise nothing.

**Refused when**

- A caller without the select right on the named record is refused.

**Edge cases**

- The query states no ordering, so the choice among several equal candidates depends on the database.
- No filter on contact status is applied and the query does not apply user permissions.

**Evidence** [shipment.py L223–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L223-L226) `get_contact_name`; [contact.py L346–368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.py#L346-L368) `get_default_contact`

---

<a id="e-stk-rcpt-dlv-013"></a>

### E-STK-RCPT-DLV-013 · Company user contact lookup

`permission` · trigger `api:erpnext.stock.doctype.shipment.shipment.get_company_contact` · applies to Shipment · confidence high

The caller needs the write right on the Shipment document type (no particular Shipment is checked). The lookup then reads `first_name`, `last_name`, `full_name`, `email`, `phone` and `mobile_no` of the User record given in `user`, without requiring any right on User. When `phone` is empty it is filled with `mobile_no`. The six values are returned.

**Refused when**

- A caller without write access to Shipment is refused.

**Edge cases**

- Any user name may be asked for, not only the caller's own.
- An unknown user is not handled and the call fails when the phone field is read.
- Because of the fallback, the returned `phone` is empty only when both numbers are empty.

**Evidence** [shipment.py L229–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L229-L248) `get_company_contact`

**Tests cited** `TestShipment.test_company_contact_needs_shipment_access`, `TestShipment.test_company_contact_for_user_without_user_read_access`

---

<a id="e-stk-rcpt-dlv-014"></a>

### E-STK-RCPT-DLV-014 · Parcel template dimensions

`validation` · trigger `validate` · applies to Shipment Parcel Template · confidence high

When a Shipment Parcel Template is saved, `length`, `width`, `height` and `weight` are checked in that order. Each is read as a number (missing counts as 0) and must be greater than 0. This is stricter than the parcel rows of a Shipment, where a zero dimension is allowed ([E-STK-RCPT-DLV-003](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-003)).

**Refused when**

- The first of the four fields that is zero, negative or missing is refused, naming that field.

**Evidence** [shipment_parcel_template.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L27-L32) `ShipmentParcelTemplate.validate`

**Tests cited** `TestShipmentParcelTemplate.test_dimensions_and_weight_must_be_positive`

---

<a id="e-stk-rcpt-dlv-015"></a>

### E-STK-RCPT-DLV-015 · Shipment · address, contact and delivery note choices

`defaulting` · trigger `client` · applies to Shipment · confidence high

Pickup and delivery address choices are limited to addresses linked to the party selected on that side, through `address_query`; only when the side's type is Company does the query also ask for the company's own addresses. Contact choices on each side are limited to contacts linked to that side's party. The delivery note rows offer only submitted notes whose status is not Cancelled.

**Evidence** [shipment.js L5–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L5-L59) `<module>`

---

<a id="e-stk-rcpt-dlv-016"></a>

### E-STK-RCPT-DLV-016 · Shipment · changing the pickup or delivery party type

`defaulting` · trigger `client` · applies to Shipment · confidence high

Choosing Company as `pickup_from_type` sets `pickup_company` to the user's default company and empties `pickup_customer` and `pickup_supplier`, but leaves the pickup address and contact fields as they are. Any other value empties the pickup address, contact, contact email and `pickup_contact_person`; Customer also empties company and supplier, and Supplier empties customer and company. The delivery side behaves the same way for its own fields, without a contact person. The delivery note table is hidden when `delivery_to_type` is Supplier and shown otherwise.

**Evidence** [shipment.js L122–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L122-L158) `<module>`; [shipment.js L423–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L423-L447) `<module>`

---

<a id="e-stk-rcpt-dlv-017"></a>

### E-STK-RCPT-DLV-017 · Shipment · company address and company contact on selection

`defaulting` · trigger `client` · applies to Shipment · confidence high

When a company is chosen on a side whose type is Company, the form asks for one own-company address whose `address_title` and linked company are that company, and puts its name (or empty when none) into the side's address field, but only if the company has not changed in the meantime. It also loads the session user's contact data for that side.

**Evidence** [shipment.js L72–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L72-L121) `<module>`; [shipment.js L326–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L326-L337) `<module>`

---

<a id="e-stk-rcpt-dlv-018"></a>

### E-STK-RCPT-DLV-018 · Shipment · selected contact must have email or telephone

`validation` · trigger `client` · applies to Shipment · confidence high

When a pickup or delivery contact is chosen, the form loads its details. It builds the display from the contact display text, the email, the phone, and the mobile number only when there is no phone, and copies a present email to that side's contact email. When the call returns nothing the fields are left unchanged.

**Refused when**

- The contact is refused when it has no email, phone or mobile number; the contact name and display of that side are cleared and the user is told to add them, with a link to the contact.

**Evidence** [shipment.js L173–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L173-L232) `<module>`

---

<a id="e-stk-rcpt-dlv-019"></a>

### E-STK-RCPT-DLV-019 · Shipment · pickup contact person display

`defaulting` · trigger `client` · applies to Shipment · confidence high

When `pickup_contact_person` changes to a user, or is emptied while `pickup_from_type` is Company (then the session user is used), the form loads that user through `get_company_contact`. It shows first and last name, email, phone, and the mobile number only when there is no phone, and stores a present email in `pickup_contact_email`. When it is emptied for another pickup type nothing happens.

**Evidence** [shipment.js L233–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L233-L279) `<module>`

---

<a id="e-stk-rcpt-dlv-020"></a>

### E-STK-RCPT-DLV-020 · Shipment · address and contact of a chosen customer or supplier

`defaulting` · trigger `client` · applies to Shipment · confidence high

Changing the delivery customer or supplier first clears the delivery address and contact fields, even when the party is being emptied. Choosing a customer or supplier on either side then fetches its default address name through `get_address_name` and default contact through `get_contact_name`, and applies each only when the server returns a value. The pickup side does not clear fields in this step.

**Evidence** [shipment.js L338–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L338-L401) `<module>`

---

<a id="e-stk-rcpt-dlv-021"></a>

### E-STK-RCPT-DLV-021 · Shipment · add a parcel from a template and check the pickup date

`automation` · trigger `client` · applies to Shipment · confidence high

Using the add-template button with a `parcel_template` selected appends a `shipment_parcel` row and copies the template's `length`, `width`, `height` and `weight`; the row count is not set by this code. Changing `pickup_date` to a date earlier than today is rejected in the browser.

**Refused when**

- An earlier pickup date than today is refused as being in the past.

**Evidence** [shipment.js L402–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L402-L422) `<module>`

---

<a id="e-stk-rcpt-dlv-022"></a>

### E-STK-RCPT-DLV-022 · Shipment · duplicate delivery note check and declared value accumulation

`calculation` · trigger `client` · applies to Shipment, Shipment Delivery Note · confidence medium

Selecting a delivery note that already appears on another row is rejected. When a row's `grand_total` changes to a non-zero value, `value_of_goods` becomes the current `value_of_goods` plus that row total, rounded to the nearest whole number with halves going upward. Nothing is subtracted when a row is changed or removed.

**Refused when**

- A delivery note repeated on another row is refused, naming the row.

**Edge cases**

- The duplicated value itself is not cleared by this code.
- An email-row removal helper in the same file has no caller in it.

**Open questions**

- The row `grand_total` is read-only with no fetch expression, so which action sets it in the browser and fires this handler is not shown here.

**Formula**

new `value_of_goods` = nearest whole number of (`value_of_goods` + row `grand_total`)

**Evidence** [shipment.js L457–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L457-L485) `<module>`

---

<a id="e-stk-rcpt-dlv-023"></a>

### E-STK-RCPT-DLV-023 · Unique template parameters

`validation` · trigger `validate` · applies to Quality Inspection Template · confidence high

Saving a Quality Inspection Template first checks all parameter rows for repeats: a `specification` that equals one on an earlier row is refused. Only after every row has passed this check are the rows validated one by one, in row order, for the formula ([E-STK-RCPT-DLV-025](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-025)) and then for the acceptance values ([E-STK-RCPT-DLV-024](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-024)).

**Refused when**

- A repeated specification is refused, naming the row and the parameter.

**Evidence** [quality_inspection_template.py L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L28-L32) `QualityInspectionTemplate.validate`; [quality_inspection_template.py L34–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L34-L44) `QualityInspectionTemplate.validate_duplicate_parameters`

**Tests cited** `TestQualityInspectionTemplate.test_valid_rows_are_saved`

---

<a id="e-stk-rcpt-dlv-024"></a>

### E-STK-RCPT-DLV-024 · Template acceptance values

`validation` · trigger `validate` · applies to Quality Inspection Template · confidence high

A template row that is not formula based is checked for values that could never pass. For a numeric row the minimum (`min_value`), read as a number with missing as 0, must not exceed the maximum (`max_value`); equal limits are allowed. For a non-numeric row the acceptance `value` must not be empty. Formula based rows skip both checks.

**Refused when**

- A numeric row whose minimum is greater than its maximum is refused, naming the row and parameter.
- A non-numeric row without an acceptance value is refused, naming the row and parameter.

**Edge cases**

- A numeric row with neither limit set passes here, and an inspection made from it then accepts only readings equal to 0 (see [E-STK-RCPT-DLV-046](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-046)).

**Evidence** [quality_inspection_template.py L46–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L46-L62) `QualityInspectionTemplate.validate_acceptance_values`

**Tests cited** `TestQualityInspectionTemplate.test_rows_that_can_never_pass_are_rejected`

---

<a id="e-stk-rcpt-dlv-025"></a>

### E-STK-RCPT-DLV-025 · Template formula presence

`validation` · trigger `validate` · applies to Quality Inspection Template · confidence high

A template row flagged `formula_based_criteria` must have an `acceptance_formula` that is not empty after converting it to text and trimming blanks. The formula is not parsed or evaluated when the template is saved.

**Refused when**

- A formula row with a blank formula is refused, naming the row and parameter.

**Evidence** [quality_inspection_template.py L64–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L64-L70) `QualityInspectionTemplate.validate_acceptance_formula`

**Tests cited** `TestQualityInspectionTemplate.test_formula_based_row_requires_formula`

---

<a id="e-stk-rcpt-dlv-026"></a>

### E-STK-RCPT-DLV-026 · Template criteria retrieval

`defaulting` · trigger `called-by:set_acceptance_criteria_from_template, get_item_specification_details` · applies to Quality Inspection Template, Quality Inspection · confidence high

Given a template name, the criteria are the Item Quality Inspection Parameter rows whose parent is that template, in row order (`idx`), with `specification`, `value`, `acceptance_formula`, `numeric`, `formula_based_criteria`, `min_value` and `max_value`. Without a template name the result is an empty list. The parameter group is not part of the result.

**Evidence** [quality_inspection_template.py L73–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L73-L90) `get_template_details`; [quality_inspection.py L104–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L104-L110) `QualityInspection.set_acceptance_criteria_from_template`; [quality_inspection.py L239–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L239-L244) `QualityInspection.get_item_specification_details`

---

<a id="e-stk-rcpt-dlv-027"></a>

### E-STK-RCPT-DLV-027 · Inspection sequence

`automation` · trigger `validate` · applies to Quality Inspection · confidence high

Check reference access before filling missing readings for an identified item. Refresh in-process Job Card criteria, then check number format and derive results only with readings. Finally check inspection requirement and status before assigning row and company.

**Conditions**

- Check reference access before filling missing readings for an identified item.
- Refresh in-process Job Card criteria, then check number format and derive results only with readings.
- Finally check inspection requirement and status before assigning row and company.

**Steps**

1. Check reference access before filling missing readings for an identified item.
2. Refresh in-process Job Card criteria, then check number format and derive results only with readings.
3. Finally check inspection requirement and status before assigning row and company.

**Edge cases**

- Check reference access before filling missing readings for an identified item.

**Evidence** [quality_inspection.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L77-L93) `QualityInspection.validate`

---

<a id="e-stk-rcpt-dlv-028"></a>

### E-STK-RCPT-DLV-028 · Reference visibility

`permission` · trigger `validate` · applies to Quality Inspection · confidence high

When both reference fields exist and either changed, require read access on that record unless `ignore_permissions` is set.

**Conditions**

- When both reference fields exist and either changed, require read access on that record unless `ignore_permissions` is set.

**Refused when**

- An inaccessible changed reference denies inspection.

**Evidence** [quality_inspection.py L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L95-L101) `QualityInspection.validate_reference_permission`

**Tests cited** `TestQualityInspection.test_qi_requires_read_permission_on_reference`

---

<a id="e-stk-rcpt-dlv-029"></a>

### E-STK-RCPT-DLV-029 · Job Card criteria

`defaulting` · trigger `validate` · applies to Quality Inspection · confidence high

For in-process Job Cards prefer the inspection’s template over the item’s. Overlay matching specification criteria on existing readings, leaving unmatched ones intact.

**Conditions**

- For in-process Job Cards prefer the inspection’s template over the item’s.

**Steps**

1. For in-process Job Cards prefer the inspection’s template over the item’s.
2. Overlay matching specification criteria on existing readings, leaving unmatched ones intact.

**Edge cases**

- Criteria are re-applied on every validation of such an inspection, overwriting values edited on matching readings.

**Evidence** [quality_inspection.py L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L103-L110) `QualityInspection.set_acceptance_criteria_from_template`

**Tests cited** `TestQualityInspection.test_job_card_qi_uses_criteria_of_its_own_template`

---

<a id="e-stk-rcpt-dlv-030"></a>

### E-STK-RCPT-DLV-030 · Cancellation integrity

`validation` · trigger `validate` · applies to Quality Inspection · confidence high

An inspection with document status below two cannot carry Cancelled status.

**Conditions**

- An inspection with document status below two cannot carry Cancelled status.

**Refused when**

- Premature Cancelled status requires actual cancellation.

**Evidence** [quality_inspection.py L112–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L112-L114) `QualityInspection.validate_status`

**Tests cited** `TestQualityInspection.test_status_follows_cancellation`

---

<a id="e-stk-rcpt-dlv-031"></a>

### E-STK-RCPT-DLV-031 · Inspection company

`defaulting` · trigger `validate` · applies to Quality Inspection · confidence high

With both reference fields, replace a differing company with the cached reference company. Otherwise leave it alone.

**Conditions**

- With both reference fields, replace a differing company with the cached reference company.
- Otherwise leave it alone.

**Steps**

1. With both reference fields, replace a differing company with the cached reference company.
2. Otherwise leave it alone.

**Edge cases**

- Otherwise leave it alone.

**Evidence** [quality_inspection.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L116-L120) `QualityInspection.set_company`

---

<a id="e-stk-rcpt-dlv-032"></a>

### E-STK-RCPT-DLV-032 · Claim inspection row

`defaulting` · trigger `validate` · applies to Quality Inspection · confidence high

Only with complete reference and no assigned row, search the corresponding Item children or Stock Entry Detail by parent and item below cancelled status. Exclude rows named by another noncancelled inspection via left join. With a batch and batch field admit matching or unassigned batches, exact first, then lowest index. Store the first child name.

**Conditions**

- Only with complete reference and no assigned row, search the corresponding Item children or Stock Entry Detail by parent and item below cancelled status.
- Exclude rows named by another noncancelled inspection via left join.
- With a batch and batch field admit matching or unassigned batches, exact first, then lowest index.

**Steps**

1. Only with complete reference and no assigned row, search the corresponding Item children or Stock Entry Detail by parent and item below cancelled status.
2. Exclude rows named by another noncancelled inspection via left join.
3. With a batch and batch field admit matching or unassigned batches, exact first, then lowest index.
4. Store the first child name.

**Edge cases**

- Only with complete reference and no assigned row, search the corresponding Item children or Stock Entry Detail by parent and item below cancelled status.
- A row reference once set is never re-evaluated, even if the item or reference is later changed.
- For a Job Card reference the search runs over its Job Card Item rows.

**Evidence** [quality_inspection.py L122–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L122-L157) `QualityInspection.set_child_row_reference`

**Tests cited** `TestQualityInspection.test_second_qi_does_not_take_over_inspected_row`, `TestQualityInspection.test_batch_qi_links_to_its_batch_row_or_row_without_batch`

---

<a id="e-stk-rcpt-dlv-033"></a>

### E-STK-RCPT-DLV-033 · Exhausted rows

`validation` · trigger `validate` · applies to Quality Inspection · confidence high

If selection fails and the table supports `quality_inspection`, check for any child of that parent and item with inspection outside blank and current name, without status or batch restrictions. Otherwise leave the row unset.

**Conditions**

- If selection fails and the table supports `quality_inspection`, check for any child of that parent and item with inspection outside blank and current name, without status or batch restrictions.
- Otherwise leave the row unset.

**Refused when**

- Another such link causes a refusal reporting exhausted item rows.

**Edge cases**

- If selection fails and the table supports `quality_inspection`, check for any child of that parent and item with inspection outside blank and current name, without status or batch restrictions.
- Otherwise leave the row unset.

**Evidence** [quality_inspection.py L158–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L158-L163) `QualityInspection.set_child_row_reference`; [quality_inspection.py L187–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L187-L195) `QualityInspection.has_inspected_rows`

**Tests cited** `TestQualityInspection.test_second_qi_does_not_take_over_inspected_row`

---

<a id="e-stk-rcpt-dlv-034"></a>

### E-STK-RCPT-DLV-034 · Batch eligibility

`calculation` · trigger `validate` · applies to Quality Inspection · confidence high

Match a direct batch or a bundle containing a Serial and Batch Entry for the batch. Treat null as empty. Blank direct batch and bundle allow fallback except where a supported rejected bundle exists and quantity is zero. Such a row must match through its rejected bundle.

**Conditions**

- Match a direct batch or a bundle containing a Serial and Batch Entry for the batch.
- Blank direct batch and bundle allow fallback except where a supported rejected bundle exists and quantity is zero.
- Such a row must match through its rejected bundle.

**Steps**

1. Match a direct batch or a bundle containing a Serial and Batch Entry for the batch.
2. Treat null as empty.
3. Blank direct batch and bundle allow fallback except where a supported rejected bundle exists and quantity is zero.
4. Such a row must match through its rejected bundle.

**Edge cases**

- Treat null as empty.
- Blank direct batch and bundle allow fallback except where a supported rejected bundle exists and quantity is zero.

**Evidence** [quality_inspection.py L165–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L165-L185) `QualityInspection.get_row_batch_conditions`

**Tests cited** `TestQualityInspection.test_batch_qi_links_to_its_batch_row_or_row_without_batch`

---

<a id="e-stk-rcpt-dlv-035"></a>

### E-STK-RCPT-DLV-035 · Item inspection policy

`validation` · trigger `validate` · applies to Quality Inspection · confidence high

Unless Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled, require cached `inspection_required_before_purchase` for Purchase Receipt and Purchase Invoice, and `inspection_required_before_delivery` for Delivery Note and Sales Invoice. Other types bypass both.

**Conditions**

- Unless Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled, require cached `inspection_required_before_purchase` for Purchase Receipt and Purchase Invoice, and `inspection_required_before_delivery` for Delivery Note and Sales Invoice.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` defaults off and bypasses both requirements. The schema defaults `allow_to_make_quality_inspection_after_purchase_or_delivery` to disabled.

**Refused when**

- A disabled purchase flag reports inspection unnecessary for the item.
- A disabled delivery flag reports inspection unnecessary for the item.

**Evidence** [quality_inspection.py L197–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L197-L219) `QualityInspection.validate_inspection_required`; [stock_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L485-L490) `<module>`

---

<a id="e-stk-rcpt-dlv-036"></a>

### E-STK-RCPT-DLV-036 · Submission completeness

`validation` · trigger `before_submit` · applies to Quality Inspection · confidence high

Before submission require a positive numeric `sample_size` and then a status for every reading. An empty reading list passes the second test.

**Conditions**

- Before submission require a positive numeric `sample_size` and then a status for every reading.

**Refused when**

- A zero or negative sample requires a positive size.
- An unset reading result identifies the incomplete row.

**Edge cases**

- An empty reading list passes the second test.

**Evidence** [quality_inspection.py L221–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L221-L223) `QualityInspection.before_submit`; [quality_inspection.py L225–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L225-L227) `QualityInspection.validate_sample_size`; [quality_inspection.py L315–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L315-L318) `QualityInspection.validate_readings_status_mandatory`

**Tests cited** `TestQualityInspection.test_qa_submit_requires_sample_size`

---

<a id="e-stk-rcpt-dlv-037"></a>

### E-STK-RCPT-DLV-037 · Populate readings

`defaulting` · trigger `validate; api:erpnext.stock.doctype.quality_inspection.quality_inspection.QualityInspection.get_item_specification_details` · applies to Quality Inspection · confidence high

Use the selected template or fetch the item default. Without either leave readings intact. Otherwise replace them with template criteria, initially Accepted, fetching each specification’s parameter group.

**Conditions**

- Without either leave readings intact.
- Otherwise replace them with template criteria, initially Accepted, fetching each specification’s parameter group.

**Steps**

1. Use the selected template or fetch the item default.
2. Without either leave readings intact.
3. Otherwise replace them with template criteria, initially Accepted, fetching each specification’s parameter group.

**Edge cases**

- Otherwise replace them with template criteria, initially Accepted, fetching each specification’s parameter group.
- Validation calls this when an inspection with an item has no readings; the form calls it when the template is changed. The chosen template is stored on the inspection.
- Each new reading copies specification, value, acceptance formula, numeric and formula flags and the minimum and maximum.

**Evidence** [quality_inspection.py L230–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L230-L247) `QualityInspection.get_item_specification_details`; [quality_inspection.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L80-L81) `QualityInspection.validate`; [quality_inspection_template.py L73–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L73-L90) `get_template_details`; [quality_inspection.js L81–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.js#L81-L86) `<module>`

**Tests cited** `TestQualityInspection.test_make_quality_inspections_from_linked_document`

---

<a id="e-stk-rcpt-dlv-038"></a>

### E-STK-RCPT-DLV-038 · BOM template fallback

`defaulting` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.QualityInspection.get_quality_inspection_template` · applies to Quality Inspection · confidence high

Try the named BOM first, then look up a BOM named by `item_code`. Assign that result and invoke reading population including its item fallback.

**Steps**

1. Try the named BOM first, then look up a BOM named by `item_code`.
2. Assign that result and invoke reading population including its item fallback.

**Edge cases**

- Assign that result and invoke reading population including its item fallback.
- The form calls this when an item is chosen and no template is set; creating an inspection from a BOM also calls it.
- The assignment replaces any template already set, even with an empty value, before the item default is consulted.

**Evidence** [quality_inspection.py L250–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L250-L259) `QualityInspection.get_quality_inspection_template`; [quality_inspection.js L69–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.js#L69-L73) `<module>`; [quality_inspection.py L660–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L660-L662) `make_quality_inspection`

---

<a id="e-stk-rcpt-dlv-039"></a>

### E-STK-RCPT-DLV-039 · Reference timing

`state` · trigger `on_update` · applies to Quality Inspection · confidence high

A blank or Warn policy for unsubmitted inspections writes inspection references on update. Stop writes them on submission. Other values trigger neither branch.

**Conditions**

- A blank or Warn policy for unsubmitted inspections writes inspection references on update.

**Steps**

1. A blank or Warn policy for unsubmitted inspections writes inspection references on update.
2. Stop writes them on submission.
3. Other values trigger neither branch.

**Settings**

- Stock Settings `action_if_quality_inspection_is_not_submitted` defaults to Stop and controls link timing. The schema defaults `action_if_quality_inspection_is_not_submitted` to Stop.

**Edge cases**

- A blank or Warn policy for unsubmitted inspections writes inspection references on update.
- Frappe runs the update hook during submission as well, so under a blank or Warn policy a draft is linked at every save and again at submission.

**Evidence** [quality_inspection.py L261–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L261-L267) `QualityInspection.on_update`; [quality_inspection.py L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L269-L274) `QualityInspection.on_submit`; [stock_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L132-L138) `<module>`; [document.py L1797–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1797-L1799) `Document.run_post_save_methods`

**Tests cited** `TestQualityInspection.test_doc_update_published_for_reference_on_submit`

---

<a id="e-stk-rcpt-dlv-040"></a>

### E-STK-RCPT-DLV-040 · Protect submitted usage

`validation` · trigger `before_cancel` · applies to Quality Inspection · confidence high

Before cancellation skip incomplete references, allowed post-transaction inspection and references outside submitted status. Check the Job Card header directly or any named parent’s Item children, using Stock Entry Detail for Stock Entry.

**Conditions**

- Before cancellation skip incomplete references, allowed post-transaction inspection and references outside submitted status.
- Check the Job Card header directly or any named parent’s Item children, using Stock Entry Detail for Stock Entry.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` bypasses this restriction. The schema defaults `allow_to_make_quality_inspection_after_purchase_or_delivery` to disabled.

**Refused when**

- An existing link to this inspection requires cancelling the submitted reference first.

**Edge cases**

- Before cancellation skip incomplete references, allowed post-transaction inspection and references outside submitted status.

**Evidence** [quality_inspection.py L276–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L276-L277) `QualityInspection.before_cancel`; [quality_inspection.py L279–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L279-L295) `QualityInspection.validate_not_used_by_submitted_document`; [quality_inspection.py L297–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L297-L304) `QualityInspection.is_linked_on_reference`; [stock_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L485-L490) `<module>`

**Tests cited** `TestQualityInspection.test_qi_of_submitted_receipt_cannot_be_cancelled`

---

<a id="e-stk-rcpt-dlv-041"></a>

### E-STK-RCPT-DLV-041 · Withdraw inspection

`state` · trigger `on_cancel` · applies to Quality Inspection · confidence high

Discard and cancellation synchronize links and persist Cancelled. Cancellation ignores Serial and Batch Bundle links. Deletion explicitly requests link removal.

**Steps**

1. Discard and cancellation synchronize links and persist Cancelled.
2. Cancellation ignores Serial and Batch Bundle links.
3. Deletion explicitly requests link removal.

**Edge cases**

- A discarded draft has already been given cancelled document status by Frappe when the hook runs, so its references are cleared rather than written.

**Evidence** [quality_inspection.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L73-L75) `QualityInspection.on_discard`; [quality_inspection.py L306–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L306-L310) `QualityInspection.on_cancel`; [quality_inspection.py L312–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L312-L313) `QualityInspection.on_trash`; [document.py L1711–1713](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1711-L1713) `Document.discard`

**Tests cited** `TestQualityInspection.test_status_follows_cancellation`, `TestQualityInspection.test_delete_cancelled_qi_after_its_receipt_is_deleted`

---

<a id="e-stk-rcpt-dlv-042"></a>

### E-STK-RCPT-DLV-042 · Job Card link is written, overwritten or blanked

`state` · trigger `called-by:update_qc_reference` · applies to Quality Inspection · confidence high

For an inspection whose reference is a named Job Card, the update applies only when the inspection item equals the Job Card's produced item, which is its `finished_good` or, when that is empty, its `production_item`. The system then writes the inspection name to the Job Card's `quality_inspection` when the inspection is not cancelled and removal was not requested, and writes a blank otherwise, copying the inspection's modification time to `modified`. The write does not look at which inspection the Job Card currently names, so writing one inspection replaces another's link, and cancelling, discarding or deleting a matching inspection blanks a link that points to a different one. Item rows of other reference types are protected against this ([E-STK-RCPT-DLV-043](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-043)). An existing reference document is notified of the update even when the item did not match.

**Conditions**

- The reference type is Job Card, the reference has a name and the inspection item equals the produced item.
- On save the update runs only when the Stock Settings value `action_if_quality_inspection_is_not_submitted` is empty or `Warn`; on submit only when it is `Stop`. Cancellation, discard and deletion run it regardless of that value.

**Steps**

1. Read `finished_good` and `production_item` of the Job Card and take the first non-empty one.
2. On a match, write `quality_inspection` and `modified` directly in the database.
3. Notify the reference document if it exists.

**Settings**

- Stock Settings `action_if_quality_inspection_is_not_submitted` decides whether the link is written on save or on submit.

**Edge cases**

- A Job Card that does not exist or has neither item field gives no produced item, so an inspection with an item does not match it.

**Porting notes**

- The write is a direct database update that bypasses Job Card validation. Decide whether to keep the unprotected overwrite and blanking.

**Evidence** [quality_inspection.py L320–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L320-L324) `QualityInspection.get_job_card_produced_item`; [quality_inspection.py L326–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L326-L339) `QualityInspection.update_qc_reference`; [quality_inspection.py L381–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L381-L386) `QualityInspection.update_qc_reference`; [quality_inspection.py L261–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L261-L267) `QualityInspection.on_update`; [quality_inspection.py L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L269-L274) `QualityInspection.on_submit`; [quality_inspection.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L73-L75) `QualityInspection.on_discard`; [quality_inspection.py L306–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L306-L309) `QualityInspection.on_cancel`; [quality_inspection.py L312–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L312-L313) `QualityInspection.on_trash`

**Tests cited** `TestQualityInspection.test_qi_updates_job_card_reference`, `TestQualityInspection.test_qi_job_card_reference_respects_production_item`

---

<a id="e-stk-rcpt-dlv-043"></a>

### E-STK-RCPT-DLV-043 · Write the inspection onto transaction rows

`state` · trigger `called-by:update_qc_reference` · applies to Quality Inspection · confidence high

For a reference that is not a Job Card, the rows updated are those of the reference type's item table (Stock Entry Detail for a Stock Entry) whose parent is the reference and whose item equals the inspection item. The value written to `quality_inspection` is the inspection name when the inspection is not cancelled and removal was not requested, otherwise blank. When blanking (cancellation, discard or removal) only rows naming this inspection are changed. When writing, only rows that are blank or already name this inspection are changed. When an assigned row (`child_row_reference`) exists, only that row is changed; without one every matching row is changed.

**Conditions**

- The update needs a reference name.
- A batch filter applies only when the inspection has a `batch_no` and is not cancelled: with an assigned row the row must hold the batch or no batch ([E-STK-RCPT-DLV-034](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-034)); without one the row's own `batch_no` must equal it.

**Steps**

1. Choose the child table from the reference type.
2. Filter by parent and item, then by batch, by current link and by assigned row.
3. Write the link with one bulk update, without loading the parent document.
4. Stamp the parent with the inspection's modification time ([E-STK-RCPT-DLV-1053](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1053)).

**Edge cases**

- The update does not filter on the rows' document status, so rows of a submitted transaction are changed too.
- Removing the link of a draft inspection (deletion) still applies the batch filter.

**Porting notes**

- Because the bulk update bypasses the parent document, no validation of the parent runs.

**Evidence** [quality_inspection.py L326–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L326-L327) `QualityInspection.update_qc_reference`; [quality_inspection.py L340–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L340-L372) `QualityInspection.update_qc_reference`

**Tests cited** `TestQualityInspection.test_delete_quality_inspection_linked_with_stock_entry`, `TestQualityInspection.test_batch_qi_links_to_its_batch_row_or_row_without_batch`, `TestQualityInspection.test_second_qi_does_not_take_over_inspected_row`

---

<a id="e-stk-rcpt-dlv-044"></a>

### E-STK-RCPT-DLV-044 · Overall inspection decision

`state` · trigger `validate` · applies to Quality Inspection · confidence high

Each reading row not marked `manual_inspection` first gets its status from its formula when `formula_based_criteria` is set, otherwise from its acceptance values; a manual row keeps the status it has. Then, unless the inspection header is marked `manual_inspection`, the header status is set to Accepted and changed to Rejected at the first reading row whose status is Rejected. With a manual header the header status is left as entered.

**Conditions**

- The inspection has reading rows.

**Edge cases**

- A rejected reading only shows an alert; the save continues.
- A manual row with an empty status does not make the header Rejected.
- An inspection without any readings is not evaluated, so its status stays as entered.

**Evidence** [quality_inspection.py L388–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L388-L405) `QualityInspection.inspect_and_set_status`; [quality_inspection.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L86-L88) `QualityInspection.validate`

**Tests cited** `TestQualityInspection.test_qi_status`, `TestQualityInspection.test_job_card_qi_keeps_manually_rejected_reading`

---

<a id="e-stk-rcpt-dlv-045"></a>

### E-STK-RCPT-DLV-045 · Refuse newly typed unreadable readings

`validation` · trigger `validate` · applies to Quality Inspection · confidence high

Before statuses are derived, every reading row that is `numeric` and not marked `manual_inspection`, formula rows included, has `reading_1` to `reading_10` checked. Empty or blank entries are skipped, as is an entry whose text is identical to what the saved version of the same reading row holds in that slot. Every other entry must parse as a number in the current user's number format ([E-STK-RCPT-DLV-055](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-055)).

**Conditions**

- The inspection has reading rows.

**Refused when**

- The first entry that does not parse is refused, naming the row, the reading number, the value, the number format and the decimal separator to use.

**Edge cases**

- On a new inspection there is no saved version, so every filled entry is checked.
- Stored entries are never re-checked, although they are re-read for the decision ([E-STK-RCPT-DLV-1055](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1055)).

**Evidence** [quality_inspection.py L407–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L407-L446) `QualityInspection.validate_reading_number_format`; [quality_inspection.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L86-L88) `QualityInspection.validate`; [quality_inspection_reading.json L23–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L23-L34) `<module>`

**Tests cited** `TestQualityInspection.test_non_numeric_reading`, `TestQualityInspection.test_non_numeric_reading_in_formula_based_criteria`, `TestQualityInspection.test_manual_inspection_reading_is_not_number_checked`

---

<a id="e-stk-rcpt-dlv-046"></a>

### E-STK-RCPT-DLV-046 · Decision from acceptance values

`state` · trigger `validate` · applies to Quality Inspection · confidence high

For an automatic reading that is not formula based, a non-numeric row is Accepted when `reading_value` equals `value` exactly, an empty value on either side counting as empty text. A numeric row looks at `reading_1` to `reading_10`, skipping empty or blank entries, and is Accepted only if at least one entry is filled and every filled entry, parsed as in [E-STK-RCPT-DLV-055](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-055), lies between `min_value` and `max_value`, both limits included. Missing limits count as 0. Otherwise the row is Rejected.

**Edge cases**

- The text comparison is case and space sensitive, and two empty sides are Accepted.
- The mean is not used on this path and no rounding is applied.
- Evaluation stops at the first out-of-range entry.
- An entry that cannot be parsed counts as 0, which is accepted when the limits include 0.

**Formula**

accepted when `min_value` &lt;= reading &lt;= `max_value` for every filled reading, with at least one filled

**Evidence** [quality_inspection.py L448–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L448-L457) `QualityInspection.set_status_based_on_acceptance_values`; [quality_inspection.py L459–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L459-L473) `QualityInspection.min_max_criteria_passed`; [quality_inspection_reading.json L23–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L23-L34) `<module>`

**Tests cited** `TestQualityInspection.test_value_based_qi_readings`

---

<a id="e-stk-rcpt-dlv-047"></a>

### E-STK-RCPT-DLV-047 · Decision from acceptance formula

`state` · trigger `validate` · applies to Quality Inspection · confidence high

An automatic formula row must have an `acceptance_formula`. The formula is evaluated as a single restricted expression whose variables are those of [E-STK-RCPT-DLV-048](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-048); a truthy result makes the row Accepted and any other result Rejected. The evaluator normalises the text to Unicode form NFKC, refuses lambda and assignment expressions, removes all built-ins and adds only a small set of globals such as `int`, `float` and `round`.

**Refused when**

- A formula row with no formula is refused, naming the row.
- A formula that uses an unknown name is refused, naming the row and the name.
- Any other failure while evaluating, including a syntax error, is refused as an incorrect formula for that row.

**Edge cases**

- A formula of only spaces passes the presence test and then fails as incorrect.

**Porting notes**

- Do not evaluate user formulas with an unrestricted evaluator.

**Evidence** [quality_inspection.py L475–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L475-L500) `QualityInspection.set_status_based_on_acceptance_formula`; [safe_exec.py L139–152](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L139-L152) `safe_eval`; [safe_exec.py L186–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L186-L192) `_validate_safe_eval_syntax`; [safe_exec.py L1181–1185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L1181-L1185) `<module>`

**Tests cited** `TestQualityInspection.test_formula_based_qi_readings`

---

<a id="e-stk-rcpt-dlv-048"></a>

### E-STK-RCPT-DLV-048 · Formula variables

`calculation` · trigger `validate` · applies to Quality Inspection · confidence high

For a non-numeric row the formula sees only `reading_value`, unchanged. For a numeric row it sees `reading_1` to `reading_10` and `mean`. A reading that is absent is 0, and a present one is parsed as in [E-STK-RCPT-DLV-055](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-055), so blank or unreadable text is also 0. `mean` is the arithmetic mean of the parsed values of the non-blank entries only, or 0 when there are none, and it is not rounded. The minimum, maximum and acceptance value fields are not variables.

**Edge cases**

- An empty slot is 0 as a variable but does not lower the mean.

**Formula**

`mean` = (sum of parsed non-blank readings) / (number of non-blank readings), else 0

**Evidence** [quality_inspection.py L502–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L502-L517) `QualityInspection.get_formula_evaluation_data`; [quality_inspection.py L519–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L519-L531) `QualityInspection.calculate_mean`; [quality_inspection_reading.json L23–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L23-L34) `<module>`

**Tests cited** `TestQualityInspection.test_formula_based_qi_readings`

---

<a id="e-stk-rcpt-dlv-049"></a>

### E-STK-RCPT-DLV-049 · Item lookup guards and Job Card case

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.item_query` · applies to Quality Inspection · confidence high

The item picker returns an empty list unless the filters give both `reference_doctype` and a `reference_name` that is a text value. For a Job Card it looks the card up with the caller's permissions and returns an empty list when nothing is found. Otherwise it returns exactly one entry, the card's `finished_good` or else its `production_item`, with the item name, ignoring the search text, paging, inspection flags and any existing inspection.

**Edge cases**

- The Supplier Quotation Comparison report also points its item filter at this picker but passes `from` and `parent` instead of the two reference filters, so that filter always gets an empty list.

**Evidence** [quality_inspection.py L534–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L534-L550) `item_query`; [supplier_quotation_comparison.js L40–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/supplier_quotation_comparison/supplier_quotation_comparison.js#L40-L47) `<module>`; [__init__.py L1588–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1588-L1598) `validate_and_sanitize_search_inputs`

**Tests cited** `TestQualityInspection.test_item_query_for_job_card_respects_permissions`

---

<a id="e-stk-rcpt-dlv-050"></a>

### E-STK-RCPT-DLV-050 · Item candidates from purchase and sales documents

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.item_query` · applies to Quality Inspection · confidence high

For references other than Job Card and Stock Entry, the picker lists distinct item code and item name pairs from the reference's item rows, subject to the caller's permissions, where the document is not cancelled, the item code contains the search text and the row has no `quality_inspection`. Unless `inspection_type` is In Process, the item must also be one the caller can list with `inspection_required_before_purchase` set (for Incoming) or `inspection_required_before_delivery` set (for any other value, blank included). Results are ordered by item code and paged by the given start and page length.

**Conditions**

- The two reference filters of [E-STK-RCPT-DLV-049](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-049) are present.

**Edge cases**

- The Stock Settings option for inspecting after purchase or delivery is not consulted here.
- Draft and submitted references are both accepted.
- A missing search text is inserted into the pattern as the literal word None.

**Evidence** [quality_inspection.py L552–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L552-L563) `item_query`; [quality_inspection.py L600–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L600-L629) `item_query`; [__init__.py L1588–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1588-L1598) `validate_and_sanitize_search_inputs`; [quality_inspection.py L554–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L554-L556) `item_query`

---

<a id="e-stk-rcpt-dlv-051"></a>

### E-STK-RCPT-DLV-051 · Item candidates from a Stock Entry

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.item_query` · applies to Quality Inspection, Stock Entry · confidence high

For a Stock Entry the picker reads the purpose with the caller's permissions and, besides the common filters of [E-STK-RCPT-DLV-050](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-050) (not cancelled, matching text, no inspection), excludes every row that has a `secondary_item_type` or `valuation_type`. Manufacture lists only finished item rows. Material Receipt, Repack, Receive from Customer and Subcontracting Return list rows with a target warehouse. Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble list rows with a source warehouse whose target is empty or different. Any other purpose, or an unreadable entry, gives an empty list. Item inspection flags and `inspection_type` are not applied.

**Edge cases**

- The secondary-row exclusion applies for every purpose, although the transaction check exempts such rows only for Manufacture, Repack and Disassemble.
- Material Consumption for Manufacture is in neither list, so it gets no candidates.

**Evidence** [quality_inspection.py L552–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L552-L599) `item_query`; [quality_inspection.py L620–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L620-L637) `item_query`; [stock_controller.py L65–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L65-L85) `<module>`; [stock_controller.py L88–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L88-L88) `<module>`; [stock_controller.py L93–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L93-L97) `is_inspection_exempt_secondary_row`; [quality_inspection.py L600–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L600-L600) `item_query`

**Tests cited** `TestQualityInspection.test_item_query_for_stock_entry_respects_permissions`

---

<a id="e-stk-rcpt-dlv-052"></a>

### E-STK-RCPT-DLV-052 · Search inspections to link to a row

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.quality_inspection_query` · applies to Quality Inspection · confidence high

The inspection picker lists, with the caller's permissions, inspections that are not cancelled, whose name contains the search text, whose `item_code` equals the given item, and whose `reference_name` and `child_row_reference` are each either the given value or blank. A filter that is not given counts as blank. Paging uses the given start and page length; drafts and rejected inspections are included, and neither the reference type nor an ordering is specified.

**Edge cases**

- The Stock Entry form passes item, document name and row name. The Job Card form passes no row name, so only inspections with a blank row reference are offered there.

**Evidence** [quality_inspection.py L640–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L640-L655) `quality_inspection_query`; [stock_entry.js L211–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L211-L215) `<module>`; [job_card.js L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L204-L210) `<module>`; [__init__.py L1588–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1588-L1598) `validate_and_sanitize_search_inputs`

---

<a id="e-stk-rcpt-dlv-053"></a>

### E-STK-RCPT-DLV-053 · Create an inspection from a bill of materials

`integration` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.make_quality_inspection` · applies to Quality Inspection, BOM · confidence high

A new, unsaved Quality Inspection is built from a submitted BOM (or merged into the given target). Fields with the same name are copied when the source value is filled, and the BOM name goes to `bom_no` and its `item` to `item_code`. The mapping also lists `stock_uom` to `uom` and `stock_qty` to `qty`. Then `inspected_by` is set to the current user and the template is chosen as in [E-STK-RCPT-DLV-038](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-038), which fills the readings. No reference document or inspection type is set here.

**Refused when**

- A BOM that is not submitted cannot be mapped.
- The caller is refused without read access to the BOM, and, unless strict user permissions are applied, without create access on the target.

**Edge cases**

- The `uom` and `qty` mappings have no visible effect in this schema, which defines neither field on the inspection.

**Evidence** [quality_inspection.py L658–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L658-L678) `make_quality_inspection`; [quality_inspection.py L660–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L660-L662) `make_quality_inspection.postprocess`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L205–210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L210) `map_fields`; [quality_inspection.json L7–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L7-L42) `<module>`; [bom.js L678–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L678-L683) `<module>`

---

<a id="e-stk-rcpt-dlv-054"></a>

### E-STK-RCPT-DLV-054 · Number format and separators for readings

`defaulting` · trigger `validate` · applies to Quality Inspection · confidence high

The number format for readings is the current user's default `number_format`, which overlays the global default. A format that is not one of the framework's known formats is replaced by `#,###.##`. The decimal separator is the format's decimal separator, or a dot when the format has none. The grouping separator is the format's own, except that it is dropped when it equals the decimal separator.

**Edge cases**

- The format `#.###` has no decimal mark, so readings use a dot for decimals and no grouping.

**Evidence** [quality_inspection.py L681–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L681-L690) `get_reading_number_format`; [quality_inspection.py L693–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L693-L701) `get_reading_separators`; [defaults.py L109–120](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L109-L120) `get_defaults`; [number_format.py L3–14](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/number_format.py#L3-L14) `<module>`

**Tests cited** `TestQualityInspection.test_reading_number_format_prefers_the_user_over_the_system`

---

<a id="e-stk-rcpt-dlv-055"></a>

### E-STK-RCPT-DLV-055 · Parse a reading into a number

`calculation` · trigger `validate` · applies to Quality Inspection · confidence high

The text is trimmed and the part before the first decimal separator is examined. If that part contains the grouping separator, the leading group (ignoring a sign) must have 1 to 3 characters, the last group exactly 3 and each middle group 2 or 3, otherwise the text is not a number; then the grouping separator is removed from the whole text. The decimal separator is turned into a dot and the text is converted to a floating point number. A failed conversion or a result that is infinite or not a number gives no value, which the decision helpers treat as 0.

**Edge cases**

- A grouping separator that appears only after the decimal separator is not removed, so such text normally fails to convert.
- Whatever else the platform conversion accepts, such as exponent notation, is accepted.

**Evidence** [quality_inspection.py L704–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L704-L728) `parse_reading`; [quality_inspection.py L731–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L731-L738) `parse_float`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestQualityInspection.test_parse_reading_in_every_number_format`, `TestQualityInspection.test_reading_in_comma_decimal_number_format`, `TestQualityInspection.test_reading_in_space_grouped_number_format`

---

<a id="e-stk-rcpt-dlv-056"></a>

### E-STK-RCPT-DLV-056 · Inspection must belong to the document and item

`validation` · trigger `validate` · applies to Quality Inspection, Purchase Receipt, Purchase Invoice, Sales Invoice, Delivery Note, Subcontracting Receipt, Stock Entry, Job Card · confidence high

For a row that names an inspection, the inspection's `reference_type` and `reference_name` must be the document's type and name, and its `item_code` must equal the expected item, which is the item passed by the caller or else the row's item. A row without an inspection, or naming a record that does not exist, is skipped. The inspection's status, submission state, batch and row reference are not tested here. Job Card passes itself as the row and its produced item as the expected item.

**Refused when**

- An inspection belonging to another document is refused, naming the row and the required reference.
- An inspection for another item is refused, naming the row and the required item.

**Evidence** [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`; [stock_controller.py L2089–2092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2089-L2092) `StockController.validate_inspection`; [purchase_receipt.py L376–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L376-L380) `PurchaseReceipt.validate_items_quality_inspection`; [job_card.py L1141–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1141-L1143) `JobCard.validate_inspection`

**Tests cited** `TestQualityInspection.test_qi_of_another_document_or_item_is_refused`, `TestQualityInspection.test_qi_link_of_every_row_is_checked_when_qi_after_delivery_is_allowed`

---

<a id="e-stk-rcpt-dlv-057"></a>

### E-STK-RCPT-DLV-057 · Quality Inspection · form defaults, choices and cancel-all behaviour

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

A draft inspection without a company takes the user's default company on load. `reference_name` excludes cancelled documents and, when a company is set, is limited to it. `batch_no` offers batches of the inspected item, and `item_serial_no` serials of the item when one is set. When both `reference_type` and `reference_name` are set, `item_code` is searched with `item_query`, passing the inspection type. A cascading cancel from this form skips the referenced document type and Serial and Batch Bundle.

**Evidence** [quality_inspection.js L6–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.js#L6-L67) `<module>`

---

<a id="e-stk-rcpt-dlv-058"></a>

### E-STK-RCPT-DLV-058 · Quality Inspection · template and reading rows follow the item

`automation` · trigger `client` · applies to Quality Inspection · confidence high

Choosing an item while no `quality_inspection_template` is set calls `get_quality_inspection_template` and refreshes the template and readings. Selecting a template calls `get_item_specification_details` and refreshes the readings.

**Edge cases**

- An item change while a template is already set does not replace it.

**Evidence** [quality_inspection.js L69–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.js#L69-L92) `<module>`

---

<a id="e-stk-rcpt-dlv-059"></a>

### E-STK-RCPT-DLV-059 · Attachment format

`validation` · trigger `validate` · applies to Delivery Settings · confidence high

A blank `dispatch_attachment` is allowed. Otherwise the selected Print Format must belong to Delivery Note.

**Conditions**

- Otherwise the selected Print Format must belong to Delivery Note.

**Refused when**

- A missing or unrelated format requires a Delivery Note format.

**Edge cases**

- A blank `dispatch_attachment` is allowed.
- Otherwise the selected Print Format must belong to Delivery Note.

**Evidence** [delivery_settings.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L24-L25) `DeliverySettings.validate`; [delivery_settings.py L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L27-L36) `DeliverySettings.validate_dispatch_attachment`

---

<a id="e-stk-rcpt-dlv-060"></a>

### E-STK-RCPT-DLV-060 · Delivery Settings · attachment print format choices

`defaulting` · trigger `client` · applies to Delivery Settings · confidence high

The `dispatch_attachment` field offers only print formats whose `doc_type` is Delivery Note.

**Evidence** [delivery_settings.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.js#L4-L12) `<module>`

---

<a id="e-stk-rcpt-dlv-061"></a>

### E-STK-RCPT-DLV-061 · Route units

`defaulting` · trigger `called-by:DeliveryTrip.__init__` · applies to Delivery Trip · confidence high

Every time a Delivery Trip object is constructed, the system reads `default_distance_unit` from Global Defaults and uses Meter when it is empty. It then reads `value` of the UOM Conversion Factor record from Meter to that unit and keeps it as `uom_conversion_factor`. There is no fallback factor: when no record exists the factor stays empty, and the later multiplication of a distance by it in route processing fails.

**Settings**

- Global Defaults `default_distance_unit` determines trip and leg distance units. The schema declares no explicit default for `default_distance_unit`.

**Edge cases**

- The setup data includes a Meter to Meter record with value 1, so the default unit works on a site that kept that record.

**Evidence** [delivery_trip.py L42–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L42-L51) `DeliveryTrip.__init__`; [global_defaults.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L35-L40) `<module>`; [delivery_trip.py L261–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L261-L268) `DeliveryTrip.process_route`; [uom_conversion_data.json L2–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/data/uom_conversion_data.json#L2-L8) `<module>`

---

<a id="e-stk-rcpt-dlv-062"></a>

### E-STK-RCPT-DLV-062 · Mapped placeholders

`defaulting` · trigger `after_mapping` · applies to Delivery Trip · confidence high

Remove mapped stops only if every metadata field is falsy. Retain partially populated stops.

**Conditions**

- Remove mapped stops only if every metadata field is falsy.

**Steps**

1. Remove mapped stops only if every metadata field is falsy.
2. Retain partially populated stops.

**Evidence** [delivery_trip.py L57–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L57-L60) `DeliveryTrip.after_mapping`

**Tests cited** `TestDeliveryTrip.test_mapping_drops_placeholder_stop`, `TestDeliveryTrip.test_mapping_keeps_partially_filled_stop`

---

<a id="e-stk-rcpt-dlv-063"></a>

### E-STK-RCPT-DLV-063 · Trip gates

`validation` · trigger `validate` · applies to Delivery Trip · confidence high

When a Delivery Trip is submitted without a `driver`, it is refused. A submission then checks the driver's fitness and that no referenced Delivery Note is still a draft. Every run of validation (draft save and submit) then checks that the notes are not on another trip, fills missing stop address displays, and checks stop contacts, in that order.

**Conditions**

- The driver and draft-note checks run only when the action is submit.

**Refused when**

- Submitting without a driver requests one.

**Porting notes**

- The framework does not run `validate` when an already submitted document is updated (it runs only `before_update_after_submit`), so none of these checks is repeated on edits after submission.

**Evidence** [delivery_trip.py L62–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L62-L71) `DeliveryTrip.validate`; [document.py L1752–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1761) `Document.run_before_save_methods`

---

<a id="e-stk-rcpt-dlv-064"></a>

### E-STK-RCPT-DLV-064 · Stop address

`defaulting` · trigger `validate` · applies to Delivery Trip · confidence high

For a stop with address but no `customer_address` render the saved Address document into that display. Keep existing text.

**Conditions**

- For a stop with address but no `customer_address` render the saved Address document into that display.

**Steps**

1. For a stop with address but no `customer_address` render the saved Address document into that display.
2. Keep existing text.

**Edge cases**

- For a stop with address but no `customer_address` render the saved Address document into that display.

**Evidence** [delivery_trip.py L90–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L90-L93) `DeliveryTrip.validate_stop_addresses`

**Tests cited** `TestDeliveryTrip.test_stop_without_address_throws_mandatory_error`

---

<a id="e-stk-rcpt-dlv-065"></a>

### E-STK-RCPT-DLV-065 · Contact ownership

`validation` · trigger `validate` · applies to Delivery Trip · confidence high

Collect stops having both contact and customer. Fetch all Contact dynamic links for those contacts to Customer in one query and check each pair. Skip incomplete pairs.

**Conditions**

- Fetch all Contact dynamic links for those contacts to Customer in one query and check each pair.
- Skip incomplete pairs.

**Refused when**

- An unmatched contact identifies the row, customer and contact.

**Edge cases**

- Skip incomplete pairs.

**Evidence** [delivery_trip.py L95–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L95-L117) `DeliveryTrip.validate_stop_contacts`

**Tests cited** `TestDeliveryTrip.test_dispatch_mail_only_for_submitted_trips_and_own_contacts`

---

<a id="e-stk-rcpt-dlv-066"></a>

### E-STK-RCPT-DLV-066 · Driver fitness

`validation` · trigger `validate` · applies to Delivery Trip · confidence high

Submission requires Active driver status and either no expiry or expiry on or after the departure calendar date.

**Conditions**

- Submission requires Active driver status and either no expiry or expiry on or after the departure calendar date.

**Refused when**

- Inactive drivers cannot submit.
- An earlier expiry requires a licence valid at departure.

**Edge cases**

- Submission requires Active driver status and either no expiry or expiry on or after the departure calendar date.

**Evidence** [delivery_trip.py L119–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L119-L124) `DeliveryTrip.validate_driver`

**Tests cited** `TestDeliveryTrip.test_unfit_driver_cannot_submit`, `TestDeliveryTrip.test_license_valid_on_departure_date_can_submit`

---

<a id="e-stk-rcpt-dlv-067"></a>

### E-STK-RCPT-DLV-067 · Draft notes

`validation` · trigger `validate` · applies to Delivery Trip · confidence high

On submission query distinct nonblank stop note names for draft status only. Cancelled notes do not satisfy this test.

**Conditions**

- On submission query distinct nonblank stop note names for draft status only.

**Refused when**

- Any draft notes are listed for submission first.

**Evidence** [delivery_trip.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L126-L138) `DeliveryTrip.validate_delivery_note_not_draft`

**Tests cited** `TestDeliveryTrip.test_cancelled_delivery_note_does_not_block_its_draft_trip`

---

<a id="e-stk-rcpt-dlv-068"></a>

### E-STK-RCPT-DLV-068 · Company lock

`validation` · trigger `validate` · applies to Delivery Trip · confidence high

Lock all found notes by distinct nonblank stop references for update, skipping empty sets. Compare company only when the trip company is set.

**Conditions**

- Lock all found notes by distinct nonblank stop references for update, skipping empty sets.
- Compare company only when the trip company is set.

**Refused when**

- List all mismatched notes and require the trip company.

**Edge cases**

- Lock all found notes by distinct nonblank stop references for update, skipping empty sets.

**Evidence** [delivery_trip.py L140–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L140-L158) `DeliveryTrip.validate_delivery_notes_not_on_other_trips`

**Tests cited** `TestDeliveryTrip.test_delivery_note_of_another_company_is_refused`

---

<a id="e-stk-rcpt-dlv-069"></a>

### E-STK-RCPT-DLV-069 · Exclusive trips

`validation` · trigger `validate` · applies to Delivery Trip · confidence high

Collect other nonblank trip references, excluding this trip. Look up those below cancelled status and allow stale or cancelled links.

**Refused when**

- Notes on another active or draft trip are listed with that trip and rejected.

**Evidence** [delivery_trip.py L160–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L160-L173) `DeliveryTrip.validate_delivery_notes_not_on_other_trips`

**Tests cited** `TestDeliveryTrip.test_delivery_note_stays_on_one_trip`

---

<a id="e-stk-rcpt-dlv-070"></a>

### E-STK-RCPT-DLV-070 · Visit progress

`state` · trigger `on_discard, on_submit, on_update_after_submit, on_cancel` · applies to Delivery Trip · confidence high

On submit, on an update after submit, on cancellation and on discard of a Delivery Trip, the system writes `status` directly to the database from the document state: Draft for state 0, Scheduled for state 1 and Cancelled for state 2. For a submitted trip the status becomes Completed when every stop is `visited` (this also holds for an empty stop list), otherwise In Transit when at least one stop is visited, and otherwise stays Scheduled.

**Conditions**

- Submitted trips are Completed for all visited including an empty list, In Transit for some and Scheduled for none.

**Steps**

1. On submit, submitted edits, cancellation and discard persist status by document state.
2. Draft and cancelled map directly.
3. Submitted trips are Completed for all visited including an empty list, In Transit for some and Scheduled for none.

**Edge cases**

- An ordinary draft save does not call this routine.

**Evidence** [delivery_trip.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L53-L55) `DeliveryTrip.on_discard`; [delivery_trip.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L80-L81) `DeliveryTrip.on_submit`; [delivery_trip.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L83-L84) `DeliveryTrip.on_update_after_submit`; [delivery_trip.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L86-L88) `DeliveryTrip.on_cancel`; [delivery_trip.py L175–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L175-L185) `DeliveryTrip.update_status`

**Tests cited** `TestDeliveryTrip.test_delivery_trip_status_draft`, `TestDeliveryTrip.test_delivery_trip_status_scheduled`, `TestDeliveryTrip.test_delivery_trip_status_cancelled`, `TestDeliveryTrip.test_delivery_trip_status_in_transit`, `TestDeliveryTrip.test_delivery_trip_status_completed`

---

<a id="e-stk-rcpt-dlv-071"></a>

### E-STK-RCPT-DLV-071 · Removed stops

`state` · trigger `on_update` · applies to Delivery Trip · confidence high

After updating current notes, compare the previous nonempty note set against all current references. Release only removed names and do nothing without a previous snapshot.

**Conditions**

- After updating current notes, compare the previous nonempty note set against all current references.
- Release only removed names and do nothing without a previous snapshot.

**Steps**

1. After updating current notes, compare the previous nonempty note set against all current references.
2. Release only removed names and do nothing without a previous snapshot.

**Evidence** [delivery_trip.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L73-L75) `DeliveryTrip.on_update`; [delivery_trip.py L187–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L187-L195) `DeliveryTrip.release_removed_delivery_notes`

**Tests cited** `TestDeliveryTrip.test_removed_stop_releases_its_delivery_note`

---

<a id="e-stk-rcpt-dlv-072"></a>

### E-STK-RCPT-DLV-072 · Synchronize trip transport

`state` · trigger `on_update, on_discard, on_trash, on_cancel` · applies to Delivery Trip · confidence high

After a Delivery Trip is saved, the system links the Delivery Notes named on its stops to the trip; on discard, deletion or cancellation it releases them. It works on the names passed by the caller, or else the distinct nonblank `delivery_note` values of the stops, and does nothing when there are none. The trip's transport values are `driver`, `driver_name`, `vehicle_no` (from `vehicle`), `lr_no` (the trip name) and `lr_date` (the date of `departure_time`, or empty); the values of the trip before this save are also used for matching when available. Each found note is read by name, the new values are written directly to the note's database row only when something changes, and the user is then shown links to the notes that were updated.

**Conditions**

- The set of note names must not be empty.

**Steps**

1. Collect the current transport values and, when a previous version of the trip exists, the previous ones.
2. Read `delivery_trip` and the five transport fields of every named Delivery Note.
3. Compute the changes with the link rule or the release rule, write them when not empty, and remember the note for the message.

**Edge cases**

- The note query has no document status filter, so draft and cancelled Delivery Notes are written as well.
- The write goes straight to the database, so Delivery Note validation and hooks do not run.

**Evidence** [delivery_trip.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L53-L55) `DeliveryTrip.on_discard`; [delivery_trip.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L73-L75) `DeliveryTrip.on_update`; [delivery_trip.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L77-L78) `DeliveryTrip.on_trash`; [delivery_trip.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L86-L88) `DeliveryTrip.on_cancel`; [delivery_trip.py L197–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L197-L219) `DeliveryTrip.update_delivery_notes`; [delivery_trip.py L221–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L221-L228) `DeliveryTrip.get_delivery_note_values`

**Tests cited** `TestDeliveryTrip.test_trip_keeps_the_delivery_note_transport_details`

---

<a id="e-stk-rcpt-dlv-073"></a>

### E-STK-RCPT-DLV-073 · Link transport fields

`state` · trigger `called-by:update_delivery_notes` · applies to Delivery Trip · confidence high

When linking a Delivery Note to a trip, the system sets `delivery_trip` to the trip name if it differs, even when the note pointed to some other trip. For each of the trip's current transport values that differs from the note's value, it overwrites the note only when the note's value is empty or equals, compared as text, the current or previous trip value of that field.

**Conditions**

- Copy each differing current transport value only over an empty value or one matching a current or prior trip value by string comparison.

**Steps**

1. Assign a different trip reference.
2. Copy each differing current transport value only over an empty value or one matching a current or prior trip value by string comparison.

**Edge cases**

- Copy each differing current transport value only over an empty value or one matching a current or prior trip value by string comparison.
- A value typed on the note that matches neither trip version is kept.
- When the trip's value was cleared, a note that still holds the previous trip value is overwritten with the empty value.

**Evidence** [delivery_trip.py L394–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L394-L395) `is_trip_value`; [delivery_trip.py L398–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L398-L404) `link_delivery_note`

**Tests cited** `TestDeliveryTrip.test_trip_keeps_the_delivery_note_transport_details`

---

<a id="e-stk-rcpt-dlv-074"></a>

### E-STK-RCPT-DLV-074 · Release transport fields

`state` · trigger `called-by:update_delivery_notes` · applies to Delivery Trip · confidence high

Leave notes belonging to another trip untouched. Otherwise clear the trip link and only populated transport fields matching a current or previous trip value as strings.

**Conditions**

- Otherwise clear the trip link and only populated transport fields matching a current or previous trip value as strings.

**Steps**

1. Leave notes belonging to another trip untouched.
2. Otherwise clear the trip link and only populated transport fields matching a current or previous trip value as strings.

**Edge cases**

- Otherwise clear the trip link and only populated transport fields matching a current or previous trip value as strings.

**Evidence** [delivery_trip.py L394–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L394-L395) `is_trip_value`; [delivery_trip.py L407–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L407-L416) `release_delivery_note`

**Tests cited** `TestDeliveryTrip.test_removed_stop_releases_its_delivery_note`, `TestDeliveryTrip.test_trip_keeps_the_delivery_note_transport_details`

---

<a id="e-stk-rcpt-dlv-075"></a>

### E-STK-RCPT-DLV-075 · Route partition

`calculation` · trigger `called-by:process_route` · applies to Delivery Trip · confidence high

Start at the rendered driver address and append customer addresses in sequence. Only during optimization close a segment at each lock and start the next there. Append home and emit the final segment only when it has another point. Split each address on HTML breaks and join at most three blocks with comma and space, leaving missing addresses null.

**Conditions**

- Only during optimization close a segment at each lock and start the next there.
- Append home and emit the final segment only when it has another point.
- Split each address on HTML breaks and join at most three blocks with comma and space, leaving missing addresses null.

**Steps**

1. Start at the rendered driver address and append customer addresses in sequence.
2. Only during optimization close a segment at each lock and start the next there.
3. Append home and emit the final segment only when it has another point.
4. Split each address on HTML breaks and join at most three blocks with comma and space, leaving missing addresses null.

**Refused when**

- Missing driver address blocks arrival calculation.

**Edge cases**

- Split each address on HTML breaks and join at most three blocks with comma and space, leaving missing addresses null.
- Without optimization the `locked` flag is ignored and all stops form one route from home to home.
- With no stops the route list is empty.

**Evidence** [delivery_trip.py L290–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L290-L326) `DeliveryTrip.form_route_list`; [delivery_trip.py L522–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L522-L539) `sanitize_address`

**Tests cited** `TestDeliveryTrip.test_unoptimized_route_list_without_locks`, `TestDeliveryTrip.test_unoptimized_route_list_with_locks`, `TestDeliveryTrip.test_optimized_route_list_without_locks`, `TestDeliveryTrip.test_optimized_route_list_with_locks`

---

<a id="e-stk-rcpt-dlv-076"></a>

### E-STK-RCPT-DLV-076 · Directions service

`integration` · trigger `called-by:process_route` · applies to Delivery Trip · confidence high

Create a Google Maps client with the configured key. Request first to last address through intermediate waypoints with requested optimization and no departure parameter. Return only the first route or false.

**Conditions**

- Create a Google Maps client with the configured key.
- Request first to last address through intermediate waypoints with requested optimization and no departure parameter.
- Return only the first route or false.

**Steps**

1. Create a Google Maps client with the configured key.
2. Request first to last address through intermediate waypoints with requested optimization and no departure parameter.
3. Return only the first route or false.

**Settings**

- Google Settings `api_key` enables directions. The schema declares no explicit default for `api_key`.

**Refused when**

- Missing key requests Google configuration.
- Client initialization failures propagate their exception.
- API failures expose the service error.
- Other request failures log details and direct users to the log.

**Edge cases**

- Request first to last address through intermediate waypoints with requested optimization and no departure parameter.

**Evidence** [delivery_trip.py L350–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L350-L391) `DeliveryTrip.get_directions`; [google_settings.json L39–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/integrations/doctype/google_settings/google_settings.json#L39-L44) `<module>`

**Tests cited** `TestDeliveryTrip.test_route_transport_error_hides_the_google_maps_key`, `TestDeliveryTrip.test_route_api_error_shows_the_google_maps_status`

---

<a id="e-stk-rcpt-dlv-077"></a>

### E-STK-RCPT-DLV-077 · Waypoint order

`automation` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.DeliveryTrip.process_route` · applies to Delivery Trip · confidence high

Process segments in order with one running stop offset. When optimizing with more than one returned waypoint, reorder just that slice by relative zero-based positions and rewrite one-based indices. Omit the final home leg from stop estimates unless optimizing with a locked final stop.

**Conditions**

- Process segments in order with one running stop offset.
- When optimizing with more than one returned waypoint, reorder just that slice by relative zero-based positions and rewrite one-based indices.
- Omit the final home leg from stop estimates unless optimizing with a locked final stop.

**Steps**

1. Process segments in order with one running stop offset.
2. When optimizing with more than one returned waypoint, reorder just that slice by relative zero-based positions and rewrite one-based indices.
3. Omit the final home leg from stop estimates unless optimizing with a locked final stop.

**Edge cases**

- When optimizing with more than one returned waypoint, reorder just that slice by relative zero-based positions and rewrite one-based indices.

**Evidence** [delivery_trip.py L231–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L231-L259) `DeliveryTrip.process_route`; [delivery_trip.py L328–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L328-L348) `DeliveryTrip.rearrange_stops`

**Tests cited** `TestDeliveryTrip.test_route_with_locks_estimates_every_stop`

---

<a id="e-stk-rcpt-dlv-078"></a>

### E-STK-RCPT-DLV-078 · Arrival estimates

`calculation` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.DeliveryTrip.process_route` · applies to Delivery Trip · confidence high

Starting at trip departure, take end coordinates in returned value order. Write distance in default units from metres times conversion factor. Add duration seconds for arrival then integer `stop_delay` minutes for next departure. Missing distance or duration contributes zero. The current stop receives the calculated arrival and the distance unit. A missing coordinate pair has no explicit fallback.

**Settings**

- Delivery Settings `stop_delay` adds minutes after each stop. The schema declares no explicit default for `stop_delay`.

**Edge cases**

- Missing distance or duration contributes zero.
- A missing coordinate pair has no explicit fallback.
- The latitude and longitude are taken by unpacking the values of `end_location`, so a leg without that entry makes the routine fail.
- The converted distance is not rounded.

**Formula**

arrival = previous departure + leg duration

**Evidence** [delivery_trip.py L231–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L231-L244) `DeliveryTrip.process_route`; [delivery_trip.py L261–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L261-L275) `DeliveryTrip.process_route`; [delivery_settings.json L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L45-L51) `<module>`

**Tests cited** `TestDeliveryTrip.test_route_with_locks_estimates_every_stop`

---

<a id="e-stk-rcpt-dlv-079"></a>

### E-STK-RCPT-DLV-079 · Route total

`calculation` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.DeliveryTrip.process_route` · applies to Delivery Trip · confidence high

The trip's total distance is the sum, in metres, of every leg of every segment that returned directions, including the final leg back home, multiplied by the unit factor without rounding. For a segment with no directions the running stop position advances by the segment's point count minus one, and no time or distance is added. The unit and `total_distance` are written only if at least one segment returned directions. The trip is then always saved, which runs the normal save rules of its current state.

**Conditions**

- For missing directions advance by point count minus one without adding time or distance.
- If any segment returned directions store converted total and unit.

**Steps**

1. Sum all returned leg metres including home across successful segments.
2. For missing directions advance by point count minus one without adding time or distance.
3. If any segment returned directions store converted total and unit.
4. Always save.

**Edge cases**

- For missing directions advance by point count minus one without adding time or distance.

**Porting notes**

- On a draft trip the save runs validation and the Delivery Note linking; on a submitted trip it is an update after submit, which recomputes the status but does not call `on_update`, so the notes are not relinked.

**Formula**

`total_distance` = total metres × `uom_conversion_factor`

**Evidence** [delivery_trip.py L231–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L231-L249) `DeliveryTrip.process_route`; [delivery_trip.py L277–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L277-L288) `DeliveryTrip.process_route`; [delivery_trip.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L73-L75) `DeliveryTrip.on_update`; [delivery_trip.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L83-L84) `DeliveryTrip.on_update_after_submit`; [delivery_trip.py L62–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L62-L71) `DeliveryTrip.validate`

**Tests cited** `TestDeliveryTrip.test_route_with_locks_adds_up_the_total_distance`

---

<a id="e-stk-rcpt-dlv-080"></a>

### E-STK-RCPT-DLV-080 · Customer defaults

`permission` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.get_contact_and_address` · applies to Delivery Trip · confidence high

The caller must have `select` permission on the given Customer. The system then reads, with two separate unordered queries, the Dynamic Links of type Contact and Address for that customer. For contacts it returns under `contact_person` the first one flagged `is_primary_contact`, else the first row; for addresses it returns under `shipping_address` the first flagged `is_shipping_address`, else the first row. Each returned value is a record holding the `parent` name and the flag, not a bare name, and a key is omitted when the customer has no such link.

**Refused when**

- Denied customer selection blocks defaults.

**Edge cases**

- Return first flagged parent or first result for each, omitting empty results.
- No check of the Contact or Address permission or of disabled records is made.

**Evidence** [delivery_trip.py L420–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L420-L429) `get_contact_and_address`; [delivery_trip.py L432–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L432-L455) `get_default_contact`; [delivery_trip.py L458–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L458-L481) `get_default_address`

**Tests cited** `TestDeliveryTrip.test_delivery_roles_can_use_the_trip_form`

---

<a id="e-stk-rcpt-dlv-081"></a>

### E-STK-RCPT-DLV-081 · Stop contact display

`permission` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.get_contact_display` · applies to Delivery Trip · confidence high

Allow Contact read or require both trip read and selection rights on at least one dynamically linked Customer. Return bold first and last names followed by phone and mobile on separate lines, blanking missing last name or numbers.

**Conditions**

- Allow Contact read or require both trip read and selection rights on at least one dynamically linked Customer.

**Refused when**

- Without either access path deny contact display.

**Edge cases**

- Return bold first and last names followed by phone and mobile on separate lines, blanking missing last name or numbers.
- An empty `first_name` is not blanked and appears as the text of an empty database value in the display.

**Evidence** [delivery_trip.py L485–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L485-L500) `get_contact_display`; [delivery_trip.py L503–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L503-L519) `check_contact_customer_permission`

**Tests cited** `TestDeliveryTrip.test_contact_display_needs_delivery_trip_access`

---

<a id="e-stk-rcpt-dlv-082"></a>

### E-STK-RCPT-DLV-082 · Dispatch prerequisites

`permission` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.notify_customers` · applies to Delivery Trip · confidence high

Accept POST only. Load and permission-check the trip, require submission, then check read access on every distinct nonempty stop note before fetching the configured template.

**Conditions**

- Accept POST only.
- Load and permission-check the trip, require submission, then check read access on every distinct nonempty stop note before fetching the configured template.

**Settings**

- Delivery Settings `dispatch_template` chooses the email template. The schema declares no explicit default for `dispatch_template`.

**Refused when**

- Missing trip or note access prevents dispatch.
- A nonsubmitted trip cannot send notifications.
- Missing dispatch template requests configuration.

**Evidence** [delivery_trip.py L542–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L542-L555) `<module>`; [delivery_trip.py L543–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L543-L555) `notify_customers`; [delivery_settings.json L21–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L21-L26) `<module>`

**Tests cited** `TestDeliveryTrip.test_dispatch_mail_needs_delivery_note_access`, `TestDeliveryTrip.test_dispatch_mail_needs_access_to_every_delivery_note`, `TestDeliveryTrip.test_dispatch_mail_only_for_submitted_trips_and_own_contacts`

---

<a id="e-stk-rcpt-dlv-083"></a>

### E-STK-RCPT-DLV-083 · Dispatch recipients

`automation` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.notify_customers` · applies to Delivery Trip · confidence high

Notification builds one template context from the whole trip and, when a driver is set, the driver's `cell_number`, and reuses it for every stop. For each stop it reads the contact's names and `email_id`, resets `items` to the submitted item rows of the stop's Delivery Note (empty without a note or for an unsubmitted one), and, only when the contact has an email, merges the stop's fields and then the contact's fields into the context, renders subject and body, queues the mail with the attachments, and records the address in `email_sent_to` on the stop. If any mail was queued, the recipients are shown and `email_notification_sent` is set on the trip; otherwise a notice says that no contact has an email.

**Refused when**

- A stop without a usable email is skipped silently; when no stop has one, the user is told that no contact with an email was found and nothing is marked.

**Edge cases**

- Stop fields overwrite trip fields of the same name in the context (for example `name`).
- Addresses are not deduplicated, and earlier sending does not block sending again.
- A stop without a contact yields no contact record and gets no mail.

**Evidence** [delivery_trip.py L543–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L543-L545) `notify_customers`; [delivery_trip.py L556–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L556-L594) `notify_customers`; [database.py L687–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L729) `Database.get_values`

**Tests cited** `TestDeliveryTrip.test_delivery_trip_notify_customers`, `TestDeliveryTrip.test_dispatch_mail_renders_the_html_template`

---

<a id="e-stk-rcpt-dlv-084"></a>

### E-STK-RCPT-DLV-084 · Dispatch enclosure

`defaulting` · trigger `called-by:notify_customers` · applies to Delivery Trip · confidence high

Attach one print of the stop note using `dispatch_attachment` only with `send_with_attachment` and a note. Return an empty list otherwise.

**Conditions**

- Attach one print of the stop note using `dispatch_attachment` only with `send_with_attachment` and a note.
- Return an empty list otherwise.

**Steps**

1. Attach one print of the stop note using `dispatch_attachment` only with `send_with_attachment` and a note.
2. Return an empty list otherwise.

**Settings**

- Delivery Settings `send_with_attachment` enables the print and `dispatch_attachment` selects its format. The schema defaults `send_with_attachment` to disabled. The schema declares no explicit default for `dispatch_attachment`.

**Edge cases**

- Return an empty list otherwise.
- An empty `dispatch_attachment` is passed to the print routine as no specific format.
- A stop without a Delivery Note gets no attachment even when the setting is on.

**Evidence** [delivery_trip.py L597–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L597-L612) `get_attachments`; [delivery_settings.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L35-L40) `<module>`; [delivery_settings.json L27–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L27-L34) `<module>`

**Tests cited** `TestDeliveryTrip.test_delivery_trip_notify_customers`

---

<a id="e-stk-rcpt-dlv-085"></a>

### E-STK-RCPT-DLV-085 · Driver email

`permission` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.get_driver_email` · applies to Delivery Trip · confidence high

Require driver select access. Return driver user first, otherwise if a linked employee is readable use `company_email` then `prefered_email`. Without employee access retain the empty result.

**Conditions**

- Require driver select access.
- Return driver user first, otherwise if a linked employee is readable use `company_email` then `prefered_email`.
- Without employee access retain the empty result.

**Refused when**

- Driver selection denial prevents lookup.

**Edge cases**

- Return driver user first, otherwise if a linked employee is readable use `company_email` then `prefered_email`.
- Without employee access retain the empty result.

**Evidence** [delivery_trip.py L616–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L616-L630) `get_driver_email`

**Tests cited** `TestDeliveryTrip.test_driver_email_respects_employee_access`

---

<a id="e-stk-rcpt-dlv-086"></a>

### E-STK-RCPT-DLV-086 · Delivery Trip · choices, stop colouring and list indicator

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

`driver` offers only drivers with status Active. A stop's `address` and `contact` are limited to records linked to the stop's customer when it has one, and unfiltered otherwise. Visited stops show the customer in green and others in orange. In the list, Cancelled and Draft are red, In Transit and Scheduled orange, and Completed green.

**Evidence** [delivery_trip.js L5–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L5-L41) `<module>`; [delivery_trip_list.js L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip_list.js#L1-L12) `<module>`

---

<a id="e-stk-rcpt-dlv-087"></a>

### E-STK-RCPT-DLV-087 · Delivery Trip · driver email and route commands

`automation` · trigger `client` · applies to Delivery Trip · confidence high

Choosing a driver fills `driver_email` from `get_driver_email`. Calculate Arrival Time calls `process_route` with `optimize` false and Optimize Route calls it with true; both reload the trip when the call returns.

**Refused when**

- Either route command is refused when `driver_address` is empty.

**Evidence** [delivery_trip.js L91–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L91-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-088"></a>

### E-STK-RCPT-DLV-088 · Delivery Trip · notify customers by email

`automation` · trigger `client` · applies to Delivery Trip · confidence high

A submitted trip with at least one stop offers Notify Customers via Email. The form first warns once for every stop without a `delivery_note`, then asks for confirmation and calls `notify_customers` for the trip. When the call succeeds it ticks `email_notification_sent` on the form, whatever was actually sent.

**Edge cases**

- The missing-note warning does not stop the user from confirming.

**Evidence** [delivery_trip.js L46–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L46-L50) `<module>`; [delivery_trip.js L144–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L144-L170) `<module>`

---

<a id="e-stk-rcpt-dlv-089"></a>

### E-STK-RCPT-DLV-089 · Delivery Trip · stop address and contact follow the customer

`defaulting` · trigger `client` · applies to Delivery Stop · confidence high

Choosing a customer on a stop sets `address` to the parent of the returned `shipping_address` and `contact` to the parent of the returned `contact_person`, clearing whichever is missing, or both when nothing is returned. Choosing an address writes its display as plain text into `customer_address`; choosing a contact writes the returned display into `customer_contact`. Emptying the address or contact empties the matching display, while emptying the customer changes nothing.

**Evidence** [delivery_trip.js L173–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L173-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-090"></a>

### E-STK-RCPT-DLV-090 · Packed progress

`state` · trigger `on_submit` · applies to Packing Slip · confidence high

When a Packing Slip is submitted or cancelled, `packed_qty` is recomputed on every Delivery Note Item row named by a slip row's `dn_detail` and every Packed Item row named by `pi_detail`. The new value is the sum of `qty` over all Packing Slip Item rows for that reference that are submitted, including the slip being submitted and excluding the slip being cancelled, with 0 when there are none. It is written directly to the row, without rounding, together with the modification stamp. The generic over-limit check that follows the update looks only at submitted target rows, so it does not catch over-packing against a draft Delivery Note; the slip's own validation ([E-STK-RCPT-DLV-098](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-098)) does that.

**Edge cases**

- A slip row without the matching reference is skipped for that target table.

**Evidence** [packing_slip.py L36–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L36-L57) `PackingSlip.__init__`; [packing_slip.py L72–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L72-L73) `PackingSlip.on_submit`; [packing_slip.py L86–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L86-L87) `PackingSlip.on_cancel`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`; [status_updater.py L639–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L639-L646) `StatusUpdater.update_qty`; [status_updater.py L687–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L726) `StatusUpdater._update_children`; [status_updater.py L454–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L454-L457) `StatusUpdater.fetch_items_with_pending_qty`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-091"></a>

### E-STK-RCPT-DLV-091 · Slip cancellation

`validation` · trigger `before_cancel` · applies to Packing Slip · confidence high

Unless `cancelled_by_delivery_note` is set, check the linked note’s integer document status before cancellation.

**Conditions**

- Unless `cancelled_by_delivery_note` is set, check the linked note’s integer document status before cancellation.

**Refused when**

- A submitted note bars independent slip cancellation.

**Evidence** [packing_slip.py L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L75-L84) `PackingSlip.before_cancel`

**Tests cited** `TestPackingSlipReferences.test_slip_cannot_be_cancelled_after_delivery_note_submit`

---

<a id="e-stk-rcpt-dlv-092"></a>

### E-STK-RCPT-DLV-092 · Packing validation order

`validation` · trigger `validate` · applies to Packing Slip · confidence high

Check note, cases and items before checking stock units against quantities and weight units against net weights. For each set reject disabled nonblank units, then for whole-number units compare each truthy quantity rounded at field precision to its integer truncation. Only afterwards fill defaults and total weights.

**Conditions**

- Check note, cases and items before checking stock units against quantities and weight units against net weights.
- For each set reject disabled nonblank units, then for whole-number units compare each truthy quantity rounded at field precision to its integer truncation.
- Only afterwards fill defaults and total weights.

**Settings**

- UOM `must_be_whole_number` forbids fractions. The schema defaults `must_be_whole_number` to disabled.

**Refused when**

- Disabled units are listed and refused.
- Fractional values identify the row and whole-unit requirement.

**Evidence** [packing_slip.py L59–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L59-L70) `PackingSlip.validate`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`; [uom.json L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L33-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-093"></a>

### E-STK-RCPT-DLV-093 · Draft source

`validation` · trigger `validate` · applies to Packing Slip · confidence high

The linked note’s integer document status must be zero when validating a slip.

**Conditions**

- The linked note’s integer document status must be zero when validating a slip.

**Refused when**

- Any other status requires a draft note.

**Edge cases**

- The linked note’s integer document status must be zero when validating a slip.

**Evidence** [packing_slip.py L89–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L89-L95) `PackingSlip.validate_delivery_note`

---

<a id="e-stk-rcpt-dlv-094"></a>

### E-STK-RCPT-DLV-094 · Case endpoints

`defaulting` · trigger `validate` · applies to Packing Slip · confidence high

On every validation of a Packing Slip the start case number `from_case_no`, converted to an integer, must be greater than zero. If the end number `to_case_no` is empty or zero, the start number is copied into it and no overlap search runs during that validation. Otherwise the end number, converted to an integer, must not be less than the integer start number; equality is allowed.

**Conditions**

- Runs on every validation, before any missing value is defaulted by the slip.

**Refused when**

- The start case number is empty, zero or negative: the user is told a positive package number is required.
- A populated end case number is lower than the start case number: the user is told the end cannot precede the start.

**Edge cases**

- Because the copied end number stays on the document, the next validation (a later save, or the save that submits) finds it populated and runs the overlap search of [E-STK-RCPT-DLV-095](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-095).
- A slip that is submitted in its first and only validation with an empty end number is never checked for overlap.

**Evidence** [packing_slip.py L97–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L97-L105) `PackingSlip.validate_case_nos`

**Tests cited** `TestPackingSlipValidation.test_from_package_no_must_be_positive`, `TestPackingSlipValidation.test_to_package_no_cannot_be_less_than_from`, `TestPackingSlipValidation.test_to_package_no_defaults_to_from`

---

<a id="e-stk-rcpt-dlv-095"></a>

### E-STK-RCPT-DLV-095 · Inclusive case overlap

`validation` · trigger `validate` · applies to Packing Slip · confidence high

When the start case number is positive, the end number is already populated and it is not lower than the start, validation searches submitted Packing Slips (`docstatus` 1) of the same delivery note. A slip conflicts when its start lies inside the new range, its end lies inside the new range (both inclusive), or its own range contains the new start. On any conflict the operation is refused, and the message suggests one more than the highest end number among submitted slips of that note (1 when there is none).

**Conditions**

- The end case number was populated before this validation (see [E-STK-RCPT-DLV-094](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-094)).

**Refused when**

- Any overlapping submitted slip on the same delivery note: the user is told the package numbers are in use and from which number to continue.

**Porting notes**

- Only submitted slips are searched and no rows are locked, so two drafts or two concurrent submissions can claim the same case numbers.

**Evidence** [packing_slip.py L106–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L106-L129) `PackingSlip.validate_case_nos`; [packing_slip.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L216-L228) `PackingSlip.get_recommended_case_no`

---

<a id="e-stk-rcpt-dlv-096"></a>

### E-STK-RCPT-DLV-096 · Slip item identity

`validation` · trigger `validate` · applies to Packing Slip · confidence high

Every Packing Slip row is checked in table order. Its quantity `qty` must be greater than zero and it must carry a source reference: `dn_detail` (a Delivery Note Item) or `pi_detail` (a Packed Item). `dn_detail` is used when both are present. The referenced row is read by name only if it is still a draft (`docstatus` 0); it must exist, its parent must be this slip's delivery note and its item code must equal the slip row's. These identity checks run before the capacity check of [E-STK-RCPT-DLV-097](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-097) for the same row, and all rows pass before the grouped total of [E-STK-RCPT-DLV-098](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-098).

**Refused when**

- A row quantity is zero or negative: the user is told it must be greater than zero.
- A row has neither source reference: the user is told one of the two is mandatory.
- The referenced row is missing or no longer a draft, belongs to another delivery note or has another item: the user is asked for a valid reference.

**Edge cases**

- If a row carries both references only the `dn_detail` row is checked, but the progress configuration of [E-STK-RCPT-DLV-090](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-090) joins on both fields, so both source rows would receive the packed quantity.

**Evidence** [packing_slip.py L131–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L131-L149) `PackingSlip.validate_items`; [packing_slip.py L166–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L166-L172) `PackingSlip.get_reference_row`; [packing_slip.py L174–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L174-L180) `PackingSlip.validate_reference_row`; [packing_slip.py L36–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L36-L57) `PackingSlip.__init__`

**Tests cited** `TestPackingSlipValidation.test_item_qty_must_be_greater_than_zero`, `TestPackingSlipValidation.test_item_requires_a_source_reference`, `TestPackingSlipReferences.test_row_must_belong_to_slip_delivery_note_and_item`

---

<a id="e-stk-rcpt-dlv-097"></a>

### E-STK-RCPT-DLV-097 · Line capacity

`validation` · trigger `validate` · applies to Packing Slip · confidence high

Compare each slip quantity against numeric source quantity less numeric quantity packed. Exact exhaustion by this row is allowed.

**Refused when**

- No remaining quantity reports an already packed item.
- A larger request identifies the row and maximum.

**Evidence** [packing_slip.py L146–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L146-L149) `PackingSlip.validate_items`; [packing_slip.py L182–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L182-L194) `PackingSlip.validate_remaining_qty`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-098"></a>

### E-STK-RCPT-DLV-098 · Cumulative packing limit

`validation` · trigger `validate` · applies to Packing Slip · confidence high

Accumulate numeric quantities in row order keyed by `dn_detail` or fallback `pi_detail`. Compare each running total to source quantity less packed quantity.

**Refused when**

- An excess identifies the crossing row, item and remaining limit.

**Edge cases**

- Accumulate numeric quantities in row order keyed by `dn_detail` or fallback `pi_detail`.

**Evidence** [packing_slip.py L151–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L151-L164) `PackingSlip.validate_total_qty_per_reference`

**Tests cited** `TestPackingSlipReferences.test_rows_for_same_reference_are_checked_together`

---

<a id="e-stk-rcpt-dlv-099"></a>

### E-STK-RCPT-DLV-099 · Slip defaults

`defaulting` · trigger `validate` · applies to Packing Slip · confidence high

After all checks, a slip without a start case number takes one more than the highest end number of submitted slips of the same delivery note. Then, for every row, the Item's `weight_per_unit` and `weight_uom` are read. If the Item has a unit weight and the row's `net_weight` is empty or zero, `net_weight` becomes unit weight times the `conversion_factor` of the referenced Delivery Note Item, without rounding; the factor is 1 for a row without `dn_detail` or with a missing or zero factor. If the Item has a weight unit and the row has none, the row takes the Item's unit.

**Conditions**

- Each field is filled only when it is empty or zero; entered values are kept.

**Edge cases**

- During server validation an empty start number has already been refused ([E-STK-RCPT-DLV-094](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-094)), so this case number default only takes effect where `set_missing_values` is called on its own, as when a slip is mapped from a delivery note ([E-STK-RCPT-DLV-247](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-247)).
- Weights filled here are set after the whole-unit checks of [E-STK-RCPT-DLV-092](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-092), so they are not checked until the next validation.

**Evidence** [packing_slip.py L196–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L196-L208) `PackingSlip.set_missing_values`; [packing_slip.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L210-L214) `PackingSlip.get_conversion_factor`; [packing_slip.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L216-L228) `PackingSlip.get_recommended_case_no`

**Tests cited** `TestPackingSlipReferences.test_net_weight_uses_uom_conversion`

---

<a id="e-stk-rcpt-dlv-100"></a>

### E-STK-RCPT-DLV-100 · Package mass

`calculation` · trigger `validate` · applies to Packing Slip · confidence high

Both header weight units, `net_weight_uom` and `gross_weight_uom`, are overwritten with the first row's `weight_uom` (empty when there are no rows), replacing anything entered on the header. Every row's unit must equal it. The package net weight `net_weight_pkg` is the sum over rows of numeric `net_weight` times numeric `qty`, rounded once to 2 decimals with the language's built-in rounding. Only when the gross weight `gross_weight_pkg` is empty or zero does it take the net weight.

**Refused when**

- A row's weight unit differs from the first row's: the user is told all net weights must use the same unit.

**Edge cases**

- A gross weight already filled by an earlier save is not recalculated when rows or weights change later.
- A row with an empty unit beside a first row with a unit is refused.

**Formula**

`net_weight_pkg` = round(sum of `net_weight` x `qty`, 2)

**Evidence** [packing_slip.py L230–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L230-L248) `PackingSlip.calculate_net_total_pkg`

**Tests cited** `TestPackingSlipReferences.test_net_weight_uses_uom_conversion`

---

<a id="e-stk-rcpt-dlv-1000"></a>

### E-STK-RCPT-DLV-1000 · Internal receipt allowance

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Only on submitted nonreturn internal supplier transfers with transfer quantities, add the current accepted quantities to rows of other submitted receipts with the same delivery reference. Key by packed reference preferentially, otherwise delivery detail, and item code. Iterate only dispatched keys and round received amounts at receipt line quantity precision. Compare to the rounded dispatched amount after adding the separately rounded allowance. Equality passes.

**Conditions**

- Only on submitted nonreturn internal supplier transfers with transfer quantities, add the current accepted quantities to rows of other submitted receipts with the same delivery reference.
- Key by packed reference preferentially, otherwise delivery detail, and item code.
- Iterate only dispatched keys and round received amounts at receipt line quantity precision.
- Compare to the rounded dispatched amount after adding the separately rounded allowance.

**Settings**

- Stock Settings `over_delivery_receipt_allowance` extends the limit when nonzero. The schema declares no explicit default for `over_delivery_receipt_allowance`.

**Refused when**

- Exceeding the permitted quantity blocks submission and identifies the item, limit and source delivery.

**Edge cases**

- Key by packed reference preferentially, otherwise delivery detail, and item code.

**Formula**

The permitted quantity is transferred quantity plus transferred quantity times the configured percentage divided by 100, rounding the increment then the sum at row quantity precision.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2271–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2271-L2309) `StockController.validate_internal_transfer_qty`; [stock_controller.py L2373–2397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2373-L2397) `StockController.get_item_wise_inter_received_qty`; [sales_invoice.py L3535–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3535-L3556) `get_inter_company_items`; [stock_settings.json L125–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L125-L131) `<module>`

**Tests cited** `TestPurchaseReceipt.test_validate_received_qty_for_internal_pr`

---

<a id="e-stk-rcpt-dlv-1001"></a>

### E-STK-RCPT-DLV-1001 · Receipt quantity reconciliation

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Before stock conversion default a numerically zero received quantity from accepted plus rejected when either is nonzero, at received field precision. After warehouse checks, ordinary receipts disallow negative received, accepted and rejected amounts in that order. Returns skip this sign check. All receipts compare the rounded sum against the separately rounded received value.

**Conditions**

- Before stock conversion default a numerically zero received quantity from accepted plus rejected when either is nonzero, at received field precision.
- After warehouse checks, ordinary receipts disallow negative received, accepted and rejected amounts in that order.
- Returns skip this sign check.

**Refused when**

- A negative amount on a nonreturn identifies the item, row and offending field.
- An unequal total stops the row and states that accepted and rejected units must account for all units received.

**Edge cases**

- Before stock conversion default a numerically zero received quantity from accepted plus rejected when either is nonzero, at received field precision.
- After warehouse checks, ordinary receipts disallow negative received, accepted and rejected amounts in that order.
- Returns skip this sign check.

**Formula**

Round accepted plus rejected at received quantity precision and require equality to received quantity at the same precision.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [buying_controller.py L67–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L67-L68) `BuyingController.validate`; [buying_controller.py L83–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L86) `BuyingController.validate`; [buying_controller.py L1372–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1372-L1378) `BuyingController.set_received_qty`; [buying_controller.py L1381–1391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1381-L1391) `BuyingController.validate_accepted_rejected_qty`; [buying_controller.py L1393–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1393-L1406) `BuyingController.validate_negative_quantity`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_received_qty`, `TestPurchaseReceipt.test_received_stock_qty_set_on_first_save_without_received_qty`

---

<a id="e-stk-rcpt-dlv-1002"></a>

### E-STK-RCPT-DLV-1002 · Rejection warehouse separation

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

On a return clear any rejection warehouse on rows without rejected quantity. For nonzero rejected quantity fill a missing destination from the receipt rejection warehouse. Whenever the row has a rejection warehouse require it to differ from the accepted one, even with no rejected units.

**Conditions**

- On a return clear any rejection warehouse on rows without rejected quantity.
- For nonzero rejected quantity fill a missing destination from the receipt rejection warehouse.
- Whenever the row has a rejection warehouse require it to differ from the accepted one, even with no rejected units.

**Refused when**

- A missing rejection destination at both levels blocks the row and identifies the item.
- Using the same location for acceptance and rejection stops the row and requests separate warehouses.

**Edge cases**

- For nonzero rejected quantity fill a missing destination from the receipt rejection warehouse.
- Whenever the row has a rejection warehouse require it to differ from the accepted one, even with no rejected units.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [buying_controller.py L83–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L86) `BuyingController.validate`; [buying_controller.py L1367–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1367-L1370) `BuyingController.validate_purchase_return`; [subcontracting_controller.py L538–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L538-L553) `SubcontractingController.validate_rejected_warehouse`

**Tests cited** `TestPurchaseReceipt.test_return_from_rejected_warehouse`, `TestPurchaseReceipt.test_purchase_return_from_accepted_and_rejected_warehouse`

---

<a id="e-stk-rcpt-dlv-1003"></a>

### E-STK-RCPT-DLV-1003 · Receipt item eligibility

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Read projected stock from Bin by code and warehouse and write its numeric value or zero and zero ordered quantity where those fields exist. Preserve received quantity. Read the item by code and take the first result. A stock item with truthy accepted quantity requires a warehouse unless delivered directly by the supplier. Refresh end of life and disabled state when the date is absent or disabled state unknown. Ignore the all-zero date sentinel and compare real dates to today, even on backdated receipts.

**Conditions**

- Read projected stock from Bin by code and warehouse and write its numeric value or zero and zero ordered quantity where those fields exist.
- A stock item with truthy accepted quantity requires a warehouse unless delivered directly by the supplier.
- Refresh end of life and disabled state when the date is absent or disabled state unknown.
- Ignore the all-zero date sentinel and compare real dates to today, even on backdated receipts.

**Refused when**

- An unknown item stops the receipt and identifies code and row.
- A stock row needing a warehouse identifies the missing location and item.
- End of life today or earlier blocks the item and reports its end date.
- A disabled item blocks the receipt and identifies the item.

**Edge cases**

- Read projected stock from Bin by code and warehouse and write its numeric value or zero and zero ordered quantity where those fields exist.
- Refresh end of life and disabled state when the date is absent or disabled state unknown.
- Ignore the all-zero date sentinel and compare real dates to today, even on backdated receipts.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [utils.py L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L61) `validate_for_items`; [utils.py L82–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L82-L102) `set_stock_levels`; [utils.py L105–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L105-L115) `validate_item_and_get_basic_data`; [utils.py L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L118-L124) `validate_stock_item_warehouse`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-stk-rcpt-dlv-1004"></a>

### E-STK-RCPT-DLV-1004 · Repeated purchase lines

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

After checking individual rows compare every coded item's combination of code, purchase receipt, purchase order, material request and supplier quotation. Distinct reference combinations pass even for the same item. Skip rows without code.

**Conditions**

- After checking individual rows compare every coded item's combination of code, purchase receipt, purchase order, material request and supplier quotation.
- Distinct reference combinations pass even for the same item.
- Skip rows without code.

**Settings**

- Buying Settings `allow_multiple_items` permits repeated combinations when enabled. The schema defaults `allow_multiple_items` to disabled.

**Refused when**

- A repeated combination with the switch off stops validation and identifies repetition as the problem.

**Edge cases**

- Skip rows without code.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [utils.py L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L61) `validate_for_items`; [utils.py L64–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L64-L79) `validate_duplicate_items`; [buying_settings.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L97-L102) `<module>`

---

<a id="e-stk-rcpt-dlv-1005"></a>

### E-STK-RCPT-DLV-1005 · Capacity demand on receipt

`calculation` · trigger `validate` · applies to Purchase Receipt · confidence high

For capacity checks add accepted stock to the destination and separately add nonzero rejected stock to its warehouse. Deduct accepted stock from a populated source. For an internal receipt with nonzero rounded rejected stock deduct the converted sum of accepted and rejected instead, except when an ordinary tracking bundle exists without a rejection bundle.

**Conditions**

- For capacity checks add accepted stock to the destination and separately add nonzero rejected stock to its warehouse.
- For an internal receipt with nonzero rounded rejected stock deduct the converted sum of accepted and rejected instead, except when an ordinary tracking bundle exists without a rejection bundle.

**Steps**

1. For capacity checks add accepted stock to the destination and separately add nonzero rejected stock to its warehouse.
2. Deduct accepted stock from a populated source.
3. For an internal receipt with nonzero rounded rejected stock deduct the converted sum of accepted and rejected instead, except when an ordinary tracking bundle exists without a rejection bundle.

**Edge cases**

- For an internal receipt with nonzero rounded rejected stock deduct the converted sum of accepted and rejected instead, except when an ordinary tracking bundle exists without a rejection bundle.

**Formula**

Each stock amount is transaction units times conversion factor rounded to row stock quantity precision.

**Evidence** [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [buying_controller.py L1663–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1663-L1677) `BuyingController.get_stock_movements`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L1421–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1421-L1423) `BuyingController.has_rejected_stock`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-stk-rcpt-dlv-1006"></a>

### E-STK-RCPT-DLV-1006 · Capacity demand on delivery

`calculation` · trigger `validate` · applies to Delivery Note · confidence high

After packing, ordinary lines consume stock quantity from their warehouse. Replace a bundle parent by its packed rows matching both parent detail name and parent code. Each component uses its own quantity and warehouse or the parent warehouse if missing. In either case add the same signed quantity to the target when present.

**Conditions**

- After packing, ordinary lines consume stock quantity from their warehouse.

**Formula**

The source movement is negative row stock demand and the optional target movement is positive row stock demand.

**Evidence** [delivery_note.py L329–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L329-L330) `DeliveryNote.validate`; [selling_controller.py L525–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L525-L582) `SellingController.get_item_list`; [selling_controller.py L852–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L852-L860) `SellingController.get_stock_movements`

---

<a id="e-stk-rcpt-dlv-1007"></a>

### E-STK-RCPT-DLV-1007 · Net warehouse capacity

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Skip if no enabled putaway rule exists. Otherwise sum signed movements by item and populated warehouse and keep only totals positive after rounding to stock capacity precision. Query enabled rules for those codes and warehouses and keep exact pairs only. For each rule compare net demand against available space rounded to the same precision. This validation does not require automatic allocation to be enabled.

**Conditions**

- Skip if no enabled putaway rule exists.
- For each rule compare net demand against available space rounded to the same precision.

**Refused when**

- Demand strictly above available space blocks the document with the quantity, item, warehouse and capacity.

**Formula**

Free space is the greater of zero and the rule's stock capacity less today's stock balance.

**Evidence** [delivery_note.py L330–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L330-L330) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [stock_controller.py L2399–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2399-L2402) `StockController.validate_putaway_capacity`; [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`; [putaway_rule.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L554-L565) `get_enabled_putaway_rules`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`

---

<a id="e-stk-rcpt-dlv-1008"></a>

### E-STK-RCPT-DLV-1008 · Purchase Receipt · warehouse choices and company-dependent cost center column

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

On load the form registers the shared warehouse query for warehouse fields, which offers only non-group warehouses whose `company` is the receipt's company or blank. When the company changes, and on refresh when a company is set, the `cost_center` column of the items grid is shown only if perpetual inventory is enabled for that company. A company change also refreshes the accounting dimension values.

**Conditions**

- The perpetual inventory switch is read from the locally cached company record field `enable_perpetual_inventory`; with no company or no cached record the helper returns nothing, which hides the column.

**Evidence** [purchase_receipt.js L32–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L32-L41) `<module>`; [purchase_receipt.js L150–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L150-L158) `<module>`; [queries.js L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L180-L187) `<module>`; [utils.js L135–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L135-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-1009"></a>

### E-STK-RCPT-DLV-1009 · Purchase Receipt · create debit note, inter-company delivery and landed cost voucher

`automation` · trigger `client` · applies to Purchase Receipt · confidence high

A submitted return whose `per_billed` is not exactly 100 offers a Debit Note button, which maps the receipt with `make_purchase_invoice`. A submitted receipt with `is_internal_supplier` set and no `inter_company_reference` offers a Delivery Note button, which maps it with `make_inter_company_delivery_note`. Every submitted receipt offers a Landed Cost Voucher button, which calls `make_lcv` with the document type and name, loads the returned voucher and opens it.

**Conditions**

- `docstatus` is 1.
- The browser code checks no create permission for these three buttons.

**Evidence** [purchase_receipt.js L43–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L43-L68) `<module>`; [purchase_receipt.js L86–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L86-L114) `<module>`

---

<a id="e-stk-rcpt-dlv-101"></a>

### E-STK-RCPT-DLV-101 · Slip item search

`integration` · trigger `api:erpnext.stock.doctype.packing_slip.packing_slip.item_details` · applies to Packing Slip · confidence high

The item search used on Packing Slip rows returns the name, `item_name` and description of Items whose code appears on any row of the delivery note passed in the filters. The chosen search field must contain the typed text, the user's permission match condition for the document type is appended, and `page_len` and `start` are used as limit and offset. No ordering is set and the delivery note's status is not filtered here. Before the query the search field name is rejected if it contains disallowed characters, `start` and `page_len` are converted to integers, and an unknown document type yields an empty result.

**Refused when**

- A search field containing disallowed special characters is refused as invalid.

**Evidence** [packing_slip.py L253–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L253-L263) `item_details`; [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `validate_and_sanitize_search_inputs`; [search.py L24–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L24-L29) `sanitize_searchfield`

---

<a id="e-stk-rcpt-dlv-1010"></a>

### E-STK-RCPT-DLV-1010 · Purchase Receipt · get items from a purchase order

`integration` · trigger `client` · applies to Purchase Receipt · confidence high

A draft receipt that is not a return and whose status is not Closed offers Get Items From Purchase Order. A supplier must be chosen first. The picker lists submitted orders of the company whose status is not Closed or On Hold and whose `per_received` is below 99.99, offers the supplier and `schedule_date` as search fields, allows individual item rows to be selected and maps them with `make_purchase_receipt` of Purchase Order.

**Refused when**

- The import is refused when no supplier is selected; the user is asked to select one.

**Evidence** [purchase_receipt.js L215–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L215-L247) `<module>`

---

<a id="e-stk-rcpt-dlv-1011"></a>

### E-STK-RCPT-DLV-1011 · Purchase Receipt · close and reopen from the form

`state` · trigger `client` · applies to Purchase Receipt · confidence high

Close asks the server to set the receipt status to Closed, and Reopen asks it to set Submitted, both through `update_purchase_receipt_status` with the document name. The form marks itself as saving during the call and reloads the document only when the server reports no error.

**Evidence** [purchase_receipt.js L339–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L339-L345) `<module>`; [purchase_receipt.js L386–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L386-L398) `<module>`

---

<a id="e-stk-rcpt-dlv-1012"></a>

### E-STK-RCPT-DLV-1012 · Purchase Receipt · view ledgers, assets and asset movements

`automation` · trigger `client` · applies to Purchase Receipt · confidence high

On refresh the form sets up the accounting and stock ledger previews. When `docstatus` is above 0, which includes cancelled receipts, it adds the stock ledger and general ledger views without checking the perpetual inventory switch. It also adds an Asset list filtered on `purchase_receipt` and an Asset Movement list filtered on `reference_name`, both set to this receipt.

**Evidence** [purchase_receipt.js L180–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L180-L213) `<module>`

---

<a id="e-stk-rcpt-dlv-1013"></a>

### E-STK-RCPT-DLV-1013 · Purchase Receipt · sample retention stock entry button

`automation` · trigger `client` · applies to Purchase Receipt · confidence high

The retention button sends the company and all item rows to `move_sample_to_retention_warehouse` and opens the Stock Entry that comes back. The server builds a Material Transfer row only from rows that carry both `sample_quantity` and `serial_and_batch_bundle`, and returns nothing when no row is built. In that case the form tells the user that no item on the receipt has sample retention enabled.

**Evidence** [purchase_receipt.js L347–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L347-L365) `<module>`; [stock_entry.py L6221–6237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6221-L6237) `move_sample_to_retention_warehouse`; [stock_entry.py L6298–6299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6298-L6299) `move_sample_to_retention_warehouse`

---

<a id="e-stk-rcpt-dlv-1014"></a>

### E-STK-RCPT-DLV-1014 · Purchase Receipt · applying putaway rules replaces the item rows

`automation` · trigger `client` · applies to Purchase Receipt · confidence high

When the `apply_putaway_rule` box changes and is ticked, the form calls the server's putaway routine with the document type, all item rows and the company. When the routine returns rows, the form empties the items table, adds the returned rows without their names and re-runs the quantity handler on each. Nothing happens when the items table is empty.

**Conditions**

- `apply_putaway_rule` is ticked.

**Refused when**

- The action is refused when no company is selected.

**Evidence** [purchase_receipt.js L367–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L367-L369) `<module>`; [transaction.js L3586–3617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3586-L3617) `<module>`

---

<a id="e-stk-rcpt-dlv-1015"></a>

### E-STK-RCPT-DLV-1015 · Purchase Receipt · legacy subcontracting needs a supplier warehouse

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

`supplier_warehouse` is made mandatory on the form exactly when `is_old_subcontracting_flow` is set, both on refresh and when `is_subcontracted` changes. When `is_subcontracted` changes on a receipt of the legacy flow, the form also fills default bills of materials with `get_default_bom`.

**Evidence** [purchase_receipt.js L283–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L283-L283) `<module>`; [purchase_receipt.js L425–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L425-L431) `<module>`

---

<a id="e-stk-rcpt-dlv-1016"></a>

### E-STK-RCPT-DLV-1016 · Delivery Note · expense account spreads to all rows and company controls columns

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

Changing `expense_account` on one item row copies it to all item rows. When the company is set at setup, or changes, the items grid shows the `expense_account` and `cost_center` columns only if perpetual inventory is enabled for that company. A company change also refreshes the accounting dimension values.

**Evidence** [delivery_note.js L128–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L128-L133) `<module>`; [delivery_note.js L451–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L451-L468) `<module>`; [utils.js L135–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L135-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-1017"></a>

### E-STK-RCPT-DLV-1017 · Delivery Note · ledger views, close and reopen from the form

`state` · trigger `client` · applies to Delivery Note · confidence high

The form sets up the ledger previews, and when `docstatus` is above 0 (including cancelled) shows the stock ledger, plus the general ledger when perpetual inventory is enabled. In the same range a user with submit permission gets a Close button while status is not Closed, with no check for returns or cancellation. A submitted note with status Closed offers Reopen to such a user. Close sends status Closed and Reopen sends Submitted to `update_delivery_note_status`, and the form reloads only when the server reports no error.

**Evidence** [delivery_note.js L308–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L308-L325) `<module>`; [delivery_note.js L357–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L357-L365) `<module>`; [delivery_note.js L425–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L425-L446) `<module>`

---

<a id="e-stk-rcpt-dlv-1018"></a>

### E-STK-RCPT-DLV-1018 · Delivery Note · print without amount hides price columns

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

On refresh, and when `print_without_amount` changes, the form adjusts print visibility. When the box is ticked it hides from print the header `currency` and `taxes` and the row `rate`, `discount_percentage`, `price_list_rate`, `amount` and `discount_amount`. When it is unticked the code only resets fields whose flag is not already 1, on the same metadata objects, so a flag set earlier stays set; `price_list_rate` and `discount_percentage` are never reset at all.

**Porting notes**

- The flags live on the shared field metadata of the browser session, so they affect every note printed from that session until reload.

**Evidence** [delivery_note.js L77–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L77-L79) `<module>`; [delivery_note.js L366–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L366-L366) `<module>`; [delivery_note.js L470–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L470-L491) `<module>`

---
