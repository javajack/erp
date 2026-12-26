---
title: "E-STK-RCPT-DLV: rules 186 to 306"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 3 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-186"></a>

### E-STK-RCPT-DLV-186 · Amendment trip

`state` · trigger `before_insert` · applies to Delivery Note · confidence high

Before inserting an amendment clear the trip reference. Ordinary inserts retain the supplied value.

**Conditions**

- Before inserting an amendment clear the trip reference.

**Evidence** [delivery_note.py L310–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L310-L312) `DeliveryNote.before_insert`

**Tests cited** `TestDeliveryNote.test_trip_and_transport_details_are_not_copied`

---

<a id="e-stk-rcpt-dlv-187"></a>

### E-STK-RCPT-DLV-187 · Order requirement

`validation` · trigger `validate` · applies to Delivery Note · confidence high

Skip returns. When Selling Settings `so_required` equals Yes require `against_sales_order` on every item.

**Conditions**

- Skip returns.
- When Selling Settings `so_required` equals Yes require `against_sales_order` on every item.

**Settings**

- Selling Settings `so_required` activates the order requirement. The schema declares no explicit default for `so_required`.

**Refused when**

- The first missing order identifies the item requiring it.

**Evidence** [delivery_note.py L300–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L300-L308) `DeliveryNote.so_required`; [selling_settings.json L109–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L109-L114) `<module>`

**Tests cited** `TestDeliveryNote.test_return_allowed_when_sales_order_required`

---

<a id="e-stk-rcpt-dlv-188"></a>

### E-STK-RCPT-DLV-188 · Delivery checks

`automation` · trigger `validate` · applies to Delivery Note · confidence medium

Check posting time and restore return destinations before inherited validation. Check paired references, compute status, enforce order and project rules, check held or closed orders and warehouses. Check whole stock and transaction quantities in their respective units. Compare references, verify pick rows, copy picking bundles, rebuild packing, check putaway and refresh stock.

**Open questions**

- Which additional constraints do inherited selling, reservation and capacity handlers impose?

**Evidence** [delivery_note.py L314–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L314-L331) `DeliveryNote.validate`

---

<a id="e-stk-rcpt-dlv-189"></a>

### E-STK-RCPT-DLV-189 · Default warehouses

`defaulting` · trigger `validate` · applies to Delivery Note · confidence high

Default missing installation status to Not Installed and check reservations. For changed nonempty saved warehouse defaults propagate to saved rows only when none of those row values changed, then recheck write access. Include packed rows only for source and skip supplier-delivered rows for source assignment. Clear a default when main rows have multiple values, ignoring supplier deliveries for source.

**Conditions**

- For changed nonempty saved warehouse defaults propagate to saved rows only when none of those row values changed, then recheck write access.

**Refused when**

- Failed write access after propagation denies the change.

**Evidence** [delivery_note.py L333–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L333-L338) `DeliveryNote.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `TransactionBase.copy_changed_default_field`

---

<a id="e-stk-rcpt-dlv-190"></a>

### E-STK-RCPT-DLV-190 · Internal return destination

`defaulting` · trigger `validate` · applies to Delivery Note · confidence high

For internal customer returns with original document and at least one `dn_detail` fetch targets by those row names. Skip missing targets. Fill empty row targets from originals and preserve equal ones.

**Conditions**

- For internal customer returns with original document and at least one `dn_detail` fetch targets by those row names.
- Skip missing targets.

**Refused when**

- A conflicting destination identifies row, original and required warehouse.

**Evidence** [delivery_note.py L340–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L340-L366) `DeliveryNote.set_internal_return_target_warehouse`

**Tests cited** `TestDeliveryNote.test_internal_return_keeps_target_warehouse`

---

<a id="e-stk-rcpt-dlv-191"></a>

### E-STK-RCPT-DLV-191 · Prior sales documents

`validation` · trigger `validate` · applies to Delivery Note · confidence high

Configure equality checks against referenced Sales Order and Sales Invoice for customer, company, project and currency. Allow repeated child links but compare code, unit and conversion factor on `so_detail` and `si_detail`. Only populated source values participate. Returns skip unit and conversion comparisons.

**Conditions**

- Only populated source values participate.
- Returns skip unit and conversion comparisons.

**Refused when**

- A failed comparison requires matching the prior transaction.
- If a referenced record cannot be found, the comparison stops and identifies the invalid document type and name.

**Evidence** [delivery_note.py L368–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L368-L402) `DeliveryNote.validate_with_previous_doc`; [transaction_base.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L110) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L149-L155) `TransactionBase.compare_prev_doc_values`

**Tests cited** `TestDeliveryNote.test_sales_order_reference_validation`

---

<a id="e-stk-rcpt-dlv-192"></a>

### E-STK-RCPT-DLV-192 · Rate comparison

`validation` · trigger `validate` · applies to Delivery Note · confidence high

When Selling Settings `maintain_same_sales_rate` is enabled, compare rates against the linked order and invoice details unless this is a return or internal transfer. Apply the thresholds and permissions in [E-STK-RCPT-DLV-948](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-948).

**Conditions**

- When Selling Settings `maintain_same_sales_rate` is enabled, compare rates against the linked order and invoice details unless this is a return or internal transfer.

**Settings**

- Selling Settings `maintain_same_sales_rate` requests price checks. The schema defaults `maintain_same_sales_rate` to disabled.

**Evidence** [delivery_note.py L404–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L404-L413) `DeliveryNote.validate_with_previous_doc`; [transaction_base.py L170–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L174) `TransactionBase.validate_rate_with_reference_doc`; [selling_settings.json L130–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L130-L137) `<module>`

**Tests cited** `TestDeliveryNote.test_maintain_same_rate_for_inter_company_customer`

---

<a id="e-stk-rcpt-dlv-193"></a>

### E-STK-RCPT-DLV-193 · Paired links

`validation` · trigger `validate` · applies to Delivery Note · confidence high

Check `against_sales_order` with `so_detail` on all notes then `against_sales_invoice` with `si_detail` except returns. When exactly one side exists collect the missing field label unless empty or placeholder. Aggregate by reference type.

**Conditions**

- When exactly one side exists collect the missing field label unless empty or placeholder.

**Refused when**

- Any collected gaps reject with row and missing label for each.

**Evidence** [delivery_note.py L415–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L415-L417) `DeliveryNote.validate_references`; [delivery_note.py L419–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L419-L422) `DeliveryNote.validate_sales_order_references`; [delivery_note.py L424–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L424-L430) `DeliveryNote.validate_sales_invoice_references`; [delivery_note.py L432–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L432-L449) `DeliveryNote._validate_dependent_item_fields`

**Tests cited** `TestDeliveryNote.test_sales_order_reference_validation`

---

<a id="e-stk-rcpt-dlv-194"></a>

### E-STK-RCPT-DLV-194 · Customer project

`validation` · trigger `validate` · applies to Delivery Note · confidence high

When both fields exist require a Project of that name assigned to this customer or having blank or null customer.

**Conditions**

- When both fields exist require a Project of that name assigned to this customer or having blank or null customer.

**Refused when**

- Absent or differently assigned project reports the mismatch.

**Evidence** [delivery_note.py L451–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L451-L463) `DeliveryNote.validate_proj_cust`

---

<a id="e-stk-rcpt-dlv-195"></a>

### E-STK-RCPT-DLV-195 · Stock warehouse

`validation` · trigger `validate` · applies to Delivery Note · confidence high

After inherited checks require warehouse on every expanded item whose cached stock flag equals one.

**Conditions**

- After inherited checks require warehouse on every expanded item whose cached stock flag equals one.

**Refused when**

- An empty warehouse identifies the stock item requiring it.

**Evidence** [delivery_note.py L465–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L465-L470) `DeliveryNote.validate_warehouse`

---

<a id="e-stk-rcpt-dlv-196"></a>

### E-STK-RCPT-DLV-196 · Current inventory

`defaulting` · trigger `validate` · applies to Delivery Note · confidence high

Only for populated actions other than `update_after_submit` group main and packed codes by warehouse and query bins per group. Set main actual quantity to bin value or null. Set packed actual and projected numerically only for found bins. Empty groups do nothing.

**Conditions**

- Only for populated actions other than `update_after_submit` group main and packed codes by warehouse and query bins per group.

**Evidence** [delivery_note.py L472–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L472-L500) `DeliveryNote.update_current_stock`

**Tests cited** `TestDeliveryNote.test_bin_details_of_packed_item`

---

<a id="e-stk-rcpt-dlv-197"></a>

### E-STK-RCPT-DLV-197 · Submission controls

`automation` · trigger `on_submit` · applies to Delivery Note · confidence high

Check packing then cached Authorization Control against type, company and base grand total. Configure returns and update prior documents, pick status and billing before checking customer credit for nonreturns or creating requested return credit. Updating the prior documents also validates row quantities and over-delivery, as described in rule [E-STK-RCPT-DLV-1034](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1034).

**Evidence** [delivery_note.py L502–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L502-L519) `DeliveryNote.on_submit`

---

<a id="e-stk-rcpt-dlv-198"></a>

### E-STK-RCPT-DLV-198 · Delivery posting order

`posting` · trigger `on_submit` · applies to Delivery Note · confidence medium

For each nonempty main then packed table build return and legacy bundles. Check standalone serial customer, create packed bundles and update reservations before stock posting. Check produced serial reservations before general entries, future repost and project consumption refresh.

**Conditions**

- For each nonempty main then packed table build return and legacy bundles.

**Open questions**

- How do shared stock and selling controllers allocate valuation differences and negative stock?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receiving warehouse for transfers | Issuing warehouse | Stock movement including packed components | Reverse on cancellation |

**Evidence** [delivery_note.py L521–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L521-L539) `DeliveryNote.on_submit`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_delivery_restricted_to_reserved_produced_serial_nos`

---

<a id="e-stk-rcpt-dlv-199"></a>

### E-STK-RCPT-DLV-199 · Packing equality

`validation` · trigger `on_submit` · applies to Delivery Note · confidence high

Only with a submitted slip check main and component rows excluding enabled bundle names selected by main codes. Zero packed quantity passes, but any nonzero numeric packed quantity must equal quantity.

**Conditions**

- Only with a submitted slip check main and component rows excluding enabled bundle names selected by main codes.

**Refused when**

- Mismatch identifies the row and requires complete packing.

