---
title: "E-STK-RCPT-DLV: rules 233 to 352"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 3 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-233"></a>

### E-STK-RCPT-DLV-233 · Direct order totals

`calculation` · trigger `called-by:get_billed_against_so_for_fifo` · applies to Delivery Note · confidence high

Sum requested field per order detail on submitted invoice children without delivery detail whose parent does not update stock. No independent return exclusion applies.

**Conditions**

- Sum requested field per order detail on submitted invoice children without delivery detail whose parent does not update stock.

**Steps**

1. Sum requested field per order detail on submitted invoice children without delivery detail whose parent does not update stock.
2. No independent return exclusion applies.

**Edge cases**

- No independent return exclusion applies.

**Formula**

direct total = sum of selected field

**Evidence** [delivery_note.py L1333–1351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1333-L1351) `get_billed_against_so`

**Tests cited** `TestDeliveryNote.test_return_credit_includes_sales_order_billing`

---

<a id="e-stk-rcpt-dlv-234"></a>

### E-STK-RCPT-DLV-234 · Order delivery sequence

`integration` · trigger `called-by:get_invoiced_qty_based_on_so` · applies to Delivery Note · confidence high

Select submitted nonreturn note children for requested order details with identity, invoice and order links, amount, transaction, stock and returned quantities and conversion. Sort by posting date, time, note name then index.

**Conditions**

- Select submitted nonreturn note children for requested order details with identity, invoice and order links, amount, transaction, stock and returned quantities and conversion.

**Steps**

1. Select submitted nonreturn note children for requested order details with identity, invoice and order links, amount, transaction, stock and returned quantities and conversion.
2. Sort by posting date, time, note name then index.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_so`, `update_billed_amount_based_on_so`.

**Evidence** [delivery_note.py L1354–1381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1354-L1381) `get_delivery_rows_against_so`

**Tests cited** `TestDeliveryNote.test_return_settled_on_split_delivery_with_so_billing`

---

<a id="e-stk-rcpt-dlv-235"></a>

### E-STK-RCPT-DLV-235 · Direct billing totals

`calculation` · trigger `called-by:update_billed_amount_based_on_so` · applies to Delivery Note · confidence high

Sum submitted invoice item amounts by requested delivery detail, returning empty without details.

**Conditions**

- Sum submitted invoice item amounts by requested delivery detail, returning empty without details.

**Edge cases**

- Sum submitted invoice item amounts by requested delivery detail, returning empty without details.

**Formula**

direct amount = sum of amount

**Evidence** [delivery_note.py L1384–1395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1384-L1395) `get_billed_amount_against_dn`

**Tests cited** `TestDeliveryNote.test_dn_billing_status_case1`

---

<a id="e-stk-rcpt-dlv-236"></a>

### E-STK-RCPT-DLV-236 · Direct invoiced units

`calculation` · trigger `called-by:get_invoiced_qty_based_on_so` · applies to Delivery Note · confidence high

Join submitted invoice rows to invoice and delivery child. Include returns only when updating delivery billing. Restrict by populated note and independently by detail list when supplied. Group by delivery detail and factor, dividing summed stock by that factor without explicit zero fallback. An explicitly empty detail list selects no details.

**Conditions**

- Include returns only when updating delivery billing.
- Restrict by populated note and independently by detail list when supplied.
- Group by delivery detail and factor, dividing summed stock by that factor without explicit zero fallback.

**Steps**

1. Join submitted invoice rows to invoice and delivery child.
2. Include returns only when updating delivery billing.
3. Restrict by populated note and independently by detail list when supplied.
4. Group by delivery detail and factor, dividing summed stock by that factor without explicit zero fallback.
5. An explicitly empty detail list selects no details.

**Edge cases**

- Group by delivery detail and factor, dividing summed stock by that factor without explicit zero fallback.
- An explicitly empty detail list selects no details.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_so`, `get_overbilled_qty_of_delivery_rows`, `get_return_billing_percentage`, `get_settled_return_qty`.

**Formula**

qty = sum of `stock_qty` / delivery `conversion_factor`

**Evidence** [delivery_note.py L1398–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1398-L1426) `get_invoiced_qty_against_dn`

**Tests cited** `TestDeliveryNote.test_return_in_stock_uom_is_billed_in_row_uom`

---

<a id="e-stk-rcpt-dlv-237"></a>

### E-STK-RCPT-DLV-237 · Allocate order quantities

`calculation` · trigger `called-by:get_settled_return_qty` · applies to Delivery Note · confidence high

Build stock pools and optionally export invoice credits. In delivery order use factor or one and capacity of stock less returns. For invoice links use lesser of capacity and stock less assigned credits. Otherwise convert direct invoicing to stock and consume positive order pool up to positive remaining capacity. Divide by factor for row quantities.

**Conditions**

- For invoice links use lesser of capacity and stock less assigned credits.
- Otherwise convert direct invoicing to stock and consume positive order pool up to positive remaining capacity.
- Divide by factor for row quantities.

**Steps**

1. Build stock pools and optionally export invoice credits.
2. In delivery order use factor or one and capacity of stock less returns.
3. For invoice links use lesser of capacity and stock less assigned credits.
4. Otherwise convert direct invoicing to stock and consume positive order pool up to positive remaining capacity.
5. Divide by factor for row quantities.

**Edge cases**

- Otherwise convert direct invoicing to stock and consume positive order pool up to positive remaining capacity.

**Formula**

quantity = `billed_stock_qty` / effective factor

**Evidence** [delivery_note.py L1429–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1429-L1464) `get_invoiced_qty_based_on_so`

**Tests cited** `TestDeliveryNote.test_return_settled_on_split_delivery_with_so_billing`, `TestDeliveryNote.test_return_in_another_unit_settled_when_sales_order_billing_goes_to_next_delivery`

---

<a id="e-stk-rcpt-dlv-238"></a>

### E-STK-RCPT-DLV-238 · Invoice mapping totals

`calculation` · trigger `called-by:make_sales_invoice` · applies to Delivery Note · confidence high

Join submitted invoice rows for this delivery to delivery detail. Group by detail and divide sum of invoice quantity times invoice factor by delivery factor, without filtering credit flags.

**Conditions**

- Join submitted invoice rows for this delivery to delivery detail.
- Group by detail and divide sum of invoice quantity times invoice factor by delivery factor, without filtering credit flags.

**Steps**

1. Join submitted invoice rows for this delivery to delivery detail.
2. Group by detail and divide sum of invoice quantity times invoice factor by delivery factor, without filtering credit flags.

**Formula**

qty = sum of converted invoice quantities / delivery `conversion_factor`

**Evidence** [delivery_note.py L1483–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1483-L1499) `get_invoiced_qty_map`

**Tests cited** `TestDeliveryNote.test_sales_invoice_qty_after_return`

---

<a id="e-stk-rcpt-dlv-239"></a>

### E-STK-RCPT-DLV-239 · Return mapping totals

`calculation` · trigger `called-by:make_installation_note` · applies to Delivery Note · confidence high

Join submitted return children of the named delivery to their original rows. For nonpositive quantities group by original name and divide sum of absolute quantities times return factors by original factor.

**Conditions**

- For nonpositive quantities group by original name and divide sum of absolute quantities times return factors by original factor.

**Steps**

1. Join submitted return children of the named delivery to their original rows.
2. For nonpositive quantities group by original name and divide sum of absolute quantities times return factors by original factor.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `make_installation_note`, `make_sales_invoice`.

**Formula**

qty = sum of converted absolute returns / original `conversion_factor`

**Evidence** [delivery_note.py L1502–1529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1502-L1529) `get_returned_qty_map`

**Tests cited** `TestDeliveryNote.test_make_sales_invoice_from_dn_with_returned_qty_duplicate_items`

---

<a id="e-stk-rcpt-dlv-240"></a>

### E-STK-RCPT-DLV-240 · Invoice source

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note · confidence high

Default absent arguments to empty, decode strings and load delivery. Fetch returns and invoiced totals. For linked returns replace invoiced quantity per row by quantity plus creditable remainder considering draft. Otherwise add draft quantities by nonempty delivery detail after parsing string targets.

**Conditions**

- For linked returns replace invoiced quantity per row by quantity plus creditable remainder considering draft.
- Otherwise add draft quantities by nonempty delivery detail after parsing string targets.

**Steps**

1. Default absent arguments to empty, decode strings and load delivery.
2. Fetch returns and invoiced totals.
3. For linked returns replace invoiced quantity per row by quantity plus creditable remainder considering draft.
4. Otherwise add draft quantities by nonempty delivery detail after parsing string targets.

**Refused when**

- Closed deliveries cannot be invoiced.

**Edge cases**

- Default absent arguments to empty, decode strings and load delivery.
- Otherwise add draft quantities by nonempty delivery detail after parsing string targets.

**Evidence** [delivery_note.py L1533–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1533-L1554) `make_sales_invoice`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`

**Tests cited** `TestDeliveryNote.test_mapping_same_dn_twice_is_idempotent`, `TestDeliveryNote.test_credit_note_from_return_covers_only_billed_qty`, `TestDeliveryNote.test_closed_delivery_note_cannot_be_invoiced`

---

<a id="e-stk-rcpt-dlv-241"></a>

### E-STK-RCPT-DLV-241 · Pending delivery quantity

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note · confidence high

Subtract invoiced quantity or zero from source quantity. For positive returned balance decrement its map entry by the preliminary pending amount. Set pending to zero if returns cover it, otherwise subtract the return. Cache by row name and assign target quantity and old name.

**Conditions**

- For positive returned balance decrement its map entry by the preliminary pending amount.
- Set pending to zero if returns cover it, otherwise subtract the return.

**Steps**

1. Subtract invoiced quantity or zero from source quantity.
2. For positive returned balance decrement its map entry by the preliminary pending amount.
3. Set pending to zero if returns cover it, otherwise subtract the return.
4. Cache by row name and assign target quantity and old name.

**Edge cases**

- Subtract invoiced quantity or zero from source quantity.
- Set pending to zero if returns cover it, otherwise subtract the return.

**Formula**

initial `pending_qty` = qty − invoiced quantity

**Evidence** [delivery_note.py L1583–1601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1583-L1601) `make_sales_invoice.get_pending_qty`; [delivery_note.py L1579–1581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1579-L1581) `make_sales_invoice.update_item`

**Tests cited** `TestDeliveryNote.test_make_sales_invoice_from_dn_for_returned_qty`, `TestDeliveryNote.test_make_sales_invoice_from_dn_with_returned_qty_duplicate_items`

---

<a id="e-stk-rcpt-dlv-242"></a>

### E-STK-RCPT-DLV-242 · Invoice mapping

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note · confidence high

Require submitted source. Include selected children or all when filter empty, excluding invoice-linked rows. Keep only positive pending for ordinary deliveries and negative for returns. Copy return flag, delivery and order parent and row references and cost center. Reset taxes unless merging, in which case omit direct mapping. Add sales team with incentives only if empty.

**Conditions**

- Require submitted source.
- Include selected children or all when filter empty, excluding invoice-linked rows.
- Keep only positive pending for ordinary deliveries and negative for returns.
- Reset taxes unless merging, in which case omit direct mapping.
- Add sales team with incentives only if empty.

**Steps**

1. Require submitted source.
2. Include selected children or all when filter empty, excluding invoice-linked rows.
3. Keep only positive pending for ordinary deliveries and negative for returns.
4. Copy return flag, delivery and order parent and row references and cost center.
5. Reset taxes unless merging, in which case omit direct mapping.
6. Add sales team with incentives only if empty.

**Refused when**

- Unsubmitted source fails invoice mapping.

**Edge cases**

- Include selected children or all when filter empty, excluding invoice-linked rows.
- Keep only positive pending for ordinary deliveries and negative for returns.
- Add sales team with incentives only if empty.

**Evidence** [delivery_note.py L1603–1606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1603-L1606) `make_sales_invoice.select_item`; [delivery_note.py L1608–1645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1608-L1645) `make_sales_invoice`

**Tests cited** `TestDeliveryNote.test_delivery_note_made_from_invoice_is_not_billed_again`, `TestDeliveryNote.test_sales_team_disabled_sales_person_carried_over`

---

<a id="e-stk-rcpt-dlv-243"></a>

### E-STK-RCPT-DLV-243 · Invoice completion

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note · confidence high

Disable stock updating, run target defaults and populate order numbers. If rows exist merge taxes when requested then compute totals. Prefer source company address otherwise target company default and fetch related invoice fields when set.

**Conditions**

- If rows exist merge taxes when requested then compute totals.
- Prefer source company address otherwise target company default and fetch related invoice fields when set.

**Steps**

1. Disable stock updating, run target defaults and populate order numbers.
2. If rows exist merge taxes when requested then compute totals.
3. Prefer source company address otherwise target company default and fetch related invoice fields when set.

**Refused when**

- Empty target reports no remaining unbilled and unreturned rows.

**Edge cases**

- Prefer source company address otherwise target company default and fetch related invoice fields when set.

**Evidence** [delivery_note.py L1556–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1556-L1577) `make_sales_invoice.set_missing_values`

**Tests cited** `TestDeliveryNote.test_mapping_same_dn_twice_is_idempotent`

---

<a id="e-stk-rcpt-dlv-244"></a>

### E-STK-RCPT-DLV-244 · Payment terms

`defaulting` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice` · applies to Delivery Note · confidence high

Returns enable billed amount rollback on the order. Otherwise when the linked order has terms and automatic fetching is off copy its template and derive due date from posting date, customer, company and template. With automatic fetching generate a payment schedule. Otherwise leave terms untouched.

**Conditions**

- Otherwise when the linked order has terms and automatic fetching is off copy its template and derive due date from posting date, customer, company and template.
- With automatic fetching generate a payment schedule.
- Otherwise leave terms untouched.

**Steps**

1. Returns enable billed amount rollback on the order.
2. Otherwise when the linked order has terms and automatic fetching is off copy its template and derive due date from posting date, customer, company and template.
3. With automatic fetching generate a payment schedule.
4. Otherwise leave terms untouched.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms` selects automatic scheduling. The schema defaults `automatically_fetch_payment_terms` to disabled.

**Edge cases**

- Otherwise when the linked order has terms and automatic fetching is off copy its template and derive due date from posting date, customer, company and template.
- Otherwise leave terms untouched.

**Evidence** [delivery_note.py L1647–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1647-L1675) `make_sales_invoice`; [accounts_settings.json L217–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L223) `<module>`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestDeliveryNote.test_sales_order_per_billed_after_credit_note_from_return_dn`

---

<a id="e-stk-rcpt-dlv-245"></a>

### E-STK-RCPT-DLV-245 · Create trip stop

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_delivery_trip` · applies to Delivery Note · confidence high

Reject only cancelled sources here. Create a company trip if no target supplied. Map header alone to a stop with note, contact and contact display, preferring shipping link and display independently over customer address and display.

**Conditions**

- Reject only cancelled sources here.
- Create a company trip if no target supplied.
- Map header alone to a stop with note, contact and contact display, preferring shipping link and display independently over customer address and display.

**Steps**

1. Reject only cancelled sources here.
2. Create a company trip if no target supplied.
3. Map header alone to a stop with note, contact and contact display, preferring shipping link and display independently over customer address and display.

**Refused when**

- Cancelled notes cannot create stops.

**Edge cases**

- Create a company trip if no target supplied.

**Evidence** [delivery_note.py L1679–1712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1679-L1712) `make_delivery_trip`; [delivery_note.py L1690–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1690-L1692) `make_delivery_trip.update_address`

**Tests cited** `TestDeliveryNote.test_delivery_trip`, `TestDeliveryTrip.test_mapping_drops_placeholder_stop`

---

<a id="e-stk-rcpt-dlv-246"></a>

### E-STK-RCPT-DLV-246 · Installation remainder

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_installation_note` · applies to Delivery Note · confidence high

From submitted notes include rows with installed quantity below quantity less returned units. Map previous row, parent and type. Subtract both returned and installed quantities. Preserve empty serial text or join valid serials excluding returned ones in sequence.

**Conditions**

- From submitted notes include rows with installed quantity below quantity less returned units.

**Steps**

1. From submitted notes include rows with installed quantity below quantity less returned units.
2. Map previous row, parent and type.
3. Subtract both returned and installed quantities.
4. Preserve empty serial text or join valid serials excluding returned ones in sequence.

**Refused when**

- Unsubmitted notes fail mapping.

**Edge cases**

- Preserve empty serial text or join valid serials excluding returned ones in sequence.

**Formula**

qty = source qty − returned quantity − `installed_qty`

**Evidence** [delivery_note.py L1716–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1716-L1754) `make_installation_note`; [delivery_note.py L1725–1732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1725-L1732) `make_installation_note.update_item`

---

<a id="e-stk-rcpt-dlv-247"></a>

### E-STK-RCPT-DLV-247 · Create slip

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_packing_slip` · applies to Delivery Note · confidence high

Require draft. Map name and letterhead. Include partially or wholly unpacked ordinary rows excluding enabled bundle parents, plus unpacked packed rows. Copy code, name, batch, description and remaining quantity. Map ordinary unit to stock unit and source names to `dn_detail` or `pi_detail` respectively. Apply slip defaults.

**Conditions**

- Require draft.

**Steps**

1. Require draft.
2. Map name and letterhead.
3. Include partially or wholly unpacked ordinary rows excluding enabled bundle parents, plus unpacked packed rows.
4. Copy code, name, batch, description and remaining quantity.
5. Map ordinary unit to stock unit and source names to `dn_detail` or `pi_detail` respectively.
6. Apply slip defaults.

**Refused when**

- Nondraft notes fail mapping.

**Formula**

qty = source qty − `packed_qty`

**Evidence** [delivery_note.py L1758–1809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1758-L1809) `make_packing_slip`; [delivery_note.py L1762–1763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1762-L1763) `make_packing_slip.update_item`

**Tests cited** `TestPackingSlip.test_packing_slip`, `TestPackingSlipReferences.test_net_weight_uses_uom_conversion`

---

<a id="e-stk-rcpt-dlv-248"></a>

### E-STK-RCPT-DLV-248 · Shipment origin

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_shipment` · applies to Delivery Note · confidence high

