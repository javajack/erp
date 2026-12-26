---
title: "E-STK-RCPT-DLV: rules 001 to 112"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 1 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-001"></a>

### E-STK-RCPT-DLV-001 · Shipment lifecycle

`state` · trigger `validate` · applies to Shipment · confidence high

Validation checks parcels, pickup, parties and notes in that order before deriving value and weight. Draft documents receive Draft status. Discard and cancellation persist Cancelled.

**Conditions**

- Validation checks parcels, pickup, parties and notes in that order before deriving value and weight.

**Steps**

1. Validation checks parcels, pickup, parties and notes in that order before deriving value and weight.
2. Draft documents receive Draft status.
3. Discard and cancellation persist Cancelled.

**Evidence** [shipment.py L73–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L73-L74) `Shipment.on_discard`; [shipment.py L76–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L76-L84) `Shipment.validate`; [shipment.py L96–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L96-L97) `Shipment.on_cancel`

---

<a id="e-stk-rcpt-dlv-002"></a>

### E-STK-RCPT-DLV-002 · Shipment submission

`state` · trigger `on_submit` · applies to Shipment · confidence high

Submission requires at least one parcel and positive numeric goods value before persisting Submitted.

**Conditions**

- Submission requires at least one parcel and positive numeric goods value before persisting Submitted.

**Refused when**

- Missing parcels block submission with a request for parcel details.
- A nonpositive declaration blocks submission and requires a positive value.

**Evidence** [shipment.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L89-L94) `Shipment.on_submit`

---

<a id="e-stk-rcpt-dlv-003"></a>

### E-STK-RCPT-DLV-003 · Parcel limits

`validation` · trigger `validate` · applies to Shipment · confidence high

For each shipment parcel convert the weight to a number and require it to be positive. Convert the count to an integer by truncation and require the result to be at least one. Check length, width and height in that order and reject negative values. Zero dimensions pass.

**Conditions**

- For each shipment parcel convert the weight to a number and require it to be positive.
- Convert the count to an integer by truncation and require the result to be at least one.

**Refused when**

- Nonpositive weight fails the weight check.
- A count below one fails with the row and minimum.
- A negative dimension fails with its row and field.

**Edge cases**

- Check length, width and height in that order and reject negative values.
- Zero dimensions pass.

**Evidence** [shipment.py L99–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L99-L113) `Shipment.validate_weight`

**Tests cited** `TestShipment.test_parcel_count_and_dimensions_are_validated`

---

<a id="e-stk-rcpt-dlv-004"></a>

### E-STK-RCPT-DLV-004 · Shipment mass

`calculation` · trigger `validate` · applies to Shipment · confidence high

Sum numeric parcel weight times count across positive counts only. Store the unrounded result in `total_weight`.

**Conditions**

- Sum numeric parcel weight times count across positive counts only.

**Steps**

1. Sum numeric parcel weight times count across positive counts only.
2. Store the unrounded result in `total_weight`.

**Formula**

`total_weight` = sum(weight × count)

**Evidence** [shipment.py L115–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L115-L116) `Shipment.set_total_weight`; [shipment.py L118–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L118-L119) `Shipment.get_total_weight`

**Tests cited** `TestShipment.test_get_total_weight`

---

<a id="e-stk-rcpt-dlv-005"></a>

### E-STK-RCPT-DLV-005 · Pickup window

`validation` · trigger `validate` · applies to Shipment · confidence high

Validation and edits after submission require a strictly later end when both times exist. Check the date against today only on creation or a date change. The pickup date must be today or later when the date check applies.

**Conditions**

- Validation and edits after submission require a strictly later end when both times exist.
- Check the date against today only on creation or a date change.
- The pickup date must be today or later when the date check applies.

**Refused when**

- Equal or reversed times require a later end.
- A new or changed past date requires today or later.

**Evidence** [shipment.py L121–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L121-L126) `Shipment.validate_pickup_time`; [shipment.py L86–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L86-L87) `Shipment.before_update_after_submit`

---

<a id="e-stk-rcpt-dlv-006"></a>

### E-STK-RCPT-DLV-006 · Party normalization

`validation` · trigger `validate` · applies to Shipment · confidence high

For pickup and delivery independently require the selected company, customer or supplier. Clear both other party slots and copy the selection into pickup or `delivery_to`.

**Conditions**

- For pickup and delivery independently require the selected company, customer or supplier.

**Refused when**

- A missing selection identifies the side and required type.

**Evidence** [shipment.py L128–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L128-L140) `Shipment.validate_parties`

**Tests cited** `TestShipment.test_parties_addresses_and_contacts_are_validated`

---

<a id="e-stk-rcpt-dlv-007"></a>

### E-STK-RCPT-DLV-007 · Address and contact ownership

`validation` · trigger `validate` · applies to Shipment · confidence high

On creation or changes to that side’s company, customer, supplier, address or contact name, require a Dynamic Link for each supplied Address and Contact matching parent type and name and party type and name. Skip absent links and unchanged sides.

**Conditions**

- On creation or changes to that side’s company, customer, supplier, address or contact name, require a Dynamic Link for each supplied Address and Contact matching parent type and name and party type and name.
- Skip absent links and unchanged sides.

**Refused when**

- An unrelated record is refused with its identity and the selected party.

**Edge cases**

- Skip absent links and unchanged sides.

**Evidence** [shipment.py L139–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L139-L140) `Shipment.validate_parties`; [shipment.py L142–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L142-L146) `Shipment.has_party_details_changed`; [shipment.py L148–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L148-L156) `Shipment.validate_party_links`; [shipment.py L208–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L208-L214) `is_linked_to_party`

**Tests cited** `TestShipment.test_parties_addresses_and_contacts_are_validated`

---

<a id="e-stk-rcpt-dlv-008"></a>

### E-STK-RCPT-DLV-008 · Duplicate shipment notes

`validation` · trigger `validate` · applies to Shipment · confidence high

Track note names within this shipment and check each new name immediately. Separate shipments can reuse the same note.

**Refused when**

- Repeating a note identifies the duplicate and row.

**Evidence** [shipment.py L158–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L158-L169) `Shipment.validate_delivery_notes`

**Tests cited** `TestShipment.test_delivery_note_rows_are_validated`, `TestShipment.test_delivery_note_in_more_than_one_shipment`

---

<a id="e-stk-rcpt-dlv-009"></a>

### E-STK-RCPT-DLV-009 · Shipment note valuation

`validation` · trigger `validate` · applies to Shipment · confidence high

Read each note by name with a write lock only when the shipment is submitted. Require submitted status and overwrite the row total with `base_grand_total` regardless of delivery customer.

**Conditions**

- Read each note by name with a write lock only when the shipment is submitted.
- Require submitted status and overwrite the row total with `base_grand_total` regardless of delivery customer.

**Refused when**

- An unsubmitted note is refused by name and row.

**Porting notes**

- Keep the lock through commit to serialize against cancellation.

**Evidence** [shipment.py L171–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L171-L186) `Shipment.validate_delivery_note_row`

**Tests cited** `TestShipment.test_delivery_note_rows_are_validated`, `TestShipment.test_shipment_to_other_customer_than_delivery_note`

---

<a id="e-stk-rcpt-dlv-010"></a>

### E-STK-RCPT-DLV-010 · Declared value

`calculation` · trigger `validate` · applies to Shipment · confidence high

Replace a zero or absent declaration with the sum of numeric note totals. Also replace an unchanged declaration if a previous snapshot exists and its declaration equals its own note sum after rounding both to declaration precision. Preserve other nonzero overrides.

**Conditions**

- Replace a zero or absent declaration with the sum of numeric note totals.
- Also replace an unchanged declaration if a previous snapshot exists and its declaration equals its own note sum after rounding both to declaration precision.

**Steps**

1. Replace a zero or absent declaration with the sum of numeric note totals.
2. Also replace an unchanged declaration if a previous snapshot exists and its declaration equals its own note sum after rounding both to declaration precision.
3. Preserve other nonzero overrides.

**Edge cases**

- Replace a zero or absent declaration with the sum of numeric note totals.
- Also replace an unchanged declaration if a previous snapshot exists and its declaration equals its own note sum after rounding both to declaration precision.

**Formula**

`value_of_goods` = sum(`grand_total`) when recalculated

**Evidence** [shipment.py L188–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L188-L193) `Shipment.set_value_of_goods`; [shipment.py L195–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L195-L201) `Shipment.is_value_of_goods_calculated`; [shipment.py L204–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L204-L205) `get_delivery_notes_value`

**Tests cited** `TestShipment.test_calculated_value_of_goods_follows_delivery_notes`

---

<a id="e-stk-rcpt-dlv-011"></a>