**Evidence** [delivery_note.py L609–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L609-L624) `DeliveryNote.validate_packed_qty`; [delivery_note.py L721–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L721-L727) `DeliveryNote.get_product_bundle_list`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-200"></a>

### E-STK-RCPT-DLV-200 · Credit exposure

`calculation` · trigger `on_submit` · applies to Delivery Note · confidence high

Skip exactly 100 percent billed. Resolve company-specific customer limit then group then company on falsy limits, combining bypass flags from read rows. With order bypass require a check for any row without invoice and add proportional base gross exposure only on drafts, or entire gross if net total is zero and a check applies. Without bypass require at least one row with neither invoice nor order and add nothing. For a qualifying draft row the extra exposure is its base net amount divided by the base net total times the base grand total.

**Conditions**

- Skip exactly 100 percent billed.
- With order bypass require a check for any row without invoice and add proportional base gross exposure only on drafts, or entire gross if net total is zero and a check applies.
- Without bypass require at least one row with neither invoice nor order and add nothing.
- For a qualifying draft row the extra exposure is its base net amount divided by the base net total times the base grand total.

**Settings**

- Customer Credit Limit `bypass_credit_limit_check` moves order exposure checks to delivery. The schema defaults `bypass_credit_limit_check` to disabled.

**Formula**

`extra_amount` for nonzero draft net = sum of `base_net_amount` / `base_net_total` × `base_grand_total` for qualifying bypass rows