Map submitted nonreturns only. Set goods value and appended note total from base grand total, company and company address with display to pickup, customer and contact link and email to destination. Use session user as pickup person with email and display of full name, email when present and phone or mobile.

**Conditions**

- Map submitted nonreturns only.
- Set goods value and appended note total from base grand total, company and company address with display to pickup, customer and contact link and email to destination.
- Use session user as pickup person with email and display of full name, email when present and phone or mobile.

**Steps**

1. Map submitted nonreturns only.
2. Set goods value and appended note total from base grand total, company and company address with display to pickup, customer and contact link and email to destination.
3. Use session user as pickup person with email and display of full name, email when present and phone or mobile.

**Refused when**

- Draft, cancelled or return notes fail shipment mapping.

**Evidence** [delivery_note.py L1813–1813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1813-L1813) `make_shipment`; [delivery_note.py L1814–1834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1814-L1834) `make_shipment.postprocess`; [delivery_note.py L1863–1885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1863-L1885) `make_shipment`

**Tests cited** `TestShipment.test_shipment_from_delivery_note`, `TestShipment.test_shipment_from_multi_item_delivery_note`, `TestShipment.test_return_delivery_note_cannot_be_shipped`

---

<a id="e-stk-rcpt-dlv-249"></a>

### E-STK-RCPT-DLV-249 · Shipment destination

`defaulting` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_shipment` · applies to Delivery Note · confidence high

Use source contact or first primary linked customer contact falling back to first unordered link. When present prefer existing display else name plus available email and phone or mobile. Fill missing destination email and write contact. Prefer shipping address link and display together over customer pair.

**Conditions**

- When present prefer existing display else name plus available email and phone or mobile.

**Steps**

1. Use source contact or first primary linked customer contact falling back to first unordered link.
2. When present prefer existing display else name plus available email and phone or mobile.
3. Fill missing destination email and write contact.
4. Prefer shipping address link and display together over customer pair.

**Edge cases**

- Fill missing destination email and write contact.

**Evidence** [delivery_note.py L1813–1814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1813-L1814) `make_shipment`; [delivery_note.py L1836–1861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1836-L1861) `make_shipment.postprocess`; [contact.py L346–368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.py#L346-L368) `get_default_contact`

**Tests cited** `TestShipment.test_shipment_from_delivery_note`

---

<a id="e-stk-rcpt-dlv-250"></a>

### E-STK-RCPT-DLV-250 · Sales return header

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_return` · applies to Delivery Note · confidence high

Map a submitted note into the same type for rows with quantity or rejected quantity. Flag return, link original, disable pricing rules and clear rule list. Set default sales return warehouse, negate Actual taxes, payment amounts, populated discount and packed quantities. Link packed originals and replace parent references by mapped indices. Override packed warehouses when configured and recompute taxes and totals.

**Conditions**

- Map a submitted note into the same type for rows with quantity or rejected quantity.
- Override packed warehouses when configured and recompute taxes and totals.

**Steps**

1. Map a submitted note into the same type for rows with quantity or rejected quantity.
2. Flag return, link original, disable pricing rules and clear rule list.
3. Set default sales return warehouse, negate Actual taxes, payment amounts, populated discount and packed quantities.
4. Link packed originals and replace parent references by mapped indices.
5. Override packed warehouses when configured and recompute taxes and totals.

**Settings**

- Company `default_warehouse_for_sales_return` supplies return warehouse. The schema declares no explicit default for `default_warehouse_for_sales_return`.

**Refused when**

- An unsubmitted source fails return mapping.

**Evidence** [delivery_note.py L1889–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1889-L1892) `make_sales_return`; [sales_and_purchase_return.py L828–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L828-L834) `make_return_doc`; [sales_and_purchase_return.py L846–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L846-L852) `make_return_doc`; [sales_and_purchase_return.py L865–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L865-L867) `make_return_doc`; [sales_and_purchase_return.py L878–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L878-L880) `make_return_doc`; [sales_and_purchase_return.py L919–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L919-L940) `make_return_doc`; [sales_and_purchase_return.py L1152–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1152-L1193) `make_return_doc`; [company.json L275–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L275-L281) `<module>`

**Tests cited** `TestDeliveryNote.test_sales_return_for_non_bundled_items_partial`, `TestDeliveryNote.test_return_entire_bundled_items`

---

<a id="e-stk-rcpt-dlv-251"></a>

### E-STK-RCPT-DLV-251 · Sales return items

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_return` · applies to Delivery Note · confidence high

Clear row pricing rules. Use prior returns for this document, customer and row. Return negative remaining converted quantity and separately negate stored stock less previously returned stock. Preserve order and invoice references, order detail, expense, cost center and target, set original delivery detail and override warehouse when configured.

**Conditions**

- Use prior returns for this document, customer and row.
- Preserve order and invoice references, order detail, expense, cost center and target, set original delivery detail and override warehouse when configured.

**Steps**

1. Clear row pricing rules.
2. Use prior returns for this document, customer and row.
3. Return negative remaining converted quantity and separately negate stored stock less previously returned stock.
4. Preserve order and invoice references, order detail, expense, cost center and target, set original delivery detail and override warehouse when configured.

**Edge cases**

- Return negative remaining converted quantity and separately negate stored stock less previously returned stock.

**Formula**

`stock_qty` = negative original stock plus previously returned stock

**Evidence** [delivery_note.py L1889–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1889-L1892) `make_sales_return`; [sales_and_purchase_return.py L942–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L944) `make_return_doc`; [sales_and_purchase_return.py L1026–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1026-L1044) `make_return_doc`; [sales_and_purchase_return.py L784–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L797) `get_stock_qty_left_to_return`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_stock_qty`, `TestDeliveryNote.test_returns_of_parts_of_a_delivery_put_back_only_its_stock_qty`, `TestDeliveryNote.test_internal_return_keeps_target_warehouse`

---

<a id="e-stk-rcpt-dlv-252"></a>

### E-STK-RCPT-DLV-252 · Return unit precision

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_return` · applies to Delivery Note · confidence high

Compute remaining stock from source field times factor or one less earlier returns in stock units. If transaction unit differs from stock unit, divide by factor and round at quantity precision. Switch to stock unit if any result violates whole units or fails to multiply back at stock precision. Divide rate, list rate, discount, rate with margin and amount-type margin by old factor at each field precision before setting factor one. Negate remaining quantities divided by effective factor rounded at each field precision.

**Conditions**

- If transaction unit differs from stock unit, divide by factor and round at quantity precision.
- Switch to stock unit if any result violates whole units or fails to multiply back at stock precision.
- Divide rate, list rate, discount, rate with margin and amount-type margin by old factor at each field precision before setting factor one.

**Steps**

1. Compute remaining stock from source field times factor or one less earlier returns in stock units.
2. If transaction unit differs from stock unit, divide by factor and round at quantity precision.
3. Switch to stock unit if any result violates whole units or fails to multiply back at stock precision.
4. Divide rate, list rate, discount, rate with margin and amount-type margin by old factor at each field precision before setting factor one.
5. Negate remaining quantities divided by effective factor rounded at each field precision.

**Formula**

return quantity = negative rounded remaining stock / effective factor

**Evidence** [delivery_note.py L1889–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1889-L1892) `make_sales_return`; [sales_and_purchase_return.py L784–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L825) `get_stock_qty_left_to_return`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_rounded_stock_qty`, `TestDeliveryNote.test_return_of_a_bundle_whose_stock_qty_rounds`

---

<a id="e-stk-rcpt-dlv-253"></a>

### E-STK-RCPT-DLV-253 · Return serial fields

`defaulting` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_return` · applies to Delivery Note · confidence high

Clear serial and batch when bundle mode excludes legacy fields. Enable legacy for populated serial or batch without bundle. For bundled legacy rows without serial or a batch sufficient for a nonserialized item disable legacy and clear both. For tracked legacy items subtract submitted returns against the same original and row separately from ordinary and rejected serial sets. Write newline lists only for nonempty differences.

**Conditions**

- Clear serial and batch when bundle mode excludes legacy fields.
- Enable legacy for populated serial or batch without bundle.
- For bundled legacy rows without serial or a batch sufficient for a nonserialized item disable legacy and clear both.
- For tracked legacy items subtract submitted returns against the same original and row separately from ordinary and rejected serial sets.
- Write newline lists only for nonempty differences.

**Steps**

1. Clear serial and batch when bundle mode excludes legacy fields.
2. Enable legacy for populated serial or batch without bundle.
3. For bundled legacy rows without serial or a batch sufficient for a nonserialized item disable legacy and clear both.
4. For tracked legacy items subtract submitted returns against the same original and row separately from ordinary and rejected serial sets.
5. Write newline lists only for nonempty differences.

**Evidence** [delivery_note.py L1889–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1889-L1892) `make_sales_return`; [sales_and_purchase_return.py L1071–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1071-L1150) `make_return_doc`

**Tests cited** `TestDeliveryNote.test_delivery_note_return_against_denormalized_serial_no`, `TestDeliveryNote.test_sales_return_against_serial_batch_bundle`, `TestDeliveryNote.test_sales_return_of_serial_batch_item_delivered_with_only_batch_no`

---

<a id="e-stk-rcpt-dlv-254"></a>

### E-STK-RCPT-DLV-254 · Close or reopen

`permission` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.update_delivery_note_status` · applies to Delivery Note · confidence high

Require submit permission on the lazy delivery record and submitted status before applying requested status and notifying.

**Conditions**

- Require submit permission on the lazy delivery record and submitted status before applying requested status and notifying.

**Refused when**

- Missing submit access denies the request.
- Draft and cancelled records cannot be closed or reopened.

**Evidence** [delivery_note.py L1896–1902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1896-L1902) `update_delivery_note_status`

**Tests cited** `TestDeliveryNote.test_closed_delivery_note`

---

<a id="e-stk-rcpt-dlv-255"></a>

### E-STK-RCPT-DLV-255 · Internal receipt request

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_inter_company_purchase_receipt` · applies to Delivery Note · confidence high

Map delivery to purchase receipt with target warehouse becoming source, reversing direction for receipts. Validate internal trade and derive target company and party. Only receipt sources collect accepted returns.

**Conditions**

- Map delivery to purchase receipt with target warehouse becoming source, reversing direction for receipts.
- Only receipt sources collect accepted returns.

**Steps**

1. Map delivery to purchase receipt with target warehouse becoming source, reversing direction for receipts.
2. Validate internal trade and derive target company and party.
3. Only receipt sources collect accepted returns.

**Evidence** [delivery_note.py L1906–1907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1906-L1907) `make_inter_company_purchase_receipt`; [delivery_note.py L1910–1933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1910-L1933) `make_inter_company_transaction`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_converts_returned_stock_qty`, `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`

---

<a id="e-stk-rcpt-dlv-256"></a>

### E-STK-RCPT-DLV-256 · Internal target defaults

`integration` · trigger `called-by:make_inter_company_purchase_receipt` · applies to Delivery Note · confidence high

Reset both conversion rates to zero before target defaults and purchase references. When taxes are empty but a template exists append purchase template charges for receipts and sales template charges otherwise.

**Conditions**

- Reset both conversion rates to zero before target defaults and purchase references.
- When taxes are empty but a template exists append purchase template charges for receipts and sales template charges otherwise.

**Steps**

1. Reset both conversion rates to zero before target defaults and purchase references.
2. When taxes are empty but a template exists append purchase template charges for receipts and sales template charges otherwise.

**Refused when**

- An empty delivery target reports all items delivered.
- An empty receipt target reports all items received.

**Edge cases**

- Reset both conversion rates to zero before target defaults and purchase references.
- When taxes are empty but a template exists append purchase template charges for receipts and sales template charges otherwise.

**Evidence** [delivery_note.py L1910–1918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1910-L1918) `make_inter_company_transaction`; [delivery_note.py L1935–1953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1935-L1953) `make_inter_company_transaction.set_missing_values`

---

<a id="e-stk-rcpt-dlv-257"></a>

### E-STK-RCPT-DLV-257 · Internal receipt addresses

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Delivery Note · confidence high

Set source invoice reference and clear inapplicable terms. For receipt target set company, internal supplier, source reference and selling list as buying list. Only copy addresses with matching Address dynamic links to supplier for source company address and to target company for dispatch, shipping and customer addresses, mapping to supplier, dispatch, shipping and billing respectively. Refresh supplier taxes with supplier and shipping addresses.

**Conditions**

- For receipt target set company, internal supplier, source reference and selling list as buying list.
- Only copy addresses with matching Address dynamic links to supplier for source company address and to target company for dispatch, shipping and customer addresses, mapping to supplier, dispatch, shipping and billing respectively.
- Refresh supplier taxes with supplier and shipping addresses.

**Steps**

1. Set source invoice reference and clear inapplicable terms.
2. For receipt target set company, internal supplier, source reference and selling list as buying list.
3. Only copy addresses with matching Address dynamic links to supplier for source company address and to target company for dispatch, shipping and customer addresses, mapping to supplier, dispatch, shipping and billing respectively.
4. Refresh supplier taxes with supplier and shipping addresses.

**Evidence** [delivery_note.py L1955–2015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1955-L2015) `make_inter_company_transaction.update_details`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`

---

<a id="e-stk-rcpt-dlv-258"></a>

### E-STK-RCPT-DLV-258 · Internal delivery addresses

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Delivery Note · confidence high

Set invoice reference and clear inapplicable terms. Set company, internal customer, source reference and buying list as selling list. Initially copy supplier address as company address and refresh display if company linked. A customer-linked shipping address fills both shipping and customer address pairs. Refresh taxes with customer, company and shipping addresses.

**Conditions**

- Initially copy supplier address as company address and refresh display if company linked.
- Refresh taxes with customer, company and shipping addresses.

**Steps**

1. Set invoice reference and clear inapplicable terms.
2. Set company, internal customer, source reference and buying list as selling list.
3. Initially copy supplier address as company address and refresh display if company linked.
4. A customer-linked shipping address fills both shipping and customer address pairs.
5. Refresh taxes with customer, company and shipping addresses.

**Evidence** [delivery_note.py L1955–1969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1955-L1969) `make_inter_company_transaction.update_details`; [delivery_note.py L2016–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2016-L2051) `make_inter_company_transaction.update_details`

---

<a id="e-stk-rcpt-dlv-259"></a>

### E-STK-RCPT-DLV-259 · Internal pending rows

`calculation` · trigger `called-by:make_inter_company_transaction` · applies to Delivery Note · confidence high

Require positive pending quantity. For purchase receipts subtract accepted returns by source row. For deliveries subtract returned stock divided by factor or one and already received quantity. Set pending quantity, enable legacy fields when explicitly used or serial or batch exists without bundle, and remove foreign item tax templates.

**Conditions**

- Require positive pending quantity.
- For purchase receipts subtract accepted returns by source row.
- For deliveries subtract returned stock divided by factor or one and already received quantity.
- Set pending quantity, enable legacy fields when explicitly used or serial or batch exists without bundle, and remove foreign item tax templates.

**Steps**

1. Require positive pending quantity.
2. For purchase receipts subtract accepted returns by source row.
3. For deliveries subtract returned stock divided by factor or one and already received quantity.
4. Set pending quantity, enable legacy fields when explicitly used or serial or batch exists without bundle, and remove foreign item tax templates.

**Formula**

delivery pending = qty − `returned_qty` / effective `conversion_factor` − `received_qty`

**Evidence** [delivery_note.py L2053–2066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2053-L2066) `make_inter_company_transaction.update_item`; [delivery_note.py L2099–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2099-L2103) `has_pending_inter_company_qty`; [delivery_note.py L2106–2109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2106-L2109) `get_accepted_returned_qty`; [delivery_note.py L2112–2114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2112-L2114) `get_pending_receipt_qty`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_converts_returned_stock_qty`, `TestDeliveryNote.test_inter_company_receipt_excludes_returned_qty`, `TestDeliveryNote.test_inter_company_receipt_return_reopens_delivery_note_row`

---

<a id="e-stk-rcpt-dlv-260"></a>

### E-STK-RCPT-DLV-260 · Internal mapping exclusions

`integration` · trigger `called-by:make_inter_company_purchase_receipt` · applies to Delivery Note · confidence high

Require submitted source and exclude warehouse default, party tax and withholding fields, address and contact displays and contact details, shipping and dispatch addresses, payment template and language. Exclude ordinary warehouse and bundle parents. Carry directional warehouse, name as `delivery_note_item`, order links and material request with case-sensitive `Material_request_item` source. Map packed children separately for delivery sources.

**Conditions**

- Require submitted source and exclude warehouse default, party tax and withholding fields, address and contact displays and contact details, shipping and dispatch addresses, payment template and language.
- Exclude ordinary warehouse and bundle parents.
- Carry directional warehouse, name as `delivery_note_item`, order links and material request with case-sensitive `Material_request_item` source.
- Map packed children separately for delivery sources.

**Steps**

1. Require submitted source and exclude warehouse default, party tax and withholding fields, address and contact displays and contact details, shipping and dispatch addresses, payment template and language.
2. Exclude ordinary warehouse and bundle parents.
3. Carry directional warehouse, name as `delivery_note_item`, order links and material request with case-sensitive `Material_request_item` source.
4. Map packed children separately for delivery sources.

**Refused when**

- Unsubmitted sources fail internal mapping.

