---
title: "E-ACC-SINV: rules 625 to 747"
description: "Rule catalogue for Sales invoice and point of sale, part 6 of 8."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 8 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-625"></a>

### E-ACC-SINV-625 · Initialize sale form

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Clear the selected tender mode and create a new document, reusing a matching form when possible, with empty items and POS enabled; a Sales Invoice is also marked as created at the checkout. Supply a missing company, set a missing POS profile and replace a different profile on returns. The profile warehouse is assigned in every case; the checkout defaults trigger runs only when the document has a company.

**Conditions**

- The checkout defaults trigger runs only when the document has a company.

**Steps**

1. Create the empty POS document.
2. Supply company and profile where missing, or replace the profile on a return.
3. Assign the profile warehouse.
4. When a company is present, trigger the checkout defaults.

**Evidence** [pos_controller.js L591–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L591-L632) `<module>`; [pos_controller.js L658–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L658-L671) `<module>`

---

<a id="e-acc-sinv-626"></a>

### E-ACC-SINV-626 · Add a selected batch

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Request details for one unit with item, batch, unit, warehouse, party, company, list, currencies, rates and pricing choice. Close details and issue a one-unit increment with the returned list rate.

**Steps**

1. Request details for one unit with item, batch, unit, warehouse, party, company, list, currencies, rates and pricing choice.
2. Close details and issue a one-unit increment with the returned list rate.

**Evidence** [pos_controller.js L677–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L677-L723) `<module>`

---

<a id="e-acc-sinv-627"></a>

### E-ACC-SINV-627 · Identify matching basket row

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Use row name alone when present. Otherwise take the first matching code, unit, numeric list rate and serial presence with batch and warehouse equality only when specified. A literal null string counts as absent batch or serial. No match yields an empty object.

**Conditions**

- Use row name alone when present.
- Otherwise take the first matching code, unit, numeric list rate and serial presence with batch and warehouse equality only when specified.

**Steps**

1. Use row name alone when present.
2. Otherwise take the first matching code, unit, numeric list rate and serial presence with batch and warehouse equality only when specified.
3. A literal null string counts as absent batch or serial.
4. No match yields an empty object.

**Evidence** [pos_controller.js L822–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L822-L843) `<module>`

---

<a id="e-acc-sinv-628"></a>

### E-ACC-SINV-628 · Update basket quantity

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Restore profile warehouse on every cart change. A selector increment adds one to the current numeric quantity. For existing rows validate positive quantity or factor edits when negative stock is globally off. Apply edits only for the active row or a selector increment and append scanned serials separated by newlines.

**Conditions**

- For existing rows validate positive quantity or factor edits when negative stock is globally off.
- Apply edits only for the active row or a selector increment and append scanned serials separated by newlines.

**Steps**

1. Restore profile warehouse on every cart change.
2. A selector increment adds one to the current numeric quantity.
3. For existing rows validate positive quantity or factor edits when negative stock is globally off.
4. Apply edits only for the active row or a selector increment and append scanned serials separated by newlines.

**Formula**

Needed quantity equals edited quantity times current factor or current quantity times edited factor.

**Evidence** [pos_controller.js L725–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L725-L759) `<module>`

---

<a id="e-acc-sinv-629"></a>

### E-ACC-SINV-629 · Add basket row

`validation` · trigger `client` · applies to Point of Sale · confidence high

Require customer, ignore missing code and reject undefined or zero rates. Check supplied serial availability, enable separate tracking fields, use supplied warehouse or profile and count newline parts for serial edits. For nonzero quantity edits check stock unless negative stock is allowed. Trigger code then quantity events and open details when already visible or tracking selection is incomplete. Check a supplied serial in the restored header warehouse before assigning the row warehouse. Append the row before checking quantity times row factor. Errors inside the cart update are logged, the form unfreezes and the row variable is returned even after failure. For a new row the stock check runs before the item code handler has fetched a `conversion_factor`; the POS row defines no default for it, so the needed quantity is not a number and the shortage comparison cannot fail. Only a nonpositive balance is caught at that moment.

**Conditions**

- Require customer, ignore missing code and reject undefined or zero rates.
- For nonzero quantity edits check stock unless negative stock is allowed.
- Trigger code then quantity events and open details when already visible or tracking selection is incomplete.

**Refused when**

- No customer prompts selection.
- A missing or zero price stops addition with a pricing alert.

**Porting notes**

- Errors are logged and the finalizer unfreezes and returns the row even on failure.

**Evidence** [pos_controller.js L760–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L760-L821) `<module>`; [pos_controller.js L858–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L858-L879) `<module>`; [pos_controller.js L725–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L725-L738) `<module>`; [pos_controller.js L786–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L786-L793) `<module>`; [pos_invoice_item.json L239–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L239-L246) `<module>`

---

<a id="e-acc-sinv-630"></a>

### E-ACC-SINV-630 · Browser availability gate

`validation` · trigger `client` · applies to Point of Sale · confidence high

Cache availability tuples by code and warehouse. Skip shortage checks for permitted negatives and nonstock items. For serial selection query reserved serials by item and warehouse. Each check requests fresh availability. A nonpositive balance clears a stock row before refusal. A positive shortage raises an error without explicitly removing the row, even when it was just appended.

**Conditions**

- Skip shortage checks for permitted negatives and nonstock items.

**Refused when**

- Nonpositive stock clears the row and identifies the unavailable warehouse and item.
- Positive stock below required quantity reports available stock and unit.
- An already reserved serial is rejected as used on another POS invoice.

**Evidence** [pos_controller.js L881–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L881-L950) `<module>`; [pos_controller.js L786–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L786-L810) `<module>`

---

<a id="e-acc-sinv-631"></a>

### E-ACC-SINV-631 · Remove cart row

`state` · trigger `client` · applies to Point of Sale · confidence high

Checkout closes item details. Removal sets the selected quantity to zero before clearing the row, refreshing cart totals and closing details. Other keypad actions focus a matching control and apply nonempty values.

**Conditions**

- Removal sets the selected quantity to zero before clearing the row, refreshing cart totals and closing details.

**Steps**

1. Checkout closes item details.
2. Removal sets the selected quantity to zero before clearing the row, refreshing cart totals and closing details.
3. Other keypad actions focus a matching control and apply nonempty values.

**Evidence** [pos_controller.js L952–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L952-L979) `<module>`

---

<a id="e-acc-sinv-632"></a>

### E-ACC-SINV-632 · Customer lookup and rewards

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Restrict customers to allowed groups only for a populated list. On selection set and trigger customer, fetch email, display name, phone, image and program then fetch points and factor silently when enrolled. Refresh customer information and totals. Empty input to the detail fetch clears cached information. The reset action empties the invoice customer and refocuses a rebuilt picker without calling the detail fetch.

**Conditions**

- Restrict customers to allowed groups only for a populated list.
- On selection set and trigger customer, fetch email, display name, phone, image and program then fetch points and factor silently when enrolled.

**Steps**

1. Restrict customers to allowed groups only for a populated list.
2. On selection set and trigger customer, fetch email, display name, phone, image and program then fetch points and factor silently when enrolled.
3. Refresh customer information and totals.
4. Empty input to the detail fetch clears cached information.

**Evidence** [pos_item_cart.js L307–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L307-L397) `<module>`; [pos_item_cart.js L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L37-L42) `<module>`

---

<a id="e-acc-sinv-633"></a>

### E-ACC-SINV-633 · Basket discount

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Only allow discount editing when permitted. Write the numeric percentage and revert to the add control at zero. Escape while the control is visible sets zero. No negative floor is enforced here.

**Conditions**

- Only allow discount editing when permitted.
- Escape while the control is visible sets zero.

**Steps**

1. Only allow discount editing when permitted.
2. Write the numeric percentage and revert to the add control at zero.
3. Escape while the control is visible sets zero.
4. No negative floor is enforced here.

**Settings**

- POS Profile `allow_discount_change` gates editing.

**Refused when**

- An input above 100 produces a limit warning and resets to zero.

**Formula**

The assigned percentage is the numeric input unless above 100, then zero.

**Evidence** [pos_item_cart.js L399–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L399-L457) `<module>`; [pos_item_cart.js L285–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L285-L291) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-634"></a>

### E-ACC-SINV-634 · Checkout totals

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Show net and tax amounts in document currency and omit zero post-discount tax rows. Choose grand total when global rounding is disabled and rounded total otherwise without a false-value fallback.

**Conditions**

- Choose grand total when global rounding is disabled and rounded total otherwise without a false-value fallback.

**Steps**

1. Show net and tax amounts in document currency and omit zero post-discount tax rows.
2. Choose grand total when global rounding is disabled and rounded total otherwise without a false-value fallback.

**Settings**

- System `disable_rounded_total` selects the displayed total.

**Formula**

Total item quantity equals the sum of signed item quantities.

**Evidence** [pos_item_cart.js L514–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L514-L580) `<module>`

---

<a id="e-acc-sinv-635"></a>

### E-ACC-SINV-635 · Checkout controls

`state` · trigger `client` · applies to Point of Sale · confidence high

