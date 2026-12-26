---
title: "E-CTL-ACC: rules 001 to 122"
description: "Rule catalogue for Accounts controller and tax totals, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-001"></a>

### E-CTL-ACC-001 · Print setting toggles offered for a transaction

`defaulting` · trigger `called-by:frappe print view (doc.get_print_settings)` · applies to Accounts transactions · confidence high

A transaction tells the print view which of its own print toggles exist. If it has an `items` field of type Table it offers `compact_item_print` and `print_uom_after_quantity`. Independently, if it has a `taxes` field of type Table it offers `print_taxes_with_zero_amount`. The framework uses this list to decide which of these toggles a print caller may override, casting each override to an integer.

**Conditions**

- A toggle group is offered only when the corresponding table field exists on the document type.

**Evidence** [accounts_controller.py L137–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L137-L148) `AccountsController.get_print_settings`; [printview.py L580–588](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/printview.py#L580-L588) `get_allowed_print_settings_override`

---

<a id="e-ctl-acc-002"></a>

### E-CTL-ACC-002 · Company currency of a transaction

`defaulting` · trigger `called-by:AccountsController methods (company_currency property)` · applies to Accounts transactions · confidence high

The property `company_currency` returns the default currency of the document `company`. It tests for the attribute by the literal name `__company_currency` but stores it under a class-private (renamed) attribute, so the test never finds it and the lookup is repeated on every access. The lookup itself is cached per company for the request and reads `default_currency` of the Company.

**Porting notes**

- A change of `company` on the document is therefore reflected immediately.
- The per-request company cache is framework state.

**Evidence** [accounts_controller.py L151–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L151-L155) `AccountsController.company_currency`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

---

<a id="e-ctl-acc-003"></a>

### E-CTL-ACC-003 · Values supplied when a transaction form loads

`defaulting` · trigger `onload` · applies to Accounts transactions · confidence high

On load the controller sends the form the Accounts Settings value `make_payment_via_journal_entry`, read from the cached settings record. For a new unsaved Quotation, Purchase Order, Sales Order, Purchase Invoice or Sales Invoice it also builds the payment schedule.

**Conditions**

- The payment schedule step runs only when the document is new and of one of the five listed types.

**Settings**

- Accounts Settings `make_payment_via_journal_entry` is exposed to the form.

**Edge cases**

- Selling and buying controllers extend this load step (see [E-CTL-ACC-472](/kb/rules/e-ctl-acc-4/#e-ctl-acc-472)).

**Evidence** [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`

---

<a id="e-ctl-acc-004"></a>

### E-CTL-ACC-004 · Amendment drops the bank clearance date

`state` · trigger `before_insert` · applies to Accounts transactions · confidence high

Before a document with `amended_from` is inserted, the controller empties `clearance_date` on the document if its type has that field, and on every row of `payments` whose type has it. This is needed because the framework copies those values into an amendment although cancellation of the original unreconciles the bank transaction. Documents that are not amendments keep supplied dates.

**Conditions**

- `amended_from` is set.

**Evidence** [accounts_controller.py L174–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L174-L175) `AccountsController.before_insert`; [accounts_controller.py L177–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L177-L192) `AccountsController.clear_clearance_date_on_amend`

---

<a id="e-ctl-acc-005"></a>

### E-CTL-ACC-005 · Store item-wise tax breakup rows after save

`automation` · trigger `on_update` · applies to Accounts transactions · confidence high

After a save, the controller writes the item-wise tax breakup computed during tax calculation. It does nothing when the document type has no `item_wise_tax_details` field, when the flag `update_item_wise_tax_details` is not set, or when the computed list is empty. Otherwise it appends one child row per computed entry, copying the document `docstatus` and linking the item row and tax row by name, gives each a new name, inserts them all in bulk and clears the flag. The calculation step empties the previous child rows beforehand and keeps computed entries only for tax rows marked `dont_recompute_tax`.

**Conditions**

- The document type has `item_wise_tax_details`, the update flag is set and there is at least one computed entry.

**Porting notes**

- Rows are bulk inserted after the parent save, outside normal child validation.
- Subclasses that override the save hook call this one first (the stock controller does).

**Evidence** [accounts_controller.py L194–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L194-L197) `AccountsController.on_update`; [taxes_and_totals.py L1575–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1605) `process_item_wise_tax_details`; [taxes_and_totals.py L391–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L391-L406) `calculate_taxes_and_totals.reset_item_wise_tax_details`; [stock_controller.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L161-L163) `StockController.on_update`

---

<a id="e-ctl-acc-006"></a>

### E-CTL-ACC-006 · Drop serial and batch bundles on a non-stock invoice

`state` · trigger `before_submit (inside validate when the action is submit)` · applies to Sales Invoice, Purchase Invoice · confidence high

When a Sales Invoice or Purchase Invoice is being submitted with `update_stock` off, the controller clears `serial_and_batch_bundle` on every item row that has one. If at least one was cleared it then runs the voucher cleanup of [E-CTL-ACC-029](/kb/rules/e-ctl-acc-1/#e-ctl-acc-029) once.

**Conditions**

- The pending action is `submit`.
- The document is a Sales Invoice or Purchase Invoice and `update_stock` is off.

**Evidence** [accounts_controller.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L199-L208) `AccountsController.remove_bundle_for_non_stock_invoices`; [accounts_controller.py L322–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L322-L323) `AccountsController.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-007"></a>

### E-CTL-ACC-007 · Which supplier hold applies to each document type

`validation` · trigger `validate` · applies to Purchase Invoice, Purchase Order, Supplier Quotation, Request for Quotation, Purchase Receipt, Payment Entry · confidence high

The supplier hold check picks a hold category and the suppliers to test by document type. Purchase Order and Purchase Invoice test the header `supplier` for Invoices holds. Purchase Receipt and Supplier Quotation test it for All holds. Request for Quotation tests every supplier row for All holds. A Payment Entry with `party_type` Supplier tests its `party` for Payments holds. Journal Entry is covered by [E-CTL-ACC-008](/kb/rules/e-ctl-acc-1/#e-ctl-acc-008), and every other document has no supplier to test.

**Conditions**

- Only distinct non-empty supplier names are tested ([E-CTL-ACC-009](/kb/rules/e-ctl-acc-1/#e-ctl-acc-009)).

**Edge cases**

- Request for Quotation, Payment Entry and Journal Entry call the check from their own validation; creating a payment from an invoice also calls it on the new Payment Entry before it is saved.
- Because Purchase Receipt and Supplier Quotation ask for an All hold, an Invoices or Payments hold does not block them.

**Evidence** [accounts_controller.py L222–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L222-L231) `AccountsController.get_supplier_hold_scope`; [accounts_controller.py L325–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L325-L325) `AccountsController.validate`; [payment_entry.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L203-L203) `PaymentEntry.validate`; [payment_entry.py L3245–3245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3245-L3245) `get_payment_entry`; [request_for_quotation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L87-L87) `RequestforQuotation.validate`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-008"></a>

### E-CTL-ACC-008 · Supplier payment hold on a Journal Entry

`validation` · trigger `validate` · applies to Journal Entry · confidence high

A Journal Entry is treated as a supplier payment only when at least one row has account-currency credit greater than debit on an account of type Bank or Cash. In that case every row with `party_type` Supplier and account-currency debit greater than credit supplies a supplier to test for a Payments hold. Otherwise nothing is tested.

**Conditions**

- At least one net-credit row is on a Bank or Cash account.

**Refused when**

- A selected supplier with an active Payments or All hold blocks the entry ([E-CTL-ACC-009](/kb/rules/e-ctl-acc-1/#e-ctl-acc-009)).

**Edge cases**

- A supplier debit adjustment with no bank or cash outflow is not blocked.

**Evidence** [accounts_controller.py L232–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L232-L243) `AccountsController.get_supplier_hold_scope`; [accounts_controller.py L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L220) `AccountsController.ensure_supplier_is_not_blocked`; [journal_entry.py L143–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L143-L143) `JournalEntry.validate`

---

<a id="e-ctl-acc-009"></a>

### E-CTL-ACC-009 · Blocked supplier test

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Returns are exempt: if the document type has `is_return` and it is set, no hold is checked. Otherwise each distinct non-empty supplier in scope is refused when the supplier has `on_hold` set, its `hold_type` is All or equals the requested category, and `release_date` is empty or later than today.

**Conditions**

- The document is not a return.

**Refused when**

- The supplier is on an active matching hold: processing stops and the message names the blocked supplier.

**Edge cases**

- On the release date itself the hold no longer applies.

**Evidence** [accounts_controller.py L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L220) `AccountsController.ensure_supplier_is_not_blocked`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`

---

<a id="e-ctl-acc-010"></a>

### E-CTL-ACC-010 · Return larger than the original balance keeps its own outstanding

`state` · trigger `validate` · applies to Accounts transactions · confidence high

For a document type with `outstanding_amount`, a return against another document that is not point-of-sale (`is_pos`) or paid (`is_paid`) is compared with the original document outstanding. If `update_outstanding_for_self` is already on, the user is only informed that switching it off would update the original. Otherwise, when the absolute value of `rounded_total` (or `grand_total` when the rounded total is zero) is greater than the original `outstanding_amount`, the flag is switched on and the user is told the outstanding will be kept on this return. Both messages add that payment reconciliation can be used later.

**Conditions**

- The document type has `outstanding_amount`.
- `is_return` and `return_against` are set and neither `is_pos` nor `is_paid` is set.

**Edge cases**

- A return equal to or smaller than the original outstanding changes nothing and shows nothing.
- The comparison uses the document total as is against the stored outstanding, without converting between currencies.

**Evidence** [accounts_controller.py L245–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L245-L284) `AccountsController.validate_against_voucher_outstanding`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-011"></a>

### E-CTL-ACC-011 · Order of checks at the start of transaction validation

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Controller validation runs in a fixed order, and later steps see the changes made by earlier ones. This rule covers the opening steps.

**Conditions**

- Missing values are filled only when `_action` is set and is not `update_after_submit`.

**Steps**

1. Synchronise mapped item discounts with the header ([E-CTL-ACC-171](/kb/rules/e-ctl-acc-2/#e-ctl-acc-171)).
2. Unless the document is a return or a debit note (`is_debit_note`), refuse zero quantities ([E-CTL-ACC-089](/kb/rules/e-ctl-acc-1/#e-ctl-acc-089)).
3. For a Sales, Purchase or POS Invoice return with `update_stock`, run the zero-quantity return check ([E-CTL-ACC-088](/kb/rules/e-ctl-acc-1/#e-ctl-acc-088)).
4. Record explicitly entered zero rates ([E-CTL-ACC-049](/kb/rules/e-ctl-acc-1/#e-ctl-acc-049)).
5. If there is a pending action other than `update_after_submit`, fill missing values in validation mode.
6. Validate the price list ([E-CTL-ACC-017](/kb/rules/e-ctl-acc-1/#e-ctl-acc-017), [E-CTL-ACC-018](/kb/rules/e-ctl-acc-1/#e-ctl-acc-018)).
7. On submit, drop bundles of non-stock invoices ([E-CTL-ACC-006](/kb/rules/e-ctl-acc-1/#e-ctl-acc-006)).
8. Check supplier holds, the fiscal year and the party accounts.

**Porting notes**

- The missing-value step dispatches to the selling or buying controller override for those documents.

**Evidence** [accounts_controller.py L303–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L303-L328) `AccountsController.validate`

---

<a id="e-ctl-acc-012"></a>

### E-CTL-ACC-012 · Return, deferral, intercompany and tax preparation during validation

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

After the party account check, validation continues in this order. Sales and Purchase Invoice returns run the shared quantity and rate sign check, while other invoices of those types clear stale deferral fields and validate service dates. Then the internal-transfer checks and adjustments run, incoming rates are set, internal progress values are reset and the original outstanding is considered. Tax template checks and tax population follow, before totals.

**Conditions**

- The return and deferral branch applies only to Sales Invoice and Purchase Invoice; POS Invoice is not included by this branch.

**Steps**

1. Sales or Purchase Invoice: return sign check ([E-CTL-ACC-432](/kb/rules/e-ctl-acc-4/#e-ctl-acc-432)), else [E-CTL-ACC-036](/kb/rules/e-ctl-acc-1/#e-ctl-acc-036) and [E-CTL-ACC-037](/kb/rules/e-ctl-acc-1/#e-ctl-acc-037).
2. Intercompany reference, currency and rate checks ([E-CTL-ACC-055](/kb/rules/e-ctl-acc-1/#e-ctl-acc-055) to [E-CTL-ACC-059](/kb/rules/e-ctl-acc-1/#e-ctl-acc-059)).
3. Disable pricing rules and tax-inclusive prices on internal transfers.
4. Set incoming rates, reset internal values, check original outstanding.
5. If the type has `taxes_and_charges`, check the template is enabled and the tax accounts belong to the company ([E-CTL-ACC-081](/kb/rules/e-ctl-acc-1/#e-ctl-acc-081), [E-CTL-ACC-082](/kb/rules/e-ctl-acc-1/#e-ctl-acc-082)).
6. Populate taxes from the template ([E-CTL-ACC-077](/kb/rules/e-ctl-acc-1/#e-ctl-acc-077)).

**Evidence** [accounts_controller.py L329–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L353) `AccountsController.validate`

---

<a id="e-ctl-acc-013"></a>

### E-CTL-ACC-013 · Totals, pricing validation and negative total refusal

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

When the document type has a `currency` field, validation computes taxes and totals with advances ([E-CTL-ACC-051](/kb/rules/e-ctl-acc-1/#e-ctl-acc-051)), validates applied pricing rules if the action is `save` or `submit`, refuses a negative `base_grand_total` and then runs the return validation. The total floor is skipped for a document flagged as a return and for a Sales Order or Purchase Order whose side allows negative item rates. Return validation is [E-CTL-ACC-434](/kb/rules/e-ctl-acc-4/#e-ctl-acc-434) to [E-CTL-ACC-436](/kb/rules/e-ctl-acc-4/#e-ctl-acc-436), [E-CTL-ACC-474](/kb/rules/e-ctl-acc-4/#e-ctl-acc-474) and [E-CTL-ACC-475](/kb/rules/e-ctl-acc-4/#e-ctl-acc-475).

**Conditions**

- The document type has `currency`.
- The floor applies when the type has no `is_return` field or the document is not a return.

**Settings**

- Selling Settings `allow_negative_rates_for_items` lets a Sales Order have a negative total.
- Buying Settings `allow_negative_rates_for_items` lets a Purchase Order have a negative total.

**Refused when**

- A negative company-currency grand total outside these exceptions fails the framework minimum value check on `base_grand_total`.

**Edge cases**

- A total of exactly zero is accepted.
- Quotations, delivery notes, receipts and invoices have no setting that allows a negative total.

**Evidence** [accounts_controller.py L355–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L364) `AccountsController.validate`; [accounts_controller.py L286–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L286-L301) `AccountsController.is_negative_grand_total_allowed`; [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`

---

<a id="e-ctl-acc-014"></a>

### E-CTL-ACC-014 · Advance rows need a reference

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

After the payment schedule, party, party-specific item, currency, party account currency and return account checks, a Sales or Purchase Invoice is refused if any row of `advances` lacks `reference_type` or `reference_name`. The message lists all offending row numbers together. This check does not verify that the referenced voucher exists. When it passes, advance exchange differences are set, deferral accounts are validated and the intercompany account is set.

**Conditions**

- The document is a Sales Invoice or Purchase Invoice.

**Refused when**

- One or more advance rows are missing the reference type or name: the rows are listed and the user is told each must point to a valid Payment Entry or Journal Entry.

**Evidence** [accounts_controller.py L366–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L366-L383) `AccountsController.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-015"></a>

### E-CTL-ACC-015 · Closing steps of transaction validation

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Validation ends with paid amounts for Purchase Invoice ([E-CTL-ACC-047](/kb/rules/e-ctl-acc-1/#e-ctl-acc-047)), then the regional and e-invoicing hooks run with the company context temporarily set to the document company. Transaction-level pricing rules are applied unless the document is a Material Request or `ignore_pricing_rule` is set. Finally amounts in words are set, the letterhead is defaulted, accounting dimension ownership, party address and contact, and company address ownership are checked.

**Steps**

1. Purchase Invoice paid amount.
2. `validate_regional` and `validate_einvoice_fields` (no operation in the base; Italy replaces the first).
3. Transaction pricing rules.
4. Amounts in words and letterhead.
5. Dimension, party link and company address checks.

**Porting notes**

- The document-event hook that renders terms runs after this controller validation ([E-CTL-ACC-473](/kb/rules/e-ctl-acc-4/#e-ctl-acc-473)).

**Evidence** [accounts_controller.py L389–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L389-L404) `AccountsController.validate`; [accounts_controller.py L5551–5558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5551-L5558) `validate_regional`; [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-016"></a>

### E-CTL-ACC-016 · Company addresses must belong to the company

`validation` · trigger `validate` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation · confidence high

On sales documents `dispatch_address_name` and `company_address`, and on purchase documents `billing_address` and `shipping_address`, must each be linked to the document company when filled. The link is a Dynamic Link of the Address with `link_doctype` Company. For Purchase Order, Purchase Invoice, Sales Order and Sales Invoice with at least one item delivered by the supplier (`delivered_by_supplier`), the dispatch and shipping address are not checked.

**Conditions**

- The document type is one of the eight listed; other types are skipped.
- Empty address fields are skipped.

**Refused when**

- A filled address has no link to the company: the message names the field label and the company.

**Edge cases**

- The drop-ship exemption does not apply to Delivery Note, Quotation, Purchase Receipt or Supplier Quotation.

**Evidence** [accounts_controller.py L406–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L406-L446) `AccountsController.validate_company_linked_addresses`; [accounts_controller.py L449–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L449-L450) `AccountsController.is_drop_ship`

---

<a id="e-ctl-acc-017"></a>

### E-CTL-ACC-017 · Price list must be enabled

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

The controller checks `selling_price_list` when it is filled, otherwise `buying_price_list`, and skips an empty value. A list that is enabled and fits the transaction ([E-CTL-ACC-018](/kb/rules/e-ctl-acc-1/#e-ctl-acc-018)) passes. A return may also keep a list that fails these tests when it equals the list stored on the submitted document named in `return_against`. In every other case a disabled list, or one that no longer exists, is refused, including on internal transfers.

**Conditions**

- A price list is filled.

**Refused when**

- The price list is disabled or missing: the message names it as disabled.

**Evidence** [accounts_controller.py L452–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L452-L487) `AccountsController.validate_price_list`

---

<a id="e-ctl-acc-018"></a>

### E-CTL-ACC-018 · Price list must fit the transaction side

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

An enabled price list must be marked for `selling` when the document carries a selling price list and for `buying` when it carries only a buying price list. Internal transfers are exempt, because the inward document keeps the outward price list. A return that keeps the exact list of its submitted original is also exempt.

**Conditions**

- The list is enabled, the document is not an internal transfer and the return exemption does not apply.

**Refused when**

- A list not marked for selling is used on a selling transaction.
- A list not marked for buying is used on a buying transaction.

**Edge cases**

- A draft or cancelled original does not grant the return exemption.

**Evidence** [accounts_controller.py L452–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L452-L481) `AccountsController.validate_price_list`; [accounts_controller.py L489–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L489-L497) `AccountsController.validate_price_list`

---

<a id="e-ctl-acc-019"></a>

### E-CTL-ACC-019 · Default letterhead

`defaulting` · trigger `validate` · applies to Accounts transactions · confidence high

When the document has a `letter_head` attribute that is empty, validation fills it from the company `default_letter_head`. A chosen letterhead is never replaced.

**Evidence** [accounts_controller.py L499–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L499-L501) `AccountsController.set_default_letter_head`; [accounts_controller.py L401–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L401-L401) `AccountsController.validate`

---

<a id="e-ctl-acc-020"></a>

### E-CTL-ACC-020 · Reset billed and delivered progress on drafts

`state` · trigger `validate` · applies to Accounts transactions · confidence high

While a document is a draft, validation sets `billed_amt` and `delivered_qty` to zero on every item row that has those fields, so that copied or amended rows do not keep progress from their source. Submitted and cancelled documents are left unchanged.

**Conditions**

- The document status is draft.

**Evidence** [accounts_controller.py L503–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L503-L511) `AccountsController.init_internal_values`

---

<a id="e-ctl-acc-021"></a>

### E-CTL-ACC-021 · E-invoicing hook before cancellation

`integration` · trigger `before_cancel` · applies to Accounts transactions · confidence high

Before cancellation the controller calls the regional hook `validate_einvoice_fields` with the document. The base implementation does nothing, and no override is registered among the regional overrides of the application, so it matters only for installed localisations. The same hook also runs during validation.

**Porting notes**

- Sales Invoice defines its own before-cancel step with further checks.

**Evidence** [accounts_controller.py L513–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L513-L514) `AccountsController.before_cancel`; [accounts_controller.py L5556–5558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5556-L5558) `validate_einvoice_fields`; [hooks.py L718–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L718-L735) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-022"></a>

### E-CTL-ACC-022 · Remove unreconciliation allocation rows on delete

`state` · trigger `on_trash` · applies to Accounts transactions · confidence high

When a transaction is deleted, the controller finds Unreconcile Payment Entries rows whose `reference_doctype` and `reference_name` are this document. For each parent Unreconcile Payment it removes those rows from `allocations` and saves the parent, ignoring permissions, link validation and the block on changing submitted documents.

**Conditions**

- At least one allocation row references the deleted document.

**Porting notes**

- The India Compliance application reuses this method and the repost cleanup for one of its own documents.

**Evidence** [accounts_controller.py L516–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L516-L537) `AccountsController._remove_references_in_unreconcile`

---

<a id="e-ctl-acc-023"></a>

### E-CTL-ACC-023 · Delete unreconciliation documents of a deleted voucher

`state` · trigger `on_trash` · applies to Accounts transactions · confidence high

After the allocation rows are removed, every Unreconcile Payment whose `voucher_no` equals the deleted document name is deleted. A submitted one is cancelled first. The search filters on the name only, not on voucher type.

**Edge cases**

- A different voucher type that shares the same name would also be matched.

**Evidence** [accounts_controller.py L539–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L539-L545) `AccountsController._remove_references_in_unreconcile`

---

<a id="e-ctl-acc-024"></a>

### E-CTL-ACC-024 · Cancelled repost entries block deletion

`validation` · trigger `on_trash` · applies to Accounts transactions · confidence high

On deletion the controller looks first in Repost Payment Ledger Items and then in Repost Accounting Ledger Items for rows of this voucher type and number. Before detaching rows of one table, it refuses the deletion if any of its rows is in cancelled state (`docstatus` 2).

**Refused when**

- A cancelled repost row exists for the voucher: the message links the parent repost documents and asks to delete them first.

**Evidence** [accounts_controller.py L547–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L547-L568) `AccountsController._remove_references_in_repost_doctypes`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-ctl-acc-025"></a>

### E-CTL-ACC-025 · Detach repost rows of a deleted voucher

`state` · trigger `on_trash` · applies to Accounts transactions · confidence high

For each repost table, all rows matching the voucher type and number are grouped by parent document. Payment repost rows are removed from the parent `repost_vouchers` table and accounting repost rows from `vouchers`. Each parent is then saved, ignoring permissions, links and the block on changing submitted documents.

**Evidence** [accounts_controller.py L570–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L570-L593) `AccountsController._remove_references_in_repost_doctypes`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-026"></a>

### E-CTL-ACC-026 · Delete advance ledger rows of a deleted voucher

`posting` · trigger `on_trash` · applies to Accounts transactions · confidence high

As the last part of linked ledger deletion, Advance Payment Ledger Entry rows with this voucher type and number are deleted. If the document type is one of the registered advance payment types (the receivable list and the payable list combined; Sales Order and Purchase Order in the base application), rows that name it as the against voucher are deleted too.

**Conditions**

- Accounts Settings `delete_linked_ledger_entries` is on ([E-CTL-ACC-028](/kb/rules/e-ctl-acc-1/#e-ctl-acc-028)).

**Settings**

- Accounts Settings `delete_linked_ledger_entries` enables the deletion.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | none | none | advance ledger rows of the voucher are physically deleted | none; this is deletion, not cancellation |

**Evidence** [accounts_controller.py L595–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L602) `AccountsController._remove_advance_payment_ledger_entries`; [accounts_controller.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3624-L3625) `AccountsController.get_advance_payment_doctypes`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [accounts_controller.py L618–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L618-L641) `AccountsController.on_trash`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-ctl-acc-027"></a>

### E-CTL-ACC-027 · Deletion order and immutable ledger barrier

`validation` · trigger `on_trash` · applies to Accounts transactions · confidence high

Deleting a cancelled transaction is refused when the immutable ledger is enabled. The test runs before any cleanup. Otherwise the controller cleans repost references, then unreconciliation references, then serial and batch data, and finally linked ledger entries if configured.

**Steps**

1. Refuse if cancelled and the immutable ledger is on.
2. Repost rows ([E-CTL-ACC-024](/kb/rules/e-ctl-acc-1/#e-ctl-acc-024), [E-CTL-ACC-025](/kb/rules/e-ctl-acc-1/#e-ctl-acc-025)).
3. Unreconciliation records ([E-CTL-ACC-022](/kb/rules/e-ctl-acc-1/#e-ctl-acc-022), [E-CTL-ACC-023](/kb/rules/e-ctl-acc-1/#e-ctl-acc-023)).
4. Bundles and batches ([E-CTL-ACC-029](/kb/rules/e-ctl-acc-1/#e-ctl-acc-029)).
5. Ledger entries ([E-CTL-ACC-028](/kb/rules/e-ctl-acc-1/#e-ctl-acc-028), [E-CTL-ACC-026](/kb/rules/e-ctl-acc-1/#e-ctl-acc-026)).

**Settings**

- Accounts Settings `enable_immutable_ledger` blocks deletion of cancelled transactions.

**Refused when**

- The document is cancelled and the immutable ledger is enabled: the user is told cancelled transactions cannot be deleted.

**Edge cases**

- Drafts are never blocked by this test.

**Porting notes**

- For Sales Invoice and Payment Entry a regional deletion permission hook is also wired on the same event.

**Evidence** [accounts_controller.py L604–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L615) `AccountsController.on_trash`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [hooks.py L429–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L540) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-028"></a>

### E-CTL-ACC-028 · Physically delete linked ledger entries

`posting` · trigger `on_trash` · applies to Accounts transactions · confidence high

Only when Accounts Settings `delete_linked_ledger_entries` is on, deletion of a transaction removes its ledger records. First, for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, system-generated Exchange Gain Or Loss journals in cancelled state that reference the voucher are deleted. Then Payment Ledger Entry rows with this voucher type and number are deleted, together with rows that name it as against voucher and are flagged `delinked`. Then GL Entry and Stock Ledger Entry rows of the voucher are deleted, followed by the advance ledger rows ([E-CTL-ACC-026](/kb/rules/e-ctl-acc-1/#e-ctl-acc-026)).

**Conditions**

- Accounts Settings `delete_linked_ledger_entries` is on; otherwise no ledger row is touched.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` enables the deletion.

**Edge cases**

- Rows that point at the voucher as against voucher but are not delinked are kept.

**Porting notes**

- The against-voucher predicate is built as a combined condition compared with 1; it amounts to requiring both against fields to match and `delinked` to be set.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | none | none | rows of the voucher are physically deleted | none; deletion is distinct from cancellation |
| stock | none | none | rows of the voucher are physically deleted | none |
| payment | none | none | rows of the voucher and delinked rows against it are physically deleted | none |

**Evidence** [accounts_controller.py L618–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L618-L641) `AccountsController.on_trash`; [utils.py L897–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L945) `delete_exchange_gain_loss_journal`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-029"></a>

### E-CTL-ACC-029 · Remove bundles and batches created by a voucher

`state` · trigger `on_trash; validate on submit of a non-stock invoice` · applies to Accounts transactions · confidence high

The cleanup requests normal deletion of every Serial and Batch Bundle of this voucher type and number that is not submitted, and then of every Batch whose reference is this document, with no filter on the batch status. Normal deletion applies permission and link checks. Deleting a bundle first refuses, unless the bundle is marked cancelled or the voucher is a POS Invoice, when the voucher is submitted and the referenced detail row exists; it then detaches the bundle from voucher rows and batches.

**Refused when**

- A bundle tied to an existing row of a submitted voucher cannot be deleted: the user is told to cancel the voucher first.

**Edge cases**

- On submission of a non-stock invoice the document is still a draft in the database, so this block does not normally apply.

**Evidence** [accounts_controller.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L643-L656) `AccountsController.remove_serial_and_batch_bundle`; [accounts_controller.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L199-L208) `AccountsController.remove_bundle_for_non_stock_invoices`; [accounts_controller.py L615–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L615-L615) `AccountsController.on_trash`; [serial_and_batch_bundle.py L2371–2415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2371-L2415) `SerialandBatchBundle.validate_voucher_no_docstatus`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-030"></a>

### E-CTL-ACC-030 · Accounting dimensions must belong to the company

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For Project, Cost Center and every Accounting Dimension whose document type has a `company` field, validation reads the field named after the dimension on the header and on every child row. A filled value whose own company is set and differs from the document company is refused.

**Conditions**

- A value is filled and the dimension record has a company.

**Refused when**

- A dimension value belongs to another company: the message names the dimension, the value and the document company.

**Edge cases**

- Dimension records without a company are accepted.

**Porting notes**

- Journal Entry and Stock Entry also call this check.

**Evidence** [accounts_controller.py L658–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L658-L673) `AccountsController.validate_company_in_accounting_dimension`; [accounts_controller.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L675-L689) `AccountsController.validate_company`; [journal_entry.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L163-L163) `JournalEntry.validate`

---

<a id="e-ctl-acc-031"></a>

### E-CTL-ACC-031 · Party addresses must belong to the party

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

The party type is Customer for Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice, Supplier for Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice, and otherwise follows which of the `customer` or `supplier` fields the type has; the party is the value of that field. For a Customer `customer_address` and `shipping_address_name` are checked, and for a Supplier only `supplier_address`. Each filled address must have a Dynamic Link to the party.

**Conditions**

- Both party type and party are found.

**Refused when**

- The billing address is not linked to the party.
- The billing address passes or is empty and the shipping address is not linked to the party.

**Edge cases**

- A document with no value in the `customer` or `supplier` field, such as a Quotation that stores its party in `party_name`, is not checked.

**Evidence** [accounts_controller.py L691–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L691-L705) `AccountsController.validate_party_address_and_contact`; [accounts_controller.py L709–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L709-L719) `AccountsController.validate_party_address`; [accounts_controller.py L2972–2994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2994) `AccountsController.get_party`; [quotation.json L175–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L175-L180) `<module>`

---

<a id="e-ctl-acc-032"></a>

### E-CTL-ACC-032 · Contact person must belong to the party

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

When a party was found and `contact_person` is filled, the contact must have a Dynamic Link to that party. An empty contact is skipped.

**Conditions**

- Party type and party are found ([E-CTL-ACC-031](/kb/rules/e-ctl-acc-1/#e-ctl-acc-031)).

**Refused when**

- The contact person is not linked to the party.

**Evidence** [accounts_controller.py L691–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L691-L695) `AccountsController.validate_party_address_and_contact`; [accounts_controller.py L707–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L707-L707) `AccountsController.validate_party_address_and_contact`; [accounts_controller.py L721–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L721-L729) `AccountsController.validate_party_contact`

---

<a id="e-ctl-acc-033"></a>

### E-CTL-ACC-033 · Return invoice keeps the original party account

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

A Sales Invoice return against an invoice must use the same `debit_to` account as the original, and a Purchase Invoice return the same `credit_to` account.

**Conditions**

- `is_return` and `return_against` are set.

**Refused when**

- The party account differs from the original: the message names the required account and the original invoice.

**Evidence** [accounts_controller.py L731–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L731-L744) `AccountsController.validate_return_against_account`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-034"></a>

### E-CTL-ACC-034 · Default deferred income or expense account

`defaulting` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

For every item with `enable_deferred_revenue` or `enable_deferred_expense`, a Sales Invoice needs `deferred_revenue_account` and a Purchase Invoice needs `deferred_expense_account`. An empty account is filled from the company field of the same name with the prefix `default_`. A filled account is kept.

**Conditions**

- The item has a deferral flag set.

**Refused when**

- Neither the row nor the company supplies the account: the message names the row and asks for one of the two.

**Evidence** [accounts_controller.py L746–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L746-L765) `AccountsController.validate_deferred_income_expense_account`

---

<a id="e-ctl-acc-035"></a>

### E-CTL-ACC-035 · Repeat period dates must be ordered

`validation` · trigger `validate (selling and buying controllers)` · applies to Accounts transactions · confidence high

When both `from_date` and `to_date` are filled, `from_date` must not be later than `to_date`. This check is called by the selling and buying controller validation, not by the base controller.

**Refused when**

- The end of the period is before its start.

**Edge cases**

- Equal dates are accepted; a single filled date is not checked.

**Evidence** [accounts_controller.py L767–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L767-L769) `AccountsController.validate_auto_repeat_subscription_dates`; [selling_controller.py L79–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L79-L79) `SellingController.validate`; [buying_controller.py L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L75-L75) `BuyingController.validate`

---

<a id="e-ctl-acc-036"></a>

### E-CTL-ACC-036 · Clear deferral fields on non-deferred items

`state` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

On a Sales or Purchase Invoice that is not a return, every item with neither deferral flag has `service_start_date`, `service_end_date` and `service_stop_date` emptied, together with `deferred_revenue_account` on sales or `deferred_expense_account` on purchases.

**Conditions**

- The invoice is not a return.

**Edge cases**

- Returns keep whatever deferral data they carry.

**Evidence** [accounts_controller.py L329–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L334) `AccountsController.validate`; [accounts_controller.py L771–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L771-L786) `AccountsController.clear_stale_deferred_fields`

---

<a id="e-ctl-acc-037"></a>

### E-CTL-ACC-037 · Service period checks for deferred items

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

On a non-return Sales or Purchase Invoice, every deferred item needs both service dates, a start not later than the end, and an end not earlier than the invoice `posting_date`. Only the first failing test of the first failing row is reported.

**Conditions**

- The item has `enable_deferred_revenue` or `enable_deferred_expense`.

**Refused when**

- A service start or end date is missing.
- The service start date is later than the end date.
- The service end date is before the posting date.

**Evidence** [accounts_controller.py L329–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L334) `AccountsController.validate`; [accounts_controller.py L788–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L788-L806) `AccountsController.validate_deferred_start_and_end_date`

---

<a id="e-ctl-acc-038"></a>

### E-CTL-ACC-038 · Invoices without a payment schedule

`state` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

`payment_terms_template` and `payment_schedule` are emptied for a return, a Purchase Invoice with `is_paid`, a Sales Invoice with `is_pos`, or a document with `is_opening` equal to Yes. A return then leaves the schedule routine at once; the other three cases continue with [E-CTL-ACC-039](/kb/rules/e-ctl-acc-1/#e-ctl-acc-039).

**Edge cases**

- For paid, point-of-sale and opening invoices the schedule is rebuilt afterwards by the later steps.

**Evidence** [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`

---

<a id="e-ctl-acc-039"></a>

### E-CTL-ACC-039 · Schedule processing order for invoices

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

For a non-return invoice the controller validates the schedule dates, then builds the schedule, then sets the due date. Unless `ignore_default_payment_terms_template` is set, it validates the schedule amounts and the due date. Advance entries are checked in all cases.

**Conditions**

- The invoice is not a return.

**Steps**

1. Validate schedule dates ([E-CTL-ACC-156](/kb/rules/e-ctl-acc-2/#e-ctl-acc-156)).
2. Build the schedule ([E-CTL-ACC-146](/kb/rules/e-ctl-acc-2/#e-ctl-acc-146)).
3. Set the due date ([E-CTL-ACC-155](/kb/rules/e-ctl-acc-2/#e-ctl-acc-155)).
4. Unless ignored, validate amounts ([E-CTL-ACC-157](/kb/rules/e-ctl-acc-2/#e-ctl-acc-157)) and the due date ([E-CTL-ACC-062](/kb/rules/e-ctl-acc-1/#e-ctl-acc-062)).
5. Check advance entries ([E-CTL-ACC-101](/kb/rules/e-ctl-acc-1/#e-ctl-acc-101)).

**Evidence** [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`

---

<a id="e-ctl-acc-040"></a>

### E-CTL-ACC-040 · Schedule processing for quotations and orders

`validation` · trigger `validate` · applies to Quotation, Sales Order, Purchase Order · confidence high

For quotations and orders the controller builds the payment schedule first, then validates its dates and then its amounts.

**Steps**

1. Build the schedule.
2. Validate dates.
3. Validate amounts.

**Evidence** [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`

---

<a id="e-ctl-acc-041"></a>

### E-CTL-ACC-041 · Which documents get schedule processing

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Sales Invoice and Purchase Invoice use the invoice schedule routine ([E-CTL-ACC-038](/kb/rules/e-ctl-acc-1/#e-ctl-acc-038), [E-CTL-ACC-039](/kb/rules/e-ctl-acc-1/#e-ctl-acc-039)). Quotation, Purchase Order and Sales Order use the other routine ([E-CTL-ACC-040](/kb/rules/e-ctl-acc-1/#e-ctl-acc-040)). All other documents skip payment schedule processing during validation.

**Evidence** [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`

---

<a id="e-ctl-acc-042"></a>

### E-CTL-ACC-042 · Shift item service dates on a repeated invoice

`calculation` · trigger `on_recurring` · applies to Sales Invoice, Purchase Invoice · confidence high

When a repeated document and its reference both have `from_date` and `to_date`, each item service date of the reference is moved into the new period, pairing items strictly by position. A date equal to the reference period end becomes the new period end. For frequencies Daily, Weekly and Fortnightly, and any other frequency not in `month_map`, the date moves by the number of days between the two period starts. For Monthly, Quarterly, Half-yearly and Yearly it moves by the whole calendar months between the starts: a month-end date stays a month end, and a date that lay before the reference period end is capped at the new period end. Only dates filled on the reference item are written. If the resulting service end is then before the start, the end is set to the day after the new period end.

**Conditions**

- Both documents have both period dates.
- Reached from the Sales Invoice and Purchase Invoice recurrence hooks ([E-CTL-ACC-429](/kb/rules/e-ctl-acc-4/#e-ctl-acc-429)).

**Steps**

1. Skip unless all four period dates exist.
2. Compute the month and day offsets between the period starts.
3. Shift start and end of each paired item.
4. Repair an inverted pair.

**Edge cases**

- Different item counts in the two documents raise an error from the strict pairing.
- Dates after the reference period end are not capped.

**Formula**

months = (new year − reference year) × 12 + new month − reference month; days = new from_date − reference from_date.

**Evidence** [accounts_controller.py L840–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L840-L856) `AccountsController.shift_service_dates`; [accounts_controller.py L858–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L858-L872) `AccountsController.shift_service_dates.shift`; [accounts_controller.py L874–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L874-L886) `AccountsController.shift_service_dates`; [auto_repeat.py L31–32](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L31-L32) `<module>`; [sales_invoice.py L2642–2649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2642-L2649) `SalesInvoice.on_recurring`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-044"></a>

### E-CTL-ACC-044 · Grouping and discount presentation before printing

`state` · trigger `before_print` · applies to Purchase Order, Sales Order, Sales Invoice, Purchase Invoice, Supplier Quotation, Purchase Receipt, Delivery Note, Quotation · confidence high

Before printing one of these eight document types, the items are grouped when `group_same_items` is set ([E-CTL-ACC-145](/kb/rules/e-ctl-acc-2/#e-ctl-acc-145)). If `discount_amount` is non-zero and the document has a `taxes` attribute with no rows, the discount field is made printable and the amount is negated for display. In every other case the discount field is hidden from print.

**Conditions**

- The document type is one of the listed eight.

**Edge cases**

- A document with tax rows never prints the header discount field through this step.

**Porting notes**

- The changes to the amount, the items and the field metadata are made in memory for printing and must not be saved.

**Evidence** [accounts_controller.py L892–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L892-L910) `AccountsController.before_print`

---

<a id="e-ctl-acc-045"></a>

### E-CTL-ACC-045 · Render terms from the selected template

`defaulting` · trigger `called-by:set_terms (validate), before_print, onload` · applies to Accounts transactions · confidence high

Terms are rendered only when `tc_name` is set and `terms` is empty. The template is rendered with the document data; this requires read permission on the template, a template that is not disabled and applies to the selling or buying side of the document, and it returns nothing for a template without text. A template error or a type error during rendering is either refused (the default) or, when the caller asks not to raise, shown as an orange alert with the terms left empty.

**Conditions**

- `tc_name` is set and `terms` is empty.

**Refused when**

- Rendering fails with a template or type error and raising is enabled: the message names the template and the cause.
- The template is disabled or not applicable to this side: refused by the template validator.
- The template text contains a double-underscore attribute access: refused as illegal.

**Evidence** [accounts_controller.py L915–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L935) `AccountsController.set_missing_terms`; [terms_and_conditions.py L45–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L45-L60) `get_terms_and_conditions`; [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-046"></a>

### E-CTL-ACC-046 · Rendering terms for display never blocks

`permission` · trigger `onload; before_print` · applies to Accounts transactions · confidence high

When terms are filled for display (loading or printing a draft), template and type errors become alerts instead of refusals. If rendering raises a permission error, the messages added during the attempt are removed and an alert says the template could not be rendered because of missing permissions. Printing only attempts this for drafts.

**Conditions**

- At print time the document is a draft.

**Edge cases**

- Other error types, such as the disabled-template refusal, are not caught here.

**Evidence** [accounts_controller.py L937–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L937-L950) `AccountsController.set_missing_terms_for_display`; [accounts_controller.py L888–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L888-L890) `AccountsController.before_print`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-047"></a>

### E-CTL-ACC-047 · Paid amount of a paid Purchase Invoice

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

During Purchase Invoice validation, when the document has `is_pos` or `is_paid`, a truthy flag requires `cash_bank_account`. A return whose `grand_total` is greater than `paid_amount` has `paid_amount` set to the grand total rounded at its precision. Otherwise a zero `paid_amount` with non-zero `outstanding_amount` pays the whole outstanding ([E-CTL-ACC-048](/kb/rules/e-ctl-acc-1/#e-ctl-acc-048)). `base_paid_amount` is then `paid_amount` times `conversion_rate`, rounded. When neither flag is truthy, both paid amounts are set to zero.

**Conditions**

- The base controller calls this only for Purchase Invoice.

**Refused when**

- The invoice is marked paid without a cash or bank account: it is refused and told that no payment can be made without one.

**Edge cases**

- For returns the totals are negative, so a `grand_total` greater than `paid_amount` means more was recorded as paid back than the return is worth.
- A manually entered non-zero payment is kept as is.

**Formula**

base_paid_amount = round(paid_amount × conversion_rate, base_paid_amount precision).

**Evidence** [accounts_controller.py L952–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L952-L976) `AccountsController.calculate_paid_amount`; [accounts_controller.py L390–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L390-L391) `AccountsController.validate`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-048"></a>

### E-CTL-ACC-048 · Pay the whole outstanding of a paid Purchase Invoice

`calculation` · trigger `called-by:AccountsController.calculate_paid_amount` · applies to Purchase Invoice · confidence high

`outstanding_amount` is in the party account currency and `paid_amount` in the invoice currency. When they match, `paid_amount` is the outstanding rounded at paid precision. Otherwise it is the outstanding divided by `conversion_rate`, then rounded. The amount actually paid in party currency (the payment, or the payment times the rate rounded at base precision) is subtracted from `outstanding_amount`, which is rounded at its precision. This runs only for a flagged (`is_paid` or `is_pos`) Purchase Invoice whose `paid_amount` is zero and `outstanding_amount` non-zero, and that is not a return with `grand_total` above `paid_amount` ([E-CTL-ACC-047](/kb/rules/e-ctl-acc-1/#e-ctl-acc-047)).

**Conditions**

- This runs only for a flagged (`is_paid` or `is_pos`) Purchase Invoice whose `paid_amount` is zero and `outstanding_amount` non-zero, and that is not a return with `grand_total` above `paid_amount` ([E-CTL-ACC-047](/kb/rules/e-ctl-acc-1/#e-ctl-acc-047)).

**Edge cases**

- Currency rounding can leave a small non-zero outstanding.

**Porting notes**

- Dividing assumes a non-zero conversion rate.

**Formula**

paid_amount = round(outstanding / conversion_rate when currencies differ). outstanding_amount = round(outstanding − paid in party currency).

**Evidence** [accounts_controller.py L978–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L978-L995) `AccountsController.set_default_paid_amount`; [accounts_controller.py L952–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L952-L956) `AccountsController.calculate_paid_amount`; [accounts_controller.py L964–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L964-L969) `AccountsController.calculate_paid_amount`

---

<a id="e-ctl-acc-049"></a>

### E-CTL-ACC-049 · Remember a deliberately entered zero rate

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Before missing values are filled, each item row is flagged `keep_zero_rate` when its `rate` was supplied (not empty), was not filled in as left out earlier (`rate_left_out`), is zero, and `discount_percentage`, `discount_amount` and `margin_rate_or_amount` are all zero. Otherwise the flag is false. During item value calculation a zero rate with this flag is not replaced by the calculated list-based rate, unless pricing rules apply.

**Conditions**

- The row rate is supplied and zero without discount or margin.

**Evidence** [accounts_controller.py L997–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L997-L1008) `AccountsController.flag_zero_rates_entered`; [taxes_and_totals.py L242–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L242-L246) `calculate_taxes_and_totals.calculate_item_rate`; [accounts_controller.py L1403–1404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1403-L1404) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-050"></a>

### E-CTL-ACC-050 · Today as date during automated tests

`defaulting` · trigger `validate` · applies to Accounts transactions · confidence high

The base missing-value step does something only when the framework runs tests: it takes `posting_date` and then `transaction_date`, and sets today on the first of those fields that exists and is empty. In normal operation the base step changes nothing; selling and buying controllers override it with their own defaulting.

**Conditions**

- `frappe.in_test` is true.

**Evidence** [accounts_controller.py L1010–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1010-L1015) `AccountsController.set_missing_values`

---

<a id="e-ctl-acc-051"></a>

### E-CTL-ACC-051 · Totals with automatic advance allocation

`automation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, other transactions for plain totals · confidence high

Automatic allocation applies only to a Sales Invoice without `is_pos`, or a Purchase Invoice without `is_paid`, that has `allocate_advances_automatically` on. All other cases compute taxes and totals once with the existing advance rows. When it applies, the advance rows are emptied, totals computed, advances allocated again ([E-CTL-ACC-095](/kb/rules/e-ctl-acc-1/#e-ctl-acc-095)) and, if any row was added, totals computed a second time. Allocation adds nothing for a return, and fetches only advances already tied to the invoice orders when `only_include_allocated_payments` is on. Each row takes the smaller of its open amount and what is still unallocated of the total less write-off.

**Conditions**

- Runs from validation for documents with a `currency` field.

**Steps**

1. Empty `advances`.
2. Compute totals.
3. Allocate.
4. Recompute if rows exist.

**Settings**

- Document fields `allocate_advances_automatically` and `only_include_allocated_payments`.

**Edge cases**

- Manual advance rows of a previous save are discarded when automatic allocation applies.
- Rows with a zero allocation still trigger the second calculation.

**Formula**

amount to allocate = (rounded total or grand total) − write-off, in company currency when the party account currency is the company currency, else in document currency.

**Evidence** [accounts_controller.py L1017–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1017-L1034) `AccountsController.calculate_taxes_and_totals_with_advances`; [accounts_controller.py L1923–1945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1945) `AccountsController._set_advances`; [accounts_controller.py L1956–1963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1956-L1963) `AccountsController.get_amount_to_allocate`; [accounts_controller.py L355–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L356) `AccountsController.validate`; [accounts_controller.py L1029–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1029-L1034) `AccountsController.should_allocate_advances`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-052"></a>

### E-CTL-ACC-052 · Totals followed by sales commission

`automation` · trigger `called-by:AccountsController.calculate_taxes_and_totals_with_advances` · applies to Accounts transactions · confidence high

The controller totals step runs the tax and totals calculator on the document. Only for Sales Order, Delivery Note, Sales Invoice and POS Invoice it then calculates commission and afterwards sales team contribution.

**Conditions**

- Commission and contribution apply only to the four listed types.

**Evidence** [accounts_controller.py L1036–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1036-L1048) `AccountsController.calculate_taxes_and_totals`

---

<a id="e-ctl-acc-054"></a>

### E-CTL-ACC-054 · Item account must differ from the party account

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

No item of a Sales Invoice may have `income_account` equal to the header `debit_to`, and no item of a Purchase Invoice may have `expense_account` equal to `credit_to`. Other documents skip the check.

**Refused when**

- An item account equals the party account: the message names the row and both accounts.

**Edge cases**

- Two empty values also count as equal at this point.

**Evidence** [accounts_controller.py L1075–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1075-L1096) `AccountsController.validate_party_accounts`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-055"></a>

### E-CTL-ACC-055 · Internal purchase needs an intercompany source

`validation` · trigger `validate` · applies to Purchase Invoice, Purchase Receipt · confidence high

A non-return Purchase Invoice or Purchase Receipt that is an internal transfer must have at least one of `inter_company_reference`, `inter_company_invoice_reference` or `inter_company_order_reference`. An internal transfer here means `is_internal_supplier` is set and `represents_company` equals the document company.

**Conditions**

- Not a return.
- Internal supplier representing the same company.

**Refused when**

- None of the three references is filled: the user is told to create the purchase from the internal sale or delivery document.

**Edge cases**

- An internal supplier that represents a different company is not checked.

**Evidence** [accounts_controller.py L1098–1113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1098-L1113) `AccountsController.validate_inter_company_reference`; [accounts_controller.py L3440–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3440-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-ctl-acc-056"></a>

### E-CTL-ACC-056 · Internal purchase rows need their source rows

`validation` · trigger `validate` · applies to Purchase Invoice, Purchase Receipt · confidence high

After the header reference check of [E-CTL-ACC-055](/kb/rules/e-ctl-acc-1/#e-ctl-acc-055), every item of an internal-transfer Purchase Receipt must have `delivery_note_item` and every item of an internal-transfer Purchase Invoice must have `sales_invoice_item`. A filled `delivery_note_packed_item` satisfies either requirement.

**Conditions**

- Same scope as [E-CTL-ACC-055](/kb/rules/e-ctl-acc-1/#e-ctl-acc-055): non-return, internal supplier representing the document company.

**Refused when**

- A row has neither link: the message names the first such row and the required field.

**Evidence** [accounts_controller.py L1098–1105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1098-L1105) `AccountsController.validate_inter_company_reference`; [accounts_controller.py L1115–1122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1115-L1122) `AccountsController.validate_inter_company_reference`; [accounts_controller.py L3440–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3440-L3450) `AccountsController.is_internal_transfer`; [purchase_receipt_item.json L914–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L914-L914) `<module>`; [purchase_invoice_item.json L850–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L850-L850) `<module>`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-057"></a>

### E-CTL-ACC-057 · Currency must match the intercompany counterpart

`validation` · trigger `validate` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · confidence high

Each of these documents names a counterpart: invoices through `inter_company_invoice_reference` (sales to purchase and the reverse), orders through `inter_company_order_reference`, and Delivery Note and Purchase Receipt through `inter_company_reference`. When the reference is filled and the counterpart has a currency, the document currency must equal it.

**Conditions**

- The document type is listed and its reference is filled.

**Refused when**

- The currencies differ: the message names the required currency and the counterpart document.

**Edge cases**

- A counterpart without a currency value is not compared.

**Evidence** [accounts_controller.py L1124–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1124-L1139) `AccountsController.validate_inter_company_currency`; [accounts_controller.py L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L123-L130) `<module>`

---

<a id="e-ctl-acc-058"></a>

### E-CTL-ACC-058 · When internal transaction rates are compared

`validation` · trigger `validate` · applies to Sales Order, Sales Invoice, Purchase Order, Purchase Invoice · confidence high

The comparison runs only when Accounts Settings `maintain_same_internal_transaction_rate` is on and the order or invoice has `is_internal_customer` or `is_internal_supplier`. An order is compared with the opposite order type when `inter_company_order_reference` is filled, using the row links `sales_order` and `sales_order_item` or `purchase_order` and `purchase_order_item`. An invoice is compared with the opposite invoice type when `inter_company_invoice_reference` is filled, using `sales_invoice_item` or `purchase_invoice_item`.

**Conditions**

- Setting on, internal party, and the matching header reference filled.

**Settings**

- Accounts Settings `maintain_same_internal_transaction_rate`.

**Edge cases**

- This scope does not test which company the internal party represents.

**Evidence** [accounts_controller.py L1141–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1141-L1150) `AccountsController.validate_internal_transaction`; [accounts_controller.py L1152–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1152-L1171) `AccountsController.validate_internal_transaction_based_on_voucher_type`

---

<a id="e-ctl-acc-059"></a>

### E-CTL-ACC-059 · Rate mismatch with the intercompany counterpart

`permission` · trigger `validate` · applies to Sales Order, Sales Invoice, Purchase Order, Purchase Invoice · confidence high

This comparison runs only when the gate of [E-CTL-ACC-058](/kb/rules/e-ctl-acc-1/#e-ctl-acc-058) is met (Accounts Settings `maintain_same_internal_transaction_rate` on, an internal customer or supplier, and the matching inter-company header reference filled). For each row with a link to a counterpart row, the counterpart `rate` is loaded. A row mismatches when the absolute difference of the two rates, rounded at the row rate precision, is at least 0.01. If the configured action is not Stop, each mismatch only shows an orange warning. If it is Stop, a user who holds the override role passes silently; for other users the mismatches of all rows are collected and refused together.

**Conditions**

- The gate of [E-CTL-ACC-058](/kb/rules/e-ctl-acc-1/#e-ctl-acc-058) is met.
- The row has the link field and the counterpart row exists.

**Settings**

- Accounts Settings `maintain_same_internal_transaction_rate` off: no comparison is made.
- Accounts Settings `maintain_same_rate_action` selects Stop or warn.
- Accounts Settings `role_to_override_stop_action` is the role that may bypass Stop.

**Refused when**

- Stop applies and the user lacks the override role: each message gives row, counterpart document and both rates.

**Edge cases**

- Messages on invoices quote the header `inter_company_invoice_reference`; on orders they quote the row order link.
- Rows without a link are not compared.

**Formula**

mismatch when |round(rate − counterpart rate, rate precision)| ≥ 0.01.

**Evidence** [accounts_controller.py L1173–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1173-L1224) `AccountsController.validate_line_items`; [transaction_base.py L229–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L229-L237) `TransactionBase.get_reference_details`; [accounts_controller.py L1141–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1141-L1150) `AccountsController.validate_internal_transaction`; [accounts_controller.py L1152–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1152-L1171) `AccountsController.validate_internal_transaction_based_on_voucher_type`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-060"></a>

### E-CTL-ACC-060 · Pricing rules off for internal transfers

`state` · trigger `validate` · applies to Accounts transactions · confidence high

On an internal transfer ([E-CTL-ACC-160](/kb/rules/e-ctl-acc-2/#e-ctl-acc-160)) with `ignore_pricing_rule` not yet set, validation sets it and shows an alert that pricing rules were disabled.

**Conditions**

- Internal transfer and the flag is off.

**Evidence** [accounts_controller.py L1226–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1226-L1232) `AccountsController.disable_pricing_rule_on_internal_transfer`

---

<a id="e-ctl-acc-061"></a>

### E-CTL-ACC-061 · No tax-inclusive prices on internal transfers

`state` · trigger `validate` · applies to Accounts transactions · confidence high

On an internal transfer every tax row with `included_in_print_rate` set is switched to exclusive. One alert is shown if at least one row changed.

**Conditions**

- The document is an internal transfer.

**Evidence** [accounts_controller.py L1234–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1234-L1248) `AccountsController.disable_tax_included_prices_for_internal_transfer`

---

<a id="e-ctl-acc-062"></a>

### E-CTL-ACC-062 · Due date check of an invoice

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

The check is skipped for point-of-sale documents and non-invoices. The base date is `posting_date` for a Sales Invoice and `bill_date`, or else `posting_date`, for a Purchase Invoice. During data import a `due_date` earlier than the base date is moved to the base date and nothing more is checked. Otherwise the due date is validated against the base date and the payment terms template ([E-CTL-ACC-396](/kb/rules/e-ctl-acc-4/#e-ctl-acc-396)).

**Conditions**

- Not `is_pos`, and the document is a Sales or Purchase Invoice.
- Called only for non-return invoices that do not ignore the default terms template ([E-CTL-ACC-039](/kb/rules/e-ctl-acc-1/#e-ctl-acc-039)).

**Evidence** [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`

---

<a id="e-ctl-acc-063"></a>

### E-CTL-ACC-063 · Price list currency and its exchange rate

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

For a document type with a `currency` field, the price list field is `selling_price_list` when the caller passes selling (any letter case) and `buying_price_list` otherwise. If it is filled, `price_list_currency` is read from the list. When that equals the company currency, `plc_conversion_rate` is 1. When it differs from both the company currency and the document currency, the rate to company currency is fetched only if the current rate is empty or a previously known list currency has changed. The rate date is `posting_date` when the type has that field, otherwise `transaction_date`, and the rate is asked for the buying or selling side.

**Conditions**

- The type has `currency` and the price list field is filled.

**Edge cases**

- A rate entered by the user is kept while the list currency is unchanged.
- When list and document currency agree, the list rate is copied from the document rate afterwards ([E-CTL-ACC-064](/kb/rules/e-ctl-acc-1/#e-ctl-acc-064)).

**Porting notes**

- Called by the selling controller and the buying controller while missing values are set.

**Evidence** [accounts_controller.py L1275–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1275-L1306) `AccountsController.set_price_list_currency`; [selling_controller.py L224–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L224-L224) `SellingController.set_price_list_and_item_details`; [buying_controller.py L505–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L505-L505) `BuyingController.set_rate_for_standalone_debit_note`; [buying_controller.py L573–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L573-L573) `BuyingController.set_missing_values`

---

<a id="e-ctl-acc-064"></a>

### E-CTL-ACC-064 · Document currency and exchange rate defaults

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

For a document type with `currency`: an empty currency takes the price list currency and its rate. A currency equal to the company currency forces `conversion_rate` to 1. Another currency with an empty rate fetches the rate to company currency for the selected date and side; an existing rate is kept. Finally, when list and document currency are equal, `plc_conversion_rate` is set to `conversion_rate`.

**Edge cases**

- The exchange lookup returns a stored rate, else the inverse of an opposite-direction record, else zero when the exchange service is disabled, so the rate can stay zero and be refused later.

**Formula**

When price_list_currency = currency: plc_conversion_rate = conversion_rate.

**Evidence** [accounts_controller.py L1275–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1275-L1288) `AccountsController.set_price_list_currency`; [accounts_controller.py L1308–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1308-L1320) `AccountsController.set_price_list_currency`; [utils.py L109–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L109-L137) `get_exchange_rate`

---

<a id="e-ctl-acc-065"></a>

### E-CTL-ACC-065 · Refresh exchange rates on a repeated document

`defaulting` · trigger `on_recurring` · applies to Accounts transactions · confidence high

When Auto Repeat creates a document, before inserting it, the recurrence hook refreshes rates for types with `conversion_rate`. For `currency` with `conversion_rate` and for `price_list_currency` with `plc_conversion_rate`, a filled currency other than the company currency gets a fresh rate for `posting_date`, or else `transaction_date`. The buying side is used when the type has `buying_price_list`, otherwise selling.

**Refused when**

- No rate is found (empty or zero): creating the repeated document fails and the user is asked to create a Currency Exchange record for the pair and date.

**Edge cases**

- An empty or company currency leaves the copied rate unchanged.

**Evidence** [accounts_controller.py L1322–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1322-L1323) `AccountsController.on_recurring`; [accounts_controller.py L1325–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1325-L1348) `AccountsController.refresh_exchange_rates`; [auto_repeat.py L327–328](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L327-L328) `AutoRepeat.update_doc`

---

<a id="e-ctl-acc-066"></a>

### E-CTL-ACC-066 · Context built for each item lookup

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence medium

For a document that has an `items` collection, the system builds a parent context from every valid database column of the document. For a Quotation, Sales Order, Delivery Note or Sales Invoice it adds `document_type` as the document type followed by the word Item, and for a Quotation whose `quotation_to` is Customer with a `party_name` it sets `customer` to that party name. The applied pricing rule table `pricing_rules` is emptied before the rows are processed. For each row with an `item_code`, a copy of the parent context is overlaid with all row values and then with the document type, document name, child type, child row name and `ignore_pricing_rule` (0 when the document has no such attribute), so these last values override row values of the same name. An empty `transaction_date` is taken from `posting_date`, a truthy `is_subcontracted` of the document is copied, and item details are fetched with the caller validation flag and warehouse overwriting switched off.

**Conditions**

- The document has an `items` collection.
- The row has an `item_code`; rows without one follow [E-CTL-ACC-071](/kb/rules/e-ctl-acc-1/#e-ctl-acc-071).

**Open questions**

- Which defaults does the external item lookup return for each context?

**Evidence** [accounts_controller.py L1350–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1350-L1402) `AccountsController.set_missing_item_details`; [selling_controller.py L223–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L223-L225) `SellingController.set_price_list_and_item_details`; [buying_controller.py L594–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L594-L594) `BuyingController.set_missing_values`

---

<a id="e-ctl-acc-067"></a>

### E-CTL-ACC-067 · Which looked-up values overwrite a row

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

Each value returned by the lookup is considered only when the row type has a field of that name and the value is not null. It is written when the row field is null, or when the field is one of `item_group`, `brand`, `stock_uom`, `is_fixed_asset`, `pricing_rules`, `weight_per_unit`, `weight_uom`, `total_weight` or `valuation_rate`, which are always refreshed, or when it is `serial_no` or `batch_no` and the row has `use_serial_batch_fields` set. Any other value already on the row is kept, except for the cases in [E-CTL-ACC-068](/kb/rules/e-ctl-acc-1/#e-ctl-acc-068), [E-CTL-ACC-069](/kb/rules/e-ctl-acc-1/#e-ctl-acc-069) and [E-CTL-ACC-478](/kb/rules/e-ctl-acc-4/#e-ctl-acc-478).

**Conditions**

- The row has an `item_code`.
- The row type has the field and the returned value is not null.

**Evidence** [accounts_controller.py L1405–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1405-L1415) `AccountsController.set_missing_item_details`; [accounts_controller.py L110–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L110-L120) `<module>`; [accounts_controller.py L1375–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1375-L1375) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-068"></a>

### E-CTL-ACC-068 · Batch price and fill-if-empty exceptions

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

When the value just written is `batch_no`, the row has a batch and `is_free_item` is not set, a truthy returned `rate` replaces the row rate, and a truthy returned `price_list_rate` fills the row list rate only if it is empty. For values not written by the general policy, `cost_center` and `conversion_factor` are filled when the row value is falsy (for example zero or empty text). `item_tax_rate` is overwritten even when already filled, unless the document is a return (`is_return`) that names `return_against`.

**Conditions**

- The row type has the field and the returned value is not null.

**Evidence** [accounts_controller.py L1405–1431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1405-L1431) `AccountsController.set_missing_item_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-069"></a>

### E-CTL-ACC-069 · Fields reset when a pricing rule is removed

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

When the lookup reports `pricing_rule_removed`, the returned non-null values of `price_list_rate`, `discount_percentage`, `discount_amount`, `rate`, `margin_rate_or_amount`, `margin_type` and `remove_free_item` overwrite what is on the row, so prices and discounts set by the withdrawn rule do not survive.

**Conditions**

- The lookup result has `pricing_rule_removed` set.
- The row type has the field and the value is not null.

**Evidence** [accounts_controller.py L1440–1455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1440-L1455) `AccountsController.set_missing_item_details`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-070"></a>

### E-CTL-ACC-070 · Asset flag, withholding category and cost center of coded rows

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

On a Purchase Invoice or Sales Invoice, the row flag `is_fixed_asset` is always set from the lookup result (0 when the result has no such key), and an empty `tax_withholding_category` is filled when the lookup returns one. On any document, a row that has a `cost_center` attribute still empty after the lookup receives the document `cost_center`, or else the default cost center of the company. If the lookup returned `pricing_rules`, the price promotion is then applied ([E-CTL-ACC-073](/kb/rules/e-ctl-acc-1/#e-ctl-acc-073)) and the applied rules are recorded ([E-CTL-ACC-075](/kb/rules/e-ctl-acc-1/#e-ctl-acc-075)).

**Conditions**

- The row has an `item_code`.

**Evidence** [accounts_controller.py L1460–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1460-L1481) `AccountsController.set_missing_item_details`; [__init__.py L36–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L36-L45) `get_default_cost_center`; [accounts_controller.py L1375–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1375-L1375) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-071"></a>

### E-CTL-ACC-071 · Units of rows without an item code

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

On a row without an `item_code`, if exactly one of `uom` and `stock_uom` is filled, it is copied to the other. The `conversion_factor` is then set to the first truthy of: the factor found for the two units, the factor already on the row, and 1. No item lookup is made for such a row.

**Conditions**

- The row has no `item_code`.

**Evidence** [accounts_controller.py L1482–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1482-L1495) `AccountsController.set_missing_item_details`; [accounts_controller.py L1375–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1375-L1375) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-072"></a>

### E-CTL-ACC-072 · Free items withdrawn with their pricing rule

`automation` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

For every lookup that reports `pricing_rule_removed`, the rules applied to the row before the lookup but absent from the result are collected. After all rows, rules still recorded in the document `pricing_rules` table are taken out of that set. Every row with `is_free_item` whose whole `pricing_rules` value is in the remaining set is removed from the document, unless the Pricing Rule has `dont_enforce_free_item_qty` set.

**Conditions**

- At least one rule was withdrawn and is not recorded again on any row.

**Settings**

- Pricing Rule.`dont_enforce_free_item_qty` keeps the free row.

**Evidence** [accounts_controller.py L1398–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1398-L1402) `AccountsController.set_missing_item_details`; [accounts_controller.py L1497–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1497-L1508) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-073"></a>

### E-CTL-ACC-073 · Applying a price discount rule to a row

`calculation` · trigger `called-by:AccountsController.set_missing_item_details` · applies to all transactions · confidence high

Nothing is applied when the lookup result has `validate_applied_rule` set. For a result whose `price_or_product_discount` is Price, the row `pricing_rules` is recorded first; if `apply_rule_on_other_items` holds a non-empty list that does not contain the row item code, nothing further happens. Otherwise `discount_percentage` and `discount_amount` are set from the result, and `price_list_rate` is replaced only when `has_pricing_rule_for_rate` is set or `pricing_rule_for` is Rate. With a nonzero list rate the rate becomes the list rate less the percentage, rounded to the rate precision, and a nonzero `discount_amount` then replaces it by list rate minus amount without explicit rounding. Finally, if the row has `apply_discount_on_discounted_rate` and the result has a truthy `rate`, that rate is used, even when there is no list rate.

**Conditions**

- The lookup returned `pricing_rules`.
- `validate_applied_rule` is not set on the result.

**Formula**

rate = round(`price_list_rate` × (1 − `discount_percentage` / 100), rate precision); with a nonzero `discount_amount`, rate = `price_list_rate` − `discount_amount`

**Evidence** [accounts_controller.py L1513–1541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1513-L1541) `AccountsController.apply_pricing_rule_on_items`

---

<a id="e-ctl-acc-074"></a>

### E-CTL-ACC-074 · Warning when a mandatory-to-validate pricing rule was not followed

`validation` · trigger `validate (documents with a currency field, when the action is save or submit)` · applies to all transactions · confidence high

Unless the document has `ignore_pricing_rule` set, every pricing rule named on every item row is loaded from cache. When the rule has `validate_applied_rule` set and the row does not satisfy it, the user sees a warning that names the row number, the rule and the item. The document is still saved or submitted.

**Conditions**

- `ignore_pricing_rule` is not set.
- The document has a `currency` field and the action is save or submit.

**Evidence** [accounts_controller.py L1546–1562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1546-L1562) `AccountsController.validate_applied_pricing_rules`; [accounts_controller.py L355–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L358) `AccountsController.validate`; [utils.py L839–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L839-L846) `get_applied_pricing_rules`

---

<a id="e-ctl-acc-075"></a>

### E-CTL-ACC-075 · Record of pricing rules applied

`data-model` · trigger `called-by:AccountsController.set_missing_item_details` · applies to all transactions · confidence high

The rule names in the lookup result are read either as a JSON list, when the text starts with an opening bracket, or by splitting on commas. For each name one row is appended to the document `pricing_rules` table with the rule, the item code, the item row name (`child_docname`) and `rule_applied` set to true. Nothing is appended when there is no rule name.

**Evidence** [accounts_controller.py L1564–1578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1564-L1578) `AccountsController.set_pricing_rule_details`; [utils.py L839–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L839-L846) `get_applied_pricing_rules`

---

<a id="e-ctl-acc-076"></a>

### E-CTL-ACC-076 · Default tax template on a new document

`defaulting` · trigger `called-by:AccountsController.set_other_charges; point of sale profile defaults of Sales Invoice and POS Invoice; Subscription invoice creation` · applies to all transactions · confidence high

When the document type has a `taxes` field, the document has no tax rows, and the document is new or is a point of sale Sales Invoice whose `pos_profile` differs from the stored one, the system fills an empty `taxes_and_charges` with the template of the company that is marked `is_default` (only when the company is known). It then appends the rows of the selected template ([E-CTL-ACC-078](/kb/rules/e-ctl-acc-1/#e-ctl-acc-078)). Otherwise nothing is changed.

**Conditions**

- The document type has `taxes` and no tax row exists yet.
- The document is new, or `is_pos` Sales Invoice with a changed `pos_profile`.

**Evidence** [accounts_controller.py L1580–1593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1580-L1593) `AccountsController.set_taxes`; [accounts_controller.py L1595–1601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1595-L1601) `AccountsController.is_pos_profile_changed`; [sales_invoice.py L1206–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1206-L1207) `SalesInvoice.set_pos_fields`; [pos_invoice.py L779–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L779-L780) `POSInvoice.set_pos_fields`; [subscription.py L497–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L497-L499) `Subscription.create_invoice`

---

<a id="e-ctl-acc-077"></a>

### E-CTL-ACC-077 · Taxes added automatically during validation

`automation` · trigger `validate (before taxes and totals are calculated)` · applies to all transactions · confidence high

Nothing is added to a Material Request, to a document that already has tax rows, to a document with `is_pos`, or when the flag `dont_auto_add_taxes` is set, which the Opening Invoice Creation Tool sets because the entered outstanding amount already includes tax. Otherwise, if Accounts Settings `add_taxes_from_taxes_and_charges_template` is on and the document type has `taxes_and_charges`, the rows of the selected template are appended. Then, independently, if `add_taxes_from_item_tax_template` is on, missing accounts from item tax templates are appended ([E-CTL-ACC-079](/kb/rules/e-ctl-acc-1/#e-ctl-acc-079)).

**Conditions**

- The document is not a Material Request, has no tax rows and `is_pos` is not set.
- The flag `dont_auto_add_taxes` is not set.

**Settings**

- Accounts Settings.`add_taxes_from_taxes_and_charges_template` (default off) enables the template rows.
- Accounts Settings.`add_taxes_from_item_tax_template` (default on) enables the item tax template accounts.

**Evidence** [accounts_controller.py L1603–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1603-L1623) `AccountsController.set_taxes_and_charges`; [opening_invoice_creation_tool.py L345–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L345-L347) `start_import`; [accounts_controller.py L347–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L347-L353) `AccountsController.validate`; [accounts_settings.json L174–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L174-L177) `<module>`; [accounts_settings.json L610–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L610-L614) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-078"></a>

### E-CTL-ACC-078 · Appending the rows of the selected tax template

`defaulting` · trigger `called-by:AccountsController.set_taxes and set_taxes_and_charges` · applies to all transactions · confidence high

When `taxes_and_charges` is selected, the rows of that template are appended to `taxes` with their standard record and child-table columns removed. The template type is the one passed by the caller, or else the link target of the `taxes_and_charges` field. Existing tax rows stay and no duplicate check is made. A template type other than the sales or purchase tax template is refused as a permission error. When the caller is `set_taxes_and_charges`, its gates of [E-CTL-ACC-077](/kb/rules/e-ctl-acc-1/#e-ctl-acc-077) apply first; when the caller is `set_taxes`, those of [E-CTL-ACC-076](/kb/rules/e-ctl-acc-1/#e-ctl-acc-076) apply.

**Conditions**

- `taxes_and_charges` is filled.
- When the caller is `set_taxes_and_charges`, its gates of [E-CTL-ACC-077](/kb/rules/e-ctl-acc-1/#e-ctl-acc-077) apply first; when the caller is `set_taxes`, those of [E-CTL-ACC-076](/kb/rules/e-ctl-acc-1/#e-ctl-acc-076) apply.

**Refused when**

- The operation is refused when the template type is not an allowed tax template document type.

**Evidence** [accounts_controller.py L1625–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1625-L1629) `AccountsController.append_taxes_from_master`; [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`; [accounts_controller.py L3892–3903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3892-L3903) `<module>`; [accounts_controller.py L1603–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1603-L1623) `AccountsController.set_taxes_and_charges`

---

<a id="e-ctl-acc-079"></a>

### E-CTL-ACC-079 · Tax rows created for item tax template accounts

`automation` · trigger `called-by:AccountsController.set_taxes_and_charges` · applies to all transactions · confidence high

When Accounts Settings `add_taxes_from_item_tax_template` is on, the system reads the `item_tax_rate` map of every item row that has one (parsing it when stored as text). For each account in the map that has no tax row yet, it appends a row with charge type On Net Total, that account as `account_head` and as description, rate 0, `category` Total, `add_deduct_tax` Add and `set_by_item_tax_template` 1. The rate in the map is not copied to the new row. On this path nothing is added to a Material Request, a document that already has tax rows, a document with `is_pos`, or one flagged `dont_auto_add_taxes` ([E-CTL-ACC-077](/kb/rules/e-ctl-acc-1/#e-ctl-acc-077)).

**Conditions**

- The setting `add_taxes_from_item_tax_template` is on.
- No existing tax row has the same `account_head`.
- On this path nothing is added to a Material Request, a document that already has tax rows, a document with `is_pos`, or one flagged `dont_auto_add_taxes` ([E-CTL-ACC-077](/kb/rules/e-ctl-acc-1/#e-ctl-acc-077)).

**Settings**

- Accounts Settings.`add_taxes_from_item_tax_template` switches this on or off.

**Evidence** [accounts_controller.py L1631–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1631-L1658) `AccountsController.append_taxes_from_item_tax_template`; [accounts_controller.py L1660–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1660-L1663) `AccountsController.get_tax_row`; [accounts_controller.py L1603–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1603-L1623) `AccountsController.set_taxes_and_charges`

---

<a id="e-ctl-acc-080"></a>

### E-CTL-ACC-080 · Rebuilding the taxes of a mapped document

`automation` · trigger `called-by:the Customer and Lead mappers that create a Quotation` · applies to all transactions · confidence high

All tax rows of the document are discarded and the default tax selection ([E-CTL-ACC-076](/kb/rules/e-ctl-acc-1/#e-ctl-acc-076)) is run again. Rows are therefore recreated only when that selection applies, for example on a new document.

**Evidence** [accounts_controller.py L1665–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1665-L1667) `AccountsController.set_other_charges`; [customer.py L600–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L600-L602) `make_quotation`; [lead.py L439–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L439-L439) `make_quotation`

---

<a id="e-ctl-acc-081"></a>

### E-CTL-ACC-081 · Disabled tax template is refused

`validation` · trigger `validate (document types with a taxes_and_charges field)` · applies to all transactions · confidence high

When `taxes_and_charges` is selected and the cached template is marked `disabled`, validation stops.

**Conditions**

- The document type has `taxes_and_charges`.

**Refused when**

- The document is refused when the selected tax template is disabled; the message names the template type and the template.

**Evidence** [accounts_controller.py L1669–1674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1669-L1674) `AccountsController.validate_enabled_taxes_and_charges`; [accounts_controller.py L349–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L349-L350) `AccountsController.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-082"></a>

### E-CTL-ACC-082 · Tax accounts must be non-party accounts of the company

`validation` · trigger `validate (document types with a taxes_and_charges field)` · applies to all transactions · confidence high

For every tax row with an `account_head`, the account must first not be a Receivable or Payable account, and then its company must equal the document company. Rows without an account are skipped.

**Conditions**

- The tax row has an `account_head`.

**Refused when**

- The document is refused when the tax account is of type Receivable or Payable, naming the row and account.
- The document is refused when the account belongs to another company or to none, naming the row, account and company.

**Evidence** [accounts_controller.py L1676–1686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1676-L1686) `AccountsController.validate_tax_account_company`; [accounts_controller.py L4019–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4019-L4027) `validate_account_is_not_party_account`; [accounts_controller.py L349–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L349-L351) `AccountsController.validate`

---

<a id="e-ctl-acc-083"></a>

### E-CTL-ACC-083 · Common header of a general ledger row

`posting` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

The posting date is taken from the values passed by the caller, else from the document. The fiscal year is looked up for that date and the document company, and the first fiscal year returned is used. Every row then starts with the company, posting date, fiscal year, document type and name, `remarks` (or else `remark`), `is_opening` (No when the document has none), empty `party_type` and `party`, the document `project`, `post_net_value` and `voucher_detail_no` as passed by the caller, the voucher subtype, and company and account debit and credit all equal to 0.

**Conditions**

- A ledger row is being built.

**Evidence** [accounts_controller.py L1688–1722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1722) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-084"></a>

### E-CTL-ACC-084 · Regional fields, dimensions and caller values of a ledger row

`posting` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

Regional additions run first, with the company flag set temporarily to the document company (for India this copies a filled `company_gstin`). Then every hook registered as `update_gl_dict_with_app_based_fields` runs. Next, each enabled accounting dimension takes the document value, replaced by the item value when the caller passed an item with a truthy value; a list or map value leaves that dimension out. The values passed by the caller are applied last and override everything set before.

**Evidence** [accounts_controller.py L1724–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1741) `AccountsController.get_gl_dict`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [accounts_controller.py L1724–1725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1725) `AccountsController.get_gl_dict`; [gl_entry.py L26–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/gl_entry.py#L26-L28) `update_gl_dict_with_regional_fields`

---

<a id="e-ctl-acc-085"></a>

### E-CTL-ACC-085 · Account currency check and account-currency amounts

`posting` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

A missing account currency is read from the account, falling back to the default currency of the company of the account. For a row with an account, the permitted-currency check is skipped for Journal Entry, Period Closing Voucher, Payment Entry, Purchase Receipt, Purchase Invoice and Stock Entry. The account-currency amounts are completed ([E-CTL-ACC-197](/kb/rules/e-ctl-acc-2/#e-ctl-acc-197)) for every document type except Journal Entry, Period Closing Voucher and Payment Entry, using the exchange rate passed as `transaction_exchange_rate`, else the document `conversion_rate`.

**Conditions**

- The row has an `account`.

**Evidence** [accounts_controller.py L1743–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1766) `AccountsController.get_gl_dict`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-ctl-acc-086"></a>

### E-CTL-ACC-086 · Transaction-currency values of a ledger row

`calculation` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

Except for Purchase Invoice, Sales Invoice, Journal Entry and Payment Entry, which set these themselves, the row receives `transaction_currency` (document `currency`, else company currency) and `transaction_exchange_rate` (the caller value, else `conversion_rate`, else 1). Debit and credit in transaction currency equal the account-currency amounts when the account currency equals the document currency. Otherwise they are the company amounts divided by the document `conversion_rate`, even if the caller passed another rate, with no explicit rounding.

**Formula**

transaction amount = account-currency amount, or company amount / `conversion_rate`

**Evidence** [accounts_controller.py L1768–1782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1768-L1782) `AccountsController.get_gl_dict`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `AccountsController.get_value_in_transaction_currency`

---

<a id="e-ctl-acc-087"></a>

### E-CTL-ACC-087 · Voucher subtype

`naming` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

The first truthy result of the registered `voucher_subtypes` hooks is used. Without one, the subtype is the value of `voucher_type` for a Journal Entry, `payment_type` for a Payment Entry, `stock_entry_type` for a Stock Entry and `entry_type` for an Asset Capitalization, even when that value is empty. A returned Purchase Receipt gives Purchase Return, a returned Delivery Note Sales Return, a returned Sales Invoice Credit Note, a Sales Invoice with `is_debit_note` Debit Note, and a returned Purchase Invoice Debit Note. Any other document gives its document type.

**Evidence** [accounts_controller.py L1792–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1792-L1819) `AccountsController.get_voucher_subtype`

---

<a id="e-ctl-acc-088"></a>

### E-CTL-ACC-088 · Returns with stock effect need a quantity on every row

`validation` · trigger `validate (returns with stock update)` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

For a return Sales Invoice, Purchase Invoice or POS Invoice with `update_stock`, every row whose `qty` and `rejected_qty` are both numerically zero is collected, and the document is refused once with all of their row numbers.

**Conditions**

- The document is a return and `update_stock` is set.

**Refused when**

- The return is refused, listing the affected row numbers, when any row has neither quantity nor rejected quantity.

**Evidence** [accounts_controller.py L1827–1837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1827-L1837) `AccountsController.validate_zero_qty_for_return_invoices_with_stock`; [accounts_controller.py L309–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L309-L314) `AccountsController.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-089"></a>

### E-CTL-ACC-089 · Zero quantity is refused on ordinary documents

`validation` · trigger `validate (documents that are neither a return nor a debit note); also Request for Quotation validation and Stock Entry validation` · applies to all transactions · confidence high

Unless the flag `allow_zero_qty` is set, each item row must have a quantity that is numerically nonzero; negative quantities pass. A row is exempt when the document receives stock (a Purchase Receipt, or a Purchase Invoice with `update_stock`) and the row has a truthy `rejected_qty`. The check stops at the first offending row.

**Conditions**

- The document is not a return and not a debit note.
- The flag `allow_zero_qty` is not set; sales and purchase orders and quotations set it for unit-price items.

**Refused when**

- An invalid quantity error names the row number and item when the quantity is zero.

**Evidence** [accounts_controller.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1860) `AccountsController.validate_qty_is_not_zero`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [accounts_controller.py L306–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L306-L307) `AccountsController.validate`; [sales_order.py L292–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L292-L292) `SalesOrder.before_validate`; [purchase_order.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L215-L215) `PurchaseOrder.before_validate`; [request_for_quotation.py L89–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L89-L89) `RequestforQuotation.validate`; [stock_entry.py L1013–1013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1013-L1013) `StockEntry.set_transfer_qty`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-090"></a>

### E-CTL-ACC-090 · Currencies permitted on a party-style ledger account

`validation` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

The account currency of the row must be the company currency or, when it differs from the company currency, the document currency. Any third currency is refused. The check does not run for Journal Entry, Period Closing Voucher, Payment Entry, Purchase Receipt, Purchase Invoice or Stock Entry.

**Conditions**

- The row has an `account` and the document type is not one of the skipped types.

**Refused when**

- The posting is refused, naming the account and the allowed currencies, when the account is in another currency.

**Evidence** [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [accounts_controller.py L1746–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1746-L1754) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-091"></a>

### E-CTL-ACC-091 · Unused advance rows are removed

`automation` · trigger `validate (sales and purchase invoice)` · applies to Sales Invoice, Purchase Invoice · confidence high

Advance rows in the named child table whose `allocated_amount` is zero, null or empty text are removed from the document. In the database, rows of the same child table and parent whose `allocated_amount` equals 0 are deleted directly; stored rows with a null amount are not matched by that delete.

**Evidence** [accounts_controller.py L1874–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1874-L1882) `AccountsController.clear_unallocated_advances`; [sales_invoice.py L371–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L371-L371) `SalesInvoice.validate`; [purchase_invoice.py L321–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L321-L321) `PurchaseInvoice.validate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-092"></a>

### E-CTL-ACC-092 · Applying the shipping rule to a document

`calculation` · trigger `api:erpnext.controllers.accounts_controller.AccountsController.apply_shipping_rule, called by the transaction form and by the net weight recalculation` · applies to all transactions · confidence high

When `shipping_rule` is selected, that rule is loaded and applied to the document, and taxes and totals are then recalculated. The recalculation itself applies the rule again unless the document has `is_pos`. Without a selected rule nothing happens.

**Evidence** [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`; [taxes_and_totals.py L548–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L548-L557) `calculate_taxes_and_totals.calculate_shipping_charges`; [transaction_base.py L694–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L694-L696) `TransactionBase.calculate_net_weight`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-ctl-acc-093"></a>

### E-CTL-ACC-093 · Which shipping address is used

`defaulting` · trigger `called-by:ShippingRule.apply` · applies to all transactions · confidence high

The fields `shipping_address_name` and then `shipping_address` are tried. The first that holds a value and is a Link field on the document type is loaded as an Address. If neither qualifies, an empty result is returned.

**Evidence** [accounts_controller.py L1891–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1891-L1903) `AccountsController.get_shipping_address`

---

<a id="e-ctl-acc-094"></a>

### E-CTL-ACC-094 · Permission needed to fetch advances

`permission` · trigger `api:erpnext.controllers.accounts_controller.AccountsController.set_advances (Get Advances button and the automatic allocation switches on the invoice form)` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

The public fetch of advances requires read permission on both Payment Entry and Journal Entry unless the document has `ignore_permissions` set. It then runs the allocation of [E-CTL-ACC-095](/kb/rules/e-ctl-acc-1/#e-ctl-acc-095). Server-side recalculation calls the allocation directly without this check.

**Refused when**

- A permission error naming Payment Entry and Journal Entry is raised when either read permission is missing.

**Evidence** [accounts_controller.py L1906–1921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1906-L1921) `AccountsController.set_advances`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-ctl-acc-095"></a>

### E-CTL-ACC-095 · Allocating advances to the invoice

`calculation` · trigger `called-by:AccountsController.set_advances and calculate_taxes_and_totals_with_advances; order-to-invoice mapping of Sales Order and Purchase Order` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

The `advances` table is cleared first, and a return then gets no rows. Candidates are fetched with unallocated amounts included unless `only_include_allocated_payments` is on. In the order returned, each candidate is allocated the smaller of the amount still to be covered and its own amount, with no lower limit at zero, and a row is appended for every candidate, including zero allocations. The row stores the voucher type, name and row, remarks, the full amount, the allocation, the exchange rate and the document posting date as difference posting date.

**Conditions**

- The document is not a return.

**Settings**

- Invoice `only_include_allocated_payments` restricts candidates to payments linked to the orders on the invoice.

**Formula**

`allocated_amount` = min(target − allocations so far, candidate amount)

**Evidence** [accounts_controller.py L1923–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1954) `AccountsController._set_advances`; [accounts_controller.py L1017–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1017-L1034) `AccountsController.calculate_taxes_and_totals_with_advances`; [sales_order.py L1747–1747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1747-L1747) `make_sales_invoice`; [purchase_order.py L994–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L994-L995) `get_mapped_purchase_invoice`

---

<a id="e-ctl-acc-096"></a>

### E-CTL-ACC-096 · Amount an invoice can absorb from advances

`calculation` · trigger `called-by:AccountsController._set_advances` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

When the party account currency equals the company currency, the target is `base_rounded_total`, or `base_grand_total` when the rounded total is zero, less `base_write_off_amount`. Otherwise the same is done with `rounded_total`, `grand_total` and `write_off_amount`. A missing write-off counts as zero.

**Formula**

target = (rounded total or grand total) − write-off, in company currency or document currency

**Evidence** [accounts_controller.py L1956–1963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1956-L1963) `AccountsController.get_amount_to_allocate`

---

<a id="e-ctl-acc-097"></a>

### E-CTL-ACC-097 · Where candidate advances come from

`report` · trigger `called-by:AccountsController._set_advances and validate_advance_entries` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

Sales Invoice and POS Invoice search for party type Customer, journal credits, Sales Order references and the `debit_to` account; other documents use Supplier, journal debits, Purchase Order references and `credit_to`. The account company is checked ([E-CTL-ACC-098](/kb/rules/e-ctl-acc-1/#e-ctl-acc-098)). The party accounts are the document account plus the first party account returned; when a second account is returned it is the separate advance account. The distinct populated order links of the items are collected. The result is the journal advances followed by the payment advances, with unallocated ones included unless the caller says otherwise; the two lists are not sorted together.

**Evidence** [accounts_controller.py L1965–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1965-L2013) `AccountsController.get_advance_entries`

---

<a id="e-ctl-acc-098"></a>

### E-CTL-ACC-098 · Party account must belong to the company

`validation` · trigger `called-by:AccountsController.get_advance_entries and party account validation` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

An empty party account is accepted. A text value is accepted only when the cached company of that account equals the document company; anything else, including a non-text value, is refused.

**Refused when**

- The document is refused, naming the field label, account and company, when the account is not of that company.

**Evidence** [accounts_controller.py L2015–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2015-L2034) `AccountsController.validate_party_account_company`

---

<a id="e-ctl-acc-099"></a>

### E-CTL-ACC-099 · When printed rates are marked tax inclusive

`report` · trigger `before_print` · applies to all transactions · confidence high

The function returns 1 only when the Accounts Settings switch `show_inclusive_tax_in_print` is on and at least one tax row has `included_in_print_rate` equal to 1; otherwise 0. The result is stored as a print flag.

**Settings**

- Accounts Settings.`show_inclusive_tax_in_print` (default off) enables it.

**Evidence** [accounts_controller.py L2036–2044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2036-L2044) `AccountsController.is_inclusive_tax`; [print_settings.py L32–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L32-L35) `set_print_templates_for_taxes`

---

<a id="e-ctl-acc-100"></a>

### E-CTL-ACC-100 · Whether taxes print as a table

`report` · trigger `before_print` · applies to all transactions · confidence high

The integer value of the Accounts Settings switch `show_taxes_as_table_in_print` (0 when unset) decides the layout. When it is off, the taxes section of the print uses the simple taxes template.

**Settings**

- Accounts Settings.`show_taxes_as_table_in_print` (default off).

**Evidence** [accounts_controller.py L2046–2047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2046-L2047) `AccountsController.should_show_taxes_as_table_in_print`; [print_settings.py L40–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L40-L45) `set_print_templates_for_taxes`

---

<a id="e-ctl-acc-101"></a>

### E-CTL-ACC-101 · Warning about unused order advances

`validation` · trigger `called-by:AccountsController.validate_invoice_documents_schedule (not for returns)` · applies to Sales Invoice, Purchase Invoice · confidence high

The system collects the distinct `sales_order` links of the items for a Sales Invoice, or the `purchase_order` links otherwise, and does nothing without them. It fetches only advances allocated to those orders and, for each one whose voucher name is not already in `advances`, shows a warning that names the voucher and the order. The document is not blocked.

**Conditions**

- The items link to at least one order.

**Evidence** [accounts_controller.py L2049–2066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2049-L2066) `AccountsController.validate_advance_entries`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`

---

<a id="e-ctl-acc-102"></a>

### E-CTL-ACC-102 · Exchange difference on advance rows

`calculation` · trigger `validate (sales and purchase invoices)` · applies to Sales Invoice, Purchase Invoice · confidence high

Nothing is calculated when `conversion_rate` is 1, when there are no advances, or when the currency of the party account (`credit_to` for a Purchase Invoice, else `debit_to`) differs from the document currency. For each advance with a nonzero `allocated_amount` and a `ref_exchange_rate` different from `conversion_rate`, `exchange_gain_loss` is set to the allocation at the advance rate minus the allocation at the invoice rate, without rounding. Other rows keep their stored value.

**Formula**

`exchange_gain_loss` = `ref_exchange_rate` × `allocated_amount` − `conversion_rate` × `allocated_amount`

**Evidence** [accounts_controller.py L2068–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2068-L2084) `AccountsController.set_advance_gain_or_loss`; [accounts_controller.py L385–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L385-L385) `AccountsController.validate`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-103"></a>

### E-CTL-ACC-103 · Precision loss row between net totals

`posting` · trigger `called-by:get_gl_entries of Sales Invoice and Purchase Invoice` · applies to Sales Invoice, Purchase Invoice · confidence high

The system compares `base_net_total` with `net_total` converted at `conversion_rate` and rounded to the `net_total` precision. A nonzero difference is posted as one row on the round-off account: a credit of the signed amount against the supplier on a Purchase Invoice, otherwise a debit against the customer. The row takes the company round-off cost center when `use_company_roundoff_cost_center` is set, else the document `cost_center` and then the round-off center. It carries no party, and no row is made for a zero difference.

**Conditions**

- The difference is not zero.

**Formula**

loss = `base_net_total` − round(`net_total` × `conversion_rate`, `net_total` precision)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Round-off account outside purchase invoices | Round-off account for purchase invoices | Signed company net precision difference | The invoice ledger service reverses the voucher by type and number on cancellation. |

**Evidence** [accounts_controller.py L2086–2115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2086-L2115) `AccountsController.make_precision_loss_gl_entry`; [sales_invoice.py L2021–2021](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2021-L2021) `SalesInvoice.get_gl_entries`; [purchase_invoice.py L1116–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1116-L1116) `PurchaseInvoice.get_gl_entries`

---

<a id="e-ctl-acc-104"></a>

### E-CTL-ACC-104 · Recognising an exchange journal already booked

`validation` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal (journal entry branch)` · applies to Journal Entry · confidence high

Submitted journal account rows on the gain or loss account that carry the given second reference type, name and detail are found, and their journals are filtered to type Exchange Gain Or Loss. Only the first such journal is inspected. The difference counts as booked when both its total debit and total credit equal the requested signed amount exactly.

**Porting notes**

- Exchange journals are posted with the absolute amount, so a negative difference never matches the signed value and is not recognised as booked. A port should compare absolute amounts, or keep the behaviour deliberately.

**Evidence** [accounts_controller.py L2117–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2117-L2153) `AccountsController.gain_loss_journal_already_booked`

---

<a id="e-ctl-acc-105"></a>

### E-CTL-ACC-105 · Exchange difference from journal reconciliation: which arguments post

`posting` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal, from reconcile_against_document and advance allocation` · applies to Journal Entry · confidence high

Only a submitted document proceeds. When no dimension values are supplied, each active dimension is read from the document header. For a Journal Entry an argument is processed when it has a `difference_account` and `difference_amount` or `exchange_gain_loss` is nonzero at currency precision. The amount used is `difference_amount` when truthy, else `exchange_gain_loss`, not rounded. A positive amount debits the party account and a negative one credits it; this is inverted when the account is payable and the opposing voucher is not a Journal Entry or Payment Entry. The offset takes the opposite side.

**Conditions**

- The document is submitted.
- Arguments are supplied.

**Formula**

amount = `difference_amount` or `exchange_gain_loss`

**Evidence** [accounts_controller.py L2155–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2155-L2192) `AccountsController.make_exchange_gain_loss_journal`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-106"></a>

### E-CTL-ACC-106 · Booking the journal for a journal reconciliation difference

`posting` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal, from reconcile_against_document` · applies to Journal Entry · confidence high

An argument already recognised as booked for this journal and `referenced_row` ([E-CTL-ACC-104](/kb/rules/e-ctl-acc-1/#e-ctl-acc-104)) is skipped. The posting date is `difference_posting_date`, else the posting date read from the argument voucher. The exchange journal receives party, party and gain or loss accounts, the signed amount and sides, the opposing voucher with its `idx`, this journal with the referenced row, the argument cost center and project and the dimension values. The user is shown a link to the new journal.

**Conditions**

- The argument qualifies under [E-CTL-ACC-105](/kb/rules/e-ctl-acc-1/#e-ctl-acc-105).
- It is not already booked.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party account for a positive difference, exchange account for a negative one, before any payable inversion | Exchange account for a positive difference, party account for a negative one, before any payable inversion | Absolute company-currency difference | Cancel the linked submitted exchange journal. |

**Evidence** [accounts_controller.py L2193–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2193-L2227) `AccountsController.make_exchange_gain_loss_journal`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-107"></a>

### E-CTL-ACC-107 · Which payment references still need an exchange journal

`validation` · trigger `called-by:Payment Entry ledger posting on submit and update_reference_in_payment_entry` · applies to Payment Entry · confidence high

On a submitted Payment Entry, references whose `exchange_gain_loss` is nonzero are candidates. Account rows of submitted journals that reference this payment are located, and the triples of reference type, name and detail number are collected from those parent journals that are of type Exchange Gain or Loss. A candidate is skipped when its difference is empty or its reference type, name and row number as text are already in that set.

**Conditions**

- The payment is submitted.

**Porting notes**

- The query spells the journal type with a lower-case or while journals are created with a capital Or; it relies on case-insensitive text comparison in the database.

**Evidence** [accounts_controller.py L2229–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2268) `AccountsController.make_exchange_gain_loss_journal`; [payment_entry.py L1542–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1542-L1542) `PaymentEntry.make_gl_entries`

---

<a id="e-ctl-acc-108"></a>

### E-CTL-ACC-108 · Exchange journal for a payment reference

`posting` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal (payment entry branch)` · applies to Payment Entry · confidence high

The party account is the reference `account` when advances are booked in a separate party account, else `paid_from` for Receive and `paid_to` for Pay. A positive difference debits it and a negative one credits it, inverted when the reference is a Purchase Invoice, or a Journal Entry or Payment Entry and the account type is Payable. The offset is the company `exchange_gain_loss_account`, replaced by the argument `difference_account` when the argument `reference_idx` equals the row. The date is the argument `difference_posting_date` when arguments are given, else the payment posting date. The payment cost center, project and dimensions are passed, the row number serves as both reference details, and the user is shown a link.

**Conditions**

- The reference still needs a journal ([E-CTL-ACC-107](/kb/rules/e-ctl-acc-1/#e-ctl-acc-107)).

**Settings**

- Company.`exchange_gain_loss_account` supplies the default offset.
- Payment `book_advance_payments_in_separate_party_account` selects the party account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party account for a positive difference, exchange account for a negative one, before any payable inversion | Exchange account for a positive difference, party account for a negative one, before any payable inversion | Absolute company-currency difference | Cancel the linked submitted exchange journal. |

**Evidence** [accounts_controller.py L2264–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2264-L2314) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`; [utils.py L813–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L813-L822) `update_reference_in_payment_entry`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-109"></a>

### E-CTL-ACC-109 · Construction of the exchange gain or loss journal

`posting` · trigger `called-by:create_gain_loss_journal` · applies to Journal Entry, Payment Entry · confidence high

The entry is a system-generated, multi-currency journal of type Exchange Gain Or Loss, dated with the supplied posting date or today, with two lines of the absolute company-currency amount and zero account-currency amounts. The party line carries the party, exchange rate 0 and a reference to the opposing voucher and its row; the offset line carries exchange rate 1 and a reference to the source voucher and its row. Both use the supplied cost center, else the company default, the same project and the dimension values. The journal is saved and submitted. The two references differ by source type: for a journal the target row number is the argument `idx` and the source row is the referenced row name, while a payment uses the reference row number for both.

**Conditions**

- A difference has been selected for booking.

**Refused when**

- Refused when there is no gain or loss account, asking for the company exchange gain or loss account.
- Refused when the gain or loss account currency is not the company currency, naming the account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party account for a positive difference, exchange account for a negative one, before any payable inversion | Exchange account for a positive difference, party account for a negative one, before any payable inversion | Absolute company-currency difference | Cancel the linked submitted exchange journal. |

**Evidence** [utils.py L2724–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2801) `create_gain_loss_journal`; [accounts_controller.py L2203–2222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2203-L2222) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2290–2309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2290-L2309) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2215–2218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2215-L2218) `AccountsController.make_exchange_gain_loss_journal`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-110"></a>

### E-CTL-ACC-110 · Reverse exchange journals

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

For sales and purchase invoices, payments and journals match account rows referencing type and name to system-generated Exchange Gain Or Loss journals with both records in the requested state. The cancellation helper cancels linked submitted difference journals. The deletion helper removes linked cancelled journals when cleanup is enabled. If both optional reference identifiers are supplied, require exactly two account references containing parent and requested pair. Otherwise process every linked journal.

**Conditions**

- For sales and purchase invoices, payments and journals match account rows referencing type and name to system-generated Exchange Gain Or Loss journals with both records in the requested state.
- The deletion helper removes linked cancelled journals when cleanup is enabled.
- If both optional reference identifiers are supplied, require exactly two account references containing parent and requested pair.
- Otherwise process every linked journal.

**Steps**

1. For sales and purchase invoices, payments and journals match account rows referencing type and name to system-generated Exchange Gain Or Loss journals with both records in the requested state.
2. The cancellation helper cancels linked submitted difference journals.
3. The deletion helper removes linked cancelled journals when cleanup is enabled.
4. If both optional reference identifiers are supplied, require exactly two account references containing parent and requested pair.
5. Otherwise process every linked journal.

**Edge cases**

- Otherwise process every linked journal.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | No new debit | No new credit | Linked exchange journal in full | Cancel submitted matching journals and delete cancelled ones only on enabled cleanup. |

**Evidence** [accounts_controller.py L2425–2426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2425-L2426) `AccountsController.on_cancel`; [accounts_controller.py L617–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L617-L620) `AccountsController.on_trash`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L897–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L919) `delete_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [accounts_controller.py L2422–2423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2423) `AccountsController.on_cancel`

---

<a id="e-ctl-acc-111"></a>

### E-CTL-ACC-111 · When a reference counts as payable

`calculation` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal` · applies to Journal Entry, Payment Entry · confidence high

A Purchase Invoice reference is always payable. A Journal Entry or Payment Entry reference is payable only when the cached account type of the given account is Payable. Every other reference type is not payable, whatever the account.

**Evidence** [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`

---

<a id="e-ctl-acc-112"></a>

### E-CTL-ACC-112 · Reconcile advances

`posting` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · confidence high

On submission skip returns of either invoice type and Sales Invoice with the point-of-sale flag equal to unity. Only positive allocations enter reconciliation. Sales Invoice supplies Customer, `debit_to` and account credit, otherwise Supplier, `credit_to` and account debit. Include source voucher and row, target invoice, advance marker, full and allocated amounts, advance precision, outstanding and exchange difference with date and company account. For company-currency parties use unity and base grand total, otherwise conversion rate and transaction grand total. Add populated active header dimensions and reconcile only a nonempty batch.

**Conditions**

- On submission skip returns of either invoice type and Sales Invoice with the point-of-sale flag equal to unity.
- Only positive allocations enter reconciliation.
- Sales Invoice supplies Customer, `debit_to` and account credit, otherwise Supplier, `credit_to` and account debit.
- Include source voucher and row, target invoice, advance marker, full and allocated amounts, advance precision, outstanding and exchange difference with date and company account.
- For company-currency parties use unity and base grand total, otherwise conversion rate and transaction grand total.
- Add populated active header dimensions and reconcile only a nonempty batch.

**Steps**

1. On submission skip returns of either invoice type and Sales Invoice with the point-of-sale flag equal to unity.
2. Only positive allocations enter reconciliation.
3. Sales Invoice supplies Customer, `debit_to` and account credit, otherwise Supplier, `credit_to` and account debit.
4. Include source voucher and row, target invoice, advance marker, full and allocated amounts, advance precision, outstanding and exchange difference with date and company account.
5. For company-currency parties use unity and base grand total, otherwise conversion rate and transaction grand total.
6. Add populated active header dimensions and reconcile only a nonempty batch.

**Settings**

- Company.`exchange_gain_loss_account` supplies the difference account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Supplier party account on purchases | Customer party account on sales | Positive allocation in party account currency | Payment unlinking depends on cancellation settings. |

**Evidence** [accounts_controller.py L2324–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2390) `AccountsController.update_against_document_in_jv`; [sales_invoice.py L626–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L626-L627) `SalesInvoice.on_submit`; [purchase_invoice.py L998–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L999) `PurchaseInvoice.on_submit`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-113"></a>

### E-CTL-ACC-113 · Cancel automated notes

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice · confidence high

Cancel each submitted system-generated Journal Entry referencing the invoice type and name with subtype Credit Note for Sales Invoice or Debit Note for Purchase Invoice. Skip other types and manual notes.

**Conditions**

- Cancel each submitted system-generated Journal Entry referencing the invoice type and name with subtype Credit Note for Sales Invoice or Debit Note for Purchase Invoice.
- Skip other types and manual notes.

**Edge cases**

- Skip other types and manual notes.

**Evidence** [accounts_controller.py L2392–2408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2392-L2408) `AccountsController.cancel_system_generated_credit_debit_notes`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-114"></a>

### E-CTL-ACC-114 · Financial cancellation

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

Always request bank transaction removal. On sales and purchase invoices, Payment Entry or Journal Entry cancel generated notes, then exchange journals then common-party journals. Only then request payment unlinking if enabled.

**Conditions**

- On sales and purchase invoices, Payment Entry or Journal Entry cancel generated notes, then exchange journals then common-party journals.
- Only then request payment unlinking if enabled.

**Steps**

1. Always request bank transaction removal.
2. On sales and purchase invoices, Payment Entry or Journal Entry cancel generated notes, then exchange journals then common-party journals.
3. Only then request payment unlinking if enabled.

**Settings**

- Accounts Settings.`unlink_payment_on_cancellation_of_invoice` enables unlinking for this whole group.

**Evidence** [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `AccountsController.on_cancel`

**Tests cited** `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`

---

<a id="e-ctl-acc-115"></a>

### E-CTL-ACC-115 · Order cancellation

`state` · trigger `on_cancel` · applies to Sales Order, Purchase Order · confidence high

For sales and purchase orders unlink payment references and refresh advance totals only when enabled. Independently detach purchase orders on Sales Order cancellation.

**Conditions**

- For sales and purchase orders unlink payment references and refresh advance totals only when enabled.
- Independently detach purchase orders on Sales Order cancellation.

**Steps**

1. For sales and purchase orders unlink payment references and refresh advance totals only when enabled.
2. Independently detach purchase orders on Sales Order cancellation.

**Settings**

- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` enables payment removal and advance refresh.

**Evidence** [accounts_controller.py L2432–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2438) `AccountsController.on_cancel`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-116"></a>

### E-CTL-ACC-116 · Release purchase links

`state` · trigger `on_cancel` · applies to Sales Order, Purchase Order · confidence high

On Sales Order cancellation perform this regardless of advance unlinking. Select Purchase Order Item rows below cancelled status matching both this sales order and one of its item names. If any exist clear both links directly, refresh affected ordered quantities and report sorted unique purchase order names.

**Conditions**

- On Sales Order cancellation perform this regardless of advance unlinking.
- If any exist clear both links directly, refresh affected ordered quantities and report sorted unique purchase order names.

**Steps**

1. On Sales Order cancellation perform this regardless of advance unlinking.
2. Select Purchase Order Item rows below cancelled status matching both this sales order and one of its item names.
3. If any exist clear both links directly, refresh affected ordered quantities and report sorted unique purchase order names.

**Evidence** [accounts_controller.py L2440–2458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2440-L2458) `AccountsController.unlink_ref_doc_from_po`; [accounts_controller.py L2432–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2438) `AccountsController.on_cancel`

---

<a id="e-ctl-acc-117"></a>

### E-CTL-ACC-117 · Recalculate the ordered quantity of unlinked sales rows

`calculation` · trigger `on_cancel of Sales Order, after purchase rows have been detached` · applies to Sales Order · confidence high

Only when detaching found purchase rows, the `ordered_qty` of the affected Sales Order Item rows is rebuilt. For each affected row the `stock_qty` of submitted Purchase Order Item rows whose `sales_order_item` still equals that row is summed; this sum does not filter on the sales order name, so a purchase row with a different order header can still contribute. A missing sum becomes 0. Rows with the same result are written together, directly in the database.

**Conditions**

- At least one purchase row was linked to this order and one of its items.

**Formula**

`ordered_qty` = sum of `stock_qty` of submitted Purchase Order Item rows with that `sales_order_item`

**Evidence** [accounts_controller.py L2460–2478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2460-L2478) `AccountsController.update_ordered_qty_in_items`; [accounts_controller.py L2440–2455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2440-L2455) `AccountsController.unlink_ref_doc_from_po`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-118"></a>

### E-CTL-ACC-118 · Tax amounts grouped by account

`calculation` · trigger `method get_tax_map; no caller was found in the sources searched` · applies to all transactions · confidence high

The tax rows are grouped by `account_head`, starting at 0, and each `tax_amount` is added as it is. The add or deduct direction of a row does not change the sign here.

**Open questions**

- No use of this method was found, so whether any external app depends on it is unknown.

**Formula**

account amount = sum of `tax_amount` for the account

**Evidence** [accounts_controller.py L2480–2486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2480-L2486) `AccountsController.get_tax_map`

---

<a id="e-ctl-acc-119"></a>

### E-CTL-ACC-119 · Which item amount is posted to income or expense

`calculation` · trigger `called-by:make_item_gl_entries of Sales Invoice and Purchase Invoice` · applies to Sales Invoice, Purchase Invoice · confidence high

The posted pair is `net_amount` and `base_net_amount`. It changes only when discount accounting is passed as enabled and the document has `discount_amount` and `additional_discount_account`: if no item has a `distributed_discount_amount`, the gross `amount` and `base_amount` are posted; otherwise the distributed discount is added back to the net amount, and its value at `conversion_rate`, rounded to the distributed discount precision, is added to the base net amount. Purchase Invoice passes no discount accounting flag, so it always posts the net pair.

**Conditions**

- The gross or restored amounts apply only when the three discount accounting conditions hold.

**Settings**

- Selling Settings.`enable_discount_accounting` supplies the flag for sales.

**Edge cases**

- Whether any item carries a distributed discount is computed once and remembered on the document object for later calls.

**Formula**

amount = `net_amount` + `distributed_discount_amount`; base = `base_net_amount` + round(`distributed_discount_amount` × `conversion_rate`)

**Evidence** [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`; [sales_invoice.py L2150–2150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2150-L2150) `SalesInvoice.make_item_gl_entries`; [purchase_invoice.py L1412–1412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1412-L1412) `PurchaseInvoice.make_item_gl_entries`; [sales_invoice.py L2081–2083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2081-L2083) `SalesInvoice.make_tax_gl_entries`

---

<a id="e-ctl-acc-120"></a>

### E-CTL-ACC-120 · Which tax amount is posted

`calculation` · trigger `called-by:make_tax_gl_entries of Sales Invoice and Purchase Invoice` · applies to Sales Invoice, Purchase Invoice · confidence high

The posted pair is `tax_amount_after_discount_amount` and `base_tax_amount_after_discount_amount`. When discount accounting is enabled, the document has `discount_amount` and `additional_discount_account`, and `apply_discount_on` is Grand Total, the pre-discount `tax_amount` and `base_tax_amount` are posted instead, because the discount is posted separately. Purchase Invoice passes no flag, so it always posts the after-discount pair.

**Settings**

- Selling Settings.`enable_discount_accounting` supplies the flag for sales.

**Evidence** [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`; [sales_invoice.py L2081–2086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2081-L2086) `SalesInvoice.make_tax_gl_entries`; [purchase_invoice.py L1815–1815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1815-L1815) `PurchaseInvoice.make_tax_gl_entries`

---

<a id="e-ctl-acc-121"></a>

### E-CTL-ACC-121 · Ledger pair for item discounts

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

With discount accounting enabled, every item with `discount_amount` and `discount_account` produces two rows against the customer. The discount is `discount_amount` times `qty`. The discount account is debited and the income account is credited, or the deferred revenue account when the return test of [E-CTL-ACC-215](/kb/rules/e-ctl-acc-2/#e-ctl-acc-215) holds. Company amounts are the discount at `conversion_rate` and transaction amounts the unconverted discount, each rounded to the item `discount_amount` precision. Both rows use the item cost center; the debit takes the item project and the credit the item project or else the document project. The credit carries the item row as `voucher_detail_no` only on a return of a deferred revenue item.

**Conditions**

- Selling Settings `enable_discount_accounting` is on.
- The item has both a discount amount and a discount account.

**Settings**

- Selling Settings.`enable_discount_accounting` switches item discount posting on.

**Formula**

company amount = round(`discount_amount` × `qty` × `conversion_rate`, discount precision)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item `discount_account` | Item income account or deferred revenue account | Unit discount times quantity, converted to company currency | Reversed with the invoice ledger rows on cancellation. |

**Evidence** [accounts_controller.py L2529–2586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2529-L2586) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L2022–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2022-L2022) `SalesInvoice.get_gl_entries`

**Tests cited** `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`

---

<a id="e-ctl-acc-122"></a>

### E-CTL-ACC-122 · Debit of the document-level discount

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

When discount accounting is enabled or `is_cash_or_non_trade_discount` is set, and the document has both `additional_discount_account` and a nonzero `discount_amount`, one row debits that account with `base_discount_amount` against the customer. Its cost center is the document cost center or else the company default. This routine adds no matching credit.

**Conditions**

- `additional_discount_account` and `discount_amount` are filled.
- Discount accounting is on or the discount is a cash or non-trade discount.

**Settings**

- Selling Settings.`enable_discount_accounting` allows ordinary document discounts to be posted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | `additional_discount_account` | No offset built in this routine | `base_discount_amount` | Reversed with the invoice ledger rows on cancellation. |

**Evidence** [accounts_controller.py L2588–2603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2588-L2603) `AccountsController.make_discount_gl_entries`

---