**Evidence** [delivery_note.py L2068–2096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2068-L2096) `make_inter_company_transaction`; [party.py L56–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L56-L70) `<module>`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`

---

<a id="e-stk-rcpt-dlv-261"></a>

### E-STK-RCPT-DLV-261 · Internal components

`integration` · trigger `called-by:make_inter_company_transaction` · applies to Delivery Note · confidence high

For packed rows belonging to known bundle parents with positive pending quantity map target to source warehouse, omit warehouse and store original packed name. Assign pending quantity, numeric incoming rate as rate and legacy mode for any legacy flag, serial or batch.

**Conditions**

- For packed rows belonging to known bundle parents with positive pending quantity map target to source warehouse, omit warehouse and store original packed name.
- Assign pending quantity, numeric incoming rate as rate and legacy mode for any legacy flag, serial or batch.

**Steps**

1. For packed rows belonging to known bundle parents with positive pending quantity map target to source warehouse, omit warehouse and store original packed name.
2. Assign pending quantity, numeric incoming rate as rate and legacy mode for any legacy flag, serial or batch.

**Evidence** [delivery_note.py L2117–2131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2117-L2131) `get_component_receipt_map`; [delivery_note.py L2118–2122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2118-L2122) `get_component_receipt_map.update_component`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`

---

<a id="e-stk-rcpt-dlv-262"></a>

### E-STK-RCPT-DLV-262 · Remaining components

`calculation` · trigger `called-by:get_component_receipt_map` · applies to Delivery Note · confidence high

Use parent stock quantity or transaction quantity. Return zero for zero basis. Multiply component quantity by retained parent fraction then subtract already received component quantity. The retained fraction is one less the returned parent quantity divided by the chosen basis.

**Conditions**

- Return zero for zero basis.

**Steps**

1. Use parent stock quantity or transaction quantity.
2. Return zero for zero basis.
3. Multiply component quantity by retained parent fraction then subtract already received component quantity.
4. The retained fraction is one less the returned parent quantity divided by the chosen basis.

**Edge cases**

- Return zero for zero basis.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_component_receipt_map`, `get_component_receipt_map.update_component`.

**Formula**

pending = packed qty × (one − `returned_qty` / `bundle_qty`) − `received_qty`

**Evidence** [delivery_note.py L2134–2140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2134-L2140) `get_pending_component_qty`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`

---

<a id="e-stk-rcpt-dlv-263"></a>

### E-STK-RCPT-DLV-263 · Delivery setup

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

Fetch customer tax identifier and initialize sales taxes, accounting dimensions, posting checks and warehouses. Restrict transporters to flagged suppliers and drivers by transporter. Under perpetual inventory expose company nongroup cost centers and profit and loss accounts, refreshing dimensions on company change. Propagate expense across rows. Forbid manual packed row addition or deletion. Mark submitted or sufficiently stocked items green, others orange.

**Steps**

1. Fetch customer tax identifier and initialize sales taxes, accounting dimensions, posting checks and warehouses.
2. Restrict transporters to flagged suppliers and drivers by transporter.
3. Under perpetual inventory expose company nongroup cost centers and profit and loss accounts, refreshing dimensions on company change.
4. Propagate expense across rows.
5. Forbid manual packed row addition or deletion.
6. Mark submitted or sufficiently stocked items green, others orange.

**Evidence** [delivery_note.js L4–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L4-L75) `<module>`; [delivery_note.js L128–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L128-L145) `<module>`; [delivery_note.js L451–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L451-L468) `<module>`

---

<a id="e-stk-rcpt-dlv-264"></a>

### E-STK-RCPT-DLV-264 · Credit and internal actions

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

Offer credit creation on submitted returns not exactly 100 percent billed with invoice creation access. Offer purchase receipt creation for submitted internal customers without cross-company link and with receipt create access, distinguishing same-company transfers.

**Conditions**

- Offer credit creation on submitted returns not exactly 100 percent billed with invoice creation access.
- Offer purchase receipt creation for submitted internal customers without cross-company link and with receipt create access, distinguishing same-company transfers.

**Steps**

1. Offer credit creation on submitted returns not exactly 100 percent billed with invoice creation access.
2. Offer purchase receipt creation for submitted internal customers without cross-company link and with receipt create access, distinguishing same-company transfers.

**Evidence** [delivery_note.js L81–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L81-L126) `<module>`

---

<a id="e-stk-rcpt-dlv-265"></a>

### E-STK-RCPT-DLV-265 · Import orders

`integration` · trigger `client` · applies to Delivery Note · confidence high

For writable nonreturn drafts with order read and either new or nonclosed status, import reserved stock by customer. Limit to submitted company orders outside Closed and On Hold below 99.99 percent delivered and matching project when set. Allow selection of item rows.

**Conditions**

- For writable nonreturn drafts with order read and either new or nonclosed status, import reserved stock by customer.
- Limit to submitted company orders outside Closed and On Hold below 99.99 percent delivered and matching project when set.

**Steps**

1. For writable nonreturn drafts with order read and either new or nonclosed status, import reserved stock by customer.
2. Limit to submitted company orders outside Closed and On Hold below 99.99 percent delivered and matching project when set.
3. Allow selection of item rows.

**Refused when**

- Missing customer blocks import.