The checkout button works only when the cart has visible rows. On a click, a form with unsaved changes is saved first, and the payment screen opens only if that save succeeds; a form without changes opens the payment screen at once. The click handler then hides the checkout button, shows the edit-cart button and disables customer selection, even after a failed save; 300 milliseconds later a failed save restores only the checkout button ([E-ACC-SINV-623](/kb/rules/e-acc-sinv-5/#e-acc-sinv-623)). Editing the cart restores customer selection. The order discount control works only when the profile allows discount changes. A change of `paid_amount` on either invoice type refreshes the totals, and clicking a cart line while the payment screen is open first returns to editing.

**Conditions**

- The checkout button is highlighted only when the cart has at least one row.
- Payment opens only for an unchanged form or after a successful save.
- The order discount control needs profile permission (`allow_discount_change`).

**Evidence** [pos_item_cart.js L192–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L192-L223) `<module>`; [pos_item_cart.js L593–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L593-L606) `<module>`; [pos_item_cart.js L747–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L747-L761) `<module>`; [pos_item_cart.js L169–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L169-L206) `<module>`; [pos_controller.js L980–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L980-L995) `<module>`; [pos_item_cart.js L718–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L718-L726) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-sinv-636"></a>

### E-ACC-SINV-636 · Numeric keypad permissions

`validation` · trigger `client` · applies to Point of Sale · confidence high

Quantity is always editable, rate and discount depend on profile switches. Repeating the selected field deselects it and selecting a field resets input. Delete removes the final character with zero fallback. Remove and checkout clear selection and dispatch immediately. When an entered discount exceeds the limit the current key replaces the accumulated input and is still dispatched. Toggling the keypad clears the selected field and accumulated value.

**Conditions**

- The selected field and the corresponding profile edit permissions determine which key presses may change the cart.

**Settings**

- POS Profile `allow_rate_change` and `allow_discount_change` control their respective edits.

**Refused when**

- Blocked rate or discount edits report the profile restriction.
- Numeric input with no selected field prompts field selection.
- A discount above 100 warns and retains just the current key.

**Evidence** [pos_item_cart.js L775–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L775-L846) `<module>`; [pos_item_cart.js L872–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L872-L887) `<module>`; [pos_number_pad.js L19–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_number_pad.js#L19-L57) `<module>`

---

<a id="e-acc-sinv-637"></a>

### E-ACC-SINV-637 · Edit customer from basket

`state` · trigger `client` · applies to Point of Sale · confidence high

On blur save changed nonempty email, mobile or program through the customer service and update cached values on success. Points are read only. Fetch recent transactions and derive elapsed time from the first result when present. Each recent transaction shows a status pill: green for Paid, red for Draft and Unpaid, yellow for Partly Paid and Overdue, grey for Return and Credit Note Issued and blue for Consolidated.

**Conditions**

- Points are read only.
- Fetch recent transactions and derive elapsed time from the first result when present.

**Steps**

1. On blur save changed nonempty email, mobile or program through the customer service and update cached values on success.
2. Points are read only.
3. Fetch recent transactions and derive elapsed time from the first result when present.

**Evidence** [pos_item_cart.js L947–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L947-L1019) `<module>`; [pos_item_cart.js L1020–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L1020-L1046) `<module>`; [pos_item_cart.js L1043–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L1043-L1074) `<module>`

---

<a id="e-acc-sinv-638"></a>

### E-ACC-SINV-638 · Load a cart

`state` · trigger `client` · applies to Point of Sale · confidence high

Rebind form refresh, load customer details, redraw item rows, discount and totals and disable checkout for an empty basket. Submitted invoices hide both edit and checkout controls. A later form refresh rebuilds the row display only if there are items but always updates totals.

**Steps**

1. Rebind form refresh, load customer details, redraw item rows, discount and totals and disable checkout for an empty basket.
2. Submitted invoices hide both edit and checkout controls.

**Evidence** [pos_item_cart.js L1083–1128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L1083-L1128) `<module>`; [pos_item_cart.js L1083–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L1083-L1095) `<module>`

---

<a id="e-acc-sinv-639"></a>

### E-ACC-SINV-639 · Leave item editing

`validation` · trigger `client` · applies to Point of Sale · confidence high

Before changing or closing the item check the previous row if still present. Remove a tracked row only when bundle, serial and batch are all absent. Load missing tracking flags from Item on newly selected rows. Reclicking the active row closes it.

**Conditions**

- Before changing or closing the item check the previous row if still present.
- Remove a tracked row only when bundle, serial and batch are all absent.

**Refused when**

- A removed row prompts a warning about missing serial or batch selection.

**Evidence** [pos_item_details.js L59–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L59-L126) `<module>`

---

<a id="e-acc-sinv-640"></a>

### E-ACC-SINV-640 · Detail editor restrictions

`permission` · trigger `client` · applies to Point of Sale · confidence high

Require a leaf warehouse from the invoice company. On change update the form and inspect cached availability, fetching undefined quantities again. Restrict rate and discount edits by profile. Offer another required batch only on nonreturn batch items. Only a populated warehouse triggers lookup. The code indexes both cache levels before testing for an undefined quantity. An absent tuple can therefore fail before refetch. Exactly zero stock on a stock item clears the control and raises an error. Otherwise it assigns the cached value to the actual quantity control, even while a new request is pending.

**Conditions**

- Require a leaf warehouse from the invoice company.
- Offer another required batch only on nonreturn batch items.

**Settings**

- POS Profile `allow_rate_change` and `allow_discount_change` unlock their respective controls.

**Refused when**

- For a stock item with exactly zero availability clear the warehouse and report item and warehouse.

**Porting notes**

- The cache is indexed before the undefined quantity fallback.

**Evidence** [pos_item_details.js L211–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L211-L248) `<module>`; [pos_item_details.js L270–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L270-L328) `<module>`

---

<a id="e-acc-sinv-641"></a>

### E-ACC-SINV-641 · Tracking and unit selectors

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Require serial and batch controls when present. On serial changes infer a missing batch before updating serials. Query batches by item, warehouse and posting date. Query units by item and lock conversion factor when the chosen unit equals the stock unit. Show a tracking field when its flag or its stored value is truthy. A model change updates the control and cart only for the active row, a differing control value and an event value matching the row.

**Conditions**

- Require serial and batch controls when present.
- On serial changes infer a missing batch before updating serials.
- Query units by item and lock conversion factor when the chosen unit equals the stock unit.

**Steps**

1. Require serial and batch controls when present.
2. On serial changes infer a missing batch before updating serials.
3. Query batches by item, warehouse and posting date.
4. Query units by item and lock conversion factor when the chosen unit equals the stock unit.

**Evidence** [pos_item_details.js L330–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L330-L371) `<module>`; [pos_item_details.js L234–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L234-L248) `<module>`; [pos_item_details.js L373–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L373-L387) `<module>`

---

<a id="e-acc-sinv-642"></a>

### E-ACC-SINV-642 · Infer batch splits

`calculation` · trigger `client` · applies to Point of Sale · confidence high

With both tracking controls split nonempty newline serials and fetch their batch names. Group by batch and use the first key for the active row. When selected count differs from first group size replace its serials, reset quantity and clone remaining groups. Skip the lookup for an empty selection. The query filters by serial name membership alone, without an explicit order or limit. Keep the first batch on the original and remove it from the map passed for cloning.

**Conditions**

- When selected count differs from first group size replace its serials, reset quantity and clone remaining groups.

**Steps**

1. With both tracking controls split nonempty newline serials and fetch their batch names.
2. Group by batch and use the first key for the active row.
3. When selected count differs from first group size replace its serials, reset quantity and clone remaining groups.

**Edge cases**

- No returned serial records leaves no first group to join.

**Formula**

Active quantity after a split equals the first group’s serial count.

**Evidence** [pos_item_details.js L390–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L390-L428) `<module>`

---

<a id="e-acc-sinv-643"></a>

### E-ACC-SINV-643 · Automatic serial selection

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Offer automatic serial selection only for nonreturns with a serial flag or existing serial text. Clear the batch control if present. Always ask for the item, selected warehouse or empty text, current batch or empty text and configured document type. Pass posting date for batched items and empty text otherwise. No results prompt a warehouse change and clear serials. When the positive count is below entered quantity reduce quantity to that count. Write the newline-joined result.

**Conditions**

- Only nonreturn lines with a serial flag or serial text offer the action.
- The posting date applies only to batched items.

**Formula**

Requested count equals quantity times conversion factor. The shortfall test uses unconverted quantity.

**Evidence** [pos_item_details.js L256–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L256-L268) `<module>`; [pos_item_details.js L460–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L460-L499) `<module>`; [pos_item_details.js L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L1-L10) `<module>`

---

<a id="e-acc-sinv-644"></a>

### E-ACC-SINV-644 · Initialize item selector

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Wait for the profile parent group, clear cached searches and increment the cache generation. Load missing profile price list but prefer the invoice list. Request from offset 0 with length 40 by default. Filter group choices by profile and revert to the parent when cleared.

**Conditions**

- Filter group choices by profile and revert to the parent when cleared.

**Steps**

1. Wait for the profile parent group, clear cached searches and increment the cache generation.
2. Load missing profile price list but prefer the invoice list.
3. Request from offset 0 with length 40 by default.
4. Filter group choices by profile and revert to the parent when cleared.

**Evidence** [pos_item_selector.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L5-L14) `<module>`; [pos_item_selector.js L43–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L43-L88) `<module>`; [pos_item_selector.js L240–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L240-L260) `<module>`

---

<a id="e-acc-sinv-645"></a>

### E-ACC-SINV-645 · Catalog availability display

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Use two currency decimals only for prices with a fractional part after two-place rounding, otherwise zero. For stock use green above 10, red at or below zero and orange otherwise. Suppress stock quantities for nonstock. Missing displayed rates default to zero.

**Conditions**

- Use two currency decimals only for prices with a fractional part after two-place rounding, otherwise zero.
- For stock use green above 10, red at or below zero and orange otherwise.

**Steps**

1. Use two currency decimals only for prices with a fractional part after two-place rounding, otherwise zero.
2. For stock use green above 10, red at or below zero and orange otherwise.
3. Suppress stock quantities for nonstock.
4. Missing displayed rates default to zero.

**Settings**

- The `hide_images` choice switches to a column list.

**Formula**

When nearest integer stock exceeds 999, divide that integer by 1000 and display one decimal with K.

**Evidence** [pos_item_selector.js L128–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L128-L165) `<module>`; [pos_item_selector.js L189–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L189-L215) `<module>`

---

<a id="e-acc-sinv-646"></a>

### E-ACC-SINV-646 · Decode scanner input

`integration` · trigger `client` · applies to Point of Sale · confidence high

For normalized codes 48–90, 106–111, 160–164, 170, 186–194, 219–222 and 32 use a nonempty key or the character with case determined by Shift. Convert keypad 96–105 to digits by subtracting 96. Other keys produce empty text. Only visible selectors accept scans and set the scanned flag.

**Conditions**

- Only visible selectors accept scans and set the scanned flag.

**Steps**

1. For normalized codes 48–90, 106–111, 160–164, 170, 186–194, 219–222 and 32 use a nonempty key or the character with case determined by Shift.
2. Convert keypad 96–105 to digits by subtracting 96.
3. Other keys produce empty text.
4. Only visible selectors accept scans and set the scanned flag.

**Evidence** [pos_item_selector.js L317–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L317-L357) `<module>`

---

<a id="e-acc-sinv-647"></a>

### E-ACC-SINV-647 · Select a scanned product

`state` · trigger `client` · applies to Point of Sale · confidence high

Normalize textual undefined for batch, serial, units and rate, and textual null for batch. Clicking requests one more unit with the item code and attributes. Cart validation can prevent addition, including missing customer or zero or missing rate on a new row. Debounce filtering by 300 ms. Enter with a visible selector and nonempty query clicks and clears a sole result, leaves multiple results and warns and resets input and scan flag only for a scanned miss.

**Conditions**

- A click requests a quantity increment. A new row requires customer, code and nonzero price.
- Enter requires a visible selector and nonempty input. Only a scan miss resets the scan flag.

**Refused when**

- A missing customer prevents a new row and prompts selection.
- An absent or zero rate prevents a new row and triggers a pricing warning.
- A scanned miss on Enter asks for another scan.

**Evidence** [pos_item_selector.js L360–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L360-L390) `<module>`; [pos_item_selector.js L420–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L420-L438) `<module>`; [pos_controller.js L342–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L342-L351) `<module>`; [pos_controller.js L725–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L725-L791) `<module>`; [pos_controller.js L805–820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L805-L820) `<module>`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-acc-sinv-648"></a>

### E-ACC-SINV-648 · Search cache and automatic add

`automation` · trigger `client` · applies to Point of Sale · confidence high

Lowercase nonempty searches and reuse results keyed by selling list and text. Cache responses only for nonempty terms without a top-level barcode and the same generation. Render even stale responses. If automatic add is enabled with nonempty live input and one result, click it and clear search. Toggling visibility also clears search. The cache key omits the item group. Changing group requests a blank term even when the search control contains text. A cache hit returns before the remote completion handler that removes the loading state.

**Conditions**

- Cache responses only for nonempty terms without a top-level barcode and the same generation.
- If automatic add is enabled with nonempty live input and one result, click it and clear search.

**Steps**

1. Lowercase nonempty searches and reuse results keyed by selling list and text.
2. Cache responses only for nonempty terms without a top-level barcode and the same generation.
3. Render even stale responses.
4. If automatic add is enabled with nonempty live input and one result, click it and clear search.
5. Toggling visibility also clears search.

**Settings**

- POS Profile `auto_add_item_to_cart` enables automatic selection.

**Porting notes**

- The cache key excludes item group and warehouse.

**Evidence** [pos_item_selector.js L9–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L9-L12) `<module>`; [pos_item_selector.js L441–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L441-L502) `<module>`; [pos_item_selector.js L247–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L247-L251) `<module>`

---

<a id="e-acc-sinv-649"></a>

### E-ACC-SINV-649 · Recent-order filters

`report` · trigger `client` · applies to Point of Sale · confidence high

Default to Draft and also offer Paid, Consolidated, Return and Partly Paid. Refresh on showing the list, visible status changes or after 300 milliseconds without another input. Reset summary before querying by current text and status. Open the selected type and name.

**Conditions**

- Refresh on showing the list, visible status changes or after 300 milliseconds without another input.
- Reset summary before querying by current text and status.

**Evidence** [pos_past_order_list.js L33–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_list.js#L33-L103) `<module>`; [pos_past_order_list.js L130–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_list.js#L130-L133) `<module>`

---

<a id="e-acc-sinv-650"></a>

### E-ACC-SINV-650 · Returned quantities and eligibility

`validation` · trigger `client` · applies to Point of Sale · confidence high

Show rate and discount when rate and list price are both truthy and strictly different, otherwise prefer list price then rate. On nondraft nonreturns fetch each row’s returned quantity by invoice type, name, customer and row key. Display truthy quantities. A missing response object is unguarded. On Return request eligibility. A false result reports all items returned and leaves the summary open. Otherwise start the return for this type and name, hide the summary and restore the placeholder. Item rows are appended one at a time, each after its own lookup, with no check that another summary has been loaded meanwhile, so switching quickly can mix rows.

**Conditions**

- Discount display requires truthy unequal rates. Quantity lookup skips drafts and returns.
- A return click must pass eligibility to dispatch and reset the summary.

**Refused when**

- An ineligible invoice keeps the summary open and is reported as fully returned.

**Porting notes**

- See [E-ACC-SINV-698](/kb/rules/e-acc-sinv-6/#e-acc-sinv-698) for the eligibility query.

**Evidence** [pos_past_order_summary.js L101–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L101-L146) `<module>`; [pos_past_order_summary.js L197–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L197-L212) `<module>`; [pos_past_order_summary.js L479–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L479-L489) `<module>`; [pos_past_order_summary.js L422–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L422-L428) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-651"></a>

### E-ACC-SINV-651 · Order summary actions

`state` · trigger `client` · applies to Point of Sale · confidence high

Immediately after submission offer print, email and new order only. In history drafts allow edit and delete. Partly Paid, Overdue or Unpaid allow print, email and form view. Other submitted nonreturns allow print, email and return. Submitted returns allow print and email. History tests run independently. The balance-status test has no document-state restriction, so more than one group can appear. The delete button has two click handlers: one deletes the order by type and name, the other calls the same deletion with the invoice name in the type position and no name.

**Conditions**

- Immediately after submission offer print, email and new order only.

**Steps**

1. Immediately after submission offer print, email and new order only.
2. In history drafts allow edit and delete.
3. Partly Paid, Overdue or Unpaid allow print, email and form view.
4. Other submitted nonreturns allow print, email and return.
5. Submitted returns allow print and email.

**Porting notes**

- Two delete handlers are registered. One passes type and name and the other name alone.

**Evidence** [pos_past_order_summary.js L214–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L214-L230) `<module>`; [pos_past_order_summary.js L364–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L364-L386) `<module>`; [pos_past_order_summary.js L338–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L338-L351) `<module>`; [pos_past_order_summary.js L221–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L221-L232) `<module>`

---

<a id="e-acc-sinv-652"></a>

### E-ACC-SINV-652 · Deliver a receipt

`integration` · trigger `client` · applies to Point of Sale · confidence high

Print with POS format, invoice letterhead and document language or boot language. Fetch customer email ignoring stale document responses. Require a recipient, default content to the subject combining form type and invoice identifier and use POS format, current sender and document language. Report unsent recipients or success, retaining the dialog on failure. A response without an exception closes the dialog even if some recipients were skipped. An exception reports a send failure and leaves the dialog open.

**Conditions**

- Require a recipient, default content to the subject combining form type and invoice identifier and use POS format, current sender and document language.

**Steps**

1. Print with POS format, invoice letterhead and document language or boot language.
2. Fetch customer email ignoring stale document responses.
3. Require a recipient, default content to the subject combining form type and invoice identifier and use POS format, current sender and document language.
4. Report unsent recipients or success, retaining the dialog on failure.

**Evidence** [pos_past_order_summary.js L47–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L47-L59) `<module>`; [pos_past_order_summary.js L241–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L241-L264) `<module>`; [pos_past_order_summary.js L295–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L295-L335) `<module>`; [pos_past_order_summary.js L410–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L410-L420) `<module>`

---

<a id="e-acc-sinv-653"></a>

### E-ACC-SINV-653 · Receipt summary values

`report` · trigger `client` · applies to Point of Sale · confidence high

Display net, all post-discount tax rows, any nonzero discount with percentage and unrounded grand total. Show nonzero tender amounts and add the stored loyalty amount as a separate tender only for active nonzero redemption. Format using invoice currency.

**Conditions**

- Show nonzero tender amounts and add the stored loyalty amount as a separate tender only for active nonzero redemption.

**Evidence** [pos_past_order_summary.js L148–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L148-L195) `<module>`; [pos_past_order_summary.js L444–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L444-L472) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-654"></a>

### E-ACC-SINV-654 · Additional checkout fields

`validation` · trigger `client` · applies to Point of Sale · confidence high

Skip the dialog without configured fields. Prefer truthy document values over configured defaults. Dispatch configured buttons to matching form handlers. Saving applies all dialog values and submits if completing an order. Hiding resets completion mode. The completion check uses stored values before applying dialog defaults, including checkbox and zero values. Saving initiates field writes without awaiting each promise before submission. Each visit to checkout builds a new dialog and attaches one more click handler to the additional information button, so after several visits one click opens several dialogs.

**Conditions**

- Skip the dialog without configured fields.
- Saving applies all dialog values and submits if completing an order.

**Refused when**

- The first required field with false document value blocks immediate submission and focuses that control in the completion dialog.

**Evidence** [pos_payment.js L55–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L55-L117) `<module>`; [pos_payment.js L729–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L729-L742) `<module>`; [pos_payment.js L457–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L457-L461) `<module>`; [pos_payment.js L112–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L112-L117) `<module>`

---

<a id="e-acc-sinv-655"></a>

### E-ACC-SINV-655 · Tender keypad scale

`calculation` · trigger `client` · applies to Point of Sale · confidence high

If the currency format has no decimal separator use zero places, otherwise system currency precision or format precision. Convert the selected value to scaled integer text rounded to zero places. Delete or Backspace drops the last character, sign controls toggle or enforce sign and numeric input appends. Other keys preserve the scaled value. An empty current value starts at zero. With a mode selected the document keyboard handler passes every key to this process even outside the keypad.

**Conditions**

- If the currency format has no decimal separator use zero places, otherwise system currency precision or format precision.

**Steps**

1. If the currency format has no decimal separator use zero places, otherwise system currency precision or format precision.
2. Convert the selected value to scaled integer text rounded to zero places.
3. Delete or Backspace drops the last character, sign controls toggle or enforce sign and numeric input appends.
4. Other keys preserve the scaled value.

**Refused when**

- Without a selected mode prompt for one and ignore the input.

**Formula**

Amount equals edited integer text divided by 10 raised to payment precision.

**Evidence** [pos_payment.js L140–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L140-L183) `<module>`; [pos_payment.js L230–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L230-L234) `<module>`

---

<a id="e-acc-sinv-656"></a>

### E-ACC-SINV-656 · Allocate remainder to active mode

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Reclicking a selected mode or clicking outside clears selection. On selecting an empty mode with positive remainder fill that remainder. When default tender selection is enabled simulate a click for each marked mode after 500 milliseconds. Only a direct click on the mode surface selects it. Clicking another element inside a mode or the keypad does not clear selection. The delayed clicks are scheduled without waiting for them before later render events.

**Conditions**

- When default tender selection is enabled simulate a click for each marked mode after 500 milliseconds.

**Steps**

1. Reclicking a selected mode or clicking outside clears selection.
2. On selecting an empty mode with positive remainder fill that remainder.
3. When default tender selection is enabled simulate a click for each marked mode after 500 milliseconds.

**Settings**

- POS Profile `set_grand_total_to_default_mop` supplies the delayed selection preference.

**Formula**

Remainder equals grand total if rounding is disabled or rounded total otherwise, less paid amount.

**Evidence** [pos_payment.js L195–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L195-L246) `<module>`; [pos_payment.js L400–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L400-L410) `<module>`; [pos_payment.js L569–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L569-L582) `<module>`; [pos_payment.js L5–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L5-L8) `<module>`; [pos_payment.js L457–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L457-L467) `<module>`

---

<a id="e-acc-sinv-657"></a>

### E-ACC-SINV-657 · Complete order checks

`validation` · trigger `client` · applies to Point of Sale · confidence high

Check basket and payment before required checkout fields. Submit only after both stages pass. A full percentage discount bypasses the zero payment check.

**Conditions**

- Check basket and payment before required checkout fields.
- Submit only after both stages pass.

**Settings**

- POS Profile `allow_partial_payment` relaxes the zero payment check.

**Refused when**

- Empty orders require adding an item.
- Zero paid with discount percentage different from 100 and `allow_partial_payment` strictly zero requires payment.

**Evidence** [pos_payment.js L6–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L6-L8) `<module>`; [pos_payment.js L273–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L273-L296) `<module>`

---

<a id="e-acc-sinv-658"></a>

### E-ACC-SINV-658 · Apply checkout coupon

`automation` · trigger `client` · applies to Point of Sale · confidence high

A nonempty coupon code on either invoice type, outside an application already in progress, is applied only when pricing rules are not ignored: set a recursion guard, temporarily turn pricing bypass on and trigger it, turn it off and apply pricing, save, refresh totals and release the guard. With pricing rules already ignored the cashier is only warned. Clearing the code does nothing here. An interrupted sequence can leave the guard set because only its final step releases it.

**Conditions**

- A coupon code is present and no application is in progress.
- Pricing is applied only when `ignore_pricing_rule` is off.

**Steps**

1. Set the recursion guard.
2. Toggle the pricing bypass on and then off, apply pricing, save, refresh totals and release the guard.

**Refused when**

- When `ignore_pricing_rule` is already enabled warn that the coupon cannot apply.

**Porting notes**

- No finalizer resets the guard on intermediate failure.

**Evidence** [pos_payment.js L258–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L258-L266) `<module>`; [pos_payment.js L325–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L325-L346) `<module>`

---

<a id="e-acc-sinv-659"></a>

### E-ACC-SINV-659 · Phone payment event

`automation` · trigger `client` · applies to Point of Sale · confidence high

On success compare the reported amount alone with grand total when global rounding is disabled or rounded total otherwise. At or above total unfreeze, submit and reload. Below it indicate that more requests are pending. Show supplied failure details on unsuccessful events. The listener compares against the current document without checking invoice identity. It formats successful amounts in invoice currency with zero decimal places and invokes submission directly without the completion button checks.

**Conditions**

- On success compare the reported amount alone with grand total when global rounding is disabled or rounded total otherwise.

**Steps**

1. On success compare the reported amount alone with grand total when global rounding is disabled or rounded total otherwise.
2. At or above total unfreeze, submit and reload.
3. Below it indicate that more requests are pending.
4. Show supplied failure details on unsuccessful events.

**Porting notes**

- There is no explicit invoice identifier comparison in this listener.

**Evidence** [pos_payment.js L357–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L357-L388) `<module>`; [pos_payment.js L273–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L273-L296) `<module>`; [pos_controller.js L472–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L472-L483) `<module>`

---

<a id="e-acc-sinv-660"></a>

### E-ACC-SINV-660 · Payment view lifecycle

`state` · trigger `client` · applies to Point of Sale · confidence high

Recalculate outstanding and display payments before rendering modes, additional fields and totals. Focus the default then trigger `after_payment_render`. Changed mode controls update differing child amounts numerically before refreshing totals. With visible payments and active mode Tab cycles modes and Control plus Enter attempts submission. The default click is scheduled before the render event but runs later. Rebuild modes only while visible. Suppress strictly numeric zero amounts except for the selected label.

**Conditions**

- Recalculate outstanding and display payments before rendering modes, additional fields and totals.
- Changed mode controls update differing child amounts numerically before refreshing totals.

**Steps**

1. Recalculate outstanding and display payments before rendering modes, additional fields and totals.
2. Focus the default then trigger `after_payment_render`.
3. Changed mode controls update differing child amounts numerically before refreshing totals.
4. With visible payments and active mode Tab cycles modes and Control plus Enter attempts submission.

**Evidence** [pos_payment.js L412–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L412-L485) `<module>`; [pos_payment.js L505–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L505-L566) `<module>`; [pos_payment.js L569–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L569-L580) `<module>`

---

<a id="e-acc-sinv-661"></a>

### E-ACC-SINV-661 · Redeem from payment panel

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Remove the prior loyalty control, omit it without a program and lock it with no points. For an allowed edit enable redemption only above zero and set points to the integer part of entered value divided by factor. The input uses company currency but the initial display formats positive stored redemption in invoice currency. No factor fallback protects the division. A negative accepted value disables redemption while still attempting to write the integer points.

**Conditions**

- Remove the prior loyalty control, omit it without a program and lock it with no points.
- For an allowed edit enable redemption only above zero and set points to the integer part of entered value divided by factor.

**Steps**

1. Remove the prior loyalty control, omit it without a program and lock it with no points.
2. For an allowed edit enable redemption only above zero and set points to the integer part of entered value divided by factor.

**Refused when**

- An amount over maximum warns with the limit and resets input to zero.

**Formula**

Maximum value equals points times conversion factor rounded at loyalty amount precision.

**Evidence** [pos_payment.js L583–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L583-L661) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-662"></a>

### E-ACC-SINV-662 · Payment balance display

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Use grand total when system rounding is disabled and rounded total otherwise. Only a visible panel updates. Label an excess payment as change and all other cases as remaining. Format in document currency.

**Conditions**

- Use grand total when system rounding is disabled and rounded total otherwise.
- Only a visible panel updates.

**Steps**

1. Use grand total when system rounding is disabled and rounded total otherwise.
2. Only a visible panel updates.
3. Label an excess payment as change and all other cases as remaining.
4. Format in document currency.

**Formula**

Remaining equals selected total less paid. Display its negative when stored change is truthy or remaining is nonpositive, falling back to remaining for a false result.

**Evidence** [pos_payment.js L681–715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L681-L715) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-663"></a>

### E-ACC-SINV-663 · Choose customer payment terms

`defaulting` · trigger `called-by:set_missing_values` · applies to Sales Invoice, POS Invoice · confidence high

When the customer is present and the due date is missing, use the invoice payment template if supplied. Otherwise try the customer's terms, the customer group's terms if the group exists and finally the company's terms if the company exists. A posting date with no template becomes the due date. The service returns no date without a party or a date.

**Conditions**

- When the customer is present and the due date is missing, use the invoice payment template if supplied.
- Otherwise try the customer's terms, the customer group's terms if the group exists and finally the company's terms if the company exists.
- The service returns no date without a party or a date.

**Steps**

1. When the customer is present and the due date is missing, use the invoice payment template if supplied.
2. Otherwise try the customer's terms, the customer group's terms if the group exists and finally the company's terms if the company exists.
3. A posting date with no template becomes the due date.
4. The service returns no date without a party or a date.

**Evidence** [sales_invoice.py L935–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L935-L942) `SalesInvoice.set_missing_values`; [pos_invoice.py L798–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L798-L805) `POSInvoice.set_missing_values`; [party.py L757–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L757-L775) `get_due_date`; [party.py L927–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L927-L950) `get_payment_terms_template`

---

<a id="e-acc-sinv-664"></a>

### E-ACC-SINV-664 · Roll the due date through successive terms

`calculation` · trigger `called-by:get_due_date` · applies to Sales Invoice, POS Invoice · confidence high

Start with the posting date on these customer invoices. Visit each term in template order. For days after invoice add the credit days to the running date. For days after month end add them to the last day of its month. For every other basis advance the running date by the credit months and take that month's last day. Retain the later of the old date and candidate each time.

**Conditions**

- The customer has no due date on the invoice and a payment template resolves.

**Steps**

1. Start with the posting date on these customer invoices.
2. Visit each term in template order.
3. For days after invoice add the credit days to the running date.
4. For days after month end add them to the last day of its month.
5. For every other basis advance the running date by the credit months and take that month's last day.
6. Retain the later of the old date and candidate each time.

**Formula**

Each new due date is the maximum of the prior due date and the candidate computed from that prior date.

**Evidence** [sales_invoice.py L935–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L935-L942) `SalesInvoice.set_missing_values`; [pos_invoice.py L798–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L798-L805) `POSInvoice.set_missing_values`; [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`

---

<a id="e-acc-sinv-665"></a>

### E-ACC-SINV-665 · Check the redemption balance

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For a sales invoice claiming nonzero points outside consolidation or a receipt claiming nonzero points with a program, resolve the document program or fall back to the customer's. Use the invoice posting date for Sales Invoice and today's date for POS Invoice. Without a resolved program skip these checks. With a program check its company before rejecting negative points and comparing requested points with available points. Equality with the balance is allowed.

**Conditions**

- The request redeems nonzero points.
- A receipt requires a program and a sales invoice must be outside consolidation.
- Balance checks require a resolved program.

**Refused when**

- Refuse a different program company and explain the company mismatch.
- Refuse negative requested points and require a positive redemption.
- Refuse a request above the available balance and explain the points shortfall.

**Evidence** [sales_invoice.py L445–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L445-L446) `SalesInvoice.validate`; [pos_invoice.py L629–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L629-L630) `POSInvoice.validate_loyalty_transaction`; [loyalty_program.py L173–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L173-L198) `validate_loyalty_points`; [loyalty_program.py L222–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L222-L225) `get_loyalty_program`

**Tests cited** `TestPOSInvoice.test_loyalty_amount_is_recomputed_and_negative_points_refused`, `TestPOSInvoice.test_loyalty_points_redeemption`, `TestPOSInvoice.test_cross_doctype_loyalty_points_redemption`

---

<a id="e-acc-sinv-666"></a>

### E-ACC-SINV-666 · Cap the redemption value

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For a resolved program and nonzero points, recompute the loyalty amount and compare it with grand total if rounding is disabled or rounded total otherwise. Equality passes. Overwrite the monetary value and fill a false points field if different from the requested points. On Sales Invoice also store the resolved program and default only the missing redemption account and cost center from program details.

**Conditions**

- The redemption has nonzero points and a resolved program.
- Account and cost center defaults here apply only to Sales Invoice.

**Refused when**

- Refuse a monetary redemption above the selected invoice total and explain that the value exceeds the bill.

**Evidence** [sales_invoice.py L445–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L445-L446) `SalesInvoice.validate`; [pos_invoice.py L629–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L629-L630) `POSInvoice.validate_loyalty_transaction`; [loyalty_program.py L189–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L189-L189) `validate_loyalty_points`; [loyalty_program.py L200–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L200-L217) `validate_loyalty_points`

**Tests cited** `TestPOSInvoice.test_loyalty_amount_is_recomputed_and_negative_points_refused`, `TestSalesInvoice.test_loyalty_points_redemption_with_shopping_cart`

---

<a id="e-acc-sinv-667"></a>

### E-ACC-SINV-667 · Allow accounting reposts by voucher type

`validation` · trigger `called-by:SalesInvoice.validate_for_repost` · applies to Sales Invoice · confidence high

Read distinct document types from Repost Allowed Types without expanding child types. A Sales Invoice must occur in that set to proceed with reposting. An empty set allows none.

**Conditions**

- Read distinct document types from Repost Allowed Types without expanding child types.
- A Sales Invoice must occur in that set to proceed with reposting.

**Settings**

- The allowed types in Accounts Settings determine which vouchers may be reposted.

**Refused when**

- If Sales Invoice is absent, refuse the repost and direct the operator to enable that document type in accounting settings.

**Evidence** [sales_invoice.py L483–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L483-L483) `SalesInvoice.validate_for_repost`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L500–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L500-L515) `validate_docs_for_voucher_types`

---

<a id="e-acc-sinv-668"></a>

### E-ACC-SINV-668 · Exclude deferred sales from repost

`validation` · trigger `called-by:SalesInvoice.validate_for_repost` · applies to Sales Invoice · confidence high

Check the submitted items belonging to the invoice being reposted. A single deferred revenue item blocks reposting. Without one, this check passes. The sales caller supplies an empty list of purchases.

**Conditions**

- A repost is requested for a Sales Invoice. The exclusion concerns submitted lines with deferred revenue enabled.

**Refused when**

- Any qualifying item prevents reposting and the response identifies the affected deferred invoice.

**Evidence** [sales_invoice.py L484–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L484-L484) `SalesInvoice.validate_for_repost`; [repost_accounting_ledger.py L470–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L470-L481) `validate_docs_for_deferred_accounting`; [repost_accounting_ledger.py L490–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L490-L497) `validate_docs_for_deferred_accounting`

---

<a id="e-acc-sinv-669"></a>

### E-ACC-SINV-669 · Select project time for billing

`report` · trigger `called-by:SalesInvoice.add_timesheet_data` · applies to Sales Invoice · confidence high

With a selected project, retrieve permitted sheets and projects. No permitted sheet means no results. Require a submitted, billable Timesheet detail without a sales invoice, belonging to a permitted sheet and the selected project. Blank projects can pass the permissions filter but fail the supplied project equality. If a customer was supplied accept its sheets and those with no customer. Return log and sheet keys, start and end, hours, amount, activity, description, currency and project name ordered by start time.

**Conditions**

- Project time is requested for a selected project.
- Sheet and project access filters apply before the optional customer condition.

**Edge cases**

- The invoice caller supplies no parent sheet or date range.

**Evidence** [sales_invoice.py L1733–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1733-L1741) `SalesInvoice.add_timesheet_data`; [timesheet.py L485–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L485-L540) `get_projectwise_timesheet_data`

---

<a id="e-acc-sinv-670"></a>

### E-ACC-SINV-670 · Authorize and cache product scans

`permission` · trigger `called-by:search_for_serial_or_batch_or_barcode_number` · applies to Point of Sale · confidence high

After the profile check require Item selection permission. Reuse a positive cache hit keyed by the scanned value, refreshing tracking flags. Otherwise try an exact barcode first and a serial name second. A barcode supplies item and unit, while a serial supplies item and batch. Cache matches for 120 seconds and refresh item tracking flags. Require select access to any resolved item even on a cache hit.

**Conditions**

- After the profile check require Item selection permission.
- Otherwise try an exact barcode first and a serial name second.
- A barcode supplies item and unit, while a serial supplies item and batch.
- Require select access to any resolved item even on a cache hit.

**Refused when**

- Deny scans without the required profile permission.
- Deny scans without general permission to select items.
- Deny a result when the user cannot select the resolved item.

**Evidence** [point_of_sale.py L302–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L302-L305) `search_for_serial_or_batch_or_barcode_number`; [utils.py L818–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L818-L867) `scan_barcode`; [utils.py L896–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L896-L909) `_update_item_info`

---

<a id="e-acc-sinv-671"></a>

### E-ACC-SINV-671 · Resolve remaining scans

`validation` · trigger `called-by:scan_barcode` · applies to Point of Sale · confidence high

When the earlier scan lookups miss, try a batch by name. If found for a nonserialized item, cache its item and batch and check access to the item. Otherwise try the warehouse name and cache and return an enabled warehouse. Return an empty mapping if neither resolves.

**Conditions**

- When the earlier scan lookups miss, try a batch by name.
- If found for a nonserialized item, cache its item and batch and check access to the item.
- Otherwise try the warehouse name and cache and return an enabled warehouse.
- Return an empty mapping if neither resolves.

**Refused when**

- A batch belonging to a serialized item stops the search and requires scanning its serial instead.
- Refuse a batch result if the user lacks selection permission for the resolved item.

**Evidence** [point_of_sale.py L305–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L305-L305) `search_for_serial_or_batch_or_barcode_number`; [utils.py L823–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L823-L831) `scan_barcode`; [utils.py L869–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L869-L893) `scan_barcode`

---

<a id="e-acc-sinv-672"></a>

### E-ACC-SINV-672 · Enforce the source rate tolerance

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For a nonreturn with same-rate enforcement enabled skip internal transfers. Fetch the linked details of each order and delivery in bulk. Round each invoice rate minus its source rate at that item's rate precision. At an absolute difference of at least 0.01, warn for every action except Stop. With Stop, the override role passes silently and all other users accumulate violations. Show both rates only to a reader authorized for the source document.

**Conditions**

- For a nonreturn with same-rate enforcement enabled skip internal transfers.
- At an absolute difference of at least 0.01, warn for every action except Stop.
- Show both rates only to a reader authorized for the source document.

**Settings**

- Selling Settings `maintain_same_sales_rate` activates comparison, `maintain_same_rate_action` determines enforcement and `role_to_override_stop_action` supplies the exception.

**Refused when**

- When Stop applies and the user lacks the override role, reject all accumulated mismatches together and identify the rows and sources requiring equal rates.

**Evidence** [sales_invoice.py L1294–1300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1294-L1300) `SalesInvoice.validate_with_previous_doc`; [transaction_base.py L170–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L211) `TransactionBase.validate_rate_with_reference_doc`; [transaction_base.py L213–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L213-L219) `TransactionBase.get_rate_mismatch_message`; [transaction_base.py L221–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L221-L227) `TransactionBase.get_reference_rows`

**Tests cited** `TestSalesInvoice.test_invalid_rate_without_override`

---

<a id="e-acc-sinv-673"></a>

### E-ACC-SINV-673 · Reject disabled payment modes

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

When the runtime consolidation flag is absent or false, check the cached enabled value of every named tender. A blank mode does not trigger this particular check. Consolidation bypasses it.

**Conditions**

- When the runtime consolidation flag is absent or false, check the cached enabled value of every named tender.

**Refused when**

- Refuse a named mode with a false enabled value and identify the unavailable mode.

**Evidence** [sales_invoice.py L1427–1431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1427-L1431) `SalesInvoice.validate_pos`; [mode_of_payment.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L86-L88) `validate_enabled_mode_of_payment`

---

<a id="e-acc-sinv-674"></a>

### E-ACC-SINV-674 · Compute average discount for authorization

`calculation` · trigger `on_submit` · applies to Sales Invoice · confidence high

Skip authorization when no Authorization Rule exists. For each row having either base list price or base rate, add quantity times the nonzero base list price or fallback base rate to the comparison value. Separately add quantity times base rate to the charged value and then subtract the invoice's base discount amount if present. Keep average discount zero if the comparison value is zero.

**Conditions**

- Authorization rules exist.
- Rows enter the discount calculation only with a base list price or a base rate.

**Steps**

1. Skip authorization when no Authorization Rule exists.
2. For each row having either base list price or base rate, add quantity times the nonzero base list price or fallback base rate to the comparison value.
3. Separately add quantity times base rate to the charged value and then subtract the invoice's base discount amount if present.
4. Keep average discount zero if the comparison value is zero.

**Formula**

Average discount equals 100 minus 100 times the adjusted charged value divided by the comparison value.

**Evidence** [sales_invoice.py L566–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L566-L568) `SalesInvoice.on_submit`; [authorization_control.py L163–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L163-L185) `AuthorizationControl.validate_approving_authority`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-675"></a>

### E-ACC-SINV-675 · Order approval scopes

`permission` · trigger `on_submit` · applies to Sales Invoice · confidence high

Check the distinct applicable bases for the current user first, then the remaining bases for the user's roles, then the remainder with neither role nor user set. A user or role hit removes that basis from later scopes except for item and item group discounts. Limit matches to the transaction and the company or a blank company, excluding cancelled rules. Use the base grand total for amount approval and average discount for general and customer discount approval. The customer basis requires the invoice customer as master and is skipped without a customer.

**Conditions**

- A user or role hit removes that basis from later scopes except for item and item group discounts.
- The customer basis requires the invoice customer as master and is skipped without a customer.

**Evidence** [sales_invoice.py L566–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L566-L568) `SalesInvoice.on_submit`; [authorization_control.py L122–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L122-L145) `AuthorizationControl.bifurcate_based_on_type`; [authorization_control.py L180–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L180-L242) `AuthorizationControl.validate_approving_authority`

---

<a id="e-acc-sinv-676"></a>

### E-ACC-SINV-676 · Choose item discount for approval

`calculation` · trigger `on_submit` · applies to Sales Invoice · confidence high

For item and group approval evaluate each invoice row separately, identifying the master by its item or group respectively. Start with numeric discount percentage. Only for a nonzero list rate compute the effective percentage at discount percentage precision and take the larger value.

**Conditions**

- Only for a nonzero list rate compute the effective percentage at discount percentage precision and take the larger value.

**Steps**

1. For item and group approval evaluate each invoice row separately, identifying the master by its item or group respectively.
2. Start with numeric discount percentage.
3. Only for a nonzero list rate compute the effective percentage at discount percentage precision and take the larger value.

**Formula**

The effective discount percentage equals 100 × (1 − rate divided by list rate), rounded at discount percentage precision.

**Evidence** [sales_invoice.py L566–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L566-L568) `SalesInvoice.on_submit`; [authorization_control.py L146–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L146-L161) `AuthorizationControl.bifurcate_based_on_type`

---

<a id="e-acc-sinv-677"></a>

### E-ACC-SINV-677 · Find approval thresholds

`permission` · trigger `on_submit` · applies to Sales Invoice · confidence high

Within the chosen transaction, basis and user scope find noncancelled thresholds at or below the measured value. Prefer the invoice company and fall back to blank company only for no results. For item and group discounts try a matching master first and only if none qualifies repeat with blank master. Send the matching values to approver selection. Without qualifying values no approver is required.

**Conditions**

- Prefer the invoice company and fall back to blank company only for no results.
- For item and group discounts try a matching master first and only if none qualifies repeat with blank master.
- Without qualifying values no approver is required.

**Evidence** [sales_invoice.py L566–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L566-L568) `SalesInvoice.on_submit`; [authorization_control.py L64–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L64-L120) `AuthorizationControl.validate_auth_rule`

---

<a id="e-acc-sinv-678"></a>

### E-ACC-SINV-678 · Require an eligible approver

`permission` · trigger `on_submit` · applies to Sales Invoice · confidence high

For a nonempty threshold set select its numeric maximum. Find noncancelled approvers in the same scope at that maximum or strictly above the measured value. Use company matches first and try blank company only if no row matched. Accept the session user by explicit name or any matching role.

**Conditions**

- At least one threshold applies within the selected basis and scope.

**Refused when**

- When neither the user nor a role qualifies, report the exceeded basis and refuse submission with the eligible roles and users.

**Evidence** [sales_invoice.py L566–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L566-L568) `SalesInvoice.on_submit`; [authorization_control.py L23–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L23-L62) `AuthorizationControl.get_appr_user_role`

---

<a id="e-acc-sinv-679"></a>

### E-ACC-SINV-679 · Resolve credit limit and order exemption

`defaulting` · trigger `called-by:SalesInvoice.check_credit_limit` · applies to Sales Invoice · confidence high

Start with zero limit and false bypass. With a customer read its company row, consulting its group only for a falsy numeric limit and retaining bypass if either consulted row enables it. Fall back to company limit when still falsy, including absent customer. On nonreturn, nonopening submission check invoice credit if the order bypass is set or any line lacks both order and delivery note. Otherwise skip the invoice check. Pass the bypass into the credit check so it counts only delivered, unbilled order exposure when set.

**Conditions**

- Check credit on nonreturn submission outside opening Yes if the bypass is active or any item lacks both links.
- Only a present customer enables party lookups. A false customer limit permits group lookup. A false result permits company fallback.

**Settings**

- Customer and group `credit_limit` and `bypass_credit_limit_check` supply the limit and order exemption. Company `credit_limit` is the last fallback.

**Evidence** [sales_invoice.py L884–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L884-L903) `SalesInvoice.check_credit_limit`; [customer.py L1064–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1064-L1065) `get_credit_limit`; [customer.py L1068–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1068-L1069) `is_sales_order_credit_check_bypassed`; [customer.py L1072–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1072-L1101) `get_credit_limit_settings`; [sales_invoice.py L619–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L619-L624) `SalesInvoice.on_submit`; [customer.py L715–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L728) `check_credit_limit`; [customer.py L941–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L941-L943) `get_customer_outstanding`; [customer.py L1022–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1061) `get_sales_order_outstanding`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-680"></a>

### E-ACC-SINV-680 · Count ledger and order exposure

`calculation` · trigger `called-by:check_credit_limit` · applies to Sales Invoice · confidence high

For the customer and company use active customer ledger debits less credits. Add the unbilled share of submitted orders below 100 percent billed and not Closed. Normally apply the unbilled percentage to base grand total. When order checking was bypassed count only delivered excess on rows with positive amount and delivered quantity and a positive parent base net total. Add the independent delivery exposure as well.

**Conditions**

- Use the delivered share instead of the unbilled percentage when outstanding orders are excluded.
- The sale order is submitted, not Closed and below 100 percent billed.

**Steps**

1. For the customer and company use active customer ledger debits less credits.
2. Add the unbilled share of submitted orders below 100 percent billed and not Closed.
3. Normally apply the unbilled percentage to base grand total.
4. When order checking was bypassed count only delivered excess on rows with positive amount and delivered quantity and a positive parent base net total.
5. Add the independent delivery exposure as well.

**Edge cases**

- Missing aggregate contributions give zero.

**Formula**

The delivered contribution is the positive part of delivered quantity divided by quantity less billed amount divided by amount, multiplied by item base net amount and by the ratio of order base grand total to base net total.

**Evidence** [sales_invoice.py L902–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L902-L903) `SalesInvoice.check_credit_limit`; [customer.py L921–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L921-L943) `get_customer_outstanding`; [customer.py L1016–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1016-L1019) `get_customer_outstanding`; [customer.py L1022–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1061) `get_sales_order_outstanding`

---

<a id="e-acc-sinv-681"></a>

### E-ACC-SINV-681 · Count exposure from independent deliveries

`calculation` · trigger `called-by:get_customer_outstanding` · applies to Sales Invoice · confidence high

For submitted deliveries in the company for this customer exclude Closed and Stopped, require positive base net total and omit lines linked to orders or invoices. Sum submitted billed stock units per delivery detail including only credits that update delivery billing. Attribute credits on return deliveries to the original detail where available. Count a delivery row only if stock units exceed billed plus returned units. Missing billed and returned quantities count as zero.

**Conditions**

- For submitted deliveries in the company for this customer exclude Closed and Stopped, require positive base net total and omit lines linked to orders or invoices.
- Sum submitted billed stock units per delivery detail including only credits that update delivery billing.
- Attribute credits on return deliveries to the original detail where available.
- Count a delivery row only if stock units exceed billed plus returned units.

**Steps**

1. For submitted deliveries in the company for this customer exclude Closed and Stopped, require positive base net total and omit lines linked to orders or invoices.
2. Sum submitted billed stock units per delivery detail including only credits that update delivery billing.
3. Attribute credits on return deliveries to the original detail where available.
4. Count a delivery row only if stock units exceed billed plus returned units.
5. Missing billed and returned quantities count as zero.

**Formula**

Multiply row base net amount by remaining units divided by stock units and by the delivery's base grand total divided by base net total. Sum these contributions with zero for an absent result.

**Evidence** [sales_invoice.py L902–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L902-L903) `SalesInvoice.check_credit_limit`; [customer.py L945–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L945-L1019) `get_customer_outstanding`

---

<a id="e-acc-sinv-682"></a>

### E-ACC-SINV-682 · Enforce the company credit ceiling

`permission` · trigger `on_submit` · applies to Sales Invoice · confidence high

For a nonopening sale selected for credit checking, skip a false limit. Round exposure to credit limit precision in company currency. Intervene only above a strictly positive limit. The configured controller role may proceed. Otherwise obtain controller contacts using the configured role or Sales Master Manager and offer the email action only with email permission on the customer.

**Conditions**

- The invoice is neither an opening nor a return.
- A strictly positive limit is exceeded after rounding and the configured controller role determines override access.

**Settings**

- Accounts Settings `credit_controller` supplies both the bypass role and the preferred contact role.

**Refused when**

- Without an override and with no controller contacts, refuse excess credit and request administrator intervention.
- Without an override and with contacts, refuse excess credit and give exposure, limit and the people who can extend it.

**Evidence** [sales_invoice.py L619–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L619-L624) `SalesInvoice.on_submit`; [sales_invoice.py L902–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L902-L903) `SalesInvoice.check_credit_limit`; [customer.py L715–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L775) `check_credit_limit`; [customer.py L797–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L797-L799) `get_credit_controller_users`

---

<a id="e-acc-sinv-683"></a>

### E-ACC-SINV-683 · Enforce the overdue ceiling

`permission` · trigger `on_submit` · applies to Sales Invoice · confidence high

For nonopening sales that are not returns, skip this check when overdue billing control is off. Look up the company threshold for the customer, falling back to its group when false. A false threshold or exposure at or below threshold passes. Above threshold the designated bypass role alone is exempt.

**Conditions**

- The invoice is neither an opening nor a return.
- The setting is enabled, the threshold is nonzero and exposure exceeds it.
- A matching bypass role prevents refusal.

**Settings**

- Accounts Settings `enable_overdue_billing_threshold` activates the test and `role_allowed_to_bypass_overdue_billing` supplies the exception.

**Refused when**

- When overdue debt exceeds the applicable threshold and the user lacks the configured bypass, refuse the sale with customer, overdue debt and limit in company currency.

**Evidence** [sales_invoice.py L619–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L619-L624) `SalesInvoice.on_submit`; [sales_invoice.py L921–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L921-L924) `SalesInvoice.check_overdue_billing_threshold`; [customer.py L802–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L802-L826) `check_overdue_billing_threshold`; [customer.py L829–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L829-L845) `get_overdue_billing_threshold`

---

<a id="e-acc-sinv-684"></a>

### E-ACC-SINV-684 · Compute the overdue portion by invoice

`calculation` · trigger `called-by:check_overdue_billing_threshold` · applies to Sales Invoice · confidence high

Sum linked customer payment ledger amounts for this company by referenced Sales Invoice, retaining only positive sums. For each such invoice total schedule base amounts due strictly before today. If no past-due schedule amount exists include the entire outstanding sum only when the invoice due date exists and precedes today. Otherwise subtract payments already made from the past-due total and clamp between zero and outstanding. Sum these portions or return zero without invoices.

**Conditions**

- Sum linked customer payment ledger amounts for this company by referenced Sales Invoice, retaining only positive sums.
- For each such invoice total schedule base amounts due strictly before today.
- If no past-due schedule amount exists include the entire outstanding sum only when the invoice due date exists and precedes today.
- Otherwise subtract payments already made from the past-due total and clamp between zero and outstanding.
- Sum these portions or return zero without invoices.

**Steps**

1. Sum linked customer payment ledger amounts for this company by referenced Sales Invoice, retaining only positive sums.
2. For each such invoice total schedule base amounts due strictly before today.
3. If no past-due schedule amount exists include the entire outstanding sum only when the invoice due date exists and precedes today.
4. Otherwise subtract payments already made from the past-due total and clamp between zero and outstanding.
5. Sum these portions or return zero without invoices.

**Formula**

Paid equals base grand total less payment ledger outstanding. Scheduled overdue equals the lesser of outstanding and the positive part of past-due base installment totals less paid.

**Evidence** [sales_invoice.py L921–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L921-L924) `SalesInvoice.check_overdue_billing_threshold`; [customer.py L848–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L848-L859) `get_customer_overdue_amount`; [customer.py L862–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L862-L889) `get_outstanding_invoices_for_customer`; [customer.py L892–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L892-L906) `get_past_due_payable_amounts`; [customer.py L909–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L909-L918) `get_overdue_portion`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-685"></a>

### E-ACC-SINV-685 · Reconcile a common party

`posting` · trigger `on_submit` · applies to Sales Invoice · confidence high

With common-party accounting enabled find the primary role and party linked to this invoice's secondary role and party. Skip the journal when the link is missing or the outstanding amount is zero. Otherwise prepare a system journal on the posting date using the parties' company accounts. Reference the invoice on the secondary row and mark the primary row as an advance only for an ordinary sale. Copy active dimensions and use the invoice cost center or company default on both rows.

**Conditions**

- Common-party accounting is enabled, the invoice party has a primary link and outstanding is nonzero.

**Steps**

1. With common-party accounting enabled find the primary role and party linked to this invoice's secondary role and party.
2. Skip the journal when the link is missing or the outstanding amount is zero.
3. Otherwise prepare a system journal on the posting date using the parties' company accounts.
4. Reference the invoice on the secondary row and mark the primary row as an advance only for an ordinary sale.
5. Copy active dimensions and use the invoice cost center or company default on both rows.

**Settings**

- Accounts Settings `enable_common_party_accounting` enables this reconciliation.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Primary party on a sale, secondary on a credit | Secondary party on a sale, primary on a credit | The journal amount is resolved in the currency step in E-ACC-SINV-686. | Cancelling the invoice cancels the journal that references it, through the common party cancellation step. |

**Evidence** [sales_invoice.py L654–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L654-L654) `SalesInvoice.on_submit`; [accounts_controller.py L3452–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3452-L3460) `AccountsController.process_common_party_accounting`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`; [accounts_controller.py L3471–3518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3518) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L3520–3567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3520-L3567) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L2422–2427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2427) `AccountsController.on_cancel`; [utils.py L949–972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L949-L972) `cancel_common_party_journal`

**Tests cited** `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`, `TestSalesInvoice.test_sales_invoice_return_common_party_je_has_no_negative_amounts`

---

<a id="e-acc-sinv-686"></a>

### E-ACC-SINV-686 · Convert and post a common-party journal

`posting` · trigger `on_submit` · applies to Sales Invoice · confidence high

Use the absolute outstanding amount for the secondary account. When either account is foreign, convert from secondary to primary for the primary amount and from secondary to company for the shared base value. Set each account's own posting-date rate to company currency and use 1 for identical currencies. Otherwise set account amounts alone. On a sale credit the secondary and debit the primary. Reverse these roles on a return, append secondary then primary and save and submit the journal.

**Conditions**

- Both parties are linked.
- A foreign account on either side requires conversion.
- A return reverses the party directions.

**Steps**

1. Use the absolute outstanding amount for the secondary account.
2. When either account is foreign, convert from secondary to primary for the primary amount and from secondary to company for the shared base value.
3. Set each account's own posting-date rate to company currency and use 1 for identical currencies.
4. Otherwise set account amounts alone.
5. On a sale credit the secondary and debit the primary.
6. Reverse these roles on a return, append secondary then primary and save and submit the journal.

**Formula**

Base equals absolute outstanding times secondary to company rate. Primary amount equals absolute outstanding times secondary to primary rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Primary account for a sale or secondary account on return | Secondary account for a sale or primary account on return | Absolute secondary outstanding and the corresponding primary and company amounts. | The associated system journal is cancelled with the sale. |

**Evidence** [sales_invoice.py L654–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L654-L654) `SalesInvoice.on_submit`; [accounts_controller.py L3471–3484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3484) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L3520–3567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3520-L3567) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L4556–4564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4556-L4564) `_set_je_amounts`

**Tests cited** `TestSalesInvoice.test_sales_invoice_return_common_party_je_has_no_negative_amounts`, `TestSalesInvoice.test_common_party_with_foreign_currency_jv`, `TestSalesInvoice.test_common_party_with_different_currency_in_debtor_and_creditor`, `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`

---

<a id="e-acc-sinv-687"></a>

### E-ACC-SINV-687 · Combine matching accounting lines

`calculation` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

After regional processing and before loyalty rows, build an ordered key from account, cost center, party, party type, voucher detail, against voucher and type, project, finance book, voucher number, advance voucher type and number and all accounting dimensions. Missing keys default to empty text. Keep rows requesting merge bypass separately. Otherwise add to the first equal key or append the unmatched row.

**Conditions**

- After regional processing and before loyalty rows, build an ordered key from account, cost center, party, party type, voucher detail, against voucher and type, project, finance book, voucher number, advance voucher type and number and all accounting dimensions.
- Otherwise add to the first equal key or append the unmatched row.

**Steps**

1. After regional processing and before loyalty rows, build an ordered key from account, cost center, party, party type, voucher detail, against voucher and type, project, finance book, voucher number, advance voucher type and number and all accounting dimensions.
2. Missing keys default to empty text.
3. Keep rows requesting merge bypass separately.
4. Otherwise add to the first equal key or append the unmatched row.

**Formula**

Sum debits and credits independently for each of base, account and transaction currencies, without rounding during the merge.

**Evidence** [sales_invoice.py L2024–2029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2024-L2029) `SalesInvoice.get_gl_entries`; [general_ledger.py L311–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L341) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L387–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L387-L392) `get_merge_key`; [general_ledger.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L395-L398) `check_if_in_list`

---

<a id="e-acc-sinv-688"></a>

### E-ACC-SINV-688 · Remove immaterial merged lines

`calculation` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Use the first input company's currency or the default company's currency on empty input. When no truthy precision is supplied, use ledger debit field precision for that currency. For sales, discard a line when both base sides round to zero even if foreign values remain. Keep the original amounts of retained lines.

**Conditions**

- When no truthy precision is supplied, use ledger debit field precision for that currency.
- For sales, discard a line when both base sides round to zero even if foreign values remain.

**Steps**

1. Use the first input company's currency or the default company's currency on empty input.
2. When no truthy precision is supplied, use ledger debit field precision for that currency.
3. For sales, discard a line when both base sides round to zero even if foreign values remain.
4. Keep the original amounts of retained lines.

**Formula**

Keep a sales line if rounded debit differs from zero or rounded credit differs from zero.

**Evidence** [sales_invoice.py L2024–2029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2024-L2029) `SalesInvoice.get_gl_entries`; [general_ledger.py L343–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L343-L364) `merge_similar_entries`

---

<a id="e-acc-sinv-689"></a>

### E-ACC-SINV-689 · Distinguish exchange journal dispatch from creation

`integration` · trigger `on_submit` · applies to Sales Invoice · confidence high

After posting submitted sale entries call the exchange journal service. The service initializes active dimensions when absent. Its booking branches require Journal Entry with arguments or Payment Entry with exchange differences. A direct call on the submitted Sales Invoice therefore creates no journal in this method.

**Conditions**

- After posting submitted sale entries call the exchange journal service.
- The service initializes active dimensions when absent.
- Its booking branches require Journal Entry with arguments or Payment Entry with exchange differences.

**Steps**

1. After posting submitted sale entries call the exchange journal service.
2. The service initializes active dimensions when absent.
3. Its booking branches require Journal Entry with arguments or Payment Entry with exchange differences.
4. A direct call on the submitted Sales Invoice therefore creates no journal in this method.

**Evidence** [sales_invoice.py L1983–1991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1983-L1991) `SalesInvoice.make_gl_entries`; [accounts_controller.py L2155–2174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2155-L2174) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2231) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2310–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2310-L2314) `AccountsController.make_exchange_gain_loss_journal`

