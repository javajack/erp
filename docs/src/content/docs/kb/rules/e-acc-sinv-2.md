---
title: "E-ACC-SINV: rules 121 to 254"
description: "Rule catalogue for Sales invoice and point of sale, part 2 of 8."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 8 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-121"></a>

### E-ACC-SINV-121 · Resolve receipt profile

`defaulting` · trigger `called-by:POSInvoice.set_missing_values` · applies to POS Invoice · confidence high

Without a selected profile look up the company profile. Load the selected profile and set company. Outside validation populate absent tender rows, supplement returns with permitted modes and default a missing customer. Prefer profile change account and warehouse to existing values even on validation. For automatic selection restrict to permission-listed profiles and choose the first default for the session user, filtering company if supplied but without excluding disabled profiles. With no match and a company, take the first enabled allowed company profile without requiring a user assignment. Neither join specifies ordering and an empty permitted set yields no profile.

**Conditions**

- Resolve a default profile only when none was selected.
- Populate missing tenders and customer only outside validation.
- Supplement refund choices for returns.

**Steps**

1. Without a selected profile look up the company profile.
2. Load the selected profile and set company.
3. Outside validation populate absent tender rows, supplement returns with permitted modes and default a missing customer.
4. Prefer profile change account and warehouse to existing values even on validation.

**Refused when**

- If no company profile is found require creating one.

**Evidence** [pos_invoice.py L692–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L692-L724) `POSInvoice.set_pos_fields`; [get_item_details.py L1844–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1844-L1879) `get_pos_profile`

**Tests cited** `TestPOSInvoiceResetModeOfPayments.test_reset_mode_of_payments_does_not_raise_attribute_error`

---

<a id="e-acc-sinv-122"></a>

### E-ACC-SINV-122 · Copy receipt settings

`defaulting` · trigger `called-by:POSInvoice.set_missing_values` · applies to POS Invoice · confidence high

Only outside validation copy profile currency, letterhead, terms template, company, print heading, write-off account and center, tax template, discount basis, cost center, tax category, pricing bypass, company address and stock switch. Empty profile values also replace invoice values.

**Conditions**

- Only outside validation copy profile currency, letterhead, terms template, company, print heading, write-off account and center, tax template, discount basis, cost center, tax category, pricing bypass, company address and stock switch.

**Steps**

1. Only outside validation copy profile currency, letterhead, terms template, company, print heading, write-off account and center, tax template, discount basis, cost center, tax category, pricing bypass, company address and stock switch.
2. Empty profile values also replace invoice values.

**Settings**

- POS Profile `ignore_pricing_rule` and `update_stock` supply the corresponding receipt flags.

**Evidence** [pos_invoice.py L726–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L726-L743) `POSInvoice.set_pos_fields`

**Tests cited** `TestPOSInvoice.test_ignore_pricing_rule`

---

<a id="e-acc-sinv-123"></a>

### E-ACC-SINV-123 · Receipt price list and currency

`defaulting` · trigger `called-by:POSInvoice.set_missing_values` · applies to POS Invoice · confidence high

While applying a POS profile to a POS Invoice that has a customer, the price list is the customer default price list, else the default price list of the customer group, else the selling price list of the profile. Without a customer the profile price list is used. The price list is written only when one is found, and the invoice currency is replaced by the customer default currency only when that currency is set and differs from the profile currency. Unlike the copying of the other profile fields, this runs during validation too.

**Conditions**

- A POS profile was loaded.

**Edge cases**

- On validation a manually chosen price list or currency can therefore be overwritten.

**Evidence** [pos_invoice.py L745–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L745-L762) `POSInvoice.set_pos_fields`; [pos_invoice.py L717–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L717-L719) `POSInvoice.set_pos_fields`

---

<a id="e-acc-sinv-124"></a>

### E-ACC-SINV-124 · Receipt line defaults

`defaulting` · trigger `called-by:POSInvoice.set_missing_values` · applies to POS Invoice · confidence high

For coded items apply the profile detail service to row context and profile company, preserving truthy line values only during validation. Load missing terms from a selected template and populate taxes only for a selected charge template with empty taxes. Fall back to cached company default cash account for missing change account. Return the profile. The helper offers populated profile income account, cost center, warehouse and expense account only when absent on the row. When it supplies a warehouse it also returns actual quantity summed over that warehouse and all descendants without descendant permission filtering, defaulting a null sum to zero.

**Conditions**

- For coded items apply the profile detail service to row context and profile company, preserving truthy line values only during validation.
- Load missing terms from a selected template and populate taxes only for a selected charge template with empty taxes.

**Steps**

1. For coded items apply the profile detail service to row context and profile company, preserving truthy line values only during validation.
2. Load missing terms from a selected template and populate taxes only for a selected charge template with empty taxes.
3. Fall back to cached company default cash account for missing change account.
4. Return the profile.

**Evidence** [pos_invoice.py L764–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L764-L787) `POSInvoice.set_pos_fields`; [get_item_details.py L1819–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1819-L1835) `get_pos_profile_item_details_`; [get_item_details.py L1944–1968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1944-L1968) `_get_bin_details`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-acc-sinv-125"></a>

### E-ACC-SINV-125 · Complete receipt defaults

`defaulting` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.set_missing_values` · applies to POS Invoice · confidence high

Apply profile fields with the supplied validation flag. Only if the debtor account is missing resolve the company customer account and cache its currency on the receipt. For a missing due date with customer use posting date, party, company and payment terms template. Invoke missing-value handling above Sales Invoice.

**Conditions**

- Only if the debtor account is missing resolve the company customer account and cache its currency on the receipt.

**Steps**

1. Apply profile fields with the supplied validation flag.
2. Only if the debtor account is missing resolve the company customer account and cache its currency on the receipt.
3. For a missing due date with customer use posting date, party, company and payment terms template.
4. Invoke missing-value handling above Sales Invoice.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-663](/kb/rules/e-acc-sinv-6/#e-acc-sinv-663) and [E-ACC-SINV-664](/kb/rules/e-acc-sinv-6/#e-acc-sinv-664).

**Evidence** [pos_invoice.py L789–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L789-L807) `POSInvoice.set_missing_values`

---

<a id="e-acc-sinv-126"></a>

### E-ACC-SINV-126 · Return receipt display defaults

`defaulting` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.set_missing_values` · applies to POS Invoice · confidence high

Prefer profile print format and otherwise use POS Invoice unless its format is disabled. With a profile return format, campaign attribution source, campaign and medium, print-before-payment choice and default-payment choice. Without a profile return no payload. The fallback also passes if the format lookup returns no disabled value.

**Conditions**

- Prefer profile print format and otherwise use POS Invoice unless its format is disabled.
- With a profile return format, campaign attribution source, campaign and medium, print-before-payment choice and default-payment choice.
- Without a profile return no payload.

**Steps**

1. Prefer profile print format and otherwise use POS Invoice unless its format is disabled.
2. With a profile return format, campaign attribution source, campaign and medium, print-before-payment choice and default-payment choice.
3. Without a profile return no payload.

**Settings**

- POS Profile `set_grand_total_to_default_mop` supplies the default-payment choice.

**Evidence** [pos_invoice.py L809–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L809-L821) `POSInvoice.set_missing_values`

---

<a id="e-acc-sinv-127"></a>

### E-ACC-SINV-127 · Reset receipt tenders

`defaulting` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.reset_mode_of_payments` · applies to POS Invoice · confidence high

When a profile is selected reload it from cache, invoke multi-mode population and zero paid amount. Otherwise leave payments intact.

**Conditions**

- When a profile is selected reload it from cache, invoke multi-mode population and zero paid amount.
- Otherwise leave payments intact.

**Steps**

1. When a profile is selected reload it from cache, invoke multi-mode population and zero paid amount.
2. Otherwise leave payments intact.

**Evidence** [pos_invoice.py L823–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L823-L828) `POSInvoice.reset_mode_of_payments`

**Tests cited** `TestPOSInvoiceResetModeOfPayments.test_reset_mode_of_payments_does_not_raise_attribute_error`

---

<a id="e-acc-sinv-128"></a>

### E-ACC-SINV-128 · Request phone collection

`integration` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.create_payment_request` · applies to POS Invoice · confidence high

On POST handle only the first Phone row. Require positive amount then a contact mobile. Create and submit a new request if none matches, otherwise require email permission and resend the phone request. Return the request or nothing when no phone row exists.

**Conditions**

- On POST handle only the first Phone row.
- Require positive amount then a contact mobile.
- Create and submit a new request if none matches, otherwise require email permission and resend the phone request.
- Return the request or nothing when no phone row exists.

**Steps**

1. On POST handle only the first Phone row.
2. Require positive amount then a contact mobile.
3. Create and submit a new request if none matches, otherwise require email permission and resend the phone request.
4. Return the request or nothing when no phone row exists.

**Refused when**

- A nonpositive amount requires a positive collection.
- A missing mobile requires a number.
- Resending without email rights is denied.

**Evidence** [pos_invoice.py L830–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L830-L848) `POSInvoice.create_payment_request`

**Tests cited** `TestPOSInvoice.test_resending_phone_payment_request_needs_email_permission`

---

<a id="e-acc-sinv-129"></a>

### E-ACC-SINV-129 · Validate additional tenders

`validation` · trigger `called-by:POSInvoice.update_payments` · applies to POS Invoice · confidence high

Fetch the allowed mode names from profile payment children. Require each new amount to be numerically positive and each mode to appear in that list. Only the profile parent key filters the mode query. Empty input runs no row checks.

**Conditions**

- Require each new amount to be numerically positive and each mode to appear in that list.

**Refused when**

- A nonpositive collection is refused with the positive amount requirement.
- An unlisted mode is rejected with its name and profile.

**Evidence** [pos_invoice.py L850–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L850-L864) `POSInvoice.validate_payments_to_collect`

**Tests cited** `TestPOSInvoice.test_update_payments_refuses_negative_amount_and_other_modes`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-130"></a>

### E-ACC-SINV-130 · Prepare inward request

`integration` · trigger `called-by:POSInvoice.create_payment_request` · applies to POS Invoice · confidence high

Look up the gateway account by tender account. Ask the payment service for a document referencing this POS Invoice, with inward direction, customer party, phone recipient, mode and gateway. This builder supplies no explicit amount.

**Steps**

1. Look up the gateway account by tender account.
2. Ask the payment service for a document referencing this POS Invoice, with inward direction, customer party, phone recipient, mode and gateway.
3. This builder supplies no explicit amount.

**Evidence** [pos_invoice.py L866–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L866-L886) `POSInvoice.get_new_payment_request`

---

<a id="e-acc-sinv-131"></a>

### E-ACC-SINV-131 · Reuse a phone request

`integration` · trigger `called-by:POSInvoice.create_payment_request` · applies to POS Invoice · confidence high

Look up the gateway by tender account then find a request matching invoice type and name, gateway and mobile stored as email recipient. Load it when present. Neither status, tender amount nor mode is an additional lookup key.

**Conditions**

- Load it when present.

**Steps**

1. Look up the gateway by tender account then find a request matching invoice type and name, gateway and mobile stored as email recipient.
2. Load it when present.
3. Neither status, tender amount nor mode is an additional lookup key.

**Evidence** [pos_invoice.py L888–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L888-L905) `POSInvoice.get_existing_payment_request`

---

<a id="e-acc-sinv-132"></a>

### E-ACC-SINV-132 · Guard later collection

`validation` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.update_payments` · applies to POS Invoice · confidence high

For POST collection reject consolidated receipts first then validate proposed tender rows. Round existing paid amount to its precision and nonzero rounded total or fallback grand total less write-off to grand total precision.

**Conditions**

- This is a POST request for additional collection.
- The receipt must be unconsolidated and the rounded paid amount must be less than the rounded total net of write-off.

**Refused when**

- A consolidated receipt requires a Payment Entry.
- If rounded paid amount meets or exceeds net obligation report that payment is complete.

**Evidence** [pos_invoice.py L907–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L907-L921) `POSInvoice.update_payments`

**Tests cited** `TestPOSInvoice.test_partly_paid_invoices`, `TestPOSInvoice.test_update_payments_refuses_negative_amount_and_other_modes`

---

<a id="e-acc-sinv-133"></a>

### E-ACC-SINV-133 · Collect outstanding with change

`calculation` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.update_payments` · applies to POS Invoice · confidence high

Start after the final tender index or at zero if empty. Create and submit each child while adding its numeric amount. Round paid amount at its precision and multiply by exchange rate at base paid precision. Set outstanding for a positive shortfall and change for a positive excess, zero otherwise, each at its own precision. Convert rounded change at base change precision. A receipt with no existing payment starts with index zero. Empty input still reaches recomputation after the paid check. Use the chosen rounded or fallback grand total less write-off, rounded at grand total precision, as the comparison total. Round prior paid at paid precision before checking and adding tenders.

**Conditions**

- Tender validation must pass and rounded prior paid must be below the comparison total.

**Steps**

1. Start after the final tender index or at zero if empty.
2. Create and submit each child while adding its numeric amount.
3. Round paid amount at its precision and multiply by exchange rate at base paid precision.
4. Set outstanding for a positive shortfall and change for a positive excess, zero otherwise, each at its own precision.
5. Convert rounded change at base change precision.

**Refused when**

- A prior paid amount at or above this total blocks collection as already paid.

**Formula**

Outstanding is the positive part of total less paid. Change is the positive part of paid less total. Both base amounts multiply the corresponding rounded amount by `conversion_rate`.

**Evidence** [pos_invoice.py L923–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L923-L939) `POSInvoice.update_payments`; [pos_invoice.py L912–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L912-L923) `POSInvoice.update_payments`

**Tests cited** `TestPOSInvoice.test_collecting_more_than_outstanding_updates_change_amounts`, `TestPOSInvoice.test_multi_payment_for_partly_paid_invoices`, `TestPOSInvoiceMergeLog.test_change_from_collected_outstanding_is_kept_on_consolidation`

---

<a id="e-acc-sinv-134"></a>

### E-ACC-SINV-134 · Persist collection totals

`state` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.update_payments` · applies to POS Invoice · confidence high

Update paid amount, base paid amount, outstanding and both change values directly by receipt name. Reload before recomputing and persisting status.

**Conditions**

- Reload before recomputing and persisting status.

**Steps**

1. Update paid amount, base paid amount, outstanding and both change values directly by receipt name.
2. Reload before recomputing and persisting status.

**Porting notes**

- The update has no old-balance predicate. Concurrent collectors can overwrite each other’s totals.

**Evidence** [pos_invoice.py L941–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L941-L954) `POSInvoice.update_payments`

**Tests cited** `TestPOSInvoice.test_collecting_more_than_outstanding_updates_change_amounts`, `TestPOSInvoice.test_multi_payment_for_partly_paid_invoices`

---

<a id="e-acc-sinv-135"></a>

### E-ACC-SINV-135 · Authorize stock lookup

`permission` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.get_stock_availability` · applies to POS Invoice · confidence high

