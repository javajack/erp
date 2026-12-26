---
title: "E-STK-RCPT-DLV: rules 1019 to 185"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 2 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-1019"></a>

### E-STK-RCPT-DLV-1019 · Shipment · saved party names, form refresh and list colour

`defaulting` · trigger `client` · applies to Shipment · confidence high

Before saving, `delivery_to` is set from the party field matching `delivery_to_type` (company, customer or supplier), and `pickup` likewise from `pickup_from_type`. On refresh the form hides the extra controls of the four address and contact display fields. In the list only the status Booked gets an indicator, in green.

**Evidence** [shipment.js L60–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L60-L71) `<module>`; [shipment_list.js L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment_list.js#L1-L8) `<module>`

---

<a id="e-stk-rcpt-dlv-102"></a>

### E-STK-RCPT-DLV-102 · Packing Slip · choose the delivery note and map its items

`defaulting` · trigger `client` · applies to Packing Slip · confidence high

`delivery_note` offers only notes whose `docstatus` is 0. Changing it empties the item rows and, when a note is chosen, maps the note into the form with `make_packing_slip`. Row item codes are searched with `item_details` for the chosen note. The miscellaneous details section is shown only on amended slips (`amended_from` set).

**Refused when**

- Searching for an item before a delivery note is selected is refused; the user is asked to select one.

**Evidence** [packing_slip.js L4–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.js#L4-L46) `<module>`

---

<a id="e-stk-rcpt-dlv-1020"></a>

### E-STK-RCPT-DLV-1020 · Shipment · session user must have a reachable profile as company contact

`validation` · trigger `client` · applies to Shipment · confidence high

For a company side, the session user's `full_name`, `email` and either `phone` or `mobile_no` are required. The side's contact display is the full name followed by the email, the phone, and the mobile number only when there is no phone, and the email is copied to that side's contact email. `pickup_contact_person` is set to the session user even when the delivery side triggered this, and regardless of whether the profile check later passes.

**Refused when**

- The action is refused when the user lacks a full name, an email, or both telephone numbers; the side's company and contact display are cleared and the user is asked to complete the profile.

**Evidence** [shipment.js L280–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L280-L325) `<module>`

---

<a id="e-stk-rcpt-dlv-1021"></a>

### E-STK-RCPT-DLV-1021 · Shipment · address text follows the chosen address

`defaulting` · trigger `client` · applies to Shipment · confidence high

Selecting a delivery or pickup address fills the matching address display field, passing the company-address flag as true when that side's type is Company and false otherwise.

**Evidence** [shipment.js L159–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L159-L172) `<module>`

---

<a id="e-stk-rcpt-dlv-1022"></a>

### E-STK-RCPT-DLV-1022 · Delivery Trip · pull stops from delivery notes and view them

`automation` · trigger `client` · applies to Delivery Trip · confidence high

A draft trip can get stops from submitted Delivery Notes of the trip's company whose status is not Closed, searched by `posting_date` and optionally by customer, mapped with `make_delivery_trip`. A View button opens the delivery note list filtered to the notes named on the stops. A cascading cancel from the trip does not cancel Delivery Notes.

**Evidence** [delivery_trip.js L43–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L43-L45) `<module>`; [delivery_trip.js L52–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.js#L52-L89) `<module>`

---

<a id="e-stk-rcpt-dlv-1023"></a>

### E-STK-RCPT-DLV-1023 · Landed Cost Voucher · currency labels and help notes

`defaulting` · trigger `client` · applies to Landed Cost Voucher, Landed Cost Taxes and Charges · confidence high

On refresh the voucher shows fixed help notes explaining proportional distribution and reposting, and, when a company is set, labels `total_taxes_and_charges` and `total_vendor_invoices_cost` with the company's default currency.

**Evidence** [landed_cost_voucher.js L8–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L8-L45) `<module>`

---

<a id="e-stk-rcpt-dlv-1024"></a>

### E-STK-RCPT-DLV-1024 · Landed Cost charges · allowed expense accounts

`defaulting` · trigger `client` · applies to Landed Cost Voucher, Landed Cost Taxes and Charges · confidence high

The charge row `expense_account` offers accounts of the voucher's company whose `account_type` is one of Tax, Chargeable, Income Account, Expenses Included In Valuation, Expenses Included In Asset Valuation, Expense Account, Direct Expense, Indirect Expense or Stock Received But Not Billed.

**Evidence** [landed_cost_voucher.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L6-L6) `<module>`; [landed_taxes_and_charges_common.js L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/landed_taxes_and_charges_common.js#L1-L27) `<module>`

---

<a id="e-stk-rcpt-dlv-1025"></a>

### E-STK-RCPT-DLV-1025 · Landed Cost charges · account currency, exchange rate and base amount

`calculation` · trigger `client` · applies to Landed Cost Voucher, Landed Cost Taxes and Charges · confidence high

Choosing a charge account copies its `account_currency` to the row and then sets the rate. When that currency equals the company's default currency, `exchange_rate` is set to 1 and hidden. Otherwise, only when the row has no rate or a rate of 1, the field is shown and the rate is fetched with `get_exchange_rate` for the posting date, account and company; any other existing rate is kept. Changing `amount` sets `base_amount` to `amount` times `exchange_rate`, rounded to the precision of `base_amount`.

**Edge cases**

- Changing the rate or the posting date does not by itself recompute `base_amount` in these handlers.

**Formula**

`base_amount` = round(`amount` * `exchange_rate`)

**Evidence** [landed_cost_voucher.js L146–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L146-L154) `<module>`; [landed_taxes_and_charges_common.js L29–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/landed_taxes_and_charges_common.js#L29-L76) `<module>`

---

<a id="e-stk-rcpt-dlv-1026"></a>

### E-STK-RCPT-DLV-1026 · Delivery Note · buttons and display-only fields

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note form has these fields that store no business value. `product_bundle_help` is an HTML block used only to show help about product bundles.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L568–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L568-L573) `<module>`

---

<a id="e-stk-rcpt-dlv-1027"></a>

### E-STK-RCPT-DLV-1027 · Delivery Note Item · buttons and display-only fields

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The Delivery Note Item form has these fields that store no business value. `image_view` is a display of the picture held in `image`. `pick_serial_and_batch` is a button for choosing serial and batch numbers.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L185–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L185-L191) `<module>`; [delivery_note_item.json L874–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L874-L879) `<module>`

---

<a id="e-stk-rcpt-dlv-1028"></a>

### E-STK-RCPT-DLV-1028 · Delivery Trip · buttons and display-only fields

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

The Delivery Trip form has these fields that store no business value. `calculate_arrival_time` is a button that estimates arrival times with the Google Maps Direction API. `optimize_route` is a button that optimizes the route with the same API; the client rule [E-STK-RCPT-DLV-087](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-087) describes both.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L126–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L126-L132) `<module>`; [delivery_trip.json L133–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L133-L139) `<module>`

---

<a id="e-stk-rcpt-dlv-1029"></a>

### E-STK-RCPT-DLV-1029 · Landed Cost Voucher · buttons and display-only fields

`data-model` · trigger `client` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher form has these fields that store no business value. `get_items_from_purchase_receipts` is a button that fetches the items of the listed receipts. `landed_cost_help` is an HTML block that the form fills with help notes.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L65–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L65-L69) `<module>`; [landed_cost_voucher.json L126–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L126-L130) `<module>`

---

<a id="e-stk-rcpt-dlv-103"></a>

### E-STK-RCPT-DLV-103 · Reload cost items

`defaulting` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.LandedCostVoucher.get_items_from_purchase_receipts, validate, called-by:make_lcv, client` · applies to Landed Cost Voucher · confidence high

Fetching receipt items clears the voucher's `items` and then processes, in table order, every receipt row that has both a type and a document name, after checking the type and the user's access to it. Each eligible line returned for the receipt is appended with its item code, description, quantity, base rate and base amount, the fixed-asset flag (supplied only for Purchase Receipt and Purchase Invoice lines), the receipt identity and the line's cost center, or else the company default cost center. The source line name is stored in `stock_entry_item` for a Stock Entry and in `purchase_receipt_item` otherwise. Which lines are eligible and how their values are read is stated in [E-STK-RCPT-DLV-134](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-134) and [E-STK-RCPT-DLV-135](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-135); no charges are allocated by this step.

**Conditions**

- Clear items and process complete receipt references in sequence after access checks.
- Append eligible rows with code, description, quantity, base rate and amount, asset flag, receipt identity and row cost center or cached company center.

**Steps**

1. Clear items and process complete receipt references in sequence after access checks.
2. Append eligible rows with code, description, quantity, base rate and amount, asset flag, receipt identity and row cost center or cached company center.
3. Store Stock Entry row names separately from other receipt row names.

**Refused when**

- Creating a voucher from a source document (`make_lcv`) is refused with a permission error when the caller passes a document type other than Purchase Receipt or Purchase Invoice.
- Creating it is also refused when the user has no permission on the named source document.
- Fetching lines is refused when a receipt row names a document type that is not supported.
- Fetching lines is refused when the user lacks `select` permission on a referenced receipt.

**Edge cases**

- The same receipt listed twice yields its lines twice.
- This method does not check that the receipt is submitted or belongs to the company; voucher validation does that.
- Creating a voucher from a Purchase Receipt or Purchase Invoice (`make_lcv`) calls this method; on the form, the charges are recomputed after the call returns.

**Evidence** [landed_cost_voucher.py L61–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L61-L83) `LandedCostVoucher.get_items_from_purchase_receipts`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`; [landed_cost_voucher.py L643–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L643-L667) `get_pr_items`; [purchase_receipt.py L2139–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2139-L2166) `make_lcv`; [landed_cost_voucher.js L52–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L52-L57) `<module>`; [landed_cost_voucher.py L608–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L608-L612) `check_receipt_document_access`

**Tests cited** `TestLandedCostVoucher.test_get_items_needs_receipt_access`, `TestLandedCostVoucher.test_stock_manager_gets_items_from_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-1030"></a>

### E-STK-RCPT-DLV-1030 · Packed Item · buttons and display-only fields

`data-model` · trigger `client` · applies to Packed Item · confidence high

The Packed Item form has these fields that store no business value. `pick_serial_and_batch` is a button for choosing serial and batch numbers.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L311–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L311-L316) `<module>`

---

<a id="e-stk-rcpt-dlv-1031"></a>

### E-STK-RCPT-DLV-1031 · Purchase Receipt · buttons and display-only fields

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt form has these fields that store no business value. `get_current_stock` is a button wired to the method `get_current_stock`. `other_details` is a fixed HTML heading for other details.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L521–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L521-L529) `<module>`; [purchase_receipt.json L1010–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1010-L1020) `<module>`

---

<a id="e-stk-rcpt-dlv-1032"></a>

### E-STK-RCPT-DLV-1032 · Purchase Receipt Item · buttons and display-only fields

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item form has these fields that store no business value. `image_view` is a display of the picture held in `image`. `add_serial_batch_bundle` is a button for the accepted quantity's serial and batch numbers. `add_serial_batch_for_rejected_qty` is a button for the rejected quantity's serial and batch numbers.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L207–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L207-L213) `<module>`; [purchase_receipt_item.json L1064–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1064-L1069) `<module>`; [purchase_receipt_item.json L1079–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1079-L1084) `<module>`

---

<a id="e-stk-rcpt-dlv-1033"></a>

### E-STK-RCPT-DLV-1033 · Shipment · buttons and display-only fields

`data-model` · trigger `client` · applies to Shipment · confidence high

The Shipment form has these fields that store no business value. `heading_pickup_from` and `heading_delivery_to` are headings only. `add_template` is a button that adds a parcel from the chosen template, as described in rule [E-STK-RCPT-DLV-021](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-021).

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L69–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L69-L73) `<module>`; [shipment.json L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L147-L151) `<module>`; [shipment.json L239–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L239-L244) `<module>`

---

<a id="e-stk-rcpt-dlv-1034"></a>

### E-STK-RCPT-DLV-1034 · Delivery Note · row quantity, rate and over-delivery checks

`validation` · trigger `on_submit, on_cancel (through update_prevdoc_status)` · applies to Delivery Note · confidence high

After the delivered and returned quantities are written to the linked rows, each row is checked. A return must not have a positive `qty`, a non-return must not have a negative one, and a negative `rate` is refused unless Selling Settings `allow_negative_rates_for_items` is on. For each progress configuration that has a reference field, the linked submitted rows whose reference quantity is below the accumulated quantity are tested, limited to stock items and active product bundle parents. Against a Sales Invoice row no allowance applies and an excess above 0.01 is refused. Otherwise the excess percentage over the reference quantity is compared with the allowance: the item's `over_delivery_receipt_allowance` when non-zero, else the Stock Settings value of the same name. An excess more than 0.01 percentage points above the allowance is refused unless the user holds the override role, in which case only a warning is shown.

**Settings**

- Stock Settings `over_delivery_receipt_allowance` and the Item field of the same name: permitted excess.
- Stock Settings `role_allowed_to_over_deliver_receive`: role that may exceed it for delivery configurations.
- Selling Settings `allow_negative_rates_for_items`: permits negative rates.

**Refused when**

- A positive quantity on a return is refused.
- A negative quantity on a note that is not a return is refused.
- A negative rate is refused when negative rates are not allowed.
- Delivery beyond the allowed quantity of a Sales Order, Sales Invoice or other linked row is refused, naming the excess and item, unless the role override applies.

**Edge cases**

- A linked row with a zero reference quantity is not checked for delivery.
- The override role is read only for configurations of the delivery or receipt kind, so the pick list and return configurations, which declare no kind here, cannot be overridden by it.

**Porting notes**

- These checks run after the linked rows were already updated and rely on the transaction rolling back on refusal.

**Formula**

`overflow_percent` = (accumulated - reference) / reference * 100; `max_allowed` = reference * (100 + allowance) / 100

**Evidence** [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`; [status_updater.py L283–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L330) `StatusUpdater.validate_qty`; [status_updater.py L332–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L332-L425) `StatusUpdater.validate_qty`; [status_updater.py L454–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L454-L473) `StatusUpdater.fetch_items_with_pending_qty`; [status_updater.py L480–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L480-L520) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L943–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L943-L962) `get_allowance_for`; [delivery_note.py L171–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L171-L201) `DeliveryNote.__init__`

---

<a id="e-stk-rcpt-dlv-1035"></a>