**Evidence** [delivery_note.js L146–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L146-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-266"></a>

### E-STK-RCPT-DLV-266 · Import picks

`integration` · trigger `client` · applies to Delivery Note · confidence high

For writable nonreturn nonclosed drafts with pick read, require a fixed customer, optionally filter submitted orders of that customer outside closed and fully delivered delivery states, and query picks by company allowing location selection.

**Conditions**

- For writable nonreturn nonclosed drafts with pick read, require a fixed customer, optionally filter submitted orders of that customer outside closed and fully delivered delivery states, and query picks by company allowing location selection.

**Refused when**

- Missing customer blocks pick import.

**Evidence** [delivery_note.js L191–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L191-L241) `<module>`

---

<a id="e-stk-rcpt-dlv-267"></a>

### E-STK-RCPT-DLV-267 · Fulfilment actions

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

For nonclosed nonreturns offer shipment, return and trip on submitted notes with respective create rights. Installation also needs percent installed rounded to two places below 100. Saved drafts offer slips only with unpacked flag and create permission.

**Conditions**

- For nonclosed nonreturns offer shipment, return and trip on submitted notes with respective create rights.
- Saved drafts offer slips only with unpacked flag and create permission.

**Steps**

1. For nonclosed nonreturns offer shipment, return and trip on submitted notes with respective create rights.
2. Installation also needs percent installed rounded to two places below 100.
3. Saved drafts offer slips only with unpacked flag and create permission.

**Evidence** [delivery_note.js L243–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L243-L306) `<module>`

---

<a id="e-stk-rcpt-dlv-268"></a>

### E-STK-RCPT-DLV-268 · Billing and status actions

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

Request both previews. Above draft show stock ledger and general ledger for perpetual inventory. Submit rights allow closing nonclosed positive-status notes or reopening submitted closed ones using Submitted and reloading on success. Offer invoices only on submitted nonreturn open notes below 100 billed, not exactly 100 returned, without any invoice-linked item and with invoice create access.

**Conditions**

- Above draft show stock ledger and general ledger for perpetual inventory.
- Offer invoices only on submitted nonreturn open notes below 100 billed, not exactly 100 returned, without any invoice-linked item and with invoice create access.

**Steps**

1. Request both previews.
2. Above draft show stock ledger and general ledger for perpetual inventory.
3. Submit rights allow closing nonclosed positive-status notes or reopening submitted closed ones using Submitted and reloading on success.
4. Offer invoices only on submitted nonreturn open notes below 100 billed, not exactly 100 returned, without any invoice-linked item and with invoice create access.

**Evidence** [delivery_note.js L308–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L308-L366) `<module>`; [delivery_note.js L425–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L425-L446) `<module>`

---

<a id="e-stk-rcpt-dlv-269"></a>

### E-STK-RCPT-DLV-269 · Sales grid defaults

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

New rows take header project else first row project. Terms selection reloads terms and both grids initialize serial controls. Amount suppression hides currency, rate, discounts, list price, amount and taxes. Disabling tests the same metadata objects so hidden values may remain and percentage and list price are never reset here.

**Steps**

1. New rows take header project else first row project.
2. Terms selection reloads terms and both grids initialize serial controls.
3. Amount suppression hides currency, rate, discounts, list price, amount and taxes.
4. Disabling tests the same metadata objects so hidden values may remain and percentage and list price are never reset here.

**Evidence** [delivery_note.js L376–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L376-L383) `<module>`; [delivery_note.js L413–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L413-L423) `<module>`; [delivery_note.js L470–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L470-L491) `<module>`

---

<a id="e-stk-rcpt-dlv-270"></a>

### E-STK-RCPT-DLV-270 · Delivery indicators

`state` · trigger `client` · applies to Delivery Note · confidence high

Prioritize flagged Return in gray, Closed green and Return Issued gray. Otherwise show raw zero billed orange, two-place billed strictly between zero and 100 yellow and exactly 100 green.

**Conditions**

- Otherwise show raw zero billed orange, two-place billed strictly between zero and 100 yellow and exactly 100 green.

**Steps**

1. Prioritize flagged Return in gray, Closed green and Return Issued gray.
2. Otherwise show raw zero billed orange, two-place billed strictly between zero and 100 yellow and exactly 100 green.

**Edge cases**

- Otherwise show raw zero billed orange, two-place billed strictly between zero and 100 yellow and exactly 100 green.

**Evidence** [delivery_note_list.js L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note_list.js#L1-L28) `<module>`

---

<a id="e-stk-rcpt-dlv-271"></a>

### E-STK-RCPT-DLV-271 · Bulk delivery actions

`automation` · trigger `client` · applies to Delivery Note · confidence high

Gate each action by target create rights. With selected notes create a trip using first company, clear stops, map all names and synchronize, mark dirty and refresh on success. Delegate invoice and packing slip creation to bulk processing.

**Conditions**

- With selected notes create a trip using first company, clear stops, map all names and synchronize, mark dirty and refresh on success.

**Steps**

1. Gate each action by target create rights.
2. With selected notes create a trip using first company, clear stops, map all names and synchronize, mark dirty and refresh on success.
3. Delegate invoice and packing slip creation to bulk processing.

**Evidence** [delivery_note_list.js L29–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note_list.js#L29-L78) `<module>`

---

<a id="e-stk-rcpt-dlv-272"></a>

### E-STK-RCPT-DLV-272 · Purchase order receipt basis

`calculation` · trigger `called-by:PurchaseReceipt.__init__` · applies to Purchase Receipt · confidence high

Combine received quantity times conversion factor by `purchase_order_item` with stock-updating invoice quantities by `po_detail`. Convert to target units, compare against ordered quantity with receipt overflow and track `per_received`.

**Conditions**

- Combine received quantity times conversion factor by `purchase_order_item` with stock-updating invoice quantities by `po_detail`.
- Convert to target units, compare against ordered quantity with receipt overflow and track `per_received`.

**Steps**

1. Combine received quantity times conversion factor by `purchase_order_item` with stock-updating invoice quantities by `po_detail`.
2. Convert to target units, compare against ordered quantity with receipt overflow and track `per_received`.

**Formula**

source stock = `received_qty` × `conversion_factor`

**Evidence** [purchase_receipt.py L171–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L171-L191) `PurchaseReceipt.__init__`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_received_qty`, `TestPurchaseReceipt.test_receipt_progress_with_another_conversion_factor`

---

<a id="e-stk-rcpt-dlv-273"></a>

### E-STK-RCPT-DLV-273 · Request progress

`calculation` · trigger `called-by:PurchaseReceipt.__init__` · applies to Purchase Receipt · confidence high

Use quantity times conversion factor for receipts and stock-updating invoices joined by `material_request_item`. Compare to stock quantity and update request `per_received` without overflow validation. Round total to target precision for editable purchase stock units or whole stock units.

**Conditions**

- Use quantity times conversion factor for receipts and stock-updating invoices joined by `material_request_item`.
- Compare to stock quantity and update request `per_received` without overflow validation.
- Round total to target precision for editable purchase stock units or whole stock units.

**Steps**

1. Use quantity times conversion factor for receipts and stock-updating invoices joined by `material_request_item`.
2. Compare to stock quantity and update request `per_received` without overflow validation.
3. Round total to target precision for editable purchase stock units or whole stock units.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` requests rounding. The schema defaults `allow_to_edit_stock_uom_qty_for_purchase` to disabled.

**Evidence** [purchase_receipt.py L192–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L192-L208) `PurchaseReceipt.__init__`; [buying_controller.py L2290–2301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2290-L2301) `get_received_stock_qty_status_args`; [stock_settings.json L389–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L389-L395) `<module>`

**Tests cited** `TestPurchaseReceipt.test_receipt_progress_after_return_in_stock_uom`

---

<a id="e-stk-rcpt-dlv-274"></a>

### E-STK-RCPT-DLV-274 · Incoming references

`state` · trigger `called-by:PurchaseReceipt.__init__` · applies to Purchase Receipt · confidence high

Apply `received_qty` against quantity on linked invoice, delivery note and delivery packed children by their respective row names. Configure receipt overflow and invoice parent `per_received`.

**Steps**

1. Apply `received_qty` against quantity on linked invoice, delivery note and delivery packed children by their respective row names.
2. Configure receipt overflow and invoice parent `per_received`.

**Evidence** [purchase_receipt.py L209–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L209-L241) `PurchaseReceipt.__init__`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_return_reopens_delivery_note_row`, `TestPurchaseReceipt.test_pr_status_based_on_invoices_with_update_stock`

---

<a id="e-stk-rcpt-dlv-275"></a>

### E-STK-RCPT-DLV-275 · Return progress

`calculation` · trigger `called-by:PurchaseReceipt.on_cancel` · applies to Purchase Receipt · confidence high

On each prior-status update for numeric returns append rules before inherited processing. For orders combine negative converted accepted quantity of returns and stock-updating invoice returns in order units. For original receipt detail compare negative converted received quantity to received stock and track return percentage. Round total for stock, assets, editable purchase stock quantities or whole stock units.

**Conditions**

- On each prior-status update for numeric returns append rules before inherited processing.
- For orders combine negative converted accepted quantity of returns and stock-updating invoice returns in order units.
- For original receipt detail compare negative converted received quantity to received stock and track return percentage.
- Round total for stock, assets, editable purchase stock quantities or whole stock units.

**Steps**

1. On each prior-status update for numeric returns append rules before inherited processing.
2. For orders combine negative converted accepted quantity of returns and stock-updating invoice returns in order units.
3. For original receipt detail compare negative converted received quantity to received stock and track return percentage.
4. Round total for stock, assets, editable purchase stock quantities or whole stock units.

**Edge cases**

- For orders combine negative converted accepted quantity of returns and stock-updating invoice returns in order units.
- For original receipt detail compare negative converted received quantity to received stock and track return percentage.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.on_cancel`, `PurchaseReceipt.on_submit`.

**Formula**

receipt contribution = negative `received_qty` × `conversion_factor`

**Evidence** [purchase_receipt.py L243–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L243-L247) `PurchaseReceipt.update_prevdoc_status`; [purchase_receipt.py L249–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L249-L277) `PurchaseReceipt.get_return_status_updaters`; [buying_controller.py L2296–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2296-L2318) `rounds_stock_qty`

**Tests cited** `TestPurchaseReceipt.test_returns_of_parts_of_a_receipt_add_up_to_its_received_stock_qty`, `TestPurchaseReceipt.test_returned_qty_is_counted_in_the_receipt_row_uom`

---

<a id="e-stk-rcpt-dlv-276"></a>

### E-STK-RCPT-DLV-276 · Putaway capacity

`automation` · trigger `before_validate` · applies to Purchase Receipt · confidence high

Before validation only for populated nonreturn items with `apply_putaway_rule`, resolve missing conversion and cache enabled company rules per item by ascending priority then descending capacity. Compute nonnegative free space from stock capacity less today’s balance. Exclude source and sort vacant rules by priority then descending free space. Keep original allocation without rules, code or positive rounded demand in either unit. Full rules record a shortage.

**Conditions**

- Before validation only for populated nonreturn items with `apply_putaway_rule`, resolve missing conversion and cache enabled company rules per item by ascending priority then descending capacity.
- Exclude source and sort vacant rules by priority then descending free space.
- Keep original allocation without rules, code or positive rounded demand in either unit.

**Steps**

1. Before validation only for populated nonreturn items with `apply_putaway_rule`, resolve missing conversion and cache enabled company rules per item by ascending priority then descending capacity.
2. Compute nonnegative free space from stock capacity less today’s balance.
3. Exclude source and sort vacant rules by priority then descending free space.
4. Keep original allocation without rules, code or positive rounded demand in either unit.
5. Full rules record a shortage.

**Edge cases**

- Before validation only for populated nonreturn items with `apply_putaway_rule`, resolve missing conversion and cache enabled company rules per item by ascending priority then descending capacity.

**Formula**

`free_space` = maximum of zero and `stock_capacity` less current balance

**Evidence** [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `PurchaseReceipt.before_validate`; [putaway_rule.py L172–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L172-L246) `_apply_putaway_rule`; [putaway_rule.py L360–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L360-L383) `get_item_putaway_rules`

---

<a id="e-stk-rcpt-dlv-277"></a>

### E-STK-RCPT-DLV-277 · Split putaway rows

`automation` · trigger `before_validate` · applies to Purchase Receipt · confidence high

Consume lesser of pending stock and each free space, dividing by conversion and flooring whole units. Skip zero allocations. Clone rows with fresh index and no name, recompute stock and received quantity, assign warehouse, rule and serial share and retain rejection only on first split. Reduce free space and pending units. Check allocated stock after rounding quantities then converted stock. Split bundles and replace only nonempty tables differing in count or sorted code, warehouse, stock, received or serial values.

**Conditions**

- Skip zero allocations.
- Clone rows with fresh index and no name, recompute stock and received quantity, assign warehouse, rule and serial share and retain rejection only on first split.
- Check allocated stock after rounding quantities then converted stock.
- Split bundles and replace only nonempty tables differing in count or sorted code, warehouse, stock, received or serial values.

**Steps**

1. Consume lesser of pending stock and each free space, dividing by conversion and flooring whole units.
2. Skip zero allocations.
3. Clone rows with fresh index and no name, recompute stock and received quantity, assign warehouse, rule and serial share and retain rejection only on first split.
4. Reduce free space and pending units.
5. Check allocated stock after rounding quantities then converted stock.
6. Split bundles and replace only nonempty tables differing in count or sorted code, warehouse, stock, received or serial values.

**Refused when**

- Unallocated demand warns on draft but blocks submission.
- Rounded stock shortfall requires changing quantity or disabling putaway.

**Edge cases**

- Skip zero allocations.
- Clone rows with fresh index and no name, recompute stock and received quantity, assign warehouse, rule and serial share and retain rejection only on first split.

**Evidence** [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `PurchaseReceipt.before_validate`; [putaway_rule.py L247–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L247-L301) `_apply_putaway_rule`; [putaway_rule.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L304-L312) `validate_rounding_shortfall`; [putaway_rule.py L315–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L315-L352) `_items_changed`; [putaway_rule.py L386–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L386-L419) `add_row`

---

<a id="e-stk-rcpt-dlv-278"></a>

### E-STK-RCPT-DLV-278 · Order dates

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Check posting time then read transaction dates of distinct referenced orders. After date checks run inherited validation, derive status except during submission and check order requirement, inspection, prior document, units, capital work and provisional accounts then order hold or closure.

**Conditions**

- After date checks run inherited validation, derive status except during submission and check order requirement, inspection, prior document, units, capital work and provisional accounts then order hold or closure.

**Refused when**

- Any later order date rejects with affected orders and dates.

**Evidence** [purchase_receipt.py L287–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L287-L303) `PurchaseReceipt.validate`; [buying_controller.py L152–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L152-L184) `BuyingController.validate_posting_date_with_po`

---

<a id="e-stk-rcpt-dlv-279"></a>

### E-STK-RCPT-DLV-279 · Subcontracting uniqueness

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

For nonreturns linked to a subcontracting receipt look for another nonreturn receipt below cancelled status with the same link excluding current name or blank.

**Conditions**

- For nonreturns linked to a subcontracting receipt look for another nonreturn receipt below cancelled status with the same link excluding current name or blank.

**Refused when**

- An existing receipt is identified and bars a second one.

**Edge cases**

- For nonreturns linked to a subcontracting receipt look for another nonreturn receipt below cancelled status with the same link excluding current name or blank.

**Evidence** [purchase_receipt.py L304–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L304-L305) `PurchaseReceipt.validate`; [subcontracting_receipt.py L2008–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2008-L2022) `validate_single_purchase_receipt`

---

<a id="e-stk-rcpt-dlv-280"></a>

### E-STK-RCPT-DLV-280 · Posting date and warehouse defaults

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Reject posting after today. Refresh supplied material stock then synchronize main, rejected and source warehouses. For a changed nonempty saved default copy to previously saved rows only when none of those values changed, rechecking write access. Clear each default on multiple child values. Skip supplier deliveries for main warehouse.

**Conditions**

- Reject posting after today.
- For a changed nonempty saved default copy to previously saved rows only when none of those values changed, rechecking write access.
- Skip supplier deliveries for main warehouse.

**Refused when**

- A future posting requires today or earlier.
- Failed write authorization after copying bars save.

**Edge cases**

- Skip supplier deliveries for main warehouse.

**Evidence** [purchase_receipt.py L307–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L307-L313) `PurchaseReceipt.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `TransactionBase.copy_changed_default_field`

---

<a id="e-stk-rcpt-dlv-281"></a>

### E-STK-RCPT-DLV-281 · Receipt whole units

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Check transaction units for accepted and received quantities and stock units for stock quantity. Reject disabled units. For whole-number units compare truthy values rounded at field precision to integer truncation.

**Conditions**

- Check transaction units for accepted and received quantities and stock units for stock quantity.
- For whole-number units compare truthy values rounded at field precision to integer truncation.

**Refused when**

- Disabled units are identified and refused.
- A remaining fraction identifies the row and whole-number unit.

**Evidence** [purchase_receipt.py L315–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L315-L317) `PurchaseReceipt.validate_uom_is_integer`; [transaction_base.py L770–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L795) `get_whole_number_uoms`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

---

<a id="e-stk-rcpt-dlv-282"></a>

### E-STK-RCPT-DLV-282 · First capital work item

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

At the first fixed asset with capital work accounting resolve company `asset_received_but_not_billed` and category and company `capital_work_in_progress_account` then stop scanning.

**Conditions**

- At the first fixed asset with capital work accounting resolve company `asset_received_but_not_billed` and category and company `capital_work_in_progress_account` then stop scanning.

**Evidence** [purchase_receipt.py L319–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L319-L330) `PurchaseReceipt.validate_cwip_accounts`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entries_for_asset_item`, `TestPurchaseReceipt.test_purchase_receipt_gl_entries_with_mixed_asset_and_stock_items`

---

<a id="e-stk-rcpt-dlv-283"></a>

### E-STK-RCPT-DLV-283 · Provisional defaults

`defaulting` · trigger `validate` · applies to Purchase Receipt · confidence high

Only with company provisional accounting enabled fetch `default_provisional_account` and fill each empty `provisional_expense_account`, including stock rows. Preserve overrides.

**Conditions**

- Only with company provisional accounting enabled fetch `default_provisional_account` and fill each empty `provisional_expense_account`, including stock rows.

**Steps**

1. Only with company provisional accounting enabled fetch `default_provisional_account` and fill each empty `provisional_expense_account`, including stock rows.
2. Preserve overrides.

**Settings**

- Company `enable_provisional_accounting_for_non_stock_items` enables defaulting. The schema defaults `enable_provisional_accounting_for_non_stock_items` to disabled.

**Edge cases**

- Only with company provisional accounting enabled fetch `default_provisional_account` and fill each empty `provisional_expense_account`, including stock rows.

**Evidence** [purchase_receipt.py L332–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L332-L343) `PurchaseReceipt.validate_provisional_expense_account`; [company.json L795–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L795-L800) `<module>`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_provisional_accounting`

---

<a id="e-stk-rcpt-dlv-284"></a>

### E-STK-RCPT-DLV-284 · Order consistency

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

For each referenced purchase order compare the supplier, company and currency. Compare the project, unit and item code of every linked detail, allowing repeated references. Skip blank source values and, for returns, the unit comparison. With `maintain_same_rate` enabled check rates only on nonreturns outside internal transfers.

**Conditions**

- For each referenced purchase order compare the supplier, company and currency.
- Skip blank source values and, for returns, the unit comparison.
- With `maintain_same_rate` enabled check rates only on nonreturns outside internal transfers.

**Settings**

- Buying Settings `maintain_same_rate` requests rate comparison. The schema defaults `maintain_same_rate` to disabled.

**Refused when**

- Failed comparisons require matching order fields.
- If a referenced record cannot be found, the comparison stops and identifies the invalid document type and name.

**Edge cases**

- Skip blank source values and, for returns, the unit comparison.

**Evidence** [purchase_receipt.py L345–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L345-L364) `PurchaseReceipt.validate_with_previous_doc`; [transaction_base.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L110) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L149-L155) `TransactionBase.compare_prev_doc_values`; [transaction_base.py L170–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L174) `TransactionBase.validate_rate_with_reference_doc`; [buying_settings.json L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L90-L96) `<module>`

**Tests cited** `TestPurchaseReceipt.test_maintain_same_rate_for_inter_company_supplier`, `TestPurchaseReceipt.test_maintain_same_rate_error_hides_rate_of_unreadable_order`

---

<a id="e-stk-rcpt-dlv-285"></a>

### E-STK-RCPT-DLV-285 · Mandatory order

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Require `purchase_order` per row when Buying Settings `po_required` equals Yes except returns and internal transfers. Internal means internal supplier with represented company equal to this company.

**Conditions**

- Require `purchase_order` per row when Buying Settings `po_required` equals Yes except returns and internal transfers.
- Internal means internal supplier with represented company equal to this company.

**Settings**

- Buying Settings `po_required` gates the requirement. The schema declares no explicit default for `po_required`.

**Refused when**

- A missing order identifies the item requiring one.

**Evidence** [purchase_receipt.py L366–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L366-L374) `PurchaseReceipt.po_required`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [buying_settings.json L78–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L78-L83) `<module>`

**Tests cited** `TestPurchaseReceipt.test_return_allowed_when_purchase_order_required`

---

<a id="e-stk-rcpt-dlv-286"></a>

### E-STK-RCPT-DLV-286 · Receipt inspection references

`validation` · trigger `validate` · applies to Purchase Receipt · confidence high

Check every item, skipping absent inspection links and missing inspection records. Compare inspection reference type and name to receipt then item code to row.

**Refused when**

- Different parent requires this receipt.
- Different item requires this row’s item.

**Edge cases**

- Check every item, skipping absent inspection links and missing inspection records.

**Evidence** [purchase_receipt.py L376–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L376-L380) `PurchaseReceipt.validate_items_quality_inspection`; [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`

**Tests cited** `TestQualityInspection.test_secondary_keys_do_not_skip_purchase_receipt_qi`, `TestQualityInspection.test_qi_link_of_every_row_is_checked_when_qi_after_delivery_is_allowed`

---

<a id="e-stk-rcpt-dlv-287"></a>

### E-STK-RCPT-DLV-287 · Previously received

`calculation` · trigger `called-by:get_already_received_qty` · applies to Purchase Receipt · confidence high

Sum submitted receipt quantities for the same order and detail excluding current parent. Return numeric zero for no total. The companion lookup reads quantity and warehouse by order row name.

**Conditions**

- Sum submitted receipt quantities for the same order and detail excluding current parent.
- Return numeric zero for no total.

**Steps**

1. Sum submitted receipt quantities for the same order and detail excluding current parent.
2. Return numeric zero for no total.
3. The companion lookup reads quantity and warehouse by order row name.

**Edge cases**

- Return numeric zero for no total.

**Formula**

previous quantity = sum of other submitted qty

**Evidence** [purchase_receipt.py L382–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L382-L390) `PurchaseReceipt.get_already_received_qty`; [purchase_receipt.py L392–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L392-L394) `PurchaseReceipt.get_po_qty_and_warehouse`

---

<a id="e-stk-rcpt-dlv-288"></a>

### E-STK-RCPT-DLV-288 · Submit receipt

`state` · trigger `on_submit` · applies to Purchase Receipt · confidence high

After inherited submission check cached approving authority for document type, company and base grand total. Update prior statuses. Below 100 percent billed refresh billing, otherwise persist Completed.

**Conditions**

- After inherited submission check cached approving authority for document type, company and base grand total.
- Below 100 percent billed refresh billing, otherwise persist Completed.

**Steps**

1. After inherited submission check cached approving authority for document type, company and base grand total.
2. Update prior statuses.
3. Below 100 percent billed refresh billing, otherwise persist Completed.

**Edge cases**

- Below 100 percent billed refresh billing, otherwise persist Completed.

**Evidence** [purchase_receipt.py L397–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L397-L409) `PurchaseReceipt.on_submit`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status`, `TestPurchaseReceipt.test_status_mapping`

---

<a id="e-stk-rcpt-dlv-289"></a>

### E-STK-RCPT-DLV-289 · Receipt posting sequence

`posting` · trigger `on_submit` · applies to Purchase Receipt · confidence medium

Build return bundles then legacy bundles after prior quantities. Post stock then general ledger, request future repost, update subcontract consumption then reserve sales stock before production plans.

**Conditions**

- Build return bundles then legacy bundles after prior quantities.
- Post stock then general ledger, request future repost, update subcontract consumption then reserve sales stock before production plans.

**Steps**

1. Build return bundles then legacy bundles after prior quantities.
2. Post stock then general ledger, request future repost, update subcontract consumption then reserve sales stock before production plans.

**Open questions**

- How do inherited stock routines apportion serial and batch movements on backdating?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Accepted and rejected warehouses | Transfer source when applicable | Received stock at applicable valuation | Cancel stock after reversing prior progress |

**Evidence** [purchase_receipt.py L411–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L411-L420) `PurchaseReceipt.on_submit`; [purchase_receipt.py L1002–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1002-L1004) `PurchaseReceipt.reserve_stock`

**Tests cited** `TestPurchaseReceipt.test_reverse_purchase_receipt_sle`, `TestPurchaseReceipt.test_purchase_receipt_gl_entry`, `TestPurchaseReceipt.test_stock_receipt_cancel_still_queues_voucher_repost`

---

<a id="e-stk-rcpt-dlv-290"></a>

### E-STK-RCPT-DLV-290 · Pre-cancellation cleanup

`state` · trigger `before_cancel` · applies to Purchase Receipt · confidence high

After inherited checks zero invoice amount differences in memory and cancel reservations identified by this receipt source type and name without notification.

**Conditions**

- After inherited checks zero invoice amount differences in memory and cancel reservations identified by this receipt source type and name without notification.

**Edge cases**

- After inherited checks zero invoice amount differences in memory and cancel reservations identified by this receipt source type and name without notification.

**Evidence** [purchase_receipt.py L445–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L445-L448) `PurchaseReceipt.before_cancel`; [purchase_receipt.py L450–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L450-L457) `PurchaseReceipt.cancel_stock_reservations_made_by_receipt`; [purchase_receipt.py L459–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L459-L461) `PurchaseReceipt.remove_amount_difference_with_purchase_invoice`

**Tests cited** `TestPurchaseReceipt.test_cancel_blocked_by_submitted_invoice_rolls_back`

---

<a id="e-stk-rcpt-dlv-291"></a>

### E-STK-RCPT-DLV-291 · Cancel receipt

`state` · trigger `on_cancel` · applies to Purchase Receipt · confidence high

After inherited cancellation check held or closed orders, refresh prior status and billing before stock reversal, general reversal and future repost. Ignore general and stock entries, valuation reposts, serial bundles and inspections for links. Delete automatically created batches then refresh subcontract consumption.

**Conditions**

- After inherited cancellation check held or closed orders, refresh prior status and billing before stock reversal, general reversal and future repost.
- Ignore general and stock entries, valuation reposts, serial bundles and inspections for links.

**Steps**

1. After inherited cancellation check held or closed orders, refresh prior status and billing before stock reversal, general reversal and future repost.
2. Ignore general and stock entries, valuation reposts, serial bundles and inspections for links.
3. Delete automatically created batches then refresh subcontract consumption.

**Evidence** [purchase_receipt.py L422–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L443) `PurchaseReceipt.on_cancel`

**Tests cited** `TestPurchaseReceipt.test_reverse_purchase_receipt_sle`, `TestPurchaseReceipt.test_cancel_blocked_by_submitted_invoice_rolls_back`, `TestPurchaseReceipt.test_non_stock_receipt_in_closed_period_can_be_cancelled`, `TestPurchaseReceipt.test_stock_receipt_cancel_still_queues_voucher_repost`

---

<a id="e-stk-rcpt-dlv-292"></a>

### E-STK-RCPT-DLV-292 · Accounting assembly

`integration` · trigger `called-by:StockController.make_gl_entries` · applies to Purchase Receipt · confidence high

Build item entries before tax entries then purchase expenses and regional adjustments. Process the map with repost mode inherited from `through_repost_item_valuation`.

**Conditions**

- Build item entries before tax entries then purchase expenses and regional adjustments.
- Process the map with repost mode inherited from `through_repost_item_valuation`.

**Steps**

1. Build item entries before tax entries then purchase expenses and regional adjustments.
2. Process the map with repost mode inherited from `through_repost_item_valuation`.

**Evidence** [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entry`, `TestPurchaseReceipt.test_repost_gl_entries`

---

<a id="e-stk-rcpt-dlv-293"></a>

### E-STK-RCPT-DLV-293 · Rejection eligibility

`calculation` · trigger `called-by:PurchaseReceipt.has_booked_rejected_material` · applies to Purchase Receipt · confidence high

Internal transfers always value rejected material, otherwise follow Buying Settings. Book a separate accounting entry only for numeric nonzero rejected quantity valued this way unless source warehouse exists and equals rejected warehouse.

**Conditions**

- Internal transfers always value rejected material, otherwise follow Buying Settings.
- Book a separate accounting entry only for numeric nonzero rejected quantity valued this way unless source warehouse exists and equals rejected warehouse.

**Steps**

1. Internal transfers always value rejected material, otherwise follow Buying Settings.
2. Book a separate accounting entry only for numeric nonzero rejected quantity valued this way unless source warehouse exists and equals rejected warehouse.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` enables external rejection valuation. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Internal transfers always value rejected material, otherwise follow Buying Settings.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.has_booked_rejected_material`, `PurchaseReceipt.make_item_gl_entries`.

**Evidence** [purchase_receipt.py L475–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L475-L481) `PurchaseReceipt.is_rejected_material_valued`; [purchase_receipt.py L483–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L483-L489) `PurchaseReceipt.has_booked_rejected_material`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_internal_transfer_that_rejects_material_into_transit`, `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`, `TestPurchaseReceipt.test_no_valuation_rate_for_rejected_materials`

---

<a id="e-stk-rcpt-dlv-294"></a>

### E-STK-RCPT-DLV-294 · Receipt posting inputs

`integration` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

Read company nonstock provisioning and batch-load linked invoice exchange rates and detail net rates by referenced names. Load stock value differences once and identify rows at invoice rate before posting.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Load stock value differences once and identify rows at invoice rate before posting.

**Steps**

1. Read company nonstock provisioning and batch-load linked invoice exchange rates and detail net rates by referenced names.
2. Load stock value differences once and identify rows at invoice rate before posting.

**Evidence** [purchase_receipt.py L491–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L491-L505) `PurchaseReceipt.make_item_gl_entries`; [purchase_invoice.py L2358–2392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2358-L2392) `get_purchase_document_details`

**Tests cited** `TestPurchaseReceipt.test_gl_entries_read_stock_value_differences_in_one_query`, `TestPurchaseReceipt.test_different_exchange_rate_in_pr_and_pi`

---

<a id="e-stk-rcpt-dlv-295"></a>

### E-STK-RCPT-DLV-295 · Inward account requirement

`validation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries.make_item_asset_inward_gl_entry` · applies to Purchase Receipt · confidence high

Resolve currency and require an asset or warehouse account for each inward posting. The same failure routine reports the missing account role for other posting branches.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Resolve currency and require an asset or warehouse account for each inward posting.
- The same failure routine reports the missing account role for other posting branches.

**Refused when**

- An absent required account prevents receipt submission and identifies the role.

**Edge cases**

- The same failure routine reports the missing account role for other posting branches.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.make_item_gl_entries.make_item_asset_inward_gl_entry`, `PurchaseReceipt.make_item_gl_entries.make_landed_cost_gl_entries`, `PurchaseReceipt.make_item_gl_entries.make_stock_received_but_not_billed_entry`.

**Evidence** [purchase_receipt.py L507–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L507-L508) `PurchaseReceipt.make_item_gl_entries.validate_account`; [purchase_receipt.py L510–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L510-L527) `PurchaseReceipt.make_item_gl_entries.make_item_asset_inward_gl_entry`

---

<a id="e-stk-rcpt-dlv-296"></a>

### E-STK-RCPT-DLV-296 · Nonstock provision gate

`posting` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

Per item prefer document remarks else stock or asset description. Use warehouse value difference only for nonzero perpetual stock rows. When company provisioning is enabled route nonstock nonasset rows with quantity and provisional account to the provisional pair at posting date instead of normal receipt accounting.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Use warehouse value difference only for nonzero perpetual stock rows.
- When company provisioning is enabled route nonstock nonasset rows with quantity and provisional account to the provisional pair at posting date instead of normal receipt accounting.

**Steps**

1. Per item prefer document remarks else stock or asset description.
2. Use warehouse value difference only for nonzero perpetual stock rows.
3. When company provisioning is enabled route nonstock nonasset rows with quantity and provisional account to the provisional pair at posting date instead of normal receipt accounting.

**Edge cases**

- When company provisioning is enabled route nonstock nonasset rows with quantity and provisional account to the provisional pair at posting date instead of normal receipt accounting.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense | Provisional account | Receipt expense in company currency | Cancel provision with receipt |

**Evidence** [purchase_receipt.py L758–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L758-L779) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L499–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L499-L501) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_provisional_accounting`

---

<a id="e-stk-rcpt-dlv-297"></a>

### E-STK-RCPT-DLV-297 · Accepted entry selection

`posting` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

For nonzero quantity require valuation rate, stock difference or return and either perpetual stock or fixed asset without purchase invoice. If the quantity and value gate passes but neither category qualifies, skip the rest of the row including later rejection and asset processing. Select company asset or stock unbilled account. Assets use expense account and base net plus item tax plus landed charges. Stock uses inventory account and stock difference. Process inward, offset, landed, expense pair, invoice difference, subcontract and loss in order.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- For nonzero quantity require valuation rate, stock difference or return and either perpetual stock or fixed asset without purchase invoice.
- If the quantity and value gate passes but neither category qualifies, skip the rest of the row including later rejection and asset processing.

**Steps**

1. For nonzero quantity require valuation rate, stock difference or return and either perpetual stock or fixed asset without purchase invoice.
2. If the quantity and value gate passes but neither category qualifies, skip the rest of the row including later rejection and asset processing.
3. Select company asset or stock unbilled account.
4. Assets use expense account and base net plus item tax plus landed charges.
5. Stock uses inventory account and stock difference.
6. Process inward, offset, landed, expense pair, invoice difference, subcontract and loss in order.

**Edge cases**

- If the quantity and value gate passes but neither category qualifies, skip the rest of the row including later rejection and asset processing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory or asset expense | Unbilled or transfer source | Stock value change or asset acquisition cost | Reverse receipt map |

**Evidence** [purchase_receipt.py L780–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L780-L800) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L823–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L823-L829) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_zero_rate_purchase_into_negative_stock_posts_gl`, `TestPurchaseReceipt.test_purchase_receipt_gl_entries_for_asset_item`, `TestPurchaseReceipt.test_purchase_receipt_gl_entries_with_mixed_asset_and_stock_items`

---

<a id="e-stk-rcpt-dlv-298"></a>

### E-STK-RCPT-DLV-298 · Subcontract material

`posting` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

When supplier warehouse exists resolve its account requiring it for nonzero supplied material cost and fetch currency. Skip the whole item when stock difference equals supplied cost and supplier and destination accounts coincide. Otherwise credit supplier warehouse for nonzero supplied cost when account present with item cost center and project.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- When supplier warehouse exists resolve its account requiring it for nonzero supplied material cost and fetch currency.
- Skip the whole item when stock difference equals supplied cost and supplier and destination accounts coincide.
- Otherwise credit supplier warehouse for nonzero supplied cost when account present with item cost center and project.

**Steps**

1. When supplier warehouse exists resolve its account requiring it for nonzero supplied material cost and fetch currency.
2. Skip the whole item when stock difference equals supplied cost and supplier and destination accounts coincide.
3. Otherwise credit supplier warehouse for nonzero supplied cost when account present with item cost center and project.

**Refused when**

- Missing required supplier warehouse account blocks supplied cost posting.

**Edge cases**

- Skip the whole item when stock difference equals supplied cost and supplier and destination accounts coincide.
- Otherwise credit supplier warehouse for nonzero supplied cost when account present with item cost center and project.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory | Supplier warehouse | Material cost in company currency | Reverse on cancellation |

**Evidence** [purchase_receipt.py L801–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L801-L821) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L701–715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L701-L715) `PurchaseReceipt.make_item_gl_entries.make_sub_contracting_gl_entries`

---

<a id="e-stk-rcpt-dlv-299"></a>

### E-STK-RCPT-DLV-299 · Inward debit

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Debit the selected asset or warehouse account by signed stock value difference with zero credit against the unbilled account. Pass its currency and row cost center, project and remarks. Repeat for separately booked rejected warehouse value.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Debit the selected asset or warehouse account by signed stock value difference with zero credit against the unbilled account.
- Repeat for separately booked rejected warehouse value.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298). [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-310) also invokes this operation for separately booked rejections.

**Steps**

1. Debit the selected asset or warehouse account by signed stock value difference with zero credit against the unbilled account.
2. Pass its currency and row cost center, project and remarks.
3. Repeat for separately booked rejected warehouse value.

**Refused when**

- An absent asset or warehouse account blocks posting.

**Edge cases**

- Debit the selected asset or warehouse account by signed stock value difference with zero credit against the unbilled account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Asset or inventory | Unbilled counterpart | Signed stock value difference in company currency | Reverse on cancellation |

**Evidence** [purchase_receipt.py L510–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L510-L527) `PurchaseReceipt.make_item_gl_entries.make_item_asset_inward_gl_entry`; [purchase_receipt.py L823–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L823-L862) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L853–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L853-L862) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entry`, `TestPurchaseReceipt.test_purchase_receipt_for_rejected_gle_without_accepted_warehouse`

---

<a id="e-stk-rcpt-dlv-300"></a>

### E-STK-RCPT-DLV-300 · Offset basis

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Return zero for external rejected-warehouse returns when rejected valuation is off. Otherwise choose unbilled account overridden by source inventory account. Start outgoing at base net, with posting gate rounded base net in company currency or rounded net otherwise. For internal transfers with a truthy valuation rate replace both with negative source stock difference. For external rejected returns whose original accepted quantity is nonzero replace both with stock quantity times base net rate divided by conversion factor.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Return zero for external rejected-warehouse returns when rejected valuation is off.
- Otherwise choose unbilled account overridden by source inventory account.
- Start outgoing at base net, with posting gate rounded base net in company currency or rounded net otherwise.
- For internal transfers with a truthy valuation rate replace both with negative source stock difference.
- For external rejected returns whose original accepted quantity is nonzero replace both with stock quantity times base net rate divided by conversion factor.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298). [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-310) also invokes this operation for separately booked rejections.

**Steps**

1. Return zero for external rejected-warehouse returns when rejected valuation is off.
2. Otherwise choose unbilled account overridden by source inventory account.
3. Start outgoing at base net, with posting gate rounded base net in company currency or rounded net otherwise.
4. For internal transfers with a truthy valuation rate replace both with negative source stock difference.
5. For external rejected returns whose original accepted quantity is nonzero replace both with stock quantity times base net rate divided by conversion factor.

**Edge cases**

- Return zero for external rejected-warehouse returns when rejected valuation is off.
- Otherwise choose unbilled account overridden by source inventory account.
- Start outgoing at base net, with posting gate rounded base net in company currency or rounded net otherwise.
- For internal transfers with a truthy valuation rate replace both with negative source stock difference.

**Formula**

rejected return outgoing = `stock_qty` × `base_net_rate` / `conversion_factor`

**Evidence** [purchase_receipt.py L529–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L529-L568) `PurchaseReceipt.make_item_gl_entries.make_stock_received_but_not_billed_entry`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_rejected_warehouse_return_takes_back_the_rejected_stock_value`, `TestPurchaseReceipt.test_rejected_material_is_valued_without_the_valuation_charges`

---

<a id="e-stk-rcpt-dlv-301"></a>

### E-STK-RCPT-DLV-301 · Rejected offset adjustment

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

For external stock items with a truthy rejected quantity and rejected valuation enabled, add the rejected warehouse value difference to the outgoing amount. Subtract item tax only when accepted quantity converts to zero. In both cases use the adjusted outgoing amount to decide whether to post. Other rows retain their prior amount and posting test.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- For external stock items with a truthy rejected quantity and rejected valuation enabled, add the rejected warehouse value difference to the outgoing amount.
- Subtract item tax only when accepted quantity converts to zero.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298). [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-310) also invokes this operation for separately booked rejections.