Require select on POS Profile for select-only users and read otherwise. If allowed companies are restricted, test the warehouse’s known company. When warehouse permissions exist derive the allowed list for POS Invoice and enforce it only if nonempty.

**Conditions**

- Require select on POS Profile for select-only users and read otherwise.
- If allowed companies are restricted, test the warehouse’s known company.
- When warehouse permissions exist derive the allowed list for POS Invoice and enforce it only if nonempty.

**Refused when**

- Insufficient profile permission denies lookup.
- A known company outside the allowed set is identified and refused.
- A warehouse outside a nonempty allowed list is identified and refused.

**Evidence** [pos_invoice.py L957–981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L957-L981) `get_stock_availability`

---

<a id="e-acc-sinv-136"></a>

### E-ACC-SINV-136 · Stock lookup tuple

`calculation` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.get_stock_availability; called-by the point of sale page item listing and barcode search` · applies to POS Invoice · confidence high

For stock items return free quantity, true and the negative-stock decision. For enabled product bundles among other items return bundle availability, true and false. Remaining items return zero and two false flags.

**Steps**

1. For stock items return free quantity, true and the negative-stock decision.
2. For enabled product bundles among other items return bundle availability, true and false.
3. Remaining items return zero and two false flags.

**Edge cases**

- The availability value of a stock item may be negative.

**Formula**

Free quantity equals `actual_qty` less `reserved_stock` less POS reserved quantity.

**Evidence** [pos_invoice.py L982–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L982-L1000) `get_stock_availability`; [point_of_sale.py L241–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L241-L241) `get_items`

**Tests cited** `TestPOSClosingEntry.test_pos_qty_for_item`, `TestPOSInvoice.test_pos_screen_checks_reserved_stock_for_item_allowing_negative_stock`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-137"></a>

### E-ACC-SINV-137 · Bundle capacity

`calculation` · trigger `called-by:get_stock_availability` · applies to POS Invoice · confidence high

Start capacity at 1000000. Divide each component’s available bin quantity by its component quantity and lower the limit only for a smaller result from a stock item. Subtract outstanding bundle reservations without flooring.

**Conditions**

- Divide each component’s available bin quantity by its component quantity and lower the limit only for a smaller result from a stock item.
- Subtract outstanding bundle reservations without flooring.

**Steps**

1. Start capacity at 1000000.
2. Divide each component’s available bin quantity by its component quantity and lower the limit only for a smaller result from a stock item.
3. Subtract outstanding bundle reservations without flooring.

**Edge cases**

- A bundle without any stock component keeps the starting capacity of 1000000 before reservations are subtracted.
- The capacity is not rounded down to a whole number of bundles.
- A component with zero quantity makes the division fail.

**Formula**

Capacity equals the minimum of the initial cap and stock component ratios minus reserved bundles.

**Evidence** [pos_invoice.py L1003–1017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1003-L1017) `get_bundle_availability`

**Tests cited** `TestPOSInvoice.test_bundle_stock_availability_validation`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-138"></a>

### E-ACC-SINV-138 · Bin balance

`calculation` · trigger `called-by:get_bundle_availability` · applies to POS Invoice · confidence high

Look up actual and reserved stock by item and warehouse, falling back to an empty mapping. Numerically convert both before subtraction.

**Conditions**

- Numerically convert both before subtraction.

**Steps**

1. Look up actual and reserved stock by item and warehouse, falling back to an empty mapping.
2. Numerically convert both before subtraction.

**Formula**

Bin balance equals `actual_qty` minus `reserved_stock`.

**Evidence** [pos_invoice.py L1020–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1020-L1022) `get_bin_qty`; [pos_invoice.py L1025–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1025-L1034) `get_bin_data`

---

<a id="e-acc-sinv-139"></a>

### E-ACC-SINV-139 · Negative sale permission

`permission` · trigger `called-by:get_stock_availability` · applies to POS Invoice · confidence high

Global negative stock permission returns true immediately. Otherwise require nonpositive bin reservations and a positive item-specific permission decision. The shared check retests global permission, then requires an item code and a truthy integer cached item flag.

**Conditions**

- Otherwise require nonpositive bin reservations and a positive item-specific permission decision.

**Settings**

- Stock Settings `allow_negative_stock` overrides the reservation check here.

**Evidence** [pos_invoice.py L1037–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1037-L1041) `is_negative_stock_allowed_in_pos`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`

**Tests cited** `TestPOSInvoice.test_pos_screen_checks_reserved_stock_for_item_allowing_negative_stock`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-140"></a>

### E-ACC-SINV-140 · Outstanding POS consumption

`calculation` · trigger `called-by:get_available_stock_qty` · applies to POS Invoice · confidence high

Join submitted child rows to POS Invoice parents by name and require null or blank consolidation link. Filter requested items and warehouses separately. Group signed stock quantities on invoice items and signed quantities on packed rows by item and warehouse and combine numeric sums. A missing key yields zero.

**Conditions**

- Join submitted child rows to POS Invoice parents by name and require null or blank consolidation link.

**Steps**

1. Join submitted child rows to POS Invoice parents by name and require null or blank consolidation link.
2. Filter requested items and warehouses separately.
3. Group signed stock quantities on invoice items and signed quantities on packed rows by item and warehouse and combine numeric sums.
4. A missing key yields zero.

**Edge cases**

- No parent status or packed parent type filter is explicit.

**Formula**

POS reservations equal summed `stock_qty` on regular lines plus summed packed quantities.

**Evidence** [pos_invoice.py L1044–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1044-L1045) `get_pos_reserved_qty`; [pos_invoice.py L1048–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1048-L1054) `get_pos_reserved_qty_map`; [pos_invoice.py L1057–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1057-L1073) `get_pos_reserved_qty_from_table`

**Tests cited** `TestPOSClosingEntry.test_pos_qty_for_item`, `TestPOSInvoice.test_pos_batch_reservation`, `TestPOSInvoice.test_pos_batch_reservation_with_return_qty`, `TestPOSInvoice.test_pos_batch_reservation_in_stock_uom`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-141"></a>

### E-ACC-SINV-141 · Expand live bundles

`integration` · trigger `called-by:POSInvoice.validate_stock_availablility` · applies to POS Invoice · confidence high

Join enabled product bundles whose new item code is requested to component rows by parent. Group component codes and quantities under each bundle item code.

**Steps**

1. Join enabled product bundles whose new item code is requested to component rows by parent.
2. Group component codes and quantities under each bundle item code.

**Evidence** [pos_invoice.py L1076–1091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1076-L1091) `get_active_bundle_items`

**Tests cited** `TestPOSInvoice.test_bundle_stock_availability_validation`

---

<a id="e-acc-sinv-142"></a>

### E-ACC-SINV-142 · Aggregate demand

`calculation` · trigger `called-by:POSInvoice.validate_stock_availablility` · applies to POS Invoice · confidence high

For each row use bundle components or the item itself with multiplier one. Accumulate by component code and parent warehouse across all rows.

**Conditions**

- For each row use bundle components or the item itself with multiplier one.

**Steps**

1. For each row use bundle components or the item itself with multiplier one.
2. Accumulate by component code and parent warehouse across all rows.

**Formula**

Required stock equals the sum of numeric component quantity times numeric row `stock_qty`.

**Evidence** [pos_invoice.py L1094–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1094-L1100) `get_required_stock_qty`

**Tests cited** `TestPOSInvoice.test_bundle_stock_availability_validation`, `TestPOSInvoice.test_stock_check_adds_up_rows_of_same_item`

---

<a id="e-acc-sinv-143"></a>

### E-ACC-SINV-143 · Availability for validation

`calculation` · trigger `called-by:POSInvoice.validate_stock_availablility` · applies to POS Invoice · confidence high

Bulk fetch bins and POS reservations for required keys. Treat missing bins as empty and track keys with strictly positive bin reservations separately. Collect item and warehouse sets only from complete pairs. With no codes use an empty map, otherwise read all bins matching the two sets independently and index by the exact pair.

**Steps**

1. Bulk fetch bins and POS reservations for required keys.
2. Treat missing bins as empty and track keys with strictly positive bin reservations separately.

**Formula**

Available stock equals numeric `actual_qty` less numeric `reserved_stock` less POS reservations for that key.

**Evidence** [pos_invoice.py L1103–1115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1103-L1115) `get_available_stock_qty`; [utils.py L292–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L292-L309) `get_bin_qty_map`

**Tests cited** `TestPOSInvoice.test_stock_check_excludes_reserved_stock`, `TestPOSInvoice.test_reserved_stock_is_checked_for_item_allowing_negative_stock`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-144"></a>

### E-ACC-SINV-144 · Choose checked stock keys

`validation` · trigger `called-by:POSInvoice.validate_stock_availablility` · applies to POS Invoice · confidence high

Load stock status and negative permission for the requested codes indexed by name. Check only existing stock items with either a positive reservation indicator or no negative-stock permission.

**Conditions**

- Check only existing stock items with either a positive reservation indicator or no negative-stock permission.

**Settings**

- Item `allow_negative_stock` exempts only unreserved stock here.

**Evidence** [pos_invoice.py L1118–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1118-L1124) `get_stock_item_details`; [pos_invoice.py L1127–1128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1127-L1128) `is_stock_check_needed`

**Tests cited** `TestPOSInvoice.test_reserved_stock_is_checked_for_item_allowing_negative_stock`

---

<a id="e-acc-sinv-145"></a>

### E-ACC-SINV-145 · Map POS return

`integration` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.make_sales_return` · applies to POS Invoice · confidence high

Request a return from the shared return mapper using POS Invoice, the source name and optional target. Return the mapper’s result.

**Steps**

1. Request a return from the shared return mapper using POS Invoice, the source name and optional target.
2. Return the mapper’s result.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-691](/kb/rules/e-acc-sinv-6/#e-acc-sinv-691) through [E-ACC-SINV-697](/kb/rules/e-acc-sinv-6/#e-acc-sinv-697).

**Evidence** [pos_invoice.py L1131–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1131-L1135) `make_sales_return`

**Tests cited** `TestPOSInvoice.test_pos_returns_with_repayment`, `TestPOSInvoice.test_partial_pos_returns`

---

<a id="e-acc-sinv-146"></a>

### E-ACC-SINV-146 · Build a manual merge proposal

`integration` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.make_merge_log` · applies to POS Invoice · confidence high

Decode JSON text or use the list directly. Create a log dated today. Convert each name to text, require read access, fetch customer, date and grand total and append a reference. The final receipt supplies the header customer. Return the populated unsaved mapping. Write each converted name into the input mapping before the permission decision and use the first database result without a missing-row fallback.

**Conditions**

- Convert each name to text, require read access, fetch customer, date and grand total and append a reference.

**Steps**

1. Decode JSON text or use the list directly.
2. Create a log dated today.
3. Convert each name to text, require read access, fetch customer, date and grand total and append a reference.
4. The final receipt supplies the header customer.
5. Return the populated unsaved mapping.

**Refused when**

- An empty selection requires at least one invoice.
- A missing name or inaccessible receipt causes an access refusal.

**Evidence** [pos_invoice.py L1138–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1138-L1170) `make_merge_log`

**Tests cited** `TestPOSInvoice.test_make_merge_log_respects_customer_user_permission`

---

<a id="e-acc-sinv-147"></a>

### E-ACC-SINV-147 · Supplement refund modes

`defaulting` · trigger `called-by:POSInvoice.set_pos_fields, when the invoice is a return and the call is not for validation` · applies to POS Invoice · confidence high

For a POS return, every payment method of the POS Profile that is allowed in returns and is not yet among the invoice payment rows is appended as a new payment row. The data comes from the accounts of the mode for the company, restricted to an enabled mode; the row gets the default flag, mode name, default account and type, and no amount. Existing rows are kept.

**Conditions**

- For each profile method allowed in returns and absent by mode name, fetch mode information for the company.

**Steps**

1. For each profile method allowed in returns and absent by mode name, fetch mode information for the company.
2. Append default indicator, parent mode, default account and type from the first result.
3. Existing rows remain.

**Edge cases**

- A mode allowed in returns that is disabled, or has no account row for the company, yields an empty lookup whose first element is read without a guard, so the operation fails with an unhandled error.

**Evidence** [pos_invoice.py L1173–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1173-L1188) `add_return_modes`; [pos_invoice.py L1174–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1174-L1179) `add_return_modes.append_payment`; [pos_invoice.py L714–715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L714-L715) `POSInvoice.set_pos_fields`; [sales_invoice.py L3824–3832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3824-L3832) `get_mode_of_payment_info`

**Tests cited** `TestPOSInvoice.test_pos_returns_with_repayment`

---

<a id="e-acc-sinv-148"></a>

### E-ACC-SINV-148 · Restrict invoice item search

`permission` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.item_query` · applies to POS Invoice · confidence high

The POS item search removes the profile condition from the filters and resolves it to a profile the user may select ([E-ACC-SINV-149](/kb/rules/e-acc-sinv-2/#e-acc-sinv-149)). If that profile lists item groups, the item group filter is replaced by those groups plus their descendants, without duplicates. Without a profile or without item groups the other filters are left as sent. The search itself is the shared item query with the same search text, paging and response shape.

**Conditions**

- When it supplies item groups replace the group filter with the deduplicated configured roots and descendants.
- Otherwise retain the other filters.

**Edge cases**

- A caller-supplied item group filter is overwritten when the profile lists groups.
- The descendant lookup applies the session user permissions on Item Group and returns nothing for a leaf group, whose own name is still included.
- Unlike the scope used by the point of sale page ([E-ACC-SINV-020](/kb/rules/e-acc-sinv-1/#e-acc-sinv-020)), this list is not intersected with permitted item groups beyond what that lookup filters, and the listed groups themselves are always kept.

**Evidence** [pos_invoice.py L1191–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1191-L1198) `item_query`; [pos_invoice.py L1217–1225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1217-L1225) `get_item_group`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`; [pos_invoice.js L44–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L44-L55) `<module>`

**Tests cited** `TestPOSInvoice.test_item_query_checks_pos_profile`

---

<a id="e-acc-sinv-149"></a>

### E-ACC-SINV-149 · Authorize profile input

`permission` · trigger `called-by:item_query` · applies to POS Invoice · confidence high

An absent condition or empty second value yields no profile. For a supplied value require text and check select permission first on the type then the document before returning the cached profile.

**Conditions**

- For a supplied value require text and check select permission first on the type then the document before returning the cached profile.

**Refused when**

- Nontext or unauthorized profile values cause a generic access refusal.

**Evidence** [pos_invoice.py L1201–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1201-L1214) `get_permitted_pos_profile`

**Tests cited** `TestPOSInvoice.test_item_query_checks_pos_profile`

---

<a id="e-acc-sinv-150"></a>

### E-ACC-SINV-150 · Construct collection child

`calculation` · trigger `called-by:POSInvoice.update_payments` · applies to POS Invoice · confidence high

Build an unsubmitted Sales Invoice Payment with supplied index, mode, amount and parent identifiers. Multiply by the invoice rate without explicit rounding. Require a default account for the mode and company or raise a missing-account error. The caller submits the child later.