### E-STK-RCPT-DLV-011 · Shipping address lookup

`permission` · trigger `api:erpnext.stock.doctype.shipment.shipment.get_address_name` · applies to Shipment · confidence high

Require select access on the named party. Among enabled linked addresses with shipping flag or Shipping type, sort flag descending. Return the first flagged address or the sole candidate, otherwise return null.

**Conditions**

- Require select access on the named party.
- Among enabled linked addresses with shipping flag or Shipping type, sort flag descending.
- Return the first flagged address or the sole candidate, otherwise return null.

**Refused when**

- Party selection without select rights is denied.

**Edge cases**

- Return the first flagged address or the sole candidate, otherwise return null.

**Evidence** [shipment.py L218–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L218-L220) `get_address_name`; [party.py L1102–1132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1102-L1132) `get_party_shipping_address`

---

<a id="e-stk-rcpt-dlv-012"></a>

### E-STK-RCPT-DLV-012 · Shipment contact lookup

`permission` · trigger `api:erpnext.stock.doctype.shipment.shipment.get_contact_name` · applies to Shipment · confidence high

Require select access on the party. Among Contact dynamic links matching type and name return the first primary, otherwise the first result or null. No ordering is specified.

**Conditions**

- Require select access on the party.
- Among Contact dynamic links matching type and name return the first primary, otherwise the first result or null.

**Refused when**

- Party selection without select rights is denied.

**Edge cases**

- Among Contact dynamic links matching type and name return the first primary, otherwise the first result or null.
- No ordering is specified.