---

<a id="e-acc-sinv-690"></a>

### E-ACC-SINV-690 · Pass allocated advances to reconciliation

`integration` · trigger `on_submit` · applies to Sales Invoice · confidence high

On a nonreturn whose payment inclusion flag does not convert to 1, include only advances with positive numeric allocation. Use customer credit in account currency against the debtor account. Forward source voucher and detail, unadjusted and allocated amounts, advance field precision, outstanding, company exchange difference account, difference amount and posting date. For a company-currency party use rate 1 and base grand total, otherwise invoice conversion rate and grand total. Copy populated active dimensions to each allocation and reconcile the batch only if nonempty.

**Conditions**

- The invoice is not a return and the payment inclusion flag does not convert to 1.
- Only advance rows with positive numeric allocation participate.

**Steps**

1. On a nonreturn whose payment inclusion flag does not convert to 1, include only advances with positive numeric allocation.
2. Use customer credit in account currency against the debtor account.
3. Forward source voucher and detail, unadjusted and allocated amounts, advance field precision, outstanding, company exchange difference account, difference amount and posting date.
4. For a company-currency party use rate 1 and base grand total, otherwise invoice conversion rate and grand total.
5. Copy populated active dimensions to each allocation and reconcile the batch only if nonempty.

**Evidence** [sales_invoice.py L619–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L619-L635) `SalesInvoice.on_submit`; [accounts_controller.py L2324–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2390) `AccountsController.update_against_document_in_jv`