**Conditions**

- Collection has passed the receipt and payment checks and is processing a proposed row.

**Refused when**

- A missing default account for this company stops processing and identifies the payment mode requiring a cash or bank account.

**Formula**

Base amount equals entered amount times invoice `conversion_rate` without explicit rounding.

**Evidence** [pos_invoice.py L1228–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1228-L1241) `create_payments_on_invoice`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`; [pos_invoice.py L923–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L923-L929) `POSInvoice.update_payments`

**Tests cited** `TestPOSInvoice.test_multi_payment_for_partly_paid_invoices`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-151"></a>

### E-ACC-SINV-151 · Resolve scanned identifiers

`defaulting` · trigger `called-by:get_items` · applies to Point of Sale · confidence high

Ask the scanner for a match and return nothing without a result or item. Default missing item code to the search term and serial, batch and barcode to empty. Include description, stock flag, code, group, image, name and stock unit as the initial selling unit.

**Conditions**

- Ask the scanner for a match and return nothing without a result or item.

**Steps**

1. Ask the scanner for a match and return nothing without a result or item.
2. Default missing item code to the search term and serial, batch and barcode to empty.
3. Include description, stock flag, code, group, image, name and stock unit as the initial selling unit.

**Edge cases**

- A scan that resolves only to a warehouse carries no item code, so the typed text is used as the item code and loading that Item fails unless such an item exists.

**Evidence** [point_of_sale.py L18–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L18-L46) `search_by_term`; [utils.py L887–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L887-L891) `scan_barcode`

---

<a id="e-acc-sinv-152"></a>

### E-ACC-SINV-152 · Convert scan availability

`calculation` · trigger `called-by:get_items` · applies to Point of Sale · confidence high

Use the first matching barcode’s populated UOM and its first conversion row. Default to one only for a missing factor key or no conversion selection. Floor-divide availability even by one. A stored zero causes division by zero.

**Conditions**

- The scan produced an item. Only a barcode match with a populated unit selects a conversion row.

**Edge cases**

- An explicit null factor also survives the lookup and cannot be used as a numeric divisor.

**Formula**

Displayed quantity equals floor of available stock divided by the barcode factor.

**Evidence** [point_of_sale.py L48–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L48-L61) `search_by_term`; [point_of_sale.py L165–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L165-L178) `get_items`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-153"></a>

### E-ACC-SINV-153 · Rank scan prices

`defaulting` · trigger `called-by:get_items` · applies to Point of Sale · confidence high

Read prices by list and item, restricting batch to the requested or blank batch if supplied and unit to stock unit for serial scans. Rank exact nonempty batch matches first. Within both tiers prefer scanned unit then stock unit then any other. Use currency and unconverted rate from the first sorted result or omit both if none. Return one item. The permission-aware price lookup specifies no ordering or limit, so equal ranks retain the returned order.

**Conditions**

- Read prices by list and item, restricting batch to the requested or blank batch if supplied and unit to stock unit for serial scans.
- Use currency and unconverted rate from the first sorted result or omit both if none.

**Steps**

1. Read prices by list and item, restricting batch to the requested or blank batch if supplied and unit to stock unit for serial scans.
2. Rank exact nonempty batch matches first.
3. Within both tiers prefer scanned unit then stock unit then any other.
4. Use currency and unconverted rate from the first sorted result or omit both if none.
5. Return one item.

**Edge cases**

- This path imposes no selling or date predicate.

**Evidence** [point_of_sale.py L63–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L63-L112) `search_by_term`; [point_of_sale.py L80–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L80-L98) `search_by_term.__sort`

---

<a id="e-acc-sinv-154"></a>

### E-ACC-SINV-154 · Prefer scanned item search

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_items` · applies to Point of Sale · confidence high

Check profile access and read warehouse and availability preference. For nonempty input try scan lookup before ordinary search. If profile groups exist filter returned items by group. A nonempty result mapping returns immediately even if its item list becomes empty.

**Conditions**

- For nonempty input try scan lookup before ordinary search.
- If profile groups exist filter returned items by group.
- A nonempty result mapping returns immediately even if its item list becomes empty.

**Edge cases**

- The filter for scan results uses the groups listed on the profile together with all their descendants, without the user permission restriction that the ordinary catalogue search applies.

**Evidence** [point_of_sale.py L115–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L115-L121) `filter_result_items`; [point_of_sale.py L164–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L164-L178) `get_items`; [pos_invoice.py L1217–1225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1217-L1225) `get_item_group`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-155"></a>

### E-ACC-SINV-155 · Page access by profile

`permission` · trigger `called-by:get_items` · applies to Point of Sale · confidence high

Use select permission for users limited to profile selection and read otherwise. Enforce record permission for a nonempty text profile and type permission for other inputs.

**Conditions**

- Use select permission for users limited to profile selection and read otherwise.

**Refused when**

- A missing required permission denies POS profile access.

**Evidence** [point_of_sale.py L124–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L124-L135) `check_pos_profile_access`

---

<a id="e-acc-sinv-156"></a>

### E-ACC-SINV-156 · Initial catalog group

`defaulting` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_parent_item_group` · applies to Point of Sale · confidence high

After the profile access check the eligible groups are the profile's item groups expanded to their child nodes and limited to groups the user is permitted to see; when that gives nothing but the user has permitted groups, those permitted groups are used. If there are eligible groups, the initial group is their closest common ancestor: the enclosing Item Group with the greatest left bound that covers the smallest left and largest right bounds. Without eligible groups the initial group is the first group node with left bound 1. Neither lookup guards against an empty result.

**Conditions**

- After profile access validation find the minimum left and maximum right bounds over eligible groups.
- Without eligible groups take the first group at left boundary 1.

**Steps**

1. After profile access validation find the minimum left and maximum right bounds over eligible groups.
2. Choose the enclosing node having greatest left bound, allowing equality on both sides.
3. Without eligible groups take the first group at left boundary 1.

**Evidence** [point_of_sale.py L138–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L138-L148) `get_parent_item_group`; [point_of_sale.py L151–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L151-L161) `get_common_ancestor_item_group`; [pos_profile.py L249–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L249-L271) `get_item_groups`

**Tests cited** `TestPointOfSaleGetItems.test_get_parent_item_group_returns_common_ancestor`

---

<a id="e-acc-sinv-157"></a>

### E-ACC-SINV-157 · Catalog population

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_items` · applies to Point of Sale · confidence high

Replace an unknown group with the tree root. Include enabled sales items without variants or fixed asset status under the selected inclusive subtree, satisfying search criteria. Also restrict to eligible profile groups when nonempty. Select code, name, description, stock and sales units, image and stock flag.

**Conditions**

- Include enabled sales items without variants or fixed asset status under the selected inclusive subtree, satisfying search criteria.
- Also restrict to eligible profile groups when nonempty.

**Edge cases**

- The eligible profile groups are the profile's groups with their child nodes, limited to the user's permitted groups; with none from the profile, the permitted groups are used.

**Evidence** [point_of_sale.py L180–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L180-L217) `get_items`; [point_of_sale.py L334–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L334-L342) `get_item_group_condition`; [pos_profile.py L249–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L249-L271) `get_item_groups`

**Tests cited** `TestPointOfSaleGetItems.test_matching_search_term_returns_item`, `TestPointOfSaleGetItems.test_non_matching_search_term_excludes_item`, `TestPointOfSaleGetItems.test_partial_search_term_matches_on_item_name`, `TestPointOfSaleGetItems.test_disabled_item_is_excluded`, `TestPointOfSaleGetItems.test_non_sales_item_is_excluded`

---

<a id="e-acc-sinv-158"></a>

### E-ACC-SINV-158 · Catalog stock visibility and paging

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_items` · applies to Point of Sale · confidence high

With availability hiding enabled left join bins by code. Keep nonstock items and stock items with positive actual quantity at the profile warehouse. Order by ascending code then apply integer page size and offset. No matches yield an empty list. Multiple bins can repeat a nonstock item because the join has no distinct qualifier.

**Settings**

- POS Profile `hide_unavailable_items` uses physical stock before reservations.

**Evidence** [point_of_sale.py L219–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L219-L236) `get_items`

**Tests cited** `TestPointOfSaleGetItems.test_hide_unavailable_items_filters_on_bin_actual_qty`

---

<a id="e-acc-sinv-159"></a>

### E-ACC-SINV-159 · Catalog price priority

`defaulting` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_items` · applies to Point of Sale · confidence high

Fetch each item’s availability and selling prices for the requested list valid today with inclusive endpoints and open null dates, newest start first. Prefer a distinct sales unit and its first price, retaining the first stock price if the sales price is absent. Otherwise use stock unit and price. If neither price resolves but rows exist use the first row and its unit. The price query has no batch filter or tie breaker and no row limit.

**Conditions**

- Prefer a distinct sales unit and its first price, retaining the first stock price if the sales price is absent.
- Otherwise use stock unit and price.
- If neither price resolves but rows exist use the first row and its unit.

**Steps**

1. Fetch each item’s availability and selling prices for the requested list valid today with inclusive endpoints and open null dates, newest start first.
2. Prefer a distinct sales unit and its first price, retaining the first stock price if the sales price is absent.
3. Otherwise use stock unit and price.
4. If neither price resolves but rows exist use the first row and its unit.

**Porting notes**

- Separate availability and price reads run for every item.

**Evidence** [point_of_sale.py L238–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L238-L274) `get_items`

---

<a id="e-acc-sinv-160"></a>

### E-ACC-SINV-160 · Normalize catalog units

`calculation` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_items` · applies to Point of Sale · confidence high

Look up the chosen unit factor. Floor-divide availability only when unit differs from stock. Multiply a selected price by the factor only when its unit differs from the chosen unit. Return items with price, currency, unit and price batch, allowing absent price fields. For a missing item or stock unit match the factor is one. Otherwise take at most one conversion for the selected unit on the item or its template with matching stock unit, sorting non-template items first. Only an absent row triggers general unit conversion. A false result falls back to one because this caller does not request a missing-factor error.

**Conditions**

- Floor-divide availability only when unit differs from stock.
- Multiply a selected price by the factor only when its unit differs from the chosen unit.

**Steps**

1. Look up the chosen unit factor.
2. Floor-divide availability only when unit differs from stock.
3. Multiply a selected price by the factor only when its unit differs from the chosen unit.
4. Return items with price, currency, unit and price batch, allowing absent price fields.

**Formula**

Converted quantity equals floor of available quantity divided by factor. Converted price equals list rate times factor.

**Evidence** [point_of_sale.py L276–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L276-L294) `get_items`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

---

<a id="e-acc-sinv-161"></a>

### E-ACC-SINV-161 · Authorize scanner

`permission` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.search_for_serial_or_batch_or_barcode_number` · applies to Point of Sale · confidence high

Require POS Profile select for select-only users and read otherwise before returning the shared barcode scanner result for the supplied value.

**Conditions**

- Require POS Profile select for select-only users and read otherwise before returning the shared barcode scanner result for the supplied value.

**Refused when**