**Steps**

1. For external stock items with a truthy rejected quantity and rejected valuation enabled, add the rejected warehouse value difference to the outgoing amount.
2. Subtract item tax only when accepted quantity converts to zero.
3. In both cases use the adjusted outgoing amount to decide whether to post.
4. Other rows retain their prior amount and posting test.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` enables adjustment. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Subtract item tax only when accepted quantity converts to zero.

**Formula**

adjusted `outgoing_amount` = `outgoing_amount` + rejected value − tax for wholly rejected rows

**Evidence** [purchase_receipt.py L570–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L570-L580) `PurchaseReceipt.make_item_gl_entries.make_stock_received_but_not_billed_entry`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials_without_accepted_materials`, `TestPurchaseReceipt.test_valuation_charge_on_receipt_with_only_rejected_qty`

---

<a id="e-stk-rcpt-dlv-302"></a>

### E-STK-RCPT-DLV-302 · Post receipt offset

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

For truthy credit gate require account then post negative outgoing rounded at base net amount precision as both debit and account currency debit, zero credit, against inward account with row cost center and project. Return outgoing even when gate is zero.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- For truthy credit gate require account then post negative outgoing rounded at base net amount precision as both debit and account currency debit, zero credit, against inward account with row cost center and project.
- Return outgoing even when gate is zero.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298). [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-310) also invokes this operation for separately booked rejections.

**Steps**

1. For truthy credit gate require account then post negative outgoing rounded at base net amount precision as both debit and account currency debit, zero credit, against inward account with row cost center and project.
2. Return outgoing even when gate is zero.

**Refused when**

- Missing offset requires stock or asset unbilled account.

**Edge cases**

- For truthy credit gate require account then post negative outgoing rounded at base net amount precision as both debit and account currency debit, zero credit, against inward account with row cost center and project.
- Return outgoing even when gate is zero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Asset or stock | Unbilled or source warehouse | Negative debit using rounded base outgoing in both currencies | Reverse on cancellation |

**Evidence** [purchase_receipt.py L582–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L582-L598) `PurchaseReceipt.make_item_gl_entries.make_stock_received_but_not_billed_entry`; [purchase_receipt.py L640–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L640-L640) `PurchaseReceipt.make_item_gl_entries.make_stock_received_but_not_billed_entry`

**Tests cited** `TestPurchaseReceipt.test_receipt_from_invoice_at_another_rate_books_matching_account_currency_amounts`

---

<a id="e-stk-rcpt-dlv-303"></a>

### E-STK-RCPT-DLV-303 · Invoice exchange difference

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Within posted offset, require linked invoice with truthy exchange rate different from receipt rate and row qualifying at invoice price. Round quantity times net rate times invoice less receipt exchange rate to base net amount precision. Credit offset and debit company exchange gain or loss against supplier using offset currency on both and item dimensions.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Within posted offset, require linked invoice with truthy exchange rate different from receipt rate and row qualifying at invoice price.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298). [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-310) also invokes this operation for separately booked rejections.

**Steps**

1. Within posted offset, require linked invoice with truthy exchange rate different from receipt rate and row qualifying at invoice price.
2. Round quantity times net rate times invoice less receipt exchange rate to base net amount precision.
3. Credit offset and debit company exchange gain or loss against supplier using offset currency on both and item dimensions.

**Formula**

difference = qty × `net_rate` × (invoice rate − `conversion_rate`)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Exchange gain or loss | Receipt offset | Signed company currency difference | Reverse on cancellation |

**Evidence** [purchase_receipt.py L600–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L600-L638) `PurchaseReceipt.make_item_gl_entries.make_stock_received_but_not_billed_entry`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_with_exchange_rate_difference`, `TestPurchaseReceipt.test_return_of_receipt_from_invoice_at_another_rate_reverses_exchange_difference`, `TestPurchaseReceipt.test_return_in_another_uom_reverses_exchange_difference`

---

<a id="e-stk-rcpt-dlv-304"></a>

### E-STK-RCPT-DLV-304 · Landed charge credit

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Only with landed amount and entries, visit entries keyed by code and row. Skip zero in both amounts. Require expense account. Credit base amount if truthy or account is foreign, otherwise transaction amount, and credit account currency at entry amount. Prefer entry cost center and project over item and overlay other truthy custom dimensions.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Only with landed amount and entries, visit entries keyed by code and row.
- Skip zero in both amounts.
- Require expense account.
- Credit base amount if truthy or account is foreign, otherwise transaction amount, and credit account currency at entry amount.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298).

**Steps**

1. Only with landed amount and entries, visit entries keyed by code and row.
2. Skip zero in both amounts.
3. Require expense account.
4. Credit base amount if truthy or account is foreign, otherwise transaction amount, and credit account currency at entry amount.
5. Prefer entry cost center and project over item and overlay other truthy custom dimensions.

**Refused when**

- A missing landed account blocks posting.

**Edge cases**

- Skip zero in both amounts.
- Credit base amount if truthy or account is foreign, otherwise transaction amount, and credit account currency at entry amount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inward value | Landed expense account | Base or fallback transaction amount | Reverse then rebuild on voucher cancellation |

**Evidence** [purchase_receipt.py L642–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L642-L675) `PurchaseReceipt.make_item_gl_entries.make_landed_cost_gl_entries`; [landed_cost_voucher.py L773–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L773-L778) `get_custom_dimension_overrides`

**Tests cited** `TestLandedCostVoucher.test_multi_currency_lcv`, `TestLandedCostVoucherAccountingDimensions.test_charge_row_dimension_reaches_gl_entry`, `TestLandedCostVoucherAccountingDimensions.test_charge_row_cost_center_and_project_override_receipt_item`, `TestLandedCostVoucherAccountingDimensions.test_cancelling_the_voucher_nets_each_dimension_to_zero`

---

<a id="e-stk-rcpt-dlv-305"></a>

### E-STK-RCPT-DLV-305 · Landed stock expense pair

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

When expense booking enabled round landed amount at base net precision. Only nonzero stock nonassets require both expense-added accounts. Use item then company center and row then document project. Post equal opposite debits.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- When expense booking enabled round landed amount at base net precision.
- Only nonzero stock nonassets require both expense-added accounts.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298).

**Steps**

1. When expense booking enabled round landed amount at base net precision.
2. Only nonzero stock nonassets require both expense-added accounts.
3. Use item then company center and row then document project.
4. Post equal opposite debits.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` enables stock expenses. The schema defaults `book_stock_expense_gl_entries` to disabled.

**Refused when**

- Missing account requests company or item default.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expenses added to stock | Expenses added contra | Rounded company landed amount | Reverse pair |

**Evidence** [purchase_receipt.py L677–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L677-L683) `PurchaseReceipt.make_item_gl_entries.make_expenses_added_to_stock_entries`; [stock_controller.py L1153–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1153-L1159) `StockController.book_stock_expense_enabled`; [stock_controller.py L1183–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1183-L1232) `StockController.append_expenses_added_to_stock_pair`; [accounts_settings.json L782–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L782-L788) `<module>`

**Tests cited** `TestPurchaseReceipt.test_purchase_expense_account`

---

<a id="e-stk-rcpt-dlv-306"></a>

### E-STK-RCPT-DLV-306 · Invoice valuation adjustment

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

If invoice amount difference and unbilled account both exist credit the latter by numeric difference against inward account with its currency, row project and center. Otherwise omit adjustment.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- If invoice amount difference and unbilled account both exist credit the latter by numeric difference against inward account with its currency, row project and center.
- Otherwise omit adjustment.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298).

**Steps**

1. If invoice amount difference and unbilled account both exist credit the latter by numeric difference against inward account with its currency, row project and center.
2. Otherwise omit adjustment.

**Edge cases**

- Otherwise omit adjustment.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inward stock | Unbilled account | Signed invoice difference in company currency | Reverse on cancellation |

**Evidence** [purchase_receipt.py L685–699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L685-L699) `PurchaseReceipt.make_item_gl_entries.make_amount_difference_entry`

**Tests cited** `TestPurchaseReceipt.test_srbnb_with_inclusive_tax_and_rate_change_in_pi`, `TestPurchaseReceipt.test_srbnb_with_inclusive_tax_and_exchange_rate_change_in_pi`

---

<a id="e-stk-rcpt-dlv-307"></a>

### E-STK-RCPT-DLV-307 · Residual valuation

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Skip fixed assets. Add outgoing rounded at base net precision to landed amount, supplied cost, item tax and invoice difference. Subtract stock difference then round at base net precision. For separately booked rejections subtract rejected stock difference afterwards without another explicit rounding.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Skip fixed assets.
- For separately booked rejections subtract rejected stock difference afterwards without another explicit rounding.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298).

**Steps**

1. Skip fixed assets.
2. Add outgoing rounded at base net precision to landed amount, supplied cost, item tax and invoice difference.
3. Subtract stock difference then round at base net precision.
4. For separately booked rejections subtract rejected stock difference afterwards without another explicit rounding.

