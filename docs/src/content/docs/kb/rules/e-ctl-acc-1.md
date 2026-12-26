---
title: "E-CTL-ACC: rules 001 to 120"
description: "Rule catalogue for Accounts controller and tax totals, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-001"></a>

### E-CTL-ACC-001 · Print choices

`defaulting` · trigger `called-by:AccountsController.get_print_settings` · applies to Accounts transactions · confidence high

Expose `compact_item_print` and `print_uom_after_quantity` only for an items table. Independently include `print_taxes_with_zero_amount` only for a taxes table.

**Conditions**

- Expose `compact_item_print` and `print_uom_after_quantity` only for an items table.
- Independently include `print_taxes_with_zero_amount` only for a taxes table.

**Evidence** [accounts_controller.py L137–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L137-L148) `AccountsController.get_print_settings`

---

<a id="e-ctl-acc-002"></a>

### E-CTL-ACC-002 · Company currency

`defaulting` · trigger `called-by:AccountsController.company_currency` · applies to Accounts transactions · confidence high

Resolve the company currency through the company lookup when the private attribute probe fails. Return the stored result.

**Conditions**

- Resolve the company currency through the company lookup when the private attribute probe fails.
- Return the stored result.

**Edge cases**

- Return the stored result.

**Porting notes**

- The string probe and the language-mangled private attribute can differ, so repeated lookups are possible.

**Evidence** [accounts_controller.py L151–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L151-L155) `AccountsController.company_currency`

---

<a id="e-ctl-acc-003"></a>

### E-CTL-ACC-003 · Load defaults

`defaulting` · trigger `onload` · applies to Accounts transactions · confidence high

Expose the cached Accounts Settings choice `make_payment_via_journal_entry` on load. Initialize the payment schedule only for a new Quotation, Purchase Order, Sales Order, Purchase Invoice or Sales Invoice.

**Conditions**

- Expose the cached Accounts Settings choice `make_payment_via_journal_entry` on load.
- Initialize the payment schedule only for a new Quotation, Purchase Order, Sales Order, Purchase Invoice or Sales Invoice.

**Settings**

- Accounts Settings.`make_payment_via_journal_entry` controls the exposed payment option.