- A failed profile entitlement denies scanning.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-670](/kb/rules/e-acc-sinv-6/#e-acc-sinv-670) and [E-ACC-SINV-671](/kb/rules/e-acc-sinv-6/#e-acc-sinv-671).

**Evidence** [point_of_sale.py L297–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L297-L305) `search_for_serial_or_batch_or_barcode_number`

---

<a id="e-acc-sinv-162"></a>

### E-ACC-SINV-162 · Catalog text match

`report` · trigger `called-by:get_items` · applies to Point of Sale · confidence high

Use a database contains pattern on item identifier or name or any nonempty configured POS Search Fields field name. Combine alternatives with logical OR and leave wildcard characters active. Read all configured field names without a parent filter. Both helpers build an Item table reference if the caller omits it.

**Evidence** [point_of_sale.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L308-L316) `get_conditions`; [point_of_sale.py L319–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L319-L331) `add_search_fields_condition`

**Tests cited** `TestPointOfSaleGetItems.test_matching_search_term_returns_item`, `TestPointOfSaleGetItems.test_non_matching_search_term_excludes_item`, `TestPointOfSaleGetItems.test_partial_search_term_matches_on_item_name`

---

<a id="e-acc-sinv-166"></a>

### E-ACC-SINV-166 · Browse past orders

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_past_order_list; point of sale past order list` · applies to Point of Sale · confidence high

The past orders list needs a status. It reads `POS Invoice` and `Sales Invoice` through permission-aware list queries using the filters in [E-ACC-SINV-731](/kb/rules/e-acc-sinv-6/#e-acc-sinv-731) and [E-ACC-SINV-732](/kb/rules/e-acc-sinv-6/#e-acc-sinv-732), each query limited to `limit` rows, 20 by default. With a search term, each type is queried twice, once matching the customer name or customer key as a substring and once matching the invoice name as a substring, and the two result sets are joined without removing duplicates. Without a search term each type is queried once. Every row is tagged with its `doctype`, carries name, grand total, currency, customer, customer name, posting date and posting time, and the combined list is sorted by posting date and time, newest first, with no further limit.

**Conditions**

- A non-empty `status` is required. With none, neither branch fills the lists and the call fails, whether or not a search term is given.

**Edge cases**

- The same invoice appears twice when both the customer and the name query match it.
- The page shows the status filter with Draft preselected and sends the search text and status on each refresh.
- Rows with the same posting date and time keep POS Invoice rows ahead of Sales Invoice rows.

**Evidence** [point_of_sale.py L410–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L410-L478) `get_past_order_list`; [point_of_sale.py L575–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L575-L579) `add_doctype_to_results`; [point_of_sale.py L582–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L582-L587) `order_results_by_posting_date`; [point_of_sale.py L590–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L590-L620) `get_invoice_filters`; [pos_past_order_list.js L80–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_list.js#L80-L95) `<module>`

---

<a id="e-acc-sinv-169"></a>

### E-ACC-SINV-169 · Edit customer at checkout

`permission` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.set_customer_info; point of sale customer panel field blur` · applies to Point of Sale · confidence high

A POST request from the checkout customer panel changes one customer field. The user needs write permission on the Customer. For `loyalty_program` the supplied value is set on the customer directly. For any other field the contact used is the customer's primary contact; if there is none, it is the first Contact linked to the customer, contacts flagged as primary coming first; if there is still none, a new primary contact is saved whose first name is the customer key and which links to the customer. That contact is stored as `customer_primary_contact`. In both cases the Customer is then saved with full validation, which also refreshes the mobile number and email copied from the contact.

**Conditions**

- The request is a POST and the user may write the Customer.
- The page sends a change only when the new value is non-empty, differs from the shown value and the field is not `loyalty_points`.

**Refused when**

- Missing customer write rights prevent the change.

**Edge cases**

- The server value defaults to empty text.
- The contact lookup has no tie breaker beyond the primary flag.

**Evidence** [point_of_sale.py L481–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L481-L519) `set_customer_info`; [point_of_sale.py L551–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L551-L556) `set_customer_info`; [pos_item_cart.js L992–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L992-L1014) `<module>`

---

<a id="e-acc-sinv-170"></a>

### E-ACC-SINV-170 · Preserve alternate contacts

`state` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.set_customer_info` · applies to Point of Sale · confidence high

For every field other than the loyalty program, the chosen Contact is flagged `is_primary_contact`. For `email_id` the email table and for `mobile_no` the phone table are updated: the first row whose value equals the new value becomes primary and all other rows are demoted, using `is_primary` for email and `is_primary_mobile_no` for phone. When no row matches, a new primary row is appended and existing rows are kept. Other field names change no child rows. The Contact is saved before the Customer.

**Conditions**

- The field being edited is not `loyalty_program` and the user may write the Customer.

**Steps**

1. Mark the selected contact primary.
2. For email or mobile, promote only the first equal value in its table and demote all other rows.
3. Append a primary row when none matches.
4. Other field names skip these child updates.
5. Save the contact.

**Refused when**

- A user without write permission on the customer is refused before any change.

**Evidence** [point_of_sale.py L521–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L521-L539) `set_customer_info.set_primary_phone_no_email`; [point_of_sale.py L481–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L481-L489) `<module>`; [point_of_sale.py L541–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L541-L556) `set_customer_info`; [point_of_sale.py L483–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L483-L484) `set_customer_info`

---

<a id="e-acc-sinv-173"></a>

### E-ACC-SINV-173 · Order billing accumulator

`state` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

A Sales Invoice carries one status updater rule that feeds Sales Order billing: the `amount` of its item rows, joined to order items by `so_detail`, accumulates into `billed_amt`, is compared with the order item `amount` for over-billing, and drives `per_billed` and `billing_status` of the Sales Order. Only invoices that are not returns, or returns with `update_billed_amount_in_sales_order` set, are counted. For a return without that flag, submission and cancellation empty the updater list, so the order is not touched at all.

**Conditions**

- The empty-list bypass applies on submit and on cancel of a return whose `update_billed_amount_in_sales_order` is not set.

**Settings**

- The return flag `update_billed_amount_in_sales_order` controls inclusion.

**Evidence** [sales_invoice.py L298–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L298-L318) `SalesInvoice.__init__`; [sales_invoice.py L572–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L572-L579) `SalesInvoice.on_submit`; [sales_invoice.py L739–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L739-L744) `SalesInvoice.on_cancel`

**Tests cited** `TestSalesInvoice.test_non_stock_item_over_billing_against_so_is_blocked`, `TestSalesInvoice.test_return_against_over_billed_so_is_not_blocked`, `TestSalesInvoice.test_return_without_update_billed_amount_skips_over_billing_check`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-174"></a>

### E-ACC-SINV-174 · Portal balance indicator

`state` · trigger `called-by:portal list rows and the portal document page, when the document has set_indicator` · applies to Sales Invoice · confidence high

Negative outstanding displays gray Credit Note Issued. Positive outstanding displays orange Unpaid if due today or later and red Overdue otherwise. For zero display gray Return if flagged, else green Paid. The return branch requires the integer flag to equal one.

**Conditions**

- Positive outstanding displays orange Unpaid if due today or later and red Overdue otherwise.
- For zero display gray Return if flagged, else green Paid.

**Steps**

1. Negative outstanding displays gray Credit Note Issued.
2. Positive outstanding displays orange Unpaid if due today or later and red Overdue otherwise.
3. For zero display gray Return if flagged, else green Paid.

**Evidence** [sales_invoice.py L320–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L320-L336) `SalesInvoice.set_indicator`; [website_list_for_contact.py L239–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L239-L240) `post_process`; [order.py L28–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L28-L29) `get_context`

---

<a id="e-acc-sinv-175"></a>

### E-ACC-SINV-175 · Expose withholding choice

`defaulting` · trigger `onload` · applies to Sales Invoice · confidence high

When a sales invoice form is loaded, after the inherited load processing, and only if a customer is set, the server attaches the load value `apply_tds`: the customer tax withholding category, or if that is empty the tax withholding group. In the browser, a new document turns its `apply_tds` flag on when that value is non-empty and off otherwise; an existing document is not changed.

**Conditions**

- A customer is set on the invoice.

**Evidence** [sales_invoice.py L338–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L338-L344) `SalesInvoice.onload`; [sales_invoice.js L934–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L934-L937) `<module>`

---

<a id="e-acc-sinv-176"></a>

### E-ACC-SINV-176 · Start of sales invoice validation: consolidation flag and preparation order

`state` · trigger `validate` · applies to Sales Invoice · confidence medium

At the start of validation a Sales Invoice is marked not consolidated (`is_consolidated` = 0) unless the caller set the runtime flag `flags.is_consolidated`, so only point of sale consolidation can create a consolidated invoice. The invoice then, in this order, validates the posting time, detaches the order links of a rate-adjustment debit note, clears a stale cash discount flag, values redeemed loyalty points, runs the inherited selling validation, determines whether it is subcontracted, checks required source documents unless it is a point of sale invoice or a debit note, and runs sales tax withholding validation. The individual steps are [E-ACC-SINV-239](/kb/rules/e-acc-sinv-2/#e-acc-sinv-239), [E-ACC-SINV-234](/kb/rules/e-acc-sinv-2/#e-acc-sinv-234), [E-ACC-SINV-233](/kb/rules/e-acc-sinv-2/#e-acc-sinv-233), [E-ACC-SINV-268](/kb/rules/e-acc-sinv-3/#e-acc-sinv-268) and [E-ACC-SINV-240](/kb/rules/e-acc-sinv-2/#e-acc-sinv-240).

**Conditions**

- The consolidation reset applies when the runtime flag is absent or false.
- The source document check is skipped when `is_pos` or `is_debit_note` is set.

**Porting notes**

- The order matters: loyalty value must exist before the inherited totals pass counts it as paid.

**Open questions**

- The inherited validation and tax withholding services belong to other packages.

**Evidence** [sales_invoice.py L346–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L346-L362) `SalesInvoice.validate`

**Tests cited** `TestPOSInvoiceMergeLog.test_copy_of_consolidated_invoice_computes_its_own_change_amount`, `TestSalesInvoice.test_rate_adjustment_does_not_bill_order_or_delivery_note`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-177"></a>

### E-ACC-SINV-177 · Validate dependencies

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Check project customer, POS refund, source consistency, whole stock and transaction quantities for integer units, order hold and closure and debtor account. Remove unallocated advances. Check assets then assign disposal accounts before cost center, exchange rate, account and intercompany checks. Validate coupon only if set and counted. The order status check skips returns and rows without an order. Read distinct order names in bulk and report Closed or On Hold orders once each in first occurrence order.

**Conditions**

- Check assets then assign disposal accounts before cost center, exchange rate, account and intercompany checks.
- Validate coupon only if set and counted.

**Refused when**

- Orders on hold or closed prevent further processing and are listed with their states.

**Edge cases**

- The whole-unit check also refuses a disabled unit of measure on any child row, see [E-ACC-SINV-737](/kb/rules/e-acc-sinv-6/#e-acc-sinv-737). The currency exchange rate check is [E-ACC-SINV-912](/kb/rules/e-acc-sinv-8/#e-acc-sinv-912).

**Evidence** [sales_invoice.py L364–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L364-L383) `SalesInvoice.validate`; [selling_controller.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L656-L659) `SellingController.check_sales_order_on_hold_or_close`; [stock_controller.py L2859–2893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2893) `StockController.check_for_on_hold_or_closed_status`

**Tests cited** `TestSalesInvoice.test_return_invoice_with_account_mismatch`, `TestSalesInvoice.test_party_account_not_allowed_as_income_or_tax_account`

---

<a id="e-acc-sinv-178"></a>

### E-ACC-SINV-178 · Validate checkout and delivery

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Apply POS checks when payments are included. For checkout-created invoices additionally validate mode and full payment. Check supplier delivery, then when stock is updated check warehouse and refresh quantities. Validate delivery references and invoke service-stop validation if any item defers revenue. Default missing opening indicator to No and set income summary. Checkout origin is tested independently of payment inclusion.

**Conditions**

- Apply POS checks when payments are included.
- Check supplier delivery, then when stock is updated check warehouse and refresh quantities.
- Validate delivery references and invoke service-stop validation if any item defers revenue.

**Evidence** [sales_invoice.py L385–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L385-L409) `SalesInvoice.validate`

**Tests cited** `TestSalesInvoice.test_deferred_revenue`

---

<a id="e-acc-sinv-179"></a>

### E-ACC-SINV-179 · Time returns and delivery billing

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Only nonreturns validate timesheet submission. Validate billed delivery rows, closed notes and duplicate billing by delivery detail amount. On linked returns force each nonzero timesheet hour and amount to negative absolute value. Reject a return with time rows but no original invoice.

**Conditions**

- Only nonreturns check submission of time records. Returns with time rows require an original invoice. Only linked returns negate nonzero time values.

**Refused when**

- A return carrying timesheets without an original is refused as an unsupported direct return.

**Evidence** [sales_invoice.py L411–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L411-L426) `SalesInvoice.validate`

---

<a id="e-acc-sinv-180"></a>

### E-ACC-SINV-180 · Finish invoice checks

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Check picking references and lines, take tracking bundles from picking and refresh packing. Validate putaway capacity only for stock updates outside consolidation. Compute time billing, update project time billing and derive status. Check POS payment signs by direction and validate nonzero points only for unconsolidated redemption. Check write-off eligibility, reset source and target warehouse defaults from rows then check subcontract orders and materials. For a pick list item reference compare the fetched item code only if present. A missing lookup result alone does not trigger this mismatch check.

**Conditions**

- Validate putaway capacity only for stock updates outside consolidation.
- Check POS payment signs by direction and validate nonzero points only for unconsolidated redemption.

**Refused when**

- A different item on the referenced pick row is rejected and both item codes are identified.

**Evidence** [sales_invoice.py L428–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L428-L452) `SalesInvoice.validate`; [sales_invoice.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L428-L431) `SalesInvoice.validate`; [selling_controller.py L1380–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1380-L1401) `SellingController.validate_against_pick_list_items`

**Tests cited** `TestSalesInvoice.test_update_stock_restricted_to_reserved_produced_serial_nos`

---

<a id="e-acc-sinv-182"></a>

### E-ACC-SINV-182 · Picking requires stock movement

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Skip returns and stock-updating invoices. Otherwise inspect every item for a pick list reference. Reject any such reference because the linked item requires stock movement.

**Conditions**

- Skip returns and stock-updating invoices.
- Otherwise inspect every item for a pick list reference.

**Refused when**

- A linked line blocks validation and identifies the item, row and pick list requiring stock update.

**Evidence** [sales_invoice.py L462–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L462-L472) `SalesInvoice.validate_update_stock_for_pick_list_reference`

---

<a id="e-acc-sinv-183"></a>

### E-ACC-SINV-183 · Validate repost eligibility

`validation` · trigger `validate, on_update_after_submit` · applies to Sales Invoice · confidence high

Normal validation and repost validation both check, in this order, the write-off account, the change account and the income accounts. Before an accounting repost, the invoice additionally has to be an allowed voucher type for reposting and must have no deferred revenue lines.

**Conditions**

- The additional voucher and deferred revenue checks apply to accounting reposts.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-667](/kb/rules/e-acc-sinv-6/#e-acc-sinv-667) and [E-ACC-SINV-668](/kb/rules/e-acc-sinv-6/#e-acc-sinv-668).

**Evidence** [sales_invoice.py L474–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L474-L477) `SalesInvoice.validate_accounts`; [sales_invoice.py L479–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L479-L484) `SalesInvoice.validate_for_repost`; [sales_invoice.py L376–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L376-L376) `SalesInvoice.validate`

---

<a id="e-acc-sinv-184"></a>

### E-ACC-SINV-184 · Distinct asset sales

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

On Sales Invoice only track populated asset identifiers on fixed asset lines for nonreturns. Returns skip the uniqueness set.

**Conditions**

- On Sales Invoice only track populated asset identifiers on fixed asset lines for nonreturns.
- Returns skip the uniqueness set.

**Refused when**

- An asset already seen blocks sale with its name and repeated row.

**Evidence** [sales_invoice.py L486–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L486-L498) `SalesInvoice.validate_fixed_asset`

**Tests cited** `TestSalesInvoice.test_fixed_asset_cannot_be_added_to_multiple_invoice_rows`

---

<a id="e-acc-sinv-185"></a>

### E-ACC-SINV-185 · Asset sale eligibility

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

On a fixed asset sale with an asset selected, reject stock movement first. Then require the asset's item and company to match the line and invoice. Refuse a draft asset and then check for Scrapped, Cancelled, Capitalized or Sold status, any of which blocks disposal. Check the posting date only after these tests pass.

**Conditions**

- For a non-return fixed asset row with an asset, read status, submission state, item and company before checking sale date.

**Refused when**

- Stock movement is forbidden for a fixed asset sale.
- Wrong item or company is reported with the expected values.
- A draft asset requires submission.
- Scrapped, Cancelled or Capitalized status prevents sale and is reported.
- A Sold asset cannot be sold again.

**Evidence** [sales_invoice.py L499–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L499-L523) `SalesInvoice.validate_fixed_asset`

---

<a id="e-acc-sinv-186"></a>

### E-ACC-SINV-186 · Asset references

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Every Sales Invoice fixed asset line requires an asset. When returning one also require a reference to the original invoice.

**Conditions**

- Every Sales Invoice fixed asset line requires an asset.
- When returning one also require a reference to the original invoice.

**Refused when**

- A return without its original is refused by row.
- An absent asset requires selection for the indicated item.

**Evidence** [sales_invoice.py L486–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L486-L492) `SalesInvoice.validate_fixed_asset`; [sales_invoice.py L524–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L524-L532) `SalesInvoice.validate_fixed_asset`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`

---

<a id="e-acc-sinv-187"></a>

### E-ACC-SINV-187 · Disposal date lower bound

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Look up the asset’s most recent depreciation date. No date permits sale and equality is allowed. A posting date before that depreciation date prevents disposal. Join submitted depreciation schedules for that asset to their rows with a nonempty journal reference. Take one schedule date in descending order across all finance books.

**Conditions**

- A last depreciation date exists and the proposed posting date precedes it.

**Refused when**

- Posting earlier blocks sale with row, asset and latest depreciation date.

**Evidence** [sales_invoice.py L534–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L534-L541) `SalesInvoice.validate_asset_sale_date`; [depreciation.py L423–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L423-L442) `get_last_depreciation_date`

**Tests cited** `TestSalesInvoice.test_asset_depreciation_on_sale_with_pro_rata`

---

<a id="e-acc-sinv-189"></a>

### E-ACC-SINV-189 · Revenue accounts

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For every item row, in row order, the income account (`income_account`) must belong to the invoice company, must not be a group account, and must not have account type Receivable or Payable. The checks run in that order for a row before the next row is examined, and the first failure refuses the save.

**Conditions**

- Applies to every item row whenever the invoice accounts are validated, on validation and before an accounting repost.

**Refused when**

- A company mismatch identifies row and required company.
- A group requires an individual account.
- Receivable or Payable classification requires a different income account.

**Porting notes**

- The two checks run line by line in the order company, group, account type, so the first failing line and check is reported.

**Evidence** [sales_invoice.py L547–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L547-L550) `SalesInvoice.validate_income_account`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`; [accounts_controller.py L4019–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4019-L4027) `validate_account_is_not_party_account`

**Tests cited** `TestSalesInvoice.test_sales_invoice_with_disabled_account`, `TestSalesInvoice.test_party_account_not_allowed_as_income_or_tax_account`

---

<a id="e-acc-sinv-190"></a>

### E-ACC-SINV-190 · Prepare persistence

`automation` · trigger `before_save/before_submit` · applies to Sales Invoice · confidence high

Before save compute paid amount then assign payment accounts. Before submission add remarks, check return credit only on returns and enforce configured mandatory POS fields only for checkout-created invoices.

**Conditions**

- Before save compute paid amount then assign payment accounts.
- Before submission add remarks, check return credit only on returns and enforce configured mandatory POS fields only for checkout-created invoices.

**Steps**

1. Before save compute paid amount then assign payment accounts.
2. Before submission add remarks, check return credit only on returns and enforce configured mandatory POS fields only for checkout-created invoices.

**Evidence** [sales_invoice.py L552–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L552-L554) `SalesInvoice.before_save`; [sales_invoice.py L556–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L561) `SalesInvoice.before_submit`

---

<a id="e-acc-sinv-191"></a>

### E-ACC-SINV-191 · Submission authorization and upstream state

`state` · trigger `on_submit` · applies to Sales Invoice · confidence high

On submission, in this order, a point of sale invoice with a positive grand total must have a payment row ([E-ACC-SINV-197](/kb/rules/e-acc-sinv-2/#e-acc-sinv-197)), the approval rules of Authorization Control are applied to the invoice with its base grand total ([E-ACC-SINV-674](/kb/rules/e-acc-sinv-6/#e-acc-sinv-674) to [E-ACC-SINV-678](/kb/rules/e-acc-sinv-6/#e-acc-sinv-678)), and every linked Sales Order and Delivery Note on an item row must have document status 1 (submitted). A return that does not update billed amounts in the Sales Order then empties the list of source status updates. Tax withholding is submitted, the stock-related status updates are added, the source documents and Delivery Note billing are refreshed, and payment rows without an amount are removed.

**Conditions**

- The empty payment check requires POS and positive grand total.
- Check each populated order or delivery reference.
- Only a return with order billing updates off clears the existing updater list.

**Steps**

1. Validate POS payment presence and check cached Authorization Control against document type, company, base grand total and invoice.
2. Check previous status.
3. For returns not adjusting order billing clear the updater list.
4. Submit withholding then extend updater rules, refresh previous documents and delivery billing and remove unallocated tenders.

**Refused when**

- An empty payment table on a positive POS sale requires a payment mode.
- A missing or unsubmitted linked sales order fails with the order reference.
- A missing or unsubmitted linked delivery note fails with the delivery reference.

**Edge cases**

- A stock-updating return that emptied the status update list still gets the delivery, pick list and returned quantity updates of [E-ACC-SINV-205](/kb/rules/e-acc-sinv-2/#e-acc-sinv-205) to [E-ACC-SINV-207](/kb/rules/e-acc-sinv-2/#e-acc-sinv-207), because they are added afterwards.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-674](/kb/rules/e-acc-sinv-6/#e-acc-sinv-674) through [E-ACC-SINV-678](/kb/rules/e-acc-sinv-6/#e-acc-sinv-678).

**Evidence** [sales_invoice.py L563–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L563-L582) `SalesInvoice.on_submit`; [sales_invoice.py L673–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L673-L675) `SalesInvoice.validate_pos_paid_amount`; [sales_invoice.py L1806–1818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1806-L1818) `SalesInvoice.check_prev_docstatus`; [sales_invoice.py L570–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L570-L582) `SalesInvoice.on_submit`

**Tests cited** `TestSalesInvoice.test_return_against_over_billed_so_is_not_blocked`, `TestSalesInvoice.test_return_without_update_billed_amount_skips_over_billing_check`

---

<a id="e-acc-sinv-192"></a>

### E-ACC-SINV-192 · Stock submission order

`posting` · trigger `on_submit` · applies to Sales Invoice · confidence medium

Only with `update_stock` equal to 1, after upstream updates, prepare return and legacy bundles on each nonempty regular and packed table. Validate standalone serial customers, create packed bundles, refresh reservations, post stock then check produced serial reservations. Later repost future stock and general ledgers, refresh pick lists and project material cost. Use the signed warehouse movements in [E-ACC-SINV-788](/kb/rules/e-acc-sinv-7/#e-acc-sinv-788) through [E-ACC-SINV-792](/kb/rules/e-acc-sinv-7/#e-acc-sinv-792) and the reservation checks in [E-ACC-SINV-793](/kb/rules/e-acc-sinv-7/#e-acc-sinv-793) through [E-ACC-SINV-798](/kb/rules/e-acc-sinv-7/#e-acc-sinv-798). After the ledger update check the remaining batch balance and production serial restrictions under [E-ACC-SINV-799](/kb/rules/e-acc-sinv-7/#e-acc-sinv-799) and [E-ACC-SINV-800](/kb/rules/e-acc-sinv-7/#e-acc-sinv-800). After accounting apply the conditional repost checks in [E-ACC-SINV-807](/kb/rules/e-acc-sinv-7/#e-acc-sinv-807) through [E-ACC-SINV-809](/kb/rules/e-acc-sinv-7/#e-acc-sinv-809) and refresh linked picks and projects under [E-ACC-SINV-810](/kb/rules/e-acc-sinv-7/#e-acc-sinv-810) through [E-ACC-SINV-814](/kb/rules/e-acc-sinv-7/#e-acc-sinv-814).

**Conditions**

- Only with `update_stock` equal to 1, after upstream updates, prepare return and legacy bundles on each nonempty regular and packed table.

**Steps**

1. Only with `update_stock` equal to 1, after upstream updates, prepare return and legacy bundles on each nonempty regular and packed table.
2. Validate standalone serial customers, create packed bundles, refresh reservations, post stock then check produced serial reservations.
3. Later repost future stock and general ledgers, refresh pick lists and project material cost.

**Open questions**

- How are inventory layers revalued by downstream reposting after a backdated movement?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target on a sale or source on a return, where present | Source on a sale or target on a return, where present | Signed stock units by source and target. Ordinary unbundled returns can be limited to remaining posted units. | Invert quantities before submitting cancellation rows and refresh reservations after accounting reversal. |

**Evidence** [sales_invoice.py L584–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L584-L599) `SalesInvoice.on_submit`; [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [stock_ledger.py L290–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L290-L307) `make_sl_entries`; [stock_controller.py L1449–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1462) `StockController.get_return_stock_qty`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [selling_controller.py L1151–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1151-L1160) `SellingController.validate_produced_serial_nos_against_reservation`; [selling_controller.py L932–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L932-L945) `SellingController.get_source_warehouse_ledger_qty`; [selling_controller.py L1222–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1222-L1247) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1312–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1312-L1334) `SellingController.update_stock_reservation_entries`

**Tests cited** `TestSalesInvoice.test_serialized`, `TestSalesInvoice.test_credit_note_returns_packed_serial_and_batch_items`, `TestSalesInvoice.test_update_stock_restricted_to_reserved_produced_serial_nos`

---

<a id="e-acc-sinv-193"></a>

### E-ACC-SINV-193 · Sequence asset accounting

`state` · trigger `on_submit` · applies to Sales Invoice · confidence high

Split partial assets first. For ordinary sales process depreciation before capturing disposal values and posting the ledger. For returns capture values and post the ledger before processing depreciation.

**Conditions**

- For ordinary sales process depreciation before capturing disposal values and posting the ledger.
- For returns capture values and post the ledger before processing depreciation.

**Steps**

1. Split partial assets first.
2. For ordinary sales process depreciation before capturing disposal values and posting the ledger.
3. For returns capture values and post the ledger before processing depreciation.

**Evidence** [sales_invoice.py L601–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L601-L612) `SalesInvoice.on_submit`

**Tests cited** `TestSalesInvoice.test_gle_made_when_asset_is_returned`, `TestSalesInvoice.test_asset_depreciation_on_sale_with_pro_rata`, `TestSalesInvoice.test_asset_depreciation_on_sale_without_pro_rata`

---

<a id="e-acc-sinv-194"></a>

### E-ACC-SINV-194 · Post-sale updates

`state` · trigger `on_submit` · applies to Sales Invoice · confidence high

For nonreturns refresh zero-value delivery and order billing and, unless opening, check credit then overdue threshold. Update journal references only for nonreturns whose POS integer is not 1. Unlink time on linked returns, otherwise link this name. Under Each Transaction refresh company monthly sales and projects. Update the intercompany counterpart.

**Conditions**

- For nonreturns refresh zero-value delivery and order billing and, unless opening, check credit then overdue threshold.
- Update journal references only for nonreturns whose POS integer is not 1.
- Unlink time on linked returns, otherwise link this name.

**Steps**

1. For nonreturns refresh zero-value delivery and order billing and, unless opening, check credit then overdue threshold.
2. Update journal references only for nonreturns whose POS integer is not 1.
3. Unlink time on linked returns, otherwise link this name.
4. Under Each Transaction refresh company monthly sales and projects.
5. Update the intercompany counterpart.

**Settings**

- Selling Settings `sales_update_frequency` gates immediate company and project refresh.

**Porting notes**

- Reconciliation uses the positive allocations described in [E-ACC-SINV-690](/kb/rules/e-acc-sinv-6/#e-acc-sinv-690).

**Evidence** [sales_invoice.py L619–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L619-L634) `SalesInvoice.on_submit`

**Tests cited** `TestSalesInvoice.test_company_monthly_sales`, `TestSalesInvoice.test_daily_frequency_updates_company_monthly_sales`, `TestSalesInvoice.test_total_billed_amount`

---

<a id="e-acc-sinv-195"></a>

### E-ACC-SINV-195 · Complete rewards and references

`state` · trigger `on_submit` · applies to Sales Invoice · confidence high

Count a present eligible coupon. With a program outside consolidation create earnings on nonreturns unless suppressed, or delete and regenerate original earnings on linked returns. Apply redemption for nonzero points outside consolidation when enabled. Process common-party accounting and subcontract billing, then refresh original status for linked returns.

**Conditions**

- With a program outside consolidation create earnings on nonreturns unless suppressed, or delete and regenerate original earnings on linked returns.
- Apply redemption for nonzero points outside consolidation when enabled.

**Steps**

1. Count a present eligible coupon.
2. With a program outside consolidation create earnings on nonreturns unless suppressed, or delete and regenerate original earnings on linked returns.
3. Apply redemption for nonzero points outside consolidation when enabled.
4. Process common-party accounting and subcontract billing, then refresh original status for linked returns.

**Porting notes**

- For the shared service behavior see [E-ACC-SINV-685](/kb/rules/e-acc-sinv-6/#e-acc-sinv-685) and [E-ACC-SINV-686](/kb/rules/e-acc-sinv-6/#e-acc-sinv-686).

**Evidence** [sales_invoice.py L636–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L636-L658) `SalesInvoice.on_submit`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidation_and_return_do_not_consume_coupon_again`, `TestPOSInvoiceMergeLog.test_consolidated_invoice_posts_redeemed_loyalty_amount`, `TestSalesInvoice.test_sales_invoice_against_supplier`

---

<a id="e-acc-sinv-196"></a>

### E-ACC-SINV-196 · POS refund ceiling

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For unconsolidated POS returns sum raw payments and compare to signed rounded total or grand total when rounded total is false. No explicit precision adjustment occurs. Refuse a sum below the signed obligation. Equality passes. This validation also runs on drafts and has no exemption for a zero sum.

**Conditions**

- The document includes POS payments, is a return and is outside consolidation.

**Refused when**

- A sum less than the signed obligation exceeds the displayed positive refund cap.

**Evidence** [sales_invoice.py L660–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L660-L671) `SalesInvoice.validate_pos_return`

**Tests cited** `TestSalesInvoice.test_pos_returns_with_repayment`, `TestSalesInvoice.test_partial_pos_return_refunds_total`

---

<a id="e-acc-sinv-197"></a>

### E-ACC-SINV-197 · Submission payment presence

`validation` · trigger `on_submit` · applies to Sales Invoice · confidence high

Require a payment row only on POS invoices with strictly positive numeric grand total. A zero total bypasses this guard.

**Conditions**

- Require a payment row only on POS invoices with strictly positive numeric grand total.

**Refused when**

- An empty table for such an invoice requires a payment method.

**Evidence** [sales_invoice.py L673–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L673-L675) `SalesInvoice.validate_pos_paid_amount`

**Tests cited** `TestSalesInvoice.test_pos_si_without_payment`

---

<a id="e-acc-sinv-198"></a>

### E-ACC-SINV-198 · Find closing behind merged invoices

`validation` · trigger `before_cancel` · applies to Sales Invoice · confidence high

Only for consolidated Sales Invoices look for one nonempty closing reference. Match a sale via the log’s sale link and a return via log reference rows joined to POS receipts pointing to this credit. There is no closing status filter. There is no explicit ordering, merge-log state filter or reference parent-type restriction.

**Conditions**

- Only for consolidated Sales Invoices look for one nonempty closing reference.

**Refused when**

- Finding a closing blocks cancellation and directs the operator to cancel that closing.

**Evidence** [sales_invoice.py L677–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L677-L686) `SalesInvoice.check_if_consolidated_invoice`; [sales_invoice.py L688–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L688-L708) `SalesInvoice.get_pos_closing_entry_of_consolidated_invoice`

**Tests cited** `TestPOSInvoiceMergeLog.test_every_consolidated_credit_note_needs_the_closing_entry_cancelled`

---

<a id="e-acc-sinv-199"></a>

### E-ACC-SINV-199 · Protect direct checkout sales

`validation` · trigger `before_cancel` · applies to Sales Invoice · confidence high

For checkout-created Sales Invoices with a closing link look up its document status. Missing or nonsubmitted closings do not block here. A linked submitted closing prevents cancellation of the sale.

**Conditions**

- The invoice originated in checkout and carries a closing reference.
- Only submitted closings trigger refusal.

**Refused when**

- A submitted closing must be cancelled before its linked sale.

**Evidence** [sales_invoice.py L710–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L710-L721) `SalesInvoice.check_if_created_using_pos_and_pos_closing_entry_generated`

**Tests cited** `TestPOSClosingEntry.test_closing_entries_with_sales_invoice`

---

<a id="e-acc-sinv-200"></a>

### E-ACC-SINV-200 · Prepare cancellation

`state` · trigger `before_cancel` · applies to Sales Invoice · confidence high

Check deferred return cancellation, direct checkout closing and consolidated closing in order before inherited checks. Restore time links to the original for linked returns or clear them otherwise. For linked returns with deferred lines referencing sale items, lock the original and match the return’s active ledger by detail and deferred account. If any matched original line has a nonzero booked debit in either currency, including draft journal reservations, prevent cancellation. Without matching entries continue.

**Conditions**

- Check deferred return cancellation, direct checkout closing and consolidated closing in order before inherited checks.
- Restore time links to the original for linked returns or clear them otherwise.

**Steps**

1. Check deferred return cancellation, direct checkout closing and consolidated closing in order before inherited checks.
2. Restore time links to the original for linked returns or clear them otherwise.

**Refused when**

- The original invoice’s deferred revenue entries must be cancelled or deleted before this credit note can be cancelled.

**Evidence** [sales_invoice.py L723–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L723-L730) `SalesInvoice.before_cancel`; [deferred_revenue.py L359–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L359-L392) `validate_deferred_revenue_return_cancellation`; [deferred_revenue.py L283–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L283-L356) `get_already_booked_amounts`

---

<a id="e-acc-sinv-201"></a>

### E-ACC-SINV-201 · Recompute source billing on cancellation

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence high

Check return payment links then invoke inherited cancellation and check order holds or closure. Clear updater rules on returns skipping order billing. Extend rules and refresh upstream status and delivery billing. Update zero-amount note and order billing only on nonreturns. Cancel withholding next. Only nonreturns check order status, collecting distinct linked orders in encounter order and refusing Closed or On Hold states. The inherited cancellation removes the invoice from bank transactions, cancels system-generated Credit Note journals that reference it, cancels its exchange gain or loss journal and common party journal, and, when Accounts Settings `unlink_payment_on_cancellation_of_invoice` is on, unlinks it from payment entries.

**Conditions**

- Update zero-amount note and order billing only on nonreturns.

**Steps**

1. Check return payment links then invoke inherited cancellation and check order holds or closure.
2. Clear updater rules on returns skipping order billing.
3. Extend rules and refresh upstream status and delivery billing.
4. Update zero-amount note and order billing only on nonreturns.
5. Cancel withholding next.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice` enables unlinking payment entries.

**Refused when**

- Cancellation stops with the affected orders and their blocking statuses.

**Evidence** [sales_invoice.py L732–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L732-L753) `SalesInvoice.on_cancel`; [selling_controller.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L656-L659) `SellingController.check_sales_order_on_hold_or_close`; [stock_controller.py L2859–2893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2893) `StockController.check_for_on_hold_or_closed_status`; [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `AccountsController.on_cancel`; [accounts_controller.py L2392–2408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2392-L2408) `AccountsController.cancel_system_generated_credit_debit_notes`

**Tests cited** `TestSalesInvoice.test_serialized_cancel`, `TestSalesInvoice.test_return_without_update_billed_amount_skips_over_billing_check`

---

<a id="e-acc-sinv-202"></a>

### E-ACC-SINV-202 · Reverse stock and books

`posting` · trigger `on_cancel` · applies to Sales Invoice · confidence high

When updating stock invoke stock ledger processing first. Process depreciation then cancel general ledger entries. Only with stock update refresh reservations, repost future ledgers, update pick lists and project consumption. Store Cancelled. Both stock branches require equality with one. Asset processing and general ledger cancellation are independent of this flag.

**Conditions**

- When updating stock invoke stock ledger processing first.
- Only with stock update refresh reservations, repost future ledgers, update pick lists and project consumption.

**Steps**

1. When updating stock invoke stock ledger processing first.
2. Process depreciation then cancel general ledger entries.
3. Only with stock update refresh reservations, repost future ledgers, update pick lists and project consumption.
4. Store Cancelled.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credits | Original debits | Invoice entries through the cancellation service. | This operation initiates reversal. |

**Evidence** [sales_invoice.py L754–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L767) `SalesInvoice.on_cancel`

**Tests cited** `TestSalesInvoice.test_serialized_cancel`, `TestSalesInvoice.test_gle_made_when_asset_is_returned`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-203"></a>

### E-ACC-SINV-203 · Reverse secondary links

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence high

Cancel counted coupon use when present. Under Each Transaction update monthly sales and project totals. With a program outside consolidation remove sale earnings or rebuild original earnings on a linked return. Unlink intercompany and timesheet references.

**Conditions**

- Cancel counted coupon use when present.

**Steps**

1. Cancel counted coupon use when present.
2. Under Each Transaction update monthly sales and project totals.
3. With a program outside consolidation remove sale earnings or rebuild original earnings on a linked return.
4. Unlink intercompany and timesheet references.

**Settings**

- Selling Settings `sales_update_frequency` controls immediate totals.

**Evidence** [sales_invoice.py L769–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L769-L784) `SalesInvoice.on_cancel`

**Tests cited** `TestSalesInvoice.test_company_monthly_sales`, `TestSalesInvoice.test_amended_sales_invoice_drops_its_cancelled_purchase_invoice`

---

<a id="e-acc-sinv-204"></a>

### E-ACC-SINV-204 · Finish sales reversal

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence high

Ignore backlinks from general, stock and payment ledgers, valuation and accounting or payment repost records and their items, payment unreconciliation records and children, bundles, inspections and withholding entries. Delete automatic batches. For a checkout-origin POS Sales Invoice return without a closing cancel every POS invoice linked to it as consolidated sale. Update subcontract billing and refresh the original status for linked returns.

**Conditions**

- For a checkout-origin POS Sales Invoice return without a closing cancel every POS invoice linked to it as consolidated sale.

**Steps**

1. Ignore backlinks from general, stock and payment ledgers, valuation and accounting or payment repost records and their items, payment unreconciliation records and children, bundles, inspections and withholding entries.
2. Delete automatic batches.
3. For a checkout-origin POS Sales Invoice return without a closing cancel every POS invoice linked to it as consolidated sale.
4. Update subcontract billing and refresh the original status for linked returns.

**Evidence** [sales_invoice.py L785–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L785-L815) `SalesInvoice.on_cancel`; [sales_invoice.py L912–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L912-L919) `SalesInvoice.cancel_pos_invoice_credit_note_generated_during_sales_invoice_mode`

---

<a id="e-acc-sinv-205"></a>

### E-ACC-SINV-205 · Order delivery quantity

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

Only stock-updating invoices add an order delivery rule. Join invoice and delivery lines by order detail and convert each source quantity to stock units, specifying the target conversion factor. Track delivered quantity against ordered quantity, delivery percentage, status and overflow.

**Conditions**

- Only stock-updating invoices add an order delivery rule.

**Steps**

1. Only stock-updating invoices add an order delivery rule.
2. Join invoice and delivery lines by order detail and convert each source quantity to stock units, specifying the target conversion factor.
3. Track delivered quantity against ordered quantity, delivery percentage, status and overflow.

**Formula**

Source contribution equals quantity times `conversion_factor`.

**Evidence** [sales_invoice.py L817–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L817-L842) `SalesInvoice.update_status_updater_args`

**Tests cited** `TestSalesInvoice.test_multiple_uom_in_selling`

---

<a id="e-acc-sinv-206"></a>

### E-ACC-SINV-206 · Pick list completion

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

For stock updates combine invoice and delivery stock quantities by pick line against picked quantity. Maintain delivered quantity, parent delivery percentage and status using the pick list reference.

**Steps**

1. For stock updates combine invoice and delivery stock quantities by pick line against picked quantity.
2. Maintain delivered quantity, parent delivery percentage and status using the pick list reference.

**Formula**

Delivered basis equals `stock_qty` from both linked sources.

**Evidence** [sales_invoice.py L817–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L817-L819) `SalesInvoice.update_status_updater_args`; [sales_invoice.py L843–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L843-L862) `SalesInvoice.update_status_updater_args`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-207"></a>

### E-ACC-SINV-207 · Returned order units

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

Only a stock-updating return adds the returned quantity rule by order detail. Include stock-updating return invoices and return delivery notes and specify target unit conversion.

**Conditions**

- Only a stock-updating return adds the returned quantity rule by order detail.

**Steps**

1. Only a stock-updating return adds the returned quantity rule by order detail.
2. Include stock-updating return invoices and return delivery notes and specify target unit conversion.

**Formula**

Each contribution equals negative quantity times `conversion_factor`.

**Evidence** [sales_invoice.py L817–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L817-L819) `SalesInvoice.update_status_updater_args`; [sales_invoice.py L864–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L864-L882) `SalesInvoice.update_status_updater_args`

**Tests cited** `TestSalesInvoice.test_return_sales_invoice`

---

<a id="e-acc-sinv-209"></a>

### E-ACC-SINV-209 · Remove timesheet invoice links

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence high

On cancellation, for each time row of the invoice the Timesheet is loaded, every time log pointing at this invoice has its invoice link cleared, the sheet totals, billed percentage and status are recalculated, and all rows are written directly without the post-submission validation.

**Conditions**

- Runs for every row of the invoice timesheet table.

**Evidence** [sales_invoice.py L905–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L905-L910) `SalesInvoice.unlink_sales_invoice_from_timesheets`; [timesheet.py L426–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L426-L434) `Timesheet.unlink_sales_invoice`

---

<a id="e-acc-sinv-211"></a>

### E-ACC-SINV-211 · Checkout form options

`defaulting` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.SalesInvoice.set_missing_values` · applies to Sales Invoice · confidence high

Use profile print format or POS Invoice if that format is not disabled. Only with a profile return format, rate and discount edit options, source, campaign, medium, printing before payment and default payment preference. The last defaults to 1 for an absent key.

**Conditions**

- Use profile print format or POS Invoice if that format is not disabled.
- Only with a profile return format, rate and discount edit options, source, campaign, medium, printing before payment and default payment preference.

**Steps**

1. Use profile print format or POS Invoice if that format is not disabled.
2. Only with a profile return format, rate and discount edit options, source, campaign, medium, printing before payment and default payment preference.
3. The last defaults to 1 for an absent key.

**Edge cases**

- The edit options read `allow_user_to_edit_rate` and `allow_user_to_edit_discount`.

**Evidence** [sales_invoice.py L946–960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L946-L960) `SalesInvoice.set_missing_values`

---

<a id="e-acc-sinv-212"></a>

### E-ACC-SINV-212 · Subscription refresh

`state` · trigger `called-by:PaymentEntry.trigger_invoice_update_for_subscriptions` · applies to Sales Invoice · confidence high

When the invoice has a `subscription`, the subscription status is recalculated and the Subscription is saved, bypassing permissions. A Payment Entry calls this for every referenced Sales Invoice that has a subscription; an error raised there is caught and logged. An invoice without a subscription does nothing.

**Conditions**

- `subscription` is set on the invoice.

**Evidence** [sales_invoice.py L962–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L962-L964) `SalesInvoice.refresh_subscription_status`; [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`; [payment_entry.py L606–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L606-L618) `PaymentEntry.trigger_invoice_update_for_subscriptions`

---

<a id="e-acc-sinv-214"></a>

### E-ACC-SINV-214 · Persist timesheet changes

`state` · trigger `on_submit/before_cancel` · applies to Sales Invoice · confidence high

For each populated sheet link load the sheet, update its matching detail then recalculate amounts and billed percentage. Bypass post-submit validation, derive status and write all records directly. The billed percentage is billed amount times 100 divided by billable amount when both are positive, otherwise billed hours times 100 divided by billable hours when both are positive, otherwise 0. The sheet status becomes Billed at 100 or more, Partially Billed above 0 and below 100 (both compared at the precision of `per_billed`), and Completed when the sheet itself carries a sales invoice.

**Conditions**

- For each populated sheet link load the sheet, update its matching detail then recalculate amounts and billed percentage.

**Steps**

1. For each populated sheet link load the sheet, update its matching detail then recalculate amounts and billed percentage.
2. Bypass post-submit validation, derive status and write all records directly.

**Evidence** [sales_invoice.py L973–982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L973-L982) `SalesInvoice.update_time_sheet`; [timesheet.py L173–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L173-L178) `Timesheet.calculate_percentage_billed`; [timesheet.py L184–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L184-L194) `Timesheet.set_status`

---

<a id="e-acc-sinv-215"></a>

### E-ACC-SINV-215 · Accumulate subcontract billing

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

Group numeric stock quantities by nonempty inward order detail. Update only matching submitted received rows in one conditional database update, adding on submit and subtracting for any other action. Empty input does nothing.

**Conditions**

- Update only matching submitted received rows in one conditional database update, adding on submit and subtracting for any other action.

**Steps**

1. Group numeric stock quantities by nonempty inward order detail.
2. Update only matching submitted received rows in one conditional database update, adding on submit and subtracting for any other action.
3. Empty input does nothing.

**Formula**

New `billed_qty` equals previous `billed_qty` plus the signed sum of `stock_qty` by `scio_detail`.

**Evidence** [sales_invoice.py L984–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L984-L995) `SalesInvoice.update_billed_qty_in_scio`; [sales_invoice.py L997–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L997-L1002) `SalesInvoice.get_scio_self_rm_stock_qty`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-216"></a>

### E-ACC-SINV-216 · Choose time log to relink

`state` · trigger `called-by:SalesInvoice.update_time_sheet` · applies to Sales Invoice · confidence high

Require exact log identifier equality. Set the supplied invoice reference if a project is present or the log lacks an invoice. When clearing also allow a link to this invoice or, for linked returns, the original sale. Leave every other link unchanged.

**Conditions**

- Require exact log identifier equality.
- Set the supplied invoice reference if a project is present or the log lacks an invoice.
- When clearing also allow a link to this invoice or, for linked returns, the original sale.

**Steps**

1. Require exact log identifier equality.
2. Set the supplied invoice reference if a project is present or the log lacks an invoice.
3. When clearing also allow a link to this invoice or, for linked returns, the original sale.
4. Leave every other link unchanged.

**Evidence** [sales_invoice.py L1004–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1004-L1023) `SalesInvoice.update_time_sheet_detail`

---

<a id="e-acc-sinv-217"></a>

### E-ACC-SINV-217 · Repost changed accounts

`automation` · trigger `on_update_after_submit` · applies to Sales Invoice · confidence high

Compare additional discount, cash or bank, change, write-off, loyalty redemption and unrealized profit or loss accounts and opening indicator. Also compare item income, expense and discount accounts and tax account heads. Only a detected change triggers repost validation followed by accounting repost. Also compare every enabled accounting dimension, cost center and project on the header and both child tables. Compare old children by position, so appended rows alone escape comparison and shorter lists may fail indexing. On a change that passes validation insert and submit a Repost Accounting Ledger for this company with this invoice as its voucher, bypassing permissions.

**Conditions**

- A submitted invoice is being updated. Any unequal monitored header or child field triggers the repost checks.

**Steps**

1. Compare additional discount, cash or bank, change, write-off, loyalty redemption and unrealized profit or loss accounts and opening indicator.
2. Also compare item income, expense and discount accounts and tax account heads.
3. Only a detected change triggers repost validation followed by accounting repost.

**Evidence** [sales_invoice.py L1025–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1025-L1042) `SalesInvoice.on_update_after_submit`; [accounts_controller.py L3596–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3614) `AccountsController.check_if_fields_updated`; [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`; [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestSalesInvoice.test_pos_change_account_edited_after_submit`, `TestSalesInvoice.test_system_generated_exchange_gain_or_loss_je_after_repost`

---

<a id="e-acc-sinv-218"></a>

### E-ACC-SINV-218 · Nonpayment credit notes

`state` · trigger `before_save` · applies to Sales Invoice · confidence high

On a non-POS return clear the entire payments table, set both paid totals to zero and stop before conversion or loyalty addition.

**Conditions**

- On a non-POS return clear the entire payments table, set both paid totals to zero and stop before conversion or loyalty addition.

**Evidence** [sales_invoice.py L1044–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1044-L1052) `SalesInvoice.set_paid_amount`

**Tests cited** `TestSalesInvoice.test_return_sales_invoice`

---

<a id="e-acc-sinv-219"></a>

### E-ACC-SINV-219 · Paid totals in two currencies

`calculation` · trigger `before_save/validate` · applies to Sales Invoice, POS Invoice · confidence high

Set each tender base amount to amount times conversion rate rounded to base paid precision. Sum raw document amounts and those rounded base amounts separately. For active redemption with nonzero loyalty value add that value in base and divide it by exchange rate for document currency. Round each final total to its own precision.

**Steps**

1. Set each tender base amount to amount times conversion rate rounded to base paid precision.
2. Sum raw document amounts and those rounded base amounts separately.
3. For active redemption with nonzero loyalty value add that value in base and divide it by exchange rate for document currency.
4. Round each final total to its own precision.

**Edge cases**

- The redemption division has no local zero-rate guard.

**Porting notes**

- The inherited calculation in [E-ACC-SINV-717](/kb/rules/e-acc-sinv-6/#e-acc-sinv-717) uses a different rounding sequence.

**Formula**

Paid equals sum of tenders plus eligible loyalty divided by `conversion_rate`. Base paid equals sum of rounded base tenders plus eligible loyalty.

**Evidence** [sales_invoice.py L1054–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1054-L1064) `SalesInvoice.set_paid_amount`

**Tests cited** `TestPOSInvoice.test_paid_and_change_amount_are_recomputed_on_submit`, `TestPOSInvoiceMergeLog.test_consolidated_invoice_posts_redeemed_loyalty_amount`, `TestSalesInvoice.test_pos_change_amount_multi_currency_gl_entry`

---

<a id="e-acc-sinv-221"></a>

### E-ACC-SINV-221 · One billing per time log

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

On nonreturns reject a detail already seen and track details when both sheet and detail are supplied. Check each tracked detail for a persisted invoice link.

**Conditions**

- On nonreturns reject a detail already seen and track details when both sheet and detail are supplied.

**Refused when**

- A repeated time log is refused with row and sheet.
- A populated invoice reference prevents billing again and identifies the existing invoice.

**Evidence** [sales_invoice.py L1073–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1073-L1095) `SalesInvoice.validate_time_sheets_are_submitted`

---

<a id="e-acc-sinv-222"></a>

### E-ACC-SINV-222 · Timesheet eligibility

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For populated sheet links on nonreturns accept Submitted, Payslip, Partially Billed or Billed. A blank customer is acceptable. Reject any other sheet status or a populated sheet customer different from the invoice customer.

**Conditions**

- A nonreturn includes a timesheet link.
- Customer equality is enforced when the sheet has a customer.

**Refused when**

- A different status makes the sheet ineligible.
- A specified customer different from the invoice customer is reported with row and sheet.

**Evidence** [sales_invoice.py L1097–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1097-L1108) `SalesInvoice.validate_time_sheets_are_submitted`

---

<a id="e-acc-sinv-223"></a>

### E-ACC-SINV-223 · Choose sale profile

`defaulting` · trigger `called-by:SalesInvoice.set_missing_values` · applies to Sales Invoice · confidence high

Skip all POS defaults unless integer `is_pos` equals 1. Default missing change account to cached company cash account. Unless `ignore_pos_profile` is set, resolve a missing company profile and return early if unavailable. Load any selected profile. Automatic lookup takes the first permission-listed session-user default, filtering by company when given, without excluding disabled defaults. On no match with a company, take the first permitted enabled company profile without requiring assignment. Neither query orders its results. With no profile and lookup suppressed the method returns an empty mapping.

**Conditions**

- Skip all POS defaults unless integer `is_pos` equals 1.
- Unless `ignore_pos_profile` is set, resolve a missing company profile and return early if unavailable.

**Steps**

1. Skip all POS defaults unless integer `is_pos` equals 1.
2. Default missing change account to cached company cash account.
3. Unless `ignore_pos_profile` is set, resolve a missing company profile and return early if unavailable.
4. Load any selected profile.

**Evidence** [sales_invoice.py L1110–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1110-L1134) `SalesInvoice.set_pos_fields`; [get_item_details.py L1844–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1844-L1879) `get_pos_profile`; [sales_invoice.py L1197–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1197-L1209) `SalesInvoice.set_pos_fields`

---

<a id="e-acc-sinv-224"></a>

### E-ACC-SINV-224 · Apply sale profile

`defaulting` · trigger `called-by:SalesInvoice.set_missing_values` · applies to Sales Invoice · confidence high

Outside validation populate modes, tax category, missing customer and pricing bypass. Use populated profile change account and company address even in validation. Copy currency, letterhead, terms template, company, print heading, write-off account and center, charge template, discount basis and cost center, filling only false fields during validation. Reset conversion rate to zero if currency changed. Outside validation every field in that list, and the mode table, tax category and pricing rule bypass, take the profile value even when it is empty, so a previously entered value can be cleared. All of this happens only when a profile was loaded; with no profile the invoice keeps its values.

**Conditions**

- A POS Profile was loaded for an invoice with `is_pos`.
- During validation only empty fields are filled from the copied field list.

**Evidence** [sales_invoice.py L1136–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1136-L1169) `SalesInvoice.set_pos_fields`; [sales_invoice.py L1132–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1132-L1136) `SalesInvoice.set_pos_fields`; [sales_invoice.py L1112–1113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1112-L1113) `SalesInvoice.set_pos_fields`

---

<a id="e-acc-sinv-225"></a>

### E-ACC-SINV-225 · Price list and item profile

`defaulting` · trigger `called-by:SalesInvoice.set_missing_values` · applies to Sales Invoice · confidence high

Prefer customer default price list then customer group default then profile, using profile alone without a customer. Keep the existing list if none resolves. For coded items request profile details with `update_data` enabled and apply all returned fields outside validation or only missing values during validation. The helper offers populated income and expense accounts, center and warehouse even for existing values. With a warehouse it also returns actual bin stock summed across that warehouse and all descendants without permission filtering, defaulting a null sum to zero.

**Conditions**

- Prefer customer default price list then customer group default then profile, using profile alone without a customer.
- Keep the existing list if none resolves.
- For coded items request profile details with `update_data` enabled and apply all returned fields outside validation or only missing values during validation.

**Steps**

1. Prefer customer default price list then customer group default then profile, using profile alone without a customer.
2. Keep the existing list if none resolves.
3. For coded items request profile details with `update_data` enabled and apply all returned fields outside validation or only missing values during validation.

**Evidence** [sales_invoice.py L1171–1195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1171-L1195) `SalesInvoice.set_pos_fields`; [get_item_details.py L1819–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1819-L1835) `get_pos_profile_item_details_`; [get_item_details.py L1944–1968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1944-L1968) `_get_bin_details`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-acc-sinv-226"></a>

### E-ACC-SINV-226 · Prevent duplicate delivery defaults

`defaulting` · trigger `called-by:SalesInvoice.set_missing_values` · applies to Sales Invoice · confidence high

When a POS Profile was loaded and the caller is not validating, `update_stock` is forced to 0 if any item row has a delivery detail, otherwise it takes the profile `update_stock` converted to an integer. In both modes, when a profile was loaded, empty `terms` are read from the chosen terms template and an empty tax table is filled from the chosen tax template. The loaded profile (or an empty mapping) is returned.

**Conditions**

- A POS Profile was loaded.
- The stock flag is changed only outside validation.

**Settings**

- POS Profile `update_stock` supplies the non-delivered default.

**Evidence** [sales_invoice.py L1197–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1197-L1209) `SalesInvoice.set_pos_fields`; [sales_invoice.py L1132–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1132-L1136) `SalesInvoice.set_pos_fields`

---

<a id="e-acc-sinv-227"></a>

### E-ACC-SINV-227 · Company abbreviation

`defaulting` · trigger `called-by:SalesInvoice.get_company_abbr` · applies to Sales Invoice · confidence high

Query the invoice company by name and return the first abbreviation. An empty result has no fallback.

**Steps**

1. Query the invoice company by name and return the first abbreviation.
2. An empty result has no fallback.

**Porting notes**

- The trigger names the callable helper itself. No specific production caller is established by this package.

**Evidence** [sales_invoice.py L1211–1212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1211-L1212) `SalesInvoice.get_company_abbr`

---

<a id="e-acc-sinv-228"></a>

### E-ACC-SINV-228 · Debtor classification

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Resolve an absent debtor account by customer and company. Read its cached classification and currency and require a Balance Sheet account.

**Conditions**

- Read its cached classification and currency and require a Balance Sheet account.

**Refused when**

- An unresolved customer account invokes the missing party account failure.
- Missing cached account data requires a debit account.
- A non-balance-sheet destination requires reparenting or choosing a different account.

**Evidence** [sales_invoice.py L1214–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1214-L1235) `SalesInvoice.validate_debit_to_acc`

---

<a id="e-acc-sinv-229"></a>

### E-ACC-SINV-229 · Receivable currency

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

When a customer exists require a Receivable account type. After successful checks set the party account currency from the account.

**Conditions**

- When a customer exists require a Receivable account type.
- After successful checks set the party account currency from the account.

**Refused when**

- A different classification requires changing type or choosing a receivable.

**Evidence** [sales_invoice.py L1237–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1237-L1247) `SalesInvoice.validate_debit_to_acc`

**Tests cited** `TestSalesInvoice.test_multi_currency_gle`

---

<a id="e-acc-sinv-230"></a>

### E-ACC-SINV-230 · Prune unused tenders

`state` · trigger `on_submit` · applies to Sales Invoice · confidence high

Remove zero, null and empty amounts in memory. Delete database payment rows with this parent name and amount exactly zero, without testing parent type.

**Conditions**

- Delete database payment rows with this parent name and amount exactly zero, without testing parent type.

**Steps**

1. Remove zero, null and empty amounts in memory.
2. Delete database payment rows with this parent name and amount exactly zero, without testing parent type.

**Evidence** [sales_invoice.py L1249–1256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1249-L1256) `SalesInvoice.clear_unallocated_mode_of_payments`

---

<a id="e-acc-sinv-231"></a>

### E-ACC-SINV-231 · Match order and delivery sources

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Compare linked order and delivery headers by customer, company, project and currency, and details by item code, additionally testing unit and conversion factor only on nonreturns. Collect distinct references for each lookup but allow repeated detail links. Require each referenced record to exist. Skip null or empty source fields, otherwise cast the source value to the target field type before enforcing equality on the header or row.

**Conditions**

- The invoice carries previous document or previous detail references to compare.

**Refused when**

- A missing referenced record is identified as invalid.
- A mismatch reports the field and expected value, including the row position for a detail.
- The shared duplicate-reference refusal is disabled for both invoice detail mappings.

**Evidence** [sales_invoice.py L1258–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1258-L1292) `SalesInvoice.validate_with_previous_doc`; [transaction_base.py L108–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L136) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L138–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L138-L144) `TransactionBase.compare_values`; [transaction_base.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L146-L155) `TransactionBase.compare_prev_doc_values`; [transaction_base.py L157–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L157-L168) `TransactionBase.get_prev_doc_reference_details`; [document.py L2016–2046](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2016-L2046) `Document.validate_value`

---

<a id="e-acc-sinv-233"></a>

### E-ACC-SINV-233 · Clear inapplicable discount flag

`state` · trigger `validate` · applies to Sales Invoice · confidence high

Clear cash or nontrade discount treatment unless the discount basis is Grand Total. Preserve it on that basis.

**Conditions**

- Clear cash or nontrade discount treatment unless the discount basis is Grand Total.

**Steps**

1. Clear cash or nontrade discount treatment unless the discount basis is Grand Total.
2. Preserve it on that basis.

**Evidence** [sales_invoice.py L1302–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1302-L1305) `SalesInvoice.clear_stale_cash_discount`

---

<a id="e-acc-sinv-234"></a>

### E-ACC-SINV-234 · Detach price corrections

`state` · trigger `validate` · applies to Sales Invoice · confidence high

For a debit note that is not a return refresh purchase order numbers in validation mode then clear subcontract status. Remove order and delivery parent and detail references and inward detail from every row. Other transactions retain links. Preserve an existing purchase order number. Otherwise read nonempty numbers from distinct linked orders and deliveries, split at commas, trim and combine distinct values in unspecified order before clearing links.

**Steps**

1. For a debit note that is not a return refresh purchase order numbers in validation mode then clear subcontract status.
2. Remove order and delivery parent and detail references and inward detail from every row.
3. Other transactions retain links.

**Evidence** [sales_invoice.py L1307–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1307-L1315) `SalesInvoice.unlink_rate_adjustment_from_orders`; [selling_controller.py L973–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L973-L988) `SellingController.set_po_nos`; [selling_controller.py L999–1006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L999-L1006) `SellingController.get_po_nos`

**Tests cited** `TestSalesInvoice.test_rate_adjustment_does_not_bill_order_or_delivery_note`

---

<a id="e-acc-sinv-235"></a>

### E-ACC-SINV-235 · Closed deliveries

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Skip returns and invoices without delivery references. Query distinct referenced notes for Closed status. A match prevents billing and all closed notes are reported together.

**Conditions**

- Skip returns and invoices without delivery references.

**Refused when**

- Any closed notes block billing and are named together.

**Evidence** [sales_invoice.py L1317–1329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1317-L1329) `SalesInvoice.validate_closed_delivery_notes`

---

<a id="e-acc-sinv-236"></a>

### E-ACC-SINV-236 · Prevent billing a reverse-mapped delivery

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Outside returns collect referenced delivery details with an originating invoice. Ignore absent origins and origins matching this invoice. Reject any remaining detail because a different invoice already originated the delivery.

**Conditions**

- A nonreturn references a delivery detail with an originating sales invoice different from this one.

**Refused when**

- A different origin blocks the row and identifies the note and invoice already billing it.

**Evidence** [sales_invoice.py L1331–1351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1331-L1351) `SalesInvoice.validate_delivery_note_rows_billed_by_invoice`

---

<a id="e-acc-sinv-237"></a>

### E-ACC-SINV-237 · Income account summary

`defaulting` · trigger `validate, called-by:RepostAccountingLedger` · applies to Sales Invoice · confidence high

Collect distinct nonempty item income accounts in first occurrence order and join with commas without spaces. Forced refresh also writes the result directly to the invoice. Validation only sets the field on the document. The forced variant, which the accounting repost uses, recalculates the list and writes it straight to the stored invoice.

**Conditions**

- Collect distinct nonempty item income accounts in first occurrence order and join with commas without spaces.

**Steps**

1. Collect distinct nonempty item income accounts in first occurrence order and join with commas without spaces.
2. Forced refresh also writes the result directly to the invoice.

**Evidence** [sales_invoice.py L1353–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1353-L1359) `SalesInvoice.set_against_income_account`; [sales_invoice.py L1361–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1361-L1363) `SalesInvoice.force_set_against_income_account`

---

<a id="e-acc-sinv-238"></a>

### E-ACC-SINV-238 · Order remarks

`defaulting` · trigger `before_submit` · applies to Sales Invoice · confidence high

Only when remarks are absent and a purchase order number exists, supply a reference to the customer order. Append the formatted order date when present.

**Conditions**

- Only when remarks are absent and a purchase order number exists, supply a reference to the customer order.
- Append the formatted order date when present.

**Steps**

1. Only when remarks are absent and a purchase order number exists, supply a reference to the customer order.
2. Append the formatted order date when present.

**Evidence** [sales_invoice.py L1365–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1365-L1370) `SalesInvoice.add_remarks`

**Tests cited** `TestSalesInvoice.test_invoice_remarks`

---

<a id="e-acc-sinv-239"></a>

### E-ACC-SINV-239 · Preserve amendment clock

`defaulting` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For new documents referencing an amendment source enable explicit posting time. Run posting time validation in every case. Imports and restores with a posting date also enable explicit time. Otherwise when explicit time is off overwrite both date and time from one current timestamp including microseconds. In manual mode parse only a supplied time and leave an absent time alone.

**Steps**

1. For new documents referencing an amendment source enable explicit posting time.
2. Run posting time validation in every case.

**Refused when**

- An unparseable supplied manual time causes an invalid posting time refusal.

**Evidence** [sales_invoice.py L1372–1377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1372-L1377) `SalesInvoice.validate_auto_set_posting_time`; [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `TransactionBase.validate_posting_time`; [pos_invoice.py L215–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L215-L216) `POSInvoice.validate`; [sales_invoice.py L351–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L351-L351) `SalesInvoice.validate`

---

<a id="e-acc-sinv-240"></a>

### E-ACC-SINV-240 · Mandatory source documents

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For nonreturn, non-POS, non-debit sales check order then delivery requirements. Apply each Yes setting unless its customer flag is truthy. Require the corresponding link on coded lines, exempting stock-updating sales and supplier-delivered order details from delivery requirements. Look up supplier delivery only for populated order details.

**Conditions**

- Apply each Yes setting unless its customer flag is truthy.
- Require the corresponding link on coded lines, exempting stock-updating sales and supplier-delivered order details from delivery requirements.
- Look up supplier delivery only for populated order details.

**Settings**

- Selling Settings `so_required` and `dn_required` enable the respective checks. Matching Customer flags exempt that customer.

**Refused when**

- A missing required source blocks saving and identifies the document type and item.

**Evidence** [sales_invoice.py L359–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L359-L360) `SalesInvoice.validate`; [sales_invoice.py L1379–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1379-L1401) `SalesInvoice.so_dn_required`; [sales_invoice.py L1403–1414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1403-L1414) `SalesInvoice.get_rows_without_delivery_note`

---

<a id="e-acc-sinv-241"></a>

### E-ACC-SINV-241 · Project eligibility

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

With project and customer set, require an existing project whose customer is the same, empty or null. Otherwise skip the lookup.

**Conditions**

- With project and customer set, require an existing project whose customer is the same, empty or null.
- Otherwise skip the lookup.

**Refused when**

- No matching project causes a customer and project incompatibility error.

**Evidence** [sales_invoice.py L1416–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1416-L1425) `SalesInvoice.validate_proj_cust`

**Tests cited** `TestSalesInvoice.test_sales_invoice_with_project_link`

---

<a id="e-acc-sinv-242"></a>

### E-ACC-SINV-242 · Tender enablement and absolute refund cap

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For a return, including a consolidated one, the absolute paid amount plus the absolute write-off amount must not exceed the absolute invoice total (rounded total, or grand total when that is zero) by more than 1.0 divided by 10.0 raised to the grand total precision plus 1.0. Payment modes are also checked for being enabled, see [E-ACC-SINV-673](/kb/rules/e-acc-sinv-6/#e-acc-sinv-673).

**Conditions**

- The cap applies to returns only.

**Refused when**

- Excess strictly above tolerance is rejected as an overpayment including write-off.

**Edge cases**

- See [E-ACC-SINV-673](/kb/rules/e-acc-sinv-6/#e-acc-sinv-673) for the disabled tender refusal.

**Formula**

The tolerated difference equals 1.0 divided by the result of raising 10.0 to the power (grand total precision + 1.0).

**Evidence** [sales_invoice.py L1427–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1427-L1438) `SalesInvoice.validate_pos`

**Tests cited** `TestSalesInvoice.test_pos_returns_with_repayment`, `TestSalesInvoice.test_partial_pos_return_refunds_total`

---

<a id="e-acc-sinv-243"></a>

### E-ACC-SINV-243 · Mandatory checkout fields

`validation` · trigger `before_submit` · applies to Sales Invoice, POS Invoice · confidence high

Skip mismatched configured type and runtime-consolidated Sales Invoices. Query required POS Field children under POS Settings directly. Ignore checkbox controls and configured fields that are absent from invoice metadata. Treat null and empty list as empty, stringify other values and accept Text Editor content containing a lowercase image tag opener. Otherwise strip HTML and whitespace and collect empty labels. Sales Invoice calls this check only for a nonzero integer checkout origin flag (`is_created_using_pos`). POS Invoice always calls it.

**Conditions**

- The configured invoice type matches this document.
- Sales Invoice also requires checkout origin and no runtime consolidation flag.
- Only required children with POS Settings as both parent and parent type qualify. Skip checkboxes and absent fields.

**Settings**

- POS Settings `invoice_type` and POS Field reqd select the requirements.

**Refused when**

- Missing labels are listed together as mandatory checkout fields with singular or plural wording.

**Evidence** [sales_invoice.py L1440–1474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1440-L1474) `SalesInvoice.validate_mandatory_pos_fields`; [sales_invoice.py L560–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L560-L561) `SalesInvoice.before_submit`; [pos_invoice.py L243–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L243-L245) `POSInvoice.before_submit`

**Tests cited** `TestPOSSettings.test_mandatory_pos_field_is_required_on_submit`, `TestPOSSettings.test_mandatory_pos_field_is_required_on_pos_sales_invoice`, `TestPOSSettings.test_mandatory_pos_field_check_does_not_load_pos_settings_document`, `TestPOSSettings.test_required_invoice_field_cannot_be_empty`

---

<a id="e-acc-sinv-244"></a>

### E-ACC-SINV-244 · Direct checkout authorization

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Require a profile when marked checkout-created. Read checkout invoice type and permit a return even in POS Invoice mode. Validate the opening after these checks. The configured POS invoice type is also stored on the invoice in `invoice_type_in_pos`.

**Conditions**

- Require a profile when marked checkout-created.
- Validate the opening after these checks.

**Settings**

- POS Settings `invoice_type` controls direct sales.

**Refused when**

- Missing profile prevents marking a checkout transaction.
- POS Invoice mode blocks direct checkout sales.

**Evidence** [sales_invoice.py L1476–1484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1476-L1484) `SalesInvoice.validate_created_using_pos`

**Tests cited** `TestSalesInvoice.test_pos_sales_invoice_creation_during_pos_invoice_mode`

---

<a id="e-acc-sinv-245"></a>

### E-ACC-SINV-245 · Full payment policy

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For submitted nonreturns whose profile disallows partial payment, round numeric paid plus write-off to grand total precision. Compare against nonzero rounded total or grand total. Equality passes. A shortfall prevents submission.

**Conditions**

- The invoice is submitted, is not a return and its profile does not allow partial payment.

**Settings**

- POS Profile `allow_partial_payment` waives the floor.

**Refused when**

- A smaller sum causes a partial-payment refusal.

**Evidence** [sales_invoice.py L1486–1500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1486-L1500) `SalesInvoice.validate_full_payment`

**Tests cited** `TestPOSInvoice.test_partial_payment`, `TestPOSInvoice.test_write_off_counts_as_paid`, `TestPOSInvoice.test_write_off_comparisons_are_rounded`, `TestPOSInvoice.test_split_payment_matching_total_is_full_payment`

---

<a id="e-acc-sinv-246"></a>

### E-ACC-SINV-246 · Exactly one active opening

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Find Open sessions for this profile newest start first. Do not filter cashier or submission state here. Require exactly one match and reject both an absent session and conflicting openings.

**Conditions**

- The opening must match the selected profile and have Open status.

**Refused when**

- No opening requires an open session for that profile.
- Multiple openings require closing or cancelling the conflicting sessions.

**Evidence** [sales_invoice.py L1502–1524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1502-L1524) `SalesInvoice.validate_pos_opening_entry`

**Tests cited** `TestPOSClosingEntry.test_backdated_pos_session`

---

<a id="e-acc-sinv-247"></a>

### E-ACC-SINV-247 · Backdated opening boundary

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

With explicit posting time combine date with supplied time or midnight. Require the opening calendar day and a timestamp at least equal to the start. A valid past posting then bypasses today’s test. Otherwise require an opening starting today, including when time is automatic.

**Conditions**

- Require the opening calendar day and a timestamp at least equal to the start.
- Otherwise require an opening starting today, including when time is automatic.

**Refused when**

- A different day or earlier instant is refused with opening and start time.
- An opening outside today requires closing and reopening unless the past posting exception applies.

**Evidence** [sales_invoice.py L1524–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1524-L1544) `SalesInvoice.validate_pos_opening_entry`

**Tests cited** `TestPOSClosingEntry.test_backdated_pos_session`

---

<a id="e-acc-sinv-248"></a>

### E-ACC-SINV-248 · Stock warehouse requirement

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

After inherited warehouse validation inspect the item list. Ignore uncoded and nonstock lines. Every remaining line must specify a warehouse. Receipts invoke this even without stock movement. Sales invoices invoke it when stock update converts to true. First check each distinct populated source, target and from warehouse on items and packed items for disabled status, a populated different company and group status in that order.

**Conditions**

- The item has a code and is a stock item.

**Refused when**

- A coded stock item without warehouse requires a warehouse for that item.
- A disabled warehouse cannot be used.
- A different warehouse company requires a warehouse of the invoice company.
- A group warehouse requires selection of a non-group warehouse.

**Evidence** [sales_invoice.py L1546–1555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1546-L1555) `SalesInvoice.validate_warehouse`; [pos_invoice.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L228-L230) `POSInvoice.validate`; [sales_invoice.py L394–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L394-L396) `SalesInvoice.validate`; [stock_controller.py L2010–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2010-L2028) `StockController.validate_warehouse`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [utils.py L653–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L653-L666) `is_group_warehouse`; [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `validate_disabled_warehouse`

---

<a id="e-acc-sinv-249"></a>

### E-ACC-SINV-249 · No second delivery movement

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Only when integer stock update is enabled collect all populated delivery note links. Reject the stock update if the collection is nonempty.

**Conditions**

- Only when integer stock update is enabled collect all populated delivery note links.

**Refused when**

- Any such link blocks stock movement and identifies the delivery notes.

**Evidence** [sales_invoice.py L1557–1568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1557-L1568) `SalesInvoice.validate_delivery_note`

---

<a id="e-acc-sinv-250"></a>

### E-ACC-SINV-250 · Clear non-POS write-off account

`state` · trigger `validate` · applies to Sales Invoice · confidence high

When payment inclusion is off clear an existing write-off account. Leave it unchanged on POS documents.

**Conditions**

- When payment inclusion is off clear an existing write-off account.

**Steps**

1. When payment inclusion is off clear an existing write-off account.
2. Leave it unchanged on POS documents.

**Edge cases**

- This runs after the account checks of [E-ACC-SINV-253](/kb/rules/e-acc-sinv-2/#e-acc-sinv-253), so a non point of sale invoice with a write-off amount can have the company account filled in and then cleared again in the same validation.

**Evidence** [sales_invoice.py L1570–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1570-L1572) `SalesInvoice.allow_write_off_only_on_pos`; [sales_invoice.py L376–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L376-L376) `SalesInvoice.validate`; [sales_invoice.py L448–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L448-L448) `SalesInvoice.validate`

---

<a id="e-acc-sinv-251"></a>

### E-ACC-SINV-251 · Subcontract source consistency

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Only when subcontracting is indicated require every row to carry either an order or inward detail. Check all fetched order flags, with an empty result passing.

**Conditions**

- Only when subcontracting is indicated require every row to carry either an order or inward detail.

**Refused when**

- A line with neither link requires an order or inward order reference.
- Any fetched ordinary order blocks mixed subcontract billing.

**Evidence** [sales_invoice.py L1574–1589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1574-L1589) `SalesInvoice.validate_subcontracted_sales_order`

---

<a id="e-acc-sinv-252"></a>

### E-ACC-SINV-252 · Remaining inward material

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

When inward details exist fetch submitted received rows and compare summed stock quantity per reference to remaining capacity. Equality passes.

**Conditions**

- When inward details exist fetch submitted received rows and compare summed stock quantity per reference to remaining capacity.

**Refused when**

- An excess identifies row, item, requested stock units and maximum.

**Edge cases**

- Missing submitted rows are dereferenced without a fallback.

**Formula**

Capacity equals the larger of `required_qty` and `consumed_qty` minus `billed_qty`.

**Evidence** [sales_invoice.py L1591–1615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1591-L1615) `SalesInvoice.validate_scio_self_rm_qty`

---

<a id="e-acc-sinv-253"></a>

### E-ACC-SINV-253 · Default write-off account

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

For nonzero numeric write-off with no account try the cached company write-off account. Zero bypasses both checks.

**Steps**

1. For nonzero numeric write-off with no account try the cached company write-off account.
2. Zero bypasses both checks.

**Settings**

- Company `write_off_account` supplies the fallback.

**Refused when**

- A remaining missing account requires a write-off destination.

**Evidence** [sales_invoice.py L1617–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1617-L1622) `SalesInvoice.validate_write_off_account`

**Tests cited** `TestSalesInvoice.test_auto_write_off_amount`

---

<a id="e-acc-sinv-254"></a>

### E-ACC-SINV-254 · Require change destination

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Zero numeric change requires no account. Nonzero numeric change needs a change account.

**Conditions**

- Zero numeric change requires no account.

**Refused when**

- If missing, the invoice is refused until a change account is supplied.

**Evidence** [sales_invoice.py L1624–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1624-L1626) `SalesInvoice.validate_account_for_change_amount`

---