**Edge cases**

- Skip fixed assets.

**Formula**

`divisional_loss` = rounded document valuation less stock change, minus separate rejected value

**Evidence** [purchase_receipt.py L717–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L717-L736) `PurchaseReceipt.make_item_gl_entries.make_divisional_loss_gl_entry`

**Tests cited** `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`, `TestPurchaseReceipt.test_rejected_material_is_valued_without_the_valuation_charges`

---

<a id="e-stk-rcpt-dlv-308"></a>

### E-STK-RCPT-DLV-308 · Residual account

`posting` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Debit nonzero difference with item or company center and item project. For Standard Cost from item then company use purchase price variance from item, group, brand then company. Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Debit nonzero difference with item or company center and item project.
- For Standard Cost from item then company use purchase price variance from item, group, brand then company.
- Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298).

**Steps**

1. Debit nonzero difference with item or company center and item project.
2. For Standard Cost from item then company use purchase price variance from item, group, brand then company.
3. Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.

**Refused when**

- Absent standard cost variance account requires item or company configuration.

**Edge cases**

- Otherwise prefer company expense then unbilled, overridden on returns by a populated item expense that differs from the unbilled account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Variance or expense | Inward account counterpart | Signed residual in company currency | Reverse on cancellation |

**Evidence** [purchase_receipt.py L738–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L738-L756) `PurchaseReceipt.make_item_gl_entries.make_divisional_loss_gl_entry`; [purchase_receipt.py L864–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L864-L885) `PurchaseReceipt.get_divisional_loss_account`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [item_standard_cost.py L388–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L388-L402) `get_purchase_price_variance_account`; [item_standard_cost.py L422–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L433) `get_variance_account`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_gl_entry`

---

<a id="e-stk-rcpt-dlv-309"></a>

### E-STK-RCPT-DLV-309 · Missing posting notice

`state` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

When neither earlier branch runs collect an unlisted warehouse with quantity or unlisted rejected warehouse if rejection valuation disabled, appending main warehouse preferentially. For surviving asset rows with landed cost refresh asset valuation.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- When neither earlier branch runs collect an unlisted warehouse with quantity or unlisted rejected warehouse if rejection valuation disabled, appending main warehouse preferentially.
- For surviving asset rows with landed cost refresh asset valuation.

**Steps**

1. When neither earlier branch runs collect an unlisted warehouse with quantity or unlisted rejected warehouse if rejection valuation disabled, appending main warehouse preferentially.
2. For surviving asset rows with landed cost refresh asset valuation.

**Refused when**

- A nonempty collection gives an informational warehouse notice.

**Evidence** [purchase_receipt.py L830–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L830-L839) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L857–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L857-L862) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestLandedCostVoucher.test_asset_lcv`

---

<a id="e-stk-rcpt-dlv-310"></a>

### E-STK-RCPT-DLV-310 · Rejected inward posting

`posting` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

Only stock items with separately booked rejections select corresponding unbilled account, read signed rejected warehouse value and debit that inventory account. Run the offset routine again only without accepted quantity.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Only stock items with separately booked rejections select corresponding unbilled account, read signed rejected warehouse value and debit that inventory account.
- Run the offset routine again only without accepted quantity.

**Steps**

1. Only stock items with separately booked rejections select corresponding unbilled account, read signed rejected warehouse value and debit that inventory account.
2. Run the offset routine again only without accepted quantity.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Rejected stock | Source or unbilled | Rejected stock value change | Reverse rejection with receipt |

**Evidence** [purchase_receipt.py L840–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L840-L855) `PurchaseReceipt.make_item_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_for_rejected_gle_without_accepted_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials_without_accepted_materials`

---

<a id="e-stk-rcpt-dlv-311"></a>

### E-STK-RCPT-DLV-311 · Landed presence

`calculation` · trigger `called-by:PurchaseReceipt.is_landed_cost_booked_for_any_item` · applies to Purchase Receipt · confidence high

Return true on the first item whose `landed_cost_voucher_amount` differs from zero, otherwise false.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Return true on the first item whose `landed_cost_voucher_amount` differs from zero, otherwise false.

**Edge cases**

- Return true on the first item whose `landed_cost_voucher_amount` differs from zero, otherwise false.

**Evidence** [purchase_receipt.py L894–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L894-L899) `PurchaseReceipt.is_landed_cost_booked_for_any_item`

**Tests cited** `TestPurchaseReceipt.test_lcv_for_internal_transfer`

---

<a id="e-stk-rcpt-dlv-312"></a>

### E-STK-RCPT-DLV-312 · Capitalized taxes

`validation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

Sum item taxes. For Valuation or Valuation and Total rows with nonzero discounted base tax require cost center. Index capitalized amounts by tax name default zero. Negate deductions. For item-wise valuation sum only stock and asset shares. For Actual charges without full stock allocation spread over coded rows then retain only stock and asset shares.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- For Valuation or Valuation and Total rows with nonzero discounted base tax require cost center.
- For item-wise valuation sum only stock and asset shares.
- For Actual charges without full stock allocation spread over coded rows then retain only stock and asset shares.

**Refused when**

- Missing center identifies tax row and category.

**Edge cases**

- Index capitalized amounts by tax name default zero.

**Evidence** [purchase_receipt.py L901–922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L901-L922) `PurchaseReceipt.make_tax_gl_entries`; [buying_controller.py L1176–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1176-L1208) `BuyingController.get_capitalized_valuation_tax`

**Tests cited** `TestPurchaseReceipt.test_valuation_tax_distribution_with_non_stock_item`, `TestPurchaseReceipt.test_full_actual_charge_capitalized_on_stock_items_only`, `TestPurchaseReceipt.test_actual_charge_distribution_with_both_allocation_modes`

---

<a id="e-stk-rcpt-dlv-313"></a>

### E-STK-RCPT-DLV-313 · Actual valuation spread

`calculation` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

Skip absent items or zero charge. Weight by base net amounts or when sum zero use quantity. On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax. Skip zero basis totals and rows. Round each proportional charge to item tax precision, assigning rounded remainder to final participating row.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Skip absent items or zero charge.
- Weight by base net amounts or when sum zero use quantity.
- On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax.
- Skip zero basis totals and rows.

**Steps**

1. Skip absent items or zero charge.
2. Weight by base net amounts or when sum zero use quantity.
3. On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax.
4. Skip zero basis totals and rows.
5. Round each proportional charge to item tax precision, assigning rounded remainder to final participating row.

**Edge cases**

- Skip absent items or zero charge.
- Weight by base net amounts or when sum zero use quantity.
- On external receipts valuing rejects use rejected quantity on rows accepting none except returns of original rows with accepted quantity or no item tax.
- Skip zero basis totals and rows.

**Formula**

charge = round(row basis / total basis × total charge, item tax precision)

**Evidence** [purchase_receipt.py L907–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L907-L907) `PurchaseReceipt.make_tax_gl_entries`; [buying_controller.py L1121–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1174) `BuyingController._spread_charge_over_items`

**Tests cited** `TestPurchaseReceipt.test_valuation_charge_on_receipt_with_only_rejected_qty`, `TestPurchaseReceipt.test_return_of_rejected_qty_leaves_out_the_accepted_valuation_charge`, `TestPurchaseReceipt.test_return_of_rejected_only_row_leaves_out_the_charge_of_other_rows`, `TestPurchaseReceipt.test_valuation_charge_remainder_skips_rows_without_a_share`

---

<a id="e-stk-rcpt-dlv-314"></a>

### E-STK-RCPT-DLV-314 · Valuation tax allocation

`posting` · trigger `called-by:PurchaseReceipt.get_gl_entries` · applies to Purchase Receipt · confidence high

With nonzero item tax sum and populated valuation map, list positive debit accounts as counterparts. For each truthy capitalized row in tax order credit its account and center with item tax sum times capitalized fraction, subtracting from remaining. Use remainder when processed index equals map size. Zero entries count toward size but never advance index. The fraction divides the charge's signed capitalization by the signed map total. There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- With nonzero item tax sum and populated valuation map, list positive debit accounts as counterparts.
- For each truthy capitalized row in tax order credit its account and center with item tax sum times capitalized fraction, subtracting from remaining.
- Use remainder when processed index equals map size.
- There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Steps**

1. With nonzero item tax sum and populated valuation map, list positive debit accounts as counterparts.
2. For each truthy capitalized row in tax order credit its account and center with item tax sum times capitalized fraction, subtracting from remaining.
3. Use remainder when processed index equals map size.
4. Zero entries count toward size but never advance index.
5. The fraction divides the charge's signed capitalization by the signed map total.
6. There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Edge cases**

- Zero entries count toward size but never advance index.
- There is no zero-total guard if opposite entries cancel, and no explicit rounding of these shares.

**Formula**

`applicable_amount` = item tax sum × row capitalization / total capitalization except final residual

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock and asset accounts | Tax account head | Company currency capitalized allocation | Reverse on cancellation |

**Evidence** [purchase_receipt.py L924–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L924-L954) `PurchaseReceipt.make_tax_gl_entries`

**Tests cited** `TestPurchaseReceipt.test_multiple_actual_charges_per_item_matches_gl_per_account`, `TestPurchaseReceipt.test_valuation_taxes_lcv_repost_after_billing`, `TestPurchaseReceipt.test_tax_account_heads_on_lcv_and_item_repost`

---

<a id="e-stk-rcpt-dlv-315"></a>

### E-STK-RCPT-DLV-315 · Purchase expense pair

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Purchase Receipt · confidence high

When stock expense booking enabled visit stock rows with validated accounts. Round valuation rate times stock quantity at base amount precision then subtract separately rounded landed amount if set. Skip zero. Debit purchase expense and credit its contra using row center and respective cached currencies.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- When stock expense booking enabled visit stock rows with validated accounts.
- Round valuation rate times stock quantity at base amount precision then subtract separately rounded landed amount if set.
- Skip zero.

**Steps**

1. When stock expense booking enabled visit stock rows with validated accounts.
2. Round valuation rate times stock quantity at base amount precision then subtract separately rounded landed amount if set.
3. Skip zero.
4. Debit purchase expense and credit its contra using row center and respective cached currencies.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` controls the pair. The schema defaults `book_stock_expense_gl_entries` to disabled.

**Edge cases**

- Skip zero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase expense | Purchase expense contra | Company valuation excluding landed charges | Reverse both |

**Evidence** [purchase_receipt.py L470–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L470-L473) `PurchaseReceipt.get_gl_entries`; [buying_controller.py L828–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L828-L881) `BuyingController.set_gl_entry_for_purchase_expense`; [accounts_settings.json L782–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L782-L788) `<module>`

**Tests cited** `TestPurchaseReceipt.test_purchase_expense_account`

---

<a id="e-stk-rcpt-dlv-316"></a>

### E-STK-RCPT-DLV-316 · Asset writeback

`state` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Find Assets by receipt and code whose receipt item is this row or empty without status restriction. Set both purchase and net purchase amounts to numeric valuation rate times the conversion factor (default one) times the asset quantity.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- Find Assets by receipt and code whose receipt item is this row or empty without status restriction.

**Steps**

1. Find Assets by receipt and code whose receipt item is this row or empty without status restriction.
2. Set both purchase and net purchase amounts to numeric valuation rate times the conversion factor (default one) times the asset quantity.

**Edge cases**

- Find Assets by receipt and code whose receipt item is this row or empty without status restriction.

**Formula**

`purchase_amount` = `valuation_rate` × effective `conversion_factor` × `asset_quantity`

**Evidence** [purchase_receipt.py L956–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L956-L976) `PurchaseReceipt.update_assets`

**Tests cited** `TestLandedCostVoucher.test_asset_lcv`, `TestPurchaseReceipt.test_assets_bought_in_a_purchase_uom_carry_the_full_value`

---

<a id="e-stk-rcpt-dlv-317"></a>

### E-STK-RCPT-DLV-317 · Receipt status

`state` · trigger `called-by:update_purchase_receipt_status` · applies to Purchase Receipt · confidence high

New amendments become Draft and other new records bypass derivation. Evaluate requested or existing status preserving Closed unless cancelled. Prefer Cancelled, then for submitted records Completed at least 100 billed or zero total nonreturn not fully returned, Return Issued exactly 100 returned, Return for unbilled returns, Partly Billed strictly between zero and 100 then To Bill at zero. Fall back to Draft. Persist changed status with label except cancellation, notify and clear notifications.

**Conditions**

- Evaluate requested or existing status preserving Closed unless cancelled.
- Prefer Cancelled, then for submitted records Completed at least 100 billed or zero total nonreturn not fully returned, Return Issued exactly 100 returned, Return for unbilled returns, Partly Billed strictly between zero and 100 then To Bill at zero.
- Persist changed status with label except cancellation, notify and clear notifications.

**Steps**

1. New amendments become Draft and other new records bypass derivation.
2. Evaluate requested or existing status preserving Closed unless cancelled.
3. Prefer Cancelled, then for submitted records Completed at least 100 billed or zero total nonreturn not fully returned, Return Issued exactly 100 returned, Return for unbilled returns, Partly Billed strictly between zero and 100 then To Bill at zero.
4. Fall back to Draft.
5. Persist changed status with label except cancellation, notify and clear notifications.

**Edge cases**

- Prefer Cancelled, then for submitted records Completed at least 100 billed or zero total nonreturn not fully returned, Return Issued exactly 100 returned, Return for unbilled returns, Partly Billed strictly between zero and 100 then To Bill at zero.

**Evidence** [purchase_receipt.py L978–981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L978-L981) `PurchaseReceipt.update_status`; [status_updater.py L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L120-L132) `<module>`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`; [status_updater.py L236–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L236-L281) `StatusUpdater.get_status`

**Tests cited** `TestPurchaseReceipt.test_closed_purchase_receipt`, `TestPurchaseReceipt.test_status_mapping`

---

<a id="e-stk-rcpt-dlv-318"></a>

### E-STK-RCPT-DLV-318 · Billing cascade

`state` · trigger `called-by:PurchaseReceipt.on_cancel` · applies to Purchase Receipt · confidence high

Write full row amount for rows linked to invoice and invoice child. Otherwise collect order details for redistribution. Refresh distinct affected receipts plus current, respecting modification option. For returns also refresh related landed costs.

**Conditions**

- Write full row amount for rows linked to invoice and invoice child.
- Otherwise collect order details for redistribution.
- For returns also refresh related landed costs.

**Steps**

1. Write full row amount for rows linked to invoice and invoice child.
2. Otherwise collect order details for redistribution.
3. Refresh distinct affected receipts plus current, respecting modification option.
4. For returns also refresh related landed costs.

**Edge cases**

- Otherwise collect order details for redistribution.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.on_cancel`, `PurchaseReceipt.on_submit`.

**Evidence** [purchase_receipt.py L983–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L983-L1000) `PurchaseReceipt.update_billing_status`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status`, `TestPurchaseReceipt.test_pr_billing_status_for_po_invoice_across_multiple_receipts`, `TestPurchaseReceipt.test_pr_billing_status_with_mixed_direct_and_po_invoice`

---

<a id="e-stk-rcpt-dlv-319"></a>

### E-STK-RCPT-DLV-319 · Reserve orders

`automation` · trigger `called-by:PurchaseReceipt.reserve_stock` · applies to Purchase Receipt · confidence high

Skip returns or disabled stock or automatic purchase reservation. Reload and group rows with order and detail by sales order carrying item, warehouse, stock quantity, receipt and detail names and bundle. With groups skip future posting datetimes. Otherwise request notified reservations per order from this receipt.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Skip returns or disabled stock or automatic purchase reservation.
- Reload and group rows with order and detail by sales order carrying item, warehouse, stock quantity, receipt and detail names and bundle.
- With groups skip future posting datetimes.
- Otherwise request notified reservations per order from this receipt.

**Steps**

1. Skip returns or disabled stock or automatic purchase reservation.
2. Reload and group rows with order and detail by sales order carrying item, warehouse, stock quantity, receipt and detail names and bundle.
3. With groups skip future posting datetimes.
4. Otherwise request notified reservations per order from this receipt.

**Settings**

- Stock Settings `enable_stock_reservation` and `auto_reserve_stock_for_sales_order_on_purchase` must both be enabled. The schema defaults `enable_stock_reservation` to disabled. The schema defaults `auto_reserve_stock_for_sales_order_on_purchase` to disabled.

**Refused when**

- A future timestamp produces a reservation warning only.

**Edge cases**

- Skip returns or disabled stock or automatic purchase reservation.
- With groups skip future posting datetimes.
- Otherwise request notified reservations per order from this receipt.

**Evidence** [purchase_receipt.py L1006–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1006-L1042) `PurchaseReceipt.reserve_stock_for_sales_order`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`; [stock_settings.json L403–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L403-L410) `<module>`

---

<a id="e-stk-rcpt-dlv-320"></a>

### E-STK-RCPT-DLV-320 · Plan allocation

`calculation` · trigger `called-by:PurchaseReceipt.reserve_stock` · applies to Purchase Receipt · confidence high

With reservation enabled outside returns require plan references and opted-in plans. Reload then for each matching receipt row round lesser of stock quantity and outstanding plan-item demand at row stock precision. Skip nonpositive shares. Reduce shared plan and item balance.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- With reservation enabled outside returns require plan references and opted-in plans.
- Reload then for each matching receipt row round lesser of stock quantity and outstanding plan-item demand at row stock precision.
- Skip nonpositive shares.

**Steps**

1. With reservation enabled outside returns require plan references and opted-in plans.
2. Reload then for each matching receipt row round lesser of stock quantity and outstanding plan-item demand at row stock precision.
3. Skip nonpositive shares.
4. Reduce shared plan and item balance.

**Settings**

- Stock Settings `enable_stock_reservation` gates plan allocation. The schema defaults `enable_stock_reservation` to disabled.

**Edge cases**

- Skip nonpositive shares.

**Formula**

`qty_to_reserve` = rounded minimum of `stock_qty` and unreserved balance