**Tests cited** `TestSalesInvoice.test_sales_invoice_with_advance`, `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-acc-sinv-691"></a>

### E-ACC-SINV-691 · Check invoice before constructing a credit

`validation` · trigger `called-by:make_sales_return` · applies to Sales Invoice, POS Invoice · confidence high

Map the source to a document of the same type, using a supplied target when available. Require submission. Under the default mapping include items with a nonzero quantity or rejected quantity. Carry serial, batch, bill of materials and zero valuation permission, map payment terms and retain the packed row's source and parent keys.

**Conditions**

- Map the source to a document of the same type, using a supplied target when available.
- Require submission.

**Refused when**

- Refuse a Sales Invoice with both consolidation and payment inclusion enabled and identify the invoice that cannot be credited directly.
- A source outside submitted status fails the mapper's document state requirement.

**Evidence** [sales_invoice.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3148-L3152) `make_sales_return`; [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`; [sales_and_purchase_return.py L828–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L828-L844) `make_return_doc`; [sales_and_purchase_return.py L1155–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1193) `make_return_doc`

**Tests cited** `TestSalesInvoice.test_return_keeps_allow_zero_valuation_rate`

---

<a id="e-acc-sinv-692"></a>

### E-ACC-SINV-692 · Initialize the credit header and charges