**Evidence** [delivery_note.py L573–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L573-L607) `DeliveryNote.check_credit_limit`; [customer.py L1068–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1068-L1069) `is_sales_order_credit_check_bypassed`; [customer.py L1072–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1072-L1101) `get_credit_limit_settings`; [customer_credit_limit.json L43–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.json#L43-L50) `<module>`

**Tests cited** `TestDeliveryNote.test_credit_limit_with_sales_order_bypass`

---

<a id="e-stk-rcpt-dlv-201"></a>

### E-STK-RCPT-DLV-201 · Credit override

`permission` · trigger `on_submit` · applies to Delivery Note · confidence high

Skip absent limit. Compute customer outstanding including only the delivered but unbilled share of open orders when bypassed, add only positive extra and round at company currency credit-limit precision. Only a positive limit strictly exceeded requires the configured controller role to proceed.

**Conditions**

- Skip absent limit.
- Only a positive limit strictly exceeded requires the configured controller role to proceed.

**Settings**

- Accounts Settings `credit_controller` authorizes excess. The schema declares no explicit default for `credit_controller`.

**Refused when**

- Without override or controller users direct the user to an administrator.
- Otherwise unauthorized excess lists controllers and offers email only with customer email rights.

**Evidence** [delivery_note.py L604–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L604-L607) `DeliveryNote.check_credit_limit`; [customer.py L715–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L776) `check_credit_limit`; [customer.py L1022–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1061) `get_sales_order_outstanding`; [accounts_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L132-L138) `<module>`

**Tests cited** `TestDeliveryNote.test_credit_limit_with_sales_order_bypass`, `TestDeliveryNote.test_customer_outstanding_uses_delivery_base_net_amount`

---

<a id="e-stk-rcpt-dlv-202"></a>

### E-STK-RCPT-DLV-202 · Automatic credit

`state` · trigger `on_submit` · applies to Delivery Note · confidence high

On submission of a return Delivery Note with `issue_credit_note` set, the system first works out the creditable quantity of each return row. When no row has any, it only tells the user that no Credit Note was created because the returned items were not invoiced. Otherwise it maps a Sales Invoice from the note with `make_sales_invoice`, marks it as a return, keeps and caps only the creditable rows, saves and submits it, and shows a link to it.

**Conditions**

- `is_return` and `issue_credit_note` are set on the submitted note.

**Refused when**

- Any failure while creating, saving or submitting the credit note refuses the submission and asks the user to untick the automatic credit option and submit again.

**Edge cases**

- Submission continues normally when nothing is creditable.

**Evidence** [delivery_note.py L689–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L689-L710) `DeliveryNote.make_return_invoice`; [delivery_note.py L516–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L516-L519) `DeliveryNote.on_submit`

**Tests cited** `TestDeliveryNote.test_credit_note_from_return_covers_only_billed_qty`

---

<a id="e-stk-rcpt-dlv-203"></a>

### E-STK-RCPT-DLV-203 · Delivery reversal

`state` · trigger `on_cancel` · applies to Delivery Note · confidence high

After inherited cancellation check order holds and downstream submissions. Configure returns, refresh prior quantities, billing and reservations before stock reversal. Cancel slips, refresh picks, undo accounting, repost future entries and refresh project consumption. Ignore general and stock entries, valuation reposts, serial bundles and inspections for linkage and finally release the batch and serial bundle of the rows (see rule [E-STK-RCPT-DLV-1045](/kb/rules/e-stk-rcpt-dlv-2/#e-stk-rcpt-dlv-1045)).

**Conditions**

- After inherited cancellation check order holds and downstream submissions.
- Ignore general and stock entries, valuation reposts, serial bundles and inspections for linkage and then release row batch and bundle links.

**Steps**

1. Ignore general and stock entries, valuation reposts, serial bundles and inspections for linkage and delete auto-created batches.

**Evidence** [delivery_note.py L541–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L541-L571) `DeliveryNote.on_cancel`

**Tests cited** `TestDeliveryNote.test_cancel_reverses_a_qty_posted_below_ledger_precision`

---

<a id="e-stk-rcpt-dlv-204"></a>

### E-STK-RCPT-DLV-204 · Downstream locks

`validation` · trigger `on_cancel` · applies to Delivery Note · confidence high

Search submitted invoice parents by child `delivery_note` then submitted installation parents by child `prevdoc_docname`. Use first match without ordering.

**Refused when**

- A submitted invoice blocks cancellation by name.
- A submitted installation blocks cancellation by name.

**Evidence** [delivery_note.py L626–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L626-L643) `DeliveryNote.check_next_docstatus`

---

<a id="e-stk-rcpt-dlv-205"></a>

### E-STK-RCPT-DLV-205 · Cascade slips

`state` · trigger `on_cancel` · applies to Delivery Note · confidence high

Cancel every submitted slip for this note after setting `cancelled_by_delivery_note`. Do nothing without matches.

**Refused when**

- Successful cancellation displays a notice.

**Evidence** [delivery_note.py L645–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L645-L660) `DeliveryNote.cancel_packing_slips`

**Tests cited** `TestPackingSlip.test_packing_slip`

---

<a id="e-stk-rcpt-dlv-206"></a>

### E-STK-RCPT-DLV-206 · Delivery status

`state` · trigger `called-by:update_delivery_note_status` · applies to Delivery Note · confidence high

The stored status of a saved note is derived, not typed. A requested status, when given, is put on the document first, and then the first matching rule in this order wins: Closed when the status is already Closed and the note is not cancelled; Cancelled for a cancelled note; Return for a submitted return with `per_billed` 0; Return Issued for a submitted note with `per_returned` 100; Completed for `per_billed` 100; Partially Billed for `per_billed` strictly between 0 and 100; To Bill for `per_billed` 0; otherwise Draft. When the result differs from the previous status, a label comment is added (not for Cancelled) and the value is written to the database only on an explicit update. A new note gets Draft only when it is an amendment and is otherwise left alone.

**Edge cases**

- Asking for status Submitted, as Reopen does, matches no rule by itself, so the status is derived again from the billing and return percentages.
- The manual status update also notifies listeners and clears the document's notifications.

**Evidence** [delivery_note.py L662–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L662-L665) `DeliveryNote.update_status`; [status_updater.py L110–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L110-L119) `<module>`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`; [status_updater.py L236–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L236-L281) `StatusUpdater.get_status`

**Tests cited** `TestDeliveryNote.test_closed_delivery_note`, `TestDeliveryNote.test_dn_is_completed_when_unbilled_item_is_returned`

---

<a id="e-stk-rcpt-dlv-207"></a>

### E-STK-RCPT-DLV-207 · Refresh billing

`state` · trigger `called-by:DeliveryNote.on_cancel` · applies to Delivery Note · confidence high

Updating billing for a note collects the note itself and, for a return, the original note. Each item row linked to a Sales Invoice row (`si_detail`) but not to a Sales Order row (`so_detail`) gets `billed_amt` set to its full `amount`, without checking any invoice, on submission and on cancellation alike. Each row with `so_detail` has billing redistributed across the deliveries of that order row, and the notes touched are added to the set. Rows with neither link are left unchanged. Billing percentage and status are then recomputed for every note in the set, keeping the original note's modification time on a return, other returns against those notes are refreshed, and the current note is reloaded.

**Conditions**

- Runs on submission and on cancellation of a Delivery Note.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.on_cancel`, `DeliveryNote.on_submit`.

**Evidence** [delivery_note.py L667–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L667-L687) `DeliveryNote.update_billing_status`

**Tests cited** `TestDeliveryNote.test_dn_billing_status_case1`, `TestDeliveryNote.test_dn_billing_status_case2`, `TestDeliveryNote.test_delivery_note_per_billed_after_return`

---

<a id="e-stk-rcpt-dlv-208"></a>

### E-STK-RCPT-DLV-208 · Draft credit reservation

`calculation` · trigger `called-by:DeliveryNote.make_return_invoice` · applies to Delivery Note · confidence high

Parse string targets. Sum absolute negative target quantities times factor or one by nonblank `dn_detail` and reserve them during credit computation. Divide each resulting stock allowance or zero by return factor or one and round to row quantity precision.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `DeliveryNote.make_return_invoice`, `make_sales_invoice`.

**Formula**

row allowance = rounded stock allowance / effective `conversion_factor`

**Evidence** [delivery_note.py L730–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L730-L735) `get_creditable_qty`; [delivery_note.py L738–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L738-L749) `get_creditable_stock_qty`

**Tests cited** `TestDeliveryNote.test_credit_note_for_a_return_in_another_unit`, `TestDeliveryNote.test_returns_share_invoiced_qty_on_one_credit_note`

---

<a id="e-stk-rcpt-dlv-209"></a>

### E-STK-RCPT-DLV-209 · Credit inventory

`integration` · trigger `called-by:get_creditable_stock_qty` · applies to Delivery Note · confidence high

Deduplicate originals and read delivery item names, parents, codes and indices by parent in index order. Without matching original item rows return empty. Load billed stock, consume earlier credits and read settlement and already credited quantities once.

**Conditions**

- Without matching original item rows return empty.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_stock_qty`, `validate_credit_of_returns`.

**Evidence** [delivery_note.py L752–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L768) `get_creditable_quantities`

**Tests cited** `TestDeliveryNote.test_credit_validation_batches_returns`

---

<a id="e-stk-rcpt-dlv-210"></a>

### E-STK-RCPT-DLV-210 · Reserve draft demand

`calculation` · trigger `called-by:get_creditable_stock_qty` · applies to Delivery Note · confidence high

When draft allocations exist fetch those named rows on return notes against these originals in index order. Consume from explicit original or all original rows of matching code across selected deliveries. Add entire mapped amount to prior credited stock for that row.

**Conditions**

- When draft allocations exist fetch those named rows on return notes against these originals in index order.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_stock_qty`, `validate_credit_of_returns`.

**Evidence** [delivery_note.py L769–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L769-L791) `get_creditable_quantities`

**Tests cited** `TestDeliveryNote.test_returns_share_invoiced_qty_on_one_credit_note`

---

<a id="e-stk-rcpt-dlv-211"></a>

### E-STK-RCPT-DLV-211 · New credit demand

`calculation` · trigger `called-by:get_creditable_stock_qty` · applies to Delivery Note · confidence high

Process linked rows first preserving relative order. Use explicit source or same-code rows on that return’s original. Use the absolute value of stored stock quantity or, if zero, the absolute value of quantity times the factor, which defaults to one. Subtract settlement converted to stock and existing credits, floor at zero and optionally cap at requested amount default zero. Consume available stock in source order.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_stock_qty`, `validate_credit_of_returns`.

**Formula**

needed = maximum of zero and returned − settled − credited stock

**Evidence** [delivery_note.py L793–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L793-L811) `get_creditable_quantities`

**Tests cited** `TestDeliveryNote.test_linked_return_row_keeps_its_credit_before_unlinked_rows`, `TestDeliveryNote.test_unlinked_returns_are_not_credited_twice`, `TestDeliveryNote.test_linked_and_unlinked_credits_stay_within_billed_qty`

---

<a id="e-stk-rcpt-dlv-212"></a>

### E-STK-RCPT-DLV-212 · Recheck candidates

`integration` · trigger `before_submit` · applies to Delivery Note · confidence high

Only negative credit rows with delivery detail participate. Find referenced return notes with original set, then read all their items by index including original links, units and quantities. Exit on empty candidates or originals.

**Conditions**

- The sales invoice must be a return undergoing submission.
- Only negative credit rows with delivery detail participate.

**Evidence** [delivery_note.py L814–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L814-L853) `validate_credit_of_returns`; [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`

**Tests cited** `TestDeliveryNote.test_credit_validation_batches_returns`, `TestDeliveryNote.test_draft_credit_note_is_rejected_after_invoice_deducts_the_return`

---

<a id="e-stk-rcpt-dlv-213"></a>

### E-STK-RCPT-DLV-213 · Recheck credit cap

`validation` · trigger `before_submit` · applies to Delivery Note · confidence high

Group absolute requested stock by delivery detail retaining first credit index. Recalculate available quantities with those caps. Refuse only a positive difference after rounding at Sales Invoice Item stock precision.

**Conditions**

- The sales invoice must be a return undergoing submission.

**Refused when**

- Excess identifies first row, allowed quantity and unit, item, return and original already billed or credited.

**Evidence** [delivery_note.py L854–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L854-L876) `validate_credit_of_returns`; [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`

**Tests cited** `TestDeliveryNote.test_draft_credit_note_is_rejected_after_invoice_deducts_the_return`, `TestDeliveryNote.test_return_after_credited_return_is_not_credited_again`

---

<a id="e-stk-rcpt-dlv-214"></a>

### E-STK-RCPT-DLV-214 · Consume credit

`calculation` · trigger `called-by:apply_earlier_credits` · applies to Delivery Note · confidence high

Visit sources in sequence taking the lesser of unmet need and nonnegative numeric balance. Decrease each balance in place and return total taken.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `apply_earlier_credits`, `get_creditable_quantities`.

**Formula**

take = minimum of needed − taken and positive available stock

**Evidence** [delivery_note.py L879–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L879-L886) `take_credit`

**Tests cited** `TestDeliveryNote.test_returns_share_invoiced_qty_on_one_credit_note`

---

<a id="e-stk-rcpt-dlv-215"></a>

### E-STK-RCPT-DLV-215 · Prior credit priority

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Consume prior credits with recognized explicit detail first. Then allocate only unlinked credits across same-item rows of the referenced original in input order.

**Evidence** [delivery_note.py L889–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L889-L902) `apply_earlier_credits`

**Tests cited** `TestDeliveryNote.test_linked_return_row_keeps_its_credit_before_unlinked_rows`, `TestDeliveryNote.test_linked_and_unlinked_credits_stay_within_billed_qty`

---

<a id="e-stk-rcpt-dlv-216"></a>

### E-STK-RCPT-DLV-216 · Billed stock

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Join submitted invoice items on requested delivery details to invoices, including returns only when updating delivery billing. Sum stock and amount per detail. Read original rows by name and multiply computed row billed quantity by numeric conversion factor or one.

**Formula**

billed stock = billed row quantity × effective `conversion_factor`

**Evidence** [delivery_note.py L905–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L905-L933) `get_billed_stock_qty`

**Tests cited** `TestDeliveryNote.test_return_credit_keeps_billing_when_invoice_credit_does_not_update_it`, `TestDeliveryNote.test_invoice_credit_in_another_unit_counts_in_the_delivery_unit`

---

<a id="e-stk-rcpt-dlv-217"></a>

### E-STK-RCPT-DLV-217 · Infer order billing

`calculation` · trigger `called-by:get_billed_stock_qty` · applies to Delivery Note · confidence high

Divide direct stock by factor or one, using zero without invoice. With zero rate return direct quantity when invoiced else full quantity. Subtract direct amount from billed amount flooring at zero. If the original amount less direct invoicing is positive and no greater than the remaining order billing use larger of full and direct quantity. Otherwise add order amount divided by rate rounded to six places to direct quantity.

**Conditions**

- With zero rate return direct quantity when invoiced else full quantity.
- If the original amount less direct invoicing is positive and no greater than the remaining order billing use larger of full and direct quantity.

**Formula**

partial quantity = `direct_qty` + rounded `order_billed_amount` / rate

**Evidence** [delivery_note.py L936–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L936-L948) `get_row_billed_qty`

**Tests cited** `TestDeliveryNote.test_credit_note_after_a_reduced_rate_invoice`, `TestDeliveryNote.test_credit_full_return_of_fractional_qty_billed_on_sales_order`

---

<a id="e-stk-rcpt-dlv-218"></a>

### E-STK-RCPT-DLV-218 · Earlier credits

`integration` · trigger `called-by:apply_earlier_credits` · applies to Delivery Note · confidence high

Join submitted negative invoice items through delivery detail to submitted returns. Group by original note, return row, original detail and item taking absolute summed stock. Union distinct matches by original row or original note.

**Evidence** [delivery_note.py L951–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L951-L976) `get_earlier_credits`

**Tests cited** `TestDeliveryNote.test_unlinked_returns_are_not_credited_twice`, `TestDeliveryNote.test_return_after_credited_return_is_not_credited_again`

---

<a id="e-stk-rcpt-dlv-219"></a>

### E-STK-RCPT-DLV-219 · Settlement population

`integration` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Normalize one or multiple originals. Read submitted returns against them with populated original detail ordered by posting date, time and note name. Exit empty without rows. Read original children by parent and type, overlay order-based invoicing on direct quantities and collect invoice credits, overbilling and credited returns. There is no explicit tie break for multiple rows within the same return.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Evidence** [delivery_note.py L979–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L979-L1020) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_sibling_returns_share_settlement_reads`

---

<a id="e-stk-rcpt-dlv-220"></a>

### E-STK-RCPT-DLV-220 · Normalize returns

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Convert each absolute returned quantity by return factor over original factor, each default one. Subtract credited stock divided by original factor, floor at zero and aggregate by original detail.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Formula**

`original_qty` = maximum of zero and returned − credited

**Evidence** [delivery_note.py L1021–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1021-L1032) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_return_in_another_unit_deducted_on_original_invoice_is_billed`

---

<a id="e-stk-rcpt-dlv-221"></a>

### E-STK-RCPT-DLV-221 · Settlement ceiling

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

Round aggregate returned and original less invoiced separately at delivery quantity precision. Invoice-linked originals allow only invoice credit stock divided by factor or one rounded there. Otherwise require returned at least uninvoiced, cap at nonnegative lesser of both, subtract order overbilling and floor at zero.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Formula**

ordinary capacity = maximum of zero and settleable − overbilled

**Evidence** [delivery_note.py L1034–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1034-L1050) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_full_return_of_unbilled_delivery_is_settled`, `TestDeliveryNote.test_full_return_of_delivery_made_from_invoice_is_not_settled`, `TestDeliveryNote.test_full_return_of_delivery_billed_through_sales_order_is_not_settled`, `TestDeliveryNote.test_return_after_mixed_dn_and_so_billing_is_not_settled`

---

<a id="e-stk-rcpt-dlv-222"></a>

### E-STK-RCPT-DLV-222 · Allocate settlement

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

In return order consume the lesser of row original-unit demand and remaining original capacity. Deduct before converting back and rounding at quantity precision.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_return_billing_percentage`, `update_billing_percentage_of_returns`.

**Formula**

settled row quantity = rounded settled / `to_original_uom`

**Evidence** [delivery_note.py L1052–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1052-L1058) `get_settled_return_qty`

**Tests cited** `TestDeliveryNote.test_fractional_return_deducted_on_original_invoice_is_billed`, `TestDeliveryNote.test_return_in_another_unit_settled_when_sales_order_billing_goes_to_next_delivery`

---

<a id="e-stk-rcpt-dlv-223"></a>

### E-STK-RCPT-DLV-223 · Excess billing candidates

`integration` · trigger `called-by:get_settled_return_qty` · applies to Delivery Note · confidence high

Skip when all order excesses vanish. Read submitted nonreturn deliveries for order rows by date, time, name and index. Read submitted children linking those deliveries, sum positive excess of absolute returned stock over credits per original, and load direct invoicing.

**Conditions**

- Skip when all order excesses vanish.

**Evidence** [delivery_note.py L1061–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1061-L1095) `get_overbilled_qty_of_delivery_rows`

**Tests cited** `TestDeliveryNote.test_overbilled_qty_is_shared_between_returns_of_sibling_deliveries`

---

<a id="e-stk-rcpt-dlv-224"></a>

### E-STK-RCPT-DLV-224 · Share order excess

`calculation` · trigger `called-by:get_settled_return_qty` · applies to Delivery Note · confidence high

In delivery order cap uncredited returns at uninvoiced row quantity times factor or one, flooring at zero. Take up to remaining order excess and decrease it. Divide share by factor and round to delivery quantity precision.

**Formula**

share = minimum of `uninvoiced_returned` and remaining order excess

**Evidence** [delivery_note.py L1096–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1096-L1108) `get_overbilled_qty_of_delivery_rows`

**Tests cited** `TestDeliveryNote.test_overbilled_qty_is_shared_between_returns_of_sibling_deliveries`

---

<a id="e-stk-rcpt-dlv-225"></a>

### E-STK-RCPT-DLV-225 · Order overbilling

`calculation` · trigger `called-by:get_overbilled_qty_of_delivery_rows` · applies to Delivery Note · confidence high

Without order rows return empty. Sum submitted nonstock-updating invoice stock by requested order detail including returns only when updating order billing, separately summing rows without delivery detail. Subtract submitted delivery stock including returns, round to delivery stock precision, cap by direct order sum and floor at zero.

**Conditions**

- Without order rows return empty.

**Formula**

excess = nonnegative lesser of rounded billed less delivered and direct order billing

**Evidence** [delivery_note.py L1111–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1111-L1158) `get_so_overbilled_stock_qty`

**Tests cited** `TestDeliveryNote.test_return_settled_when_sales_order_is_also_billed_with_update_stock`, `TestDeliveryNote.test_overbilled_qty_is_shared_between_returns_of_sibling_deliveries`

---

<a id="e-stk-rcpt-dlv-226"></a>

### E-STK-RCPT-DLV-226 · Credited returns

`calculation` · trigger `called-by:get_creditable_quantities` · applies to Delivery Note · confidence high

For requested return details sum all submitted invoice item stock per delivery detail and take absolute value afterwards. Empty input yields empty mapping.

**Conditions**

- For requested return details sum all submitted invoice item stock per delivery detail and take absolute value afterwards.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_creditable_quantities`, `get_overbilled_qty_of_delivery_rows`, `get_settled_return_qty`.

**Formula**

credited stock = absolute net `stock_qty`

**Evidence** [delivery_note.py L1161–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1161-L1174) `get_credited_stock_qty`

**Tests cited** `TestDeliveryNote.test_return_credit_leaves_out_credits_made_from_the_invoice`

---

<a id="e-stk-rcpt-dlv-227"></a>

### E-STK-RCPT-DLV-227 · Sibling refresh

`state` · trigger `called-by:DeliveryNote.update_billing_status` · applies to Delivery Note · confidence high

Find submitted returns against supplied deliveries excluding already refreshed names. Skip empty inputs or results. Compute settlement once across distinct originals and refresh each lazy return with reuse enabled and modification timestamps preserved.

**Conditions**

- Skip empty inputs or results.

**Evidence** [delivery_note.py L1177–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1177-L1201) `update_billing_percentage_of_returns`

**Tests cited** `TestDeliveryNote.test_return_stays_settled_when_sibling_delivery_has_unsettled_return`, `TestDeliveryNote.test_return_settled_again_when_sibling_delivery_is_submitted`, `TestDeliveryNote.test_sibling_returns_share_settlement_reads`

---

<a id="e-stk-rcpt-dlv-228"></a>

### E-STK-RCPT-DLV-228 · Return billing percentage

`calculation` · trigger `called-by:get_return_billing_percentage` · applies to Delivery Note · confidence high

Fetch settlement only if omitted and reread children by parent and type. If all amounts are zero substitute quantities and direct invoiced quantities. Add absolute billed value plus absolute amount times settlement divided by absolute quantity, using zero settlement value for zero quantity. Cap per line at absolute value. Divide by summed absolute values and multiply by 100, nearest-even rounding to six places or zero for empty denominator.

**Conditions**

- If all amounts are zero substitute quantities and direct invoiced quantities.

**Formula**

percentage = round(`total_billed` / `total_amount` × 100, 6)

**Evidence** [delivery_note.py L1204–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1204-L1228) `get_return_billing_percentage`

**Tests cited** `TestDeliveryNote.test_return_deducted_on_original_invoice_is_billed`, `TestDeliveryNote.test_settled_return_of_free_items_leaves_billing_selector`

---

<a id="e-stk-rcpt-dlv-229"></a>

### E-STK-RCPT-DLV-229 · Trim credit invoice

`calculation` · trigger `called-by:DeliveryNote.make_return_invoice` · applies to Delivery Note · confidence high

Keep only rows with truthy allowance by delivery detail. Replace quantity by negative lesser of absolute current quantity and allowance.

**Formula**

qty = negative minimum of absolute qty and allowance

**Evidence** [delivery_note.py L1231–1239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1231-L1239) `limit_to_creditable_qty`

**Tests cited** `TestDeliveryNote.test_credit_note_from_return_covers_only_billed_qty`

---

<a id="e-stk-rcpt-dlv-230"></a>

### E-STK-RCPT-DLV-230 · Allocate order amounts

`calculation` · trigger `called-by:DeliveryNote.update_billing_status` · applies to Delivery Note · confidence high

In delivery order start invoice-linked rows at amount less assigned credits, others at direct billing or zero. Only unlinked rows below amount absorb positive order pool up to shortfall. Decrease pool and persist each billed amount at delivery billed precision respecting timestamp flag. Return affected parents. The affected parent list can contain repetitions.

**Conditions**

- Only unlinked rows below amount absorb positive order pool up to shortfall.

**Formula**

unlinked billed = direct amount + available share of shortfall

**Evidence** [delivery_note.py L1242–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1242-L1281) `update_billed_amount_based_on_so`

**Tests cited** `TestDeliveryNote.test_dn_billing_status_case3`, `TestDeliveryNote.test_dn_billing_status_case4`, `TestDeliveryNote.test_dn_billing_status_case5`

---

<a id="e-stk-rcpt-dlv-231"></a>

### E-STK-RCPT-DLV-231 · Invoice credit pool

`calculation` · trigger `called-by:get_billed_against_so_for_fifo` · applies to Delivery Note · confidence high

Group requested field by source invoice item for submitted returns that do not update stock updating both delivery and order billing without delivery detail. Restrict through optional posting date inclusive. Negate sums and allocate positive balances once in input order capped by row field, reducing each pool. Skip absent invoice links.

**Conditions**

- Skip absent invoice links.

**Formula**

credit = minimum of row value and remaining negated sum

**Evidence** [delivery_note.py L1284–1318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1284-L1318) `get_invoice_credits`

**Tests cited** `TestDeliveryNote.test_invoice_credit_stays_with_its_delivery`, `TestDeliveryNote.test_return_of_delivery_from_invoice_stays_with_its_invoice`

---

<a id="e-stk-rcpt-dlv-232"></a>

### E-STK-RCPT-DLV-232 · Reserve linked billing

`calculation` · trigger `called-by:get_invoiced_qty_based_on_so` · applies to Delivery Note · confidence high

From each order pool subtract every invoice-linked delivery field net of assigned credits. Floor final balances at zero and return them alongside credits.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_so`, `update_billed_amount_based_on_so`.

**Formula**

available = maximum of zero and billed less linked net values

**Evidence** [delivery_note.py L1321–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1321-L1330) `get_billed_against_so_for_fifo`

**Tests cited** `TestDeliveryNote.test_sales_order_invoice_covers_delivery_from_invoice_and_from_order`

---

<a id="e-stk-rcpt-dlv-233"></a>

### E-STK-RCPT-DLV-233 · Direct order totals

`calculation` · trigger `called-by:get_billed_against_so_for_fifo` · applies to Delivery Note · confidence high

Sum requested field per order detail on submitted invoice children without delivery detail whose parent does not update stock. No independent return exclusion applies.

**Formula**

direct total = sum of selected field

**Evidence** [delivery_note.py L1333–1351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1333-L1351) `get_billed_against_so`

**Tests cited** `TestDeliveryNote.test_return_credit_includes_sales_order_billing`

---

<a id="e-stk-rcpt-dlv-234"></a>

### E-STK-RCPT-DLV-234 · Order delivery sequence

`integration` · trigger `called-by:get_invoiced_qty_based_on_so` · applies to Delivery Note · confidence high

Select submitted nonreturn note children for requested order details with identity, invoice and order links, amount, transaction, stock and returned quantities and conversion. Sort by posting date, time, note name then index.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_so`, `update_billed_amount_based_on_so`.

**Evidence** [delivery_note.py L1354–1381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1354-L1381) `get_delivery_rows_against_so`

**Tests cited** `TestDeliveryNote.test_return_settled_on_split_delivery_with_so_billing`

---

<a id="e-stk-rcpt-dlv-235"></a>

### E-STK-RCPT-DLV-235 · Direct billing totals

`calculation` · trigger `called-by:update_billed_amount_based_on_so` · applies to Delivery Note · confidence high

Sum submitted invoice item amounts by requested delivery detail, returning empty without details.

**Formula**

direct amount = sum of amount

**Evidence** [delivery_note.py L1384–1395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1384-L1395) `get_billed_amount_against_dn`

**Tests cited** `TestDeliveryNote.test_dn_billing_status_case1`

---

<a id="e-stk-rcpt-dlv-236"></a>

### E-STK-RCPT-DLV-236 · Direct invoiced units

`calculation` · trigger `called-by:get_invoiced_qty_based_on_so` · applies to Delivery Note · confidence high

Join submitted invoice rows to invoice and delivery child. Include returns only when updating delivery billing. Restrict by populated note and independently by detail list when supplied. Group by delivery detail and factor, dividing summed stock by that factor without explicit zero fallback. An explicitly empty detail list selects no details.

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

**Formula**

quantity = `billed_stock_qty` / effective factor

**Evidence** [delivery_note.py L1429–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1429-L1464) `get_invoiced_qty_based_on_so`

**Tests cited** `TestDeliveryNote.test_return_settled_on_split_delivery_with_so_billing`, `TestDeliveryNote.test_return_in_another_unit_settled_when_sales_order_billing_goes_to_next_delivery`

---

<a id="e-stk-rcpt-dlv-238"></a>

### E-STK-RCPT-DLV-238 · Invoice mapping totals

`calculation` · trigger `called-by:make_sales_invoice` · applies to Delivery Note · confidence high

Join submitted invoice rows for this delivery to delivery detail. Group by detail and divide sum of invoice quantity times invoice factor by delivery factor, without filtering credit flags.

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

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `make_installation_note`, `make_sales_invoice`.

**Formula**

qty = sum of converted absolute returns / original `conversion_factor`

**Evidence** [delivery_note.py L1502–1529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1502-L1529) `get_returned_qty_map`

**Tests cited** `TestDeliveryNote.test_make_sales_invoice_from_dn_with_returned_qty_duplicate_items`

---

<a id="e-stk-rcpt-dlv-240"></a>

### E-STK-RCPT-DLV-240 · Invoice source

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice, called-by:DeliveryNote.make_return_invoice, called-by:task (bulk transaction), client` · applies to Delivery Note · confidence high

Creating a Sales Invoice from a Delivery Note first defaults missing `args` to empty and decodes a text value, loads the note and refuses it when its status is Closed. It reads the returned and invoiced quantities of the note. For a return that names its original (`return_against`), the invoiced quantity of each row is replaced by the row quantity plus the creditable quantity of that row, so the pending quantity becomes minus the creditable quantity; the creditable calculation reserves quantity already on the draft target and is stated in [E-STK-RCPT-DLV-208](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-208) to [E-STK-RCPT-DLV-212](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-212). In every other case the quantities already on the draft target are added to the invoiced quantities by `dn_detail`.

**Refused when**

- Closed deliveries cannot be invoiced.

**Edge cases**

- Default absent arguments to empty, decode strings and load delivery.
- Otherwise add draft quantities by nonempty delivery detail after parsing string targets.

**Evidence** [delivery_note.py L1533–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1533-L1554) `make_sales_invoice`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`; [delivery_note.py L695–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L695-L700) `DeliveryNote.make_return_invoice`

**Tests cited** `TestDeliveryNote.test_mapping_same_dn_twice_is_idempotent`, `TestDeliveryNote.test_credit_note_from_return_covers_only_billed_qty`, `TestDeliveryNote.test_closed_delivery_note_cannot_be_invoiced`

---

<a id="e-stk-rcpt-dlv-241"></a>

### E-STK-RCPT-DLV-241 · Pending delivery quantity

`calculation` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice, called-by:DeliveryNote.make_return_invoice, called-by:task (bulk transaction)` · applies to Delivery Note · confidence high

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
- The pending quantity is not rounded here, so a tiny floating-point remainder still counts as pending.

**Formula**

initial `pending_qty` = qty − invoiced quantity

**Evidence** [delivery_note.py L1583–1601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1583-L1601) `make_sales_invoice.get_pending_qty`; [delivery_note.py L1579–1581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1579-L1581) `make_sales_invoice.update_item`; [delivery_note.py L695–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L695-L700) `DeliveryNote.make_return_invoice`; [bulk_transaction.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L191-L193) `task`

**Tests cited** `TestDeliveryNote.test_make_sales_invoice_from_dn_for_returned_qty`, `TestDeliveryNote.test_make_sales_invoice_from_dn_with_returned_qty_duplicate_items`

---

<a id="e-stk-rcpt-dlv-242"></a>

### E-STK-RCPT-DLV-242 · Invoice mapping

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice, called-by:DeliveryNote.make_return_invoice, called-by:task (bulk transaction)` · applies to Delivery Note · confidence high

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
- The caller narrows the rows with `filtered_children` in `args`; an empty list selects every row.

**Evidence** [delivery_note.py L1603–1606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1603-L1606) `make_sales_invoice.select_item`; [delivery_note.py L1608–1645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1608-L1645) `make_sales_invoice`; [delivery_note.py L695–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L695-L700) `DeliveryNote.make_return_invoice`; [bulk_transaction.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L191-L193) `task`

**Tests cited** `TestDeliveryNote.test_delivery_note_made_from_invoice_is_not_billed_again`, `TestDeliveryNote.test_sales_team_disabled_sales_person_carried_over`

---

<a id="e-stk-rcpt-dlv-243"></a>

### E-STK-RCPT-DLV-243 · Invoice completion

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice, called-by:DeliveryNote.make_return_invoice, called-by:task (bulk transaction)` · applies to Delivery Note · confidence high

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

**Evidence** [delivery_note.py L1556–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1556-L1577) `make_sales_invoice.set_missing_values`; [delivery_note.py L695–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L695-L700) `DeliveryNote.make_return_invoice`; [bulk_transaction.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L191-L193) `task`

**Tests cited** `TestDeliveryNote.test_mapping_same_dn_twice_is_idempotent`

---

<a id="e-stk-rcpt-dlv-244"></a>

### E-STK-RCPT-DLV-244 · Payment terms

`defaulting` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_sales_invoice, called-by:DeliveryNote.make_return_invoice, called-by:task (bulk transaction)` · applies to Delivery Note · confidence high

After mapping, a credit note made from a return Delivery Note gets `update_billed_amount_in_sales_order` set, so that the order's billed amount is rolled back. For an ordinary delivery, when all invoice rows come from one order that has payment terms and `automatically_fetch_payment_terms` is off, the order's `payment_terms_template` is copied and `due_date` is derived from posting date, customer, company and that template. When the setting is on, the payment schedule is built instead. Otherwise terms and due date are left as they are.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms` selects automatic scheduling. The schema defaults `automatically_fetch_payment_terms` to disabled.

**Edge cases**

- Otherwise when the linked order has terms and automatic fetching is off copy its template and derive due date from posting date, customer, company and template.
- Otherwise leave terms untouched.
- An order that has a payment schedule but no template copies an empty template; the due date then comes from the default terms stated in [E-STK-RCPT-DLV-987](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-987).

**Evidence** [delivery_note.py L1647–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1647-L1675) `make_sales_invoice`; [accounts_settings.json L217–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L223) `<module>`; [delivery_note.py L695–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L695-L700) `DeliveryNote.make_return_invoice`; [bulk_transaction.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L191-L193) `task`

**Tests cited** `TestDeliveryNote.test_payment_terms_are_fetched_when_creating_sales_invoice`, `TestDeliveryNote.test_sales_order_per_billed_after_credit_note_from_return_dn`

---

<a id="e-stk-rcpt-dlv-245"></a>

### E-STK-RCPT-DLV-245 · Create trip stop

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_delivery_trip, client` · applies to Delivery Note · confidence high

A Delivery Trip stop can be made from any Delivery Note that is not cancelled, drafts included. When no target trip is passed, a new trip is created with the note's company. Only the header is mapped to one new stop: the note name to `delivery_note`, `contact_person` to `contact` and `contact_display` to `customer_contact`, plus the same-named fields such as `customer` and `grand_total`. The stop `address` is the shipping address name, else the customer address name, and the displayed `customer_address` is, chosen separately, the shipping address text, else the customer address text.

**Conditions**

- The source note must not be cancelled.

**Refused when**

- Cancelled notes cannot create stops.

**Edge cases**

- The stop field `address` is mandatory, so a note with neither address gives a trip that cannot be saved until one is entered.
- The delivery list action calls this once per selected note on the same target, appending one stop each time; nothing here removes a note mapped twice.
- `grand_total` is the note's amount in its transaction currency.

**Evidence** [delivery_note.py L1679–1712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1679-L1712) `make_delivery_trip`; [delivery_note.py L1690–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1690-L1692) `make_delivery_trip.update_address`; [delivery_stop.json L42–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L42-L49) `<module>`; [delivery_note_list.js L42–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note_list.js#L42-L49) `<module>`; [mapper.py L52–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L52-L55) `map_docs`; [mapper.py L205–210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L210) `map_fields`; [delivery_stop.json L98–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L98-L102) `<module>`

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
- Rows already present on the target installation document are not deducted, so fetching the same note twice duplicates its rows.
- The quantity is not rounded, and a Closed note is not refused.

**Formula**

qty = source qty − returned quantity − `installed_qty`

**Evidence** [delivery_note.py L1716–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1716-L1754) `make_installation_note`; [delivery_note.py L1725–1732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1725-L1732) `make_installation_note.update_item`

---

<a id="e-stk-rcpt-dlv-247"></a>

### E-STK-RCPT-DLV-247 · Create slip

`integration` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.make_packing_slip, called-by:task (bulk transaction), client` · applies to Delivery Note · confidence high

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

**Edge cases**

- The remaining quantity is copied in the Delivery Note row's transaction unit while that unit is written into `stock_uom` of the slip row.
- The defaults applied to the new slip are stated in [E-STK-RCPT-DLV-099](/kb/rules/e-stk-rcpt-dlv-1/#e-stk-rcpt-dlv-099).

**Formula**

qty = source qty − `packed_qty`

**Evidence** [delivery_note.py L1758–1809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1758-L1809) `make_packing_slip`; [delivery_note.py L1762–1763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1762-L1763) `make_packing_slip.update_item`; [bulk_transaction.py L191–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L191-L193) `task`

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

**Edge cases**

- `pickup_contact_person` is the session user.
- A Closed Delivery Note is not refused by the server; the form hides the button for it.

**Evidence** [delivery_note.py L1813–1813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1813-L1813) `make_shipment`; [delivery_note.py L1814–1834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1814-L1834) `make_shipment.postprocess`; [delivery_note.py L1863–1885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1863-L1885) `make_shipment`; [delivery_note.js L243–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L243-L252) `<module>`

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

**Edge cases**

- Packed rows are negated at their full original quantity; earlier returns are not deducted here.
- When no return warehouse is configured, the header `set_warehouse` is left empty.

**Porting notes**

- The document discount amount is negated only when it is not zero, and totals are recomputed after all rows are mapped.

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
- Prior returns are the submitted returns against the same note by the same customer whose `dn_detail` is the source row; their quantities are summed in stock units as absolute values.
- A row already returned in full is still mapped, with zero quantity.

**Formula**

`stock_qty` = negative original stock plus previously returned stock

**Evidence** [delivery_note.py L1889–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1889-L1892) `make_sales_return`; [sales_and_purchase_return.py L942–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L944) `make_return_doc`; [sales_and_purchase_return.py L1026–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1026-L1044) `make_return_doc`; [sales_and_purchase_return.py L784–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L797) `get_stock_qty_left_to_return`; [sales_and_purchase_return.py L769–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L769-L781) `get_returned_qty_map_for_row`; [sales_and_purchase_return.py L1155–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1159) `make_return_doc`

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

**Edge cases**

- When every serial number was already returned, nothing is written and the return row keeps the serial list copied from the source row.

**Evidence** [delivery_note.py L1889–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1889-L1892) `make_sales_return`; [sales_and_purchase_return.py L1071–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1071-L1150) `make_return_doc`; [sales_and_purchase_return.py L1173–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1173-L1175) `make_return_doc`

**Tests cited** `TestDeliveryNote.test_delivery_note_return_against_denormalized_serial_no`, `TestDeliveryNote.test_sales_return_against_serial_batch_bundle`, `TestDeliveryNote.test_sales_return_of_serial_batch_item_delivered_with_only_batch_no`

---

<a id="e-stk-rcpt-dlv-254"></a>

### E-STK-RCPT-DLV-254 · Close or reopen

`permission` · trigger `api:erpnext.stock.doctype.delivery_note.delivery_note.update_delivery_note_status, client` · applies to Delivery Note · confidence high

Closing or reopening a Delivery Note requires `submit` permission on that note and a submitted note. The requested status is then applied through the status routine, the change is announced to open clients and the note's pending notifications are cleared. The server does not restrict which status text the caller sends.

**Conditions**

- The note is submitted.

**Refused when**

- Missing submit access denies the request.
- Draft and cancelled records cannot be closed or reopened.

**Evidence** [delivery_note.py L1896–1902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1896-L1902) `update_delivery_note_status`; [delivery_note.py L662–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L662-L665) `DeliveryNote.update_status`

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

`integration` · trigger `called-by:make_inter_company_purchase_receipt, called-by:make_inter_company_delivery_note` · applies to Delivery Note · confidence high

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

**Evidence** [delivery_note.py L1910–1918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1910-L1918) `make_inter_company_transaction`; [delivery_note.py L1935–1953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1935-L1953) `make_inter_company_transaction.set_missing_values`; [purchase_receipt.py L2129–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2129-L2130) `make_inter_company_delivery_note`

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

**Edge cases**

- The tax refresh replaces both `taxes_and_charges` and the tax rows of the new document with those resolved for the counterparty.
- Terms are cleared only when the carried terms template is not enabled for the new document's side.

**Evidence** [delivery_note.py L1955–2015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1955-L2015) `make_inter_company_transaction.update_details`; [sales_invoice.py L3676–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3676-L3689) `update_taxes`; [sales_invoice.py L3692–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3692-L3699) `update_address`; [terms_and_conditions.py L237–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L237-L241) `clear_inapplicable_terms`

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

**Edge cases**

- The tax refresh replaces both `taxes_and_charges` and the tax rows of the new document with those resolved for the counterparty.
- Terms are cleared only when the carried terms template is not enabled for the new document's side.

**Evidence** [delivery_note.py L1955–1969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1955-L1969) `make_inter_company_transaction.update_details`; [delivery_note.py L2016–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2016-L2051) `make_inter_company_transaction.update_details`; [sales_invoice.py L3676–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3676-L3689) `update_taxes`; [sales_invoice.py L3692–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3692-L3699) `update_address`; [terms_and_conditions.py L237–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L237-L241) `clear_inapplicable_terms`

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

**Edge cases**

- The returned quantity of a receipt row counts submitted returns, excluding those from the rejected warehouse, converted to the receipt row's unit.
- Mapping a receipt back to a delivery does not subtract quantity already delivered against it.

**Formula**

delivery pending = qty − `returned_qty` / effective `conversion_factor` − `received_qty`

**Evidence** [delivery_note.py L2053–2066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2053-L2066) `make_inter_company_transaction.update_item`; [delivery_note.py L2099–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2099-L2103) `has_pending_inter_company_qty`; [delivery_note.py L2106–2109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2106-L2109) `get_accepted_returned_qty`; [delivery_note.py L2112–2114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2112-L2114) `get_pending_receipt_qty`; [purchase_receipt.py L1840–1857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1840-L1857) `get_returned_qty_of_rows`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_converts_returned_stock_qty`, `TestDeliveryNote.test_inter_company_receipt_excludes_returned_qty`, `TestDeliveryNote.test_inter_company_receipt_return_reopens_delivery_note_row`

---

<a id="e-stk-rcpt-dlv-260"></a>

### E-STK-RCPT-DLV-260 · Internal mapping exclusions

`integration` · trigger `called-by:make_inter_company_purchase_receipt, called-by:make_inter_company_delivery_note` · applies to Delivery Note · confidence high

Internal mapping requires a submitted source. It does not copy the header default warehouse, the party tax and withholding fields, the address and contact displays and contact details, the shipping and dispatch addresses, the payment terms template or the language. Item rows lose `warehouse`, and rows that are bundle parents are excluded. It carries the directional warehouse, the source row name as `delivery_note_item`, the purchase order links and the material request. One mapping key is spelled `Material_request_item`, which matches no field by that spelling, so that entry has no effect; `material_request_item` is carried only by the ordinary same-name copy. Packed rows are mapped separately when the source is a Delivery Note.

**Conditions**

- The source document is submitted.

**Refused when**

- Unsubmitted sources fail internal mapping.

**Evidence** [delivery_note.py L2068–2096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2068-L2096) `make_inter_company_transaction`; [party.py L56–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L56-L70) `<module>`; [purchase_receipt.py L2129–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2129-L2130) `make_inter_company_delivery_note`; [mapper.py L205–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L234) `map_fields`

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

- The same remaining-component value decides both whether a packed row is mapped and what quantity it gets.

**Formula**

pending = packed qty × (one − `returned_qty` / `bundle_qty`) − `received_qty`

**Evidence** [delivery_note.py L2134–2140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2134-L2140) `get_pending_component_qty`

**Tests cited** `TestDeliveryNote.test_inter_company_receipt_receives_bundle_components`

---

<a id="e-stk-rcpt-dlv-263"></a>

### E-STK-RCPT-DLV-263 · Delivery Note · form setup, link filters and row indicator

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

Choosing a customer copies the customer's `tax_id`. `transporter` offers only suppliers flagged `is_transporter`, and `driver` only drivers whose `transporter` matches the note's. When perpetual inventory is enabled for the company, row `expense_account` offers non-group Profit and Loss accounts of the company and row `cost_center` non-group cost centers of the company; otherwise these two queries add no filter. Users cannot add or delete `packed_items` rows. The item code of a row is marked green when the note is submitted or `stock_qty` is not above `actual_qty`, and orange otherwise.

**Conditions**

- Warehouse fields use the shared warehouse queries.

**Evidence** [delivery_note.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L4-L4) `<module>`; [delivery_note.js L16–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L16-L75) `<module>`

---

<a id="e-stk-rcpt-dlv-264"></a>

### E-STK-RCPT-DLV-264 · Delivery Note · credit note and internal purchase receipt actions

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

A submitted return whose `per_billed` is not exactly 100 offers a Credit Note button to a user who may create Sales Invoices; it maps the note with `make_sales_invoice`. A submitted note of an internal customer (`is_internal_customer`) with no `inter_company_reference` offers an action to a user who may create Purchase Receipts. The action is labelled Internal Purchase Receipt when `company` equals `represents_company` and Inter Company Purchase Receipt otherwise, and calls `make_inter_company_purchase_receipt`.

**Conditions**

- `docstatus` is 1.

**Evidence** [delivery_note.js L81–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L81-L126) `<module>`

---

<a id="e-stk-rcpt-dlv-265"></a>

### E-STK-RCPT-DLV-265 · Delivery Note · get items from a sales order

`integration` · trigger `client` · applies to Delivery Note · confidence high

A draft note that is not a return, and is either new or not Closed, offers Get Items From Sales Order to a user with write permission on the note and read access to Sales Order. A customer must be chosen first. The picker lists submitted orders of that customer and company, limited to the note's `project` when set, whose status is not Closed or On Hold and whose `per_delivered` is below 99.99. Item rows can be selected individually, and the mapper `make_delivery_note` is called with `for_reserved_stock` 1.

**Refused when**

- The import is refused when no customer is selected; the user is asked to select one.

**Evidence** [delivery_note.js L146–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L146-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-266"></a>

### E-STK-RCPT-DLV-266 · Delivery Note · get items from a pick list

`integration` · trigger `client` · applies to Delivery Note · confidence high

A draft note that is not a return and not Closed offers Get Items From Pick List to a user with write permission and read access to Pick List. A customer must be chosen first. The picker fixes the customer, optionally takes a sales order of that customer that is submitted and whose `delivery_status` is not Closed or Fully Delivered, searches pick lists of the note's company with `get_pick_list_query`, lets single location rows be selected and maps them with `create_dn_for_pick_lists`.

**Refused when**

- The import is refused when no customer is selected; the user is asked to select one.

**Evidence** [delivery_note.js L191–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L191-L241) `<module>`

---

<a id="e-stk-rcpt-dlv-267"></a>

### E-STK-RCPT-DLV-267 · Delivery Note · fulfilment actions offered on the form

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

On a note that is not a return and not Closed, a submitted note offers: Shipment to a user who may create Shipments; Installation Note while `per_installed` rounded to 2 places is below 100 to a user who may create them; Sales Return to a user with create permission on Delivery Note; and Delivery Trip to a user who may create trips. A saved draft offers Packing Slip only when the load data says `has_unpacked_items` and the user may create Packing Slips. Each button maps the note through the matching server method.

**Evidence** [delivery_note.js L243–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L243-L306) `<module>`; [delivery_note.js L369–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L369-L374) `<module>`; [delivery_note.js L392–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L392-L411) `<module>`

---

<a id="e-stk-rcpt-dlv-268"></a>

### E-STK-RCPT-DLV-268 · Delivery Note · sales invoice action

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

Make Sales Invoice is offered on a submitted note that is not a return and not Closed, whose `per_returned` is not 100 and `per_billed` is below 100, to a user who may create Sales Invoices. It is withheld when any item row has `against_sales_invoice` set. The button maps the note with `make_sales_invoice`.

**Conditions**

- `docstatus` is 1.

**Evidence** [delivery_note.js L327–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L327-L350) `<module>`; [delivery_note.js L385–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L385-L390) `<module>`

---

<a id="e-stk-rcpt-dlv-269"></a>

### E-STK-RCPT-DLV-269 · Delivery Note · new row project, terms and serial controls

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

A newly added item row takes the header `project`, or the first row's project when the header has none. Choosing terms (`tc_name`) reloads the terms text. Opening an item row or a packed item row sets up the serial and batch number controls.

**Evidence** [delivery_note.js L376–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L376-L383) `<module>`; [delivery_note.js L413–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L413-L423) `<module>`

---

<a id="e-stk-rcpt-dlv-270"></a>

### E-STK-RCPT-DLV-270 · Delivery Note · list status indicator

`state` · trigger `client` · applies to Delivery Note · confidence high

The list shows one indicator, taking the first match: a return with status Return is gray; status Closed is green; status Return Issued is grey; a `per_billed` of 0 shows To Bill in orange, whatever the total; `per_billed` rounded to 2 places above 0 and below 100 shows Partially Billed in yellow; exactly 100 shows Completed in green.

**Edge cases**

- A billed percentage above 100 or below 0 with none of the other statuses gets no indicator from this function.

**Evidence** [delivery_note_list.js L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note_list.js#L1-L28) `<module>`

---

<a id="e-stk-rcpt-dlv-271"></a>

### E-STK-RCPT-DLV-271 · Delivery Note · bulk delivery trip, invoice and packing slip

`automation` · trigger `client` · applies to Delivery Note · confidence high

From the list, a user who may create Delivery Trips can select notes and start a trip: the form reads the company of the first selected note, opens a new trip for it, empties `delivery_stops`, maps all selected notes with `make_delivery_trip`, and marks the trip unsaved when the call succeeds. Users who may create Sales Invoices or Packing Slips get bulk creation actions for those documents, which run through bulk transaction processing.

**Conditions**

- Each action is offered only with create permission on its target document; the trip action does nothing when no note is selected.

**Edge cases**

- The selected notes are not checked in this code for sharing one company.

**Evidence** [delivery_note_list.js L29–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note_list.js#L29-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-272"></a>

### E-STK-RCPT-DLV-272 · Purchase order receipt basis

`calculation` · trigger `called-by:PurchaseReceipt.__init__` · applies to Purchase Receipt · confidence high

On submit and on cancel a Purchase Receipt recalculates `received_qty` on each linked Purchase Order Item (`purchase_order_item`). The total is `received_qty` times `conversion_factor` summed over submitted receipt rows (including this receipt on submit, excluding it on cancel), plus the same product over rows of submitted invoices with `update_stock` 1 that point to the order row through `po_detail`. The total is divided by the order row's `conversion_factor` and written directly to the order row. The order's `per_received` is then refreshed against ordered `qty`. Receipt over-limit checking uses the `receipt` allowance type and follows the shared rules [E-CTL-TRADE-251](/kb/rules/e-ctl-trade-3/#e-ctl-trade-251) to [E-CTL-TRADE-257](/kb/rules/e-ctl-trade-3/#e-ctl-trade-257).

**Conditions**

- The receipt row has a `purchase_order_item` link.

**Edge cases**

- Return rows carry negative quantities and are part of the same sum, so returns lower the received progress.

**Formula**

order row `received_qty` = (sum over receipts and stock-updating invoices of `received_qty` x `conversion_factor`) / order `conversion_factor`

**Evidence** [purchase_receipt.py L171–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L171-L191) `PurchaseReceipt.__init__`; [status_updater.py L634–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L634-L648) `StatusUpdater.update_qty`; [status_updater.py L657–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L657-L726) `StatusUpdater._update_children`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`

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

When a return receipt updates previous documents (on submit and on cancel), two updaters are added to the ordinary ones. The linked Purchase Order Item's `returned_qty` becomes the sum of minus `qty` times `conversion_factor` over return receipt rows and over stock-updating return invoice rows, divided by the order row's factor, so it is in order units. The original receipt row's `returned_qty` (link `purchase_receipt_item`) becomes the sum of minus `received_qty` times `conversion_factor`, left in stock units and compared with `received_stock_qty`; the original receipt's `per_returned` is refreshed through `return_against`. That sum is rounded once at field precision when the source item is a stock or fixed asset item, or stock quantity editing for purchase is allowed, or the stock unit needs whole numbers.

**Conditions**

- The receipt has `is_return` set.

**Edge cases**

- The ordinary updaters still run, and their signed sums include the return's negative quantities.
- Rounding details shared with other progress fields are in [E-CTL-TRADE-092](/kb/rules/e-ctl-trade-1/#e-ctl-trade-092).

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `PurchaseReceipt.on_cancel`, `PurchaseReceipt.on_submit`.

**Formula**

original row `returned_qty` = sum(-`received_qty` x `conversion_factor`)

**Evidence** [purchase_receipt.py L243–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L243-L247) `PurchaseReceipt.update_prevdoc_status`; [purchase_receipt.py L249–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L249-L277) `PurchaseReceipt.get_return_status_updaters`; [buying_controller.py L2296–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2296-L2318) `rounds_stock_qty`; [status_updater.py L705–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L705-L719) `StatusUpdater._update_children`

**Tests cited** `TestPurchaseReceipt.test_returns_of_parts_of_a_receipt_add_up_to_its_received_stock_qty`, `TestPurchaseReceipt.test_returned_qty_is_counted_in_the_receipt_row_uom`

---

<a id="e-stk-rcpt-dlv-276"></a>

### E-STK-RCPT-DLV-276 · Putaway capacity

`automation` · trigger `before_validate` · applies to Purchase Receipt · confidence high

Before validation, when the receipt has items, `apply_putaway_rule` is set and it is not a return, the items are redistributed across warehouses. For each row a missing `conversion_factor` is resolved first. A row without item code, or with neither its quantity nor its stock quantity positive after rounding, keeps its own warehouse. Otherwise the enabled Putaway Rules of the item and company are read once per item, ordered by priority ascending then capacity descending; free space is the larger of 0 and `stock_capacity` minus today's stock balance. Rules with free space above 0 are used in order of priority ascending then free space descending. An item with no rules keeps its row; rules that are all full record the row's quantity as unplaced.

**Conditions**

- `apply_putaway_rule` is on and the receipt is not a return.
- The submit flag passed to the routine is set when the document action is submit.

**Edge cases**

- The routine excludes a source warehouse read from the row field `s_warehouse`. Receipt rows declare `from_warehouse` but no such field, so a receipt's source warehouse is not excluded from the candidate rules.
- Free space is shared and reduced across rows of the same item.

**Formula**

`free_space` = max(`stock_capacity` - current balance, 0)

**Evidence** [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `PurchaseReceipt.before_validate`; [putaway_rule.py L172–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L172-L246) `_apply_putaway_rule`; [putaway_rule.py L360–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L360-L383) `get_item_putaway_rules`; [purchase_receipt_item.json L70–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L70-L95) `<module>`

---

<a id="e-stk-rcpt-dlv-277"></a>

### E-STK-RCPT-DLV-277 · Split putaway rows

`automation` · trigger `before_validate` · applies to Purchase Receipt · confidence high

Each usable rule receives the smaller of the pending stock quantity and its free space, divided by the row's conversion factor and floored for whole-number units; zero shares are skipped. Each share becomes a copy of the row with a new index, no name, the rule's warehouse and name, recomputed stock and received quantities, and the rejected quantity kept only on the first share. When demand remains after all rules, or all rules were full, it is reported as unplaced: on a draft save this is only a message, on submit it is refused. When the replacement table is non-empty and differs from the original (row count, or item code, warehouse, stock quantity, received quantity or serial numbers), it replaces the item table, so unplaced quantity is dropped from the saved receipt.

**Refused when**

- On submission, any quantity that no rule can hold is refused.
- All demand was placed but, after rounding, the placed stock quantity is below the row's required stock quantity: the user is asked to change the quantity or turn putaway off.

**Edge cases**

- A row for which nothing could be placed is absent from the replacement table, including its rejected quantity, whenever that table is applied.
- When no row at all yields a share the original table is left unchanged.

**Evidence** [purchase_receipt.py L279–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L279-L285) `PurchaseReceipt.before_validate`; [putaway_rule.py L247–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L247-L301) `_apply_putaway_rule`; [putaway_rule.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L304-L312) `validate_rounding_shortfall`; [putaway_rule.py L315–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L315-L352) `_items_changed`; [putaway_rule.py L386–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L386-L419) `add_row`; [putaway_rule.py L172–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L172-L246) `_apply_putaway_rule`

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

Receipt quantities are checked for whole units twice: `qty` and `received_qty` against the transaction unit `uom`, then `stock_qty` against `stock_uom`. Each pass first collects the unit from every child row of the document and refuses any disabled unit. Then, for Purchase Receipt Item rows whose unit has `must_be_whole_number` set, each non-zero quantity is rounded at its field precision and must equal its integer part.

**Refused when**

- Any unit collected from the child rows is disabled: the disabled units are listed.
- A whole-number unit is used with a fractional quantity: the user is told the row, quantity and unit.

**Edge cases**

- Empty and zero quantities are not checked.

**Evidence** [purchase_receipt.py L315–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L315-L317) `PurchaseReceipt.validate_uom_is_integer`; [transaction_base.py L770–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L795) `get_whole_number_uoms`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`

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

A Purchase Receipt compares itself with its referenced orders using the shared previous-document comparison of [E-STK-RCPT-DLV-947](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-947). On the header (link `purchase_order`) the fields `supplier`, `company` and `currency` must equal the Purchase Order's. On each row (link `purchase_order_item`, the same order row may be referenced by several rows) `project`, `uom` and `item_code` must equal the order row's. When Buying Settings `maintain_same_rate` is on and the receipt is not a return, row rates are then compared as described in [E-STK-RCPT-DLV-948](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-948), which also skips internal transfers and can warn or let an override role pass.

**Conditions**

- Empty values on the order side are not compared.
- On a return the unit comparison is skipped.

**Settings**

- Buying Settings `maintain_same_rate` turns the rate comparison on.

**Refused when**

- A referenced order or order row cannot be found: the invalid type and name are reported.
- A compared header or row field differs from the order.

**Evidence** [purchase_receipt.py L345–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L345-L364) `PurchaseReceipt.validate_with_previous_doc`; [transaction_base.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L110) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L149-L155) `TransactionBase.compare_prev_doc_values`; [transaction_base.py L170–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L174) `TransactionBase.validate_rate_with_reference_doc`; [buying_settings.json L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L90-L96) `<module>`; [transaction_base.py L108–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L136) `TransactionBase.validate_with_previous_doc`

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

Two lookup methods exist on Purchase Receipt. `get_already_received_qty` sums `qty` over submitted receipt rows having the given `purchase_order` and `purchase_order_item` and a parent other than the current receipt, returning 0.0 when nothing is found; return rows with negative quantities are included in the sum. `get_po_qty_and_warehouse` returns `qty` and `warehouse` of a Purchase Order Item read by name.

**Conditions**

- No caller of either method was found in the repository search, so they drive no behaviour there.

**Open questions**

- Whether an application outside the repository calls these two methods.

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

On submission, after the status updates of [E-STK-RCPT-DLV-288](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-288), a Purchase Receipt in this order builds bundles for return rows, builds bundles from the legacy serial and batch fields, posts the stock ledger, posts the general ledger, requests reposting of later entries, updates consumed quantity on subcontract orders and finally reserves stock (sales orders first, then production plans). The stock ledger is posted after the order progress because ordered quantities depend on it. The consumed-quantity update does its work for a Purchase Receipt only when `is_old_subcontracting_flow` is set.

**Open questions**

- How do inherited stock routines apportion serial and batch movements on backdating?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Accepted and rejected warehouses | Transfer source when applicable | Received stock at applicable valuation | Cancel stock after reversing prior progress |

**Evidence** [purchase_receipt.py L411–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L411-L420) `PurchaseReceipt.on_submit`; [purchase_receipt.py L1002–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1002-L1004) `PurchaseReceipt.reserve_stock`; [subcontracting_controller.py L1724–1737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1737) `SubcontractingController.set_consumed_qty_in_subcontract_order`

**Tests cited** `TestPurchaseReceipt.test_reverse_purchase_receipt_sle`, `TestPurchaseReceipt.test_purchase_receipt_gl_entry`, `TestPurchaseReceipt.test_stock_receipt_cancel_still_queues_voucher_repost`

---

<a id="e-stk-rcpt-dlv-290"></a>

### E-STK-RCPT-DLV-290 · Pre-cancellation cleanup

`state` · trigger `before_cancel` · applies to Purchase Receipt · confidence high

Before a Purchase Receipt is cancelled, the inherited checks run (the regional e-invoice field hook, which does nothing by default). Then `amount_difference_with_purchase_invoice` is set to 0 on every item row in memory, so the value saved with the cancelled document is zero. Finally every submitted stock reservation entry whose source is this receipt and whose `delivered_qty` is below `reserved_qty` is cancelled, oldest first, without a notification. Fully delivered entries are left untouched.

**Refused when**

- Cancelling a reservation entry is itself refused when an entry from this receipt has status Closed (used by a work order), which stops the receipt cancellation.
- It is also refused when the entry serves a Work Order or Subcontracting Order that has transferred or consumed from it, unless the order is Cancelled, a Work Order is Closed, or the source is a cancelled Stock Entry.

**Porting notes**

- The reservation entries are cancelled one document at a time inside the receipt's cancellation.

**Evidence** [purchase_receipt.py L445–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L445-L448) `PurchaseReceipt.before_cancel`; [purchase_receipt.py L450–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L450-L457) `PurchaseReceipt.cancel_stock_reservations_made_by_receipt`; [purchase_receipt.py L459–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L459-L461) `PurchaseReceipt.remove_amount_difference_with_purchase_invoice`; [accounts_controller.py L513–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L513-L514) `AccountsController.before_cancel`; [stock_reservation_entry.py L2253–2280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2253-L2280) `cancel_stock_reservation_entries`; [stock_reservation_entry.py L153–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L153-L179) `StockReservationEntry.before_cancel`; [stock_reservation_entry.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L181-L207) `StockReservationEntry.validate_reserved_entries`

**Tests cited** `TestPurchaseReceipt.test_cancel_blocked_by_submitted_invoice_rolls_back`

---

<a id="e-stk-rcpt-dlv-291"></a>

### E-STK-RCPT-DLV-291 · Cancel receipt

`state` · trigger `on_cancel` · applies to Purchase Receipt · confidence high

On cancellation a Purchase Receipt first runs the inherited cancellation (for ordinary receipts this refreshes last purchase rates and removes or unlinks assets, [E-STK-RCPT-DLV-963](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-963) and [E-STK-RCPT-DLV-964](/kb/rules/e-stk-rcpt-dlv-9/#e-stk-rcpt-dlv-964)), then refuses held or closed orders, reverses order progress, recalculates billing, reverses the stock ledger, reverses the general ledger and requests reposting. It then marks general ledger entries, stock ledger entries, repost requests, serial and batch bundles and quality inspections as links that do not block cancellation. Next, on `items`, `packed_items` and `supplied_items` rows it clears `batch_no` and `serial_and_batch_bundle` and marks each such bundle and its entries `is_cancelled`; it does the same for the rejected bundle of item rows and clears `current_serial_and_batch_bundle`. Last, consumed quantity on subcontract orders is recalculated, which only applies when `is_old_subcontracting_flow` is set. No batch record is deleted by this cleanup.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | reversal of source warehouse movements | reversal of accepted and rejected warehouse movements | quantities and value of the original receipt | this is the reversal |

**Evidence** [purchase_receipt.py L422–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L443) `PurchaseReceipt.on_cancel`; [stock_controller.py L1362–1412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1412) `StockController.delete_auto_created_batches`; [buying_controller.py L1892–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1905) `BuyingController.on_cancel`; [subcontracting_controller.py L1724–1737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1737) `SubcontractingController.set_consumed_qty_in_subcontract_order`

**Tests cited** `TestPurchaseReceipt.test_reverse_purchase_receipt_sle`, `TestPurchaseReceipt.test_cancel_blocked_by_submitted_invoice_rolls_back`, `TestPurchaseReceipt.test_non_stock_receipt_in_closed_period_can_be_cancelled`, `TestPurchaseReceipt.test_stock_receipt_cancel_still_queues_voucher_repost`

---

<a id="e-stk-rcpt-dlv-292"></a>

### E-STK-RCPT-DLV-292 · Accounting assembly

`integration` · trigger `called-by:StockController.make_gl_entries` · applies to Purchase Receipt · confidence high

The receipt's ledger map is assembled in this order: item entries ([E-STK-RCPT-DLV-296](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-296) to [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-310)), valuation tax entries, the purchase expense pair ([E-STK-RCPT-DLV-315](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-315)) and regional adjustments. The regional step does nothing by default; the India Compliance application overrides it (its behaviour is described by rule [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144)). The map is then processed for cost center allocation, merging and sign normalisation, with the repost flag `through_repost_item_valuation` telling that processing it is running as a repost.

**Evidence** [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`; [hooks.py L398–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L398-L400) `<module>`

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

For each posted row the inventory or asset account is debited with the signed stock value difference (credit 0) against the received-but-not-billed account, carrying the account's currency and the row's cost center, project and remarks. For a fixed asset row the account is the row's `expense_account`. For a stock row it is the item's inventory account when the company setting `enable_item_wise_inventory_account` is on, otherwise the account of the row's `warehouse` (falling back to the receipt's field of the same name). The same entry is repeated for separately booked rejected warehouse value using `rejected_warehouse`.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).

**Refused when**

- No asset or warehouse account is found: posting is refused.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Asset or inventory | Unbilled counterpart | Signed stock value difference in company currency | Reverse on cancellation |

**Evidence** [purchase_receipt.py L510–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L510-L527) `PurchaseReceipt.make_item_gl_entries.make_item_asset_inward_gl_entry`; [purchase_receipt.py L823–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L823-L862) `PurchaseReceipt.make_item_gl_entries`; [purchase_receipt.py L853–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L853-L862) `PurchaseReceipt.make_item_gl_entries`; [stock_controller.py L313–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L313-L315) `StockController.use_item_inventory_account`; [stock_controller.py L327–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L365) `StockController.get_inventory_account_dict`; [purchase_receipt.py L793–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L793-L800) `PurchaseReceipt.make_item_gl_entries`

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
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298). [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-310) also invokes this operation for separately booked rejections.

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

For a stock item with a non-zero `rejected_qty`, outside internal transfers and with Buying Settings `set_valuation_rate_for_rejected_materials` on, the rejected warehouse's stock value difference of the row is added to the offset amount. When the row's accepted `qty` is zero, the row's `item_tax_amount` is then subtracted, because the tax accounts are credited for it. The adjusted amount is both the amount posted and the test for whether to post. Other rows keep their earlier amount and test.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- The row is a stock item with `rejected_qty`, the receipt is not an internal transfer and the rejected valuation setting is on.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` enables the adjustment; default off.

**Formula**

offset = previous offset + rejected value - (`item_tax_amount` when accepted `qty` = 0)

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
- The accepted row must pass [E-STK-RCPT-DLV-297](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-297) and avoid the same-account exclusion in [E-STK-RCPT-DLV-298](/kb/rules/e-stk-rcpt-dlv-3/#e-stk-rcpt-dlv-298). [E-STK-RCPT-DLV-310](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-310) also invokes this operation for separately booked rejections.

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

Inside the posted offset, when the current row has a `purchase_invoice` whose exchange rate is non-zero and differs from the receipt's `conversion_rate`, and the row was received at the invoice net rate ([E-STK-RCPT-DLV-326](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-326)), the difference accepted `qty` times `net_rate` times (invoice rate - receipt rate) is rounded at the precision of `base_net_amount`. It is credited to the offset account and debited to the company's `exchange_gain_loss_account`, both against the supplier. Rejected quantity is not part of this difference.

**Conditions**

- For ordinary posting the document must qualify for new accounting entries under [E-STK-RCPT-DLV-405](/kb/rules/e-stk-rcpt-dlv-4/#e-stk-rcpt-dlv-405).
- The offset entry itself was posted (its test amount is non-zero).

**Refused when**

- The company has no `exchange_gain_loss_account` default: posting is refused.

**Formula**

difference = round(`qty` x `net_rate` x (invoice rate - `conversion_rate`))

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Exchange gain or loss | Receipt offset | Signed company currency difference | Reverse on cancellation |

**Evidence** [purchase_receipt.py L600–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L600-L638) `PurchaseReceipt.make_item_gl_entries.make_stock_received_but_not_billed_entry`; [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`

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