**Evidence** [purchase_receipt.py L1044–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1044-L1073) `PurchaseReceipt.reserve_stock_for_production_plan`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`

---

<a id="e-stk-rcpt-dlv-321"></a>

### E-STK-RCPT-DLV-321 · Transfer plan reservations

`automation` · trigger `called-by:PurchaseReceipt.reserve_stock` · applies to Purchase Receipt · confidence high

Copy allocated rows replacing stock quantity, identifying plan and request plan detail, receipt and receipt detail and supplying a singleton bundle list. Skip empty allocations. Create reservations then request transfers from plans to work orders for collected plan names.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Skip empty allocations.
- Create reservations then request transfers from plans to work orders for collected plan names.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-320).

**Steps**

1. Copy allocated rows replacing stock quantity, identifying plan and request plan detail, receipt and receipt detail and supplying a singleton bundle list.
2. Skip empty allocations.
3. Create reservations then request transfers from plans to work orders for collected plan names.

**Edge cases**

- Skip empty allocations.

**Evidence** [purchase_receipt.py L1074–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1074-L1098) `PurchaseReceipt.reserve_stock_for_production_plan`

---

<a id="e-stk-rcpt-dlv-322"></a>

### E-STK-RCPT-DLV-322 · Unreserved production demand

`calculation` · trigger `called-by:PurchaseReceipt.reserve_stock_for_production_plan` · applies to Purchase Receipt · confidence high

Group required BOM quantities on Material Request Plan Item by selected plan and item. Subtract submitted Production Plan reservations by same keys only for details among selected plan items or sourced from Purchase Receipt. Missing keys start at zero and negatives remain.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Subtract submitted Production Plan reservations by same keys only for details among selected plan items or sourced from Purchase Receipt.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-320).

**Steps**

1. Group required BOM quantities on Material Request Plan Item by selected plan and item.
2. Subtract submitted Production Plan reservations by same keys only for details among selected plan items or sourced from Purchase Receipt.
3. Missing keys start at zero and negatives remain.

**Edge cases**

- Missing keys start at zero and negatives remain.

**Formula**

`unreserved_qty` = sum of `required_bom_qty` − qualifying sum of `reserved_qty`

**Evidence** [purchase_receipt.py L1100–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1100-L1133) `PurchaseReceipt.get_unreserved_qty_for_production_plans`

---

<a id="e-stk-rcpt-dlv-323"></a>

### E-STK-RCPT-DLV-323 · Opted-in plans

`integration` · trigger `called-by:PurchaseReceipt.reserve_stock_for_production_plan` · applies to Purchase Receipt · confidence high

Read distinct referenced Production Plan names and `reserve_stock` flags, returning only flagged names without filtering status.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Read distinct referenced Production Plan names and `reserve_stock` flags, returning only flagged names without filtering status.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-320).

**Settings**

- Production Plan `reserve_stock` opts into reservation. The schema defaults `reserve_stock` to disabled.

**Evidence** [purchase_receipt.py L1135–1152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1135-L1152) `PurchaseReceipt.get_reservable_production_plans`; [production_plan.json L447–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.json#L447-L452) `<module>`

---

<a id="e-stk-rcpt-dlv-324"></a>

### E-STK-RCPT-DLV-324 · Plan references

`integration` · trigger `called-by:PurchaseReceipt.reserve_stock_for_production_plan` · applies to Purchase Receipt · confidence high

Select submitted Material Request Item rows named on receipt children. Keep first per name with populated plan, including request plan item. Return empty without references.

**Conditions**

- Reservation runs after ledger processing in [E-STK-RCPT-DLV-289](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-289).
- Keep first per name with populated plan, including request plan item.
- Return empty without references.
- The production plan path requires a nonreturn and enabled reservation under [E-STK-RCPT-DLV-320](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-320).

**Steps**

1. Select submitted Material Request Item rows named on receipt children.
2. Keep first per name with populated plan, including request plan item.
3. Return empty without references.

**Edge cases**

- Return empty without references.

**Evidence** [purchase_receipt.py L1154–1177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1154-L1177) `PurchaseReceipt.get_production_plan_references`

---

<a id="e-stk-rcpt-dlv-325"></a>

### E-STK-RCPT-DLV-325 · Recalculate eligible stock

`state` · trigger `called-by:adjust_incoming_rate_for_pr` · applies to Purchase Receipt · confidence high

Read all rejected warehouses from receipt children. Set `recalculate_rate` on Stock Ledger Entry rows of this receipt type and number outside that warehouse list without filtering cancellation.

**Conditions**

- Set `recalculate_rate` on Stock Ledger Entry rows of this receipt type and number outside that warehouse list without filtering cancellation.

**Steps**

1. Read all rejected warehouses from receipt children.
2. Set `recalculate_rate` on Stock Ledger Entry rows of this receipt type and number outside that warehouse list without filtering cancellation.

**Evidence** [purchase_receipt.py L1179–1191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1179-L1191) `PurchaseReceipt.enable_recalculate_rate_in_sles`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_rate_on_repost_ignores_the_rejected_warehouse`, `TestPurchaseReceipt.test_unvalued_rejected_material_stays_unvalued_on_repost`

---

<a id="e-stk-rcpt-dlv-326"></a>

### E-STK-RCPT-DLV-326 · Invoice price eligibility

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

For ordinary receipts select rows whose net rate equals mapped invoice detail rate exactly. For returns join referenced original rows by linked invoice detail and select returns whose original and invoice net rates match.

**Conditions**

- For ordinary receipts select rows whose net rate equals mapped invoice detail rate exactly.
- For returns join referenced original rows by linked invoice detail and select returns whose original and invoice net rates match.

**Steps**

1. For ordinary receipts select rows whose net rate equals mapped invoice detail rate exactly.
2. For returns join referenced original rows by linked invoice detail and select returns whose original and invoice net rates match.

**Evidence** [purchase_receipt.py L1194–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1194-L1210) `get_rows_at_invoice_rate`

**Tests cited** `TestPurchaseReceipt.test_receipt_from_invoice_at_another_rate_books_matching_account_currency_amounts`, `TestPurchaseReceipt.test_return_of_receipt_from_invoice_at_another_rate_reverses_exchange_difference`, `TestPurchaseReceipt.test_return_in_another_uom_reverses_exchange_difference`

---

<a id="e-stk-rcpt-dlv-327"></a>

### E-STK-RCPT-DLV-327 · Warehouse valuation delta

`calculation` · trigger `called-by:PurchaseReceipt.make_item_gl_entries` · applies to Purchase Receipt · confidence high

Sum uncancelled Purchase Receipt stock ledger value differences for voucher number grouped by detail and warehouse. Single-key lookup restricts both and returns numeric zero for absent totals.

**Conditions**

- Sum uncancelled Purchase Receipt stock ledger value differences for voucher number grouped by detail and warehouse.
- Single-key lookup restricts both and returns numeric zero for absent totals.

**Steps**

1. Sum uncancelled Purchase Receipt stock ledger value differences for voucher number grouped by detail and warehouse.
2. Single-key lookup restricts both and returns numeric zero for absent totals.

**Edge cases**

- Single-key lookup restricts both and returns numeric zero for absent totals.

**Formula**

value = sum of `stock_value_difference`

**Evidence** [purchase_receipt.py L1213–1226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1213-L1226) `get_stock_value_differences`; [purchase_receipt.py L1229–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1229-L1244) `get_stock_value_difference`

**Tests cited** `TestPurchaseReceipt.test_gl_entries_read_stock_value_differences_in_one_query`, `TestPurchaseReceipt.test_internal_transfer_that_rejects_material_into_transit`

---

<a id="e-stk-rcpt-dlv-328"></a>

### E-STK-RCPT-DLV-328 · Proportional order amount

`calculation` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

Start each receipt row in chronological order at direct billing. Only with nonzero order billing and direct below net, when direct is zero and nonzero order quantity exceeds net quantity, allocate remaining order amount times net quantity divided by remaining order quantity. Reduce both pools by allocated amount and net quantity.

**Conditions**

- Only with nonzero order billing and direct below net, when direct is zero and nonzero order quantity exceeds net quantity, allocate remaining order amount times net quantity divided by remaining order quantity.

**Steps**

1. Start each receipt row in chronological order at direct billing.
2. Only with nonzero order billing and direct below net, when direct is zero and nonzero order quantity exceeds net quantity, allocate remaining order amount times net quantity divided by remaining order quantity.
3. Reduce both pools by allocated amount and net quantity.

**Edge cases**

- Only with nonzero order billing and direct below net, when direct is zero and nonzero order quantity exceeds net quantity, allocate remaining order amount times net quantity divided by remaining order quantity.

**Formula**

`billed_amt_against_pr` = `billed_amt_against_po` × `net_qty` / `billed_qty_against_po`

**Evidence** [purchase_receipt.py L1247–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1247-L1285) `update_billed_amount_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status_for_po_invoice_across_multiple_receipts`, `TestPurchaseReceipt.test_po_invoice_split_over_receipts_nets_their_returns`

---

<a id="e-stk-rcpt-dlv-329"></a>

### E-STK-RCPT-DLV-329 · Consume amount shortfall

`calculation` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity. Add the lesser of the remaining order amount and the shortfall to direct billing. Reduce the order amount by that share and multiply the order quantity by the fraction of the original balance left.

**Conditions**

- If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity.

**Steps**

1. If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity.
2. Add the lesser of the remaining order amount and the shortfall to direct billing.
3. Reduce the order amount by that share and multiply the order quantity by the fraction of the original balance left.

**Edge cases**

- If order billing is nonzero and direct billing falls below the receipt's net amount, use the shortfall method whenever direct billing is nonzero, order quantity is zero or that quantity does not exceed net receipt quantity.

**Formula**

remaining quantity = `billed_qty_against_po` × (one − `consumed_amt_against_po` / `billed_amt_against_po`)

**Evidence** [purchase_receipt.py L1267–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1267-L1273) `update_billed_amount_based_on_po`; [purchase_receipt.py L1286–1296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1286-L1296) `update_billed_amount_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status_with_mixed_direct_and_po_invoice`

---

<a id="e-stk-rcpt-dlv-330"></a>

### E-STK-RCPT-DLV-330 · Persist allocated billing

`state` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

Only changed amounts are written. Use matching child on supplied current document when parent matches, otherwise update by name directly. Respect `update_modified` and return changed parent names, potentially repeated.

**Conditions**

- Only changed amounts are written.
- Use matching child on supplied current document when parent matches, otherwise update by name directly.

**Steps**

1. Only changed amounts are written.
2. Use matching child on supplied current document when parent matches, otherwise update by name directly.
3. Respect `update_modified` and return changed parent names, potentially repeated.

**Edge cases**

- Use matching child on supplied current document when parent matches, otherwise update by name directly.

**Evidence** [purchase_receipt.py L1298–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1298-L1315) `update_billed_amount_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status_for_po_invoice_across_multiple_receipts`

---

<a id="e-stk-rcpt-dlv-331"></a>

### E-STK-RCPT-DLV-331 · Net receipt basis

`calculation` · trigger `called-by:update_billed_amount_based_on_po` · applies to Purchase Receipt · confidence high

Unless billing rejected quantities load accepted return quantities by row. Reduce quantity by returned units and amount by returned units times rate. When enabled use zero returns without adding rejected quantity here.

**Conditions**

- Unless billing rejected quantities load accepted return quantities by row.
- When enabled use zero returns without adding rejected quantity here.

**Steps**

1. Unless billing rejected quantities load accepted return quantities by row.
2. Reduce quantity by returned units and amount by returned units times rate.
3. When enabled use zero returns without adding rejected quantity here.

**Settings**

- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` suppresses this netting. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled.

**Edge cases**

- When enabled use zero returns without adding rejected quantity here.

**Formula**

`net_amount` = amount − `returned_qty` × rate

**Evidence** [purchase_receipt.py L1318–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1318-L1326) `set_qty_and_amount_net_of_returns`; [buying_settings.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L140-L146) `<module>`

**Tests cited** `TestPurchaseReceipt.test_po_invoice_split_over_receipts_nets_their_returns`

---

<a id="e-stk-rcpt-dlv-332"></a>

### E-STK-RCPT-DLV-332 · Receipt sequence

`integration` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

Join submitted nonreturn receipts to rows of requested order details. Return identity, parent, accepted and rejected quantities, amount, rate, billed value and order detail. Order by combined posting datetime, name and row index.

**Steps**

1. Join submitted nonreturn receipts to rows of requested order details.
2. Return identity, parent, accepted and rejected quantities, amount, rate, billed value and order detail.
3. Order by combined posting datetime, name and row index.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `update_billed_amount_based_on_po`.

**Evidence** [purchase_receipt.py L1329–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1329-L1359) `get_purchase_receipts_against_po_details`

**Tests cited** `TestPurchaseReceipt.test_po_invoice_qty_spread_fifo_when_landed_cost_follows_invoice_rate`

---

<a id="e-stk-rcpt-dlv-333"></a>

### E-STK-RCPT-DLV-333 · Receipt amount pool

`calculation` · trigger `called-by:update_billed_amount_based_on_po` · applies to Purchase Receipt · confidence high

For requested receipt details sum invoice row amounts grouped by detail on submitted invoices, counting returns only when receipt billing updates are enabled. Empty input yields empty mapping.

**Conditions**

- For requested receipt details sum invoice row amounts grouped by detail on submitted invoices, counting returns only when receipt billing updates are enabled.

**Steps**

1. For requested receipt details sum invoice row amounts grouped by detail on submitted invoices, counting returns only when receipt billing updates are enabled.
2. Empty input yields empty mapping.

**Edge cases**

- Empty input yields empty mapping.

**Formula**

`billed_amt` = sum of amount

**Evidence** [purchase_receipt.py L1362–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1362-L1383) `get_billed_amount_against_pr`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`

**Tests cited** `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_amount_billing`

---

<a id="e-stk-rcpt-dlv-334"></a>

### E-STK-RCPT-DLV-334 · Order billing pool

`calculation` · trigger `called-by:update_billed_amount_based_on_po` · applies to Purchase Receipt · confidence high

For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail. Exclude returns unless updating receipt billing. Empty input yields empty mapping.

**Conditions**

- For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail.
- Exclude returns unless updating receipt billing.

**Steps**

1. For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail.
2. Exclude returns unless updating receipt billing.
3. Empty input yields empty mapping.

**Edge cases**

- For requested order details sum amounts and quantities grouped by order row for submitted invoices without stock update and with null receipt detail.
- Empty input yields empty mapping.

**Formula**

`billed_amt` = sum of amount and `billed_qty` = sum of qty

**Evidence** [purchase_receipt.py L1386–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1386-L1413) `get_billed_amount_against_po`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`

**Tests cited** `TestPurchaseReceipt.test_non_updating_order_debit_note_kept_out_of_invoice_split`

---

<a id="e-stk-rcpt-dlv-335"></a>

### E-STK-RCPT-DLV-335 · Billing refresh switches

`state` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

Always persist calculated `per_billed` with overbilling validation default on. Only when `update_modified` is true recompute persistent status and notify. Independently when `adjust_incoming_rate` is enabled compute invoice differences then refresh valuation. The percentage write itself does not receive the caller’s timestamp option. Status refresh defaults on and rate adjustment defaults off.

**Conditions**

- Always persist calculated `per_billed` with overbilling validation default on.
- Only when `update_modified` is true recompute persistent status and notify.
- Independently when `adjust_incoming_rate` is enabled compute invoice differences then refresh valuation.

**Steps**

1. Always persist calculated `per_billed` with overbilling validation default on.
2. Only when `update_modified` is true recompute persistent status and notify.
3. Independently when `adjust_incoming_rate` is enabled compute invoice differences then refresh valuation.
4. The percentage write itself does not receive the caller’s timestamp option.
5. Status refresh defaults on and rate adjustment defaults off.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.update_billing_status`, `update_landed_cost_of_returned_receipts`.

**Evidence** [purchase_receipt.py L1416–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1416-L1430) `update_billing_percentage`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_billing_repair_patch_recalculates_order_billed_receipts`

---

<a id="e-stk-rcpt-dlv-336"></a>

### E-STK-RCPT-DLV-336 · Percentage method

`calculation` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check. Pass rejected billing setting to either.

**Conditions**

- Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check.

**Steps**

1. Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check.
2. Pass rejected billing setting to either.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` selects quantity mode. The schema defaults `set_landed_cost_based_on_purchase_invoice_rate` to disabled.
- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` includes rejects. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled.

**Edge cases**

- Use quantity-weighted billing when invoice rates determine landed cost, otherwise amount billing with caller’s overbilling check.

**Evidence** [purchase_receipt.py L1433–1439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1433-L1439) `get_percent_billed`; [buying_settings.json L175–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L175-L182) `<module>`; [buying_settings.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L140-L146) `<module>`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`

---

<a id="e-stk-rcpt-dlv-337"></a>

### E-STK-RCPT-DLV-337 · Amount percentage

`calculation` · trigger `called-by:get_percent_billed` · applies to Purchase Receipt · confidence high

Deduct returned units times rate from amount for pending. When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount. Weight by the absolute value of the sum of original and rejected amounts unless pending positive, then take larger of pending and billed. Sum absolute billed values. On returns replace a zero running denominator with nonzero running billed. Use denominator one if still zero and nearest-even rounding at six places.

**Conditions**

- Deduct returned units times rate from amount for pending.
- When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount.
- Weight by the absolute value of the sum of original and rejected amounts unless pending positive, then take larger of pending and billed.
- On returns replace a zero running denominator with nonzero running billed.
- Use denominator one if still zero and nearest-even rounding at six places.

**Steps**

1. Deduct returned units times rate from amount for pending.
2. When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount.
3. Weight by the absolute value of the sum of original and rejected amounts unless pending positive, then take larger of pending and billed.
4. Sum absolute billed values.
5. On returns replace a zero running denominator with nonzero running billed.
6. Use denominator one if still zero and nearest-even rounding at six places.

**Edge cases**