**Evidence** [shipment.py L224–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L224-L226) `get_contact_name`; [contact.py L346–368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.py#L346-L368) `get_default_contact`

---

<a id="e-stk-rcpt-dlv-013"></a>

### E-STK-RCPT-DLV-013 · Company contact lookup

`permission` · trigger `api:erpnext.stock.doctype.shipment.shipment.get_company_contact` · applies to Shipment · confidence high

Require Shipment write permission. Read the given user’s first, last and full names, email, phone and mobile directly. Supply mobile as phone when phone is absent.

**Conditions**

- Require Shipment write permission.
- Supply mobile as phone when phone is absent.

**Refused when**

- Without Shipment write access the request is denied.

**Edge cases**

- Supply mobile as phone when phone is absent.

**Evidence** [shipment.py L230–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L230-L248) `get_company_contact`

**Tests cited** `TestShipment.test_company_contact_needs_shipment_access`, `TestShipment.test_company_contact_for_user_without_user_read_access`

---

<a id="e-stk-rcpt-dlv-014"></a>

### E-STK-RCPT-DLV-014 · Template dimensions

`validation` · trigger `validate` · applies to Shipment Parcel Template · confidence high

A parcel template requires strictly positive length, width, height and weight after numeric conversion.

**Conditions**

- A parcel template requires strictly positive length, width, height and weight after numeric conversion.

**Refused when**

- The first nonpositive field is identified and must be positive.

**Evidence** [shipment_parcel_template.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L27-L32) `ShipmentParcelTemplate.validate`

**Tests cited** `TestShipmentParcelTemplate.test_dimensions_and_weight_must_be_positive`

---

<a id="e-stk-rcpt-dlv-015"></a>

### E-STK-RCPT-DLV-015 · Shipment selectors

`defaulting` · trigger `client` · applies to Shipment · confidence high

Filter contacts and addresses by side and selected party, specifying own addresses only for companies. Offer submitted noncancelled notes. Refresh hides address and contact controls, address changes render with company mode for companies, and save copies party names to pickup and `delivery_to`. Booked appears green.

**Conditions**

- Filter contacts and addresses by side and selected party, specifying own addresses only for companies.
- Refresh hides address and contact controls, address changes render with company mode for companies, and save copies party names to pickup and `delivery_to`.

**Steps**

1. Filter contacts and addresses by side and selected party, specifying own addresses only for companies.
2. Offer submitted noncancelled notes.
3. Refresh hides address and contact controls, address changes render with company mode for companies, and save copies party names to pickup and `delivery_to`.
4. Booked appears green.

**Evidence** [shipment.js L4–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L4-L71) `<module>`; [shipment.js L159–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L159-L172) `<module>`; [shipment_list.js L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment_list.js#L1-L8) `<module>`

---

<a id="e-stk-rcpt-dlv-016"></a>

### E-STK-RCPT-DLV-016 · Party type change

`defaulting` · trigger `client` · applies to Shipment · confidence high

Clear the two unrelated party slots. Company uses the default company, while other types clear that side’s address and contact names, displays and email plus pickup contact person on pickup. Hide the note table for supplier delivery only.

**Conditions**

- Hide the note table for supplier delivery only.

**Steps**

1. Clear the two unrelated party slots.
2. Company uses the default company, while other types clear that side’s address and contact names, displays and email plus pickup contact person on pickup.
3. Hide the note table for supplier delivery only.

**Evidence** [shipment.js L122–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L122-L158) `<module>`; [shipment.js L423–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L423-L447) `<module>`

---

<a id="e-stk-rcpt-dlv-017"></a>

### E-STK-RCPT-DLV-017 · Company selection

`defaulting` · trigger `client` · applies to Shipment · confidence high

For a selected company on its own side request the first own address by company title and link, applying the name or empty result only if company still matches. Set pickup contact person to session user even on delivery. Display that user’s full name, email and phone falling back to mobile and store email.

**Conditions**

- For a selected company on its own side request the first own address by company title and link, applying the name or empty result only if company still matches.

**Steps**

1. For a selected company on its own side request the first own address by company title and link, applying the name or empty result only if company still matches.
2. Set pickup contact person to session user even on delivery.
3. Display that user’s full name, email and phone falling back to mobile and store email.

**Refused when**

- Missing name, email or both telephone numbers clears that side’s company and contact display and requests profile completion.

**Edge cases**

- For a selected company on its own side request the first own address by company title and link, applying the name or empty result only if company still matches.

**Evidence** [shipment.js L72–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L72-L121) `<module>`; [shipment.js L280–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L280-L337) `<module>`

---

<a id="e-stk-rcpt-dlv-018"></a>

### E-STK-RCPT-DLV-018 · Reachable contact

`validation` · trigger `client` · applies to Shipment · confidence high

On either nonempty contact change, append available email and phone or fallback mobile to the returned display and copy email when present. No response leaves fields alone.

**Conditions**

- On either nonempty contact change, append available email and phone or fallback mobile to the returned display and copy email when present.

**Refused when**

- If all three channels are absent clear the name and display and request contact details.

**Edge cases**

- On either nonempty contact change, append available email and phone or fallback mobile to the returned display and copy email when present.
- No response leaves fields alone.

**Evidence** [shipment.js L173–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L173-L232) `<module>`

---

<a id="e-stk-rcpt-dlv-019"></a>

### E-STK-RCPT-DLV-019 · Pickup user

`defaulting` · trigger `client` · applies to Shipment · confidence high

Load the chosen pickup user or, only for company pickup with no choice, the session user. Show first and last name, optional email and phone or fallback mobile. Store email if present.

**Conditions**

- Load the chosen pickup user or, only for company pickup with no choice, the session user.
- Store email if present.

**Steps**

1. Load the chosen pickup user or, only for company pickup with no choice, the session user.
2. Show first and last name, optional email and phone or fallback mobile.
3. Store email if present.

**Edge cases**

- Load the chosen pickup user or, only for company pickup with no choice, the session user.
- Show first and last name, optional email and phone or fallback mobile.

**Evidence** [shipment.js L233–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L233-L279) `<module>`

---

<a id="e-stk-rcpt-dlv-020"></a>

### E-STK-RCPT-DLV-020 · External party selection

`defaulting` · trigger `client` · applies to Shipment · confidence high

Customer and supplier changes on delivery clear delivery details first. On either side, request shipping address and default contact for nonempty parties and apply only successful nonempty names.

**Conditions**

- On either side, request shipping address and default contact for nonempty parties and apply only successful nonempty names.

**Steps**

1. Customer and supplier changes on delivery clear delivery details first.
2. On either side, request shipping address and default contact for nonempty parties and apply only successful nonempty names.

**Evidence** [shipment.js L338–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L338-L401) `<module>`

---

<a id="e-stk-rcpt-dlv-021"></a>

### E-STK-RCPT-DLV-021 · Template insertion and pickup date

`automation` · trigger `client` · applies to Shipment · confidence high

Adding a selected template appends a parcel copying dimensions and weight without setting count explicitly. Changing pickup date checks against today.

**Conditions**

- Adding a selected template appends a parcel copying dimensions and weight without setting count explicitly.

**Steps**

1. Adding a selected template appends a parcel copying dimensions and weight without setting count explicitly.
2. Changing pickup date checks against today.

**Refused when**

- An earlier date is refused as past.

**Evidence** [shipment.js L402–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L402-L422) `<module>`

---

<a id="e-stk-rcpt-dlv-022"></a>

### E-STK-RCPT-DLV-022 · Note table edits

`calculation` · trigger `client` · applies to Shipment · confidence high

Reject a selected note already on any other index. A truthy changed row total increases the current declaration by that total using floating parsing and nearest integer rounding with ties upward. No prior contribution is subtracted. The email removal utility removes grid rows matching the specified email.

**Conditions**

- A truthy changed row total increases the current declaration by that total using floating parsing and nearest integer rounding with ties upward.

**Steps**

1. Reject a selected note already on any other index.
2. A truthy changed row total increases the current declaration by that total using floating parsing and nearest integer rounding with ties upward.
3. No prior contribution is subtracted.
4. The email removal utility removes grid rows matching the specified email.

**Refused when**

- A repeated note requests correction at its row.

**Edge cases**

- No prior contribution is subtracted.

**Formula**

`value_of_goods` = nearest integer of old `value_of_goods` + `grand_total`

**Evidence** [shipment.js L448–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L448-L485) `<module>`

---

<a id="e-stk-rcpt-dlv-023"></a>

### E-STK-RCPT-DLV-023 · Unique template parameters

`validation` · trigger `validate` · applies to Quality Inspection Template · confidence high

Check all specifications for repeats before checking formulas and values in row order.

**Conditions**

- Check all specifications for repeats before checking formulas and values in row order.

**Refused when**

- A repeated specification identifies its parameter and row.

**Evidence** [quality_inspection_template.py L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L28-L32) `QualityInspectionTemplate.validate`; [quality_inspection_template.py L34–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L34-L44) `QualityInspectionTemplate.validate_duplicate_parameters`

**Tests cited** `TestQualityInspectionTemplate.test_valid_rows_are_saved`

---

<a id="e-stk-rcpt-dlv-024"></a>

### E-STK-RCPT-DLV-024 · Nonformula criteria

`validation` · trigger `validate` · applies to Quality Inspection Template · confidence high

Skip formula rows. Numeric lower limits may equal but cannot exceed numeric upper limits. Text criteria require a truthy value.

**Conditions**

- Skip formula rows.
- Text criteria require a truthy value.

**Refused when**

- Inverted bounds identify the parameter and row.
- A missing text criterion requires a value for that parameter.

**Edge cases**

- Skip formula rows.

**Evidence** [quality_inspection_template.py L46–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L46-L62) `QualityInspectionTemplate.validate_acceptance_values`

**Tests cited** `TestQualityInspectionTemplate.test_rows_that_can_never_pass_are_rejected`

---

<a id="e-stk-rcpt-dlv-025"></a>

### E-STK-RCPT-DLV-025 · Formula presence

`validation` · trigger `validate` · applies to Quality Inspection Template · confidence high

Formula rows require a nonblank `acceptance_formula` after string conversion and trimming.

**Conditions**

- Formula rows require a nonblank `acceptance_formula` after string conversion and trimming.

**Refused when**

- An empty formula identifies the parameter and row.

**Evidence** [quality_inspection_template.py L64–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L64-L70) `QualityInspectionTemplate.validate_acceptance_formula`

**Tests cited** `TestQualityInspectionTemplate.test_formula_based_row_requires_formula`

---

<a id="e-stk-rcpt-dlv-026"></a>

### E-STK-RCPT-DLV-026 · Template retrieval

`defaulting` · trigger `validate` · applies to Quality Inspection Template · confidence high

Return an empty list without a template. Otherwise select its Item Quality Inspection Parameter children by parent name and template type in index order, including specification, value, formula, numeric and formula flags and both bounds.

**Conditions**

- Return an empty list without a template.
- Otherwise select its Item Quality Inspection Parameter children by parent name and template type in index order, including specification, value, formula, numeric and formula flags and both bounds.

**Steps**

1. Return an empty list without a template.
2. Otherwise select its Item Quality Inspection Parameter children by parent name and template type in index order, including specification, value, formula, numeric and formula flags and both bounds.

**Edge cases**

- Return an empty list without a template.
- Otherwise select its Item Quality Inspection Parameter children by parent name and template type in index order, including specification, value, formula, numeric and formula flags and both bounds.

**Evidence** [quality_inspection_template.py L73–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L73-L90) `get_template_details`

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

`defaulting` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.QualityInspection.get_item_specification_details` · applies to Quality Inspection · confidence high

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

**Evidence** [quality_inspection.py L230–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L230-L247) `QualityInspection.get_item_specification_details`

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

**Evidence** [quality_inspection.py L250–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L250-L259) `QualityInspection.get_quality_inspection_template`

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

**Evidence** [quality_inspection.py L261–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L261-L267) `QualityInspection.on_update`; [quality_inspection.py L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L269-L274) `QualityInspection.on_submit`; [stock_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L132-L138) `<module>`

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

**Evidence** [quality_inspection.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L73-L75) `QualityInspection.on_discard`; [quality_inspection.py L306–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L306-L310) `QualityInspection.on_cancel`; [quality_inspection.py L312–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L312-L313) `QualityInspection.on_trash`

**Tests cited** `TestQualityInspection.test_status_follows_cancellation`, `TestQualityInspection.test_delete_cancelled_qi_after_its_receipt_is_deleted`

---

<a id="e-stk-rcpt-dlv-042"></a>

### E-STK-RCPT-DLV-042 · Job Card link

`state` · trigger `called-by:update_qc_reference` · applies to Quality Inspection · confidence high

For a named Job Card matching the inspection item by finished good or fallback production item, write inspection name when below cancelled status and removal was not requested, otherwise blank. Copy modification time. Notify an existing named reference even without a match.

**Conditions**

- For a named Job Card matching the inspection item by finished good or fallback production item, write inspection name when below cancelled status and removal was not requested, otherwise blank.
- Notify an existing named reference even without a match.

**Steps**

1. For a named Job Card matching the inspection item by finished good or fallback production item, write inspection name when below cancelled status and removal was not requested, otherwise blank.
2. Copy modification time.
3. Notify an existing named reference even without a match.

**Edge cases**

- For a named Job Card matching the inspection item by finished good or fallback production item, write inspection name when below cancelled status and removal was not requested, otherwise blank.

**Evidence** [quality_inspection.py L320–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L320-L324) `QualityInspection.get_job_card_produced_item`; [quality_inspection.py L326–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L326-L339) `QualityInspection.update_qc_reference`; [quality_inspection.py L381–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L381-L386) `QualityInspection.update_qc_reference`

**Tests cited** `TestQualityInspection.test_qi_updates_job_card_reference`, `TestQualityInspection.test_qi_job_card_reference_respects_production_item`

---

<a id="e-stk-rcpt-dlv-043"></a>

### E-STK-RCPT-DLV-043 · Transaction inspection link

`state` · trigger `called-by:update_qc_reference` · applies to Quality Inspection · confidence high

For other named references update Item children or Stock Entry Detail by parent and item, restricting to assigned child when present. Below cancelled status with a batch, require direct batch equality without assigned child, otherwise allow batch eligibility including unassigned stock. On cancellation or explicit removal clear only this inspection’s links. Otherwise write the name only over blank, null or own links. Copy modification time to parent and notify existing references.

**Conditions**

- For other named references update Item children or Stock Entry Detail by parent and item, restricting to assigned child when present.
- Below cancelled status with a batch, require direct batch equality without assigned child, otherwise allow batch eligibility including unassigned stock.
- On cancellation or explicit removal clear only this inspection’s links.
- Otherwise write the name only over blank, null or own links.

**Steps**

1. For other named references update Item children or Stock Entry Detail by parent and item, restricting to assigned child when present.
2. Below cancelled status with a batch, require direct batch equality without assigned child, otherwise allow batch eligibility including unassigned stock.
3. On cancellation or explicit removal clear only this inspection’s links.
4. Otherwise write the name only over blank, null or own links.
5. Copy modification time to parent and notify existing references.

**Edge cases**

- Below cancelled status with a batch, require direct batch equality without assigned child, otherwise allow batch eligibility including unassigned stock.
- Otherwise write the name only over blank, null or own links.

**Evidence** [quality_inspection.py L326–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L326-L327) `QualityInspection.update_qc_reference`; [quality_inspection.py L340–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L340-L386) `QualityInspection.update_qc_reference`

**Tests cited** `TestQualityInspection.test_doc_update_published_for_reference_on_submit`, `TestQualityInspection.test_delete_quality_inspection_linked_with_stock_entry`, `TestQualityInspection.test_batch_qi_links_to_its_batch_row_or_row_without_batch`

---

<a id="e-stk-rcpt-dlv-044"></a>

### E-STK-RCPT-DLV-044 · Inspection decision

`state` · trigger `validate` · applies to Quality Inspection · confidence high

Leave manual readings intact and evaluate other readings by formula flag or ordinary criteria. Unless the header is manual, start Accepted and stop at the first Rejected reading, changing the header to Rejected.

**Conditions**

- Unless the header is manual, start Accepted and stop at the first Rejected reading, changing the header to Rejected.

**Steps**

1. Leave manual readings intact and evaluate other readings by formula flag or ordinary criteria.
2. Unless the header is manual, start Accepted and stop at the first Rejected reading, changing the header to Rejected.

**Refused when**

- A rejected reading produces an alert without blocking save.

**Evidence** [quality_inspection.py L388–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L388-L405) `QualityInspection.inspect_and_set_status`

**Tests cited** `TestQualityInspection.test_qi_status`, `TestQualityInspection.test_job_card_qi_keeps_manually_rejected_reading`

---

<a id="e-stk-rcpt-dlv-045"></a>

### E-STK-RCPT-DLV-045 · Locale validation

`validation` · trigger `validate` · applies to Quality Inspection · confidence high

For numeric nonmanual rows inspect the ten numbered slots. Ignore null, whitespace and values identical to the first saved child of the same name. Parse other entries in the current user format including formula rows.

**Conditions**

- For numeric nonmanual rows inspect the ten numbered slots.
- Ignore null, whitespace and values identical to the first saved child of the same name.

**Refused when**

- An unparsable value identifies row, slot, value, format and required decimal separator.

**Edge cases**

- Ignore null, whitespace and values identical to the first saved child of the same name.

**Evidence** [quality_inspection.py L407–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L407-L446) `QualityInspection.validate_reading_number_format`

**Tests cited** `TestQualityInspection.test_non_numeric_reading`, `TestQualityInspection.test_non_numeric_reading_in_formula_based_criteria`, `TestQualityInspection.test_manual_inspection_reading_is_not_number_checked`, `TestQualityInspection.test_stored_reading_stays_submittable_in_another_number_format`

---

<a id="e-stk-rcpt-dlv-046"></a>

### E-STK-RCPT-DLV-046 · Direct inspection criteria

`state` · trigger `validate` · applies to Quality Inspection · confidence high

For nonformula automatic readings, accept text only on exact equality after replacing falsy sides with empty strings. Numeric rows need at least one nonblank slot among ten and every parsed value within inclusive numeric bounds. Reject immediately on a violation.

**Conditions**

- For nonformula automatic readings, accept text only on exact equality after replacing falsy sides with empty strings.

**Steps**

1. For nonformula automatic readings, accept text only on exact equality after replacing falsy sides with empty strings.
2. Numeric rows need at least one nonblank slot among ten and every parsed value within inclusive numeric bounds.
3. Reject immediately on a violation.

**Edge cases**

- For nonformula automatic readings, accept text only on exact equality after replacing falsy sides with empty strings.

**Evidence** [quality_inspection.py L448–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L448-L457) `QualityInspection.set_status_based_on_acceptance_values`; [quality_inspection.py L459–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L459-L473) `QualityInspection.min_max_criteria_passed`

**Tests cited** `TestQualityInspection.test_value_based_qi_readings`

---

<a id="e-stk-rcpt-dlv-047"></a>

### E-STK-RCPT-DLV-047 · Formula decision

`state` · trigger `validate` · applies to Quality Inspection · confidence medium

Automatic formula rows require a truthy expression. Evaluate against reading data with restricted evaluation and set Accepted for truthy results, Rejected otherwise.

**Conditions**

- Automatic formula rows require a truthy expression.
- Evaluate against reading data with restricted evaluation and set Accepted for truthy results, Rejected otherwise.

**Steps**

1. Automatic formula rows require a truthy expression.
2. Evaluate against reading data with restricted evaluation and set Accepted for truthy results, Rejected otherwise.

**Refused when**

- A missing formula requires entry at this row.
- An unknown name identifies the invalid reading field.
- Other evaluation failures report an invalid formula for the row.

**Edge cases**

- Evaluate against reading data with restricted evaluation and set Accepted for truthy results, Rejected otherwise.

**Open questions**

- Which expression constructs will the destination sandbox support?

**Evidence** [quality_inspection.py L475–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L475-L500) `QualityInspection.set_status_based_on_acceptance_formula`

**Tests cited** `TestQualityInspection.test_formula_based_qi_readings`

---

<a id="e-stk-rcpt-dlv-048"></a>

### E-STK-RCPT-DLV-048 · Formula variables

`calculation` · trigger `validate` · applies to Quality Inspection · confidence high

Text rows expose only `reading_value` unchanged. Numeric rows expose all ten parsed slots with null as zero, plus the arithmetic mean of nonblank parsed readings or zero if empty. Do not round the mean.

**Conditions**

- Text rows expose only `reading_value` unchanged.
- Numeric rows expose all ten parsed slots with null as zero, plus the arithmetic mean of nonblank parsed readings or zero if empty.

**Steps**

1. Text rows expose only `reading_value` unchanged.
2. Numeric rows expose all ten parsed slots with null as zero, plus the arithmetic mean of nonblank parsed readings or zero if empty.
3. Do not round the mean.

**Edge cases**

- Text rows expose only `reading_value` unchanged.
- Numeric rows expose all ten parsed slots with null as zero, plus the arithmetic mean of nonblank parsed readings or zero if empty.

**Formula**

mean = sum of parsed nonblank slots divided by their count when nonempty

**Evidence** [quality_inspection.py L502–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L502-L517) `QualityInspection.get_formula_evaluation_data`; [quality_inspection.py L519–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L519-L531) `QualityInspection.calculate_mean`

**Tests cited** `TestQualityInspection.test_formula_based_qi_readings`

---

<a id="e-stk-rcpt-dlv-049"></a>

### E-STK-RCPT-DLV-049 · Inspection item lookup

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.item_query` · applies to Quality Inspection · confidence high

Return nothing without type and nonempty string reference name. For Job Card use permission-aware listing by name and return nothing if inaccessible. Otherwise return finished good or fallback production item and its cached name without text filtering.

**Conditions**

- Return nothing without type and nonempty string reference name.
- For Job Card use permission-aware listing by name and return nothing if inaccessible.
- Otherwise return finished good or fallback production item and its cached name without text filtering.

**Edge cases**

- Otherwise return finished good or fallback production item and its cached name without text filtering.

**Evidence** [quality_inspection.py L536–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L536-L550) `item_query`

**Tests cited** `TestQualityInspection.test_item_query_for_job_card_respects_permissions`

---

<a id="e-stk-rcpt-dlv-050"></a>

### E-STK-RCPT-DLV-050 · Transaction candidates

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.item_query` · applies to Quality Inspection · confidence high

For non-Job Card parents select distinct child item codes and names with matching parent, code containing search text, document status below two and unset inspection. Outside Stock Entry and In Process restrict to permitted items requiring purchase inspection for Incoming or delivery inspection otherwise. Respect permissions, order by code and apply requested offset and length.

**Conditions**

- For non-Job Card parents select distinct child item codes and names with matching parent, code containing search text, document status below two and unset inspection.
- Outside Stock Entry and In Process restrict to permitted items requiring purchase inspection for Incoming or delivery inspection otherwise.

**Edge cases**

- Outside Stock Entry and In Process restrict to permitted items requiring purchase inspection for Incoming or delivery inspection otherwise.

**Evidence** [quality_inspection.py L536–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L536-L539) `item_query`; [quality_inspection.py L552–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L552-L563) `item_query`; [quality_inspection.py L600–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L600-L629) `item_query`

---

<a id="e-stk-rcpt-dlv-051"></a>

### E-STK-RCPT-DLV-051 · Stock Entry candidates

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.item_query` · applies to Quality Inspection · confidence high

Read purpose with permissions and exclude secondary or valuation typed rows. Manufacture requires finished output. Material Receipt, Repack, Receive from Customer and Subcontracting Return require target warehouse. Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble require source and a null or distinct target. Return nothing for other or inaccessible purposes.

**Conditions**

- Read purpose with permissions and exclude secondary or valuation typed rows.
- Manufacture requires finished output.
- Material Receipt, Repack, Receive from Customer and Subcontracting Return require target warehouse.
- Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble require source and a null or distinct target.
- Return nothing for other or inaccessible purposes.

**Edge cases**

- Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble require source and a null or distinct target.

**Evidence** [quality_inspection.py L536–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L536-L539) `item_query`; [quality_inspection.py L564–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L564-L599) `item_query`; [quality_inspection.py L630–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L630-L637) `item_query`; [stock_controller.py L65–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L65-L85) `<module>`

**Tests cited** `TestQualityInspection.test_item_query_for_stock_entry_respects_permissions`

---

<a id="e-stk-rcpt-dlv-052"></a>

### E-STK-RCPT-DLV-052 · Inspection search

`permission` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.quality_inspection_query` · applies to Quality Inspection · confidence high

Page accessible noncancelled inspections by requested start and length with name containing search text, exact item, and both reference name and child reference independently matching supplied value or blank. Missing reference filters default blank.

**Conditions**

- Page accessible noncancelled inspections by requested start and length with name containing search text, exact item, and both reference name and child reference independently matching supplied value or blank.

**Edge cases**

- Page accessible noncancelled inspections by requested start and length with name containing search text, exact item, and both reference name and child reference independently matching supplied value or blank.
- Missing reference filters default blank.

**Evidence** [quality_inspection.py L642–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L642-L655) `quality_inspection_query`

---

<a id="e-stk-rcpt-dlv-053"></a>

### E-STK-RCPT-DLV-053 · Inspect BOM

`integration` · trigger `api:erpnext.stock.doctype.quality_inspection.quality_inspection.make_quality_inspection` · applies to Quality Inspection · confidence high

Map a submitted BOM into the optional inspection target, carrying name to `bom_no`, item to `item_code` and stock unit and quantity to transaction equivalents. Set inspector to session user and load template.

**Steps**

1. Map a submitted BOM into the optional inspection target, carrying name to `bom_no`, item to `item_code` and stock unit and quantity to transaction equivalents.
2. Set inspector to session user and load template.

**Refused when**

- An unsubmitted BOM fails mapping.

**Evidence** [quality_inspection.py L659–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L659-L678) `make_quality_inspection`; [quality_inspection.py L660–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L660-L662) `make_quality_inspection.postprocess`

---

<a id="e-stk-rcpt-dlv-054"></a>

### E-STK-RCPT-DLV-054 · Reading separators

`defaulting` · trigger `validate` · applies to Quality Inspection · confidence high

Use user number format with global fallback, substituting grouped comma and decimal point for unrecognized formats. A missing decimal mark becomes a point. Disable grouping when separators coincide.

**Conditions**

- Use user number format with global fallback, substituting grouped comma and decimal point for unrecognized formats.
- Disable grouping when separators coincide.

**Steps**

1. Use user number format with global fallback, substituting grouped comma and decimal point for unrecognized formats.
2. A missing decimal mark becomes a point.
3. Disable grouping when separators coincide.

**Edge cases**

- Use user number format with global fallback, substituting grouped comma and decimal point for unrecognized formats.
- A missing decimal mark becomes a point.

**Evidence** [quality_inspection.py L681–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L681-L690) `get_reading_number_format`; [quality_inspection.py L693–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L693-L701) `get_reading_separators`

**Tests cited** `TestQualityInspection.test_reading_number_format_prefers_the_user_over_the_system`

---

<a id="e-stk-rcpt-dlv-055"></a>

### E-STK-RCPT-DLV-055 · Parse numeric reading

`calculation` · trigger `validate` · applies to Quality Inspection · confidence high

Trim text. If the integer portion contains grouping, require one to three leading characters excluding an optional sign, three trailing and two or three per intermediate group. Remove grouping throughout only then. Normalize decimal mark to point and require finite floating conversion. Failure returns null, converted to zero by `parse_float`.

**Conditions**

- If the integer portion contains grouping, require one to three leading characters excluding an optional sign, three trailing and two or three per intermediate group.
- Remove grouping throughout only then.
- Normalize decimal mark to point and require finite floating conversion.

**Steps**

1. Trim text.
2. If the integer portion contains grouping, require one to three leading characters excluding an optional sign, three trailing and two or three per intermediate group.
3. Remove grouping throughout only then.
4. Normalize decimal mark to point and require finite floating conversion.
5. Failure returns null, converted to zero by `parse_float`.

**Edge cases**

- Failure returns null, converted to zero by `parse_float`.

**Evidence** [quality_inspection.py L704–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L704-L728) `parse_reading`; [quality_inspection.py L731–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L731-L738) `parse_float`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestQualityInspection.test_parse_reading_in_every_number_format`

---

<a id="e-stk-rcpt-dlv-056"></a>

### E-STK-RCPT-DLV-056 · Reverse inspection check

`validation` · trigger `validate` · applies to Quality Inspection · confidence high

Skip an empty inspection or missing database record. Require its reference type and name to match this document and its item to equal the supplied override or fallback row item.

**Conditions**

- Skip an empty inspection or missing database record.
- Require its reference type and name to match this document and its item to equal the supplied override or fallback row item.

**Refused when**

- Wrong parent identifies the required type and name.
- Wrong item identifies the required item at that row.

**Edge cases**

- Skip an empty inspection or missing database record.
- Require its reference type and name to match this document and its item to equal the supplied override or fallback row item.

**Evidence** [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`

**Tests cited** `TestQualityInspection.test_qi_of_another_document_or_item_is_refused`, `TestQualityInspection.test_qi_link_of_every_row_is_checked_when_qi_after_delivery_is_allowed`

---

<a id="e-stk-rcpt-dlv-057"></a>

### E-STK-RCPT-DLV-057 · Inspection selectors

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

Default missing draft company on load. Exclude cancelled references and filter company when present. Filter batches by item and serials by item when specified. With complete reference use `item_query` with inspection type. Exclude reference type and Serial and Batch Bundle from cascading cancellation.

**Conditions**

- Exclude cancelled references and filter company when present.
- Filter batches by item and serials by item when specified.
- With complete reference use `item_query` with inspection type.
- Exclude reference type and Serial and Batch Bundle from cascading cancellation.

**Steps**

1. Default missing draft company on load.
2. Exclude cancelled references and filter company when present.
3. Filter batches by item and serials by item when specified.
4. With complete reference use `item_query` with inspection type.
5. Exclude reference type and Serial and Batch Bundle from cascading cancellation.

**Edge cases**

- Default missing draft company on load.

**Evidence** [quality_inspection.js L6–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.js#L6-L67) `<module>`

---

<a id="e-stk-rcpt-dlv-058"></a>

### E-STK-RCPT-DLV-058 · Refresh inspection criteria

`automation` · trigger `client` · applies to Quality Inspection · confidence high

A chosen item without template requests template lookup and refreshes both template and readings. A selected template requests specification population and refreshes readings.

**Conditions**

- A chosen item without template requests template lookup and refreshes both template and readings.

**Steps**

1. A chosen item without template requests template lookup and refreshes both template and readings.
2. A selected template requests specification population and refreshes readings.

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

### E-STK-RCPT-DLV-060 · Attachment choices

`defaulting` · trigger `client` · applies to Delivery Settings · confidence high

The settings form offers only print formats whose `doc_type` is Delivery Note.

**Conditions**

- The settings form offers only print formats whose `doc_type` is Delivery Note.

**Evidence** [delivery_settings.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.js#L4-L12) `<module>`

---

<a id="e-stk-rcpt-dlv-061"></a>

### E-STK-RCPT-DLV-061 · Route units

`defaulting` · trigger `called-by:DeliveryTrip.__init__` · applies to Delivery Trip · confidence high

On construction read `default_distance_unit` from Global Defaults or use Meter. Fetch the conversion value from Meter to this unit without a missing-factor fallback.

**Conditions**

- Fetch the conversion value from Meter to this unit without a missing-factor fallback.

**Steps**

1. On construction read `default_distance_unit` from Global Defaults or use Meter.
2. Fetch the conversion value from Meter to this unit without a missing-factor fallback.

**Settings**

- Global Defaults `default_distance_unit` determines trip and leg distance units. The schema declares no explicit default for `default_distance_unit`.

**Edge cases**

- Fetch the conversion value from Meter to this unit without a missing-factor fallback.

**Evidence** [delivery_trip.py L42–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L42-L51) `DeliveryTrip.__init__`; [global_defaults.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L35-L40) `<module>`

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

Submission alone requires driver and checks driver then draft notes. Every validation checks exclusive assignment, address displays and contacts in that order.

**Conditions**

- Submission alone requires driver and checks driver then draft notes.

**Refused when**

- Submitting without a driver requests one.

**Evidence** [delivery_trip.py L62–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L62-L71) `DeliveryTrip.validate`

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

`state` · trigger `on_update_after_submit` · applies to Delivery Trip · confidence high

On submit, submitted edits, cancellation and discard persist status by document state. Draft and cancelled map directly. Submitted trips are Completed for all visited including an empty list, In Transit for some and Scheduled for none.

**Conditions**

- Submitted trips are Completed for all visited including an empty list, In Transit for some and Scheduled for none.

**Steps**

1. On submit, submitted edits, cancellation and discard persist status by document state.
2. Draft and cancelled map directly.
3. Submitted trips are Completed for all visited including an empty list, In Transit for some and Scheduled for none.

**Edge cases**

- Submitted trips are Completed for all visited including an empty list, In Transit for some and Scheduled for none.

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

`state` · trigger `called-by:update_delivery_notes` · applies to Delivery Trip · confidence high

Update links on save and release on discard, trash or cancellation. Use supplied names or distinct nonblank stop notes, skipping empty sets. Fetch trip link and transport fields by name. Compare current and available previous driver, driver name, vehicle, trip as consignment number and departure date or null. Write only changed dictionaries directly.

**Conditions**

- Write only changed dictionaries directly.

**Steps**

1. Update links on save and release on discard, trash or cancellation.
2. Use supplied names or distinct nonblank stop notes, skipping empty sets.
3. Fetch trip link and transport fields by name.
4. Compare current and available previous driver, driver name, vehicle, trip as consignment number and departure date or null.
5. Write only changed dictionaries directly.

**Refused when**

- When any updates occurred show links to affected notes without refusing the operation.

**Edge cases**

- Use supplied names or distinct nonblank stop notes, skipping empty sets.
- Compare current and available previous driver, driver name, vehicle, trip as consignment number and departure date or null.

**Evidence** [delivery_trip.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L53-L55) `DeliveryTrip.on_discard`; [delivery_trip.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L73-L75) `DeliveryTrip.on_update`; [delivery_trip.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L77-L78) `DeliveryTrip.on_trash`; [delivery_trip.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L86-L88) `DeliveryTrip.on_cancel`; [delivery_trip.py L197–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L197-L219) `DeliveryTrip.update_delivery_notes`; [delivery_trip.py L221–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L221-L228) `DeliveryTrip.get_delivery_note_values`

**Tests cited** `TestDeliveryTrip.test_trip_keeps_the_delivery_note_transport_details`

---

<a id="e-stk-rcpt-dlv-073"></a>

### E-STK-RCPT-DLV-073 · Link transport fields

`state` · trigger `called-by:update_delivery_notes` · applies to Delivery Trip · confidence high

Assign a different trip reference. Copy each differing current transport value only over an empty value or one matching a current or prior trip value by string comparison.

**Conditions**

- Copy each differing current transport value only over an empty value or one matching a current or prior trip value by string comparison.

**Steps**

1. Assign a different trip reference.
2. Copy each differing current transport value only over an empty value or one matching a current or prior trip value by string comparison.

**Edge cases**

- Copy each differing current transport value only over an empty value or one matching a current or prior trip value by string comparison.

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

**Conditions**

- Add duration seconds for arrival then integer `stop_delay` minutes for next departure.

**Steps**

1. Starting at trip departure, take end coordinates in returned value order.
2. Write distance in default units from metres times conversion factor.
3. Add duration seconds for arrival then integer `stop_delay` minutes for next departure.
4. Missing distance or duration contributes zero.
5. The current stop receives the calculated arrival and the distance unit.
6. A missing coordinate pair has no explicit fallback.

**Settings**

- Delivery Settings `stop_delay` adds minutes after each stop. The schema declares no explicit default for `stop_delay`.

**Edge cases**

- Missing distance or duration contributes zero.
- A missing coordinate pair has no explicit fallback.

**Formula**

arrival = previous departure + leg duration

**Evidence** [delivery_trip.py L231–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L231-L244) `DeliveryTrip.process_route`; [delivery_trip.py L261–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L261-L275) `DeliveryTrip.process_route`; [delivery_settings.json L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L45-L51) `<module>`

**Tests cited** `TestDeliveryTrip.test_route_with_locks_estimates_every_stop`

---

<a id="e-stk-rcpt-dlv-079"></a>

### E-STK-RCPT-DLV-079 · Route total

`calculation` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.DeliveryTrip.process_route` · applies to Delivery Trip · confidence high

Sum all returned leg metres including home across successful segments. For missing directions advance by point count minus one without adding time or distance. If any segment returned directions store converted total and unit. Always save.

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

**Formula**

`total_distance` = total metres × `uom_conversion_factor`

**Evidence** [delivery_trip.py L231–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L231-L249) `DeliveryTrip.process_route`; [delivery_trip.py L277–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L277-L288) `DeliveryTrip.process_route`

**Tests cited** `TestDeliveryTrip.test_route_with_locks_adds_up_the_total_distance`

---

<a id="e-stk-rcpt-dlv-080"></a>

### E-STK-RCPT-DLV-080 · Customer defaults

`permission` · trigger `api:erpnext.stock.doctype.delivery_trip.delivery_trip.get_contact_and_address` · applies to Delivery Trip · confidence high

Require Customer select access. Independently query Contact and Address dynamic links for this customer with primary or shipping flags. Return first flagged parent or first result for each, omitting empty results. Neither query specifies ordering.

**Conditions**

- Require Customer select access.
- Independently query Contact and Address dynamic links for this customer with primary or shipping flags.
- Return first flagged parent or first result for each, omitting empty results.

**Refused when**

- Denied customer selection blocks defaults.

**Edge cases**

- Return first flagged parent or first result for each, omitting empty results.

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

Seed shared template context with trip and optional driver cell. Reset items per stop to all submitted note rows or empty. For contacts with email merge stop then contact names and email, render subject and body, send with eligible attachments and persist `email_sent_to`. Do not deduplicate. Persist `email_notification_sent` only for nonempty recipients. The action displays recipients without returning the list.

**Conditions**

- Seed shared template context with trip and optional driver cell.
- For contacts with email merge stop then contact names and email, render subject and body, send with eligible attachments and persist `email_sent_to`.
- Persist `email_notification_sent` only for nonempty recipients.
- The action displays recipients without returning the list.

**Steps**

1. Seed shared template context with trip and optional driver cell.
2. Reset items per stop to all submitted note rows or empty.
3. For contacts with email merge stop then contact names and email, render subject and body, send with eligible attachments and persist `email_sent_to`.
4. Do not deduplicate.
5. Persist `email_notification_sent` only for nonempty recipients.
6. The action displays recipients without returning the list.

**Refused when**

- Successful dispatch lists recipients as information.
- No available email produces a notice without marking sent.

**Edge cases**

- Reset items per stop to all submitted note rows or empty.

**Evidence** [delivery_trip.py L543–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L543-L545) `notify_customers`; [delivery_trip.py L556–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L556-L594) `notify_customers`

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

### E-STK-RCPT-DLV-086 · Trip controls

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

Offer active drivers and customer-linked addresses and contacts when customer exists. Draft mapping offers submitted nonclosed same-company notes by posting date with optional customer. View notes by stop names and exclude notes from cascade cancellation. Mark visited green and others orange. Lists show cancelled and draft red, scheduled and in transit orange and completed green.

**Conditions**

- Offer active drivers and customer-linked addresses and contacts when customer exists.
- Draft mapping offers submitted nonclosed same-company notes by posting date with optional customer.
- View notes by stop names and exclude notes from cascade cancellation.

**Steps**

1. Offer active drivers and customer-linked addresses and contacts when customer exists.
2. Draft mapping offers submitted nonclosed same-company notes by posting date with optional customer.
3. View notes by stop names and exclude notes from cascade cancellation.
4. Mark visited green and others orange.
5. Lists show cancelled and draft red, scheduled and in transit orange and completed green.

**Evidence** [delivery_trip.js L4–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L4-L89) `<module>`; [delivery_trip_list.js L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip_list.js#L1-L12) `<module>`

---

<a id="e-stk-rcpt-dlv-087"></a>

### E-STK-RCPT-DLV-087 · Route commands

`automation` · trigger `client` · applies to Delivery Trip · confidence high

With driver set, fetch its email. Both route commands need driver address, call `process_route` with optimization enabled only for optimization and reload after success.

**Conditions**

- With driver set, fetch its email.
- Both route commands need driver address, call `process_route` with optimization enabled only for optimization and reload after success.

**Steps**

1. With driver set, fetch its email.
2. Both route commands need driver address, call `process_route` with optimization enabled only for optimization and reload after success.

**Refused when**

- Missing driver address blocks either command.

**Evidence** [delivery_trip.js L91–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L91-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-088"></a>

### E-STK-RCPT-DLV-088 · Notify action

`automation` · trigger `client` · applies to Delivery Trip · confidence high

Offer dispatch for submitted trips with stops. Warn per missing note but allow confirmation. On confirmed successful response set the local notification flag even without recipients.

**Conditions**

- Offer dispatch for submitted trips with stops.
- On confirmed successful response set the local notification flag even without recipients.

**Steps**

1. Offer dispatch for submitted trips with stops.
2. Warn per missing note but allow confirmation.
3. On confirmed successful response set the local notification flag even without recipients.

**Refused when**

- A missing note produces only a customer warning.

**Edge cases**

- Warn per missing note but allow confirmation.

**Evidence** [delivery_trip.js L46–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L46-L50) `<module>`; [delivery_trip.js L144–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L144-L170) `<module>`

---

<a id="e-stk-rcpt-dlv-089"></a>

### E-STK-RCPT-DLV-089 · Stop changes

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

On nonempty customer selection assign default address and contact parents or clear missing results. On address selection convert returned display to plain text and on contact selection use returned display. Clear corresponding displays when links clear.

**Conditions**

- Clear corresponding displays when links clear.

**Steps**

1. On nonempty customer selection assign default address and contact parents or clear missing results.
2. On address selection convert returned display to plain text and on contact selection use returned display.
3. Clear corresponding displays when links clear.

**Edge cases**

- On nonempty customer selection assign default address and contact parents or clear missing results.

**Evidence** [delivery_trip.js L173–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L173-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-090"></a>

### E-STK-RCPT-DLV-090 · Packed progress

`state` · trigger `on_submit` · applies to Packing Slip · confidence high

On submission and cancellation request recalculation of `packed_qty` against quantity from Packing Slip Item quantities, joining Delivery Note Item by `dn_detail` and Packed Item by `pi_detail`.

**Evidence** [packing_slip.py L36–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L36-L57) `PackingSlip.__init__`; [packing_slip.py L72–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L72-L73) `PackingSlip.on_submit`; [packing_slip.py L86–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L86-L87) `PackingSlip.on_cancel`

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

The start case number must be positive after integer conversion. When the end is absent or falsy, copy the original start into the end and skip the overlap search. Otherwise compare both endpoints after truncating them to integers and allow equality.

**Conditions**

- The start case number must be positive after integer conversion.
- When the end is absent or falsy, copy the original start into the end and skip the overlap search.
- Otherwise compare both endpoints after truncating them to integers and allow equality.

**Steps**

1. The start case number must be positive after integer conversion.
2. When the end is absent or falsy, copy the original start into the end and skip the overlap search.
3. Otherwise compare both endpoints after truncating them to integers and allow equality.

**Refused when**

- Missing or nonpositive start requires a positive number.
- An earlier end requires at least the start.

**Edge cases**

- When the end is absent or falsy, copy the original start into the end and skip the overlap search.
- Otherwise compare both endpoints after truncating them to integers and allow equality.

**Evidence** [packing_slip.py L97–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L97-L105) `PackingSlip.validate_case_nos`

**Tests cited** `TestPackingSlipValidation.test_from_package_no_must_be_positive`, `TestPackingSlipValidation.test_to_package_no_cannot_be_less_than_from`, `TestPackingSlipValidation.test_to_package_no_defaults_to_from`

---

<a id="e-stk-rcpt-dlv-095"></a>

### E-STK-RCPT-DLV-095 · Inclusive case overlap

`validation` · trigger `validate` · applies to Packing Slip · confidence high

For explicit valid ends search submitted slips on this note where either existing endpoint falls inside the new span or the existing span contains the new start. Recommend one beyond the highest submitted end, defaulting the maximum to zero.

**Conditions**

- For explicit valid ends search submitted slips on this note where either existing endpoint falls inside the new span or the existing span contains the new start.

**Refused when**

- Any overlap refuses reuse and supplies the suggested start.

**Edge cases**

- Recommend one beyond the highest submitted end, defaulting the maximum to zero.

**Porting notes**

- The query does not lock competing case reservations.

**Evidence** [packing_slip.py L106–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L106-L129) `PackingSlip.validate_case_nos`; [packing_slip.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L216-L228) `PackingSlip.get_recommended_case_no`

---

<a id="e-stk-rcpt-dlv-096"></a>

### E-STK-RCPT-DLV-096 · Slip item identity

`validation` · trigger `validate` · applies to Packing Slip · confidence high

Each positive quantity needs a draft reference by name. Prefer Delivery Note Item via `dn_detail` over Packed Item via `pi_detail`. Match parent note and item before testing remaining capacity then grouped totals.

**Conditions**

- Match parent note and item before testing remaining capacity then grouped totals.

**Refused when**

- Nonpositive quantity requires an increase.
- Missing both links requires a source row.
- Absent or mismatched source identifies the invalid row.

**Evidence** [packing_slip.py L131–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L131-L149) `PackingSlip.validate_items`; [packing_slip.py L166–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L166-L172) `PackingSlip.get_reference_row`; [packing_slip.py L174–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L174-L180) `PackingSlip.validate_reference_row`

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

If still missing, suggest the next case after the maximum submitted end for this note. For each missing net weight with item unit weight, multiply that weight by the note row conversion factor or one for missing, zero or component references. Fill missing weight unit from Item when available.

**Conditions**

- If still missing, suggest the next case after the maximum submitted end for this note.
- For each missing net weight with item unit weight, multiply that weight by the note row conversion factor or one for missing, zero or component references.
- Fill missing weight unit from Item when available.

**Steps**

1. If still missing, suggest the next case after the maximum submitted end for this note.
2. For each missing net weight with item unit weight, multiply that weight by the note row conversion factor or one for missing, zero or component references.
3. Fill missing weight unit from Item when available.

**Edge cases**

- If still missing, suggest the next case after the maximum submitted end for this note.
- For each missing net weight with item unit weight, multiply that weight by the note row conversion factor or one for missing, zero or component references.
- Fill missing weight unit from Item when available.

**Evidence** [packing_slip.py L196–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L196-L208) `PackingSlip.set_missing_values`; [packing_slip.py L210–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L210-L214) `PackingSlip.get_conversion_factor`; [packing_slip.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L216-L228) `PackingSlip.get_recommended_case_no`

**Tests cited** `TestPackingSlipReferences.test_net_weight_uses_uom_conversion`

---

<a id="e-stk-rcpt-dlv-100"></a>

### E-STK-RCPT-DLV-100 · Package mass

`calculation` · trigger `validate` · applies to Packing Slip · confidence high

Copy first weight unit or null to both header units. Sum numeric net weight times quantity and round once to two places using native nearest-even rounding. Replace only numerically falsy gross weight with this result.

**Conditions**

- Replace only numerically falsy gross weight with this result.

**Steps**

1. Copy first weight unit or null to both header units.
2. Sum numeric net weight times quantity and round once to two places using native nearest-even rounding.
3. Replace only numerically falsy gross weight with this result.

**Refused when**

- Any differing row weight unit requires consistent units.

**Edge cases**

- Copy first weight unit or null to both header units.

**Formula**

`net_weight_pkg` = rounded sum of `net_weight` × qty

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
- Each component uses its own quantity and warehouse or the parent warehouse if missing.
- In either case add the same signed quantity to the target when present.

**Steps**

1. After packing, ordinary lines consume stock quantity from their warehouse.
2. Replace a bundle parent by its packed rows matching both parent detail name and parent code.
3. Each component uses its own quantity and warehouse or the parent warehouse if missing.
4. In either case add the same signed quantity to the target when present.

**Edge cases**

- Each component uses its own quantity and warehouse or the parent warehouse if missing.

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
- Otherwise sum signed movements by item and populated warehouse and keep only totals positive after rounding to stock capacity precision.
- Query enabled rules for those codes and warehouses and keep exact pairs only.
- For each rule compare net demand against available space rounded to the same precision.
- This validation does not require automatic allocation to be enabled.

**Refused when**

- Demand strictly above available space blocks the document with the quantity, item, warehouse and capacity.

**Edge cases**

- Skip if no enabled putaway rule exists.
- Otherwise sum signed movements by item and populated warehouse and keep only totals positive after rounding to stock capacity precision.

**Formula**

Free space is the greater of zero and the rule's stock capacity less today's stock balance.

**Evidence** [delivery_note.py L330–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L330-L330) `DeliveryNote.validate`; [purchase_receipt.py L290–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L290-L290) `PurchaseReceipt.validate`; [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [stock_controller.py L2399–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2399-L2402) `StockController.validate_putaway_capacity`; [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`; [putaway_rule.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L554-L565) `get_enabled_putaway_rules`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`

---

<a id="e-stk-rcpt-dlv-101"></a>

### E-STK-RCPT-DLV-101 · Slip item search

`integration` · trigger `api:erpnext.stock.doctype.packing_slip.packing_slip.item_details` · applies to Packing Slip · confidence high

After search sanitization return Item name, display name and description for codes on the named note matching the search field substring and permission match condition. Apply requested limit and offset without explicit order.

**Conditions**

- After search sanitization return Item name, display name and description for codes on the named note matching the search field substring and permission match condition.
- Apply requested limit and offset without explicit order.

**Steps**

1. After search sanitization return Item name, display name and description for codes on the named note matching the search field substring and permission match condition.
2. Apply requested limit and offset without explicit order.

**Evidence** [packing_slip.py L253–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L253-L263) `item_details`

---

<a id="e-stk-rcpt-dlv-102"></a>

### E-STK-RCPT-DLV-102 · Packing form

`defaulting` · trigger `client` · applies to Packing Slip · confidence high

Offer draft notes and search items through `item_details` for the selected note. Changing note clears items and maps the new note when present. Show miscellaneous details only for amendments.

**Conditions**

- Offer draft notes and search items through `item_details` for the selected note.
- Changing note clears items and maps the new note when present.
- Show miscellaneous details only for amendments.

**Steps**

1. Offer draft notes and search items through `item_details` for the selected note.
2. Changing note clears items and maps the new note when present.
3. Show miscellaneous details only for amendments.

**Refused when**

- Searching before selecting a note requires selection first.

**Evidence** [packing_slip.js L4–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.js#L4-L46) `<module>`

---

<a id="e-stk-rcpt-dlv-103"></a>

### E-STK-RCPT-DLV-103 · Reload cost items

`defaulting` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.LandedCostVoucher.get_items_from_purchase_receipts` · applies to Landed Cost Voucher · confidence high

Clear items and process complete receipt references in sequence after access checks. Append eligible rows with code, description, quantity, base rate and amount, asset flag, receipt identity and row cost center or cached company center. Store Stock Entry row names separately from other receipt row names.

**Conditions**

- Clear items and process complete receipt references in sequence after access checks.
- Append eligible rows with code, description, quantity, base rate and amount, asset flag, receipt identity and row cost center or cached company center.

**Steps**

1. Clear items and process complete receipt references in sequence after access checks.
2. Append eligible rows with code, description, quantity, base rate and amount, asset flag, receipt identity and row cost center or cached company center.
3. Store Stock Entry row names separately from other receipt row names.

**Evidence** [landed_cost_voucher.py L61–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L61-L83) `LandedCostVoucher.get_items_from_purchase_receipts`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`

**Tests cited** `TestLandedCostVoucher.test_get_items_needs_receipt_access`, `TestLandedCostVoucher.test_stock_manager_gets_items_from_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-104"></a>

### E-STK-RCPT-DLV-104 · Voucher sequence

`automation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Check required references, receipts, existing items and accounts. Convert and sum charges before fetching items only if empty. Allocate charges, fill claims, total them, check limits and finally check dimensions.

**Conditions**

- Convert and sum charges before fetching items only if empty.

**Steps**

1. Check required references, receipts, existing items and accounts.
2. Convert and sum charges before fetching items only if empty.
3. Allocate charges, fill claims, total them, check limits and finally check dimensions.

**Edge cases**

- Convert and sum charges before fetching items only if empty.

**Evidence** [landed_cost_voucher.py L85–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L85-L99) `LandedCostVoucher.validate`

---

<a id="e-stk-rcpt-dlv-105"></a>

### E-STK-RCPT-DLV-105 · Default vendor claim

`defaulting` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Only if a vendor invoice is selected and the amount converts to zero or is stale, require read permission and replace the amount with the unclaimed value. The amount is stale if the saved row with the same name referenced another invoice but had the same numeric amount. Other values remain untouched.

**Conditions**

- Only if a vendor invoice is selected and the amount converts to zero or is stale, require read permission and replace the amount with the unclaimed value.
- The amount is stale if the saved row with the same name referenced another invoice but had the same numeric amount.

**Steps**

1. Only if a vendor invoice is selected and the amount converts to zero or is stale, require read permission and replace the amount with the unclaimed value.
2. The amount is stale if the saved row with the same name referenced another invoice but had the same numeric amount.
3. Other values remain untouched.

**Refused when**

- An unreadable invoice prevents defaulting.

**Edge cases**

- Only if a vendor invoice is selected and the amount converts to zero or is stale, require read permission and replace the amount with the unclaimed value.

**Evidence** [landed_cost_voucher.py L101–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L101-L112) `LandedCostVoucher.set_vendor_invoice_amounts`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_row_without_amount_claims_unclaimed_amount`, `TestLandedCostVoucher.test_vendor_invoice_change_refetches_amount_left_unchanged`

---

<a id="e-stk-rcpt-dlv-106"></a>

### E-STK-RCPT-DLV-106 · Vendor total

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Reset `total_vendor_invoices_cost` and add every numeric vendor row amount without rounding.

**Conditions**

- Reset `total_vendor_invoices_cost` and add every numeric vendor row amount without rounding.

**Formula**

`total_vendor_invoices_cost` = sum of vendor amounts

**Evidence** [landed_cost_voucher.py L114–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L114-L117) `LandedCostVoucher.set_total_vendor_invoices_cost`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_claims_add_up_and_are_capped`

---

<a id="e-stk-rcpt-dlv-107"></a>

### E-STK-RCPT-DLV-107 · Draft item ownership

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

For draft rows carrying `purchase_receipt_item` require a matching name under the selected receipt in its corresponding Item table. Skip other rows.

**Conditions**

- For draft rows carrying `purchase_receipt_item` require a matching name under the selected receipt in its corresponding Item table.
- Skip other rows.

**Refused when**

- Missing child or wrong parent reports the incorrect reference and row.

**Edge cases**

- Skip other rows.

**Evidence** [landed_cost_voucher.py L119–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L119-L137) `LandedCostVoucher.validate_line_items`

---

<a id="e-stk-rcpt-dlv-108"></a>

### E-STK-RCPT-DLV-108 · Receipt presence

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Require a nonempty list of receipt references before processing a voucher.

**Conditions**

- Require a nonempty list of receipt references before processing a voucher.

**Refused when**

- An empty list requires a receipt document.

**Evidence** [landed_cost_voucher.py L139–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L139-L141) `LandedCostVoucher.check_mandatory`

---

<a id="e-stk-rcpt-dlv-109"></a>

### E-STK-RCPT-DLV-109 · Receipt eligibility

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Read cached status and company for each reference. Require submission and exact company match in that order.

**Conditions**

- Read cached status and company for each reference.
- Require submission and exact company match in that order.

**Refused when**

- Unsubmitted references require submission.
- Company mismatch identifies actual and required companies.

**Evidence** [landed_cost_voucher.py L143–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L143-L167) `LandedCostVoucher.validate_receipt_documents`

**Tests cited** `TestLandedCostVoucher.test_lcv_validates_company`

---

<a id="e-stk-rcpt-dlv-110"></a>

### E-STK-RCPT-DLV-110 · Stock impact

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Purchase Invoices require `update_stock`. Stock Entries must have Manufacture or Repack purpose. Other receipt types skip these additional checks.

**Conditions**

- Purchase Invoices require `update_stock`.
- Stock Entries must have Manufacture or Repack purpose.
- Other receipt types skip these additional checks.

**Refused when**

- A nonstock invoice requires stock updating.
- Other entry purposes are identified and refused.

**Edge cases**

- Other receipt types skip these additional checks.

**Evidence** [landed_cost_voucher.py L169–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L169-L192) `LandedCostVoucher.validate_receipt_documents`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher_against_purchase_invoice`, `TestLandedCostVoucher.test_lcv_rejects_material_transfer_stock_entry`

---

<a id="e-stk-rcpt-dlv-111"></a>

### E-STK-RCPT-DLV-111 · Existing cost lines

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Require each existing item to carry a receipt name present in the header list and a cost center. Membership compares names alone.

**Conditions**

- Require each existing item to carry a receipt name present in the header list and a cost center.

**Refused when**

- Missing origin requests item retrieval.
- An unlisted name identifies the offending item row.
- Missing cost center identifies row and item.

**Evidence** [landed_cost_voucher.py L194–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L194-L208) `LandedCostVoucher.validate_receipt_documents`

---

<a id="e-stk-rcpt-dlv-112"></a>

### E-STK-RCPT-DLV-112 · Account company

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

After checking account type, compare every cached charge account company against voucher company only under perpetual inventory.

**Conditions**

- After checking account type, compare every cached charge account company against voucher company only under perpetual inventory.

**Settings**

- Company `enable_perpetual_inventory` defaults to off in the lookup for a missing flag. The schema defaults `enable_perpetual_inventory` to enabled.

**Refused when**

- Wrong company reports the account and required company.

**Evidence** [landed_cost_voucher.py L210–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L210-L230) `LandedCostVoucher.validate_expense_accounts`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [company.json L494–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L494-L500) `<module>`

---