`defaulting` · trigger `called-by:make_sales_return` · applies to Sales Invoice, POS Invoice · confidence high

For a submitted source, reject a Sales Invoice that is both POS and consolidated. Otherwise mark a linked return, clear pricing rules and header warehouse, ignore pricing and copy POS status. Default a missing heading to Credit Note. On Sales Invoice clear debit and closing flags and copy withholding group and threshold override. Clear advances, automatic allocation and consolidation link, restore party currency and enable delivery billing updates. Negate Actual charges and mapped scheduled payments. Clear the tenders and rebuild them as negative refund rows net of the change already handed back, setting the POS paid amount accordingly, as described in [E-ACC-SINV-697](/kb/rules/e-acc-sinv-6/#e-acc-sinv-697). Reverse and relink packed quantities, applying any return warehouse. Negate source discount if mapped discount is truthy and recalculate totals.

**Conditions**

- Only submitted Sales Invoice and POS Invoice sources map. Consolidated payment-inclusive Sales Invoices are excluded.
- Only Actual charges are reversed here. Only payment-inclusive returns reset header paid.
- Packed rows require a packed table. Override warehouses only when configured. Negate source discount only for a truthy mapped discount.

**Refused when**

- A consolidated POS Sales Invoice cannot be returned here.
- An unsubmitted source fails the mapping requirement.

**Evidence** [sales_invoice.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3148-L3152) `make_sales_return`; [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`; [sales_and_purchase_return.py L846–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L846-L861) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L869–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L869-L890) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L922–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L922-L929) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L1152–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1152-L1153) `make_return_doc.update_terms`; [sales_and_purchase_return.py L828–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L828-L844) `make_return_doc`; [sales_and_purchase_return.py L891–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L891-L912) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L919–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L919-L921) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L931–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L931-L940) `make_return_doc.update_packed_items`; [sales_and_purchase_return.py L1161–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1161-L1169) `make_return_doc`; [sales_and_purchase_return.py L1986–1999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1986-L1999) `get_change_by_payment_row`; [pos_closing_entry.py L392–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L392-L400) `get_change_payment_row`

**Tests cited** `TestSalesInvoice.test_ledger_entries_of_return_pos_invoice`, `TestSalesInvoice.test_credit_note_returns_packed_serial_and_batch_items`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-693"></a>

### E-ACC-SINV-693 · Determine stock left to return

`calculation` · trigger `called-by:make_sales_return` · applies to Sales Invoice, POS Invoice · confidence high

For the source invoice, customer and original item key select submitted returns of the same type. Sum absolute transaction quantities, those absolute quantities times each prior line's conversion factor, and absolute stock quantities separately. Derive the remaining selling quantity from the converted sum. Set stock quantity independently to the negative difference between the original stock quantity and the prior absolute stock sum. No lower bound is applied here.

**Steps**

1. For the source invoice, customer and original item key select submitted returns of the same type.
2. Sum absolute transaction quantities, those absolute quantities times each prior line's conversion factor, and absolute stock quantities separately.
3. Derive the remaining selling quantity from the converted sum.
4. Set stock quantity independently to the negative difference between the original stock quantity and the prior absolute stock sum.
5. No lower bound is applied here.

**Formula**

Stock units left equal original quantity times its conversion factor or unit factor one when absent, less previously returned units converted row by row.

**Evidence** [sales_invoice.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3148-L3152) `make_sales_return`; [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`; [sales_and_purchase_return.py L731–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L731-L756) `get_returned_qty_map_for_row`; [sales_and_purchase_return.py L768–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L768-L781) `get_returned_qty_map_for_row`; [sales_and_purchase_return.py L784–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L787) `get_stock_qty_left_to_return`; [sales_and_purchase_return.py L1045–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1045-L1053) `make_return_doc.update_item`

**Tests cited** `TestPOSInvoice.test_partial_pos_returns`

---

<a id="e-acc-sinv-694"></a>

### E-ACC-SINV-694 · Choose a unit that represents the remainder

`calculation` · trigger `called-by:make_sales_return` · applies to Sales Invoice, POS Invoice · confidence high

Keep an absent unit or the stock unit. For a different unit divide remaining stock by the conversion factor with fallback one, rounding at quantity precision. Reject this unit for a nonintegral rounded quantity when whole numbers are mandatory or a mismatch on conversion back with both sides rounded to stock precision. In that case divide rate, list rate, unit discount, rate with margin and any amount-based margin by the old factor at each field's precision and switch to stock unit with factor 1. Assign the negative quantity in the resulting unit. The price conversion divides by the raw old factor without the quantity fallback. Round the final quotient at quantity precision before negating even when no unit change was required.

**Conditions**

- Reject this unit for a nonintegral rounded quantity when whole numbers are mandatory or a mismatch on conversion back with both sides rounded to stock precision.

**Steps**

1. Keep an absent unit or the stock unit.
2. For a different unit divide remaining stock by the conversion factor with fallback one, rounding at quantity precision.
3. Reject this unit for a nonintegral rounded quantity when whole numbers are mandatory or a mismatch on conversion back with both sides rounded to stock precision.
4. In that case divide rate, list rate, unit discount, rate with margin and any amount-based margin by the old factor at each field's precision and switch to stock unit with factor 1.
5. Assign the negative quantity in the resulting unit.

**Formula**

Return quantity equals the negative of remaining stock divided by the final factor and rounded at quantity precision.

**Evidence** [sales_invoice.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3148-L3152) `make_sales_return`; [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`; [sales_and_purchase_return.py L790–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L790-L797) `set_qty_left_to_return`; [sales_and_purchase_return.py L800–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L800-L812) `fits_in_uom`; [sales_and_purchase_return.py L815–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L815-L825) `map_in_stock_uom`; [sales_and_purchase_return.py L1045–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1045-L1053) `make_return_doc.update_item`; [sales_and_purchase_return.py L790–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L790-L798) `set_qty_left_to_return`; [sales_and_purchase_return.py L815–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L815-L826) `map_in_stock_uom`

**Tests cited** `TestPOSInvoice.test_partial_pos_returns`

---

<a id="e-acc-sinv-695"></a>

### E-ACC-SINV-695 · Keep source lines and redirect return stock

`defaulting` · trigger `called-by:make_sales_return` · applies to Sales Invoice, POS Invoice · confidence high

Clear line pricing rules. Keep order, delivery, their detail keys and expense account. Attach each original invoice item key under its own type and copy sales withholding category and flag on sales lines. For a return with packing, negate packed quantities and replace their old parent keys with mapped row indices. A company sales return warehouse overrides line and packed warehouses when configured. An unmapped packed parent becomes null. Repeated original references resolve to the last mapped index.

**Conditions**

- A company sales return warehouse overrides line and packed warehouses when configured.

**Steps**

1. Clear line pricing rules.
2. Keep order, delivery, their detail keys and expense account.
3. Attach each original invoice item key under its own type and copy sales withholding category and flag on sales lines.
4. For a return with packing, negate packed quantities and replace their old parent keys with mapped row indices.
5. A company sales return warehouse overrides line and packed warehouses when configured.

**Settings**

- Company `default_warehouse_for_sales_return` overrides the mapped warehouse on both kinds of rows.

**Evidence** [sales_invoice.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3148-L3152) `make_sales_return`; [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`; [sales_and_purchase_return.py L831–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L831-L834) `make_return_doc`; [sales_and_purchase_return.py L919–920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L919-L920) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L931–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L931-L944) `make_return_doc`; [sales_and_purchase_return.py L1055–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1055-L1069) `make_return_doc.update_item`; [sales_and_purchase_return.py L931–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L931-L940) `make_return_doc.update_packed_items`

**Tests cited** `TestSalesInvoice.test_credit_note_returns_packed_serial_and_batch_items`

---

<a id="e-acc-sinv-696"></a>

### E-ACC-SINV-696 · Map serial and batch inputs on credit rows

`defaulting` · trigger `called-by:make_sales_return` · applies to Sales Invoice, POS Invoice · confidence high

When a bundle is used without separate fields, clear both identifiers. With identifiers but neither a bundle nor separate-field mode, enable that mode. With both modes requested retain separate fields only when a serial exists or a batch exists for a nonserialized item. Otherwise disable separate fields and clear both identifiers. For a coded, tracked separate-field row with serials, subtract the set of serials on submitted linked returns for that source row. Replace the field with newline-separated remaining serials only when this set is nonempty.

**Conditions**

- When a bundle is used without separate fields, clear both identifiers.
- With both modes requested retain separate fields only when a serial exists or a batch exists for a nonserialized item.
- Otherwise disable separate fields and clear both identifiers.
- Replace the field with newline-separated remaining serials only when this set is nonempty.

**Steps**

1. When a bundle is used without separate fields, clear both identifiers.
2. With identifiers but neither a bundle nor separate-field mode, enable that mode.
3. With both modes requested retain separate fields only when a serial exists or a batch exists for a nonserialized item.
4. Otherwise disable separate fields and clear both identifiers.
5. For a coded, tracked separate-field row with serials, subtract the set of serials on submitted linked returns for that source row.
6. Replace the field with newline-separated remaining serials only when this set is nonempty.

**Edge cases**

- Set difference does not preserve serial ordering. The empty remainder does not explicitly clear a copied value here.

**Evidence** [sales_invoice.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3148-L3152) `make_sales_return`; [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`; [sales_and_purchase_return.py L1071–1117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1071-L1117) `make_return_doc`; [sales_and_purchase_return.py L1129–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1129-L1150) `make_return_doc.get_returned_non_bundled_serial_nos`

**Tests cited** `TestPOSInvoice.test_pos_return_for_serialized_item`, `TestPOSInvoice.test_partial_pos_returns`

---

<a id="e-acc-sinv-697"></a>

### E-ACC-SINV-697 · Refund tender net of change

`calculation` · trigger `called-by:make_sales_return` · applies to Sales Invoice, POS Invoice · confidence high

Prefer cash on the change account, then any tender on that account, then any cash. Process that row first and the others in their original order, allocating at most each row's amount until change is exhausted. Rebuild payments in source order with the same mode, type, account and default. Subtract the allocated change at row amount precision, multiply by the source exchange rate at source base paid precision and negate both amounts. When payments are included set the target paid amount to source change less source paid at target paid precision. Allocate by row index for every row even after exhausting change. Neither operand is floored, so a negative row can increase the amount left for later rows.

**Conditions**

- The mapper rebuilds each source tender and sets the header paid amount only for payment-inclusive invoices.

**Steps**

1. Prefer cash on the change account, then any tender on that account, then any cash.
2. Process that row first and the others in their original order, allocating at most each row's amount until change is exhausted.
3. Rebuild payments in source order with the same mode, type, account and default.
4. Subtract the allocated change at row amount precision, multiply by the source exchange rate at source base paid precision and negate both amounts.
5. When payments are included set the target paid amount to source change less source paid at target paid precision.

**Edge cases**

- When no preferred row exists the original order determines allocation. Change in excess of all amounts has no additional payment row.

**Formula**

Each row receives the lesser of unallocated change and its numeric amount. Refund equals the negative of the rounded net amount.

**Evidence** [sales_invoice.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3148-L3152) `make_sales_return`; [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`; [sales_and_purchase_return.py L891–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L891-L912) `make_return_doc.set_missing_values`; [sales_and_purchase_return.py L1986–1999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1986-L1999) `get_change_by_payment_row`; [pos_closing_entry.py L392–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L392-L400) `get_change_payment_row`

**Tests cited** `TestSalesInvoice.test_pos_returns_with_repayment`, `TestSalesInvoice.test_pos_returns_with_party_account_currency`

---

<a id="e-acc-sinv-698"></a>

### E-ACC-SINV-698 · Determine whether checkout can offer another return

`validation` · trigger `api:erpnext.controllers.sales_and_purchase_return.is_invoice_returnable, api:erpnext.controllers.sales_and_purchase_return.get_invoice_item_returned_qty` · applies to Sales Invoice, POS Invoice · confidence high

The client calls two endpoints independently. Each allows only Sales Invoice or POS Invoice and requires access by name. Eligibility rejects drafts and returns, then compares each original quantity exactly to summed absolute quantities on submitted same-type returns linked by invoice, customer and row. Any mismatch qualifies, including excess, and no rows means false. The per-item endpoint uses the supplied customer and returns data only for submitted nonreturns. The client skips draft and return rows and displays truthy returned quantities. A cancelled nonreturn still reaches eligibility comparison. The row result also includes the sum of absolute quantities times their respective factors and the sum of absolute stock quantities.

**Conditions**

- Both calls require an allowed type and named document access.
- Eligibility excludes only returns and drafts before quantity comparisons. The item query requires submission and a nonreturn.

**Refused when**

- Reject a document type outside the allowed invoice pair as an unauthorized type.
- Reject a lookup when the user lacks access to the named invoice.

**Evidence** [sales_and_purchase_return.py L1892–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1892-L1892) `<module>`; [sales_and_purchase_return.py L1912–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1912-L1916) `validate_returnable_invoice`; [sales_and_purchase_return.py L1920–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1920-L1925) `get_invoice_item_returned_qty`; [sales_and_purchase_return.py L1929–1946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1929-L1946) `is_invoice_returnable`; [pos_past_order_summary.js L101–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L101-L146) `<module>`; [pos_past_order_summary.js L479–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L479-L489) `<module>`; [sales_and_purchase_return.py L731–754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L731-L754) `get_returned_qty_map_for_row`; [sales_and_purchase_return.py L769–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L769-L781) `get_returned_qty_map_for_row`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-699"></a>

### E-ACC-SINV-699 · Apply standard selling terms on validation

`defaulting` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For either invoice type select the company selling default only on a new record with neither template nor terms. Use it only when enabled, applicable and readable. With a readable selected template, clear the previous text if the template changed from the stored version and the text itself did not. Then request missing terms. An unreadable template leaves the terms alone.

**Conditions**

- For either invoice type select the company selling default only on a new record with neither template nor terms.
- Use it only when enabled, applicable and readable.
- With a readable selected template, clear the previous text if the template changed from the stored version and the text itself did not.

**Steps**

1. For either invoice type select the company selling default only on a new record with neither template nor terms.
2. Use it only when enabled, applicable and readable.
3. With a readable selected template, clear the previous text if the template changed from the stored version and the text itself did not.
4. Then request missing terms.
5. An unreadable template leaves the terms alone.

**Settings**

- The company selling terms default supplies an initial template subject to access and applicability.

**Evidence** [hooks.py L518–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L518-L528) `<module>`; [terms_and_conditions.py L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L201-L213) `get_default_terms`; [terms_and_conditions.py L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L216-L224) `set_terms`; [terms_and_conditions.py L227–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L227-L232) `clear_stale_terms`; [terms_and_conditions.py L244–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L244-L254) `get_terms_module`; [sales_invoice.py L268–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L268-L269) `<module>`; [pos_invoice.py L177–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L177-L178) `<module>`

**Tests cited** `TestSalesInvoice.test_update_after_submit_with_company_default_terms`

---

<a id="e-acc-sinv-700"></a>

### E-ACC-SINV-700 · Protect historical Nepal invoices

`permission` · trigger `on_trash` · applies to Sales Invoice · confidence high

Resolve the region for the invoice company on deletion. In Nepal permit this check to pass only for drafts. Other regions pass this hook regardless of status.

**Conditions**

- The invoice company is in Nepal and the document has left draft status.

**Refused when**

- If the Nepal invoice has left draft status, deny deletion and identify the restricted region.

**Evidence** [hooks.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L481) `<module>`; [__init__.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/__init__.py#L12-L15) `check_deletion_permission`; [sales_invoice.py L153–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L153-L153) `<module>`; [sales_invoice.json L2363–2363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2363-L2363) `<module>`

---

<a id="e-acc-sinv-701"></a>

### E-ACC-SINV-701 · Refresh Italian payment bank identifiers

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

In the Italian validation override visit every payment schedule row before testing opening status. Resolve the bank through the row's bank account and copy its cached SWIFT number. Clear the schedule value if any link or identifier is missing. After that step skip the invoice-specific checks for opening balances or other document types.

**Conditions**

- The Italian validation override applies.
- Bank identifiers are updated even for opening balances.

**Steps**

1. In the Italian validation override visit every payment schedule row before testing opening status.
2. Resolve the bank through the row's bank account and copy its cached SWIFT number.
3. Clear the schedule value if any link or identifier is missing.
4. After that step skip the invoice-specific checks for opening balances or other document types.

**Evidence** [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L221–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L221-L226) `sales_invoice_validate`; [utils.py L306–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L306-L317) `set_payment_schedule_swift_number`; [sales_invoice.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L215-L215) `<module>`

---

<a id="e-acc-sinv-702"></a>

### E-ACC-SINV-702 · Check Italian issuer details

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For an Italian Sales Invoice outside opening balances require and validate the company address. Copy the company's cached fiscal regime, tax identifier and fiscal code into the invoice. A missing regime stops processing before the identifiers are copied.

**Conditions**

- The invoice is an Italian sale outside opening balances.

**Refused when**

- An absent company address requires supplying the issuer address.
- An absent fiscal regime requires configuring the company regime.
- A missing tax identifier or fiscal code requires completing both on the company.

**Evidence** [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L252) `sales_invoice_validate`; [sales_invoice.py L153–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L153-L157) `<module>`

---

<a id="e-acc-sinv-703"></a>

### E-ACC-SINV-703 · Check Italian customer identity

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For a nonopening Italian sale load the customer. Copy its fiscal code for an individual or public administration and its tax identifier otherwise. Require and validate the customer's address after checking identity.

**Conditions**

- The invoice is an Italian sale outside opening balances.
- Individual and public customers require fiscal codes.

**Refused when**

- An individual without a fiscal code needs that code recorded.
- A public administration without a fiscal code needs its institutional code.
- Any other customer without a tax identifier needs one recorded.
- An absent customer address requires selecting one.

**Evidence** [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L226) `sales_invoice_validate`; [utils.py L253–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L253-L282) `sales_invoice_validate`; [sales_invoice.py L166–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L166-L167) `<module>`

---

<a id="e-acc-sinv-704"></a>

### E-ACC-SINV-704 · Check Italian address completeness

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For both selected addresses on a nonopening Italian sale read postal code, city and country code from the cached address. Check in that order. Treat a missing lookup result as an empty record.

**Conditions**

- The issuer or customer address on a nonopening Italian sale is being checked.

**Refused when**

- The first absent value stops validation and identifies the required field and address.

**Evidence** [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L226) `sales_invoice_validate`; [utils.py L234–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L234-L234) `sales_invoice_validate`; [utils.py L282–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L282-L282) `sales_invoice_validate`; [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`; [sales_invoice.py L154–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L154-L154) `<module>`; [sales_invoice.py L167–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L167-L167) `<module>`

---

<a id="e-acc-sinv-705"></a>

### E-ACC-SINV-705 · Check Italian tax evidence and default payment codes

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For a nonopening Italian invoice check the taxes before processing payment terms. Require a reason when both the tax rate and amount are zero. Where a scheduled payment has a mode but no code, copy the cached code from the mode. Keep existing codes.

**Conditions**

- The invoice is an Italian sale outside opening balances.

**Refused when**

- An empty tax table requires at least one charge.
- A row with zero rate and amount but no exemption reason requires an explanation on the indicated row.

**Evidence** [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L226) `sales_invoice_validate`; [utils.py L284–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L284-L303) `sales_invoice_validate`; [sales_invoice.py L266–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L266-L267) `<module>`; [sales_invoice.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L215-L215) `<module>`

---

<a id="e-acc-sinv-706"></a>

### E-ACC-SINV-706 · Validate Italian electronic settlement data

`validation` · trigger `on_submit` · applies to Sales Invoice · confidence high

Skip openings and companies whose country is outside Italy, Italia, Italian Republic and Repubblica Italiana. For every payment schedule row require a mode and verify its code on the mode record itself. After successful checks prepare and attach the electronic invoice even if the schedule is empty.

**Conditions**

- The invoice is not an opening and the company country is Italy, Italia, Italian Republic or Repubblica Italiana.

**Refused when**

- An absent payment mode requires a selection on the indicated schedule row.
- A mode missing its master code requires correcting the indicated mode and row.

**Evidence** [hooks.py L473–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L476) `<module>`; [utils.py L321–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L321-L345) `sales_invoice_on_submit`; [utils.py L401–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L401-L402) `get_company_country`; [sales_invoice.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L215-L215) `<module>`; [sales_invoice.py L193–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L193-L193) `<module>`

---

<a id="e-acc-sinv-707"></a>

### E-ACC-SINV-707 · Create or regenerate an Italian attachment

`integration` · trigger `on_submit` · applies to Sales Invoice · confidence high

For a fresh file prefix the company tax identifier with IT unless already present and generate an underscore-separated five-place series. The replacement path removes the first matching file and reuses its name stem and number when present. Render the prepared invoice and item metadata as XML, replace ampersands with their escaped representation and save a private file on the invoice. Manual generation requests replacement and returns the file URL. An invoice with no company tax identifier fails here: replacement gets no attachment list to iterate and a fresh name needs the identifier text.

**Conditions**

- For a fresh file prefix the company tax identifier with IT unless already present and generate an underscore-separated five-place series.
- The replacement path removes the first matching file and reuses its name stem and number when present.

**Steps**

1. For a fresh file prefix the company tax identifier with IT unless already present and generate an underscore-separated five-place series.
2. The replacement path removes the first matching file and reuses its name stem and number when present.
3. Render the prepared invoice and item metadata as XML, replace ampersands with their escaped representation and save a private file on the invoice.
4. Manual generation requests replacement and returns the file URL.

**Refused when**

- Manual generation requires permission on the named Sales Invoice. Deny a request without it.

**Porting notes**

- The preparation and tax summary steps are detailed in [E-ACC-SINV-722](/kb/rules/e-acc-sinv-6/#e-acc-sinv-722) through [E-ACC-SINV-724](/kb/rules/e-acc-sinv-6/#e-acc-sinv-724).

**Evidence** [hooks.py L473–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L476) `<module>`; [utils.py L345–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L345-L345) `sales_invoice_on_submit`; [utils.py L348–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L348-L375) `prepare_and_attach_invoice`; [utils.py L379–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L379-L384) `generate_single_invoice`; [utils.py L463–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L463-L474) `get_progressive_name_and_number`; [italy.js L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/regional/italy.js#L1-L23) `<module>`; [utils.py L406–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L406-L408) `<module>`; [utils.py L470–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L470-L470) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-708"></a>

### E-ACC-SINV-708 · Remove Italian electronic attachments

`automation` · trigger `on_cancel` · applies to Sales Invoice · confidence high

For nonopening invoices in Italy, Italia, Italian Republic or Repubblica Italiana remove every attached Sales Invoice file whose filename starts with the company tax identifier normalized to an IT prefix and ends in lowercase XML extension. Other attachments remain. The lookup does not restrict matches to private files.

**Conditions**

- The cancelled sale is not an opening and the company country is Italy, Italia, Italian Republic or Repubblica Italiana.

**Steps**

1. For nonopening invoices in Italy, Italia, Italian Republic or Repubblica Italiana remove every attached Sales Invoice file whose filename starts with the company tax identifier normalized to an IT prefix and ends in lowercase XML extension.
2. Other attachments remain.
3. The lookup does not restrict matches to private files.

**Edge cases**

- For an individual invoice missing a company tax identifier the lookup returns no iterable, although the cancellation loop expects one.

**Evidence** [hooks.py L477–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L477-L479) `<module>`; [utils.py L388–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L388-L398) `sales_invoice_on_cancel`; [utils.py L401–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L401-L402) `get_company_country`; [utils.py L405–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L405-L436) `get_e_invoice_attachments`; [sales_invoice.py L157–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L157-L157) `<module>`; [sales_invoice.py L193–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L193-L193) `<module>`

---

<a id="e-acc-sinv-709"></a>

### E-ACC-SINV-709 · Reject negative ordinary invoice totals

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For documents with a currency field calculate totals and advances and on save or submit validate applied pricing rules. On both sales and receipt invoices require a nonnegative base grand total unless the document is a return. The negative rate exception applies to orders and does not exempt a sale. Invoke return validation next.

**Conditions**

- On both sales and receipt invoices require a nonnegative base grand total unless the document is a return.

**Settings**

- Selling Settings `allow_negative_rates_for_items` does not lift this invoice restriction.

**Refused when**

- A negative base grand total on a nonreturn fails the minimum value requirement.

**Evidence** [sales_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L355-L355) `SalesInvoice.validate`; [pos_invoice.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L215-L215) `POSInvoice.validate`; [accounts_controller.py L295–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L295-L301) `AccountsController.is_negative_grand_total_allowed`; [accounts_controller.py L355–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L364) `AccountsController.validate`

**Tests cited** `TestSalesInvoice.test_sales_invoice_negative_grand_total_still_blocked_with_setting`

---

<a id="e-acc-sinv-710"></a>

### E-ACC-SINV-710 · Recalculate after automatic advance allocation

`automation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

In the currency validation path the automatic allocation pass applies to Sales Invoice when `allocate_advances_automatically` converts to true and `is_pos` converts to false. Clear prior advances, calculate totals, repopulate advances internally and calculate totals again if rows were added. In all other cases, including POS Invoice, calculate once without this automatic allocation pass.

**Conditions**

- In the currency validation path the automatic allocation pass applies to Sales Invoice when `allocate_advances_automatically` converts to true and `is_pos` converts to false.
- Clear prior advances, calculate totals, repopulate advances internally and calculate totals again if rows were added.
- In all other cases, including POS Invoice, calculate once without this automatic allocation pass.

**Steps**

1. In the currency validation path the automatic allocation pass applies to Sales Invoice when `allocate_advances_automatically` converts to true and `is_pos` converts to false.
2. Clear prior advances, calculate totals, repopulate advances internally and calculate totals again if rows were added.
3. In all other cases, including POS Invoice, calculate once without this automatic allocation pass.

**Evidence** [sales_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L355-L355) `SalesInvoice.validate`; [pos_invoice.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L215-L215) `POSInvoice.validate`; [accounts_controller.py L355–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L356) `AccountsController.validate`; [accounts_controller.py L1017–1027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1017-L1027) `AccountsController.calculate_taxes_and_totals_with_advances`; [accounts_controller.py L1029–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1029-L1034) `AccountsController.should_allocate_advances`; [accounts_controller.py L1036–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1036-L1039) `AccountsController.calculate_taxes_and_totals`

**Tests cited** `TestSalesInvoice.test_invoice_clerk_gets_advances_on_save_without_voucher_read`

---

<a id="e-acc-sinv-711"></a>

### E-ACC-SINV-711 · Protect the explicit advance lookup

`permission` · trigger `called-by:AccountsController.set_advances` · applies to Sales Invoice, POS Invoice · confidence high

The inherited advance request requires read access to both Payment Entry and Journal Entry unless permissions are explicitly bypassed. Automatic population while saving invokes the internal allocator directly, so it avoids that extra request guard.

**Conditions**

- The inherited advance request requires read access to both Payment Entry and Journal Entry unless permissions are explicitly bypassed.
- Automatic population while saving invokes the internal allocator directly, so it avoids that extra request guard.

**Refused when**

- Deny the explicit request if either voucher read right is absent and permission checks are active. Identify both required rights.

**Evidence** [sales_invoice.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L131-L133) `<module>`; [pos_invoice.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L36) `<module>`; [accounts_controller.py L1906–1921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1906-L1921) `AccountsController.set_advances`; [accounts_controller.py L1023–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1023-L1026) `AccountsController.calculate_taxes_and_totals_with_advances`

**Tests cited** `TestSalesInvoice.test_set_advances_needs_read_permission_on_advance_vouchers`, `TestSalesInvoice.test_invoice_clerk_gets_advances_on_save_without_voucher_read`

---

<a id="e-acc-sinv-712"></a>

### E-ACC-SINV-712 · Choose advance sources

`report` · trigger `called-by:AccountsController._set_advances` · applies to Sales Invoice, POS Invoice · confidence high

Clear the advance rows and stop on a return. For customer invoices validate the debtor account's company when supplied, then request customer credits using the document account, party account and distinct linked sales orders. Pass the separate advance account to the regional payment query when the party lookup yields exactly two accounts. Include unallocated entries unless restricted to allocated payments. Preserve journal results before payment results.

**Conditions**

- The internal allocator requests advance entries only for nonreturns.
- Company validation applies to a supplied debtor account. Unallocated entries are requested unless the restriction is enabled.

**Settings**

- The invoice `only_include_allocated_payments` switch excludes unallocated sources when enabled.

**Refused when**

- A populated debtor account that is not text or does not resolve to the invoice company blocks the lookup with account and company details.

**Evidence** [sales_invoice.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L131-L133) `<module>`; [pos_invoice.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L36) `<module>`; [accounts_controller.py L1923–1930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1930) `AccountsController._set_advances`; [accounts_controller.py L1965–1975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1965-L1975) `AccountsController.get_advance_entries`; [accounts_controller.py L1984–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1984-L2013) `AccountsController.get_advance_entries`; [accounts_controller.py L2015–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2015-L2034) `AccountsController.validate_party_account_company`

**Tests cited** `TestSalesInvoice.test_pulling_advance_based_on_debit_to`, `TestSalesInvoice.test_advances_come_only_from_the_invoice_company`

---

<a id="e-acc-sinv-713"></a>

### E-ACC-SINV-713 · Allocate advances in retrieval order

`calculation` · trigger `called-by:AccountsController._set_advances` · applies to Sales Invoice · confidence high

For a nonreturn use base rounded total or base grand total less base write-off if party currency equals company currency. Otherwise take the respective document values. For each result append the available and allocated amounts, reference type, name and detail, remarks, exchange rate and invoice posting date for the difference. Take the source account when supplied and let the destination account override it when present. Continue even after the amount is exhausted.

**Conditions**

- The invoice is not a return. Party currency equal to company currency selects the base obligation. Each supplied account is copied in source then destination order.

**Steps**

1. For a nonreturn use base rounded total or base grand total less base write-off if party currency equals company currency.
2. Otherwise take the respective document values.
3. For each result append the available and allocated amounts, reference type, name and detail, remarks, exchange rate and invoice posting date for the difference.
4. Take the source account when supplied and let the destination account override it when present.
5. Continue even after the amount is exhausted.

**Formula**

Allocate the lesser of the available amount and net obligation less accumulated allocations. Add each numeric allocation to the running total without a lower clamp.

**Evidence** [sales_invoice.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L131-L133) `<module>`; [accounts_controller.py L1923–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1954) `AccountsController._set_advances`; [accounts_controller.py L1956–1963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1956-L1963) `AccountsController.get_amount_to_allocate`

**Tests cited** `TestSalesInvoice.test_partial_allocation_on_advance_as_liability`, `TestSalesInvoice.test_invoice_clerk_gets_advances_on_save_without_voucher_read`

---

<a id="e-acc-sinv-714"></a>

### E-ACC-SINV-714 · Prune unused advances

`state` · trigger `validate` · applies to Sales Invoice · confidence high

During sales validation remove advance rows with zero, null or empty allocated amount from the document. Delete stored rows with this parent, the specified advance table field and exactly zero allocated amount. The database predicate does not explicitly include null or empty allocations.

**Steps**

1. During sales validation remove advance rows with zero, null or empty allocated amount from the document.
2. Delete stored rows with this parent, the specified advance table field and exactly zero allocated amount.
3. The database predicate does not explicitly include null or empty allocations.

**Evidence** [sales_invoice.py L371–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L371-L371) `SalesInvoice.validate`; [accounts_controller.py L1874–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1874-L1882) `AccountsController.clear_unallocated_advances`

---

<a id="e-acc-sinv-715"></a>

### E-ACC-SINV-715 · Order the shared totals passes

`automation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Skip empty item lists. Compute item values after exchange validation, verify item tax templates, update the tax map, initialize charges, extract exclusive rates, apply mapped discounts and calculate net, taxes, inclusive adjustment, totals and weight. For a discount field without a mapped discount, set and apply discount. For cash or nontrade discount on Grand Total, subtract both discount amounts from their respective totals, clear rounding adjustments and recompute rounding. If template validation requested recomputation and is still enabled, repeat with it suppressed. Then calculate shipping, total advances for Sales Invoice and Purchase Invoice (not POS Invoice) and the item tax breakdown when its field exists.

**Conditions**

- The item list is not empty.

**Evidence** [sales_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L355-L355) `SalesInvoice.validate`; [pos_invoice.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L215-L215) `POSInvoice.validate`; [accounts_controller.py L1036–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1036-L1039) `AccountsController.calculate_taxes_and_totals`; [taxes_and_totals.py L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L53-L71) `calculate_taxes_and_totals.calculate`; [taxes_and_totals.py L73–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L73-L86) `calculate_taxes_and_totals.calculate_discounted_totals`; [taxes_and_totals.py L88–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L88-L100) `calculate_taxes_and_totals._calculate`; [taxes_and_totals.py L65–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L65-L68) `calculate_taxes_and_totals.calculate`

**Tests cited** `TestSalesInvoice.test_sales_invoice_discount_amount`

---

<a id="e-acc-sinv-716"></a>

### E-ACC-SINV-716 · Cap advances in the party currency

`calculation` · trigger `called-by:calculate_total_advance` · applies to Sales Invoice · confidence high

On an uncancelled invoice round each allocated amount at its own precision before summing and round the sum at total advance precision. Clear previous automatic write-off before testing the limit. Choose nonzero rounded total or grand total. If party and invoice currencies match subtract write-off at grand total precision. Otherwise convert that chosen total and write-off separately at their base field precisions before subtracting. After the check calculate outstanding then automatic write-off.

**Conditions**

- The Sales Invoice has not been cancelled. A prior automatic write-off is cleared before comparison.
- The upper limit applies only to a nonnegative net invoice value.

**Steps**

1. On an uncancelled invoice round each allocated amount at its own precision before summing and round the sum at total advance precision.
2. Clear previous automatic write-off before testing the limit.
3. Choose nonzero rounded total or grand total.
4. If party and invoice currencies match subtract write-off at grand total precision.
5. Otherwise convert that chosen total and write-off separately at their base field precisions before subtracting.
6. After the check calculate outstanding then automatic write-off.

**Refused when**

- If the ceiling is nonnegative and the rounded advance exceeds it, refuse with the maximum and the account currency.

**Formula**

The advance ceiling equals the selected invoice value less write-off in the party currency.

**Evidence** [sales_invoice.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L131-L133) `<module>`; [taxes_and_totals.py L67–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L67-L68) `calculate_taxes_and_totals.calculate`; [taxes_and_totals.py L1202–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1202-L1239) `calculate_taxes_and_totals.calculate_total_advance`

**Tests cited** `TestSalesInvoice.test_invoice_clerk_gets_advances_on_save_without_voucher_read`

---

<a id="e-acc-sinv-717"></a>

### E-ACC-SINV-717 · Calculate tender totals in the shared totals pass

`calculation` · trigger `called-by:calculate_outstanding_amount` · applies to Sales Invoice · confidence high

Start both paid totals at zero. When payments are included, normalize each payment amount and multiply it by the numeric conversion rate without rounding the product before addition. Otherwise clear the payment table only for nonreturns. If redeeming a nonzero loyalty amount, add it to the base total and divide by conversion rate for the document addition. Round the final totals at their respective paid precisions. The payment row retains the normalized document amount and unrounded converted product.

**Conditions**

- When payments are included, normalize each payment amount and multiply it by the numeric conversion rate without rounding the product before addition.
- Otherwise clear the payment table only for nonreturns.
- If redeeming a nonzero loyalty amount, add it to the base total and divide by conversion rate for the document addition.

**Steps**

1. Start both paid totals at zero.
2. When payments are included, normalize each payment amount and multiply it by the numeric conversion rate without rounding the product before addition.
3. Otherwise clear the payment table only for nonreturns.
4. If redeeming a nonzero loyalty amount, add it to the base total and divide by conversion rate for the document addition.
5. Round the final totals at their respective paid precisions.

**Edge cases**

- The separate invoice setter in [E-ACC-SINV-219](/kb/rules/e-acc-sinv-2/#e-acc-sinv-219) rounds each base row before summing.

**Formula**

Base paid equals the rounded sum of unrounded converted payments and eligible loyalty value. Document paid equals the rounded sum of entered payments and eligible loyalty value divided by the rate.

**Evidence** [sales_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L355-L355) `SalesInvoice.validate`; [taxes_and_totals.py L1252–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1257) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1333–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1333-L1350) `calculate_taxes_and_totals.calculate_paid_amount`

**Tests cited** `TestSalesInvoice.test_auto_write_off_amount`

---

<a id="e-acc-sinv-718"></a>

### E-ACC-SINV-718 · Calculate sales outstanding after settlement

`calculation` · trigger `called-by:calculate_outstanding_amount` · applies to Sales Invoice · confidence high

After calculating paid totals, set outstanding to zero for internal transfers or linked non-POS returns that do not update their own outstanding. Otherwise use nonzero rounded total or grand total in document currency when party and invoice currencies match, or its base counterpart rounded to base grand precision otherwise. Deduct advances and corresponding write-off and round at the chosen grand total precision. For unconsolidated POS returns adjust refund tenders and recalculate paid. For nonreturns calculate change. Deduct paid and add change in the same currency, using zero change on returns. After the early exits round grand total, advances and write-off in place and convert write-off into base. After any refund recalculation round paid amount in place and round the final signed balance at outstanding precision.

**Conditions**

- After calculating paid totals, set outstanding to zero for internal transfers or linked non-POS returns that do not update their own outstanding.
- Otherwise use nonzero rounded total or grand total in document currency when party and invoice currencies match, or its base counterpart rounded to base grand precision otherwise.
- Recalculate refund tenders only on POS returns without the runtime consolidation flag. Calculate change only on nonreturns.

**Steps**

1. After calculating paid totals, set outstanding to zero for internal transfers or linked non-POS returns that do not update their own outstanding.
2. Otherwise use nonzero rounded total or grand total in document currency when party and invoice currencies match, or its base counterpart rounded to base grand precision otherwise.
3. Deduct advances and corresponding write-off and round at the chosen grand total precision.
4. For unconsolidated POS returns adjust refund tenders and recalculate paid.
5. For nonreturns calculate change.
6. Deduct paid and add change in the same currency, using zero change on returns.

**Formula**

Outstanding equals the rounded net obligation less paid plus change, with the result rounded at outstanding precision. No positive floor applies.

**Evidence** [sales_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L355-L355) `SalesInvoice.validate`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`; [taxes_and_totals.py L1252–1319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1252-L1319) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1269–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1269-L1272) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1298–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1298-L1320) `calculate_taxes_and_totals.calculate_outstanding_amount`

**Tests cited** `TestSalesInvoice.test_auto_write_off_amount`, `TestSalesInvoice.test_partial_allocation_on_advance_as_liability`, `TestSalesInvoice.test_pos_returns_without_update_outstanding_for_self`

---

<a id="e-acc-sinv-719"></a>

### E-ACC-SINV-719 · Keep or recompute cash change

`calculation` · trigger `called-by:calculate_change_amount` · applies to Sales Invoice · confidence high

Change calculation first looks at the runtime flag `keep_change_amount`: when it is set and at least one payment row is of type Cash, the stored change amounts are left as they are. Otherwise both change amounts are reset to zero, and new change is computed only for a Sales Invoice that is not a return, has a Cash row and whose paid amount is greater than the rounded total, or the grand total when the rounded total is zero. Without a Cash row there is no change even on overpayment.

**Conditions**

- The outstanding calculation calls this step only for a Sales Invoice that is not a return.

**Steps**

1. If `keep_change_amount` is set and there is a Cash row, stop and keep the stored values.
2. Set `change_amount` and `base_change_amount` to zero.
3. If all the conditions for new change hold, set change to paid amount less the total at change precision, and base change to base paid amount less the base total at base change precision.

**Edge cases**

- The outstanding calculation calls this step only for a Sales Invoice that is not a return.

**Formula**

Document change equals paid less selected document total at change precision. Base change equals base paid less selected base total at base change precision.

**Evidence** [pos_invoice_merge_log.py L336–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L336-L349) `POSInvoiceMergeLog.merge_pos_invoice_into`; [taxes_and_totals.py L1302–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1302-L1308) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1352–1373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1352-L1373) `calculate_taxes_and_totals.calculate_change_amount`

**Tests cited** `TestPOSInvoiceMergeLog.test_change_on_one_sale_is_not_netted_against_another_sale`, `TestPOSInvoiceMergeLog.test_change_from_collected_outstanding_is_kept_on_consolidation`, `TestSalesInvoice.test_pos_change_amount`

---

<a id="e-acc-sinv-720"></a>

### E-ACC-SINV-720 · Enable small consolidated write-offs

`calculation` · trigger `called-by:calculate_outstanding_amount, called-by:calculate_write_off_amount` · applies to Sales Invoice · confidence high

After summing receipt write-offs and change, set the change preservation flag and clear inherited automatic write-off. The change calculation honors that flag only with a cash row. Customer Group merging clears the profile. Internal transfers zero outstanding and exit before the limit test. During outstanding calculation for a consolidated POS Sales Invoice with profile, set automatic write-off if a nonzero profile limit covers the absolute residual inclusively. Otherwise leave the flag alone. The subsequent write-off pass, when flagged, replaces the amount with signed outstanding at write-off precision, converts at the invoice rate with base write-off precision and recalculates outstanding.

**Conditions**

- Merge resets automatic write-off regardless of the last receipt.
- The limit test requires a consolidated POS Sales Invoice with a profile and no internal transfer.
- A truthy limit must cover the absolute residual. The later calculation requires the automatic flag.

**Settings**

- POS Profile `write_off_limit` sets the inclusive residual threshold.

**Edge cases**

- The write-off pass replaces the write-off with only the remaining outstanding amount, so write-offs summed from the receipts reappear as outstanding within that pass.
- The next totals calculation of the same document, finding the flag set, first resets the write-off to zero, so the whole gap (total less payments and change, including the summed receipt write-offs) is then written off.
- A residual of exactly zero also satisfies the limit and sets the flag. The limit test never clears a flag.
- With no write-off limit on the profile the flag stays off and the summed receipt write-offs are kept.

**Formula**

Base write-off equals rounded write-off times conversion rate rounded at base write-off precision.

**Evidence** [pos_invoice_merge_log.py L346–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L346-L349) `POSInvoiceMergeLog.merge_pos_invoice_into`; [sales_invoice.py L293–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L293-L295) `<module>`; [taxes_and_totals.py L1321–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1321-L1331) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1375–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1375-L1385) `calculate_taxes_and_totals.calculate_write_off_amount`; [pos_invoice_merge_log.py L332–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L332-L345) `POSInvoiceMergeLog.merge_pos_invoice_into`; [pos_invoice_merge_log.py L391–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L391-L393) `POSInvoiceMergeLog.merge_pos_invoice_into`; [taxes_and_totals.py L1238–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1238-L1239) `calculate_taxes_and_totals.calculate_total_advance`; [taxes_and_totals.py L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1241-L1250) `calculate_taxes_and_totals.is_internal_invoice`; [taxes_and_totals.py L1253–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1253-L1267) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1352–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1352-L1357) `calculate_taxes_and_totals.calculate_change_amount`; [taxes_and_totals.py L1212–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1212-L1213) `calculate_taxes_and_totals.calculate_total_advance`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_keeps_pos_invoice_write_off`, `TestPOSInvoiceMergeLog.test_write_off_flag_of_last_pos_invoice_does_not_write_off_other_sales`, `TestSalesInvoice.test_auto_write_off_amount`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-acc-sinv-721"></a>

### E-ACC-SINV-721 · Resize a partial checkout refund

`calculation` · trigger `called-by:set_total_amount_to_default_mop` · applies to Sales Invoice · confidence high

On a POS Sales Invoice return outside runtime consolidation, convert advances to invoice currency by dividing by the conversion rate when party currency differs. At grand total precision compute the selected rounded or fallback grand total less converted advances and write-off. Subtract summed tenders and round the gap at that precision. Only for a positive gap, replace the sole nonzero tender amount with the obligation on a linked return. Otherwise for a positive gap and an available default profile method replace the entire table with that default mode and obligation. Without a default leave it unchanged.

**Conditions**

- The sale includes POS payments, is a return and lacks the runtime consolidation flag.
- A positive rounded gap is required. A linked return with exactly one nonzero tender uses that tender. The fallback requires a default mode.

**Steps**

1. On a POS Sales Invoice return outside runtime consolidation, convert advances to invoice currency by dividing by the conversion rate when party currency differs.
2. At grand total precision compute the selected rounded or fallback grand total less converted advances and write-off.
3. Subtract summed tenders and round the gap at that precision.
4. Only for a positive gap, replace the sole nonzero tender amount with the obligation on a linked return.
5. Otherwise for a positive gap and an available default profile method replace the entire table with that default mode and obligation.
6. Without a default leave it unchanged.

**Formula**

The refund gap is rounded signed obligation less the sum of tender amounts, rounded at grand total precision.

**Evidence** [sales_invoice.py L355–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L355-L355) `SalesInvoice.validate`; [taxes_and_totals.py L1290–1297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1290-L1297) `calculate_taxes_and_totals.calculate_outstanding_amount`; [taxes_and_totals.py L1390–1428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1390-L1428) `calculate_taxes_and_totals.set_total_amount_to_default_mop`

**Tests cited** `TestSalesInvoice.test_pos_returns_with_repayment`, `TestSalesInvoice.test_partial_pos_return_refunds_total`, `TestSalesInvoice.test_pos_returns_with_party_account_currency`

---

<a id="e-acc-sinv-722"></a>

### E-ACC-SINV-722 · Prepare Italian invoice identity

`defaulting` · trigger `client, called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