- When billing rejects instead add rejected quantity times rate rounded at amount precision to original amount.
- On returns replace a zero running denominator with nonzero running billed.
- Use denominator one if still zero and nearest-even rounding at six places.

**Formula**

percentage = 100 × `total_billed_amount` / effective `total_amount`

**Evidence** [purchase_receipt.py L1442–1471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1442-L1471) `get_percent_billed_by_amount`; [purchase_receipt.py L1489–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1489-L1489) `get_percent_billed_by_amount`

**Tests cited** `TestPurchaseReceipt.test_pr_billing_status`, `TestPurchaseReceipt.test_purchase_return_status_with_debit_note`, `TestPurchaseReceipt.test_rejected_returns_do_not_lower_billed_percentage`

---

<a id="e-stk-rcpt-dlv-338"></a>

### E-STK-RCPT-DLV-338 · Excess billing

`validation` · trigger `called-by:get_percent_billed` · applies to Purchase Receipt · confidence high

With validation enabled and nonzero original plus rejection amount, test only billed greater than that base. Round billed divided by base times 100 less 100 to two places. Equality to allowance passes.

**Conditions**

- With validation enabled and nonzero original plus rejection amount, test only billed greater than that base.

**Settings**

- Accounts Settings `over_billing_allowance` sets threshold and `role_allowed_to_over_bill` permits exceptions. The schema declares no explicit default for `over_billing_allowance`. The schema declares no explicit default for `role_allowed_to_over_bill`.

**Refused when**

- Above allowance without override role report item and row with excess above allowance rounded to two places.

**Evidence** [purchase_receipt.py L1473–1487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1473-L1487) `get_percent_billed_by_amount`; [accounts_settings.json L224–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L224-L230) `<module>`; [accounts_settings.json L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L275-L282) `<module>`

---

<a id="e-stk-rcpt-dlv-339"></a>

### E-STK-RCPT-DLV-339 · Weighted quantity percentage

`calculation` · trigger `called-by:get_percent_billed` · applies to Purchase Receipt · confidence high

Skip zero billable rows. When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity. Multiply weights by invoiced divided by billable capped at one without lower bound. Divide summed contributions by total weight or one and round percentage nearest-even at six places.

**Conditions**

- Skip zero billable rows.
- When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity.
- Multiply weights by invoiced divided by billable capped at one without lower bound.

**Steps**

1. Skip zero billable rows.
2. When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity.
3. Multiply weights by invoiced divided by billable capped at one without lower bound.
4. Divide summed contributions by total weight or one and round percentage nearest-even at six places.

**Edge cases**

- Skip zero billable rows.
- When any remaining rate is nonzero weight all by the absolute value of quantity times rate, otherwise absolute quantity.

**Formula**

percentage = 100 × `billed_weight` / effective `total_weight`

**Evidence** [purchase_receipt.py L1492–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1492-L1508) `get_percent_billed_by_qty`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_zero_rate_receipt_billed_by_qty`, `TestPurchaseReceipt.test_zero_rate_row_billed_by_qty_when_paid_row_returned`

---

<a id="e-stk-rcpt-dlv-340"></a>

### E-STK-RCPT-DLV-340 · Billable units

`calculation` · trigger `called-by:get_percent_billed_by_qty` · applies to Purchase Receipt · confidence high

When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted. If no computed row is positive repeat for all rows with zero returns.

**Conditions**

- When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted.
- If no computed row is positive repeat for all rows with zero returns.

**Steps**

1. When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted.
2. If no computed row is positive repeat for all rows with zero returns.

**Edge cases**

- When billing rejects add rejected to accepted quantity, otherwise subtract numeric returns from accepted.
- If no computed row is positive repeat for all rows with zero returns.

**Formula**

ordinary billable = qty − `returned_qty`

**Evidence** [purchase_receipt.py L1511–1520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1511-L1520) `get_billable_qty_by_row`; [purchase_receipt.py L1523–1527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1523-L1527) `get_billable_qty`

**Tests cited** `TestPurchaseReceipt.test_fully_returned_receipt_skipped_in_po_invoice_split`, `TestPurchaseReceipt.test_fully_returned_row_left_out_of_qty_billing`, `TestPurchaseReceipt.test_fully_rejected_return_billed_by_qty`

---

<a id="e-stk-rcpt-dlv-341"></a>

### E-STK-RCPT-DLV-341 · Receipt invoicing precedence

`calculation` · trigger `called-by:get_percent_billed_by_qty` · applies to Purchase Receipt · confidence high

Start with billing-only direct quantities. Overlay allocations for any linked order details. Finally force every row with invoice detail to numeric accepted quantity.

**Conditions**

- Start with billing-only direct quantities.
- Overlay allocations for any linked order details.
- Finally force every row with invoice detail to numeric accepted quantity.

**Steps**

1. Start with billing-only direct quantities.
2. Overlay allocations for any linked order details.
3. Finally force every row with invoice detail to numeric accepted quantity.

**Evidence** [purchase_receipt.py L1530–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1530-L1545) `get_receipt_invoiced_qty`

**Tests cited** `TestPurchaseReceipt.test_per_billed_by_qty_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_qty_billing`

---

<a id="e-stk-rcpt-dlv-342"></a>

### E-STK-RCPT-DLV-342 · Order quantity allocation

`calculation` · trigger `called-by:get_receipt_invoiced_qty` · applies to Purchase Receipt · confidence high

In receipt order compute direct billing-only quantity and billable quantity net of accepted returns unless billing rejects. Take lesser of unused row capacity and available order quantity floored at zero. Reduce remaining order quantity and return direct plus share.

**Conditions**

- In receipt order compute direct billing-only quantity and billable quantity net of accepted returns unless billing rejects.

**Steps**

1. In receipt order compute direct billing-only quantity and billable quantity net of accepted returns unless billing rejects.
2. Take lesser of unused row capacity and available order quantity floored at zero.
3. Reduce remaining order quantity and return direct plus share.

**Edge cases**

- Take lesser of unused row capacity and available order quantity floored at zero.

**Formula**

`qty_from_po` = maximum of zero and minimum of `billable_qty` − `direct_qty` and `available_qty`

**Evidence** [purchase_receipt.py L1548–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1548-L1567) `get_invoiced_qty_based_on_po`

**Tests cited** `TestPurchaseReceipt.test_po_invoice_qty_spread_fifo_when_landed_cost_follows_invoice_rate`, `TestPurchaseReceipt.test_fully_returned_receipt_skipped_in_po_invoice_split`

---

<a id="e-stk-rcpt-dlv-343"></a>

### E-STK-RCPT-DLV-343 · Order quantity population

`calculation` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty. Count returns only if updating receipt billing.

**Conditions**

- Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty.
- Count returns only if updating receipt billing.

**Steps**

1. Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty.
2. Count returns only if updating receipt billing.

**Edge cases**

- Sum invoice quantities by requested order detail for submitted nonstock-updating invoices where receipt detail is null or empty.

**Formula**

quantity = sum of qty

**Evidence** [purchase_receipt.py L1570–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1570-L1590) `get_qty_invoiced_against_po_for_receipts`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`

**Tests cited** `TestPurchaseReceipt.test_non_updating_order_debit_note_kept_out_of_invoice_split`

---

<a id="e-stk-rcpt-dlv-344"></a>

### E-STK-RCPT-DLV-344 · Invoice adjustment quantity

`calculation` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

Load direct and order-based totals. For each supplied row start adjustment at zero. Require nonnull billed and original amount plus either total. Prefer direct quantity. If falsy and order data exists consume lesser of row quantity and order remainder, reducing that pool.

**Conditions**

- For each supplied row start adjustment at zero.
- Require nonnull billed and original amount plus either total.
- If falsy and order data exists consume lesser of row quantity and order remainder, reducing that pool.

**Steps**

1. Load direct and order-based totals.
2. For each supplied row start adjustment at zero.
3. Require nonnull billed and original amount plus either total.
4. Prefer direct quantity.
5. If falsy and order data exists consume lesser of row quantity and order remainder, reducing that pool.

**Edge cases**

- For each supplied row start adjustment at zero.

**Evidence** [purchase_receipt.py L1593–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1593-L1616) `set_amount_difference_with_purchase_invoice`

**Tests cited** `TestPurchaseReceipt.test_set_lcv_from_pi_created_against_po`

---

<a id="e-stk-rcpt-dlv-345"></a>

### E-STK-RCPT-DLV-345 · Invoice adjustment amount

`calculation` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

Use direct summed amount whenever a direct record exists. Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool. For truthy quantity extend billed unit amount over full receipt quantity less base net. Round adjustment including default zero at row amount precision and persist without changing modification time.

**Conditions**

- Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool.
- For truthy quantity extend billed unit amount over full receipt quantity less base net.
- Round adjustment including default zero at row amount precision and persist without changing modification time.

**Steps**

1. Use direct summed amount whenever a direct record exists.
2. Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool.
3. For truthy quantity extend billed unit amount over full receipt quantity less base net.
4. Round adjustment including default zero at row amount precision and persist without changing modification time.

**Edge cases**

- Otherwise allocate order amount by consumed quantity divided by quantity before consumption or zero for zero denominator and reduce amount pool.
- Round adjustment including default zero at row amount precision and persist without changing modification time.

**Formula**

`adjusted_amt` = `billed_amt` / qty × receipt quantity − `base_net_amount`

**Evidence** [purchase_receipt.py L1617–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1617-L1638) `set_amount_difference_with_purchase_invoice`

**Tests cited** `TestPurchaseReceipt.test_rate_debit_note_lowers_landed_cost`, `TestPurchaseReceipt.test_rate_debit_note_on_part_of_invoiced_qty`, `TestPurchaseReceipt.test_srbnb_with_inclusive_tax_and_rate_change_in_pi`

---

<a id="e-stk-rcpt-dlv-346"></a>

### E-STK-RCPT-DLV-346 · Debit note classification

`calculation` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

For requested receipt details group submitted invoice rows with their parents. Sum all base net amounts. For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity. Only `billing_only` excludes returns not updating receipt billing. Empty references return empty.

**Conditions**

- For requested receipt details group submitted invoice rows with their parents.
- For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity.
- Only `billing_only` excludes returns not updating receipt billing.

**Steps**

1. For requested receipt details group submitted invoice rows with their parents.
2. Sum all base net amounts.
3. For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity.
4. Only `billing_only` excludes returns not updating receipt billing.
5. Empty references return empty.

**Edge cases**

- For returns that do not update stock referencing a nonblank original invoice item put negated quantity into separate debit total instead of ordinary quantity.
- Empty references return empty.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `get_receipt_invoiced_qty`, `set_amount_difference_with_purchase_invoice`.

**Formula**

amount = sum of `base_net_amount`

**Evidence** [purchase_receipt.py L1641–1668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1641-L1668) `get_billed_qty_amount_against_purchase_receipt`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`; [purchase_receipt.py L1687–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1687-L1693) `is_invoice_debit_note`

**Tests cited** `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_qty_billing`, `TestPurchaseReceipt.test_non_updating_debit_note_kept_in_landed_cost`, `TestPurchaseReceipt.test_rate_debit_note_lowers_landed_cost`

---

<a id="e-stk-rcpt-dlv-347"></a>

### E-STK-RCPT-DLV-347 · Physical debit reduction

`calculation` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

For nonzero debit totals reduce ordinary billed quantity by lesser of debit quantity and unconsumed accepted returns. Replace with zero only when rounded to nine places it vanishes. Otherwise retain full precision.

**Conditions**

- For nonzero debit totals reduce ordinary billed quantity by lesser of debit quantity and unconsumed accepted returns.
- Replace with zero only when rounded to nine places it vanishes.
- Otherwise retain full precision.

**Steps**

1. For nonzero debit totals reduce ordinary billed quantity by lesser of debit quantity and unconsumed accepted returns.
2. Replace with zero only when rounded to nine places it vanishes.
3. Otherwise retain full precision.

**Edge cases**

- Replace with zero only when rounded to nine places it vanishes.
- Otherwise retain full precision.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `get_receipt_invoiced_qty`, `set_amount_difference_with_purchase_invoice`.

**Formula**

remaining billed quantity = billed quantity − minimum of debit quantity and unused returns

**Evidence** [purchase_receipt.py L1669–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1669-L1679) `get_billed_qty_amount_against_purchase_receipt`

**Tests cited** `TestPurchaseReceipt.test_debit_notes_leave_no_float_residue_in_billed_qty`, `TestPurchaseReceipt.test_debit_notes_keep_a_billed_qty_below_qty_precision`, `TestPurchaseReceipt.test_debit_note_for_returned_goods_keeps_landed_cost`

---

<a id="e-stk-rcpt-dlv-348"></a>

### E-STK-RCPT-DLV-348 · Unused accepted returns

`calculation` · trigger `called-by:get_billed_qty_amount_against_purchase_receipt` · applies to Purchase Receipt · confidence high

Join submitted invoice rows through submitted receipt returns to requested originals excluding rejected warehouse returns. Group by original row and factor and divide summed absolute invoice quantities times invoice factors by original factor. Subtract this from returned quantities flooring at zero.

**Steps**

1. Join submitted invoice rows through submitted receipt returns to requested originals excluding rejected warehouse returns.
2. Group by original row and factor and divide summed absolute invoice quantities times invoice factors by original factor.
3. Subtract this from returned quantities flooring at zero.

**Edge cases**

- Subtract this from returned quantities flooring at zero.

**Formula**

unused = maximum of zero and returned less billed returns

**Evidence** [purchase_receipt.py L1696–1728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1696-L1728) `get_returned_qty_left_for_invoice_debit_notes`

**Tests cited** `TestPurchaseReceipt.test_debit_notes_on_a_return_in_another_uom_count_in_the_receipt_row_uom`, `TestPurchaseReceipt.test_debit_note_of_receipt_return_leaves_rate_debit_note_a_rate_change`

---

<a id="e-stk-rcpt-dlv-349"></a>

### E-STK-RCPT-DLV-349 · Refresh returned cost

`state` · trigger `called-by:PurchaseReceipt.update_billing_status` · applies to Purchase Receipt · confidence high

Only with invoice-rate landed cost enabled, refresh each qualifying original receipt’s billing with caller timestamp option and incoming rate adjustment enabled.

**Conditions**

- Only with invoice-rate landed cost enabled, refresh each qualifying original receipt’s billing with caller timestamp option and incoming rate adjustment enabled.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` activates repricing. The schema defaults `set_landed_cost_based_on_purchase_invoice_rate` to disabled.

**Evidence** [purchase_receipt.py L1731–1740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1731-L1740) `update_landed_cost_of_returned_receipts`; [buying_settings.json L175–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L175-L182) `<module>`

**Tests cited** `TestPurchaseReceipt.test_rate_debit_note_leaves_receipt_cost_without_invoice_rate_landed_cost`, `TestPurchaseReceipt.test_receipt_return_after_debit_note_keeps_landed_cost`

---

<a id="e-stk-rcpt-dlv-350"></a>

### E-STK-RCPT-DLV-350 · Repricing population

`integration` · trigger `called-by:update_landed_cost_of_returned_receipts` · applies to Purchase Receipt · confidence high

Return distinct originals for named returns with a nonblank original row linked to submitted invoice children of return invoices that do not update stock referencing an original invoice row. Do not require the receipt return itself submitted. Empty input returns empty.

**Conditions**

- Return distinct originals for named returns with a nonblank original row linked to submitted invoice children of return invoices that do not update stock referencing an original invoice row.
- Do not require the receipt return itself submitted.

**Steps**

1. Return distinct originals for named returns with a nonblank original row linked to submitted invoice children of return invoices that do not update stock referencing an original invoice row.
2. Do not require the receipt return itself submitted.
3. Empty input returns empty.

**Edge cases**

- Empty input returns empty.

**Evidence** [purchase_receipt.py L1743–1769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1743-L1769) `get_returned_receipts_with_invoice_debit_notes`; [purchase_receipt.py L1687–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1687-L1693) `is_invoice_debit_note`

**Tests cited** `TestPurchaseReceipt.test_receipt_return_row_without_reference_skips_other_debit_notes`

---

<a id="e-stk-rcpt-dlv-351"></a>

### E-STK-RCPT-DLV-351 · Valuation order pool

`calculation` · trigger `called-by:set_amount_difference_with_purchase_invoice` · applies to Purchase Receipt · confidence high

Collect distinct order details of receipt rows without invoice detail. For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions. No matches produce an empty map.

**Conditions**

- Collect distinct order details of receipt rows without invoice detail.
- For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions.

**Steps**

1. Collect distinct order details of receipt rows without invoice detail.
2. For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions.
3. No matches produce an empty map.

**Edge cases**

- For matching submitted invoice rows with null receipt detail sum quantity and base net amount by order detail, without stock or billing-update restrictions.
- No matches produce an empty map.

**Formula**

order amount = sum of `base_net_amount`

**Evidence** [purchase_receipt.py L1772–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1772-L1812) `get_billed_qty_amount_against_purchase_order`

**Tests cited** `TestPurchaseReceipt.test_set_lcv_from_pi_created_against_po`

---

<a id="e-stk-rcpt-dlv-352"></a>

### E-STK-RCPT-DLV-352 · Force incoming repricing

`state` · trigger `called-by:update_billing_percentage` · applies to Purchase Receipt · confidence high

Refresh valuation preserving outgoing rates and persist all item children directly. For Purchase Receipt mark stock entries for rate recalculation. Force future stock and accounting repost.

**Conditions**

- For Purchase Receipt mark stock entries for rate recalculation.

**Steps**

1. Refresh valuation preserving outgoing rates and persist all item children directly.
2. For Purchase Receipt mark stock entries for rate recalculation.
3. Force future stock and accounting repost.

**Evidence** [purchase_receipt.py L1815–1824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1824) `adjust_incoming_rate_for_pr`

**Tests cited** `TestPurchaseReceipt.test_rate_debit_note_lowers_landed_cost`, `TestPurchaseReceipt.test_purchase_return_rate_on_repost_ignores_the_rejected_warehouse`

---