**Evidence** [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`

---

<a id="e-ctl-acc-004"></a>

### E-CTL-ACC-004 · Amendment clearance

`state` · trigger `before_insert` · applies to Accounts transactions · confidence high

Before insertion, only when `amended_from` is present, clear `clearance_date` wherever defined on the voucher and on each payment. Ordinary inserts retain the supplied dates.

**Conditions**

- Before insertion, only when `amended_from` is present, clear `clearance_date` wherever defined on the voucher and on each payment.

**Evidence** [accounts_controller.py L174–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L174-L175) `AccountsController.before_insert`; [accounts_controller.py L177–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L177-L192) `AccountsController.clear_clearance_date_on_amend`

---

<a id="e-ctl-acc-005"></a>

### E-CTL-ACC-005 · Tax detail handoff

`automation` · trigger `on_update` · applies to Accounts transactions · confidence high

On update, pass the document to `process_item_wise_tax_details` for item tax processing.

**Conditions**

- On update, pass the document to `process_item_wise_tax_details` for item tax processing.

**Evidence** [accounts_controller.py L194–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L194-L197) `AccountsController.on_update`

---

<a id="e-ctl-acc-006"></a>

### E-CTL-ACC-006 · Remove unused bundles

`state` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

On submission of Sales Invoice or Purchase Invoice without `update_stock`, clear every populated `serial_and_batch_bundle` on items. Run bundle and batch cleanup once only if a link was cleared.

**Conditions**

- On submission of Sales Invoice or Purchase Invoice without `update_stock`, clear every populated `serial_and_batch_bundle` on items.
- Run bundle and batch cleanup once only if a link was cleared.

**Edge cases**

- On submission of Sales Invoice or Purchase Invoice without `update_stock`, clear every populated `serial_and_batch_bundle` on items.

**Evidence** [accounts_controller.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L199-L208) `AccountsController.remove_bundle_for_non_stock_invoices`; [accounts_controller.py L322–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L322-L323) `AccountsController.validate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-007"></a>

### E-CTL-ACC-007 · Supplier hold categories

`validation` · trigger `validate` · applies to Purchase Invoice, Purchase Order, Supplier Quotation, Request for Quotation, Purchase Receipt, Payment Entry · confidence high

Skip the hold check on a marked return with return metadata. Check only distinct populated suppliers. Check the header supplier for invoice holds on Purchase Order and Purchase Invoice, and all-purpose holds on Purchase Receipt and Supplier Quotation. Request for Quotation checks distinct nonblank supplier rows for all-purpose holds. Payment Entry checks payment holds only for a Supplier party. A supplier on hold blocks the operation for the selected category or All if there is no release date or it is later than today.

**Conditions**

- Skip the hold check on a marked return with return metadata.
- Check only distinct populated suppliers.
- Check the header supplier for invoice holds on Purchase Order and Purchase Invoice, and all-purpose holds on Purchase Receipt and Supplier Quotation.
- Request for Quotation checks distinct nonblank supplier rows for all-purpose holds.
- Payment Entry checks payment holds only for a Supplier party.
- A supplier on hold blocks the operation for the selected category or All if there is no release date or it is later than today.

**Steps**

1. Skip the hold check on a marked return with return metadata.
2. Check only distinct populated suppliers.
3. Check the header supplier for invoice holds on Purchase Order and Purchase Invoice, and all-purpose holds on Purchase Receipt and Supplier Quotation.
4. Request for Quotation checks distinct nonblank supplier rows for all-purpose holds.
5. Payment Entry checks payment holds only for a Supplier party.
6. A supplier on hold blocks the operation for the selected category or All if there is no release date or it is later than today.

**Refused when**

- An active matching hold stops processing and identifies the blocked supplier.

**Evidence** [accounts_controller.py L222–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L222-L231) `AccountsController.get_supplier_hold_scope`; [accounts_controller.py L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L220) `AccountsController.ensure_supplier_is_not_blocked`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`; [accounts_controller.py L325–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L325-L325) `AccountsController.validate`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-008"></a>

### E-CTL-ACC-008 · Journal payment scope

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Skip the hold check on a marked return with return metadata. Check only distinct populated suppliers. Only a Journal Entry with some Bank or Cash row whose account-currency credit exceeds debit triggers the journal payment hold check. Select Supplier parties whose account-currency debit exceeds credit. Unmatched documents have no scope. A supplier on hold blocks the operation for the selected category or All if there is no release date or it is later than today.

**Conditions**

- Skip the hold check on a marked return with return metadata.
- Check only distinct populated suppliers.
- Only a Journal Entry with some Bank or Cash row whose account-currency credit exceeds debit triggers the journal payment hold check.
- A supplier on hold blocks the operation for the selected category or All if there is no release date or it is later than today.

**Steps**

1. Skip the hold check on a marked return with return metadata.
2. Check only distinct populated suppliers.
3. Only a Journal Entry with some Bank or Cash row whose account-currency credit exceeds debit triggers the journal payment hold check.
4. Select Supplier parties whose account-currency debit exceeds credit.
5. Unmatched documents have no scope.
6. A supplier on hold blocks the operation for the selected category or All if there is no release date or it is later than today.

**Refused when**

- An active matching hold stops processing and identifies the blocked supplier.

**Evidence** [accounts_controller.py L232–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L232-L243) `AccountsController.get_supplier_hold_scope`; [accounts_controller.py L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L220) `AccountsController.ensure_supplier_is_not_blocked`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`; [accounts_controller.py L325–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L325-L325) `AccountsController.validate`

---

<a id="e-ctl-acc-009"></a>

### E-CTL-ACC-009 · Active supplier block

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Skip returns when the return field exists. For each distinct nonempty supplier in scope, enforce `on_hold` when `hold_type` is All or matches the requested category and `release_date` is absent or strictly later than today. Release day itself is clear.

**Conditions**

- Skip returns when the return field exists.
- For each distinct nonempty supplier in scope, enforce `on_hold` when `hold_type` is All or matches the requested category and `release_date` is absent or strictly later than today.

**Steps**

1. Skip returns when the return field exists.
2. For each distinct nonempty supplier in scope, enforce `on_hold` when `hold_type` is All or matches the requested category and `release_date` is absent or strictly later than today.
3. Release day itself is clear.

**Refused when**

- An active matching hold stops processing and identifies the blocked supplier.

**Edge cases**

- Skip returns when the return field exists.
- For each distinct nonempty supplier in scope, enforce `on_hold` when `hold_type` is All or matches the requested category and `release_date` is absent or strictly later than today.

**Evidence** [accounts_controller.py L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L220) `AccountsController.ensure_supplier_is_not_blocked`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`

---

<a id="e-ctl-acc-010"></a>

### E-CTL-ACC-010 · Allocate a return balance

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Only documents supporting `outstanding_amount` with `is_return` and `return_against` but neither `is_pos` nor `is_paid` qualify. If `update_outstanding_for_self` is already enabled, explain that clearing the option targets the original. Otherwise enable it only if the absolute nonzero `rounded_total` or fallback `grand_total` exceeds the original outstanding. In either notification mention later reconciliation. Equality alone changes nothing.

**Conditions**

- Only documents supporting `outstanding_amount` with `is_return` and `return_against` but neither `is_pos` nor `is_paid` qualify.
- If `update_outstanding_for_self` is already enabled, explain that clearing the option targets the original.
- Otherwise enable it only if the absolute nonzero `rounded_total` or fallback `grand_total` exceeds the original outstanding.
- In either notification mention later reconciliation.

**Steps**

1. Only documents supporting `outstanding_amount` with `is_return` and `return_against` but neither `is_pos` nor `is_paid` qualify.
2. If `update_outstanding_for_self` is already enabled, explain that clearing the option targets the original.
3. Otherwise enable it only if the absolute nonzero `rounded_total` or fallback `grand_total` exceeds the original outstanding.
4. In either notification mention later reconciliation.
5. Equality alone changes nothing.

**Edge cases**

- Otherwise enable it only if the absolute nonzero `rounded_total` or fallback `grand_total` exceeds the original outstanding.

**Evidence** [accounts_controller.py L245–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L245-L284) `AccountsController.validate_against_voucher_outstanding`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-011"></a>

### E-CTL-ACC-011 · Validation entry sequence

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Synchronize mapped discounts first. Check nonzero quantities except on returns or debit notes and separately check stock-updating returns of Sales Invoice, Purchase Invoice and POS Invoice. Flag explicit zero rates. Fill missing values in validation mode only with an action other than `update_after_submit`. Validate the price list, clean bundles on submit, then check supplier holds, fiscal date and party accounts.

**Conditions**

- Check nonzero quantities except on returns or debit notes and separately check stock-updating returns of Sales Invoice, Purchase Invoice and POS Invoice.
- Flag explicit zero rates.
- Fill missing values in validation mode only with an action other than `update_after_submit`.
- Validate the price list, clean bundles on submit, then check supplier holds, fiscal date and party accounts.

**Steps**

1. Synchronize mapped discounts first.
2. Check nonzero quantities except on returns or debit notes and separately check stock-updating returns of Sales Invoice, Purchase Invoice and POS Invoice.
3. Flag explicit zero rates.
4. Fill missing values in validation mode only with an action other than `update_after_submit`.
5. Validate the price list, clean bundles on submit, then check supplier holds, fiscal date and party accounts.

**Edge cases**

- Check nonzero quantities except on returns or debit notes and separately check stock-updating returns of Sales Invoice, Purchase Invoice and POS Invoice.
- Flag explicit zero rates.
- Fill missing values in validation mode only with an action other than `update_after_submit`.

**Evidence** [accounts_controller.py L303–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L303-L328) `AccountsController.validate`

---

<a id="e-ctl-acc-012"></a>

### E-CTL-ACC-012 · Prepare invoice taxes

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For sales and purchase invoices validate return quantities or, for ordinary invoices, clear stale deferrals and validate service dates. Then check intercompany links, currency and internal transfer rules, disable applicable pricing and inclusive taxes, set incoming rates, initialize internal values and check original outstanding. Check template availability and account company only with a `taxes_and_charges` field. Populate taxes afterwards.

**Conditions**

- For sales and purchase invoices validate return quantities or, for ordinary invoices, clear stale deferrals and validate service dates.
- Check template availability and account company only with a `taxes_and_charges` field.

**Steps**

1. For sales and purchase invoices validate return quantities or, for ordinary invoices, clear stale deferrals and validate service dates.
2. Then check intercompany links, currency and internal transfer rules, disable applicable pricing and inclusive taxes, set incoming rates, initialize internal values and check original outstanding.
3. Check template availability and account company only with a `taxes_and_charges` field.
4. Populate taxes afterwards.

**Edge cases**

- For sales and purchase invoices validate return quantities or, for ordinary invoices, clear stale deferrals and validate service dates.

**Evidence** [accounts_controller.py L329–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L353) `AccountsController.validate`

---

<a id="e-ctl-acc-013"></a>

### E-CTL-ACC-013 · Base total floor

`validation` · trigger `validate` · applies to Accounts transactions · confidence medium

Only with currency metadata, calculate totals with advances and validate applied pricing on save or submit. Require `base_grand_total` at least zero except for flagged returns or Sales Order and Purchase Order with their respective negative-rate option. Then delegate return validation.

**Conditions**

- Only with currency metadata, calculate totals with advances and validate applied pricing on save or submit.
- Require `base_grand_total` at least zero except for flagged returns or Sales Order and Purchase Order with their respective negative-rate option.
- Then delegate return validation.
- The total floor applies when the document has currency metadata, the return exemption is absent and no order setting permits a negative total.

**Steps**

1. Only with currency metadata, calculate totals with advances and validate applied pricing on save or submit.
2. Require `base_grand_total` at least zero except for flagged returns or Sales Order and Purchase Order with their respective negative-rate option.
3. Then delegate return validation.

**Settings**

- Selling Settings.`allow_negative_rates_for_items` exempts Sales Order.
- Buying Settings.`allow_negative_rates_for_items` exempts Purchase Order.

**Refused when**

- A negative company total outside these exceptions fails the minimum value check.

**Edge cases**

- Require `base_grand_total` at least zero except for flagged returns or Sales Order and Purchase Order with their respective negative-rate option.
- Then delegate return validation.

**Open questions**

- Which remaining item and serial restrictions does the separate return controller enforce?

**Evidence** [accounts_controller.py L355–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L364) `AccountsController.validate`; [accounts_controller.py L286–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L286-L301) `AccountsController.is_negative_grand_total_allowed`; [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`

---

<a id="e-ctl-acc-014"></a>

### E-CTL-ACC-014 · Advance reference completeness

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

After schedule, party, restricted item, currency, party currency and return account checks, inspect every advance on Purchase Invoice and Sales Invoice. Require both `reference_type` and `reference_name`. This check alone does not verify existence.

**Conditions**

- After schedule, party, restricted item, currency, party currency and return account checks, inspect every advance on Purchase Invoice and Sales Invoice.
- Require both `reference_type` and `reference_name`.

**Steps**

1. After schedule, party, restricted item, currency, party currency and return account checks, inspect every advance on Purchase Invoice and Sales Invoice.
2. Require both `reference_type` and `reference_name`.
3. This check alone does not verify existence.

**Refused when**

- Report all incomplete row indices together and request valid journal or payment references.

**Edge cases**

- After schedule, party, restricted item, currency, party currency and return account checks, inspect every advance on Purchase Invoice and Sales Invoice.

**Evidence** [accounts_controller.py L366–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L366-L383) `AccountsController.validate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-015"></a>

### E-CTL-ACC-015 · Finish validation

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For sales and purchase invoices set advance differences, validate deferral accounts and set intercompany accounts. Calculate paid amounts for Purchase Invoice only. Run regional and electronic invoicing checks under the temporary company context. Apply transaction pricing except on Material Request or when `ignore_pricing_rule` is set. Finish with amounts in words, letterhead, accounting dimensions, party links and company addresses.

**Conditions**

- For sales and purchase invoices set advance differences, validate deferral accounts and set intercompany accounts.
- Calculate paid amounts for Purchase Invoice only.
- Apply transaction pricing except on Material Request or when `ignore_pricing_rule` is set.
- Finish with amounts in words, letterhead, accounting dimensions, party links and company addresses.

**Steps**

1. For sales and purchase invoices set advance differences, validate deferral accounts and set intercompany accounts.
2. Calculate paid amounts for Purchase Invoice only.
3. Run regional and electronic invoicing checks under the temporary company context.
4. Apply transaction pricing except on Material Request or when `ignore_pricing_rule` is set.
5. Finish with amounts in words, letterhead, accounting dimensions, party links and company addresses.

**Porting notes**

- Preserve call order because later operations read the document after earlier changes.

**Evidence** [accounts_controller.py L385–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L385-L404) `AccountsController.validate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-016"></a>

### E-CTL-ACC-016 · Company address ownership

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation, Supplier Quotation, Purchase Receipt, Delivery Note · confidence high

For Quotation, Sales Order, Delivery Note and Sales Invoice check `dispatch_address_name` and `company_address`. For Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation check `billing_address` and `shipping_address`. Skip dispatch or shipping only on sales or purchase orders or invoices with any `delivered_by_supplier` row. Each remaining populated address needs an Address Dynamic Link to this Company.

**Conditions**

- For Quotation, Sales Order, Delivery Note and Sales Invoice check `dispatch_address_name` and `company_address`.
- For Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation check `billing_address` and `shipping_address`.
- Skip dispatch or shipping only on sales or purchase orders or invoices with any `delivered_by_supplier` row.

**Steps**

1. For Quotation, Sales Order, Delivery Note and Sales Invoice check `dispatch_address_name` and `company_address`.
2. For Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation check `billing_address` and `shipping_address`.
3. Skip dispatch or shipping only on sales or purchase orders or invoices with any `delivered_by_supplier` row.
4. Each remaining populated address needs an Address Dynamic Link to this Company.

**Refused when**

- Reject a missing company link and identify the address field and company.

**Edge cases**

- Skip dispatch or shipping only on sales or purchase orders or invoices with any `delivered_by_supplier` row.

**Evidence** [accounts_controller.py L406–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L406-L446) `AccountsController.validate_company_linked_addresses`; [accounts_controller.py L449–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L449-L450) `AccountsController.is_drop_ship`

---

<a id="e-ctl-acc-017"></a>

### E-CTL-ACC-017 · Enabled price list

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Prefer `selling_price_list` when set, otherwise `buying_price_list`. Skip an empty selection. A return may keep the identical list from its named submitted original even if disabled or incompatible. Otherwise require an enabled record, including for internal transfers.

**Conditions**

- Prefer `selling_price_list` when set, otherwise `buying_price_list`.
- Skip an empty selection.
- A return may keep the identical list from its named submitted original even if disabled or incompatible.
- Otherwise require an enabled record, including for internal transfers.

**Steps**

1. Prefer `selling_price_list` when set, otherwise `buying_price_list`.
2. Skip an empty selection.
3. A return may keep the identical list from its named submitted original even if disabled or incompatible.
4. Otherwise require an enabled record, including for internal transfers.

**Refused when**

- Report a missing or disabled list as inactive and identify it.

**Edge cases**

- Prefer `selling_price_list` when set, otherwise `buying_price_list`.
- Skip an empty selection.
- A return may keep the identical list from its named submitted original even if disabled or incompatible.
- Otherwise require an enabled record, including for internal transfers.

**Evidence** [accounts_controller.py L452–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L452-L487) `AccountsController.validate_price_list`

---

<a id="e-ctl-acc-018"></a>

### E-CTL-ACC-018 · Price list direction

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

An enabled list must support selling when `selling_price_list` is populated or buying when only `buying_price_list` is populated. Internal transfers bypass direction. A return keeping the exact list from the referenced submitted document also bypasses direction.

**Conditions**

- An enabled list must support selling when `selling_price_list` is populated or buying when only `buying_price_list` is populated.
- A return keeping the exact list from the referenced submitted document also bypasses direction.

**Steps**

1. An enabled list must support selling when `selling_price_list` is populated or buying when only `buying_price_list` is populated.
2. Internal transfers bypass direction.
3. A return keeping the exact list from the referenced submitted document also bypasses direction.

**Refused when**

- Reject an incompatible enabled list and indicate the required transaction side.

**Edge cases**

- A return keeping the exact list from the referenced submitted document also bypasses direction.

**Evidence** [accounts_controller.py L452–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L452-L481) `AccountsController.validate_price_list`; [accounts_controller.py L489–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L489-L497) `AccountsController.validate_price_list`

---

<a id="e-ctl-acc-019"></a>

### E-CTL-ACC-019 · Letterhead

`defaulting` · trigger `validate` · applies to Accounts transactions · confidence high

Only if `letter_head` exists and is blank, take `default_letter_head` from the company. Preserve an existing choice.

**Conditions**

- Only if `letter_head` exists and is blank, take `default_letter_head` from the company.
- Preserve an existing choice.

**Edge cases**

- Preserve an existing choice.

**Evidence** [accounts_controller.py L499–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L499-L501) `AccountsController.set_default_letter_head`

---

<a id="e-ctl-acc-020"></a>

### E-CTL-ACC-020 · Reset draft progress

`state` · trigger `validate` · applies to Accounts transactions · confidence high

On drafts only, set `billed_amt` and `delivered_qty` to zero on each item wherever those fields exist. Leave other states alone.

**Conditions**

- On drafts only, set `billed_amt` and `delivered_qty` to zero on each item wherever those fields exist.

**Edge cases**

- On drafts only, set `billed_amt` and `delivered_qty` to zero on each item wherever those fields exist.

**Evidence** [accounts_controller.py L503–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L503-L511) `AccountsController.init_internal_values`

---

<a id="e-ctl-acc-021"></a>

### E-CTL-ACC-021 · Cancellation extension

`validation` · trigger `before_cancel` · applies to Accounts transactions · confidence high

Before cancellation invoke `validate_einvoice_fields` on the current document.

**Conditions**

- Before cancellation invoke `validate_einvoice_fields` on the current document.

**Evidence** [accounts_controller.py L513–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L513-L514) `AccountsController.before_cancel`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-022"></a>

### E-CTL-ACC-022 · Remove unreconciliation allocations

`state` · trigger `on_trash` · applies to Accounts transactions · confidence high

On deletion group Unreconcile Payment Entries matching reference type and name by parent. Remove matching allocations by row name and save each affected parent bypassing permissions, links and submitted-update validation.

**Conditions**

- On deletion group Unreconcile Payment Entries matching reference type and name by parent.

**Evidence** [accounts_controller.py L516–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L516-L537) `AccountsController._remove_references_in_unreconcile`

---

<a id="e-ctl-acc-023"></a>

### E-CTL-ACC-023 · Delete unreconciliation records

`state` · trigger `on_trash` · applies to Accounts transactions · confidence high

Delete every Unreconcile Payment with `voucher_no` equal to the deleted name, cancelling submitted records first. This lookup has no voucher type restriction.

**Conditions**

- Delete every Unreconcile Payment with `voucher_no` equal to the deleted name, cancelling submitted records first.

**Steps**

1. Delete every Unreconcile Payment with `voucher_no` equal to the deleted name, cancelling submitted records first.
2. This lookup has no voucher type restriction.

**Evidence** [accounts_controller.py L539–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L539-L545) `AccountsController._remove_references_in_unreconcile`

---

<a id="e-ctl-acc-024"></a>

### E-CTL-ACC-024 · Cancelled repost dependency

`validation` · trigger `on_trash` · applies to Accounts transactions · confidence high

Before cleaning each of the payment and accounting repost item tables, check cancelled rows by voucher type and name.

**Conditions**

- Before cleaning each of the payment and accounting repost item tables, check cancelled rows by voucher type and name.

**Refused when**

- If any exist, block deletion and link the parents that must be removed first.

**Evidence** [accounts_controller.py L547–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L547-L568) `AccountsController._remove_references_in_repost_doctypes`

**Audit** round 2: faithful

---

<a id="e-ctl-acc-025"></a>

### E-CTL-ACC-025 · Detach repost rows

`state` · trigger `on_trash` · applies to Accounts transactions · confidence high

Group matching voucher rows by parent type and name. Remove payment repost children from `repost_vouchers` and the others from vouchers by child name. Save affected parents bypassing permissions, links and submitted-update checks.

**Steps**

1. Group matching voucher rows by parent type and name.
2. Remove payment repost children from `repost_vouchers` and the others from vouchers by child name.
3. Save affected parents bypassing permissions, links and submitted-update checks.

**Evidence** [accounts_controller.py L570–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L570-L593) `AccountsController._remove_references_in_repost_doctypes`

---

<a id="e-ctl-acc-026"></a>

### E-CTL-ACC-026 · Advance ledger cleanup

`posting` · trigger `on_trash` · applies to Accounts transactions · confidence high

During voucher deletion perform this step only with Accounts Settings.`delete_linked_ledger_entries` enabled. Combine receivable and payable advance types from the registered hooks. Delete advance ledger entries matching the voucher type and number. Only for recognized advance payment types also delete entries referencing it as the opposing voucher.

**Conditions**

- During voucher deletion perform this step only with Accounts Settings.`delete_linked_ledger_entries` enabled.
- Only for recognized advance payment types also delete entries referencing it as the opposing voucher.

**Steps**

1. During voucher deletion perform this step only with Accounts Settings.`delete_linked_ledger_entries` enabled.
2. Combine receivable and payable advance types from the registered hooks.
3. Delete advance ledger entries matching the voucher type and number.
4. Only for recognized advance payment types also delete entries referencing it as the opposing voucher.

**Settings**

- Accounts Settings.`delete_linked_ledger_entries` enables ledger cleanup.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | No debit | No credit | Delete matching advance rows | Delete matching advance rows on voucher deletion. |

**Evidence** [accounts_controller.py L595–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L602) `AccountsController._remove_advance_payment_ledger_entries`; [accounts_controller.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3624-L3625) `AccountsController.get_advance_payment_doctypes`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [accounts_controller.py L618–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L618-L641) `AccountsController.on_trash`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-ctl-acc-027"></a>

### E-CTL-ACC-027 · Immutable deletion barrier

`validation` · trigger `on_trash` · applies to Accounts transactions · confidence high

At deletion, check cancelled status before any cleanup. If allowed, clean repost references, unreconciliation references and serial or batch data in that order.

**Conditions**

- At deletion, check cancelled status before any cleanup.
- If allowed, clean repost references, unreconciliation references and serial or batch data in that order.

**Steps**

1. At deletion, check cancelled status before any cleanup.
2. If allowed, clean repost references, unreconciliation references and serial or batch data in that order.

**Settings**

- Accounts Settings.`enable_immutable_ledger` blocks deletion of cancelled transactions.

**Refused when**

- Refuse deletion of a cancelled voucher under immutable accounting and explain the restriction.

**Evidence** [accounts_controller.py L604–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L615) `AccountsController.on_trash`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-028"></a>

### E-CTL-ACC-028 · Delete linked entries

`posting` · trigger `on_trash` · applies to Accounts transactions · confidence high

Without Accounts Settings.`delete_linked_ledger_entries` skip ledger deletion. Otherwise first delete linked cancelled system exchange journals for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, matching cancelled account references to the voucher. Delete payment ledger rows by voucher type and number or by matching opposing type and number with the delink flag, comparing the combined opposing expression to unity. Delete general and stock ledger rows by voucher type and number, then advance rows by the same key. For types registered for receivable or payable advances also delete advance rows by opposing type and number.

**Conditions**

- Without Accounts Settings.`delete_linked_ledger_entries` skip ledger deletion.
- Otherwise first delete linked cancelled system exchange journals for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, matching cancelled account references to the voucher.
- Delete payment ledger rows by voucher type and number or by matching opposing type and number with the delink flag, comparing the combined opposing expression to unity.
- For types registered for receivable or payable advances also delete advance rows by opposing type and number.

**Steps**

1. Without Accounts Settings.`delete_linked_ledger_entries` skip ledger deletion.
2. Otherwise first delete linked cancelled system exchange journals for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry, matching cancelled account references to the voucher.
3. Delete payment ledger rows by voucher type and number or by matching opposing type and number with the delink flag, comparing the combined opposing expression to unity.
4. Delete general and stock ledger rows by voucher type and number, then advance rows by the same key.
5. For types registered for receivable or payable advances also delete advance rows by opposing type and number.

**Settings**

- Accounts Settings.`delete_linked_ledger_entries` enables ledger cleanup.

**Porting notes**

- Confirm query builder grouping because the comparison to unity follows the combined against-voucher expression.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | No debit | No credit | Remove matching records | Deletion is distinct from cancellation. |
| general | No debit | No credit | Remove matching records | Deletion is distinct from cancellation. |
| stock | No debit | No credit | Remove matching records | Deletion is distinct from cancellation. |
| payment | No debit | No credit | Delete matching advance rows | Delete matching advance rows on voucher deletion. |

**Evidence** [accounts_controller.py L618–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L618-L641) `AccountsController.on_trash`; [accounts_controller.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3624-L3625) `AccountsController.get_advance_payment_doctypes`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [accounts_controller.py L595–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L602) `AccountsController._remove_advance_payment_ledger_entries`; [utils.py L897–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L919) `delete_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-029"></a>

### E-CTL-ACC-029 · Batch cleanup

`state` · trigger `called-by:AccountsController.remove_bundle_for_non_stock_invoices` · applies to Accounts transactions · confidence high

Delete serial and batch bundles for this voucher type and number unless submitted. Delete every Batch referencing the same document regardless of status.

**Conditions**

- Delete serial and batch bundles for this voucher type and number unless submitted.

**Evidence** [accounts_controller.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L643-L656) `AccountsController.remove_serial_and_batch_bundle`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-030"></a>

### E-CTL-ACC-030 · Dimension ownership

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Check Project, Cost Center and every Accounting Dimension whose document type has a company field on the header and all children. Read the normalized dimension field and compare the cached company only for populated values with a company.

**Conditions**

- Check Project, Cost Center and every Accounting Dimension whose document type has a company field on the header and all children.
- Read the normalized dimension field and compare the cached company only for populated values with a company.

**Refused when**

- Reject a different owner and identify the dimension, value and expected company.

**Evidence** [accounts_controller.py L658–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L658-L673) `AccountsController.validate_company_in_accounting_dimension`; [accounts_controller.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L675-L689) `AccountsController.validate_company`

---

<a id="e-ctl-acc-031"></a>

### E-CTL-ACC-031 · Party address links

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Only with party type and name, check `customer_address` and `shipping_address_name` for Customer or `supplier_address` alone for Supplier. Compare supplied values with Address Dynamic Links to that party, billing first.

**Conditions**

- Only with party type and name, check `customer_address` and `shipping_address_name` for Customer or `supplier_address` alone for Supplier.
- Compare supplied values with Address Dynamic Links to that party, billing first.

**Steps**

1. Only with party type and name, check `customer_address` and `shipping_address_name` for Customer or `supplier_address` alone for Supplier.
2. Compare supplied values with Address Dynamic Links to that party, billing first.

**Refused when**

- Reject an unrelated billing address and identify the party.
- If billing passes, reject an unrelated shipping address and identify the party.

**Evidence** [accounts_controller.py L691–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L691-L705) `AccountsController.validate_party_address_and_contact`; [accounts_controller.py L709–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L709-L719) `AccountsController.validate_party_address`

---

<a id="e-ctl-acc-032"></a>

### E-CTL-ACC-032 · Party contact link

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

When party type, party and `contact_person` exist, require a Contact Dynamic Link to that party. Skip empty contacts.

**Conditions**

- When party type, party and `contact_person` exist, require a Contact Dynamic Link to that party.
- Skip empty contacts.

**Refused when**

- Reject an unlinked contact as belonging outside the selected party.

**Edge cases**

- Skip empty contacts.

**Evidence** [accounts_controller.py L691–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L691-L695) `AccountsController.validate_party_address_and_contact`; [accounts_controller.py L707–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L707-L707) `AccountsController.validate_party_address_and_contact`; [accounts_controller.py L721–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L721-L729) `AccountsController.validate_party_contact`

---

<a id="e-ctl-acc-033"></a>

### E-CTL-ACC-033 · Return posting account

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

For linked returns only, compare `debit_to` on Sales Invoice or `credit_to` on Purchase Invoice with the corresponding original value.

**Conditions**

- For linked returns only, compare `debit_to` on Sales Invoice or `credit_to` on Purchase Invoice with the corresponding original value.

**Refused when**

- Require the original account on mismatch and identify the source invoice.

**Edge cases**

- For linked returns only, compare `debit_to` on Sales Invoice or `credit_to` on Purchase Invoice with the corresponding original value.

**Evidence** [accounts_controller.py L731–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L731-L744) `AccountsController.validate_return_against_account`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-034"></a>

### E-CTL-ACC-034 · Deferred account fallback

`defaulting` · trigger `validate` · applies to Accounts transactions · confidence high

For an invoice item with either deferral flag set, select the deferred account according to the invoice type. Use `deferred_revenue_account` on sales and `deferred_expense_account` on purchases. Keep a populated account. For a missing account, look up the company field formed by prepending `default_` to the selected field name.

**Conditions**

- The invoice item has at least one deferral flag set.
- The company lookup runs only when the selected item account is empty.

**Refused when**

- If neither source supplies an account, identify the row and request a row or company account.

**Edge cases**

- An item without deferral bypasses this check.

**Evidence** [accounts_controller.py L746–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L746-L765) `AccountsController.validate_deferred_income_expense_account`

---

<a id="e-ctl-acc-035"></a>

### E-CTL-ACC-035 · Repeat interval

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Compare `from_date` and `to_date` as dates only when both exist. Equal dates are allowed.

**Conditions**

- Compare `from_date` and `to_date` as dates only when both exist.

**Refused when**

- Reject a reversed repeat period and explain that its end is too early.

**Evidence** [accounts_controller.py L767–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L767-L769) `AccountsController.validate_auto_repeat_subscription_dates`

---

<a id="e-ctl-acc-036"></a>

### E-CTL-ACC-036 · Clear obsolete deferrals

`state` · trigger `validate` · applies to Accounts transactions · confidence high

On nonreturn sales and purchase invoices clear `service_start_date`, `service_end_date`, `service_stop_date` and the corresponding deferred revenue or expense account when neither deferral flag is enabled. Preserve enabled rows.

**Conditions**

- On nonreturn sales and purchase invoices clear `service_start_date`, `service_end_date`, `service_stop_date` and the corresponding deferred revenue or expense account when neither deferral flag is enabled.
- Preserve enabled rows.

**Edge cases**

- Preserve enabled rows.

**Evidence** [accounts_controller.py L329–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L334) `AccountsController.validate`; [accounts_controller.py L771–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L771-L786) `AccountsController.clear_stale_deferred_fields`

---

<a id="e-ctl-acc-037"></a>

### E-CTL-ACC-037 · Service period

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

On nonreturn sales and purchase invoices check items with either deferral enabled. Require both service dates and an end at least as late as both start and posting date.

**Conditions**

- On nonreturn sales and purchase invoices check items with either deferral enabled.
- Require both service dates and an end at least as late as both start and posting date.

**Refused when**

- Identify the row lacking either service boundary.
- Reject a start later than the end for that row.
- Reject a service end earlier than invoice posting.

**Evidence** [accounts_controller.py L329–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L334) `AccountsController.validate`; [accounts_controller.py L788–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L788-L806) `AccountsController.validate_deferred_start_and_end_date`

---

<a id="e-ctl-acc-038"></a>

### E-CTL-ACC-038 · Reset invoice schedule

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Clear `payment_terms_template` and `payment_schedule` for returns, paid purchase invoices, point-of-sale sales invoices or opening documents marked Yes. Only returns exit the invoice schedule routine immediately.

**Conditions**

- Clear `payment_terms_template` and `payment_schedule` for returns, paid purchase invoices, point-of-sale sales invoices or opening documents marked Yes.
- Only returns exit the invoice schedule routine immediately.

**Edge cases**

- Clear `payment_terms_template` and `payment_schedule` for returns, paid purchase invoices, point-of-sale sales invoices or opening documents marked Yes.
- Only returns exit the invoice schedule routine immediately.

**Evidence** [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`

---

<a id="e-ctl-acc-039"></a>

### E-CTL-ACC-039 · Invoice schedule sequence

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For nonreturns validate existing schedule dates, set the schedule and derive the due date. Skip amount and due-date validation when `ignore_default_payment_terms_template` is set. Still check advances.

**Conditions**

- For nonreturns validate existing schedule dates, set the schedule and derive the due date.
- Skip amount and due-date validation when `ignore_default_payment_terms_template` is set.

**Steps**

1. For nonreturns validate existing schedule dates, set the schedule and derive the due date.
2. Skip amount and due-date validation when `ignore_default_payment_terms_template` is set.
3. Still check advances.

**Edge cases**

- Skip amount and due-date validation when `ignore_default_payment_terms_template` is set.

**Evidence** [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`

---

<a id="e-ctl-acc-040"></a>

### E-CTL-ACC-040 · Other schedules

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For noninvoice schedule processing, build the schedule before validating dates and then amounts.

**Conditions**

- For noninvoice schedule processing, build the schedule before validating dates and then amounts.

**Evidence** [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`

---

<a id="e-ctl-acc-041"></a>

### E-CTL-ACC-041 · Schedule routing

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Route sales and purchase invoices to invoice schedule checks. Only Quotation, Purchase Order and Sales Order use the other schedule path.

**Conditions**

- Only Quotation, Purchase Order and Sales Order use the other schedule path.

**Evidence** [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`

---

<a id="e-ctl-acc-042"></a>

### E-CTL-ACC-042 · Repeat service boundaries

`calculation` · trigger `on_recurring` · applies to Accounts transactions · confidence high

Skip unless both periods have both dates. Pair items strictly by position and shift only populated reference service boundaries. Always map an exact old period end to the new end. Treat Monthly, Quarterly, Half-yearly and Yearly as mapped. Outside `month_map` shift by elapsed days. For mapped frequencies add whole months, preserving month ends and capping dates originally before the old end at the new end. Later dates are uncapped. If both resulting dates exist and the end precedes the start, set the end to the day after the new period ends.

**Conditions**

- Skip unless both periods have both dates.
- Pair items strictly by position and shift only populated reference service boundaries.
- Outside `month_map` shift by elapsed days.
- For mapped frequencies add whole months, preserving month ends and capping dates originally before the old end at the new end.
- If both resulting dates exist and the end precedes the start, set the end to the day after the new period ends.

**Steps**

1. Skip unless both periods have both dates.
2. Pair items strictly by position and shift only populated reference service boundaries.
3. Always map an exact old period end to the new end.
4. Treat Monthly, Quarterly, Half-yearly and Yearly as mapped.
5. Outside `month_map` shift by elapsed days.
6. For mapped frequencies add whole months, preserving month ends and capping dates originally before the old end at the new end.
7. Later dates are uncapped.
8. If both resulting dates exist and the end precedes the start, set the end to the day after the new period ends.

**Porting notes**

- Unequal list lengths fail strict pairing.

**Formula**

Month displacement = 12 × year difference + month difference. Day displacement = difference between period starts.

**Evidence** [accounts_controller.py L840–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L840-L856) `AccountsController.shift_service_dates`; [accounts_controller.py L874–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L874-L886) `AccountsController.shift_service_dates`; [accounts_controller.py L858–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L858-L872) `AccountsController.shift_service_dates.shift`; [auto_repeat.py L31–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L31-L31) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-043"></a>

### E-CTL-ACC-043 · Repeat date alignment

`calculation` · trigger `on_recurring` · applies to Accounts transactions · confidence high

Always map an exact old period end to the new end. Treat Monthly, Quarterly, Half-yearly and Yearly as mapped. Outside `month_map` shift by elapsed days. For mapped frequencies add whole months, preserving month ends and capping dates originally before the old end at the new end. Later dates are uncapped.

**Conditions**

- Outside `month_map` shift by elapsed days.
- For mapped frequencies add whole months, preserving month ends and capping dates originally before the old end at the new end.
- Later dates are uncapped.

**Steps**

1. Always map an exact old period end to the new end.
2. Treat Monthly, Quarterly, Half-yearly and Yearly as mapped.
3. Outside `month_map` shift by elapsed days.
4. For mapped frequencies add whole months, preserving month ends and capping dates originally before the old end at the new end.
5. Later dates are uncapped.

**Formula**

Shift = new start minus reference start in calendar months or days.

**Evidence** [accounts_controller.py L858–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L858-L872) `AccountsController.shift_service_dates.shift`; [accounts_controller.py L847–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L847-L855) `AccountsController.shift_service_dates`; [auto_repeat.py L31–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/automation/doctype/auto_repeat/auto_repeat.py#L31-L31) `<module>`

---

<a id="e-ctl-acc-044"></a>

### E-CTL-ACC-044 · Print preparation

`state` · trigger `before_print` · applies to Quotation, Supplier Quotation, Purchase Receipt, Delivery Note · confidence high

Render missing terms for drafts. For sales and purchase orders and invoices, Supplier Quotation, Purchase Receipt, Delivery Note and Quotation group items if `group_same_items` is set. Show and negate a nonzero `discount_amount` only with an existing empty taxes collection, otherwise hide it. Always apply item and tax print templates.

**Conditions**

- Render missing terms for drafts.
- For sales and purchase orders and invoices, Supplier Quotation, Purchase Receipt, Delivery Note and Quotation group items if `group_same_items` is set.
- Show and negate a nonzero `discount_amount` only with an existing empty taxes collection, otherwise hide it.

**Steps**

1. Render missing terms for drafts.
2. For sales and purchase orders and invoices, Supplier Quotation, Purchase Receipt, Delivery Note and Quotation group items if `group_same_items` is set.
3. Show and negate a nonzero `discount_amount` only with an existing empty taxes collection, otherwise hide it.
4. Always apply item and tax print templates.

**Edge cases**

- Render missing terms for drafts.
- Show and negate a nonzero `discount_amount` only with an existing empty taxes collection, otherwise hide it.

**Porting notes**

- The sign change mutates the document in memory.

**Evidence** [accounts_controller.py L888–913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L888-L913) `AccountsController.before_print`

---

<a id="e-ctl-acc-045"></a>

### E-CTL-ACC-045 · Render terms

`defaulting` · trigger `called-by:AccountsController.set_missing_terms_for_display` · applies to Accounts transactions · confidence high

If `tc_name` exists and terms are empty, render the selected terms using document data. In nonraising mode report template or type errors as orange alerts and leave terms empty.

**Conditions**

- If `tc_name` exists and terms are empty, render the selected terms using document data.
- In nonraising mode report template or type errors as orange alerts and leave terms empty.

**Refused when**

- By default a template or type error stops processing with the template identity and rendering cause.

**Edge cases**

- If `tc_name` exists and terms are empty, render the selected terms using document data.
- In nonraising mode report template or type errors as orange alerts and leave terms empty.

**Evidence** [accounts_controller.py L915–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L935) `AccountsController.set_missing_terms`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-046"></a>

### E-CTL-ACC-046 · Display permissions

`permission` · trigger `called-by:AccountsController.set_missing_terms_for_display` · applies to Accounts transactions · confidence high

Before printing a draft, try to render a selected template if terms are blank. When loading a draft with a company and blank terms, default a missing selection from company buying or selling terms and try only an enabled template for that side. Report template or type errors as orange alerts and leave terms empty. On permission failure remove only messages from this attempt and alert without blocking display.

**Conditions**

- Before printing a draft, try to render a selected template if terms are blank.
- When loading a draft with a company and blank terms, default a missing selection from company buying or selling terms and try only an enabled template for that side.
- On permission failure remove only messages from this attempt and alert without blocking display.

**Settings**

- Company `default_buying_terms` and `default_selling_terms` supply missing selections on the corresponding draft loads.

**Refused when**

- Template or type failures would block rendering in raising mode. Both display paths turn these failures into alerts.

**Evidence** [accounts_controller.py L937–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L937-L950) `AccountsController.set_missing_terms_for_display`; [accounts_controller.py L888–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L888-L890) `AccountsController.before_print`; [accounts_controller.py L915–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L935) `AccountsController.set_missing_terms`; [selling_controller.py L53–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L53-L58) `SellingController.onload`; [buying_controller.py L145–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L145-L150) `BuyingController.onload`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-047"></a>

### E-CTL-ACC-047 · Paid invoice amount

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Only act if `is_pos` or `is_paid` exists. If neither is true zero both paid fields. Otherwise require `cash_bank_account`. On a return with `grand_total` greater than `paid_amount`, replace payment with that total at payment precision. Otherwise default a zero payment against nonzero outstanding. Convert the result at base payment precision.

**Conditions**

- Only act if `is_pos` or `is_paid` exists.
- If neither is true zero both paid fields.
- Otherwise require `cash_bank_account`.
- On a return with `grand_total` greater than `paid_amount`, replace payment with that total at payment precision.
- Otherwise default a zero payment against nonzero outstanding.
- The paid branch requires a cash or bank account.

**Steps**

1. Only act if `is_pos` or `is_paid` exists.
2. If neither is true zero both paid fields.
3. Otherwise require `cash_bank_account`.
4. On a return with `grand_total` greater than `paid_amount`, replace payment with that total at payment precision.
5. Otherwise default a zero payment against nonzero outstanding.
6. Convert the result at base payment precision.

**Refused when**

- When a paid transaction lacks a cash or bank account, stop and explain why no payment can be made.

**Edge cases**

- If neither is true zero both paid fields.
- Otherwise require `cash_bank_account`.
- On a return with `grand_total` greater than `paid_amount`, replace payment with that total at payment precision.
- Otherwise default a zero payment against nonzero outstanding.

**Formula**

`base_paid_amount` = round(`paid_amount` × `conversion_rate`, `base_paid_amount` precision).

**Evidence** [accounts_controller.py L952–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L952-L976) `AccountsController.calculate_paid_amount`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-048"></a>

### E-CTL-ACC-048 · Settle remaining balance

`calculation` · trigger `called-by:AccountsController.calculate_paid_amount` · applies to Accounts transactions · confidence high

If party and invoice currencies match, round outstanding directly to payment precision. Otherwise divide by `conversion_rate` before rounding and multiply the rounded result back at base payment precision. Deduct the party-currency payment and round outstanding at its own precision.

**Conditions**

- If party and invoice currencies match, round outstanding directly to payment precision.
- Otherwise divide by `conversion_rate` before rounding and multiply the rounded result back at base payment precision.

**Steps**

1. If party and invoice currencies match, round outstanding directly to payment precision.
2. Otherwise divide by `conversion_rate` before rounding and multiply the rounded result back at base payment precision.
3. Deduct the party-currency payment and round outstanding at its own precision.

**Edge cases**

- Otherwise divide by `conversion_rate` before rounding and multiply the rounded result back at base payment precision.

**Porting notes**

- Division assumes a nonzero conversion rate.

**Formula**

`outstanding_amount` = round(previous outstanding − `paid_in_party_currency`, outstanding precision).

**Evidence** [accounts_controller.py L978–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L978-L995) `AccountsController.set_default_paid_amount`

---

<a id="e-ctl-acc-049"></a>

### E-CTL-ACC-049 · Explicit zero price

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Set `keep_zero_rate` only for a supplied nonnull numeric zero that was not previously marked `rate_left_out` and has zero `discount_percentage`, `discount_amount` and `margin_rate_or_amount`. Clear the flag otherwise.

**Conditions**

- Set `keep_zero_rate` only for a supplied nonnull numeric zero that was not previously marked `rate_left_out` and has zero `discount_percentage`, `discount_amount` and `margin_rate_or_amount`.
- Clear the flag otherwise.

**Edge cases**

- Set `keep_zero_rate` only for a supplied nonnull numeric zero that was not previously marked `rate_left_out` and has zero `discount_percentage`, `discount_amount` and `margin_rate_or_amount`.
- Clear the flag otherwise.

**Evidence** [accounts_controller.py L997–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L997-L1008) `AccountsController.flag_zero_rates_entered`

---

<a id="e-ctl-acc-050"></a>

### E-CTL-ACC-050 · Test dates

`defaulting` · trigger `validate` · applies to Accounts transactions · confidence high

In test mode only, set today on the first defined blank date field in `posting_date` then `transaction_date` order. Stop after one assignment.

**Conditions**

- In test mode only, set today on the first defined blank date field in `posting_date` then `transaction_date` order.
- Stop after one assignment.

**Steps**

1. In test mode only, set today on the first defined blank date field in `posting_date` then `transaction_date` order.
2. Stop after one assignment.

**Evidence** [accounts_controller.py L1010–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1010-L1015) `AccountsController.set_missing_values`

---

<a id="e-ctl-acc-051"></a>

### E-CTL-ACC-051 · Fresh advance allocation

`automation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

During validation run this calculation only with currency metadata. Unless `allocate_advances_automatically` is enabled on Sales Invoice without `is_pos` or Purchase Invoice without `is_paid`, calculate once with existing advances. Otherwise clear advances and calculate, then clear again and stop allocation for returns. On eligible nonreturns disable the unallocated search when `only_include_allocated_payments` is set. Allocate the smaller of each candidate amount and remaining rounded or fallback grand total less write-off, without a zero floor, using base amounts when party currency equals company currency and transaction amounts otherwise. Append even zero allocations and recalculate whenever rows exist. The journal lookup in [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198) omits reference filtering if both order names and the unallocated alternative are absent.

**Conditions**

- During validation run this calculation only with currency metadata.
- Unless `allocate_advances_automatically` is enabled on Sales Invoice without `is_pos` or Purchase Invoice without `is_paid`, calculate once with existing advances.
- Otherwise clear advances and calculate, then clear again and stop allocation for returns.
- On eligible nonreturns disable the unallocated search when `only_include_allocated_payments` is set.
- Allocate the smaller of each candidate amount and remaining rounded or fallback grand total less write-off, without a zero floor, using base amounts when party currency equals company currency and transaction amounts otherwise.
- The journal lookup in [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198) omits reference filtering if both order names and the unallocated alternative are absent.
- Recalculate a second time whenever at least one advance row was appended, even with zero allocation.

**Steps**

1. During validation run this calculation only with currency metadata.
2. Unless `allocate_advances_automatically` is enabled on Sales Invoice without `is_pos` or Purchase Invoice without `is_paid`, calculate once with existing advances.
3. Otherwise clear advances and calculate, then clear again and stop allocation for returns.
4. On eligible nonreturns disable the unallocated search when `only_include_allocated_payments` is set.
5. Allocate the smaller of each candidate amount and remaining rounded or fallback grand total less write-off, without a zero floor, using base amounts when party currency equals company currency and transaction amounts otherwise.
6. Append even zero allocations and recalculate whenever rows exist.
7. The journal lookup in [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198) omits reference filtering if both order names and the unallocated alternative are absent.

**Evidence** [accounts_controller.py L1017–1027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1017-L1027) `AccountsController.calculate_taxes_and_totals_with_advances`; [accounts_controller.py L1029–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1029-L1034) `AccountsController.should_allocate_advances`; [accounts_controller.py L1923–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1954) `AccountsController._set_advances`; [accounts_controller.py L1956–1963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1956-L1963) `AccountsController.get_amount_to_allocate`; [accounts_controller.py L4120–4175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4120-L4175) `get_advance_journal_entries`; [accounts_controller.py L355–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L356) `AccountsController.validate`; [accounts_controller.py L1994–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1994-L2013) `AccountsController.get_advance_entries`; [accounts_controller.py L4183–4199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4199) `get_advance_payment_entries`; [accounts_controller.py L4223–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4223-L4237) `get_advance_payment_entries`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-052"></a>

### E-CTL-ACC-052 · Sales totals extensions

`automation` · trigger `called-by:AccountsController.calculate_taxes_and_totals_with_advances` · applies to Accounts transactions · confidence high

Run tax and total calculation first. Only Sales Order, Delivery Note, Sales Invoice and POS Invoice then calculate commission followed by contribution.

**Conditions**

- Only Sales Order, Delivery Note, Sales Invoice and POS Invoice then calculate commission followed by contribution.

**Steps**

1. Run tax and total calculation first.
2. Only Sales Order, Delivery Note, Sales Invoice and POS Invoice then calculate commission followed by contribution.

**Evidence** [accounts_controller.py L1036–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1036-L1048) `AccountsController.calculate_taxes_and_totals`

---

<a id="e-ctl-acc-053"></a>

### E-CTL-ACC-053 · Fiscal date selection

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Prefer `posting_date` metadata to `transaction_date` and stop if the selected value is empty. Validate an explicit `fiscal_year` field against the date and company when supported, otherwise request the fiscal year for that company and date. Pass the date label for diagnostics.

**Conditions**

- Prefer `posting_date` metadata to `transaction_date` and stop if the selected value is empty.
- Validate an explicit `fiscal_year` field against the date and company when supported, otherwise request the fiscal year for that company and date.
- Pass the date label for diagnostics.

**Steps**

1. Prefer `posting_date` metadata to `transaction_date` and stop if the selected value is empty.
2. Validate an explicit `fiscal_year` field against the date and company when supported, otherwise request the fiscal year for that company and date.
3. Pass the date label for diagnostics.

**Edge cases**

- Prefer `posting_date` metadata to `transaction_date` and stop if the selected value is empty.
- Validate an explicit `fiscal_year` field against the date and company when supported, otherwise request the fiscal year for that company and date.

**Evidence** [accounts_controller.py L1050–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1050-L1073) `AccountsController.validate_date_with_fiscal_year`

---

<a id="e-ctl-acc-054"></a>

### E-CTL-ACC-054 · Separate trading accounts

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

On Sales Invoice compare every `income_account` with `debit_to`. On Purchase Invoice compare `expense_account` with `credit_to`. Other types skip this check.

**Conditions**

- On Sales Invoice compare every `income_account` with `debit_to`.
- On Purchase Invoice compare `expense_account` with `credit_to`.
- Other types skip this check.

**Steps**

1. On Sales Invoice compare every `income_account` with `debit_to`.
2. On Purchase Invoice compare `expense_account` with `credit_to`.
3. Other types skip this check.

**Refused when**

- Reject equality even for equal empty values and identify the row and conflicting accounts.

**Edge cases**

- Other types skip this check.

**Evidence** [accounts_controller.py L1075–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1075-L1096) `AccountsController.validate_party_accounts`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-055"></a>

### E-CTL-ACC-055 · Internal purchase origin

`validation` · trigger `validate` · applies to Purchase Invoice, Purchase Receipt · confidence high

Only nonreturn internal Purchase Invoice or Purchase Receipt needs at least one of `inter_company_reference`, `inter_company_invoice_reference` or `inter_company_order_reference`.

**Conditions**

- Only nonreturn internal Purchase Invoice or Purchase Receipt needs at least one of `inter_company_reference`, `inter_company_invoice_reference` or `inter_company_order_reference`.

**Refused when**

- If all are missing require creation through the internal outward document.

**Evidence** [accounts_controller.py L1098–1113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1098-L1113) `AccountsController.validate_inter_company_reference`

---

<a id="e-ctl-acc-056"></a>

### E-CTL-ACC-056 · Internal item origin

`validation` · trigger `validate` · applies to Purchase Invoice, Purchase Receipt · confidence high

For each nonreturn internal Purchase Receipt item require a Delivery Note Item link. For Purchase Invoice require a Sales Invoice Item link. Either accepts `delivery_note_packed_item` instead.

**Conditions**

- For each nonreturn internal Purchase Receipt item require a Delivery Note Item link.
- For Purchase Invoice require a Sales Invoice Item link.

**Steps**

1. For each nonreturn internal Purchase Receipt item require a Delivery Note Item link.
2. For Purchase Invoice require a Sales Invoice Item link.
3. Either accepts `delivery_note_packed_item` instead.

**Refused when**

- Reject a row missing both alternatives and identify its required source.

**Edge cases**

- Either accepts `delivery_note_packed_item` instead.

**Evidence** [accounts_controller.py L1098–1105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1098-L1105) `AccountsController.validate_inter_company_reference`; [accounts_controller.py L1115–1122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1115-L1122) `AccountsController.validate_inter_company_reference`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-057"></a>

### E-CTL-ACC-057 · Counterpart currency

`validation` · trigger `validate` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · confidence high

Pair sales with purchase invoices via `inter_company_invoice_reference`, orders via `inter_company_order_reference` and Delivery Note with Purchase Receipt via `inter_company_reference` in either direction. Skip unlisted types, missing links and empty counterpart currency.

**Conditions**

- Pair sales with purchase invoices via `inter_company_invoice_reference`, orders via `inter_company_order_reference` and Delivery Note with Purchase Receipt via `inter_company_reference` in either direction.
- Skip unlisted types, missing links and empty counterpart currency.

**Steps**

1. Pair sales with purchase invoices via `inter_company_invoice_reference`, orders via `inter_company_order_reference` and Delivery Note with Purchase Receipt via `inter_company_reference` in either direction.
2. Skip unlisted types, missing links and empty counterpart currency.

**Refused when**

- If currencies differ require the counterpart currency and identify the linked document.

**Edge cases**

- Skip unlisted types, missing links and empty counterpart currency.

**Evidence** [accounts_controller.py L1124–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1124-L1139) `AccountsController.validate_inter_company_currency`; [accounts_controller.py L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L123-L130) `<module>`

---

<a id="e-ctl-acc-058"></a>

### E-CTL-ACC-058 · Internal rate scope

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Only for internal customer or supplier sales or purchase orders and invoices with rate matching enabled and the corresponding intercompany reference, check against the opposite document type. Use the opposite order or invoice link and item link fields.

**Conditions**

- Only for internal customer or supplier sales or purchase orders and invoices with rate matching enabled and the corresponding intercompany reference, check against the opposite document type.

**Steps**

1. Only for internal customer or supplier sales or purchase orders and invoices with rate matching enabled and the corresponding intercompany reference, check against the opposite document type.
2. Use the opposite order or invoice link and item link fields.

**Settings**

- Accounts Settings.`maintain_same_internal_transaction_rate` enables this comparison.

**Evidence** [accounts_controller.py L1141–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1141-L1150) `AccountsController.validate_internal_transaction`; [accounts_controller.py L1152–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1152-L1171) `AccountsController.validate_internal_transaction_based_on_voucher_type`

---

<a id="e-ctl-acc-059"></a>

### E-CTL-ACC-059 · Rate override

`permission` · trigger `validate` · applies to Accounts transactions · confidence high

For each linked row with a known reference rate compare the absolute difference after rounding the difference to row rate precision. Below 0.01 do nothing. At or above that threshold warn per row unless the action is Stop. For Stop silently allow users holding the configured role, otherwise accumulate violations. Use the invoice header reference for invoices and row document reference otherwise.

**Conditions**

- For each linked row with a known reference rate compare the absolute difference after rounding the difference to row rate precision.
- Below 0.01 do nothing.
- At or above that threshold warn per row unless the action is Stop.
- For Stop silently allow users holding the configured role, otherwise accumulate violations.
- Use the invoice header reference for invoices and row document reference otherwise.
- The absolute rate difference after row rounding must reach 0.01.

**Settings**

- Accounts Settings.`maintain_same_rate_action` selects Stop or warning.
- Accounts Settings.`role_to_override_stop_action` permits bypass via current user role membership.

**Refused when**

- After checking all rows block unauthorized Stop mismatches with row, source and both rates.

**Edge cases**

- For Stop silently allow users holding the configured role, otherwise accumulate violations.
- Use the invoice header reference for invoices and row document reference otherwise.

**Evidence** [accounts_controller.py L1173–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1173-L1224) `AccountsController.validate_line_items`

---

<a id="e-ctl-acc-060"></a>

### E-CTL-ACC-060 · Internal pricing suppression

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Only for an internal transfer with `ignore_pricing_rule` unset, enable it and alert the user that pricing rules were disabled.

**Conditions**

- Only for an internal transfer with `ignore_pricing_rule` unset, enable it and alert the user that pricing rules were disabled.

**Evidence** [accounts_controller.py L1226–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1226-L1232) `AccountsController.disable_pricing_rule_on_internal_transfer`

---

<a id="e-ctl-acc-061"></a>

### E-CTL-ACC-061 · Remove inclusive taxes

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Only on internal transfers clear `included_in_print_rate` on every marked tax and alert once if anything changed.

**Conditions**

- Only on internal transfers clear `included_in_print_rate` on every marked tax and alert once if anything changed.

**Evidence** [accounts_controller.py L1234–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1234-L1248) `AccountsController.disable_tax_included_prices_for_internal_transfer`

---

<a id="e-ctl-acc-062"></a>

### E-CTL-ACC-062 · Invoice due date basis

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip point-of-sale and noninvoice types. Use `posting_date` for Sales Invoice and `bill_date` falling back to `posting_date` for Purchase Invoice. During import lift an earlier `due_date` to that basis. Otherwise delegate with basis, due date, purchase bill date if applicable, terms template and type.

**Conditions**

- Skip point-of-sale and noninvoice types.
- Use `posting_date` for Sales Invoice and `bill_date` falling back to `posting_date` for Purchase Invoice.
- During import lift an earlier `due_date` to that basis.
- Otherwise delegate with basis, due date, purchase bill date if applicable, terms template and type.

**Steps**

1. Skip point-of-sale and noninvoice types.
2. Use `posting_date` for Sales Invoice and `bill_date` falling back to `posting_date` for Purchase Invoice.
3. During import lift an earlier `due_date` to that basis.
4. Otherwise delegate with basis, due date, purchase bill date if applicable, terms template and type.

**Edge cases**

- Skip point-of-sale and noninvoice types.
- Otherwise delegate with basis, due date, purchase bill date if applicable, terms template and type.

**Evidence** [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`

---

<a id="e-ctl-acc-063"></a>

### E-CTL-ACC-063 · Price list exchange

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

With currency metadata use selling for a case-insensitive selling argument and buying otherwise. If that list field exists and is populated fetch its currency. Set `plc_conversion_rate` to unity for company currency. For a list currency different from the transaction currency fetch a directional company rate only if absent or a known previous list currency changed. Use posting date when defined by metadata, otherwise transaction date.

**Conditions**

- With currency metadata use selling for a case-insensitive selling argument and buying otherwise.
- If that list field exists and is populated fetch its currency.
- Set `plc_conversion_rate` to unity for company currency.
- For a list currency different from the transaction currency fetch a directional company rate only if absent or a known previous list currency changed.
- Use posting date when defined by metadata, otherwise transaction date.

**Steps**

1. With currency metadata use selling for a case-insensitive selling argument and buying otherwise.
2. If that list field exists and is populated fetch its currency.
3. Set `plc_conversion_rate` to unity for company currency.
4. For a list currency different from the transaction currency fetch a directional company rate only if absent or a known previous list currency changed.
5. Use posting date when defined by metadata, otherwise transaction date.

**Edge cases**

- With currency metadata use selling for a case-insensitive selling argument and buying otherwise.
- For a list currency different from the transaction currency fetch a directional company rate only if absent or a known previous list currency changed.
- Use posting date when defined by metadata, otherwise transaction date.

**Evidence** [accounts_controller.py L1275–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1275-L1306) `AccountsController.set_price_list_currency`

---

<a id="e-ctl-acc-064"></a>

### E-CTL-ACC-064 · Transaction exchange

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

With currency metadata copy missing currency and rate from the list. For a supplied company currency use unity. For another supplied currency without a rate fetch the buying or selling rate to company currency on the selected date. Finally synchronize the list rate whenever currencies agree.

**Conditions**

- With currency metadata copy missing currency and rate from the list.
- For a supplied company currency use unity.
- For another supplied currency without a rate fetch the buying or selling rate to company currency on the selected date.
- Finally synchronize the list rate whenever currencies agree.

**Steps**

1. With currency metadata copy missing currency and rate from the list.
2. For a supplied company currency use unity.
3. For another supplied currency without a rate fetch the buying or selling rate to company currency on the selected date.
4. Finally synchronize the list rate whenever currencies agree.

**Edge cases**

- With currency metadata copy missing currency and rate from the list.
- For another supplied currency without a rate fetch the buying or selling rate to company currency on the selected date.

**Evidence** [accounts_controller.py L1275–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1275-L1288) `AccountsController.set_price_list_currency`; [accounts_controller.py L1308–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1308-L1320) `AccountsController.set_price_list_currency`

---

<a id="e-ctl-acc-065"></a>

### E-CTL-ACC-065 · Recurring exchange

`defaulting` · trigger `on_recurring` · applies to Accounts transactions · confidence high

On recurrence refresh both transaction and list rates if `conversion_rate` is supported. Skip blank and company currencies. Use posting date falling back to transaction date and buying when `buying_price_list` metadata exists, selling otherwise.

**Conditions**

- On recurrence refresh both transaction and list rates if `conversion_rate` is supported.
- Skip blank and company currencies.
- Use posting date falling back to transaction date and buying when `buying_price_list` metadata exists, selling otherwise.

**Steps**

1. On recurrence refresh both transaction and list rates if `conversion_rate` is supported.
2. Skip blank and company currencies.
3. Use posting date falling back to transaction date and buying when `buying_price_list` metadata exists, selling otherwise.

**Refused when**

- A missing rate stops recurrence and requests an exchange record for that pair and date.

**Edge cases**

- Skip blank and company currencies.
- Use posting date falling back to transaction date and buying when `buying_price_list` metadata exists, selling otherwise.

**Evidence** [accounts_controller.py L1322–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1322-L1323) `AccountsController.on_recurring`; [accounts_controller.py L1325–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1325-L1348) `AccountsController.refresh_exchange_rates`

---

<a id="e-ctl-acc-066"></a>

### E-CTL-ACC-066 · Item lookup context

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence medium

With an items collection copy valid parent columns, adding the child type for Quotation, Sales Order, Delivery Note and Sales Invoice and customer from `party_name` on customer quotations. Reset `pricing_rules`. For coded rows overlay child values, restore parent and child identities and pricing suppression defaulting to zero, default transaction date to posting date and propagate subcontracting. Fetch details in the requested validation mode without warehouse overwrite. Mark originally null rates as omitted.

**Conditions**

- With an items collection copy valid parent columns, adding the child type for Quotation, Sales Order, Delivery Note and Sales Invoice and customer from `party_name` on customer quotations.
- For coded rows overlay child values, restore parent and child identities and pricing suppression defaulting to zero, default transaction date to posting date and propagate subcontracting.
- Fetch details in the requested validation mode without warehouse overwrite.

**Steps**

1. With an items collection copy valid parent columns, adding the child type for Quotation, Sales Order, Delivery Note and Sales Invoice and customer from `party_name` on customer quotations.
2. Reset `pricing_rules`.
3. For coded rows overlay child values, restore parent and child identities and pricing suppression defaulting to zero, default transaction date to posting date and propagate subcontracting.
4. Fetch details in the requested validation mode without warehouse overwrite.
5. Mark originally null rates as omitted.

**Edge cases**

- For coded rows overlay child values, restore parent and child identities and pricing suppression defaulting to zero, default transaction date to posting date and propagate subcontracting.
- Fetch details in the requested validation mode without warehouse overwrite.
- Mark originally null rates as omitted.

**Open questions**

- Which defaults does the external item lookup return for each context?

**Evidence** [accounts_controller.py L1350–1404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1350-L1404) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-067"></a>

### E-CTL-ACC-067 · Item overwrite policy

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

Use only supported fields with nonnull lookup values. Fill nulls and always refresh `item_group`, brand, `stock_uom`, `is_fixed_asset`, `pricing_rules`, `weight_per_unit`, `weight_uom`, `total_weight` and `valuation_rate`. Force `serial_no` and `batch_no` when `use_serial_batch_fields` is enabled.

**Conditions**

- Use only supported fields with nonnull lookup values.
- Force `serial_no` and `batch_no` when `use_serial_batch_fields` is enabled.

**Steps**

1. Use only supported fields with nonnull lookup values.
2. Fill nulls and always refresh `item_group`, brand, `stock_uom`, `is_fixed_asset`, `pricing_rules`, `weight_per_unit`, `weight_uom`, `total_weight` and `valuation_rate`.
3. Force `serial_no` and `batch_no` when `use_serial_batch_fields` is enabled.

**Evidence** [accounts_controller.py L1405–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1405-L1416) `AccountsController.set_missing_item_details`; [accounts_controller.py L110–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L110-L120) `<module>`

---

<a id="e-ctl-acc-068"></a>

### E-CTL-ACC-068 · Batch and serial exceptions

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

When assigning a populated batch to a nonfree item, take a truthy returned rate and fill an empty list rate from a truthy result. Also fill falsy cost center and conversion factor. Refresh existing `item_tax_rate` except on linked returns. For an otherwise preserved serial list replace it if parsed count differs from absolute quantity times conversion factor defaulting to unity.

**Conditions**

- When assigning a populated batch to a nonfree item, take a truthy returned rate and fill an empty list rate from a truthy result.
- Refresh existing `item_tax_rate` except on linked returns.
- For an otherwise preserved serial list replace it if parsed count differs from absolute quantity times conversion factor defaulting to unity.

**Steps**

1. When assigning a populated batch to a nonfree item, take a truthy returned rate and fill an empty list rate from a truthy result.
2. Also fill falsy cost center and conversion factor.
3. Refresh existing `item_tax_rate` except on linked returns.
4. For an otherwise preserved serial list replace it if parsed count differs from absolute quantity times conversion factor defaulting to unity.

**Edge cases**

- When assigning a populated batch to a nonfree item, take a truthy returned rate and fill an empty list rate from a truthy result.
- Refresh existing `item_tax_rate` except on linked returns.
- For an otherwise preserved serial list replace it if parsed count differs from absolute quantity times conversion factor defaulting to unity.

**Evidence** [accounts_controller.py L1405–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1405-L1438) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-069"></a>

### E-CTL-ACC-069 · Removed price overrides

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

When `pricing_rule_removed` is reported, overwrite remaining supported nonnull `price_list_rate`, `discount_percentage`, `discount_amount`, rate, `margin_rate_or_amount`, `margin_type` and `remove_free_item` values. Also fill an empty `expense_account`.

**Conditions**

- When `pricing_rule_removed` is reported, overwrite remaining supported nonnull `price_list_rate`, `discount_percentage`, `discount_amount`, rate, `margin_rate_or_amount`, `margin_type` and `remove_free_item` values.
- Also fill an empty `expense_account`.

**Edge cases**

- Also fill an empty `expense_account`.

**Evidence** [accounts_controller.py L1440–1458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1440-L1458) `AccountsController.set_missing_item_details`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-070"></a>

### E-CTL-ACC-070 · Coded item completion

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

On sales or purchase invoices with matching fields set fixed asset status from the result defaulting to zero and fill missing withholding category when returned. For any coded row still lacking a supported cost center use header then company default. If pricing rules were returned, apply them then record details.

**Conditions**

- On sales or purchase invoices with matching fields set fixed asset status from the result defaulting to zero and fill missing withholding category when returned.
- For any coded row still lacking a supported cost center use header then company default.
- If pricing rules were returned, apply them then record details.

**Steps**

1. On sales or purchase invoices with matching fields set fixed asset status from the result defaulting to zero and fill missing withholding category when returned.
2. For any coded row still lacking a supported cost center use header then company default.
3. If pricing rules were returned, apply them then record details.

**Edge cases**

- On sales or purchase invoices with matching fields set fixed asset status from the result defaulting to zero and fill missing withholding category when returned.

**Evidence** [accounts_controller.py L1460–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1460-L1481) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-071"></a>

### E-CTL-ACC-071 · Uncoded units

`defaulting` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

On an uncoded row with exactly one of `uom` and `stock_uom` present copy it to both. Set `conversion_factor` from the unit lookup, then existing factor, then unity in first truthy order.

**Conditions**

- On an uncoded row with exactly one of `uom` and `stock_uom` present copy it to both.

**Steps**

1. On an uncoded row with exactly one of `uom` and `stock_uom` present copy it to both.
2. Set `conversion_factor` from the unit lookup, then existing factor, then unity in first truthy order.

**Evidence** [accounts_controller.py L1482–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1482-L1495) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-072"></a>

### E-CTL-ACC-072 · Withdraw free items

`state` · trigger `called-by:set_price_list_and_item_details` · applies to Accounts transactions · confidence high

When a lookup signals rule removal, accumulate old applied rules absent from the new result. Exclude rules still recorded anywhere on the document. Remove only free rows whose `pricing_rules` value belongs to the remainder and whose rule enforces free quantity. Finish Purchase Invoice by setting expense accounts with the validation flag.

**Conditions**

- When a lookup signals rule removal, accumulate old applied rules absent from the new result.
- Exclude rules still recorded anywhere on the document.
- Remove only free rows whose `pricing_rules` value belongs to the remainder and whose rule enforces free quantity.
- Finish Purchase Invoice by setting expense accounts with the validation flag.

**Steps**

1. When a lookup signals rule removal, accumulate old applied rules absent from the new result.
2. Exclude rules still recorded anywhere on the document.
3. Remove only free rows whose `pricing_rules` value belongs to the remainder and whose rule enforces free quantity.
4. Finish Purchase Invoice by setting expense accounts with the validation flag.

**Settings**

- Pricing Rule.`dont_enforce_free_item_qty` preserves free rows.

**Edge cases**

- When a lookup signals rule removal, accumulate old applied rules absent from the new result.

**Evidence** [accounts_controller.py L1397–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1397-L1402) `AccountsController.set_missing_item_details`; [accounts_controller.py L1497–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1497-L1511) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-073"></a>

### E-CTL-ACC-073 · Apply price promotions

`calculation` · trigger `called-by:AccountsController.set_missing_item_details` · applies to Accounts transactions · confidence high

Skip `validate_applied_rule` results. For Price record `pricing_rules` before excluding codes outside a nonempty decoded `apply_rule_on_other_items` list. Set both discounts and replace the list rate only for rate rules or `has_pricing_rule_for_rate`. With a nonzero list rate round percentage pricing to rate precision, then let a nonzero fixed discount replace it without explicit rounding. When `apply_discount_on_discounted_rate` and a returned rate are truthy that rate wins. For other discount types delegate available free item data.

**Conditions**

- Skip `validate_applied_rule` results.
- For Price record `pricing_rules` before excluding codes outside a nonempty decoded `apply_rule_on_other_items` list.
- Set both discounts and replace the list rate only for rate rules or `has_pricing_rule_for_rate`.
- With a nonzero list rate round percentage pricing to rate precision, then let a nonzero fixed discount replace it without explicit rounding.
- When `apply_discount_on_discounted_rate` and a returned rate are truthy that rate wins.
- For other discount types delegate available free item data.

**Steps**

1. Skip `validate_applied_rule` results.
2. For Price record `pricing_rules` before excluding codes outside a nonempty decoded `apply_rule_on_other_items` list.
3. Set both discounts and replace the list rate only for rate rules or `has_pricing_rule_for_rate`.
4. With a nonzero list rate round percentage pricing to rate precision, then let a nonzero fixed discount replace it without explicit rounding.
5. When `apply_discount_on_discounted_rate` and a returned rate are truthy that rate wins.
6. For other discount types delegate available free item data.

**Edge cases**

- Skip `validate_applied_rule` results.
- With a nonzero list rate round percentage pricing to rate precision, then let a nonzero fixed discount replace it without explicit rounding.

**Formula**

rate = round(`price_list_rate` × (1 − `discount_percentage` / 100), rate precision), overridden by `price_list_rate` − `discount_amount`.

**Evidence** [accounts_controller.py L1513–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1513-L1544) `AccountsController.apply_pricing_rule_on_items`

---

<a id="e-ctl-acc-074"></a>

### E-CTL-ACC-074 · Missing promotion warning

`validation` · trigger `validate` · applies to Transactions with pricing rules · confidence high

Unless `ignore_pricing_rule` is active, inspect each applied item rule. If `validate_applied_rule` is enabled and the currency-aware comparison fails, warn with row, item and rule without stopping.

**Conditions**

- Unless `ignore_pricing_rule` is active, inspect each applied item rule.
- If `validate_applied_rule` is enabled and the currency-aware comparison fails, warn with row, item and rule without stopping.

**Edge cases**

- If `validate_applied_rule` is enabled and the currency-aware comparison fails, warn with row, item and rule without stopping.

**Evidence** [accounts_controller.py L1546–1562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1546-L1562) `AccountsController.validate_applied_pricing_rules`

---

<a id="e-ctl-acc-075"></a>

### E-CTL-ACC-075 · Promotion trace

`state` · trigger `called-by:AccountsController.set_missing_item_details` · applies to Accounts transactions · confidence high

For each decoded pricing rule append its identity, item code and child name to `pricing_rules` with `rule_applied` true. Append nothing for an empty list.

**Conditions**

- For each decoded pricing rule append its identity, item code and child name to `pricing_rules` with `rule_applied` true.
- Append nothing for an empty list.

**Edge cases**

- Append nothing for an empty list.

**Evidence** [accounts_controller.py L1564–1578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1564-L1578) `AccountsController.set_pricing_rule_details`

---

<a id="e-ctl-acc-076"></a>

### E-CTL-ACC-076 · Initial tax selection

`defaulting` · trigger `called-by:AccountsController.set_other_charges` · applies to Accounts transactions · confidence high

Require tax metadata, no tax rows and either a new document or a point-of-sale Sales Invoice whose `pos_profile` differs from storage. With company and no selected template choose a company default from the configured master type. Then append template taxes.

**Conditions**

- Require tax metadata, no tax rows and either a new document or a point-of-sale Sales Invoice whose `pos_profile` differs from storage.
- With company and no selected template choose a company default from the configured master type.

**Steps**

1. Require tax metadata, no tax rows and either a new document or a point-of-sale Sales Invoice whose `pos_profile` differs from storage.
2. With company and no selected template choose a company default from the configured master type.
3. Then append template taxes.

**Evidence** [accounts_controller.py L1580–1593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1580-L1593) `AccountsController.set_taxes`; [accounts_controller.py L1595–1601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1595-L1601) `AccountsController.is_pos_profile_changed`

---

<a id="e-ctl-acc-077"></a>

### E-CTL-ACC-077 · Automatic tax sources

`defaulting` · trigger `validate` · applies to Accounts transactions · confidence high

Skip Material Request, existing taxes, point-of-sale documents and `dont_auto_add_taxes`. Otherwise append master taxes first when enabled with template attribute and metadata target. Independently follow with item template taxes when enabled.

**Conditions**

- Skip Material Request, existing taxes, point-of-sale documents and `dont_auto_add_taxes`.
- Otherwise append master taxes first when enabled with template attribute and metadata target.
- Independently follow with item template taxes when enabled.

**Steps**

1. Skip Material Request, existing taxes, point-of-sale documents and `dont_auto_add_taxes`.
2. Otherwise append master taxes first when enabled with template attribute and metadata target.
3. Independently follow with item template taxes when enabled.

**Settings**

- Accounts Settings.`add_taxes_from_taxes_and_charges_template` enables master rows.
- Accounts Settings.`add_taxes_from_item_tax_template` enables item rows.

**Edge cases**

- Skip Material Request, existing taxes, point-of-sale documents and `dont_auto_add_taxes`.
- Otherwise append master taxes first when enabled with template attribute and metadata target.

**Evidence** [accounts_controller.py L1603–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1603-L1623) `AccountsController.set_taxes_and_charges`

---

<a id="e-ctl-acc-078"></a>

### E-CTL-ACC-078 · Extend from template

`defaulting` · trigger `called-by:AccountsController.set_taxes` · applies to Accounts transactions · confidence high

Only with `taxes_and_charges` selected, append the template rows using the supplied master type or the field metadata target. Existing rows remain.

**Conditions**

- Only with `taxes_and_charges` selected, append the template rows using the supplied master type or the field metadata target.

**Evidence** [accounts_controller.py L1625–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1625-L1629) `AccountsController.append_taxes_from_master`

---

<a id="e-ctl-acc-079"></a>

### E-CTL-ACC-079 · Missing tax accounts

`defaulting` · trigger `called-by:AccountsController.set_taxes_and_charges` · applies to Accounts transactions · confidence high

When enabled, parse each populated `item_tax_rate` map if textual. For each key lacking a first matching `account_head` append an additive On Net Total row in category Total with zero rate, account as description and `set_by_item_tax_template` enabled. Ignore the map amount here.

**Conditions**

- When enabled, parse each populated `item_tax_rate` map if textual.
- For each key lacking a first matching `account_head` append an additive On Net Total row in category Total with zero rate, account as description and `set_by_item_tax_template` enabled.
- Ignore the map amount here.

**Steps**

1. When enabled, parse each populated `item_tax_rate` map if textual.
2. For each key lacking a first matching `account_head` append an additive On Net Total row in category Total with zero rate, account as description and `set_by_item_tax_template` enabled.
3. Ignore the map amount here.

**Settings**

- Accounts Settings.`add_taxes_from_item_tax_template` enables missing account creation.

**Edge cases**

- For each key lacking a first matching `account_head` append an additive On Net Total row in category Total with zero rate, account as description and `set_by_item_tax_template` enabled.

**Evidence** [accounts_controller.py L1631–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1631-L1658) `AccountsController.append_taxes_from_item_tax_template`; [accounts_controller.py L1660–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1660-L1663) `AccountsController.get_tax_row`

---

<a id="e-ctl-acc-080"></a>

### E-CTL-ACC-080 · Reset other charges

`state` · trigger `called-by:AccountsController.set_other_charges` · applies to Accounts transactions · confidence high

Discard all taxes then invoke `set_taxes`. Repopulation depends on its normal defaults.

**Conditions**

- Repopulation depends on its normal defaults.

**Steps**

1. Discard all taxes then invoke `set_taxes`.
2. Repopulation depends on its normal defaults.

**Evidence** [accounts_controller.py L1665–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1665-L1667) `AccountsController.set_other_charges`

---

<a id="e-ctl-acc-081"></a>

### E-CTL-ACC-081 · Tax template availability

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Read the template type from metadata and check cached disabled status only when a template is selected.

**Conditions**

- Read the template type from metadata and check cached disabled status only when a template is selected.

**Refused when**

- Reject a disabled selection and identify its type and name.

**Evidence** [accounts_controller.py L1669–1674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1669-L1674) `AccountsController.validate_enabled_taxes_and_charges`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-082"></a>

### E-CTL-ACC-082 · Tax account ownership

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For each populated `account_head` check party account restrictions first and compare cached account company with the voucher company.

**Conditions**

- For each populated `account_head` check party account restrictions first and compare cached account company with the voucher company.

**Refused when**

- Reject a different or absent owner and identify row, account and expected company.

**Evidence** [accounts_controller.py L1676–1686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1676-L1686) `AccountsController.validate_tax_account_company`

---

<a id="e-ctl-acc-083"></a>

### E-CTL-ACC-083 · Ledger header

`defaulting` · trigger `called-by:AccountsController.make_precision_loss_gl_entry` · applies to Accounts transactions · confidence high

Prefer the supplied posting date over the header date and take the first fiscal year for that company. Initialize company, voucher identifiers, subtype, project, remarks with singular fallback, opening flag default No, net posting option and detail number. Start both company and account debit and credit at zero and party fields empty.

**Conditions**

- Prefer the supplied posting date over the header date and take the first fiscal year for that company.
- Initialize company, voucher identifiers, subtype, project, remarks with singular fallback, opening flag default No, net posting option and detail number.
- Start both company and account debit and credit at zero and party fields empty.

**Steps**

1. Prefer the supplied posting date over the header date and take the first fiscal year for that company.
2. Initialize company, voucher identifiers, subtype, project, remarks with singular fallback, opening flag default No, net posting option and detail number.
3. Start both company and account debit and credit at zero and party fields empty.

**Refused when**

- Reject multiple fiscal years for the date and request company scoping.

**Edge cases**

- Initialize company, voucher identifiers, subtype, project, remarks with singular fallback, opening flag default No, net posting option and detail number.
- Start both company and account debit and credit at zero and party fields empty.

**Porting notes**

- The date-specific fiscal year lookup normally returns the first eligible match. A missing match raises before the controller indexes the result. See [E-CTL-ACC-395](/kb/rules/e-ctl-acc-4/#e-ctl-acc-395).

**Evidence** [accounts_controller.py L1688–1722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1722) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-084"></a>

### E-CTL-ACC-084 · Ledger field precedence

`defaulting` · trigger `called-by:AccountsController.make_precision_loss_gl_entry` · applies to Accounts transactions · confidence high

Apply regional fields under temporary company context then application fields. For each accounting dimension prefer a truthy item value to header and skip lists or maps. Overlay these dimensions then explicit arguments last.

**Conditions**

- For each accounting dimension prefer a truthy item value to header and skip lists or maps.

**Steps**

1. Apply regional fields under temporary company context then application fields.
2. For each accounting dimension prefer a truthy item value to header and skip lists or maps.
3. Overlay these dimensions then explicit arguments last.

**Edge cases**

- For each accounting dimension prefer a truthy item value to header and skip lists or maps.

**Evidence** [accounts_controller.py L1724–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1741) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-085"></a>

### E-CTL-ACC-085 · Ledger currency routing

`validation` · trigger `called-by:AccountsController.make_precision_loss_gl_entry` · applies to Accounts transactions · confidence high

Resolve a missing account currency from the account. For populated accounts skip both currency validation and balance conversion for Journal Entry, Period Closing Voucher and Payment Entry. Purchase Receipt, Purchase Invoice and Stock Entry skip validation alone. Use the supplied transaction exchange rate or document conversion rate for balance conversion.

**Conditions**

- Resolve a missing account currency from the account.
- For populated accounts skip both currency validation and balance conversion for Journal Entry, Period Closing Voucher and Payment Entry.
- Purchase Receipt, Purchase Invoice and Stock Entry skip validation alone.
- Use the supplied transaction exchange rate or document conversion rate for balance conversion.

**Steps**

1. Resolve a missing account currency from the account.
2. For populated accounts skip both currency validation and balance conversion for Journal Entry, Period Closing Voucher and Payment Entry.
3. Purchase Receipt, Purchase Invoice and Stock Entry skip validation alone.
4. Use the supplied transaction exchange rate or document conversion rate for balance conversion.

**Edge cases**

- Resolve a missing account currency from the account.
- For populated accounts skip both currency validation and balance conversion for Journal Entry, Period Closing Voucher and Payment Entry.
- Purchase Receipt, Purchase Invoice and Stock Entry skip validation alone.

**Evidence** [accounts_controller.py L1743–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1766) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-086"></a>

### E-CTL-ACC-086 · Transaction ledger values

`calculation` · trigger `called-by:AccountsController.make_precision_loss_gl_entry` · applies to Accounts transactions · confidence high

Except for purchase and sales invoices, journals and payments, set transaction currency from document or company and exchange rate from argument or document with default unity. Use account-side amounts when account and document currency match. Otherwise divide company values by the document rate even if an override was supplied. Independently inherit each missing opposing voucher identifier from the document.

**Conditions**

- Except for purchase and sales invoices, journals and payments, set transaction currency from document or company and exchange rate from argument or document with default unity.
- Use account-side amounts when account and document currency match.
- Otherwise divide company values by the document rate even if an override was supplied.
- Independently inherit each missing opposing voucher identifier from the document.

**Steps**

1. Except for purchase and sales invoices, journals and payments, set transaction currency from document or company and exchange rate from argument or document with default unity.
2. Use account-side amounts when account and document currency match.
3. Otherwise divide company values by the document rate even if an override was supplied.
4. Independently inherit each missing opposing voucher identifier from the document.

**Edge cases**

- Otherwise divide company values by the document rate even if an override was supplied.
- Independently inherit each missing opposing voucher identifier from the document.

**Formula**

Transaction debit or credit = account value if matched, else company value / `conversion_rate`.

**Evidence** [accounts_controller.py L1768–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1768-L1790) `AccountsController.get_gl_dict`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `AccountsController.get_value_in_transaction_currency`

---

<a id="e-ctl-acc-087"></a>

### E-CTL-ACC-087 · Voucher classification

`defaulting` · trigger `called-by:AccountsController.get_gl_dict` · applies to Accounts transactions · confidence high

Take the first nonempty `voucher_subtypes` hook result. Otherwise use `voucher_type` for journals, `payment_type` for payments, `stock_entry_type` for stock entries and `entry_type` for Asset Capitalization. Returning receipts and deliveries become Purchase Return and Sales Return respectively. Sales returns become Credit Note before checking sales debit notes. Sales debit notes and purchase returns become Debit Note. Fall back to document type.

**Conditions**

- Otherwise use `voucher_type` for journals, `payment_type` for payments, `stock_entry_type` for stock entries and `entry_type` for Asset Capitalization.
- Returning receipts and deliveries become Purchase Return and Sales Return respectively.
- Sales returns become Credit Note before checking sales debit notes.
- Sales debit notes and purchase returns become Debit Note.

**Steps**

1. Take the first nonempty `voucher_subtypes` hook result.
2. Otherwise use `voucher_type` for journals, `payment_type` for payments, `stock_entry_type` for stock entries and `entry_type` for Asset Capitalization.
3. Returning receipts and deliveries become Purchase Return and Sales Return respectively.
4. Sales returns become Credit Note before checking sales debit notes.
5. Sales debit notes and purchase returns become Debit Note.
6. Fall back to document type.

**Edge cases**

- Otherwise use `voucher_type` for journals, `payment_type` for payments, `stock_entry_type` for stock entries and `entry_type` for Asset Capitalization.
- Returning receipts and deliveries become Purchase Return and Sales Return respectively.
- Sales returns become Credit Note before checking sales debit notes.
- Sales debit notes and purchase returns become Debit Note.

**Evidence** [accounts_controller.py L1792–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1792-L1819) `AccountsController.get_voucher_subtype`

---

<a id="e-ctl-acc-088"></a>

### E-CTL-ACC-088 · Stock return quantities

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice, Purchase Invoice · confidence high

On stock-updating returns for Sales Invoice, Purchase Invoice or POS Invoice collect all rows where numeric `qty` and `rejected_qty` are both zero.

**Conditions**

- On stock-updating returns for Sales Invoice, Purchase Invoice or POS Invoice collect all rows where numeric `qty` and `rejected_qty` are both zero.

**Refused when**

- Reject the return with all affected indices and require some quantity.

**Edge cases**

- On stock-updating returns for Sales Invoice, Purchase Invoice or POS Invoice collect all rows where numeric `qty` and `rejected_qty` are both zero.

**Evidence** [accounts_controller.py L1827–1837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1827-L1837) `AccountsController.validate_zero_qty_for_return_invoices_with_stock`; [accounts_controller.py L309–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L309-L314) `AccountsController.validate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-089"></a>

### E-CTL-ACC-089 · Ordinary quantities

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Skip returns, debit notes and `allow_zero_qty`. Exempt rows with `rejected_qty` only on Purchase Receipt or stock-updating Purchase Invoice. Other rows require a numerically nonzero quantity of either sign.

**Conditions**

- Skip returns, debit notes and `allow_zero_qty`.
- Exempt rows with `rejected_qty` only on Purchase Receipt or stock-updating Purchase Invoice.
- Other rows require a numerically nonzero quantity of either sign.

**Steps**

1. Skip returns, debit notes and `allow_zero_qty`.
2. Exempt rows with `rejected_qty` only on Purchase Receipt or stock-updating Purchase Invoice.
3. Other rows require a numerically nonzero quantity of either sign.

**Refused when**

- Raise `InvalidQtyError` identifying the item and row with zero quantity.

**Edge cases**

- Skip returns, debit notes and `allow_zero_qty`.

**Evidence** [accounts_controller.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1860) `AccountsController.validate_qty_is_not_zero`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [accounts_controller.py L306–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L306-L307) `AccountsController.validate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-090"></a>

### E-CTL-ACC-090 · Permitted ledger currencies

`validation` · trigger `called-by:AccountsController.get_gl_dict` · applies to Accounts transactions · confidence high

Accept company currency and any populated different transaction currency. No third currency is permitted.

**Conditions**

- Accept company currency and any populated different transaction currency.

**Refused when**

- Identify the invalid account and list permitted currencies on mismatch.

**Evidence** [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`

---

<a id="e-ctl-acc-091"></a>

### E-CTL-ACC-091 · Remove unused advances

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Retain only allocations other than zero, null and empty text in the specified child collection. Directly delete persisted rows matching parent name and parent field only where `allocated_amount` equals zero.

**Conditions**

- Retain only allocations other than zero, null and empty text in the specified child collection.
- Directly delete persisted rows matching parent name and parent field only where `allocated_amount` equals zero.

**Edge cases**

- Retain only allocations other than zero, null and empty text in the specified child collection.
- Directly delete persisted rows matching parent name and parent field only where `allocated_amount` equals zero.

**Evidence** [accounts_controller.py L1874–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1874-L1882) `AccountsController.clear_unallocated_advances`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-092"></a>

### E-CTL-ACC-092 · Shipping charge application

`integration` · trigger `api:erpnext.controllers.accounts_controller.AccountsController.apply_shipping_rule` · applies to Accounts transactions · confidence high

When `shipping_rule` is selected, load and apply that rule to the document then recalculate taxes and totals. Otherwise leave values untouched.

**Conditions**

- When `shipping_rule` is selected, load and apply that rule to the document then recalculate taxes and totals.
- Otherwise leave values untouched.

**Steps**

1. When `shipping_rule` is selected, load and apply that rule to the document then recalculate taxes and totals.
2. Otherwise leave values untouched.

**Edge cases**

- Otherwise leave values untouched.

**Evidence** [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`

**Audit** round 2: faithful

---

<a id="e-ctl-acc-093"></a>

### E-CTL-ACC-093 · Shipping address priority

`defaulting` · trigger `called-by:ShippingRule.apply` · applies to Accounts transactions · confidence high

Load the first populated Address link in `shipping_address_name` then `shipping_address` order. Skip nonlink fields and return an empty mapping if neither qualifies.

**Conditions**

- Skip nonlink fields and return an empty mapping if neither qualifies.

**Steps**

1. Load the first populated Address link in `shipping_address_name` then `shipping_address` order.
2. Skip nonlink fields and return an empty mapping if neither qualifies.

**Edge cases**

- Skip nonlink fields and return an empty mapping if neither qualifies.

**Evidence** [accounts_controller.py L1891–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1891-L1903) `AccountsController.get_shipping_address`

---

<a id="e-ctl-acc-094"></a>

### E-CTL-ACC-094 · Advance access

`permission` · trigger `api:erpnext.controllers.accounts_controller.AccountsController.set_advances` · applies to Accounts transactions requesting advances · confidence high

When fetching advances through the public method require read rights to both Payment Entry and Journal Entry unless `ignore_permissions` is active. Then invoke internal allocation.

**Conditions**

- When fetching advances through the public method require read rights to both Payment Entry and Journal Entry unless `ignore_permissions` is active.

**Refused when**

- Deny access if either right is missing and name both required document types.

**Evidence** [accounts_controller.py L1906–1921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1906-L1921) `AccountsController.set_advances`

**Audit** round 2: faithful

---

<a id="e-ctl-acc-095"></a>

### E-CTL-ACC-095 · Apply advances sequentially

`calculation` · trigger `called-by:AccountsController.calculate_taxes_and_totals_with_advances` · applies to Accounts transactions · confidence high

Clear all advances even for returns, then stop on returns. Include unallocated sources unless `only_include_allocated_payments` is true. In result order append each source including zero allocations with voucher and row references, remarks, full amount, exchange rate and invoice posting date for differences. Use `paid_from` then override with populated `paid_to`. If unallocated entries are disabled and there are no orders, journal selection still has no reference restriction under [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198).

**Conditions**

- Clear all advances even for returns, then stop on returns.
- Include unallocated sources unless `only_include_allocated_payments` is true.
- In result order append each source including zero allocations with voucher and row references, remarks, full amount, exchange rate and invoice posting date for differences.
- Use `paid_from` then override with populated `paid_to`.
- If unallocated entries are disabled and there are no orders, journal selection still has no reference restriction under [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198).

**Steps**

1. Clear all advances even for returns, then stop on returns.
2. Include unallocated sources unless `only_include_allocated_payments` is true.
3. In result order append each source including zero allocations with voucher and row references, remarks, full amount, exchange rate and invoice posting date for differences.
4. Use `paid_from` then override with populated `paid_to`.
5. If unallocated entries are disabled and there are no orders, journal selection still has no reference restriction under [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198).

**Formula**

`allocated_amount` = minimum of source amount and target minus all previous allocations. There is no lower clamp.

**Evidence** [accounts_controller.py L1923–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1954) `AccountsController._set_advances`; [accounts_controller.py L4120–4175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4120-L4175) `get_advance_journal_entries`

---

<a id="e-ctl-acc-096"></a>

### E-CTL-ACC-096 · Advance capacity

`calculation` · trigger `called-by:AccountsController._set_advances` · applies to Accounts transactions · confidence high

Use base totals and base write-off when party currency equals company currency. Otherwise use transaction amounts. Prefer a nonzero rounded total and deduct the write-off even if the result is negative.

**Conditions**

- Use base totals and base write-off when party currency equals company currency.
- Otherwise use transaction amounts.
- Prefer a nonzero rounded total and deduct the write-off even if the result is negative.

**Steps**

1. Use base totals and base write-off when party currency equals company currency.
2. Otherwise use transaction amounts.
3. Prefer a nonzero rounded total and deduct the write-off even if the result is negative.

**Edge cases**

- Otherwise use transaction amounts.
- Prefer a nonzero rounded total and deduct the write-off even if the result is negative.

**Formula**

Capacity = (rounded total or grand total) − write-off in the chosen currency.

**Evidence** [accounts_controller.py L1956–1963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1956-L1963) `AccountsController.get_amount_to_allocate`

---

<a id="e-ctl-acc-097"></a>

### E-CTL-ACC-097 · Advance source routing

`defaulting` · trigger `called-by:AccountsController.validate_advance_entries` · applies to Accounts transactions · confidence high

For Sales Invoice and POS Invoice use Customer, account credit, Sales Order and `debit_to`. Otherwise use Supplier, account debit, Purchase Order and `credit_to`. Validate the selected account company, add the party default account when returned and use the second as advance account only for a pair. Collect unique populated item order references. Return journals followed by regional payments using the same unallocated choice, enabled by default. If unallocated entries are disabled and there are no orders, journal selection still has no reference restriction under [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198).

**Conditions**

- For Sales Invoice and POS Invoice use Customer, account credit, Sales Order and `debit_to`.
- Otherwise use Supplier, account debit, Purchase Order and `credit_to`.
- Validate the selected account company, add the party default account when returned and use the second as advance account only for a pair.
- If unallocated entries are disabled and there are no orders, journal selection still has no reference restriction under [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198).

**Steps**

1. For Sales Invoice and POS Invoice use Customer, account credit, Sales Order and `debit_to`.
2. Otherwise use Supplier, account debit, Purchase Order and `credit_to`.
3. Validate the selected account company, add the party default account when returned and use the second as advance account only for a pair.
4. Collect unique populated item order references.
5. Return journals followed by regional payments using the same unallocated choice, enabled by default.
6. If unallocated entries are disabled and there are no orders, journal selection still has no reference restriction under [E-CTL-ACC-198](/kb/rules/e-ctl-acc-2/#e-ctl-acc-198).

**Evidence** [accounts_controller.py L1965–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1965-L2013) `AccountsController.get_advance_entries`; [accounts_controller.py L4120–4175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4120-L4175) `get_advance_journal_entries`

---

<a id="e-ctl-acc-098"></a>

### E-CTL-ACC-098 · Advance account ownership

`validation` · trigger `called-by:AccountsController.get_advance_entries` · applies to Accounts transactions · confidence high

Allow an empty party account or a string naming an account whose cached company matches the document.

**Conditions**

- Allow an empty party account or a string naming an account whose cached company matches the document.

**Refused when**

- Reject other values as outside the company and identify the field and account.

**Edge cases**

- Allow an empty party account or a string naming an account whose cached company matches the document.

**Evidence** [accounts_controller.py L2015–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2015-L2034) `AccountsController.validate_party_account_company`

---

<a id="e-ctl-acc-099"></a>

### E-CTL-ACC-099 · Inclusive tax display

`defaulting` · trigger `before_print` · applies to Accounts transactions · confidence high

Enable inclusive print treatment only with the print option and at least one tax with `included_in_print_rate` equal to unity. Otherwise return zero.

**Conditions**

- Enable inclusive print treatment only with the print option and at least one tax with `included_in_print_rate` equal to unity.
- Otherwise return zero.

**Settings**

- Accounts Settings.`show_inclusive_tax_in_print` gates inclusive display.

**Edge cases**

- Otherwise return zero.

**Evidence** [accounts_controller.py L2036–2044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2036-L2044) `AccountsController.is_inclusive_tax`

---

<a id="e-ctl-acc-100"></a>

### E-CTL-ACC-100 · Printed tax table

`defaulting` · trigger `before_print` · applies to Accounts transactions · confidence high

Return the integer value of the tax table print option to the caller.

**Conditions**

- Return the integer value of the tax table print option to the caller.

**Settings**

- Accounts Settings.`show_taxes_as_table_in_print` supplies the table choice.

**Edge cases**

- Return the integer value of the tax table print option to the caller.

**Evidence** [accounts_controller.py L2046–2047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2046-L2047) `AccountsController.should_show_taxes_as_table_in_print`

---

<a id="e-ctl-acc-101"></a>

### E-CTL-ACC-101 · Unclaimed order advance

`validation` · trigger `called-by:AccountsController.validate_invoice_documents_schedule` · applies to Sales Invoice, Purchase Invoice · confidence high

Collect distinct populated `sales_order` links for Sales Invoice or `purchase_order` links otherwise. Only with orders fetch allocated advances and warn for each reference name absent from current advances. Identify payment and order without blocking.

**Conditions**

- Collect distinct populated `sales_order` links for Sales Invoice or `purchase_order` links otherwise.
- Only with orders fetch allocated advances and warn for each reference name absent from current advances.
- Identify payment and order without blocking.

**Steps**

1. Collect distinct populated `sales_order` links for Sales Invoice or `purchase_order` links otherwise.
2. Only with orders fetch allocated advances and warn for each reference name absent from current advances.
3. Identify payment and order without blocking.

**Edge cases**

- Collect distinct populated `sales_order` links for Sales Invoice or `purchase_order` links otherwise.
- Only with orders fetch allocated advances and warn for each reference name absent from current advances.
- Identify payment and order without blocking.

**Evidence** [accounts_controller.py L2049–2066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2049-L2066) `AccountsController.validate_advance_entries`

---

<a id="e-ctl-acc-102"></a>

### E-CTL-ACC-102 · Advance exchange difference

`calculation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip unity conversion, absent advances and party accounts outside document currency. Use `credit_to` on Purchase Invoice and `debit_to` otherwise. Set `exchange_gain_loss` only for a nonzero allocation at a differing rate. Leave other stored values alone.

**Conditions**

- Skip unity conversion, absent advances and party accounts outside document currency.
- Use `credit_to` on Purchase Invoice and `debit_to` otherwise.
- Set `exchange_gain_loss` only for a nonzero allocation at a differing rate.

**Steps**

1. Skip unity conversion, absent advances and party accounts outside document currency.
2. Use `credit_to` on Purchase Invoice and `debit_to` otherwise.
3. Set `exchange_gain_loss` only for a nonzero allocation at a differing rate.
4. Leave other stored values alone.

**Edge cases**

- Skip unity conversion, absent advances and party accounts outside document currency.
- Use `credit_to` on Purchase Invoice and `debit_to` otherwise.

**Formula**

`exchange_gain_loss` = `ref_exchange_rate` × `allocated_amount` − `conversion_rate` × `allocated_amount`, without explicit rounding.

**Evidence** [accounts_controller.py L2068–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2068-L2084) `AccountsController.set_advance_gain_or_loss`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-103"></a>

### E-CTL-ACC-103 · Precision residual

`posting` · trigger `called-by:get_gl_entries` · applies to Sales Invoice, Purchase Invoice · confidence high

Resolve rounding account and center using Purchase Invoice context even on sales. Only for a nonzero difference append a signed company amount as credit against supplier on Purchase Invoice or debit against customer otherwise. Use the resolved center when `use_company_roundoff_cost_center` is set, otherwise prefer document center. Resolve defaults even for a zero difference. Use the company expense fallback and stored center lookup under [E-CTL-ACC-403](/kb/rules/e-ctl-acc-4/#e-ctl-acc-403).

**Conditions**

- Resolve rounding account and center using Purchase Invoice context even on sales.
- Only for a nonzero difference append a signed company amount as credit against supplier on Purchase Invoice or debit against customer otherwise.
- Use the resolved center when `use_company_roundoff_cost_center` is set, otherwise prefer document center.
- Resolve defaults even for a zero difference.
- Use the company expense fallback and stored center lookup under [E-CTL-ACC-403](/kb/rules/e-ctl-acc-4/#e-ctl-acc-403).

**Steps**

1. Resolve rounding account and center using Purchase Invoice context even on sales.
2. Only for a nonzero difference append a signed company amount as credit against supplier on Purchase Invoice or debit against customer otherwise.
3. Use the resolved center when `use_company_roundoff_cost_center` is set, otherwise prefer document center.
4. Resolve defaults even for a zero difference.
5. Use the company expense fallback and stored center lookup under [E-CTL-ACC-403](/kb/rules/e-ctl-acc-4/#e-ctl-acc-403).

**Settings**

- Company.`round_off_account` and `round_off_cost_center` supply the defaults.

**Refused when**

- If both accounts are absent request a rounding account on company.
- If no center resolves request a rounding center on company.

**Formula**

`precision_loss` = `base_net_total` − round(`net_total` × `conversion_rate`, `net_total` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Round-off account outside purchase invoices | Round-off account for purchase invoices | Signed company net precision difference | The invoice ledger service reverses the voucher by type and number on cancellation. |

**Evidence** [accounts_controller.py L2086–2115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2086-L2115) `AccountsController.make_precision_loss_gl_entry`; [sales_invoice.py L1992–1993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1992-L1993) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1063–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1064) `PurchaseInvoice.make_gl_entries`; [sales_invoice.py L2015–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2015-L2022) `SalesInvoice.get_gl_entries`; [purchase_invoice.py L1114–1120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1114-L1120) `PurchaseInvoice.get_gl_entries`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`

---

<a id="e-ctl-acc-104"></a>

### E-CTL-ACC-104 · Duplicate journal difference

`validation` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal` · applies to Journal Entry · confidence high

Find submitted journal account rows matching difference account and second reference type, name and detail. Deduplicate parent names. Only treat the first matching Exchange Gain Or Loss journal as booked if both totals exactly equal the signed requested difference. Otherwise return false.

**Conditions**

- Only treat the first matching Exchange Gain Or Loss journal as booked if both totals exactly equal the signed requested difference.
- Otherwise return false.

**Steps**

1. Find submitted journal account rows matching difference account and second reference type, name and detail.
2. Deduplicate parent names.
3. Only treat the first matching Exchange Gain Or Loss journal as booked if both totals exactly equal the signed requested difference.
4. Otherwise return false.

**Edge cases**

- Otherwise return false.

**Porting notes**

- A negative input is compared directly. No explicit sort or lock protects this test.

**Evidence** [accounts_controller.py L2117–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2117-L2153) `AccountsController.gain_loss_journal_already_booked`

---

<a id="e-ctl-acc-105"></a>

### E-CTL-ACC-105 · Journal exchange orientation

`calculation` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

Only on submitted vouchers derive active dimensions from header fields if no mapping was supplied. For Journal Entry process arguments with a difference account and either difference nonzero at currency precision. Prefer the raw truthy `difference_amount` over `exchange_gain_loss`. Debit party for positive and credit otherwise. Invert for payable accounts except against journals or payments. Offset on the opposite side.

**Conditions**

- Only on submitted vouchers derive active dimensions from header fields if no mapping was supplied.
- For Journal Entry process arguments with a difference account and either difference nonzero at currency precision.
- Debit party for positive and credit otherwise.
- Invert for payable accounts except against journals or payments.
- Offset on the opposite side.

**Steps**

1. Only on submitted vouchers derive active dimensions from header fields if no mapping was supplied.
2. For Journal Entry process arguments with a difference account and either difference nonzero at currency precision.
3. Prefer the raw truthy `difference_amount` over `exchange_gain_loss`.
4. Debit party for positive and credit otherwise.
5. Invert for payable accounts except against journals or payments.
6. Offset on the opposite side.

**Edge cases**

- Debit party for positive and credit otherwise.

**Formula**

Signed basis = `difference_amount` or `exchange_gain_loss` before rounding.

**Evidence** [accounts_controller.py L2155–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2155-L2192) `AccountsController.make_exchange_gain_loss_journal`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-106"></a>

### E-CTL-ACC-106 · Reconciliation exchange journal

`posting` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

For a submitted journal require a difference account and a nonzero difference at currency precision. Choose the raw first truthy difference as in [E-CTL-ACC-105](/kb/rules/e-ctl-acc-1/#e-ctl-acc-105) and debit the party for positive amounts, credit otherwise, swapping sides for a payable account unless targeting a journal or payment. For eligible journal differences skip those already booked against this journal and referenced row. Otherwise use `difference_posting_date` or read the argument voucher date. Pass party, both accounts, signed difference, opposite sides, opposing voucher with index, current journal with referenced row, cost center, dimensions and project to the journal creator. Notify with the resulting journal link.

**Conditions**

- For a submitted journal require a difference account and a nonzero difference at currency precision.
- Choose the raw first truthy difference as in [E-CTL-ACC-105](/kb/rules/e-ctl-acc-1/#e-ctl-acc-105) and debit the party for positive amounts, credit otherwise, swapping sides for a payable account unless targeting a journal or payment.
- For eligible journal differences skip those already booked against this journal and referenced row.
- Otherwise use `difference_posting_date` or read the argument voucher date.
- Pass party, both accounts, signed difference, opposite sides, opposing voucher with index, current journal with referenced row, cost center, dimensions and project to the journal creator.
- Notify with the resulting journal link.

**Steps**

1. For a submitted journal require a difference account and a nonzero difference at currency precision.
2. Choose the raw first truthy difference as in [E-CTL-ACC-105](/kb/rules/e-ctl-acc-1/#e-ctl-acc-105) and debit the party for positive amounts, credit otherwise, swapping sides for a payable account unless targeting a journal or payment.
3. For eligible journal differences skip those already booked against this journal and referenced row.
4. Otherwise use `difference_posting_date` or read the argument voucher date.
5. Pass party, both accounts, signed difference, opposite sides, opposing voucher with index, current journal with referenced row, cost center, dimensions and project to the journal creator.
6. Notify with the resulting journal link.

**Refused when**

- If the exchange account is absent, stop and request a company exchange account.
- If the exchange account currency differs from company currency, require the company currency and identify the account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for positive differences before any payable inversion, exchange account otherwise | Exchange account for positive differences before any payable inversion, party otherwise | Absolute company currency difference | Cancel the linked submitted exchange journal. |

**Evidence** [accounts_controller.py L2193–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2193-L2227) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2155–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2155-L2192) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`; [accounts_controller.py L2117–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2117-L2153) `AccountsController.gain_loss_journal_already_booked`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [utils.py L2724–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2801) `create_gain_loss_journal`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-107"></a>

### E-CTL-ACC-107 · Payment difference deduplication

`validation` · trigger `called-by:update_reference_in_payment_entry` · applies to Payment Entry · confidence high

On submitted Payment Entry take nonzero exchange differences. Find submitted account rows referencing this payment and collect reference triples from their submitted Exchange Gain or Loss parents. Skip falsy differences and exact matches of reference type, name and index rendered as text.

**Conditions**

- On submitted Payment Entry take nonzero exchange differences.
- Skip falsy differences and exact matches of reference type, name and index rendered as text.

**Steps**

1. On submitted Payment Entry take nonzero exchange differences.
2. Find submitted account rows referencing this payment and collect reference triples from their submitted Exchange Gain or Loss parents.
3. Skip falsy differences and exact matches of reference type, name and index rendered as text.

**Edge cases**

- Skip falsy differences and exact matches of reference type, name and index rendered as text.

**Porting notes**

- The subtype spelling differs in capitalization from journal creation. Database collation can affect duplicate detection.

**Evidence** [accounts_controller.py L2163–2168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2168) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2268) `AccountsController.make_exchange_gain_loss_journal`

---

<a id="e-ctl-acc-108"></a>

### E-CTL-ACC-108 · Payment exchange journal

`posting` · trigger `called-by:update_reference_in_payment_entry` · applies to Payment Entry · confidence high

For each unbooked submitted payment difference use the reference account for separate advances, otherwise `paid_from` for Receive or `paid_to` for Pay. Debit party for positive and credit for negative, reversing only for Purchase Invoice or for Journal Entry or Payment Entry with a Payable account. Offset to the company exchange account unless a difference account override matches `reference_idx`. Use argument difference date if arguments are truthy, otherwise payment date. Fall back to today for an empty result. Pass the same index for both references, payment center, dimensions and project. Announce the journal.

**Conditions**

- For each unbooked submitted payment difference use the reference account for separate advances, otherwise `paid_from` for Receive or `paid_to` for Pay.
- Debit party for positive and credit for negative, reversing only for Purchase Invoice or for Journal Entry or Payment Entry with a Payable account.
- Offset to the company exchange account unless a difference account override matches `reference_idx`.
- Use argument difference date if arguments are truthy, otherwise payment date.
- Fall back to today for an empty result.
- Pass the same index for both references, payment center, dimensions and project.

**Steps**

1. For each unbooked submitted payment difference use the reference account for separate advances, otherwise `paid_from` for Receive or `paid_to` for Pay.
2. Debit party for positive and credit for negative, reversing only for Purchase Invoice or for Journal Entry or Payment Entry with a Payable account.
3. Offset to the company exchange account unless a difference account override matches `reference_idx`.
4. Use argument difference date if arguments are truthy, otherwise payment date.
5. Fall back to today for an empty result.
6. Pass the same index for both references, payment center, dimensions and project.
7. Announce the journal.

**Settings**

- Company.`exchange_gain_loss_account` supplies the default offset.

**Refused when**

- If the exchange account is absent, stop and request a company exchange account.
- If the exchange account currency differs from company currency, require the company currency and identify the account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for positive differences before any payable inversion, exchange account otherwise | Exchange account for positive differences before any payable inversion, party otherwise | Absolute company currency difference | Cancel the linked submitted exchange journal. |

**Evidence** [accounts_controller.py L2163–2168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2168) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2264–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2264-L2314) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`; [accounts_controller.py L2229–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2268) `AccountsController.make_exchange_gain_loss_journal`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [utils.py L2724–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2801) `create_gain_loss_journal`

---

<a id="e-ctl-acc-109"></a>

### E-CTL-ACC-109 · Exchange journal construction

`posting` · trigger `called-by:reconcile_against_document` · applies to Journal Entry, Payment Entry · confidence high

Book only unbooked differences on submitted journals or payments under [E-CTL-ACC-105](/kb/rules/e-ctl-acc-1/#e-ctl-acc-105) through [E-CTL-ACC-108](/kb/rules/e-ctl-acc-1/#e-ctl-acc-108). Debit the party for a positive difference and credit otherwise, offsetting the exchange account. For journals swap sides on payable accounts except against journals or payments. For payments swap for Purchase Invoice or a journal or payment with a payable account. Reference the target on the party line and the source on the exchange line. For journals use the supplied target index if present and the newly linked source row name respectively, dating the entry by difference date or source posting date. Payments use the payment reference index twice and take the difference date when arguments are present, otherwise payment posting date. Default an empty date to today. Require a company-currency exchange account. Use absolute base amounts, zero account amounts, rates of zero for party and unity for exchange, and the same project, supplied or default center and dimensions on both lines. Save and submit a system-generated multicurrency exchange journal.

**Conditions**

- Book only unbooked differences on submitted journals or payments under [E-CTL-ACC-105](/kb/rules/e-ctl-acc-1/#e-ctl-acc-105) through [E-CTL-ACC-108](/kb/rules/e-ctl-acc-1/#e-ctl-acc-108).
- Debit the party for a positive difference and credit otherwise, offsetting the exchange account.
- For journals swap sides on payable accounts except against journals or payments.
- For payments swap for Purchase Invoice or a journal or payment with a payable account.
- Reference the target on the party line and the source on the exchange line.
- For journals use the supplied target index if present and the newly linked source row name respectively, dating the entry by difference date or source posting date.
- Payments use the payment reference index twice and take the difference date when arguments are present, otherwise payment posting date.
- Require a company-currency exchange account.
- Use absolute base amounts, zero account amounts, rates of zero for party and unity for exchange, and the same project, supplied or default center and dimensions on both lines.

**Steps**

1. Book only unbooked differences on submitted journals or payments under [E-CTL-ACC-105](/kb/rules/e-ctl-acc-1/#e-ctl-acc-105) through [E-CTL-ACC-108](/kb/rules/e-ctl-acc-1/#e-ctl-acc-108).
2. Debit the party for a positive difference and credit otherwise, offsetting the exchange account.
3. For journals swap sides on payable accounts except against journals or payments.
4. For payments swap for Purchase Invoice or a journal or payment with a payable account.
5. Reference the target on the party line and the source on the exchange line.
6. For journals use the supplied target index if present and the newly linked source row name respectively, dating the entry by difference date or source posting date.
7. Payments use the payment reference index twice and take the difference date when arguments are present, otherwise payment posting date.
8. Default an empty date to today.
9. Require a company-currency exchange account.
10. Use absolute base amounts, zero account amounts, rates of zero for party and unity for exchange, and the same project, supplied or default center and dimensions on both lines.
11. Save and submit a system-generated multicurrency exchange journal.

**Settings**

- Company.`exchange_gain_loss_account` supplies the default offset.

**Refused when**

- If the exchange account is absent, stop and request a company exchange account.
- If the exchange account currency differs from company currency, require the company currency and identify the account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for positive differences before any payable inversion, exchange account otherwise | Exchange account for positive differences before any payable inversion, party otherwise | Absolute company currency difference | Cancel the linked submitted exchange journal. |

**Evidence** [utils.py L2724–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2801) `create_gain_loss_journal`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [accounts_controller.py L2155–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2155-L2192) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2193–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2193-L2227) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`; [accounts_controller.py L2117–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2117-L2153) `AccountsController.gain_loss_journal_already_booked`; [accounts_controller.py L2264–2314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2264-L2314) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2268) `AccountsController.make_exchange_gain_loss_journal`; [utils.py L537–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L537-L543) `reconcile_against_document`; [accounts_controller.py L2422–2426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2426) `AccountsController.on_cancel`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

**Audit** round 1: incomplete, then corrected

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

### E-CTL-ACC-111 · Payable direction

`validation` · trigger `called-by:AccountsController.make_exchange_gain_loss_journal` · applies to Purchase Invoice, Journal Entry, Payment Entry · confidence high

Treat Purchase Invoice as payable unconditionally. Journal Entry and Payment Entry qualify only when the cached account type is Payable. All others return false.

**Conditions**

- Journal Entry and Payment Entry qualify only when the cached account type is Payable.
- All others return false.

**Steps**

1. Treat Purchase Invoice as payable unconditionally.
2. Journal Entry and Payment Entry qualify only when the cached account type is Payable.
3. All others return false.

**Edge cases**

- All others return false.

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

**Audit** round 1: faithful, then none-needed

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

### E-CTL-ACC-117 · Rebuild ordered quantity

`calculation` · trigger `on_cancel` · applies to Sales Order · confidence high

On Sales Order cancellation, only after finding and detaching linked draft or submitted purchase rows, refresh the affected sales items. For affected sales rows sum `stock_qty` on submitted purchase rows still linked to each. Use zero for missing groups and write `ordered_qty` in batches grouped by resulting quantity.

**Conditions**

- On Sales Order cancellation, only after finding and detaching linked draft or submitted purchase rows, refresh the affected sales items.
- For affected sales rows sum `stock_qty` on submitted purchase rows still linked to each.
- Use zero for missing groups and write `ordered_qty` in batches grouped by resulting quantity.

**Steps**

1. On Sales Order cancellation, only after finding and detaching linked draft or submitted purchase rows, refresh the affected sales items.
2. For affected sales rows sum `stock_qty` on submitted purchase rows still linked to each.
3. Use zero for missing groups and write `ordered_qty` in batches grouped by resulting quantity.

**Formula**

`ordered_qty` = sum of submitted linked `stock_qty`.

**Evidence** [accounts_controller.py L2460–2478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2460-L2478) `AccountsController.update_ordered_qty_in_items`; [accounts_controller.py L2436–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2436-L2438) `AccountsController.on_cancel`; [accounts_controller.py L2440–2458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2440-L2458) `AccountsController.unlink_ref_doc_from_po`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-118"></a>

### E-CTL-ACC-118 · Tax account aggregation

`calculation` · trigger `called-by:get_gl_entries` · applies to Accounts transactions · confidence high

Group taxes by `account_head` starting at zero and add each `tax_amount` directly. Repeated accounts accumulate without a separate deduction sign.

**Conditions**

- Group taxes by `account_head` starting at zero and add each `tax_amount` directly.
- Repeated accounts accumulate without a separate deduction sign.

**Edge cases**

- Group taxes by `account_head` starting at zero and add each `tax_amount` directly.
- Repeated accounts accumulate without a separate deduction sign.

**Formula**

Account amount = sum of `tax_amount` for that account.

**Evidence** [accounts_controller.py L2480–2486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2480-L2486) `AccountsController.get_tax_map`

---

<a id="e-ctl-acc-119"></a>

### E-CTL-ACC-119 · Item posting basis

`calculation` · trigger `called-by:make_item_gl_entries` · applies to Accounts transactions · confidence high

Use net amounts unless discount accounting, `discount_amount` and `additional_discount_account` are all enabled or populated. Then if no item has `distributed_discount_amount` use gross amount and base amount. Otherwise restore the individual distributed discount to net and restore its converted value to base net at distributed discount precision.

**Conditions**

- Use net amounts unless discount accounting, `discount_amount` and `additional_discount_account` are all enabled or populated.
- Then if no item has `distributed_discount_amount` use gross amount and base amount.
- Otherwise restore the individual distributed discount to net and restore its converted value to base net at distributed discount precision.

**Steps**

1. Use net amounts unless discount accounting, `discount_amount` and `additional_discount_account` are all enabled or populated.
2. Then if no item has `distributed_discount_amount` use gross amount and base amount.
3. Otherwise restore the individual distributed discount to net and restore its converted value to base net at distributed discount precision.

**Edge cases**

- Otherwise restore the individual distributed discount to net and restore its converted value to base net at distributed discount precision.

**Formula**

amount = `net_amount` + `distributed_discount_amount`. Base increment = round(`distributed_discount_amount` × `conversion_rate`, distributed discount precision).

**Evidence** [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`

---

<a id="e-ctl-acc-120"></a>

### E-CTL-ACC-120 · Tax posting basis

`calculation` · trigger `called-by:make_tax_gl_entries` · applies to Accounts transactions · confidence high

Use discounted transaction and base taxes unless discount accounting is enabled with `discount_amount`, `additional_discount_account` and Grand Total basis. In that case use original `tax_amount` and `base_tax_amount`.

**Conditions**

- Use discounted transaction and base taxes unless discount accounting is enabled with `discount_amount`, `additional_discount_account` and Grand Total basis.

**Formula**

Selected amounts = original pair for separately accounted grand discounts, otherwise after-discount pair.

**Evidence** [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`

---