On submitted form refresh offer generation. The action calls the permission-checked endpoint, which prepares and attaches private XML. During preparation set progressive and unamended numbers, load company and customer with addresses and optional shipping, preserve an existing type or default linked returns to TD04 with original unamended number and others to TD01. Remove the last hyphen segment only with both attributes and a truthy amendment link. Use FPA12 for public administration and FPR12 otherwise. The successful callback always reloads the form. Only the download depends on a returned URL.

**Conditions**

- The client offers manual generation on submitted Sales Invoices. The endpoint checks named invoice access.
- Only a returned URL initiates download. Only a missing document type triggers default selection.

**Refused when**

- An inaccessible Sales Invoice prevents manual generation.

**Evidence** [italy.js L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/regional/italy.js#L1-L23) `<module>`; [utils.py L49–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L49-L80) `prepare_invoice`; [utils.py L451–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L451-L460) `get_unamended_name`; [utils.py L348–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L348-L375) `prepare_and_attach_invoice`; [utils.py L378–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L378-L384) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-723"></a>

### E-ACC-SINV-723 · Summarize Italian VAT by rate

`calculation` · trigger `called-by:prepare_invoice` · applies to Sales Invoice · confidence high

Start with invoice items and group item tax details by tax row. Skip Actual charges in the VAT summary. For each remaining tax accumulate its detail amounts and taxable amounts by rate converted to text. If the entire summary is still empty after the row, accumulate the tax total as taxable at zero rate with zero tax. Keep the exemption reason and law for the zero decimal rate key and copy its reason to items with both rate and amount zero. Take the first Actual charge of 2.0 as stamp duty and keep the first populated date for each populated customer order number.

**Conditions**

- Skip Actual charges in the VAT summary.
- For each remaining tax accumulate its detail amounts and taxable amounts by rate converted to text.
- If the entire summary is still empty after the row, accumulate the tax total as taxable at zero rate with zero tax.
- Take the first Actual charge of 2.0 as stamp duty and keep the first populated date for each populated customer order number.

**Steps**

1. Start with invoice items and group item tax details by tax row.
2. Skip Actual charges in the VAT summary.
3. For each remaining tax accumulate its detail amounts and taxable amounts by rate converted to text.
4. If the entire summary is still empty after the row, accumulate the tax total as taxable at zero rate with zero tax.
5. Keep the exemption reason and law for the zero decimal rate key and copy its reason to items with both rate and amount zero.
6. Take the first Actual charge of 2.0 as stamp duty and keep the first populated date for each populated customer order number.

**Formula**

Each rate accumulates tax and taxable amounts separately with no explicit rounding.

**Evidence** [italy.js L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/regional/italy.js#L1-L23) `<module>`; [utils.py L82–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L82-L104) `prepare_invoice`; [utils.py L144–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L144-L172) `get_invoice_summary`; [utils.py L175–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L175-L192) `update_summary_details`

---

<a id="e-acc-sinv-724"></a>

### E-ACC-SINV-724 · Represent dependent Italian taxes as charge items

`calculation` · trigger `called-by:get_invoice_summary` · applies to Sales Invoice · confidence high

For tax on the previous row's total or amount find the first reference with index equal to the numeric row identifier or zero when absent. If found, append an item numbered after the current list using the reference description for code, name and description. Use one unit in the default stock unit and the reference tax amount as rate, amount, net and taxable basis. Record the dependent rate by account and add this charge to the summary before processing any item tax details. Without a matching reference skip the extra charge.

**Conditions**

- For tax on the previous row's total or amount find the first reference with index equal to the numeric row identifier or zero when absent.
- If found, append an item numbered after the current list using the reference description for code, name and description.
- Record the dependent rate by account and add this charge to the summary before processing any item tax details.
- Without a matching reference skip the extra charge.

**Steps**

1. For tax on the previous row's total or amount find the first reference with index equal to the numeric row identifier or zero when absent.
2. If found, append an item numbered after the current list using the reference description for code, name and description.
3. Use one unit in the default stock unit and the reference tax amount as rate, amount, net and taxable basis.
4. Record the dependent rate by account and add this charge to the summary before processing any item tax details.
5. Without a matching reference skip the extra charge.

**Formula**

Tax on the extra item equals reference tax amount times dependent percentage divided by 100.

**Evidence** [italy.js L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/regional/italy.js#L1-L23) `<module>`; [utils.py L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L159-L166) `get_invoice_summary`; [utils.py L195–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L195-L217) `append_row_as_charges`

---

<a id="e-acc-sinv-728"></a>

### E-ACC-SINV-728 · Numeric conversion and rounding for invoices and tills

`calculation` · trigger `called-by:flt, called-by:cint` · applies to Sales Invoice, POS Invoice, POS Opening Entry, POS Closing Entry, POS Invoice Merge Log · confidence high

Numeric conversion by `flt` strips commas from text and treats missing or unconvertible inputs as zero. Without precision it does not round. Integer conversion by `cint` tries direct truncation then truncation through a floating value, using the supplied default or zero on failure. With precision the numeric helper uses the explicit method, then System Settings, then legacy banker’s rounding.

**Settings**

- System Settings `rounding_method` defaults to legacy banker’s rounding.

**Refused when**

- An unknown method raises a rounding configuration error even inside numeric conversion.

**Evidence** [pos_opening_entry.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L97-L100) `POSOpeningEntry.validate_balance_details`; [pos_invoice_merge_log.py L355–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L355-L357) `POSInvoiceMergeLog.merge_pos_invoice_into`; [taxes_and_totals.py L1375–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1375-L1385) `calculate_taxes_and_totals.calculate_write_off_amount`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [system_settings.json L575–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L575-L580) `<module>`

---

<a id="e-acc-sinv-729"></a>

### E-ACC-SINV-729 · Resolve precision ties

`calculation` · trigger `called-by:rounded` · applies to Sales Invoice, POS Invoice, POS Opening Entry, POS Closing Entry, POS Invoice Merge Log · confidence high

For legacy banker’s rounding, scale by ten to the integer precision, round to eight decimal places and then to the nearest integer. Exact halves go to even at zero precision and toward positive infinity otherwise. For modern banker’s rounding scale the magnitude, round to twelve places and use even ties within a strict tolerance of two raised to the binary logarithm of the scaled value less fifty-two, provided that tolerance is below half. Otherwise round to nearest with even ties. Undo the scale and restore the sign for the magnitude method. Commercial rounding nudges the value one floating-point spacing away from zero before nearest rounding, except that finite values with spacing at least a quarter step use exact decimal half-away rounding instead.

**Conditions**

- The numeric conversion has a precision and a recognized method.

**Edge cases**

- Zero remains zero, including a magnitude that becomes zero on initial rounding.

**Formula**

The scale is ten raised to the precision. The rounding step is its reciprocal.

**Evidence** [sales_invoice.py L293–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L293-L295) `SalesInvoice`; [taxes_and_totals.py L1375–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1375-L1385) `calculate_taxes_and_totals.calculate_write_off_amount`; [data.py L1242–1256](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1256) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1315](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1315) `_round_away_from_zero`; [data.py L1317–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1317-L1337) `_bankers_rounding`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-730"></a>

### E-ACC-SINV-730 · Normalize selected receipts in place

`integration` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.make_merge_log` · applies to POS Invoice · confidence high

For each selected receipt write its name back as text before checking access. Preserve text, turn null into empty text, decode bytes as UTF-8 and stringify other values. A caller passing a list observes the mutation even if the permission check fails. For JSON text only the decoded list changes. An empty selection is refused before any receipt is processed.

**Conditions**

- The selection is nonempty.

**Refused when**

- A blank converted name or denied document read stops processing.
- An empty selection is refused and the user is told to select at least one invoice.

**Evidence** [pos_invoice.py L1139–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1139-L1143) `make_merge_log`; [pos_invoice.py L1148–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1148-L1153) `make_merge_log`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `cstr`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`; [pos_invoice.py L1145–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1145-L1146) `make_merge_log`

**Tests cited** `TestPOSInvoice.test_make_merge_log_respects_customer_user_permission`

---

<a id="e-acc-sinv-731"></a>

### E-ACC-SINV-731 · Select receipt history by status

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_past_order_list` · applies to POS Invoice · confidence high

Apply the same POS Invoice status restriction to the customer and invoice name searches or the sole unsearched list before limiting each query. Match the requested status exactly except that Partly Paid also admits Overdue and Unpaid. Only the name search adds a name substring restriction.

**Conditions**

- A status is supplied.
- A nonempty search term selects the two-query path.

**Evidence** [point_of_sale.py L411–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L411-L436) `get_past_order_list`; [point_of_sale.py L459–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L459-L466) `get_past_order_list`; [point_of_sale.py L590–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L590-L599) `get_invoice_filters`

---

<a id="e-acc-sinv-732"></a>

### E-ACC-SINV-732 · Select direct sales history by closing and state

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_past_order_list` · applies to Sales Invoice · confidence high

For each Sales Invoice query require checkout origin and a false consolidation flag. Require a closing link for Consolidated and an absent link for every other choice. Draft selects draft documents. Partly Paid selects Partly Paid, Overdue or Unpaid without a document-state test. Other choices require submission and only Paid and Return add a return flag restriction, respectively false and true. Apply these filters before each limit, including both search paths.

**Conditions**

- A status is supplied.
- A nonempty search term selects the customer and name queries.

**Edge cases**

- For statuses other than Draft, Partly Paid and Consolidated no restriction on the `status` field is applied, only submission and, for Paid and Return, the return flag.

**Evidence** [point_of_sale.py L411–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L411-L415) `get_past_order_list`; [point_of_sale.py L438–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L438-L456) `get_past_order_list`; [point_of_sale.py L459–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L459-L474) `get_past_order_list`; [point_of_sale.py L590–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L590-L594) `get_invoice_filters`; [point_of_sale.py L601–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L601-L620) `get_invoice_filters`

---

<a id="e-acc-sinv-733"></a>

### E-ACC-SINV-733 · Resolve general conversion to stock units

`calculation` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_items` · applies to Point of Sale · confidence high

For equal units use one. Otherwise prefer a positive direct factor and then the reciprocal of a positive reverse factor. Failing those, look for two positive factors in the same category with a common source, then with a common target. For either pair take the first ordered by both record names. Round reciprocal and paired results at conversion value precision. A missing conversion leaves the catalogue fallback of one.

**Conditions**

- The item and template query returned no conversion row.

**Formula**

For a shared source divide its factor to stock by its factor to the selected unit. For a shared target divide the selected unit factor by the stock unit factor.

**Evidence** [point_of_sale.py L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L276-L282) `get_items`; [get_item_details.py L1905–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1905-L1915) `get_conversion_factor`; [item.py L1772–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1839) `get_uom_conv_factor`

---

<a id="e-acc-sinv-734"></a>

### E-ACC-SINV-734 · Search eligible link items

`permission` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.item_query` · applies to POS Invoice · confidence high

Query enabled, noncancelled items without variants whose end of life is absent, the zero date or later than today. Match a substring in metadata search fields, the requested field or name, code, group, item name or barcode, adding a description search below an estimated 50000 items. Apply caller filters, permission matches, company restrictions and party allowances with customer preferred over supplier. Restrict to search candidates when supplied and return immediately on an empty candidate set. Rank by first match position in identifier then item name after stripping percent signs from the ranking text, using 99999 for misses, then descending index, identifier and item name. Apply offset and length and return names with extra metadata columns, truncating a selected description past 40 characters with an ellipsis.

**Conditions**

- The profile restriction has been resolved or omitted.

**Open questions**

- Which candidate index and party-specific restrictions are available on the target installation?

**Evidence** [pos_invoice.py L1191–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1191-L1198) `<module>`; [queries.py L241–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L241-L358) `item_query`; [queries.py L361–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L361-L369) `get_allowed_items_cond`

---

<a id="e-acc-sinv-735"></a>

### E-ACC-SINV-735 · Preserve repeat payment references

`validation` · trigger `on_cancel` · applies to Sales Invoice · confidence high

When Accounts Settings `unlink_payment_on_cancellation_of_invoice` is on, cancellation looks for submitted Payment Entries that have a negative allocation against one invoice: the original invoice (`return_against`) when the document being cancelled is a linked return, otherwise the document itself. Every such payment that has more than one reference row is listed and the cancellation is refused. One result is processed per matching reference row, without sorting or deduplication, so a payment can appear more than once in the refusal. A matching payment with a single reference does not block.

**Conditions**

- Automatic payment unlinking is enabled.
- Only negative allocations on submitted payments trigger inspection.

**Refused when**

- Any such payment blocks cancellation and the user must cancel and amend the listed payments to release the allocation.

**Evidence** [sales_invoice.py L733–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L733-L733) `SalesInvoice.on_cancel`; [sales_invoice.py L3910–3951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3910-L3951) `check_if_return_invoice_linked_with_payment_entry`

---

<a id="e-acc-sinv-736"></a>

### E-ACC-SINV-736 · Deferred service stop dates

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

When any line defers revenue, read stored item stop dates by invoice parent and row name. Only deferred rows with a stop date need the inclusive start and end checks. A previously populated stop date cannot change to a different date. Clearing it bypasses this comparison.

**Conditions**

- At least one deferred revenue row exists. Bounds require a supplied stop date. The change check also requires a previous date.

**Refused when**

- An early stop must move to or after service start.
- A late stop must move to or before service end.
- Changing a populated stop to another date is refused by row.

**Evidence** [sales_invoice.py L400–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L400-L404) `SalesInvoice.validate`; [deferred_revenue.py L31–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L31-L60) `validate_service_stop_date`

**Tests cited** `TestSalesInvoice.test_deferred_revenue_with_service_stop_date_in_processed_period`

---

<a id="e-acc-sinv-737"></a>

### E-ACC-SINV-737 · Whole-unit checks across invoice children

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Check the stock unit with stock quantity first and the transaction unit with quantity second. Resolve disabled units from distinct nonblank child units, then cache the subset requiring whole quantities. For those units only, skip false quantities and round each other quantity at its own field precision before comparing it to its integer truncation.

**Conditions**

- Validate enabled units on both passes. Check integrality only for truthy quantities in whole-number units.

**Refused when**

- Disabled units are listed and block validation.
- A remaining fraction identifies the row, quantity and unit requiring whole numbers.

**Evidence** [pos_invoice.py L220–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L220-L221) `POSInvoice.validate`; [sales_invoice.py L367–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L367-L368) `SalesInvoice.validate`; [transaction_base.py L52–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L52-L53) `TransactionBase.validate_uom_is_integer`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L825–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L842) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

---

<a id="e-acc-sinv-738"></a>

### E-ACC-SINV-738 · Propagate changed warehouse defaults

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

Process source then target. A changed nonempty header on an existing document propagates to surviving saved rows only when no surviving row changed that warehouse. Include packed rows for source only and skip supplier-delivered rows when assigning source. Recheck write permission after propagation. Independently clear the header when regular items have more than one distinct corresponding value, including blanks and excluding supplier-delivered rows from source comparisons.

**Conditions**

- Copy only from a populated changed default with a previous document and unchanged saved row values.
- Clear mixed defaults regardless of whether copying ran.

**Refused when**

- A failed permission recheck prevents the warehouse change.

**Evidence** [sales_invoice.py L449–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L449-L450) `SalesInvoice.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L277–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L277-L300) `TransactionBase`

---

<a id="e-acc-sinv-739"></a>

### E-ACC-SINV-739 · Aggregate delivery amounts before overbilling checks

`calculation` · trigger `validate` · applies to Sales Invoice · confidence high

Collect delivery detail keys. For each, round the referenced amount and each current amount at invoice item amount precision. Skip a zero reference, warning only for a nonzero current amount. Add the grouped submitted amount from other invoice children with that detail once, rounded after summation. This lookup applies no return billing flag filter.

**Conditions**

- The invoice has linked delivery details. Only a nonzero rounded reference enters the comparison.

**Formula**

Billed amount equals the sum of individually rounded current rows plus the rounded prior sum.

**Evidence** [sales_invoice.py L417–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L417-L420) `SalesInvoice.validate`; [accounts_controller.py L2666–2674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2666-L2674) `AccountsController.get_billing_reference_details`; [accounts_controller.py L2676–2727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2676-L2727) `AccountsController.get_reference_wise_billed_amt`; [accounts_controller.py L2729–2754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2754) `AccountsController.get_already_billed_amount`

**Tests cited** `TestSalesInvoice.test_over_billing_case_against_delivery_note`

---

<a id="e-acc-sinv-740"></a>

### E-ACC-SINV-740 · Apply overbilling allowance to each delivery detail

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Use the item overbilling percentage or, when false, the Accounts Settings allowance. Compare billed amount with the unrounded allowed limit, taking absolute values first only when both are negative. Without the override role reject each excess strictly greater than one item amount precision unit. With the role allow all rows and alert only if the sum of signed excesses exceeds 0.1. The rejected-quantity exception is confined to Purchase Invoice.

**Conditions**

- There are nonzero delivery references to check. The configured override role changes refusal to conditional notification.

**Settings**

- Accounts Settings `over_billing_allowance` supplies the fallback and `role_allowed_to_over_bill` permits excess.

**Refused when**

- Excessive rows are reported together with item, row numbers and the limit in invoice currency at item amount precision.

**Formula**

Allowed amount equals reference amount times the sum of 100 and the allowance percentage divided by 100.

**Evidence** [sales_invoice.py L417–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L417-L420) `SalesInvoice.validate`; [accounts_controller.py L2605–2652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2605-L2652) `AccountsController.validate_multiple_billing`; [accounts_controller.py L2654–2664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2654-L2664) `AccountsController.is_rejected_qty_billed_by_amount`; [accounts_controller.py L2755–2778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2755-L2778) `AccountsController.throw_overbill_exception`; [status_updater.py L901–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L967) `get_allowance_for`

**Tests cited** `TestSalesInvoice.test_over_billing_case_against_delivery_note`

---

<a id="e-acc-sinv-741"></a>

### E-ACC-SINV-741 · Recheck credit against returned deliveries

`automation` · trigger `before_submit` · applies to Sales Invoice · confidence high

Before submitting a return take negative-quantity invoice rows linked to delivery details. Find referenced return notes with a populated original and read their rows in index order. Sum absolute requested stock quantities by detail and remember the first invoice row. Check specifically linked rows before unlinked rows, consuming available billed stock from their original detail or from same-item original rows in index order. Stop if requested less available credit rounds positive at invoice item stock precision.

**Conditions**

- Only returns with negative linked rows and return deliveries referencing originals reach allocation.

**Refused when**

- Excess credit identifies the first requesting row, remaining rounded stock quantity, item and both deliveries.

**Formula**

Cap demand at the smaller of requested stock and the nonnegative remainder of absolute returned stock less settled units times factor and previously credited stock. Use quantity times factor when stock quantity is false and one when the factor is false.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L814–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L814-L877) `validate_credit_of_returns`; [delivery_note.py L752–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L768) `get_creditable_quantities`; [delivery_note.py L793–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L793-L811) `get_creditable_quantities`; [delivery_note.py L879–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L879-L886) `take_credit`

---

<a id="e-acc-sinv-742"></a>

### E-ACC-SINV-742 · Compute originally billed delivery stock

`calculation` · trigger `before_submit` · applies to Sales Invoice · confidence high

Group submitted invoice child stock and amount by original detail, including returns only when updating delivery billing. Divide direct stock by the delivery factor or one. At zero rate use this direct quantity when invoiced, otherwise the original quantity. Otherwise subtract direct amount from stored billed amount with a zero floor. If the positive delivery amount still to cover is within that order contribution, take the greater of original and direct quantity. In other cases add the order contribution divided by rate rounded to six places to direct quantity.

**Conditions**

- A return credit is being checked and original delivery rows exist.

**Formula**

Multiply the resulting delivery quantity by its conversion factor or one to obtain billed stock.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L752–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L766) `get_creditable_quantities`; [delivery_note.py L905–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L905-L949) `get_billed_stock_qty`

---

<a id="e-acc-sinv-743"></a>

### E-ACC-SINV-743 · Deduct earlier delivery credits

`calculation` · trigger `before_submit` · applies to Sales Invoice · confidence high

Find negative submitted invoice lines against submitted return notes, taking the union of matches by original detail and original delivery. Group by original delivery, return row, original detail and item and take the absolute stock sum. Consume nonnegative billed availability first for explicitly linked details, then for unlinked credits against matching items on the same original delivery in row order. Independently compute credited stock per return detail as the absolute signed sum over all submitted invoice children tied to it.

**Conditions**

- Original delivery rows exist for the return credit.

**Formula**

At each source deduct at most its nonnegative remaining stock and at most residual demand.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L752–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L768) `get_creditable_quantities`; [delivery_note.py L879–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L879-L886) `take_credit`; [delivery_note.py L889–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L889-L903) `apply_earlier_credits`; [delivery_note.py L951–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L951-L976) `get_earlier_credits`; [delivery_note.py L1161–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1161-L1174) `get_credited_stock_qty`

---

<a id="e-acc-sinv-744"></a>

### E-ACC-SINV-744 · Allocate quantities already deducted from deliveries

`calculation` · trigger `before_submit` · applies to Sales Invoice · confidence high

For submitted returns with original detail links, process by posting date, time and note name. Convert absolute quantities and previously credited stock into original units, flooring each remaining return at zero. At delivery quantity precision round the sum per original and the original quantity less net invoiced quantity. For invoice-linked originals use linked invoice credits divided by original factor at that precision. Otherwise only when returns cover the uninvoiced amount take the nonnegative lesser amount, reduce by overbilled order quantity and floor at zero. Allocate earliest first up to each remaining quantity, then divide by the unit ratio and round at delivery quantity precision. The net invoiced quantity is the submitted invoice stock quantity linked to the delivery row (credits count only when they update delivery billing) divided by the row conversion factor. For rows made from a Sales Order it is replaced by the first-in first-out distribution, which also shares quantity billed directly against the order over the earliest deliveries with quantity still to bill.

**Conditions**

- Submitted return deliveries reference original delivery details.

**Formula**

Unit ratio equals return factor divided by original factor with each false factor replaced by one.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L764–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L764-L767) `get_creditable_quantities`; [delivery_note.py L979–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L979-L1058) `get_settled_return_qty`; [delivery_note.py L1408–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1408-L1426) `get_invoiced_qty_against_dn`; [delivery_note.py L1429–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1429-L1464) `get_invoiced_qty_based_on_so`; [delivery_note.py L1015–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1015-L1019) `get_settled_return_qty`

---

<a id="e-acc-sinv-745"></a>

### E-ACC-SINV-745 · Refresh intercompany address fields

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

An address is carried to the intercompany target only when the source field is populated and that Address has a dynamic link to the required party. On a purchase target: the source `company_address` (linked to the supplier) becomes `supplier_address`; `dispatch_address_name`, `shipping_address_name` and `customer_address` (each linked to the target company) become `dispatch_address`, `shipping_address` and `billing_address`. On a sales target: the source `supplier_address` (linked to the target company) becomes `company_address`; the source `shipping_address` (linked to the customer) becomes both `shipping_address_name` and `customer_address`, each checked separately. Each accepted assignment sets the target link, overwrites every returned fetched field and renders the address into its display field. A failed check leaves that target field untouched. See [E-ACC-SINV-340](/kb/rules/e-acc-sinv-3/#e-acc-sinv-340) and [E-ACC-SINV-341](/kb/rules/e-acc-sinv-3/#e-acc-sinv-341).

**Conditions**

- The source address field is populated.
- The Address dynamic link matches the required party type and name.

**Evidence** [sales_invoice.py L3283–3294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3283-L3294) `make_inter_company_transaction.update_details`; [sales_invoice.py L3306–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3306-L3334) `make_inter_company_transaction.update_details`; [sales_invoice.py L3351–3366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3351-L3366) `make_inter_company_transaction.update_details`; [sales_invoice.py L3692–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3692-L3699) `update_address`

**Tests cited** `TestSalesInvoice.test_validate_inter_company_transaction_address_links`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-sinv-746"></a>

### E-ACC-SINV-746 · Replace taxes after intercompany address mapping

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

For a purchase target pass the supplier address as party address and the target shipping address as company address, omitting the distinct shipping argument. For sales pass the customer, company and shipping addresses separately. In both branches query with the target party, party type, company and document type and replace the template and tax table with the returned values, even if absent.

**Conditions**

- Purchase Invoice and Purchase Order use the supplier branch. The mapped sales types use the customer branch.

**Evidence** [sales_invoice.py L3299–3304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3299-L3304) `make_inter_company_transaction.update_details`; [sales_invoice.py L3336–3344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3336-L3344) `make_inter_company_transaction.update_details`; [sales_invoice.py L3346–3349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3346-L3349) `make_inter_company_transaction.update_details`; [sales_invoice.py L3368–3377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3368-L3377) `make_inter_company_transaction.update_details`; [sales_invoice.py L3665–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3665-L3689) `update_taxes`

---

<a id="e-acc-sinv-747"></a>

### E-ACC-SINV-747 · Select the earning tier before deducting returns

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

Require customer access and load the program. Sum signed points and purchase amounts for this customer and program through posting date inclusive, filtering by company when supplied and including expired entries. No result means zero for both. Sort collection rules by minimum spend ascending and apply the first unconditionally. Advance while accumulated spend plus current transaction meets the next threshold, replacing the tier and collection factor each time. Stop at the first failed threshold.

**Conditions**

- The earning process requests program details for the sale.

**Refused when**

- A customer permission failure prevents the lookup.
- A missing program without customer enrollment raises an enrollment error in nonsilent lookup.

**Formula**

Current transaction equals numeric grand total less integer loyalty amount before subtracting linked returns.

**Evidence** [sales_invoice.py L2673–2684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2673-L2684) `SalesInvoice.make_loyalty_point_entry`; [loyalty_program.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L53-L86) `get_loyalty_details`; [loyalty_program.py L90–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L90-L119) `get_loyalty_program_details_with_points`; [loyalty_program.py L123–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L123-L151) `get_loyalty_program_details`

**Tests cited** `TestPOSInvoice.test_loyalty_points`

---