### E-STK-RCPT-DLV-1035 · Delivery Note · warehouse must match stock reserved for the sales order row

`validation` · trigger `validate` · applies to Delivery Note · confidence high

For a note that is not a return, rows with both `against_sales_order` and `so_detail` are compared with the warehouses of submitted Stock Reservation Entries for that order row whose `delivered_qty` is still below `reserved_qty`, ordered by the oldest reservation. A row without a warehouse takes the first reserved warehouse. A row whose warehouse is not among them is refused. Rows with no open reservation are unchanged.

**Conditions**

- `is_return` is not set.

**Refused when**

- A row in a warehouse other than the reserved ones is refused, naming the item and the reserved warehouses.

**Evidence** [selling_controller.py L92–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L92-L118) `SellingController.validate_against_stock_reservation_entries`; [selling_controller.py L1687–1709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1687-L1709) `get_reserved_warehouses_by_order_row`; [delivery_note.py L336–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L336-L336) `DeliveryNote.validate`

---

<a id="e-stk-rcpt-dlv-1036"></a>

### E-STK-RCPT-DLV-1036 · Delivery Note · consume sales order stock reservations

`state` · trigger `on_submit` · applies to Delivery Note · confidence high

On submission of a note that is not a return, each linked order row, and each bundle component paired with the order's packed row, finds open reservations for the same order row and warehouse, serial or batch based ones first and then by creation. The quantity to deliver is `stock_qty`, or `qty` if empty. A serial reservation marks each delivered, not yet delivered serial number as 1. A batch reservation takes the lesser of its pending quantity and the delivered batch quantity, closing the entry when short by less than one unit of batch precision. A quantity reservation takes the lesser of its open quantity and what remains. Each touched reservation updates its delivered quantity, status, reserved stock in the bin and the order's reserved quantity.

**Conditions**

- `is_return` is not set.
- The row has `against_sales_order` and `so_detail`.

**Edge cases**

- Rows that are bundle parents are replaced by their components.
- A serial number delivered again after a return is left for a quantity reservation.

**Evidence** [selling_controller.py L1230–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1230-L1275) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1276–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1276-L1321) `SellingController.update_stock_reservation_entries`; [packed_item.py L572–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L572-L590) `get_order_packed_item_pairs`; [stock_reservation_entry.py L1393–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1393-L1397) `get_qty_up_to_rounding`; [selling_controller.py L1659–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1659-L1684) `get_delivered_serial_batch_for_reservation`; [delivery_note.py L531–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L531-L531) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-1037"></a>

### E-STK-RCPT-DLV-1037 · Delivery Note · give delivered quantity back to stock reservations

`state` · trigger `on_cancel` · applies to Delivery Note · confidence high

On cancellation of a note that is not a return, rows are grouped by sales order, order row and warehouse. Reservations of that group with status Partially Delivered, Delivered, Partially Used or Closed are taken oldest first. Serial and batch quantity not held by other submitted deliveries of the order row (Delivery Notes, and Sales Invoices that update stock) is returned first, then quantity reservations, then the remaining serial and batch quantity. For rows that are not packed components, any delivered quantity still above what other deliveries delivered is also removed from quantity reservations. Only changed reservations are saved, with status, bin reserved stock and order reserved quantity updated.

**Conditions**

- `is_return` is not set.

**Porting notes**

- The excess is rounded to the reservation `delivered_qty` precision.

**Evidence** [selling_controller.py L1323–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1323-L1334) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1336–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1336-L1378) `SellingController.get_other_deliveries_of_order_rows`; [selling_controller.py L1537–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1537-L1573) `give_back_stock_reservations`; [selling_controller.py L1576–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1576-L1592) `give_back_row_qty`; [selling_controller.py L1632–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1632-L1638) `give_back_qty`; [delivery_note.py L551–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L551-L551) `DeliveryNote.on_cancel`

---

<a id="e-stk-rcpt-dlv-1038"></a>

### E-STK-RCPT-DLV-1038 · Delivery Note · row item must be the item picked on its pick list row

`validation` · trigger `validate` · applies to Delivery Note · confidence high

Every row with a `pick_list_item` is compared with the item code of that Pick List Item. A different item is refused. Rows without the link, or whose linked row is not found, are not checked.

**Refused when**

- A row whose item differs from the picked item is refused, naming both items and the pick list.

**Evidence** [selling_controller.py L1380–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1380-L1401) `SellingController.validate_against_pick_list_items`; [delivery_note.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L327-L327) `DeliveryNote.validate`

---

<a id="e-stk-rcpt-dlv-1039"></a>

### E-STK-RCPT-DLV-1039 · Delivery Note · copy the pick list serial and batch bundle

`automation` · trigger `validate` · applies to Delivery Note · confidence high

A row that does not use `use_serial_batch_fields`, has `against_pick_list` and `pick_list_item` and has no bundle yet looks for the bundle of that pick list row. When one exists, an outward copy for the row's warehouse is made, serial numbers and batch quantities already taken by earlier deliveries of the pick list row are removed, the copy is saved and linked to the row. Batch quantities left after the deduction are rounded to the entry's `qty` precision and empty entries are dropped.

**Evidence** [selling_controller.py L1403–1434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1403-L1434) `SellingController.set_serial_and_batch_bundle_from_pick_list`; [selling_controller.py L1444–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1444-L1465) `remove_delivered_entries`; [delivery_note.py L328–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L328-L328) `DeliveryNote.validate`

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
- Items are fetched only when the table is empty, and this happens after the receipt-document and line-item checks, so automatically fetched rows are not checked by those two steps in the same run.

**Evidence** [landed_cost_voucher.py L85–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L85-L99) `LandedCostVoucher.validate`

---

<a id="e-stk-rcpt-dlv-1040"></a>

### E-STK-RCPT-DLV-1040 · Delivery Note · refresh linked pick lists

`state` · trigger `on_submit, on_cancel` · applies to Delivery Note · confidence high

For every distinct `against_pick_list` on the rows, the Pick List is reloaded, the delivered quantity of its product bundle component locations is recalculated, its status is recomputed and stored, and, when it belongs to a work order, the work order's picked quantities are updated.

**Evidence** [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [pick_list.py L1218–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1223) `update_pick_list_status`; [pick_list.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L546-L551) `PickList.update_status`; [pick_list.py L637–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L637-L641) `PickList.update_picked_qty_in_work_order`; [delivery_note.py L513–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L513-L513) `DeliveryNote.on_submit`; [delivery_note.py L558–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L558-L558) `DeliveryNote.on_cancel`

---

<a id="e-stk-rcpt-dlv-1041"></a>

### E-STK-RCPT-DLV-1041 · Delivery Note · standalone return of a serial number sold to another customer

`validation` · trigger `on_submit` · applies to Delivery Note · confidence high

For a return without `return_against`, the serial numbers in the item rows' bundles are read. If any of them has a `customer` recorded that differs from the note's customer, submission is refused. Notes that are not returns, returns against an original note, and rows without bundles or serial numbers are not checked.

**Conditions**

- `is_return` is set and `return_against` is empty.

**Refused when**

- A serial number already assigned to another customer is refused, naming it and that customer.

**Evidence** [selling_controller.py L129–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L129-L159) `SellingController.validate_standalone_serial_nos_customer`; [delivery_note.py L528–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L528-L528) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-1042"></a>

### E-STK-RCPT-DLV-1042 · Delivery Note · create missing bundles for packed components

`automation` · trigger `on_submit, before stock posting` · applies to Delivery Note · confidence high

Packed rows of current item rows that still have no serial and batch bundle get one, excluding serial numbers and batches already used by other rows. It runs only from submission on, when quantities are final. The new bundles' outward batches are then checked for being disabled or expired unless batch checks do not apply.

**Evidence** [selling_controller.py L507–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L507-L523) `SellingController.make_packed_item_bundles`; [delivery_note.py L529–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L529-L531) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-1043"></a>

### E-STK-RCPT-DLV-1043 · Delivery Note · deliver only serial numbers reserved for produced-serial order rows

`validation` · trigger `on_submit` · applies to Delivery Note · confidence high

When Stock Settings `enable_stock_reservation` is on and the note is not a return, rows whose Sales Order Item has `ensure_delivery_based_on_produced_serial_no` are checked. Such an order row must have reserved serial numbers, and every serial number delivered by the row, read from its bundle or else from its `serial_no` text, must be among them.

**Conditions**

- Stock reservation is enabled.
- `is_return` is not set.

**Settings**

- Stock Settings `enable_stock_reservation`: switches this check on.

**Refused when**

- Refused when a flagged order row has no reserved serial number.
- Refused when a delivered serial number is not reserved for the order row.

**Evidence** [selling_controller.py L1151–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1151-L1220) `SellingController.validate_produced_serial_nos_against_reservation`; [delivery_note.py L536–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L536-L536) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-1044"></a>

### E-STK-RCPT-DLV-1044 · Delivery Note · inward bundles for returned serial and batch stock

`automation` · trigger `on_submit` · applies to Delivery Note · confidence high

For a return, each item row and packed row of a serial or batch item that has a quantity, a link to the original row (`dn_detail`, for packed rows matched by parent and item code), no bundle and no `use_serial_batch_fields` gets an inward bundle picked from the serial numbers and batches still available for return from the original delivery. The row stores the bundle, clears `batch_no` and `serial_no`, and takes the bundle's average rate as `incoming_rate`.

**Conditions**

- `is_return` is set.

**Refused when**

- Refused when rows need a bundle and no serial numbers or batches are available for return.

**Edge cases**

- Packed rows delivered before bundles existed, with serial or batch text, are left to the field-based bundle creation.

**Evidence** [stock_controller.py L674–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L674-L684) `StockController.make_bundle_for_sales_purchase_return`; [stock_controller.py L739–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L739-L777) `StockController.make_bundle_for_non_rejected_qty`; [stock_controller.py L804–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L804-L846) `StockController.get_reference_ids`; [sales_and_purchase_return.py L1563–1568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1563-L1568) `available_serial_batch_for_return`; [delivery_note.py L521–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L521-L525) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-1045"></a>

### E-STK-RCPT-DLV-1045 · Delivery Note · release serial and batch links after cancellation

`state` · trigger `on_cancel` · applies to Delivery Note · confidence high

After cancellation, every item and packed row has its `batch_no` and `serial_and_batch_bundle` cleared, and each such bundle and its entries are marked `is_cancelled`. A rejected bundle on an item row is marked cancelled the same way.

**Edge cases**

- The function name suggests batch deletion, but it removes no Batch record.

**Evidence** [stock_controller.py L1362–1394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1394) `StockController.delete_auto_created_batches`; [delivery_note.py L571–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L571-L571) `DeliveryNote.on_cancel`

---

<a id="e-stk-rcpt-dlv-1046"></a>

### E-STK-RCPT-DLV-1046 · Delivery Note · bundles from serial number and batch text fields

`automation` · trigger `on_submit` · applies to Delivery Note · confidence high

Before stock posting, for item and packed rows of serial or batch items, a row that already has a bundle and also serial or batch text must agree with it. A row with serial or batch text is switched to `use_serial_batch_fields`, and if it has no bundle one is created for the note's posting time from those values. When Stock Settings `auto_create_serial_and_batch_bundle_for_outward` is on and the note is not a return, a row using the fields with positive quantity but no text also gets an automatically picked bundle that avoids serial numbers and batch quantity used by other rows.

**Settings**

- Stock Settings `auto_create_serial_and_batch_bundle_for_outward`: allows automatic picking for rows with no serial or batch text.

**Refused when**

- Refused when the typed serial numbers or batch differ from the row's existing bundle.

**Edge cases**

- Nothing happens during an update after submit.

**Evidence** [stock_controller.py L507–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L507-L550) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L552–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L552-L582) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L640–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L640-L657) `StockController.create_auto_picked_bundle`; [stock_controller.py L659–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L659-L665) `StockController.auto_picks_outward_serial_batch`; [stock_controller.py L948–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L948-L967) `StockController.validate_serial_nos_and_batches_with_bundle`; [stock_controller.py L969–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L969-L983) `StockController.validate_serial_nos_and_batches_with_bundle`; [delivery_note.py L526–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L526-L526) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-1047"></a>

### E-STK-RCPT-DLV-1047 · Delivery Note · customer portal list settings

`report` · trigger `called-by:get_list_context (portal list)` · applies to Delivery Note · confidence high

The customer portal list of Delivery Notes starts from the shared website list settings and overrides them so that the sidebar and search are shown, breadcrumbs are hidden, the page title is Shipments and the generic list template is used.

**Edge cases**

- Which records the portal user sees is decided by the shared website list and permission code, not here.

**Evidence** [delivery_note.py L1467–1480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1467-L1480) `get_list_context`

---

<a id="e-stk-rcpt-dlv-1048"></a>

### E-STK-RCPT-DLV-1048 · Access required to create documents from a Delivery Note

`permission` · trigger `called-by:get_mapped_doc` · applies to Delivery Note, Sales Invoice, Delivery Trip, Installation Note, Packing Slip, Shipment, Purchase Receipt · confidence high

Every mapping action on a Delivery Note (invoice, trip stop, installation note, packing slip, shipment, return and internal receipt) goes through the framework mapper. The mapper requires the user to have `read` permission on the source document and `create` permission on the target document. With the system setting `apply_strict_user_permissions` off, the create check runs before mapping; with it on, it runs on the finished result. Where a mapping demands a document state and the source does not have it, mapping stops with a message naming the failed condition.

**Refused when**

- A user without read access to the source or create access to the target is refused.
- A source in the wrong document state is refused with the failed condition.

**Porting notes**

- The mapper also copies same-named fields that are not marked as not to be copied, before the explicit field mapping of each action.

**Evidence** [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L172–173](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L172-L173) `get_mapped_doc`; [mapper.py L179–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L179-L184) `map_doc`; [delivery_note.py L1608–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1608-L1616) `make_sales_invoice`; [delivery_note.py L1765–1773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1765-L1773) `make_packing_slip`

---

<a id="e-stk-rcpt-dlv-1049"></a>

### E-STK-RCPT-DLV-1049 · Bulk creation of invoices and packing slips from deliveries

`automation` · trigger `called-by:task (bulk transaction)` · applies to Delivery Note, Sales Invoice, Packing Slip · confidence high

The bulk action on the Delivery Note list creates a Sales Invoice or a Packing Slip for each selected note through the same mapping functions as the single actions. Each result is inserted as a draft with `ignore_validate` and `ignore_mandatory` set, so the document's validation rules do not run at that insert. A failure for one note rolls back to a savepoint for that note, is logged as Failed, and processing continues with the next; successes are logged as Success.

**Evidence** [bulk_transaction.py L191–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L191-L194) `task`; [bulk_transaction.py L218–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L218-L227) `task`; [bulk_transaction.py L150–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L150-L165) `job`; [delivery_note_list.js L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note_list.js#L66-L75) `<module>`

---

<a id="e-stk-rcpt-dlv-105"></a>

### E-STK-RCPT-DLV-105 · Default vendor claim

`defaulting` · trigger `validate` · applies to Landed Cost Voucher · confidence high

For each vendor invoice row with a `vendor_invoice`, when the amount converts to zero or is stale, the user must be able to read that Purchase Invoice, and the amount is replaced by what is still unclaimed on it. The amount is stale when the saved row of the same name referenced a different invoice and held the same numeric amount. The unclaimed value is the invoice's `base_total` less `claimed_landed_cost_amount`, taken only from a submitted, non-return, non-subcontracted invoice of the voucher's company that does not update stock and has a non-stock item line, and only when it is above zero; otherwise the amount becomes 0.0. All other amounts are left as entered.

**Refused when**

- An unreadable invoice prevents defaulting.

**Edge cases**

- Only if a vendor invoice is selected and the amount converts to zero or is stale, require read permission and replace the amount with the unclaimed value.

**Formula**

unclaimed = `base_total` - `claimed_landed_cost_amount`

**Evidence** [landed_cost_voucher.py L101–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L101-L112) `LandedCostVoucher.set_vendor_invoice_amounts`; [landed_cost_voucher.py L722–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L722-L724) `get_unclaimed_amount`; [landed_cost_voucher.py L732–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L732-L756) `get_vendor_invoice_query`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_row_without_amount_claims_unclaimed_amount`, `TestLandedCostVoucher.test_vendor_invoice_change_refetches_amount_left_unchanged`

---

<a id="e-stk-rcpt-dlv-1050"></a>

### E-STK-RCPT-DLV-1050 · Related documents shown on a Delivery Note

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note's connections view groups related documents. Most link back through `delivery_note`; Stock Entry uses `delivery_note_no`, Quality Inspection `reference_name`, Auto Repeat `reference_document` and Purchase Receipt `inter_company_reference`. Sales Order, Material Request and Purchase Order are found from the item rows, and Sales Invoice through both the item field `against_sales_invoice` and links from the invoice.

**Evidence** [delivery_note_dashboard.py L4–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note_dashboard.py#L4-L31) `get_data`

---

<a id="e-stk-rcpt-dlv-1051"></a>

### E-STK-RCPT-DLV-1051 · Add bundle components from the form dialog

`automation` · trigger `client` · applies to buying documents · confidence high

The form dialog for getting items from a Product Bundle offers only enabled bundles and asks for a quantity, which defaults to 1. It sends the document's currency, buying price list and rates to `get_items_from_product_bundle`. When items come back, an empty first item row is dropped and one new row is added to `items` for each returned item, copying every non-empty value except `doctype`.

**Edge cases**

- Dismissing the dialog makes no request.

**Evidence** [buying.js L636–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L636-L678) `<module>`; [buying.js L689–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L689-L707) `<module>`; [packed_item.py L813–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L813-L829) `get_items_from_product_bundle`

---

<a id="e-stk-rcpt-dlv-1052"></a>

### E-STK-RCPT-DLV-1052 · Receipt linked document panel

`integration` · trigger `form-dashboard` · applies to Purchase Receipt · confidence high

The receipt's connections panel lists related Purchase Invoice, Landed Cost Voucher, Asset and Stock Reservation Entry records; referenced Material Request, Purchase Order, Quality Inspection and Project records; returns (other Purchase Receipt records); and Auto Repeat. Linking fields are `purchase_receipt` for invoices and assets, `receipt_document` for landed cost vouchers, `return_against` for returns, `from_voucher_no` for reservations, `reference_name` for inspections and `reference_document` for auto repeat. Material Request, Purchase Order and Project are read from the receipt's item rows.

**Evidence** [purchase_receipt_dashboard.py L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt_dashboard.py#L4-L36) `get_data`

---

<a id="e-stk-rcpt-dlv-1053"></a>

### E-STK-RCPT-DLV-1053 · Touch and notify the inspected document

`state` · trigger `called-by:update_qc_reference` · applies to Quality Inspection · confidence high

After updating item rows of a named non-Job Card reference, the reference document's `modified` timestamp is set to the inspection's own modification time, whether or not any row matched. Then, for any reference type including Job Card, if the reference has both a type and a name and the record exists, a realtime update notice is published for it.

**Edge cases**

- A reference that no longer exists gets no notice.
- A user who has the parent open sees it as changed, so an old copy of the parent is stale after an inspection is linked or unlinked.

**Evidence** [quality_inspection.py L374–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L374-L386) `QualityInspection.update_qc_reference`

**Tests cited** `TestQualityInspection.test_doc_update_published_for_reference_on_submit`

---

<a id="e-stk-rcpt-dlv-1055"></a>

### E-STK-RCPT-DLV-1055 · Stored readings are re-read in the current user format

`calculation` · trigger `validate` · applies to Quality Inspection · confidence high

Readings are kept as typed text, and every validation that evaluates them parses the text with the number format of the user who is saving or submitting, not the format of the user who typed it. A stored entry that does not parse in that format is exempt from the refusal of [E-STK-RCPT-DLV-045](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-045) but counts as 0 in the limit test or formula. The same inspection can therefore change from Accepted to Rejected (or the reverse) when another user saves or submits it.

**Conditions**

- The reading row is numeric and not manual.

**Edge cases**

- A value typed with a comma as decimal mark fails the grouping test under a dot decimal format and is evaluated as 0.
- The existing test of this situation only asserts that submission succeeds, not the resulting decision.

**Porting notes**

- Storing parsed numeric values would avoid the dependence on the reader's locale, but changes behaviour.

**Evidence** [quality_inspection.py L431–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L431-L432) `QualityInspection.validate_reading_number_format`; [quality_inspection.py L731–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L731-L738) `parse_float`; [quality_inspection.py L709–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L709-L713) `parse_reading`; [quality_inspection.py L466–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L466-L470) `QualityInspection.min_max_criteria_passed`

**Tests cited** `TestQualityInspection.test_stored_reading_stays_submittable_in_another_number_format`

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

For each item row that is still a draft row and carries `purchase_receipt_item`, a row with that name and with the selected receipt as parent must exist in the item table of the receipt type. Other rows are not checked. Stock Entry lines record their source in another field, so they are not checked here.

**Conditions**

- The row's document status is 0 and `purchase_receipt_item` is filled.

**Refused when**

- Missing child or wrong parent reports the incorrect reference and row.

**Edge cases**

- The framework copies the parent's document status onto child rows before validation runs, so during submission the rows are no longer drafts and this check is skipped.

**Evidence** [landed_cost_voucher.py L119–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L119-L137) `LandedCostVoucher.validate_line_items`; [landed_cost_voucher.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L80-L83) `LandedCostVoucher.get_items_from_purchase_receipts`; [document.py L1080–1085](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1080-L1085) `Document.set_docstatus`; [document.py L839–846](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L839-L846) `Document._save`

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

<a id="e-stk-rcpt-dlv-113"></a>

### E-STK-RCPT-DLV-113 · Charge account type

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Skip empty accounts. Reject group accounts and Stock, Receivable or Payable account types regardless of inventory mode.

**Conditions**

- Skip empty accounts.

**Refused when**

- A disallowed account is identified with its row.

**Edge cases**

- Skip empty accounts.

**Evidence** [landed_cost_voucher.py L232–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L232-L246) `LandedCostVoucher.validate_charge_account_types`

**Tests cited** `TestLandedCostVoucher.test_stock_account_cannot_be_charge_account`, `TestLandedCostVoucher.test_party_account_cannot_be_charge_account`

---

<a id="e-stk-rcpt-dlv-114"></a>

### E-STK-RCPT-DLV-114 · Convert charges

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence medium

For each charge row, an empty `account_currency` is taken from the expense account, else from the company currency. A company-currency row gets `exchange_rate` 1; otherwise a supplied rate is kept, and a missing one is looked up for the posting date, account, currency and company. The `amount` is first rounded to its precision, multiplied by the rate, and rounded to the precision of `base_amount`. The voucher total is the sum of `base_amount` with no further rounding. The lookup takes the latest stored Currency Exchange rate on or before the date, else the inverse of the opposite pair, else an external source, and a lookup that finds nothing results in a rate of 1 rather than a refusal.

**Conditions**

- Force company currency rate to one, otherwise retain a supplied rate or request a posting-date exchange rate for account, currency and company.
- Sum base amounts without another rounding.

**Settings**

- Accounts Settings `allow_stale` and `stale_days` limit how old a stored rate may be; Currency Exchange Settings `disabled` turns off the external source.

**Refused when**

- A row whose rate is still empty or zero after the lookup is refused and asks for an exchange rate; the lookup normally returns 1 instead of nothing, so this is rarely reached.
- A lookup for a row whose account cannot be found is refused and asks for a correct account.

**Edge cases**

- Stale stored rates are ignored beyond `stale_days` when `allow_stale` is off.
- When the external source is disabled or fails, the underlying rate function gives 0, which the account-level lookup turns into 1.

**Formula**

`total_taxes_and_charges` = sum of rounded `base_amount`

**Evidence** [landed_cost_voucher.py L90–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L90-L91) `LandedCostVoucher.validate`; [landed_cost_voucher.py L334–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L334-L335) `LandedCostVoucher.set_total_taxes_and_charges`; [taxes_and_totals.py L1608–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1608-L1614) `<module>`; [taxes_and_totals.py L1616–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1616-L1621) `init_landed_taxes_and_totals.set_account_currency`; [taxes_and_totals.py L1623–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1623-L1637) `init_landed_taxes_and_totals.set_exchange_rate`; [taxes_and_totals.py L1639–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1639-L1642) `init_landed_taxes_and_totals.set_amounts_in_company_currency`; [journal_entry.py L1794–1795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1794-L1795) `get_exchange_rate`; [journal_entry.py L1805–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1805-L1817) `get_exchange_rate`; [utils.py L117–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L117-L137) `get_exchange_rate`; [utils.py L203–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L203-L210) `get_exchange_rate`; [utils.py L72–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L72-L98) `get_stored_exchange_rate`

**Tests cited** `TestLandedCostVoucher.test_multi_currency_lcv`

---

<a id="e-stk-rcpt-dlv-115"></a>

### E-STK-RCPT-DLV-115 · Dimension requirements

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Only for perpetual inventory, collect voucher-company mandatory dimensions and account filter rules. Skip if both sets are empty. For each populated charge account use profit and loss requirements for that report type and balance sheet requirements otherwise. Add mandatory filter dimensions for that account, retaining company labels or falling back to dimension label then readable field name.

**Conditions**

- Only for perpetual inventory, collect voucher-company mandatory dimensions and account filter rules.
- Skip if both sets are empty.
- For each populated charge account use profit and loss requirements for that report type and balance sheet requirements otherwise.
- Add mandatory filter dimensions for that account, retaining company labels or falling back to dimension label then readable field name.

**Edge cases**

- Skip if both sets are empty.
- For each populated charge account use profit and loss requirements for that report type and balance sheet requirements otherwise.
- Disabled accounting dimensions and disabled dimension filters are ignored. The account filter rules are read without a company restriction.

**Evidence** [landed_cost_voucher.py L248–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L248-L289) `LandedCostVoucher.validate_mandatory_dimensions`; [accounting_dimension.py L326–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L326-L330) `get_checks_for_pl_and_bs_accounts`; [accounting_dimension_filter.py L72–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L72-L85) `get_dimension_filter_map`

**Tests cited** `TestLandedCostVoucherAccountingDimensions.test_mandatory_pl_dimension_is_satisfied_by_charge_row`

---

<a id="e-stk-rcpt-dlv-116"></a>

### E-STK-RCPT-DLV-116 · Dimension inheritance

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

A populated charge dimension satisfies all items. Otherwise require it separately on each voucher item, matching source row or source header in that priority. Cache sources by type and name, using `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.

**Conditions**

- Otherwise require it separately on each voucher item, matching source row or source header in that priority.
- Cache sources by type and name, using `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.

**Refused when**

- A gap identifies charge row, dimension, account and deficient item row.

**Edge cases**

- Otherwise require it separately on each voucher item, matching source row or source header in that priority.
- Cache sources by type and name, using `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.

**Evidence** [landed_cost_voucher.py L291–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L291-L311) `LandedCostVoucher.validate_mandatory_dimensions`; [landed_cost_voucher.py L313–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L313-L332) `LandedCostVoucher.get_receipt_dimension`

**Tests cited** `TestLandedCostVoucherAccountingDimensions.test_mandatory_pl_dimension_is_satisfied_by_charge_row`, `TestLandedCostVoucherAccountingDimensions.test_missing_mandatory_dimension_is_reported_on_the_voucher`

---

<a id="e-stk-rcpt-dlv-117"></a>

### E-STK-RCPT-DLV-117 · Allocation denominator

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Only with taxes and outside manual mode sum numeric values from the normalized basis field. Round at the first item’s basis precision if present. A zero result including cancellation residue or empty items prevents allocation.

**Conditions**

- Only with taxes and outside manual mode sum numeric values from the normalized basis field.
- Round at the first item’s basis precision if present.

**Steps**

1. Only with taxes and outside manual mode sum numeric values from the normalized basis field.
2. Round at the first item’s basis precision if present.
3. A zero result including cancellation residue or empty items prevents allocation.

**Refused when**

- Zero basis suggests quantity for amount mode or amount otherwise.

**Edge cases**

- A zero result including cancellation residue or empty items prevents allocation.

**Formula**

denominator = rounded sum of signed basis values

**Evidence** [landed_cost_voucher.py L334–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L334-L335) `LandedCostVoucher.set_total_taxes_and_charges`; [landed_cost_voucher.py L337–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L354) `LandedCostVoucher.set_applicable_charges_on_item`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_uses_discounted_purchase_values`, `TestLandedCostVoucher.test_landed_cost_rejects_offsetting_purchase_and_return_amounts`, `TestLandedCostVoucher.test_landed_cost_rejects_fully_discounted_purchase`, `TestLandedCostVoucher.test_landed_cost_rejects_amounts_that_cancel_to_float_residue`

---

<a id="e-stk-rcpt-dlv-118"></a>

### E-STK-RCPT-DLV-118 · Automatic shares

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Divide total base charges by rounded basis sum before multiplying each signed row basis. Round each share at first item charge precision. Round total minus summed shares to that precision and distribute the residual among rows following the basis total.

**Conditions**

- Divide total base charges by rounded basis sum before multiplying each signed row basis.

**Steps**

1. Divide total base charges by rounded basis sum before multiplying each signed row basis.
2. Round each share at first item charge precision.
3. Round total minus summed shares to that precision and distribute the residual among rows following the basis total.

**Formula**

`applicable_charges` = rounded product of row basis and `charges_per_unit`

**Evidence** [landed_cost_voucher.py L356–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L356-L368) `LandedCostVoucher.distribute_charges`

**Tests cited** `TestLandedCostVoucher.test_purchase_and_return_with_qty_based_charges_can_be_submitted`, `TestLandedCostVoucher.test_return_only_voucher_with_qty_based_charges_can_be_submitted`, `TestLandedCostVoucher.test_rounding_difference_stays_off_return_rows`, `TestLandedCostVoucher.test_landed_cost_voucher_for_odd_numbers`

---

<a id="e-stk-rcpt-dlv-119"></a>

### E-STK-RCPT-DLV-119 · Submission basis

`validation` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

At submission sum numeric values under lowercased basis, using `applicable_charges` in manual mode. This test does not round the aggregate.

**Refused when**

- A zero sum requests another basis.

**Evidence** [landed_cost_voucher.py L370–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L370-L384) `LandedCostVoucher.validate_applicable_charges_for_item`

---

<a id="e-stk-rcpt-dlv-120"></a>

### E-STK-RCPT-DLV-120 · Submission reconciliation

`validation` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

On submission the system takes the total charges less the sum of the item charges and rounds it at the precision of `applicable_charges` in the company's default currency. A difference of at least two units of the last decimal place is refused. A smaller difference is pushed onto the rows that follow the basis total, and then the charge signs are checked. This adjustment changes only the rows held in memory: the submit hook does not write the voucher's item rows again, and the receipt recalculation that follows reads the stored rows.

**Conditions**

- At applicable charge field precision for company default currency round total taxes less summed item charges.

**Refused when**

- An absolute rounded discrepancy at least two units of the last decimal place requires matching totals.

**Porting notes**

- With manual distribution the stored shares, and so the amounts applied to the receipts, can keep a difference below the two-unit limit although the returned document shows it absorbed. Automatic distribution already balances the shares during validation ([E-STK-RCPT-DLV-118](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-118)).

**Evidence** [landed_cost_voucher.py L386–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L386-L406) `LandedCostVoucher.validate_applicable_charges_for_item`; [landed_cost_voucher.py L458–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L458-L462) `LandedCostVoucher.on_submit`; [document.py L856–866](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L856-L866) `Document._save`; [stock_controller.py L1618–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1618-L1623) `StockController.get_landed_cost_by_receipt_row`

**Tests cited** `TestLandedCostVoucher.test_manual_rounding_difference_keeps_shares_non_negative`

---

<a id="e-stk-rcpt-dlv-121"></a>

### E-STK-RCPT-DLV-121 · Eligible residual rows

`calculation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Normalize the basis field, using amount for manual allocation. Treat a negative sum as negative and all other sums as positive. Include rows with zero basis or the aggregate sign.

**Conditions**

- Normalize the basis field, using amount for manual allocation.
- Include rows with zero basis or the aggregate sign.

**Steps**

1. Normalize the basis field, using amount for manual allocation.
2. Treat a negative sum as negative and all other sums as positive.
3. Include rows with zero basis or the aggregate sign.

**Edge cases**

- Treat a negative sum as negative and all other sums as positive.
- Include rows with zero basis or the aggregate sign.

**Formula**

eligible when row basis × `basis_sign` ≥ 0

**Evidence** [landed_cost_voucher.py L408–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L408-L414) `LandedCostVoucher.get_charge_sign_basis`; [landed_cost_voucher.py L416–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L416-L418) `LandedCostVoucher.get_rows_following_the_basis_total`

**Tests cited** `TestLandedCostVoucher.test_rounding_difference_stays_off_return_rows`

---

<a id="e-stk-rcpt-dlv-122"></a>

### E-STK-RCPT-DLV-122 · Charge direction

`validation` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

Use negative direction only for negative total charges. Reverse it for row bases opposing the aggregate basis sign. Accept zero shares in either direction.

**Conditions**

- Use negative direction only for negative total charges.
- Reverse it for row bases opposing the aggregate basis sign.

**Refused when**

- A conflicting charge identifies row and item and forbids the offending sign.

**Edge cases**

- Use negative direction only for negative total charges.
- Accept zero shares in either direction.

**Evidence** [landed_cost_voucher.py L420–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L420-L433) `LandedCostVoucher.validate_charges_follow_total_sign`

**Tests cited** `TestLandedCostVoucher.test_manual_distribution_refuses_negative_charges`

---

<a id="e-stk-rcpt-dlv-123"></a>

### E-STK-RCPT-DLV-123 · Receipt summary

`integration` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.LandedCostVoucher.get_receipt_document_details, client` · applies to Landed Cost Voucher · confidence high

After access check return supplier and posting date with base grand total for Purchase Invoice and Purchase Receipt or total for Subcontracting Receipt. Stock Entry returns only total incoming value as grand total.

**Conditions**

- After access check return supplier and posting date with base grand total for Purchase Invoice and Purchase Receipt or total for Subcontracting Receipt.
- Stock Entry returns only total incoming value as grand total.

**Steps**

1. After access check return supplier and posting date with base grand total for Purchase Invoice and Purchase Receipt or total for Subcontracting Receipt.
2. Stock Entry returns only total incoming value as grand total.

**Edge cases**

- The Landed Cost Voucher form calls this when a receipt document is chosen and copies the returned values into that receipt row.

**Evidence** [landed_cost_voucher.py L436–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L436-L456) `LandedCostVoucher.get_receipt_document_details`; [landed_cost_voucher.js L190–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L190-L208) `<module>`

**Tests cited** `TestLandedCostVoucher.test_receipt_reads_need_document_access`

---

<a id="e-stk-rcpt-dlv-124"></a>

### E-STK-RCPT-DLV-124 · Apply and unwind

`state` · trigger `on_submit` · applies to Landed Cost Voucher · confidence high

Submission checks allocation first. Both submission and cancellation then rebuild landed cost, refresh invoice claims and request project costs in order.

**Steps**

1. Submission checks allocation first.
2. Both submission and cancellation then rebuild landed cost, refresh invoice claims and request project costs in order.

**Evidence** [landed_cost_voucher.py L458–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L458-L462) `LandedCostVoucher.on_submit`; [landed_cost_voucher.py L464–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L464-L467) `LandedCostVoucher.on_cancel`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher`, `TestLandedCostVoucherAccountingDimensions.test_cancelling_the_voucher_nets_each_dimension_to_zero`

---

<a id="e-stk-rcpt-dlv-125"></a>

### E-STK-RCPT-DLV-125 · Project refresh

`automation` · trigger `on_submit, on_cancel` · applies to Landed Cost Voucher · confidence medium

Only when Buying Settings `project_update_frequency` is Each Transaction, the system collects the distinct `project` values of the voucher's items, taken from the item, else its receipt line, else the receipt header, leaving out empty ones. For each it locks the Project, recomputes `total_purchase_cost` from the purchase cost query and writes that figure to the database.

**Conditions**

- Only when Buying Settings `project_update_frequency` is Each Transaction, collect distinct inherited project dimensions excluding null and empty and request purchase cost recomputation.

**Settings**

- Buying Settings `project_update_frequency` gates immediate refresh. The schema defaults `project_update_frequency` to Each Transaction.

**Edge cases**

- Only when Buying Settings `project_update_frequency` is Each Transaction, collect distinct inherited project dimensions excluding null and empty and request purchase cost recomputation.

**Evidence** [landed_cost_voucher.py L469–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L469-L475) `LandedCostVoucher.update_project_purchase_cost`; [buying_settings.json L215–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L215-L221) `<module>`; [landed_cost_voucher.py L313–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L313-L332) `LandedCostVoucher.get_receipt_dimension`; [project.py L1057–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1057-L1060) `update_purchase_cost`

---

<a id="e-stk-rcpt-dlv-126"></a>

### E-STK-RCPT-DLV-126 · Persist claims

`state` · trigger `called-by:update_claimed_landed_cost` · applies to Landed Cost Voucher · confidence high

For each distinct vendor invoice write `claimed_landed_cost_amount` from summed numeric submitted claim rows for that invoice. The shared sum can exclude a specified parent and lock results, neither requested for this write.

**Conditions**

- For each distinct vendor invoice write `claimed_landed_cost_amount` from summed numeric submitted claim rows for that invoice.
- The shared sum can exclude a specified parent and lock results, neither requested for this write.

**Steps**

1. For each distinct vendor invoice write `claimed_landed_cost_amount` from summed numeric submitted claim rows for that invoice.
2. The shared sum can exclude a specified parent and lock results, neither requested for this write.

**Edge cases**

- A vendor invoice row without an invoice leads to a database write with no name, which does nothing for Purchase Invoice.

**Evidence** [landed_cost_voucher.py L477–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L477-L484) `LandedCostVoucher.update_claimed_landed_cost`; [landed_cost_voucher.py L706–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L706-L719) `get_claimed_landed_cost`; [database.py L983–985](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L983-L985) `Database.set_value`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_claims_add_up_and_are_capped`

---

<a id="e-stk-rcpt-dlv-127"></a>

### E-STK-RCPT-DLV-127 · Concurrent claim ceiling

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

Combine numeric claims per invoice. Lock invoice base total and submitted claims excluding this voucher. Compare aggregate to base total less other claims, rounding each side separately to two places. Equality passes.

**Refused when**

- Excess identifies invoice, attempted claim and available amount.

**Edge cases**

- The check reads only `base_total` and earlier claims; it does not test that the invoice is submitted, belongs to the company or is otherwise eligible.
- A row with an amount but no `vendor_invoice` reads an empty invoice total, so a positive amount is refused.

**Porting notes**

- Maintain row locks until the surrounding transaction ends.

**Evidence** [landed_cost_voucher.py L486–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L486-L505) `LandedCostVoucher.validate_vendor_invoice_claims`; [database.py L687–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L729) `Database.get_values`; [landed_cost_vendor_invoice.json L13–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L13-L18) `<module>`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_claims_add_up_and_are_capped`

---

<a id="e-stk-rcpt-dlv-128"></a>

### E-STK-RCPT-DLV-128 · Revalue source items

`state` · trigger `called-by:update_landed_cost` · applies to Landed Cost Voucher · confidence high

For each receipt check assets unless cancelling. Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise. Persist every child directly. Skip serial updates for Stock Entry and Subcontracting Receipt.

**Conditions**

- For each receipt check assets unless cancelling.
- Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise.
- Skip serial updates for Stock Entry and Subcontracting Receipt.

**Steps**

1. For each receipt check assets unless cancelling.
2. Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise.
3. Persist every child directly.
4. Skip serial updates for Stock Entry and Subcontracting Receipt.

**Edge cases**

- Recompute landed amounts, then subcontracting quantities and amounts for Subcontracting Receipt or valuation rates preserving outgoing rates otherwise.
- Skip serial updates for Stock Entry and Subcontracting Receipt.

**Evidence** [landed_cost_voucher.py L507–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L507-L533) `LandedCostVoucher.update_landed_cost`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher_stock_impact`, `TestLandedCostVoucher.test_multiple_landed_cost_voucher_against_pr`, `TestLandedCostVoucher.test_lcv_for_work_order_scr`

---

<a id="e-stk-rcpt-dlv-129"></a>

### E-STK-RCPT-DLV-129 · Replay source ledgers

`posting` · trigger `called-by:update_landed_cost` · applies to Landed Cost Voucher · confidence high

Reload each source in a second pass. Simulate cancellation for stock and general ledger reversal in repost mode. Restore submitted status, rebuild legacy bundles and repost stock then general ledger. Allow negative stock and mark voucher origin on both stock passes, bundle creation, Purchase Receipt general posting and future repost request.

**Conditions**

- Simulate cancellation for stock and general ledger reversal in repost mode.

**Steps**

1. Reload each source in a second pass.
2. Simulate cancellation for stock and general ledger reversal in repost mode.
3. Restore submitted status, rebuild legacy bundles and repost stock then general ledger.
4. Allow negative stock and mark voucher origin on both stock passes, bundle creation, Purchase Receipt general posting and future repost request.

**Edge cases**

- Allow negative stock and mark voucher origin on both stock passes, bundle creation, Purchase Receipt general posting and future repost request.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Source inventory | Source issues | Recomputed receipt valuation | Replay both passes excluding cancelled charges |
| general | Source asset or inventory | Source offsets | Revised company values | Reverse and recreate underlying entries |

**Evidence** [landed_cost_voucher.py L535–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L535-L550) `LandedCostVoucher.update_landed_cost`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher_stock_impact`, `TestLandedCostVoucher.test_landed_cost_voucher_with_serial_batch_for_legacy_pr`, `TestLandedCostVoucher.test_landed_cost_voucher_does_not_change_qty_across_stock_reco`, `TestLandedCostVoucherAccountingDimensions.test_cancelling_the_voucher_nets_each_dimension_to_zero`

---

<a id="e-stk-rcpt-dlv-130"></a>

### E-STK-RCPT-DLV-130 · Asset readiness

`validation` · trigger `validate` · applies to Landed Cost Voucher · confidence high

For each receipt while the voucher is not cancelled, check every fixed asset line in the entire voucher, including those belonging to other receipts. Find noncancelled Assets by item and purchase invoice for invoice origins or purchase receipt otherwise. Sum integer asset quantities before checking individual statuses.

**Conditions**

- For each receipt while the voucher is not cancelled, check every fixed asset line in the entire voucher, including those belonging to other receipts.
- Find noncancelled Assets by item and purchase invoice for invoice origins or purchase receipt otherwise.
- Sum integer asset quantities before checking individual statuses.

**Refused when**

- No assets or a shortfall requires additional linked quantity.
- Any submitted asset requires removing that item.

**Edge cases**

- Find noncancelled Assets by item and purchase invoice for invoice origins or purchase receipt otherwise.
- The asset quantity is compared with each voucher line's own `qty`, so two lines of the same item and receipt are not added together.

**Evidence** [landed_cost_voucher.py L552–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L552-L588) `LandedCostVoucher.validate_asset_qty_and_status`

**Tests cited** `TestLandedCostVoucher.test_asset_lcv`

---

<a id="e-stk-rcpt-dlv-131"></a>

### E-STK-RCPT-DLV-131 · Serial purchase rates

`state` · trigger `called-by:update_landed_cost` · applies to Landed Cost Voucher · confidence high

For nonasset rows with serials retain list inputs or split comma and newline text into trimmed nonempty names. For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.

**Conditions**

- For nonasset rows with serials retain list inputs or split comma and newline text into trimmed nonempty names.
- For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.

**Steps**

1. For nonasset rows with serials retain list inputs or split comma and newline text into trimmed nonempty names.
2. For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.

**Edge cases**

- For nonempty lists overwrite matching Serial No purchase rates with row valuation rate.
- The update covers every row of the receipt document, not only the rows on the voucher, and also runs on cancellation, writing the recalculated rate back.

**Evidence** [landed_cost_voucher.py L590–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L590-L600) `LandedCostVoucher.update_rate_in_serial_no_for_non_asset_items`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [landed_cost_voucher.py L529–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L529-L533) `LandedCostVoucher.update_landed_cost`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_voucher_for_serialized_item`, `TestLandedCostVoucher.test_serialized_lcv_delivered`

---

<a id="e-stk-rcpt-dlv-132"></a>

### E-STK-RCPT-DLV-132 · Vendor balance lookup

`permission` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.LandedCostVoucher.get_vendor_invoice_amount` · applies to Landed Cost Voucher · confidence high

Require invoice read access. Query eligible invoices by name and company and return first unclaimed amount or zero.

**Conditions**

- Require invoice read access.

**Refused when**

- Inaccessible invoice prevents lookup.

**Edge cases**

- Query eligible invoices by name and company and return first unclaimed amount or zero.

**Evidence** [landed_cost_voucher.py L603–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L603-L605) `LandedCostVoucher.get_vendor_invoice_amount`; [landed_cost_voucher.py L722–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L722-L724) `get_unclaimed_amount`

**Tests cited** `TestLandedCostVoucher.test_vendor_invoice_row_without_amount_claims_unclaimed_amount`

---

<a id="e-stk-rcpt-dlv-133"></a>

### E-STK-RCPT-DLV-133 · Receipt access

`permission` · trigger `called-by:LandedCostVoucher.get_items_from_purchase_receipts` · applies to Landed Cost Voucher · confidence high

Whitelist Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry before requiring select rights on the named record.

**Conditions**

- Whitelist Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry before requiring select rights on the named record.

**Refused when**

- Unsupported receipt type is refused.
- Denied selection prevents receipt access.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `LandedCostVoucher.get_items_from_purchase_receipts`, `LandedCostVoucher.get_receipt_document_details`.

**Evidence** [landed_cost_voucher.py L608–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L608-L612) `check_receipt_document_access`; [landed_cost_voucher.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L24-L24) `<module>`

**Tests cited** `TestLandedCostVoucher.test_receipt_reads_need_document_access`, `TestLandedCostVoucher.test_get_items_needs_receipt_access`

---

<a id="e-stk-rcpt-dlv-134"></a>

### E-STK-RCPT-DLV-134 · Eligible cost rows

`integration` · trigger `called-by:get_items_from_purchase_receipts` · applies to Landed Cost Voucher · confidence high

Join Stock Entry Detail or corresponding receipt Item children to Item by code. Filter named parent and stock or fixed asset items. Order by child index and return identity, quantity, description, cost center and origin.

**Steps**

1. Join Stock Entry Detail or corresponding receipt Item children to Item by code.
2. Filter named parent and stock or fixed asset items.
3. Order by child index and return identity, quantity, description, cost center and origin.

**Evidence** [landed_cost_voucher.py L615–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L615-L641) `get_pr_items`

**Tests cited** `TestLandedCostVoucher.test_stock_manager_gets_items_from_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-135"></a>

### E-STK-RCPT-DLV-135 · Cost row valuation

`calculation` · trigger `called-by:get_items_from_purchase_receipts` · applies to Landed Cost Voucher · confidence high

For Subcontracting Receipt exclude populated secondary or valuation types and use rate and amount. For Stock Entry use finished rows only with basic rate and amount. For other sources use base net rate and amount plus fixed asset flag.

**Conditions**

- For Subcontracting Receipt exclude populated secondary or valuation types and use rate and amount.
- For Stock Entry use finished rows only with basic rate and amount.
- For other sources use base net rate and amount plus fixed asset flag.

**Steps**

1. For Subcontracting Receipt exclude populated secondary or valuation types and use rate and amount.
2. For Stock Entry use finished rows only with basic rate and amount.
3. For other sources use base net rate and amount plus fixed asset flag.

**Evidence** [landed_cost_voucher.py L643–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L643-L667) `get_pr_items`

**Tests cited** `TestLandedCostVoucher.test_landed_cost_uses_discounted_purchase_values`, `TestLandedCostVoucher.test_lcv_for_work_order_scr`

---

<a id="e-stk-rcpt-dlv-136"></a>

### E-STK-RCPT-DLV-136 · Vendor search

`permission` · trigger `api:erpnext.stock.doctype.landed_cost_voucher.landed_cost_voucher.get_vendor_invoices` · applies to Landed Cost Voucher · confidence high

Without invoice read return empty. Intersect eligible invoices with permission-visible names and optionally filter name containing text. Only a truthy start argument applies page length and offset. Return lists without explicit order.

**Conditions**

- Without invoice read return empty.
- Intersect eligible invoices with permission-visible names and optionally filter name containing text.
- Only a truthy start argument applies page length and offset.
- Return lists without explicit order.

**Refused when**

- Case-insensitive initial select, delete or update text causes invalid-search refusal.

**Edge cases**

- Without invoice read return empty.

**Evidence** [landed_cost_voucher.py L672–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L672-L691) `get_vendor_invoices`

**Tests cited** `TestLandedCostVoucher.test_get_vendor_invoices_runs`, `TestLandedCostVoucher.test_vendor_invoice_search_applies_company_user_permission`

---

<a id="e-stk-rcpt-dlv-137"></a>

### E-STK-RCPT-DLV-137 · Residual absorption

`calculation` · trigger `called-by:LandedCostVoucher.distribute_charges` · applies to Landed Cost Voucher · confidence high

Visit eligible items in reverse until difference vanishes. Use sign negative for negative charges and positive otherwise. Apply the entire same-direction difference, otherwise clamp subtraction to signed available share. Round both updated charge and remaining difference each iteration at supplied precision.

**Conditions**

- Visit eligible items in reverse until difference vanishes.
- Use sign negative for negative charges and positive otherwise.
- Apply the entire same-direction difference, otherwise clamp subtraction to signed available share.

**Steps**

1. Visit eligible items in reverse until difference vanishes.
2. Use sign negative for negative charges and positive otherwise.
3. Apply the entire same-direction difference, otherwise clamp subtraction to signed available share.
4. Round both updated charge and remaining difference each iteration at supplied precision.

**Edge cases**

- Use sign negative for negative charges and positive otherwise.
- Apply the entire same-direction difference, otherwise clamp subtraction to signed available share.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `LandedCostVoucher.distribute_charges`, `LandedCostVoucher.validate_applicable_charges_for_item`.

**Formula**

adjustment = diff when diff × sign &gt; 0, otherwise sign × maximum of signed diff and negative signed share

**Evidence** [landed_cost_voucher.py L694–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L694-L703) `absorb_rounding_difference`

**Tests cited** `TestLandedCostVoucher.test_small_charge_distribution_has_no_negative_share`, `TestLandedCostVoucher.test_manual_rounding_difference_keeps_shares_non_negative`, `TestLandedCostVoucher.test_landed_cost_remainder_never_turns_an_item_negative`

---

<a id="e-stk-rcpt-dlv-138"></a>

### E-STK-RCPT-DLV-138 · Unclaimed invoice population

`calculation` · trigger `called-by:get_unclaimed_amount` · applies to Landed Cost Voucher · confidence high

Join submitted same-company invoices to children and nonstock items. Exclude subcontracted invoices, returns and stock updating invoices. Restrict name when given and retain positive unclaimed amounts only. Multiple eligible children can repeat a name. The unclaimed amount equals the invoice base total less the stored claimed landed cost.

**Conditions**

- Exclude subcontracted invoices, returns and stock updating invoices.
- Restrict name when given and retain positive unclaimed amounts only.

**Steps**

1. Join submitted same-company invoices to children and nonstock items.
2. Exclude subcontracted invoices, returns and stock updating invoices.
3. Restrict name when given and retain positive unclaimed amounts only.
4. Multiple eligible children can repeat a name.
5. The unclaimed amount equals the invoice base total less the stored claimed landed cost.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_unclaimed_amount`, `get_vendor_invoices`.

**Formula**

`unclaimed_amount` = `base_total` − `claimed_landed_cost_amount`

**Evidence** [landed_cost_voucher.py L727–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L727-L756) `get_vendor_invoice_query`

**Tests cited** `TestLandedCostVoucher.test_get_vendor_invoices_runs`, `TestLandedCostVoucher.test_vendor_invoice_claims_add_up_and_are_capped`

---

<a id="e-stk-rcpt-dlv-139"></a>

### E-STK-RCPT-DLV-139 · Charge dimensions

`defaulting` · trigger `called-by:get_row_dimensions` · applies to Landed Cost Voucher · confidence high

For cost center, project and accounting dimensions choose charge value then voucher item value then null. Custom overrides keep only truthy dimensions excluding cost center and project.

**Conditions**

- For cost center, project and accounting dimensions choose charge value then voucher item value then null.
- Custom overrides keep only truthy dimensions excluding cost center and project.

**Steps**

1. For cost center, project and accounting dimensions choose charge value then voucher item value then null.
2. Custom overrides keep only truthy dimensions excluding cost center and project.

**Edge cases**

- For cost center, project and accounting dimensions choose charge value then voucher item value then null.

**Evidence** [landed_cost_voucher.py L759–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L759-L764) `get_lcv_dimension_fields`; [landed_cost_voucher.py L767–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L767-L770) `get_row_dimensions`; [landed_cost_voucher.py L773–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L773-L778) `get_custom_dimension_overrides`

**Tests cited** `TestLandedCostVoucherAccountingDimensions.test_charge_row_dimension_reaches_gl_entry`, `TestLandedCostVoucherAccountingDimensions.test_charge_row_cost_center_and_project_override_receipt_item`, `TestLandedCostVoucherAccountingDimensions.test_blank_charge_row_falls_back_to_receipt_item`, `TestLandedCostVoucherAccountingDimensions.test_charge_rows_on_same_account_with_different_dimensions_stay_separate`

---

<a id="e-stk-rcpt-dlv-140"></a>

### E-STK-RCPT-DLV-140 · Landed Cost Voucher · total charges and recalculation triggers

`calculation` · trigger `client` · applies to Landed Cost Voucher · confidence high

Changing a charge `amount` sets `total_taxes_and_charges` to the unrounded sum of all charge rows' `base_amount` and redistributes the charges over the items. Changing `distribute_charges_based_on` or removing an item row redistributes without recomputing the total. Fetching items from receipts also redistributes when the server call returns.

**Refused when**

- Fetching items is not started when no receipt row has been entered; the user is asked to enter one.

**Open questions**

- The voucher handler for `amount` and the row handler that refreshes `base_amount` react to the same change; their order is decided by the framework, so the total may be computed before the new base amount is written.

**Formula**

`total_taxes_and_charges` = sum(`base_amount`)

**Evidence** [landed_cost_voucher.js L47–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L47-L73) `<module>`; [landed_cost_voucher.js L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L135-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-141"></a>

### E-STK-RCPT-DLV-141 · Landed Cost Voucher · browser allocation of charges to items

`calculation` · trigger `client` · applies to Landed Cost Voucher · confidence high

When there are charge rows and the basis is not Distribute Manually, the item field named by the lower-cased `distribute_charges_based_on` is summed and the sum rounded to that field's precision. Each item's `applicable_charges` is its basis times `total_taxes_and_charges` divided by that sum, rounded to the precision of `applicable_charges`. The rounding difference is then absorbed starting from the last row and moving backward: a difference in the same direction as the total goes entirely to the first row visited, and an opposite difference reduces each row by at most its own share.

**Conditions**

- The voucher has at least one charge row.

**Edge cases**

- When the basis sum is 0, every item's charges are set to 0 and, if there are items, a red alert says the charges cannot be distributed.
- With Distribute Manually or with no charge rows nothing is changed.

**Formula**

`applicable_charges` = round(item basis value * `total_taxes_and_charges` / `total_item_cost`); `diff` = round(total - `total_charges`)

**Evidence** [landed_cost_voucher.js L75–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L75-L134) `<module>`

---

<a id="e-stk-rcpt-dlv-142"></a>

### E-STK-RCPT-DLV-142 · Landed Cost Voucher · receipt and vendor invoice choices and fetches

`defaulting` · trigger `client` · applies to Landed Cost Voucher · confidence high

Receipt choices are submitted documents of the voucher's company of the chosen `receipt_document_type`; a Purchase Invoice must also have `update_stock` set and a Stock Entry must have purpose Manufacture or Repack. Vendor invoices are searched with `get_vendor_invoices` for the company. Choosing a receipt merges the result of `get_receipt_document_details` into its row, and choosing a vendor invoice merges the result of `get_vendor_invoice_amount`.

**Evidence** [landed_cost_voucher.js L156–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.js#L156-L233) `<module>`

---

<a id="e-stk-rcpt-dlv-143"></a>

### E-STK-RCPT-DLV-143 · Bin snapshot

`defaulting` · trigger `called-by:PackedItem.set_actual_and_projected_qty` · applies to Packed Item · confidence high

Use item and warehouse to read actual and projected Bin quantities. Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Conditions**

- Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Steps**

1. Use item and warehouse to read actual and projected Bin quantities.
2. Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Edge cases**

- Missing bins give zero on the child and an empty mapping in the lookup helper, which otherwise takes the first match.

**Porting notes**

- No caller of `set_actual_and_projected_qty` was found in the application; packing reads the Bin through `get_packed_item_bin_qty` instead ([E-STK-RCPT-DLV-162](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-162)).

**Evidence** [packed_item.py L69–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L69-L78) `PackedItem.set_actual_and_projected_qty`; [packed_item.py L764–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L764-L772) `get_packed_item_bin_qty`

**Tests cited** `TestDeliveryNote.test_bin_details_of_packed_item`

---

<a id="e-stk-rcpt-dlv-144"></a>

### E-STK-RCPT-DLV-144 · Packing eligibility

`automation` · trigger `validate, called-by:SalesOrder, Quotation, DeliveryNote and SalesInvoice validation, Update Items and order mapping` · applies to Packed Item · confidence high

Skip subcontracted documents and `update_after_submit` actions. Enable child pricing only without `return_against` and with `editable_bundle_item_rates`. Index stale rows, fetch order rows unless supplied, retrieve past returns only on returns and decide reset. Process only enabled bundles matching `new_item_code`.

**Conditions**

- Skip subcontracted documents and `update_after_submit` actions.
- Enable child pricing only without `return_against` and with `editable_bundle_item_rates`.
- Index stale rows, fetch order rows unless supplied, retrieve past returns only on returns and decide reset.
- Process only enabled bundles matching `new_item_code`.

**Steps**

1. Skip subcontracted documents and `update_after_submit` actions.
2. Enable child pricing only without `return_against` and with `editable_bundle_item_rates`.
3. Index stale rows, fetch order rows unless supplied, retrieve past returns only on returns and decide reset.
4. Process only enabled bundles matching `new_item_code`.

**Settings**

- Selling Settings `editable_bundle_item_rates` permits pricing from children. The schema defaults `editable_bundle_item_rates` to disabled.

**Edge cases**

- Skip subcontracted documents and `update_after_submit` actions.
- A Sales Invoice that does not update stock does not run this; its packed rows are cleared instead.

**Evidence** [packed_item.py L81–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L108) `make_packing_list`; [packed_item.py L184–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L184-L185) `is_product_bundle`; [selling_settings.json L205–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L205-L213) `<module>`; [sales_order.py L321–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L321-L321) `SalesOrder.validate`; [delivery_note.py L329–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L329-L329) `DeliveryNote.validate`; [quotation.py L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L166-L166) `Quotation.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [accounts_controller.py L5385–5389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5385-L5389) `update_child_qty_rate`

**Tests cited** `TestPackedItem.test_adding_bundle_item`, `TestPackedItem.test_return_keeps_bundle_rate_of_original`

---

<a id="e-stk-rcpt-dlv-145"></a>

### E-STK-RCPT-DLV-145 · Packing sequence

`automation` · trigger `validate` · applies to Packed Item · confidence high

For every component occurrence use one row per pick location or one without location. Reuse or create, apply basic fields then split return override, stock and price, then location overrides. Accumulate eligible prices only for nonzero parent quantities. Remove unused picks only without reset and apply accumulated rates when present.

**Conditions**

- For every component occurrence use one row per pick location or one without location.
- Accumulate eligible prices only for nonzero parent quantities.
- Remove unused picks only without reset and apply accumulated rates when present.

**Steps**

1. For every component occurrence use one row per pick location or one without location.
2. Reuse or create, apply basic fields then split return override, stock and price, then location overrides.
3. Accumulate eligible prices only for nonzero parent quantities.
4. Remove unused picks only without reset and apply accumulated rates when present.

**Edge cases**

- When the table is not reset, earlier packed rows that no component consumes stay on the document unless they belong to a row linked to a Pick List (for example after the bundle definition changed).

**Evidence** [packed_item.py L105–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L105-L144) `make_packing_list`

**Tests cited** `TestPackedItem.test_updating_bundle_item`, `TestPackedItem.test_zero_qty_bundle_row_keeps_its_rate`, `TestPackedItem.test_returning_partial_bundles`

---

<a id="e-stk-rcpt-dlv-146"></a>

### E-STK-RCPT-DLV-146 · Bundle components

`integration` · trigger `called-by:get_kept_packed_items` · applies to Packed Item · confidence high

Read component code, quantity, unit and description from enabled bundles joined by parent with matching new item, ordered by component index. Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Conditions**

- Read component code, quantity, unit and description from enabled bundles joined by parent with matching new item, ordered by component index.
- Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Steps**

1. Read component code, quantity, unit and description from enabled bundles joined by parent with matching new item, ordered by component index.
2. Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Edge cases**

- Pair against a copy of source rows keyed by own name for Sales Order or resolved source otherwise.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_kept_packed_items`, `make_packing_list`.

**Evidence** [packed_item.py L147–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L147-L153) `get_bundle_components`; [packed_item.py L250–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L250-L267) `get_product_bundle_items`

**Tests cited** `TestPackedItem.test_updating_bundle_with_a_repeated_component`

---

<a id="e-stk-rcpt-dlv-147"></a>

### E-STK-RCPT-DLV-147 · Surviving components

`integration` · trigger `called-by:get_kept_packed_items, called-by:get_current_packed_items` · applies to Packed Item · confidence high

For item codes represented as packed parents, pair components with order rows. Consume the first reusable packed row per occurrence, yielding that row, parent and stock quantity per unit in the retained unit. Skip unmatched occurrences.

**Conditions**

- For item codes represented as packed parents, pair components with order rows.
- Skip unmatched occurrences.

**Steps**

1. For item codes represented as packed parents, pair components with order rows.
2. Consume the first reusable packed row per occurrence, yielding that row, parent and stock quantity per unit in the retained unit.
3. Skip unmatched occurrences.

**Edge cases**

- Skip unmatched occurrences.

**Evidence** [packed_item.py L156–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L156-L181) `get_kept_packed_items`; [get_item_details.py L479–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L479-L485) `get_current_packed_items`

**Tests cited** `TestDeliveryNote.test_auto_set_batch_counts_a_packed_item_at_its_bundle_row_qty_now`, `TestDeliveryNote.test_auto_set_batch_skips_a_packed_item_of_a_removed_bundle_row`

---

<a id="e-stk-rcpt-dlv-148"></a>

### E-STK-RCPT-DLV-148 · Reuse index

`data-model` · trigger `called-by:get_kept_packed_items` · applies to Packed Item · confidence high

Group existing children in order by parent code, component code and parent row name. For new documents use the linked packed name or null instead. Discard unlinked new groups whose size differs from required component occurrences across all items.

**Conditions**

- For new documents use the linked packed name or null instead.

**Edge cases**

- For new documents use the linked packed name or null instead.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_kept_packed_items`, `make_packing_list`.

**Evidence** [packed_item.py L188–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L188-L223) `get_indexed_packed_items_table`

**Tests cited** `TestPackedItem.test_newly_mapped_doc_packed_items`, `TestPackedItem.test_newly_mapped_doc_with_removed_bundle_row`

---

<a id="e-stk-rcpt-dlv-149"></a>

### E-STK-RCPT-DLV-149 · Reset decision

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed. Preserve the table otherwise and return whether reset occurred.

**Conditions**

- Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed.
- Preserve the table otherwise and return whether reset occurred.

**Steps**

1. Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed.
2. Preserve the table otherwise and return whether reset occurred.

**Edge cases**

- Clear packed rows when no saved snapshot exists or the ordered list of item name and code pairs changed.
- Preserve the table otherwise and return whether reset occurred.

**Evidence** [packed_item.py L226–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L226-L247) `reset_packing_list`

**Tests cited** `TestPackedItem.test_updating_bundle_item`, `TestPackedItem.test_recurring_bundle_item`

---

<a id="e-stk-rcpt-dlv-150"></a>

### E-STK-RCPT-DLV-150 · Row identity

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Consume one matching stale row by location preference or append a fresh row. On reset reappend reused rows with index cleared and, only on new documents, name cleared. Write source packed link. Enable reservation when parent requests it and document or row is new.

**Conditions**

- On reset reappend reused rows with index cleared and, only on new documents, name cleared.
- Enable reservation when parent requests it and document or row is new.

**Steps**

1. Consume one matching stale row by location preference or append a fresh row.
2. On reset reappend reused rows with index cleared and, only on new documents, name cleared.
3. Write source packed link.
4. Enable reservation when parent requests it and document or row is new.

**Evidence** [packed_item.py L270–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L270-L305) `add_packed_item_row`

**Tests cited** `TestPackedItem.test_updating_bundle_with_a_repeated_component`, `TestPackingSlipReferences.test_packed_item_names_survive_delivery_note_edit`

---

<a id="e-stk-rcpt-dlv-151"></a>

### E-STK-RCPT-DLV-151 · Stale key

`defaulting` · trigger `called-by:add_packed_item_row` · applies to Packed Item · confidence high

For new documents prefer a nonempty bucket matching parent, component and linked packed name when supplied. Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Conditions**

- For new documents prefer a nonempty bucket matching parent, component and linked packed name when supplied.
- Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Steps**

1. For new documents prefer a nonempty bucket matching parent, component and linked packed name when supplied.
2. Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Edge cases**

- Otherwise look up the same codes with null for new documents or parent row name for saved ones.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `add_packed_item_row`, `get_kept_packed_items`.

**Evidence** [packed_item.py L308–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L308-L313) `get_stale_packed_rows`; [packed_item.py L316–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L316-L323) `get_packed_item_key`

**Tests cited** `TestPackedItem.test_newly_mapped_doc_with_removed_bundle_row`

---

<a id="e-stk-rcpt-dlv-152"></a>

### E-STK-RCPT-DLV-152 · Location identity

`calculation` · trigger `called-by:add_packed_item_row` · applies to Packed Item · confidence high

Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty. Split trimmed serial text on commas and newlines ignoring blanks. Default to first row without location or match.

**Conditions**

- Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty.
- Default to first row without location or match.

**Steps**

1. Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty.
2. Split trimmed serial text on commas and newlines ignoring blanks.
3. Default to first row without location or match.

**Edge cases**

- Prefer first stale row sharing any case-insensitive serial or matching warehouse and batch with falsy batch normalized to empty.

**Evidence** [packed_item.py L326–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L326-L330) `get_stale_row_idx`; [packed_item.py L347–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L347-L354) `is_packed_from`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestDeliveryNote.test_bundle_rows_of_a_repeated_serialized_component_get_their_own_serial_nos`

---

<a id="e-stk-rcpt-dlv-153"></a>

### E-STK-RCPT-DLV-153 · Picked rate

`state` · trigger `called-by:set_incoming_rate_from_bundle, called-by:get_serial_and_batch_bundle, called-by:StockController.create_auto_picked_bundle` · applies to Packed Item · confidence high

Persist bundle average rounded at incoming rate precision unless cached Item has serial numbers with individual valuation disabled. In that case leave the rate unchanged.

**Conditions**

- Persist bundle average rounded at incoming rate precision unless cached Item has serial numbers with individual valuation disabled.

**Steps**

1. Persist bundle average rounded at incoming rate precision unless cached Item has serial numbers with individual valuation disabled.
2. In that case leave the rate unchanged.

**Settings**

- Item `use_serial_no_wise_valuation` controls individual rates on serialized items. The schema defaults `use_serial_no_wise_valuation` to enabled.

**Edge cases**

- In that case leave the rate unchanged.
- The outward bundle routine calls it for whatever row it made a bundle for, so ordinary item rows receive the rate too; the picking routine calls it only for packed rows.

**Evidence** [packed_item.py L333–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L333-L337) `set_incoming_rate_from_bundle`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [item.json L547–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L547-L555) `<module>`; [selling_controller.py L1522–1524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1522-L1524) `get_serial_and_batch_bundle`; [stock_controller.py L648–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L648-L652) `StockController.create_auto_picked_bundle`

**Tests cited** `TestDeliveryNote.test_packed_item_incoming_rate_is_of_the_batch_picked_on_submit`, `TestDeliveryNote.test_packed_item_incoming_rate_of_serial_nos_valued_as_a_pool`

---

<a id="e-stk-rcpt-dlv-154"></a>

### E-STK-RCPT-DLV-154 · Location criteria

`defaulting` · trigger `called-by:get_location_filters, called-by:get_returned_qty_by_delivered_packed_item, called-by:update_rate_on_delivery_and_sales_return` · applies to Packed Item · confidence high

Identify rows by `serial_and_batch_bundle` alone when populated, otherwise by warehouse alone.

**Conditions**

- Identify rows by `serial_and_batch_bundle` alone when populated, otherwise by warehouse alone.

**Edge cases**

- Identify rows by `serial_and_batch_bundle` alone when populated, otherwise by warehouse alone.

**Evidence** [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`; [stock_ledger.py L2358–2363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2358-L2363) `update_entries_after.update_rate_on_delivery_and_sales_return`; [sales_and_purchase_return.py L1324–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1324-L1328) `get_returned_qty_by_delivered_packed_item`

---

<a id="e-stk-rcpt-dlv-155"></a>

### E-STK-RCPT-DLV-155 · Remove unused locations

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Remove leftover indexed children only if their parent detail name is among current item rows linked to a pick list.

**Conditions**

- Remove leftover indexed children only if their parent detail name is among current item rows linked to a pick list.

**Evidence** [packed_item.py L357–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L357-L363) `remove_unused_pick_list_rows`

---

<a id="e-stk-rcpt-dlv-156"></a>

### E-STK-RCPT-DLV-156 · Component master

`integration` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Read the first matching Item left joined to company Item Default for name, stock flag, description, stock unit, valuation rate and default warehouse. No missing-item fallback is provided.

**Conditions**

- Read the first matching Item left joined to company Item Default for name, stock flag, description, stock unit, valuation rate and default warehouse.

**Steps**

1. Read the first matching Item left joined to company Item Default for name, stock flag, description, stock unit, valuation rate and default warehouse.
2. No missing-item fallback is provided.

**Edge cases**

- No missing-item fallback is provided.

**Evidence** [packed_item.py L366–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L366-L383) `get_packed_item_details`

---

<a id="e-stk-rcpt-dlv-157"></a>

### E-STK-RCPT-DLV-157 · Basic component fields

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Copy parent code and name or index, component code and master name and stock unit. Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Conditions**

- Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Steps**

1. Copy parent code and name or index, component code and master name and stock unit.
2. Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Edge cases**

- Set packed quantity, copy parent conversion and supplier-delivery flag, filling only missing description from component.

**Evidence** [packed_item.py L386–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L386-L397) `update_packed_item_basic_data`; [packed_item.py L400–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L400-L406) `get_packed_qty`

**Tests cited** `TestPackedItem.test_adding_bundle_item`

---

<a id="e-stk-rcpt-dlv-158"></a>

### E-STK-RCPT-DLV-158 · Component demand

`calculation` · trigger `called-by:get_pick_list_locations` · applies to Packed Item · confidence high

Multiply numeric component quantity by its stock conversion then apply order ratio protection. Multiply that result by parent stock quantity and round once to Packed Item quantity precision.

**Steps**

1. Multiply numeric component quantity by its stock conversion then apply order ratio protection.
2. Multiply that result by parent stock quantity and round once to Packed Item quantity precision.

**Edge cases**

- The same per-unit component quantity is also used for return validation, pick lists and the valuation rate shown for a bundle.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_pick_list_locations`, `update_packed_item_basic_data`.

**Formula**

qty = rounded component stock per unit × parent `stock_qty`

**Evidence** [packed_item.py L400–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L400-L406) `get_packed_qty`; [packed_item.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L409-L413) `get_component_stock_qty_per_unit`; [sales_and_purchase_return.py L376–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L376-L377) `validate_returned_bundle_components`; [pick_list.py L1084–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1084-L1086) `PickList._get_product_bundle_qty_map`; [get_item_details.py L313–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L313-L319) `set_valuation_rate`

**Tests cited** `TestPackedItem.test_component_uom_is_converted_to_stock_qty`, `TestPackedItem.test_update_items_packs_exact_component_qty_on_qty_increase`

---

<a id="e-stk-rcpt-dlv-159"></a>

### E-STK-RCPT-DLV-159 · Preserve ordered ratio

`calculation` · trigger `called-by:get_component_stock_qty_per_unit` · applies to Packed Item · confidence high

Only with a truthy saved per-unit ratio, multiply current ratio by ordered stock quantity and round at Packed Item quantity precision. Substitute saved ratio only when this differs from numeric ordered component quantity.

**Conditions**

- Only with a truthy saved per-unit ratio, multiply current ratio by ordered stock quantity and round at Packed Item quantity precision.
- Substitute saved ratio only when this differs from numeric ordered component quantity.

**Steps**

1. Only with a truthy saved per-unit ratio, multiply current ratio by ordered stock quantity and round at Packed Item quantity precision.
2. Substitute saved ratio only when this differs from numeric ordered component quantity.

**Formula**

`ordered_qty` = rounded `qty_per_unit` × `order_stock_qty`

**Evidence** [packed_item.py L416–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L416-L426) `get_ordered_qty_per_unit`

**Tests cited** `TestPackedItem.test_update_items_keeps_ordered_component_qty_after_uom_change`, `TestPackedItem.test_update_items_packs_exact_component_qty_on_qty_increase`

---

<a id="e-stk-rcpt-dlv-160"></a>

### E-STK-RCPT-DLV-160 · Unit factor

`calculation` · trigger `called-by:get_component_stock_qty_per_unit` · applies to Packed Item · confidence high

Use one for absent or matching unit or unknown item. Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one. Fall back to general unit conversion then one for missing or zero. Strict missing-factor refusal is not requested.

**Conditions**

- Use one for absent or matching unit or unknown item.
- Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one.
- Fall back to general unit conversion then one for missing or zero.

**Steps**

1. Use one for absent or matching unit or unknown item.
2. Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one.
3. Fall back to general unit conversion then one for missing or zero.
4. Strict missing-factor refusal is not requested.

**Edge cases**

- Use one for absent or matching unit or unknown item.
- Otherwise search item and optional variant parent with same stock unit and requested conversion, ordering by variant-parent flag ascending and taking one.
- Fall back to general unit conversion then one for missing or zero.
- Strict missing-factor refusal is not requested.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_component_stock_qty_per_unit`, `get_items_from_product_bundle`.

**Evidence** [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

**Tests cited** `TestPackedItem.test_component_uom_is_converted_to_stock_qty`, `TestPackedItem.test_get_items_from_product_bundle_converts_component_uom`

---

<a id="e-stk-rcpt-dlv-161"></a>

### E-STK-RCPT-DLV-161 · Component warehouse

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For nonreturns inherit source warehouse if reserved or child warehouse missing. Except for reserved nonreturns follow a changed parent warehouse when still on its saved warehouse. If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Conditions**

- For nonreturns inherit source warehouse if reserved or child warehouse missing.
- Except for reserved nonreturns follow a changed parent warehouse when still on its saved warehouse.
- If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Steps**

1. For nonreturns inherit source warehouse if reserved or child warehouse missing.
2. Except for reserved nonreturns follow a changed parent warehouse when still on its saved warehouse.
3. If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Edge cases**

- For nonreturns inherit source warehouse if reserved or child warehouse missing.
- If empty prefer populated parent for point of sale, stock items or missing default, else item default.

**Evidence** [packed_item.py L436–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L436-L454) `update_packed_item_stock_data`; [packed_item.py L467–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L467-L473) `is_on_old_row_warehouse`

**Tests cited** `TestPackedItem.test_packed_items_follow_a_changed_bundle_row_warehouse`, `TestPackedItem.test_return_keeps_packed_item_warehouse`, `TestPackedItem.test_mapped_docs_keep_order_packed_item_warehouse`, `TestPackedItem.test_amended_order_keeps_packed_item_warehouse`

---

<a id="e-stk-rcpt-dlv-162"></a>

### E-STK-RCPT-DLV-162 · Component stock flags

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Fill absent target warehouse from parent and clear reservation for nonstock items. Set numeric actual and projected quantities from first matching component warehouse bin or zero. Copy Stock Settings `use_serial_batch_fields`.

**Conditions**

- Fill absent target warehouse from parent and clear reservation for nonstock items.

**Steps**

1. Fill absent target warehouse from parent and clear reservation for nonstock items.
2. Set numeric actual and projected quantities from first matching component warehouse bin or zero.
3. Copy Stock Settings `use_serial_batch_fields`.

**Settings**

- Stock Settings `use_serial_batch_fields` selects legacy entry fields. The schema defaults `use_serial_batch_fields` to enabled.

**Edge cases**

- Fill absent target warehouse from parent and clear reservation for nonstock items.
- Set numeric actual and projected quantities from first matching component warehouse bin or zero.

**Evidence** [packed_item.py L455–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L455-L464) `update_packed_item_stock_data`; [packed_item.py L764–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L764-L772) `get_packed_item_bin_qty`; [stock_settings.json L411–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L417) `<module>`

**Tests cited** `TestDeliveryNote.test_use_serial_batch_fields_for_packed_items`

---

<a id="e-stk-rcpt-dlv-163"></a>

### E-STK-RCPT-DLV-163 · Component source links

`defaulting` · trigger `called-by:get_kept_packed_items` · applies to Packed Item · confidence high

Collect distinct nonblank `so_detail` references for normal packing. For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order. Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Conditions**

- Collect distinct nonblank `so_detail` references for normal packing.
- For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order.
- Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Steps**

1. Collect distinct nonblank `so_detail` references for normal packing.
2. For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order.
3. Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Edge cases**

- For returns use `dn_detail` on Delivery Note or normalized document type plus item suffix for others, reading that document type instead of Sales Order.
- Link matched packed names except on Sales Order via `return_against_packed_item` on returns or `sales_order_packed_item` otherwise.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_kept_packed_items`, `get_order_packed_item_pairs`, `make_packing_list`.

**Evidence** [packed_item.py L476–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L476-L482) `get_order_packed_items`; [packed_item.py L485–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L485-L488) `get_linked_packed_item`; [packed_item.py L491–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L491-L492) `get_packed_item_link_field`; [packed_item.py L495–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L495-L501) `get_order_row`

**Tests cited** `TestPackedItem.test_returning_full_bundles`, `TestPackedItem.test_mapped_docs_keep_order_packed_item_warehouse`

---

<a id="e-stk-rcpt-dlv-164"></a>

### E-STK-RCPT-DLV-164 · Ordered component ratios

`calculation` · trigger `called-by:get_order_packed_items` · applies to Packed Item · confidence high

Return empty without source rows. Join packed rows of specified parent type and source detail names to that type’s item rows. Group by detail in packed index order retaining names, parent and component codes, warehouse, reservation, packed and picked quantities and sales order component. Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Conditions**

- Return empty without source rows.
- Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Steps**

1. Return empty without source rows.
2. Join packed rows of specified parent type and source detail names to that type’s item rows.
3. Group by detail in packed index order retaining names, parent and component codes, warehouse, reservation, packed and picked quantities and sales order component.
4. Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Edge cases**

- Return empty without source rows.
- Divide packed quantity by parent stock quantity or use zero for zero denominator.

**Formula**

`qty_per_unit` = qty / `order_stock_qty` when nonzero

**Evidence** [packed_item.py L504–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L504-L537) `get_packed_items_of_order_rows`

**Tests cited** `TestPackedItem.test_update_items_keeps_ordered_component_qty_after_uom_change`

---

<a id="e-stk-rcpt-dlv-165"></a>

### E-STK-RCPT-DLV-165 · Match duplicate components

`integration` · trigger `called-by:get_component_order_rows, called-by:validate_returned_bundle_components` · applies to Packed Item · confidence high

Consume the first matching parent and component per occurrence. On returns group deliveries by order packed link or own name, consume group leaders and expand each matched group to all locations. Retain one empty pairing for misses.

**Conditions**

- Retain one empty pairing for misses.

**Steps**

1. Consume the first matching parent and component per occurrence.
2. On returns group deliveries by order packed link or own name, consume group leaders and expand each matched group to all locations.
3. Retain one empty pairing for misses.

**Edge cases**

- Retain one empty pairing for misses.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_component_order_rows`, `get_order_packed_item_pairs`.

**Evidence** [packed_item.py L540–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L540-L544) `pop_order_packed_item`; [packed_item.py L547–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L547-L569) `get_component_order_rows`; [sales_and_purchase_return.py L365–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L365-L367) `validate_returned_bundle_components`

**Tests cited** `TestPackedItem.test_updating_bundle_with_a_repeated_component`, `TestPackedItem.test_returning_partial_bundles`

---

<a id="e-stk-rcpt-dlv-166"></a>

### E-STK-RCPT-DLV-166 · Pair existing rows

`integration` · trigger `called-by:get_order_packed_item_pairs, called-by:set_serial_batch_for_bundle_reservation, called-by:SellingController reservation update` · applies to Packed Item · confidence high

For each item match packed parent detail to name or index. Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list. Emit only matched pairs.

**Conditions**

- For each item match packed parent detail to name or index.
- Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list.
- Emit only matched pairs.

**Steps**

1. For each item match packed parent detail to name or index.
2. Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list.
3. Emit only matched pairs.

**Edge cases**

- Prefer source packed lookup by explicit link allowing reuse, otherwise consume next matching occurrence from the source list.

**Evidence** [packed_item.py L572–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L572-L590) `get_order_packed_item_pairs`; [sales_order.py L1467–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1467-L1467) `set_serial_batch_for_bundle_reservation`; [selling_controller.py L1240–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1240-L1243) `SellingController.update_stock_reservation_entries`

**Tests cited** `TestPackedItem.test_mapped_docs_keep_order_packed_item_warehouse`

---

<a id="e-stk-rcpt-dlv-167"></a>

### E-STK-RCPT-DLV-167 · Pick priorities

`integration` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Without a pick list or results return empty. Select Pick List Item by component, sales order detail and list plus product bundle item when source packed row exists. Order quantity descending then stably prioritize rows matching stale locations. Allocate computed demand in that order.

**Conditions**

- Without a pick list or results return empty.
- Select Pick List Item by component, sales order detail and list plus product bundle item when source packed row exists.

**Steps**

1. Without a pick list or results return empty.
2. Select Pick List Item by component, sales order detail and list plus product bundle item when source packed row exists.
3. Order quantity descending then stably prioritize rows matching stale locations.
4. Allocate computed demand in that order.

**Edge cases**

- Without a pick list or results return empty.

**Evidence** [packed_item.py L593–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L593-L627) `get_pick_list_locations`

---

<a id="e-stk-rcpt-dlv-168"></a>

### E-STK-RCPT-DLV-168 · Allocate locations

`calculation` · trigger `called-by:get_pick_list_locations` · applies to Packed Item · confidence high

For picks use picked less delivered rounded to delivered quantity precision. For each row take lesser of availability and demand, retaining positives only and rounding remaining demand at Packed Item quantity precision after each take. If none positive start first row at zero. Add all remainder to last retained row even beyond availability.

**Conditions**

- For picks use picked less delivered rounded to delivered quantity precision.
- For each row take lesser of availability and demand, retaining positives only and rounding remaining demand at Packed Item quantity precision after each take.
- If none positive start first row at zero.

**Steps**

1. For picks use picked less delivered rounded to delivered quantity precision.
2. For each row take lesser of availability and demand, retaining positives only and rounding remaining demand at Packed Item quantity precision after each take.
3. If none positive start first row at zero.
4. Add all remainder to last retained row even beyond availability.

**Edge cases**

- If none positive start first row at zero.

**Formula**

`pack_qty` = minimum of available and remaining plus final residual on last location

**Evidence** [packed_item.py L630–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L630-L633) `allocate_picked_qty`; [packed_item.py L636–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L636-L651) `allocate_qty`

---

<a id="e-stk-rcpt-dlv-169"></a>

### E-STK-RCPT-DLV-169 · Previous component returns

`calculation` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For all source packed names group submitted Packed Item rows by `return_against_packed_item` and take absolute summed quantity. Return empty without names.

**Conditions**

- For all source packed names group submitted Packed Item rows by `return_against_packed_item` and take absolute summed quantity.
- Return empty without names.

**Steps**

1. For all source packed names group submitted Packed Item rows by `return_against_packed_item` and take absolute summed quantity.
2. Return empty without names.

**Edge cases**

- Return empty without names.

**Formula**

returned = absolute sum of qty per original row

**Evidence** [packed_item.py L654–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L654-L667) `get_returned_packed_qty`

**Tests cited** `TestPackedItem.test_returning_partial_bundles`

---

<a id="e-stk-rcpt-dlv-170"></a>

### E-STK-RCPT-DLV-170 · Split component returns

`calculation` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For returns group linked rows by component object identity, skipping singleton groups. Round negative summed ratios times parent stock quantity at packed quantity precision. Allocate across delivered quantities less prior returns rounded at that precision. Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows. If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Conditions**

- For returns group linked rows by component object identity, skipping singleton groups.
- Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows.
- If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Steps**

1. For returns group linked rows by component object identity, skipping singleton groups.
2. Round negative summed ratios times parent stock quantity at packed quantity precision.
3. Allocate across delivered quantities less prior returns rounded at that precision.
4. Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows.
5. If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Edge cases**

- Round negative summed ratios times parent stock quantity at packed quantity precision.
- Initialize all results to zero, assign negative rounded allocations and add unnegated allocations to shared prior totals for subsequent rows.
- If all capacities are exhausted, any leftover demand still goes to the last selected row, or the first when no row took a positive share.

**Formula**

demand = rounded negative sum of `qty_per_unit` × `stock_qty`

**Evidence** [packed_item.py L670–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L670-L698) `get_return_qty`

**Tests cited** `TestPackedItem.test_returning_partial_bundles`, `TestPackedItem.test_returning_partial_bundle_qty`

---

<a id="e-stk-rcpt-dlv-171"></a>

### E-STK-RCPT-DLV-171 · Apply pick

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Clear serials for a location mismatch. Overwrite quantity with allocation rounded to row precision, warehouse and batch from location, then rebuild serial text.

**Conditions**

- Clear serials for a location mismatch.
- Overwrite quantity with allocation rounded to row precision, warehouse and batch from location, then rebuild serial text.

**Steps**

1. Clear serials for a location mismatch.
2. Overwrite quantity with allocation rounded to row precision, warehouse and batch from location, then rebuild serial text.

**Evidence** [packed_item.py L701–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L701-L709) `update_packed_item_with_pick_list_info`

---

<a id="e-stk-rcpt-dlv-172"></a>

### E-STK-RCPT-DLV-172 · Pick serial selection

`defaulting` · trigger `called-by:update_packed_item_with_pick_list_info` · applies to Packed Item · confidence high

Retain existing serials up to integer packed quantity. When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered. Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines. A negative integer quantity slices from the end, so the output omits that many trailing serials.

**Conditions**

- When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered.
- Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines.

**Steps**

1. Retain existing serials up to integer packed quantity.
2. When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered.
3. Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines.
4. A negative integer quantity slices from the end, so the output omits that many trailing serials.

**Edge cases**

- When short and location has serials, use all if undelivered, otherwise exclude delivered lowercase names and cap at nonnegative truncated picked less delivered.
- Append pending names absent from the original case-insensitive kept set, slice to quantity and join with newlines.
- A negative integer quantity slices from the end, so the output omits that many trailing serials.

**Evidence** [packed_item.py L712–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L712-L727) `get_packed_serial_nos`; [pick_list.py L2151–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2151-L2161) `get_pending_serial_nos`

---

<a id="e-stk-rcpt-dlv-173"></a>

### E-STK-RCPT-DLV-173 · Delivered serials

`integration` · trigger `called-by:get_packed_serial_nos` · applies to Packed Item · confidence high

Join packed rows by parent, type and detail to submitted Delivery Note and stock-updating Sales Invoice rows on this pick list and order detail. Group by order detail, component, warehouse, batch and serial text. Return lowercase serial set for matching location treating missing batch as blank.

**Conditions**

- Return lowercase serial set for matching location treating missing batch as blank.

**Steps**

1. Join packed rows by parent, type and detail to submitted Delivery Note and stock-updating Sales Invoice rows on this pick list and order detail.
2. Group by order detail, component, warehouse, batch and serial text.
3. Return lowercase serial set for matching location treating missing batch as blank.

**Edge cases**

- Return lowercase serial set for matching location treating missing batch as blank.

**Evidence** [packed_item.py L730–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L730-L736) `get_delivered_component_serial_nos`; [pick_list.py L2598–2607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2598-L2607) `get_delivered_bundle_component_qty`; [pick_list.py L2610–2651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2610-L2651) `get_delivered_packed_items`

---

<a id="e-stk-rcpt-dlv-174"></a>

### E-STK-RCPT-DLV-174 · Component pricing

`defaulting` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence medium

A packed row that already has a nonzero `rate` keeps it. Otherwise the price list rate is looked up with the row's data plus the document's company, selling price list, currency and conversion rates, using the document's `transaction_date` when the row has none; a found price is converted by `plc_conversion_rate` divided by `conversion_rate`. When no price is found, the item's `valuation_rate` is used, else 0.

**Conditions**

- Otherwise use cached item and copied component context with parent company, selling list, currencies and conversion rates, filling missing transaction date from parent.

**Steps**

1. Keep truthy rate.
2. Otherwise use cached item and copied component context with parent company, selling list, currencies and conversion rates, filling missing transaction date from parent.
3. Prefer price list result then item valuation then zero.

**Edge cases**

- Otherwise use cached item and copied component context with parent company, selling list, currencies and conversion rates, filling missing transaction date from parent.
- Prefer price list result then item valuation then zero.
- The fallback valuation rate is taken as it is, without converting it into the document currency.

**Open questions**

- Which price-list record wins competing external pricing rules?

**Evidence** [packed_item.py L739–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L739-L761) `update_packed_item_price_data`; [get_item_details.py L1320–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1320-L1330) `get_price_list_rate`

**Tests cited** `TestPackedItem.test_bundle_item_cumulative_price`

---

<a id="e-stk-rcpt-dlv-175"></a>

### E-STK-RCPT-DLV-175 · Bundle unit rate

`calculation` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

Accumulate component rate times packed quantity divided by parent transaction quantity for each parent code and detail separately. Use transaction units even when stock units differ.

**Conditions**

- Accumulate component rate times packed quantity divided by parent transaction quantity for each parent code and detail separately.
- Use transaction units even when stock units differ.

**Steps**

1. Accumulate component rate times packed quantity divided by parent transaction quantity for each parent code and detail separately.
2. Use transaction units even when stock units differ.

**Formula**

rate = sum of component rate × packed qty / parent qty

**Evidence** [packed_item.py L775–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L775-L788) `update_product_bundle_rate`

**Tests cited** `TestPackedItem.test_bundle_rate_from_components_is_per_row_uom`

---

<a id="e-stk-rcpt-dlv-176"></a>

### E-STK-RCPT-DLV-176 · Commit bundle price

`state` · trigger `called-by:make_packing_list` · applies to Packed Item · confidence high

For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount. Recalculate taxes and totals then words once if any changed.

**Conditions**

- For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount.
- Recalculate taxes and totals then words once if any changed.

**Steps**

1. For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount.
2. Recalculate taxes and totals then words once if any changed.

**Edge cases**

- For each named item with a truthy changed aggregate rate replace the rate and set the amount to that rate times the transaction quantity, zero margin value, discount percentage and discount amount.

**Formula**

amount = `bundle_rate` × qty

**Evidence** [packed_item.py L791–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L791-L805) `set_product_bundle_rate_amount`

**Tests cited** `TestPackedItem.test_bundle_item_cumulative_price`, `TestPackedItem.test_zero_qty_bundle_row_keeps_its_rate`

---

<a id="e-stk-rcpt-dlv-177"></a>

### E-STK-RCPT-DLV-177 · Expand bundle request

`integration` · trigger `api:erpnext.stock.doctype.packed_item.packed_item.get_items_from_product_bundle, client` · applies to Packed Item · confidence medium

Parse JSON context and fetch enabled components. For each overwrite code and quantity from requested quantity times component quantity times conversion to stock. Force exchange rate one and default currency. Return item detail results in component order.

**Conditions**

- For each overwrite code and quantity from requested quantity times component quantity times conversion to stock.

**Steps**

1. Parse JSON context and fetch enabled components.
2. For each overwrite code and quantity from requested quantity times component quantity times conversion to stock.
3. Force exchange rate one and default currency.
4. Return item detail results in component order.

**Open questions**

- Which additional fields are populated by the shared item detail service?

**Evidence** [packed_item.py L813–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L813-L829) `get_items_from_product_bundle`; [buying.js L636–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L636-L678) `<module>`

**Tests cited** `TestPackedItem.test_get_items_from_product_bundle_converts_component_uom`

---

<a id="e-stk-rcpt-dlv-178"></a>

### E-STK-RCPT-DLV-178 · Delivered component quantity

`calculation` · trigger `called-by:get_delivered_qty_of_packed_items, called-by:StockReservationEntry, called-by:WorkOrder.set_packed_item_qty` · applies to Packed Item · confidence high

Join requested packed names to Sales Order Item by parent detail. Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero. Return by packed name.

**Conditions**

- Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero.

**Steps**

1. Join requested packed names to Sales Order Item by parent detail.
2. Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero.
3. Return by packed name.

**Edge cases**

- Multiply delivered transaction quantity by conversion factor and packed quantity then divide by stock quantity or one if zero.

**Formula**

`delivered_qty` × `conversion_factor` × qty / (`stock_qty` or one)

**Evidence** [packed_item.py L832–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L832-L855) `get_delivered_qty_of_packed_items`; [stock_reservation_entry.py L786–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L786-L789) `StockReservationEntry.get_sales_order_row_pending_qty`; [work_order.py L3148–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3148-L3152) `WorkOrder.set_packed_item_qty`

---

<a id="e-stk-rcpt-dlv-179"></a>

### E-STK-RCPT-DLV-179 · Order delivery basis

`calculation` · trigger `called-by:DeliveryNote.__init__` · applies to Delivery Note · confidence high

Configure `delivered_qty` by `so_detail` against order quantity, combining delivery rows and stock-updating invoice rows in stock units then converting at order factor. Track `per_delivered` and `delivery_status` via `against_sales_order` with delivery overflow checks.

**Formula**

source stock units = qty × `conversion_factor`

**Evidence** [delivery_note.py L167–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L167-L189) `DeliveryNote.__init__`

**Tests cited** `TestDeliveryNote.test_delivery_note_qty`

---

<a id="e-stk-rcpt-dlv-180"></a>

### E-STK-RCPT-DLV-180 · Invoice and pick progress

`calculation` · trigger `called-by:DeliveryNote.__init__` · applies to Delivery Note · confidence high

Use `si_detail` to apply delivery quantity against invoice quantity without overflow allowance. Use `pick_list_item` to combine stock quantities from notes and stock-updating invoices against `picked_qty` and track pick delivery percentage and status via `against_pick_list`.

**Evidence** [delivery_note.py L190–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L190-L220) `DeliveryNote.__init__`

---

<a id="e-stk-rcpt-dlv-181"></a>

### E-STK-RCPT-DLV-181 · Order returns

`calculation` · trigger `called-by:DeliveryNote.on_cancel` · applies to Delivery Note · confidence high

On submit or cancellation only for integer return flag and once per object, mark `return_updaters_added`. Accumulate negated quantity times conversion factor from return notes and stock-updating return invoices by `so_detail` converted to order units.

**Conditions**

- On submit or cancellation only for integer return flag and once per object, mark `return_updaters_added`.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.on_cancel`, `DeliveryNote.on_submit`.

**Formula**

`returned_qty` contribution = negative qty × `conversion_factor`

**Evidence** [delivery_note.py L222–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L222-L246) `DeliveryNote.update_status_updater_args`

**Tests cited** `TestDeliveryNote.test_returned_qty_in_return_dn`

---

<a id="e-stk-rcpt-dlv-182"></a>

### E-STK-RCPT-DLV-182 · Original returns

`calculation` · trigger `called-by:DeliveryNote.on_cancel` · applies to Delivery Note · confidence high

On submission or cancellation of a return, only when its return updaters have not already been added, join `dn_detail` to original delivery and track `per_returned` via `return_against`. Compare negative converted quantity with stock quantity, requesting target rounding when enabled.

**Conditions**

- On submission or cancellation of a return, only when its return updaters have not already been added, join `dn_detail` to original delivery and track `per_returned` via `return_against`.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_sales` requests target precision. The schema defaults `allow_to_edit_stock_uom_qty_for_sales` to disabled.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.on_cancel`, `DeliveryNote.on_submit`.

**Formula**

`returned_qty` contribution = negative qty × `conversion_factor`

**Evidence** [delivery_note.py L222–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L222-L229) `DeliveryNote.update_status_updater_args`; [delivery_note.py L247–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L247-L262) `DeliveryNote.update_status_updater_args`; [stock_settings.json L382–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L382-L388) `<module>`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_stock_qty`, `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_rounded_stock_qty`

---

<a id="e-stk-rcpt-dlv-183"></a>

### E-STK-RCPT-DLV-183 · Packing availability

`defaulting` · trigger `onload` · applies to Delivery Note · confidence high

After inherited load, expose `has_unpacked_items` only on drafts. Look up enabled bundle names by main item codes. Return true for any main or packed row outside those names with numeric packed quantity below quantity, otherwise false.

**Conditions**

- After inherited load, expose `has_unpacked_items` only on drafts.

**Evidence** [delivery_note.py L264–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L264-L268) `DeliveryNote.onload`; [delivery_note.py L712–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L712-L719) `DeliveryNote.has_unpacked_items`; [delivery_note.py L721–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L721-L727) `DeliveryNote.get_product_bundle_list`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-184"></a>

### E-STK-RCPT-DLV-184 · Suppress print values

`defaulting` · trigger `before_print` · applies to Delivery Note · confidence high

When `print_without_amount` is enabled hide header grand and rounded totals, words, currency, total and taxes plus row rate, amount, discount amount and percentage and price list rate. Otherwise remove those print overrides before inherited processing.

**Conditions**

- When `print_without_amount` is enabled hide header grand and rounded totals, words, currency, total and taxes plus row rate, amount, discount amount and percentage and price list rate.

**Evidence** [delivery_note.py L270–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L270-L288) `DeliveryNote.before_print`; [delivery_note.py L271–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L271-L276) `DeliveryNote.before_print.toggle_print_hide`

---

<a id="e-stk-rcpt-dlv-185"></a>

### E-STK-RCPT-DLV-185 · Direct stock lookup

`defaulting` · trigger `called-by:DeliveryNote.set_actual_qty` · applies to Delivery Note · confidence medium

For items with code and warehouse use the first matching Bin actual quantity as a number or zero. Leave incomplete rows alone.

**Conditions**

- The row has both `item_code` and `warehouse`.

**Edge cases**

- This method is defined on Delivery Note; no server code in the note itself calls it.

**Evidence** [delivery_note.py L290–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L290-L298) `DeliveryNote.set_actual_qty`

---
