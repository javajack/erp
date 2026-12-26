---
title: "E-ACC-PAY: rules 121 to 240"
description: "Rule catalogue for Payments, reconciliation, payment requests and terms, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [Payments, reconciliation, payment requests and terms](/kb/accounting/e-acc-pay/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pay-121"></a>

### E-ACC-PAY-121 · Regional advances

`integration` · trigger `called-by:PaymentReconciliation.get_nonreconciled_payment_entries` · applies to Payment Reconciliation · confidence medium

Ask the regional advance provider for payments against all orders, using Sales Order for Customer and Purchase Order otherwise. Pass party, main and advance accounts, limit, company, cost center, payment dates and bounds and optional name. For each dimension use the checked explicit value or the permitted Payment Entry list if restricted. The core provider returns order allocations first and then positive unallocated payments. It applies separate query limits before the combined limit. See [E-ACC-PAY-453](/kb/rules/e-acc-pay-4/#e-acc-pay-453) and [E-ACC-PAY-454](/kb/rules/e-acc-pay-4/#e-acc-pay-454).

**Conditions**

- Ask the regional advance provider for payments against all orders, using Sales Order for Customer and Purchase Order otherwise.
- For each dimension use the checked explicit value or the permitted Payment Entry list if restricted.

**Steps**

1. Ask the regional advance provider for payments against all orders, using Sales Order for Customer and Purchase Order otherwise.
2. Pass party, main and advance accounts, limit, company, cost center, payment dates and bounds and optional name.
3. For each dimension use the checked explicit value or the permitted Payment Entry list if restricted.

**Open questions**

- Which regional extensions alter the advance query?

**Evidence** [payment_reconciliation.py L190–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L190-L233) `PaymentReconciliation.get_payment_entries`; [payment_reconciliation.py L152–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L152-L172) `PaymentReconciliation.get_nonreconciled_payment_entries`; [accounts_controller.py L4178–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4178-L4237) `<module>`; [accounts_controller.py L4321–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4321-L4335) `get_common_query`

**Tests cited** `TestPaymentReconciliation.test_filter_min_max`, `TestPaymentReconciliation.test_user_permission_on_accounting_dimension_filters_vouchers`

---

<a id="e-acc-pay-122"></a>

### E-ACC-PAY-122 · Journal payment filters

`calculation` · trigger `called-by:PaymentReconciliation.get_nonreconciled_payment_entries` · applies to Payment Reconciliation · confidence high

Match company and inclusive supplied payment dates and truthy total debit bounds. Apply checked explicit dimensions or permitted journal child values and optional name substring, exact cost center and opposing account substring. Require positive net account currency credit for Receivable or positive net debit for Payable.

**Conditions**

- Require positive net account currency credit for Receivable or positive net debit for Payable.

**Steps**

1. Match company and inclusive supplied payment dates and truthy total debit bounds.
2. Apply checked explicit dimensions or permitted journal child values and optional name substring, exact cost center and opposing account substring.
3. Require positive net account currency credit for Receivable or positive net debit for Payable.

**Formula**

Receivable payment = credit − debit. Payable payment = debit − credit.

**Evidence** [payment_reconciliation.py L235–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L235-L266) `PaymentReconciliation.get_jv_entries`; [payment_reconciliation.py L833–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L833-L851) `PaymentReconciliation.get_journal_filter_conditions`

**Tests cited** `TestPaymentReconciliation.test_negative_debit_or_credit_journal_against_invoice`, `TestPaymentReconciliation.test_employee_journals_use_selected_account_type`, `TestPaymentReconciliation.test_cost_center_filter_on_vouchers`

---

<a id="e-acc-pay-123"></a>

### E-ACC-PAY-123 · Journal payment rows

`integration` · trigger `called-by:PaymentReconciliation.get_nonreconciled_payment_entries` · applies to Payment Reconciliation · confidence high

Take submitted journal rows for the exact party type, party and account with null or blank reference type or sales or purchase order type. Apply accumulated conditions, sort by posting date and limit when specified. Return journal identity, row name, date, remarks, amount, advance marker, rate, currency and cost center.

**Conditions**

- Take submitted journal rows for the exact party type, party and account with null or blank reference type or sales or purchase order type.
- Apply accumulated conditions, sort by posting date and limit when specified.

**Steps**

1. Take submitted journal rows for the exact party type, party and account with null or blank reference type or sales or purchase order type.
2. Apply accumulated conditions, sort by posting date and limit when specified.
3. Return journal identity, row name, date, remarks, amount, advance marker, rate, currency and cost center.

**Evidence** [payment_reconciliation.py L268–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L268-L304) `PaymentReconciliation.get_jv_entries`

**Tests cited** `TestPaymentReconciliation.test_journal_against_invoice`

---

<a id="e-acc-pay-124"></a>

### E-ACC-PAY-124 · Return candidates

`integration` · trigger `called-by:PaymentReconciliation.get_dr_or_cr_notes` · applies to Payment Reconciliation · confidence high

Select submitted returns for this party with nonzero outstanding from sales invoices for Customer and purchase invoices otherwise. Match optional payment name substring and apply a truthy payment limit without explicit sort. Keep type, number and original invoice link. The candidate query does not filter by company or dates. The name pattern preserves input wildcards.

**Conditions**

- Select submitted returns for this party with nonzero outstanding from sales invoices for Customer and purchase invoices otherwise.
- Match optional payment name substring and apply a truthy payment limit without explicit sort.

**Steps**

1. Select submitted returns for this party with nonzero outstanding from sales invoices for Customer and purchase invoices otherwise.
2. Match optional payment name substring and apply a truthy payment limit without explicit sort.
3. Keep type, number and original invoice link.

**Evidence** [payment_reconciliation.py L306–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L306-L331) `PaymentReconciliation.get_return_invoices`

**Tests cited** `TestPaymentReconciliation.test_cr_note_payment_limit_filter`

---

<a id="e-acc-pay-125"></a>

### E-ACC-PAY-125 · Note payment value

`calculation` · trigger `called-by:PaymentReconciliation.get_nonreconciled_payment_entries` · applies to Payment Reconciliation · confidence high

Build return filters with registered Receivable or otherwise Payable and the selected ledger. For existing return candidates query payment balances using dates and dimensions, negating truthy minimum and maximum separately. Keep nonzero outstanding rows with identity, posting date, currency, cost center and remarks. The ledger query tests negative account balances but this final nonzero check uses base outstanding. At this stage the common filters specify company, account and account type without a separate party equality test. See [E-ACC-PAY-497](/kb/rules/e-acc-pay-5/#e-acc-pay-497).

**Conditions**

- Build return filters with registered Receivable or otherwise Payable and the selected ledger.
- Keep nonzero outstanding rows with identity, posting date, currency, cost center and remarks.

**Steps**

1. Build return filters with registered Receivable or otherwise Payable and the selected ledger.
2. For existing return candidates query payment balances using dates and dimensions, negating truthy minimum and maximum separately.
3. Keep nonzero outstanding rows with identity, posting date, currency, cost center and remarks.

**Formula**

Payment amount = negative of outstanding in account currency.

**Evidence** [payment_reconciliation.py L333–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L333-L374) `PaymentReconciliation.get_dr_or_cr_notes`; [payment_reconciliation.py L808–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L808-L831) `PaymentReconciliation.build_qb_filter_conditions`

**Tests cited** `TestPaymentReconciliation.test_cr_note_against_invoice`, `TestPaymentReconciliation.test_reconciliation_purchase_invoice_against_return`

---

<a id="e-acc-pay-126"></a>

### E-ACC-PAY-126 · Target invoices

`integration` · trigger `called-by:PaymentReconciliation.get_unreconciled_entries` · applies to Payment Reconciliation · confidence high

Query party outstanding for main and optional advance accounts with ledger filters, truthy invoice bounds, optional vouchers and invoice name. Explicit nonempty vouchers bypass both query and local limits. Remove known return names for Customer and Supplier before local slicing. Sort by posting date with today as fallback and replace invoice rows with voucher identity, date, numeric invoice and outstanding amounts and currency. [E-ACC-PAY-497](/kb/rules/e-acc-pay-5/#e-acc-pay-497) through [E-ACC-PAY-499](/kb/rules/e-acc-pay-5/#e-acc-pay-499) describe ledger selection, limits and eligibility.

**Conditions**

- Query party outstanding for main and optional advance accounts with ledger filters, truthy invoice bounds, optional vouchers and invoice name.
- Remove known return names for Customer and Supplier before local slicing.
- Sort by posting date with today as fallback and replace invoice rows with voucher identity, date, numeric invoice and outstanding amounts and currency.

**Steps**

1. Query party outstanding for main and optional advance accounts with ledger filters, truthy invoice bounds, optional vouchers and invoice name.
2. Explicit nonempty vouchers bypass both query and local limits.
3. Remove known return names for Customer and Supplier before local slicing.
4. Sort by posting date with today as fallback and replace invoice rows with voucher identity, date, numeric invoice and outstanding amounts and currency.

**Evidence** [payment_reconciliation.py L384–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L384-L424) `PaymentReconciliation.get_invoice_entries`; [payment_reconciliation.py L426–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L426-L437) `PaymentReconciliation.add_invoice_entries`

**Tests cited** `TestPaymentReconciliation.test_filter_invoice_limit`, `TestProcessPaymentReconciliation.test_worker_reconciles_queued_invoice_outside_selection_limit`

---

<a id="e-acc-pay-127"></a>

### E-ACC-PAY-127 · Currency difference

`calculation` · trigger `called-by:PaymentReconciliation.allocate_entries,PaymentReconciliation.calculate_difference_on_allocation_change` · applies to Payment Reconciliation · confidence high

Return zero for company currency accounts, absent or false invoice rate or equal rates. Otherwise round allocation to its field precision, multiply separately by payment rate (default one if key absent) and invoice rate and round each at difference precision. Subtract invoice product from payment product except reverse that order for Payable when the target is Payment Entry or Journal Entry.

**Conditions**

- Otherwise round allocation to its field precision, multiply separately by payment rate (default one if key absent) and invoice rate and round each at difference precision.
- Subtract invoice product from payment product except reverse that order for Payable when the target is Payment Entry or Journal Entry.

**Steps**

1. Return zero for company currency accounts, absent or false invoice rate or equal rates.
2. Otherwise round allocation to its field precision, multiply separately by payment rate (default one if key absent) and invoice rate and round each at difference precision.
3. Subtract invoice product from payment product except reverse that order for Payable when the target is Payment Entry or Journal Entry.

**Formula**

Difference = signed difference of separately rounded converted allocations.

**Evidence** [payment_reconciliation.py L439–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L439-L473) `PaymentReconciliation.get_difference_amount`

**Tests cited** `TestPaymentReconciliation.test_difference_amount_via_journal_entry`, `TestPaymentReconciliation.test_difference_amount_via_payment_entry`, `TestPaymentReconciliation.test_no_difference_amount_for_base_currency_accounts`, `TestPaymentReconciliation.test_foreign_currency_reverse_payment_entry_gain_for_supplier`, `TestPaymentReconciliation.test_foreign_currency_reverse_payment_entry_at_same_rate_has_no_gain_loss`

---

<a id="e-acc-pay-128"></a>

### E-ACC-PAY-128 · Automation switch

`integration` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.is_auto_process_enabled` · applies to Payment Reconciliation · confidence high

Return the current Accounts Settings value of `auto_reconcile_payments` without changing the process.

**Conditions**

- Return the current Accounts Settings value of `auto_reconcile_payments` without changing the process.

**Settings**

- Accounts Settings `auto_reconcile_payments` indicates automatic processing.

**Evidence** [payment_reconciliation.py L476–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L476-L477) `PaymentReconciliation.is_auto_process_enabled`

---

<a id="e-acc-pay-129"></a>

### E-ACC-PAY-129 · Edited difference

`calculation` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.calculate_difference_on_allocation_change` · applies to Payment Reconciliation · confidence high

Build a name-keyed rate map from both lists using invoice conversion rates, matching journal party account rates and Payment Entry source rates for Receive or target rates otherwise. Replace the first target rate and only replace the first payment rate for sales or purchase invoices. Return zero unless the party account is foreign and the target rate is truthy and differs from the payment rate, defaulting an absent payment rate key to one. Round the edited amount at allocation precision, multiply by each rate and round each product at difference precision. Subtract target from payment except for Payable targeting Payment Entry or Journal Entry, where subtraction reverses. Use the selected account, party type and party for journal rows. [E-ACC-PAY-139](/kb/rules/e-acc-pay-2/#e-acc-pay-139) gives collision order. A missing map result writes a null rate, distinct from an absent payment rate key. These reads have no company, submission, ordering or limit condition. Later results for the same journal parent win. Neither list has an empty-input guard. A present null payment rate can fail multiplication when the target rate is nonzero and the account is foreign.

**Conditions**

- Both lists must contain a first row. Replace the first payment rate only for Sales Invoice or Purchase Invoice. The calculation requires a foreign ledger and distinct rates with a truthy target rate.

**Formula**

Difference = rounded payment product less rounded target product, negated for Payable against Payment Entry or Journal Entry.

**Evidence** [payment_reconciliation.py L480–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L480-L489) `PaymentReconciliation.calculate_difference_on_allocation_change`; [payment_reconciliation.py L439–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L439-L473) `PaymentReconciliation.get_difference_amount`; [payment_reconciliation.py L668–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L668-L755) `PaymentReconciliation.get_invoice_exchange_map`

**Tests cited** `TestPaymentReconciliation.test_difference_amount_via_payment_entry`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-130"></a>

### E-ACC-PAY-130 · Sequential allocation

`calculation` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.allocate_entries` · applies to Payment Reconciliation · confidence high

Validate tables. For each payment in input order retain its starting amount and visit invoices in supplied order. Allocate the lesser remaining balance and subtract from both, zeroing the exhausted side. Stop this payment at zero, otherwise continue through exhausted invoices. Exhausting the invoice loop without a break ends the outer loop. Replace allocations with nonzero results only. The validation checks the document grids, while the loop mutates the supplied lists. It converts operands to numbers for subtraction without precision rounding.

**Conditions**

- Stop this payment at zero, otherwise continue through exhausted invoices.
- Exhausting the invoice loop without a break ends the outer loop.
- Replace allocations with nonzero results only.

**Steps**

1. Validate tables.
2. For each payment in input order retain its starting amount and visit invoices in supplied order.
3. Allocate the lesser remaining balance and subtract from both, zeroing the exhausted side.
4. Stop this payment at zero, otherwise continue through exhausted invoices.
5. Exhausting the invoice loop without a break ends the outer loop.
6. Replace allocations with nonzero results only.

**Refused when**

- An empty invoice grid stops allocation and reports missing invoices.
- An empty payment grid stops allocation and reports missing payments.

**Formula**

Allocation = minimum of remaining payment and invoice outstanding.

**Evidence** [payment_reconciliation.py L492–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L492-L515) `PaymentReconciliation.allocate_entries`; [payment_reconciliation.py L530–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L530-L544) `PaymentReconciliation.allocate_entries`; [payment_reconciliation.py L661–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L661-L666) `PaymentReconciliation.validate_entries`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`, `TestPaymentReconciliation.test_cr_note_split_across_invoices_floating_point_precision`

---

<a id="e-acc-pay-131"></a>

### E-ACC-PAY-131 · Allocation rates and dates

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.allocate_entries` · applies to Payment Reconciliation · confidence high

Use mapped invoice rate and refresh the payment rate only for invoice notes. Compute the difference and use Company `exchange_gain_loss_account`. Default gain or loss date to payment date. Only for nonadvances use invoice date for Invoice or today for Reconciliation Date. The setting defaults to Payment. The advance test uses the input payment flag, which the allocation constructor does not itself copy.

**Conditions**

- Use mapped invoice rate and refresh the payment rate only for invoice notes.
- Only for nonadvances use invoice date for Invoice or today for Reconciliation Date.

**Steps**

1. Use mapped invoice rate and refresh the payment rate only for invoice notes.
2. Compute the difference and use Company `exchange_gain_loss_account`.
3. Default gain or loss date to payment date.
4. Only for nonadvances use invoice date for Invoice or today for Reconciliation Date.

**Settings**

- Accounts Settings `exchange_gain_loss_posting_date` selects the nonadvance date.
- Company `exchange_gain_loss_account` supplies the difference account.

**Evidence** [payment_reconciliation.py L495–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L495-L502) `PaymentReconciliation.allocate_entries`; [payment_reconciliation.py L516–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L516-L528) `PaymentReconciliation.allocate_entries`; [accounts_settings.json L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L538-L545) `<module>`; [payment_reconciliation.py L553–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L553-L571) `PaymentReconciliation.get_allocated_entry`

**Tests cited** `TestPaymentReconciliation.test_advance_payment_reconciliation_date`

---

<a id="e-acc-pay-132"></a>

### E-ACC-PAY-132 · Allocation snapshot

`defaulting` · trigger `called-by:PaymentReconciliation.allocate_entries` · applies to Payment Reconciliation · confidence high

Copy payment identity and row, invoice type and number, starting and current payment balances, allocation, payment difference, invoice currency and payment cost center. Overlay nonempty selected dimensions including any replacement cost center.

**Evidence** [payment_reconciliation.py L553–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L553-L571) `PaymentReconciliation.get_allocated_entry`; [payment_reconciliation.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L546-L551) `PaymentReconciliation.update_dimension_values_in_allocated_entries`

**Tests cited** `TestPaymentReconciliation.test_differing_cost_center_on_invoice_and_payment`

---

<a id="e-acc-pay-133"></a>

### E-ACC-PAY-133 · Route reconciliation

`integration` · trigger `called-by:PaymentReconciliation.reconcile` · applies to Payment Reconciliation · confidence high

Run the regional tax adjustment hook, empty by default. Choose account currency credit for Receivable and debit otherwise. Ignore rows without invoice number or allocation. Reconcile ordinary rows first with the reference refresh skip flag default false, then invoice notes separately with company. Pass dimensions to both.

**Conditions**

- Choose account currency credit for Receivable and debit otherwise.
- Ignore rows without invoice number or allocation.
- Reconcile ordinary rows first with the reference refresh skip flag default false, then invoice notes separately with company.

**Steps**

1. Run the regional tax adjustment hook, empty by default.
2. Choose account currency credit for Receivable and debit otherwise.
3. Ignore rows without invoice number or allocation.
4. Reconcile ordinary rows first with the reference refresh skip flag default false, then invoice notes separately with company.
5. Pass dimensions to both.

**Evidence** [payment_reconciliation.py L573–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L573-L597) `PaymentReconciliation.reconcile_allocations`; [payment_reconciliation.py L966–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L966-L967) `adjust_allocations_for_taxes`

**Tests cited** `TestPaymentReconciliation.test_payment_against_invoice`, `TestPaymentReconciliation.test_journal_against_invoice`, `TestPaymentReconciliation.test_cr_note_against_invoice`

---

<a id="e-acc-pay-134"></a>

### E-ACC-PAY-134 · Rebuild linked balances

`posting` · trigger `called-by:PaymentReconciliation.reconcile` · applies to Payment Reconciliation · confidence high

Group ordinary rows by voucher type and number and suspend party validation. Check each source and allocation, build dimensions and update journal links with exchange journals or defer payment saves and reduce a truthy new outstanding by allocation if no outstanding supplied. Save bypassing permissions. For separate advances post each changed row, otherwise delete both payment ledger sets, rebuild and balance the general map and recreate payment entries as advance adjustments without automatic outstanding updates. Refresh linked targets and schedules and restore party validation. The validation flag resets after successful group processing without a finally guard. Journal links save during the loop and again at group end.

**Conditions**

- Check each source and allocation, build dimensions and update journal links with exchange journals or defer payment saves and reduce a truthy new outstanding by allocation if no outstanding supplied.
- For separate advances post each changed row, otherwise delete both payment ledger sets, rebuild and balance the general map and recreate payment entries as advance adjustments without automatic outstanding updates.

**Steps**

1. Group ordinary rows by voucher type and number and suspend party validation.
2. Check each source and allocation, build dimensions and update journal links with exchange journals or defer payment saves and reduce a truthy new outstanding by allocation if no outstanding supplied.
3. Save bypassing permissions.
4. For separate advances post each changed row, otherwise delete both payment ledger sets, rebuild and balance the general map and recreate payment entries as advance adjustments without automatic outstanding updates.
5. Refresh linked targets and schedules and restore party validation.

**Porting notes**

- The flag reset is outside a finally block.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Rebuilt voucher debits | Rebuilt voucher credits | Adjusted voucher map | Unlink via voucher procedures |

**Evidence** [payment_reconciliation.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L593-L594) `PaymentReconciliation.reconcile_allocations`; [utils.py L511–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L511-L582) `reconcile_against_document`; [utils.py L733–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L733-L737) `update_reference_in_journal_entry`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_foreign_currency_reconciliation_keeps_base_amounts_of_payment_schedule`

---

<a id="e-acc-pay-135"></a>

### E-ACC-PAY-135 · Manual reconciliation

`integration` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.reconcile` · applies to Payment Reconciliation · confidence high

When `auto_reconcile_payments` is enabled, manual reconciliation checks for a submitted Running or Paused process with the same company, party type, party and ledger. A match blocks reconciliation and the error links to that process. Otherwise the service validates and applies the allocations, reports success and reloads open entries.

**Conditions**

- When `auto_reconcile_payments` is enabled, manual reconciliation checks for a submitted Running or Paused process with the same company, party type, party and ledger.
- Otherwise the service validates and applies the allocations, reports success and reloads open entries.

**Steps**

1. When `auto_reconcile_payments` is enabled, manual reconciliation checks for a submitted Running or Paused process with the same company, party type, party and ledger.
2. A match blocks reconciliation and the error links to that process.
3. Otherwise the service validates and applies the allocations, reports success and reloads open entries.

**Settings**

- Accounts Settings `auto_reconcile_payments` enables the conflict check.

**Refused when**

- When automation is enabled and a submitted running or paused process matches the party, company and ledger, block reconciliation and link to the conflicting process.

**Evidence** [payment_reconciliation.py L600–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L600-L623) `PaymentReconciliation.reconcile`; [process_payment_reconciliation.py L549–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L549-L571) `is_any_doc_running`

**Tests cited** `TestPaymentReconciliation.test_payment_against_invoice`

---

<a id="e-acc-pay-136"></a>

### E-ACC-PAY-136 · Reconciliation payload

`defaulting` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

Carry both voucher identities, source row, main ledger, exchange rate, party identity, advance flag and side. Convert initial, remaining, allocated and difference amounts to numbers and include difference account, exchange and note dates, cost center and populated dimensions. Currency is not copied here.

**Steps**

1. Carry both voucher identities, source row, main ledger, exchange rate, party identity, advance flag and side.
2. Convert initial, remaining, allocated and difference amounts to numbers and include difference account, exchange and note dates, cost center and populated dimensions.
3. Currency is not copied here.

**Evidence** [payment_reconciliation.py L625–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L625-L654) `PaymentReconciliation.get_payment_details`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-137"></a>

### E-ACC-PAY-137 · Retrieval prerequisites

`validation` · trigger `called-by:PaymentReconciliation.get_nonreconciled_payment_entries` · applies to Payment Reconciliation · confidence high

Stop at the first absent company, party type, party or receivable or payable ledger in that order and ask for that selection.

**Refused when**

- Stop at the first absent company, party type, party or receivable or payable ledger in that order and ask for that selection.

**Evidence** [payment_reconciliation.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L656-L659) `PaymentReconciliation.check_mandatory_to_fetch`

---

<a id="e-acc-pay-138"></a>

### E-ACC-PAY-138 · Allocation prerequisites

`validation` · trigger `called-by:PaymentReconciliation.allocate_entries` · applies to Payment Reconciliation · confidence high

Reject an empty invoice grid and report that invoices are missing. Then reject an empty payment grid and report that payments are missing.

**Conditions**

- Reject an empty invoice grid and report that invoices are missing.
- Then reject an empty payment grid and report that payments are missing.

**Refused when**

- Reject an empty invoice grid and report that invoices are missing.
- Then reject an empty payment grid and report that payments are missing.

**Evidence** [payment_reconciliation.py L661–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L661-L666) `PaymentReconciliation.validate_entries`

---

<a id="e-acc-pay-139"></a>

### E-ACC-PAY-139 · Rate index

`defaulting` · trigger `called-by:PaymentReconciliation.allocate_entries,PaymentReconciliation.calculate_difference_on_allocation_change` · applies to Payment Reconciliation · confidence high

Collect identities from both sides. Index by name alone, loading sales then purchase invoice conversion rates, then journal row rates for the selected party type, party and ledger, then Payment Entry source rates for Receive or target rates otherwise. Later values overwrite earlier collisions. Skip each empty group. No explicit order, limit, company or status condition applies. For journals deduplicate the requested parent names and retain the last rate per parent.

**Conditions**

- Index by name alone, loading sales then purchase invoice conversion rates, then journal row rates for the selected party type, party and ledger, then Payment Entry source rates for Receive or target rates otherwise.

**Steps**

1. Collect identities from both sides.
2. Index by name alone, loading sales then purchase invoice conversion rates, then journal row rates for the selected party type, party and ledger, then Payment Entry source rates for Receive or target rates otherwise.
3. Later values overwrite earlier collisions.

**Evidence** [payment_reconciliation.py L668–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L668-L755) `PaymentReconciliation.get_invoice_exchange_map`

**Tests cited** `TestPaymentReconciliation.test_payment_against_foreign_currency_journal`, `TestPaymentReconciliation.test_foreign_currency_reverse_payment_entry_against_payment_entry_for_customer`

---

<a id="e-acc-pay-140"></a>

### E-ACC-PAY-140 · Remaining payment

`validation` · trigger `called-by:PaymentReconciliation.reconcile` · applies to Payment Reconciliation · confidence high

Keep the first outstanding per invoice type and number. Consider rows with target type, number and nonzero allocation. Reject a numeric allocation above that row’s remaining amount without tolerance and report the row, allocation and maximum.

**Conditions**

- Consider rows with target type, number and nonzero allocation.
- Reject a numeric allocation above that row’s remaining amount without tolerance and report the row, allocation and maximum.

**Steps**

1. Keep the first outstanding per invoice type and number.
2. Consider rows with target type, number and nonzero allocation.
3. Reject a numeric allocation above that row’s remaining amount without tolerance and report the row, allocation and maximum.

**Refused when**

- Reject a numeric allocation above that row’s remaining amount without tolerance and report the row, allocation and maximum.

**Evidence** [payment_reconciliation.py L757–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L757-L775) `PaymentReconciliation.validate_allocation`

**Tests cited** `TestPaymentReconciliation.test_allocation_cannot_exceed_invoice_balance`

---

<a id="e-acc-pay-141"></a>

### E-ACC-PAY-141 · Remaining invoice

`validation` · trigger `called-by:PaymentReconciliation.reconcile` · applies to Payment Reconciliation · confidence high

For rows with target type, number and nonzero allocation use remaining invoice outstanding or zero for missing keys. Refuse an excess strictly greater than 0.009 and display the row and invoice limit. Otherwise decrement that invoice’s running balance by the allocation.

**Conditions**

- For rows with target type, number and nonzero allocation use remaining invoice outstanding or zero for missing keys.
- Otherwise decrement that invoice’s running balance by the allocation.

**Steps**

1. For rows with target type, number and nonzero allocation use remaining invoice outstanding or zero for missing keys.
2. Refuse an excess strictly greater than 0.009 and display the row and invoice limit.
3. Otherwise decrement that invoice’s running balance by the allocation.

**Refused when**

- Refuse an excess strictly greater than 0.009 and display the row and invoice limit.

**Evidence** [payment_reconciliation.py L777–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L777-L789) `PaymentReconciliation.validate_allocation`; [payment_reconciliation.py L765–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L765-L769) `PaymentReconciliation.validate_allocation`

**Tests cited** `TestPaymentReconciliation.test_allocation_cannot_exceed_invoice_balance`, `TestProcessPaymentReconciliation.test_worker_rejects_allocation_after_invoice_balance_changes`

---

<a id="e-acc-pay-142"></a>

### E-ACC-PAY-142 · No usable rows

`validation` · trigger `called-by:PaymentReconciliation.reconcile` · applies to Payment Reconciliation · confidence high

If no allocation supplies invoice type, number and nonzero amount, refuse and report an empty allocation table.

**Conditions**

- If no allocation supplies invoice type, number and nonzero amount, refuse and report an empty allocation table.

**Refused when**

- If no allocation supplies invoice type, number and nonzero amount, refuse and report an empty allocation table.

**Evidence** [payment_reconciliation.py L791–792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L791-L792) `PaymentReconciliation.validate_allocation`; [payment_reconciliation.py L765–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L765-L769) `PaymentReconciliation.validate_allocation`

---

<a id="e-acc-pay-143"></a>

### E-ACC-PAY-143 · Ledger dimensions

`permission` · trigger `called-by:PaymentReconciliation.build_qb_filter_conditions` · applies to Payment Reconciliation · confidence high

Check only actual payment ledger columns. Reject a selected value outside a nonempty permitted set, otherwise match the selection exactly. Without a selection and with restrictions, admit only permitted values in strict mode and also admit null or empty values in non-strict mode. With neither selection nor restrictions this dimension adds no filter. Permissions come from the current user and include values applicable to all types or to Payment Ledger Entry.

**Conditions**

- Only existing ledger columns participate. Permission restrictions must be nonempty for membership checks.

**Settings**

- System Settings `apply_strict_user_permissions` defaults off and excludes blank alternatives when enabled.

**Refused when**

- A selected value outside the permitted set causes an access denial naming the dimension and value.

**Evidence** [payment_reconciliation.py L794–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L794-L806) `PaymentReconciliation.build_dimensions_filter_conditions`; [payment_reconciliation.py L174–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L174-L188) `PaymentReconciliation.get_permitted_dimension_values`; [system_settings.json L262–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L262-L268) `<module>`; [payment_reconciliation.py L80–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L80-L81) `PaymentReconciliation.user_permissions`; [permissions.py L809–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L825) `get_allowed_docs_for_doctype`

**Tests cited** `TestPaymentReconciliation.test_user_permission_on_accounting_dimension_filters_vouchers`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-144"></a>

### E-ACC-PAY-144 · Ledger windows

`defaulting` · trigger `called-by:PaymentReconciliation.get_dr_or_cr_notes,PaymentReconciliation.get_invoice_entries` · applies to Payment Reconciliation · confidence high

Reset all common, dimension and posting conditions and match company. Apply a supplied cost center for invoices or returns. Use inclusive supplied invoice dates for invoices, otherwise inclusive payment dates for returns, then add dimension restrictions.

**Conditions**

- Use inclusive supplied invoice dates for invoices, otherwise inclusive payment dates for returns, then add dimension restrictions.

**Steps**

1. Reset all common, dimension and posting conditions and match company.
2. Apply a supplied cost center for invoices or returns.
3. Use inclusive supplied invoice dates for invoices, otherwise inclusive payment dates for returns, then add dimension restrictions.

**Evidence** [payment_reconciliation.py L808–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L808-L831) `PaymentReconciliation.build_qb_filter_conditions`

**Tests cited** `TestPaymentReconciliation.test_filter_posting_date`, `TestPaymentReconciliation.test_filter_posting_date_case2`

---

<a id="e-acc-pay-145"></a>

### E-ACC-PAY-145 · Note recheck

`validation` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

If current absolute note outstanding less allocation rounds below zero at allocation precision, stop and ask for a fresh retrieval because the note changed.

**Conditions**

- If current absolute note outstanding less allocation rounds below zero at allocation precision, stop and ask for a fresh retrieval because the note changed.

**Refused when**

- If current absolute note outstanding less allocation rounds below zero at allocation precision, stop and ask for a fresh retrieval because the note changed.

**Evidence** [payment_reconciliation.py L854–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L854-L869) `reconcile_dr_cr_note`

**Tests cited** `TestPaymentReconciliation.test_cr_note_partial_against_invoice`

---

<a id="e-acc-pay-146"></a>

### E-ACC-PAY-146 · Note reconciliation journal

`posting` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

Create Credit Note for sales returns and Debit Note otherwise on supplied note date or today. Set multi-currency on differing currency. Use the same party ledger and invoice rate twice, applying absolute allocation on the supplied side against the target and the smaller absolute allocation or unadjusted amount opposite against the return. Use supplied or default cost center, company-currency row remarks and overlay active dimensions on both. Submit as system generated ignoring mandatory and exchange rate checks with journal remark generation disabled. The ordinary detail builder omits currency, so missing currency can trigger multi-currency mode. Even missing dimension values overwrite row defaults on both sides.

**Conditions**

- Create Credit Note for sales returns and Debit Note otherwise on supplied note date or today.
- Submit as system generated ignoring mandatory and exchange rate checks with journal remark generation disabled.

**Steps**

1. Create Credit Note for sales returns and Debit Note otherwise on supplied note date or today.
2. Set multi-currency on differing currency.
3. Use the same party ledger and invoice rate twice, applying absolute allocation on the supplied side against the target and the smaller absolute allocation or unadjusted amount opposite against the return.
4. Use supplied or default cost center, company-currency row remarks and overlay active dimensions on both.
5. Submit as system generated ignoring mandatory and exchange rate checks with journal remark generation disabled.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Return for credit-side target, otherwise target | Target for credit-side target, otherwise return | Absolute account currency allocation with capped return leg | Journal cancellation |

**Evidence** [payment_reconciliation.py L871–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L871-L933) `reconcile_dr_cr_note`; [payment_reconciliation.py L625–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L625-L654) `PaymentReconciliation.get_payment_details`

**Tests cited** `TestPaymentReconciliation.test_credit_note_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cr_note_against_invoice`, `TestPaymentReconciliation.test_reconciliation_purchase_invoice_against_return`

---

<a id="e-acc-pay-147"></a>

### E-ACC-PAY-147 · Return exchange journal

`posting` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

Skip zero differences. For Customer debit the party for positive difference and credit for negative, reversing for other parties. Post the opposite side to the difference account against the new journal and the party side against the note. Save and submit a system multi-currency journal on difference date or today with supplied or default cost center and dimensions, zero account amounts and party and difference rates zero and one respectively. Reject a missing difference account and request company configuration. Reject a difference account outside company currency and name the required currency. Apply all active dimensions last to both rows, including missing values. This can erase even a company default cost center. Neither reference supplies a detail number.

**Conditions**

- Skip zero differences.
- Save and submit a system multi-currency journal on difference date or today with supplied or default cost center and dimensions, zero account amounts and party and difference rates zero and one respectively.
- Reject a missing difference account and request company configuration.
- Reject a difference account outside company currency and name the required currency.

**Steps**

1. Skip zero differences.
2. For Customer debit the party for positive difference and credit for negative, reversing for other parties.
3. Post the opposite side to the difference account against the new journal and the party side against the note.
4. Save and submit a system multi-currency journal on difference date or today with supplied or default cost center and dimensions, zero account amounts and party and difference rates zero and one respectively.
5. Reject a missing difference account and request company configuration.
6. Reject a difference account outside company currency and name the required currency.

**Refused when**

- Reject a missing difference account and request company configuration.
- Reject a difference account outside company currency and name the required currency.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for positive customer or negative other, otherwise difference account | Opposite account | Absolute base difference | Linked exchange journal cancellation |

**Evidence** [payment_reconciliation.py L935–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L935-L962) `reconcile_dr_cr_note`; [utils.py L2724–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2801) `create_gain_loss_journal`; [payment_reconciliation.py L919–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L919-L933) `reconcile_dr_cr_note`; [payment_reconciliation.py L72–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L72-L77) `PaymentReconciliation.__init__`; [payment_reconciliation.py L596–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L596-L597) `PaymentReconciliation.reconcile_allocations`; [payment_reconciliation.py L646–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L646-L654) `PaymentReconciliation.get_payment_details`; [accounting_dimension.py L349–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L375) `get_dimensions`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-148"></a>

### E-ACC-PAY-148 · Dimension queries

`integration` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.get_queries_for_dimension_filters` · applies to Payment Reconciliation · confidence high

Return filters keyed by dimension field. Include company only if supplied and supported by the target and restrict tree dimensions to leaves. Use enabled dimensions without automatically appending cost center or project.

**Conditions**

- Include company only if supplied and supported by the target and restrict tree dimensions to leaves.

**Evidence** [payment_reconciliation.py L971–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L971-L984) `get_queries_for_dimension_filters`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`

---

<a id="e-acc-pay-149"></a>

### E-ACC-PAY-149 · Manual account pickers

`defaulting` · trigger `client` · applies to Payment Reconciliation · confidence high

On load use default company and clear party type, party and main account. Offer registered types and company leaves. Main ledgers follow registered type and Customer Asset or otherwise Liability, except Employee allows either party type of ledger and either root. Advances require Customer Liability Receivable or otherwise Asset Payable. Restrict cash ledgers to Bank or Cash and cost centers to company leaves in all grids.

**Conditions**

- Main ledgers follow registered type and Customer Asset or otherwise Liability, except Employee allows either party type of ledger and either root.
- Advances require Customer Liability Receivable or otherwise Asset Payable.

**Steps**

1. On load use default company and clear party type, party and main account.
2. Offer registered types and company leaves.
3. Main ledgers follow registered type and Customer Asset or otherwise Liability, except Employee allows either party type of ledger and either root.
4. Advances require Customer Liability Receivable or otherwise Asset Payable.
5. Restrict cash ledgers to Bank or Cash and cost centers to company leaves in all grids.

**Evidence** [payment_reconciliation.js L8–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L8-L83) `<module>`

---

<a id="e-acc-pay-150"></a>

### E-ACC-PAY-150 · Reconciliation actions

`defaulting` · trigger `client` · applies to Payment Reconciliation · confidence high

Disable saving and manual grid additions and deletions. Consume route options with party and fetch if an account resolves. With an account offer fetch and warn about matching jobs if automation is enabled. With both grids offer allocation and with allocations prioritize reconciliation. Install returned dimension filters.

**Conditions**

- Consume route options with party and fetch if an account resolves.
- With an account offer fetch and warn about matching jobs if automation is enabled.
- With both grids offer allocation and with allocations prioritize reconciliation.

**Steps**

1. Disable saving and manual grid additions and deletions.
2. Consume route options with party and fetch if an account resolves.
3. With an account offer fetch and warn about matching jobs if automation is enabled.
4. With both grids offer allocation and with allocations prioritize reconciliation.
5. Install returned dimension filters.

**Evidence** [payment_reconciliation.js L85–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L85-L182) `<module>`

---

<a id="e-acc-pay-151"></a>

### E-ACC-PAY-151 · Reset reconciliation

`defaulting` · trigger `client` · applies to Payment Reconciliation · confidence high

Company changes clear party and main ledger and type changes clear party. Party changes clear main ledger and grids and request both accounts when type and party exist without main ledger. A string sets only main, an array main then advance. Main ledger changes clear grids and refresh. Either name filter triggers retrieval. Only successful truthy results assign accounts. A one-element array leaves advance undefined. A string response leaves any previous advance untouched. Refresh after the callback.

**Conditions**

- Party changes clear main ledger and grids and request both accounts when type and party exist without main ledger.
- A string sets only main, an array main then advance.

**Steps**

1. Company changes clear party and main ledger and type changes clear party.
2. Party changes clear main ledger and grids and request both accounts when type and party exist without main ledger.
3. A string sets only main, an array main then advance.
4. Main ledger changes clear grids and refresh.
5. Either name filter triggers retrieval.

**Evidence** [payment_reconciliation.js L184–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L184-L240) `<module>`

---

<a id="e-acc-pay-152"></a>

### E-ACC-PAY-152 · Empty retrieval

`validation` · trigger `client` · applies to Payment Reconciliation · confidence high

Clear allocations before fetching. If both grids are empty report no matches for the party and account. If only invoices are absent report no outstanding invoices. If only payments are absent report no unmatched payments. Otherwise refresh.

**Conditions**

- Clear allocations before fetching.
- If both grids are empty report no matches for the party and account.
- If only invoices are absent report no outstanding invoices.
- If only payments are absent report no unmatched payments.
- Otherwise refresh.

**Steps**

1. Clear allocations before fetching.
2. If both grids are empty report no matches for the party and account.
3. If only invoices are absent report no outstanding invoices.
4. If only payments are absent report no unmatched payments.
5. Otherwise refresh.

**Refused when**

- If both grids are empty report no matches for the party and account.
- If only invoices are absent report no outstanding invoices.
- If only payments are absent report no unmatched payments.

**Evidence** [payment_reconciliation.js L242–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L242-L260) `<module>`

---

<a id="e-acc-pay-153"></a>

### E-ACC-PAY-153 · Selected rows

`defaulting` · trigger `client` · applies to Payment Reconciliation · confidence high

For each side independently use selected children when available or all rows otherwise. Send both lists for allocation and refresh.

**Conditions**

- For each side independently use selected children when available or all rows otherwise.

**Evidence** [payment_reconciliation.js L262–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L262-L282) `<module>`

---

<a id="e-acc-pay-154"></a>

### E-ACC-PAY-154 · Difference dialog

`integration` · trigger `client` · applies to Payment Reconciliation · confidence high

For nonzero differences require a posting date and company leaf difference ledger per affected allocation, keeping amount and source read-only. Copy choices by child name before reconciling. With no differences reconcile directly. Clear allocations and refresh after the call.

**Conditions**

- For nonzero differences require a posting date and company leaf difference ledger per affected allocation, keeping amount and source read-only.
- Copy choices by child name before reconciling.
- With no differences reconcile directly.
- Clear allocations and refresh after the call.

**Steps**

1. For nonzero differences require a posting date and company leaf difference ledger per affected allocation, keeping amount and source read-only.
2. Copy choices by child name before reconciling.
3. With no differences reconcile directly.
4. Clear allocations and refresh after the call.

**Evidence** [payment_reconciliation.js L284–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L284-L409) `<module>`

---

<a id="e-acc-pay-155"></a>

### E-ACC-PAY-155 · Edited payment balances

`calculation` · trigger `client` · applies to Payment Reconciliation · confidence high

Match invoices and payments by name. Walk allocations sharing the payment name from the first matching payment amount. While remaining is nonzero update the preallocation balance only for allocations within it and subtract them. Recompute the edited difference remotely and replace only on a truthy response, leaving stale differences on zero.

**Conditions**

- While remaining is nonzero update the preallocation balance only for allocations within it and subtract them.
- Recompute the edited difference remotely and replace only on a truthy response, leaving stale differences on zero.

**Steps**

1. Match invoices and payments by name.
2. Walk allocations sharing the payment name from the first matching payment amount.
3. While remaining is nonzero update the preallocation balance only for allocations within it and subtract them.
4. Recompute the edited difference remotely and replace only on a truthy response, leaving stale differences on zero.

**Formula**

Remaining = previous amount − accepted allocation.

**Evidence** [payment_reconciliation.js L412–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L412-L446) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-156"></a>

### E-ACC-PAY-156 · Discard request

`state` · trigger `on_discard` · applies to Payment Request · confidence high

Discarding a request writes Cancelled directly to the stored status.

**Evidence** [payment_request.py L129–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L129-L130) `PaymentRequest.on_discard`

---

<a id="e-acc-pay-157"></a>

### E-ACC-PAY-157 · Request validation order

`state` · trigger `validate` · applies to Payment Request · confidence high

Validate mode and set local records to Draft. Validate source identity, load it and check read permission unless `portal_payment` is set. Then check company, party, bank and print format, adjust schedule excess and validate references, amount and subscriptions in order. Currency validation is inactive here. Deny nonportal requests when the reference cannot be read.

**Conditions**

- Validate source identity, load it and check read permission unless `portal_payment` is set.
- Deny nonportal requests when the reference cannot be read.

**Steps**

1. Validate mode and set local records to Draft.
2. Validate source identity, load it and check read permission unless `portal_payment` is set.
3. Then check company, party, bank and print format, adjust schedule excess and validate references, amount and subscriptions in order.
4. Currency validation is inactive here.
5. Deny nonportal requests when the reference cannot be read.

**Refused when**

- Deny nonportal requests when the reference cannot be read.

**Evidence** [payment_request.py L132–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L132-L148) `PaymentRequest.validate`

**Tests cited** `TestPaymentRequest.test_payment_request_requires_read_permission_on_reference`

---

<a id="e-acc-pay-158"></a>

### E-ACC-PAY-158 · Party field

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

Skip party checks without a party type. Reject a type whose normalized field is absent on the source and identify the unsupported party type and source.

**Conditions**

- Skip party checks without a party type.
- Reject a type whose normalized field is absent on the source and identify the unsupported party type and source.

**Refused when**

- Reject a type whose normalized field is absent on the source and identify the unsupported party type and source.

**Evidence** [payment_request.py L150–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L150-L163) `PaymentRequest.validate_party`

**Tests cited** `TestPaymentRequest.test_payment_request_party_follows_reference`

---

<a id="e-acc-pay-159"></a>

### E-ACC-PAY-159 · Party identity

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

When a request supplies a party type and party, the party must equal the source field derived from that type. A different party blocks the request and the error identifies the party and the conflicting source.

**Conditions**

- A party type was supplied, its normalized field exists on the source, and the request has a party to compare.
- When a request supplies a party type and party, the party must equal the source field derived from that type.

**Refused when**

- If supplied party differs from the source party field, reject and identify the party and document mismatch.

**Evidence** [payment_request.py L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L165-L174) `PaymentRequest.validate_party`; [payment_request.py L150–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L150-L155) `PaymentRequest.validate_party`

**Tests cited** `TestPaymentRequest.test_payment_request_party_follows_reference`

---

<a id="e-acc-pay-160"></a>

### E-ACC-PAY-160 · Request bank availability

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

Skip blank bank links. Reject a supplied bank account missing from cache lookup or disabled and identify the unavailable account.

**Conditions**

- Skip blank bank links.
- Reject a supplied bank account missing from cache lookup or disabled and identify the unavailable account.

**Refused when**

- Reject a supplied bank account missing from cache lookup or disabled and identify the unavailable account.

**Evidence** [payment_request.py L176–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L176-L187) `PaymentRequest.validate_bank_account`

---

<a id="e-acc-pay-161"></a>

### E-ACC-PAY-161 · Request company bank

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

For a company account require a company and exact ownership or report that the bank account does not belong to that company.

**Conditions**

- The request supplies a bank account and the cached lookup has returned an enabled record.
- For a company account require a company and exact ownership or report that the bank account does not belong to that company.

**Refused when**

- For a company account require a company and exact ownership or report that the bank account does not belong to that company.

**Evidence** [payment_request.py L189–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L189-L195) `PaymentRequest.validate_bank_account`; [payment_request.py L176–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L176-L186) `PaymentRequest.validate_bank_account`

---

<a id="e-acc-pay-162"></a>

### E-ACC-PAY-162 · Request party bank

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

For a noncompany account reject missing party type or party or either ownership mismatch and identify the expected party.

**Conditions**

- The request supplies a bank account and the cached lookup has returned an enabled record.
- For a noncompany account reject missing party type or party or either ownership mismatch and identify the expected party.

**Refused when**

- For a noncompany account reject missing party type or party or either ownership mismatch and identify the expected party.

**Evidence** [payment_request.py L196–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L196-L206) `PaymentRequest.validate_bank_account`; [payment_request.py L176–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L176-L186) `PaymentRequest.validate_bank_account`

---

<a id="e-acc-pay-163"></a>

### E-ACC-PAY-163 · Reference total

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

Skip empty reference tables. Reject if the numeric row sum rounded to grand total precision differs from the numeric grand total and explain that they must agree.

**Conditions**

- Skip empty reference tables.
- Reject if the numeric row sum rounded to grand total precision differs from the numeric grand total and explain that they must agree.

**Refused when**

- Reject if the numeric row sum rounded to grand total precision differs from the numeric grand total and explain that they must agree.

**Evidence** [payment_request.py L208–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L208-L214) `PaymentRequest.validate_against_payment_reference`

**Tests cited** `TestPaymentRequest.test_payment_request_grand_total_from_selected_schedules`

---

<a id="e-acc-pay-164"></a>

### E-ACC-PAY-164 · Repeated schedule

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

Ignore missing schedule identifiers. When a nonempty schedule appears again, reject it and report duplicate selection.

**Conditions**

- The request has payment reference rows.
- When a nonempty schedule appears again, reject it and report duplicate selection.

**Refused when**

- When a nonempty schedule appears again, reject it and report duplicate selection.

**Evidence** [payment_request.py L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L216-L224) `PaymentRequest.validate_against_payment_reference`; [payment_request.py L208–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L208-L211) `PaymentRequest.validate_against_payment_reference`

---

<a id="e-acc-pay-165"></a>

### E-ACC-PAY-165 · Request source

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

Reject a missing type or name and ask for a source document. Reject any type outside sales and purchase orders and invoices, POS Invoice and Fees and identify the unsupported type.

**Conditions**

- Reject a missing type or name and ask for a source document.
- Reject any type outside sales and purchase orders and invoices, POS Invoice and Fees and identify the unsupported type.

**Refused when**

- Reject a missing type or name and ask for a source document.
- Reject any type outside sales and purchase orders and invoices, POS Invoice and Fees and identify the unsupported type.

**Evidence** [payment_request.py L226–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L226-L235) `PaymentRequest.validate_reference_document`; [payment_request.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L26-L33) `<module>`

**Tests cited** `TestPaymentRequest.test_payment_request_reference_doctype_must_be_allowed`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-166"></a>

### E-ACC-PAY-166 · Print compatibility

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

A payment request may use a blank print format or Standard without a lookup. For another format, validation rejects a stored document type that differs from the reference type and identifies the incompatible combination.

**Conditions**

- A payment request may use a blank print format or Standard without a lookup.
- For another format, validation rejects a stored document type that differs from the reference type and identifies the incompatible combination.

**Refused when**

- For other formats reject a stored document type different from the source type and name the invalid combination.

**Evidence** [payment_request.py L237–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L237-L247) `PaymentRequest.validate_print_format`

**Tests cited** `TestPaymentRequest.test_payment_request_print_format_must_match_reference`

---

<a id="e-acc-pay-167"></a>

### E-ACC-PAY-167 · Company agreement

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

If the request and its source specify different companies, validation stops. The error identifies both companies and the source document.

**Conditions**

- If the request and its source specify different companies, validation stops.

**Refused when**

- Reject unequal request and reference companies and identify both companies and the source document.

**Evidence** [payment_request.py L249–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L249-L259) `PaymentRequest.validate_reference_company`

**Tests cited** `TestPaymentRequest.test_payment_request_company_must_match_reference_company`

---

<a id="e-acc-pay-168"></a>

### E-ACC-PAY-168 · Zero request

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

A request whose grand total equals zero fails validation. The error asks for a nonzero total. This comparison alone does not exclude a negative total.

**Conditions**

- The error asks for a nonzero total.

**Steps**

1. A request whose grand total equals zero fails validation.
2. The error asks for a nonzero total.
3. This comparison alone does not exclude a negative total.

**Refused when**

- Reject a grand total equal to zero and tell the user the amount must be nonzero.

**Evidence** [payment_request.py L261–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L261-L266) `PaymentRequest.validate_payment_request_amount`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-169"></a>

### E-ACC-PAY-169 · Request ceiling

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

For a source other than a Shopping Cart order, the validator calculates the amount available for the payment account. If that amount is zero or absent it stops and reports a prior payment. It rounds the new request total at grand total precision, adds existing request outstanding and rounds the sum at currency precision. A result strictly above the available amount blocks the request and the error identifies the source limit. Equality passes.

**Conditions**

- For a source other than a Shopping Cart order, the validator calculates the amount available for the payment account.
- If that amount is zero or absent it stops and reports a prior payment.

**Steps**

1. For a source other than a Shopping Cart order, the validator calculates the amount available for the payment account.
2. If that amount is zero or absent it stops and reports a prior payment.
3. It rounds the new request total at grand total precision, adds existing request outstanding and rounds the sum at currency precision.
4. A result strictly above the available amount blocks the request and the error identifies the source limit.
5. Equality passes.

**Refused when**

- Outside a cart order, if the source has no available amount for this payment account, stop and report that a payment already exists.
- If existing request outstanding plus the new total rounded at field precision, together rounded at currency precision, exceeds availability, refuse and identify the source limit.

**Evidence** [payment_request.py L268–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L268-L286) `PaymentRequest.validate_payment_request_amount`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`, `TestPaymentRequest.test_schedule_payment_request_counts_credit_note`, `TestPaymentRequest.test_schedule_rounding_difference_does_not_allow_requesting_more`

---

<a id="e-acc-pay-170"></a>

### E-ACC-PAY-170 · Schedule adjustment

`calculation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

Skip requests without references and Shopping Cart orders. Round reference sum less remaining capacity at grand total precision. Only for positive excess within schedule rounding allowance subtract it from the final row and grand total, rounding both at that precision.

**Conditions**

- Skip requests without references and Shopping Cart orders.
- Only for positive excess within schedule rounding allowance subtract it from the final row and grand total, rounding both at that precision.

**Steps**

1. Skip requests without references and Shopping Cart orders.
2. Round reference sum less remaining capacity at grand total precision.
3. Only for positive excess within schedule rounding allowance subtract it from the final row and grand total, rounding both at that precision.

**Formula**

Excess = round(reference sum − source amount + existing requests).

**Evidence** [payment_request.py L288–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L288-L302) `PaymentRequest.set_payment_references_within_requestable_amount`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_for_last_term_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_payment_request_for_all_terms_of_rounded_up_schedule`

---

<a id="e-acc-pay-171"></a>

### E-ACC-PAY-171 · Optional currency check

`validation` · trigger `called-by:PaymentRequest.validate_currency` · applies to Payment Request · confidence high

When separately invoked with a payment account, reject a cached account currency differing from source currency and request matching currencies.

**Conditions**

- When separately invoked with a payment account, reject a cached account currency differing from source currency and request matching currencies.

**Refused when**

- When separately invoked with a payment account, reject a cached account currency differing from source currency and request matching currencies.

**Porting notes**

- This rule describes a direct invocation. No automatic call from the package workflow was established.

**Evidence** [payment_request.py L304–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L304-L309) `PaymentRequest.validate_currency`

---

<a id="e-acc-pay-172"></a>

### E-ACC-PAY-172 · Subscription comparison

`validation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence medium

For subscriptions compare the linked plan gateway with the request gateway account. On mismatch stop and show the subscription row name. Sum one returned rate per row using its quantity and warn if the sum differs from the grand total. The fixed rate contributes cost once. A price list contributes the selling rate for the supplied quantity or zero if missing ([E-ACC-PAY-513](/kb/rules/e-acc-pay-5/#e-acc-pay-513)). Monthly dates both default to today, giving one month of cost. Subscription Settings proration defaults on and subtracts cost times the sum of fractions before today and after today in that month. No separate quantity multiplication or rounding precedes the comparison.

**Conditions**

- Only subscription requests compare plans. Stop on a gateway mismatch before reading that rate.

**Refused when**

- If a plan gateway differs, reject the request and identify the subscription child row by name.
- Without plan read permission the rate lookup is denied.

**Open questions**

- How does the subscription provider price quantities?

**Evidence** [payment_request.py L311–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L311-L334) `PaymentRequest.validate_subscription_details`; [subscription_plan.py L45–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L45-L86) `get_plan_rate`; [subscription_plan.py L89–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L89-L98) `get_prorate_factor`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [subscription_settings.json L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.json#L27-L32) `<module>`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-pay-173"></a>

### E-ACC-PAY-173 · Submit direction

`state` · trigger `before_submit` · applies to Payment Request · confidence high

Before submission initialize outstanding to requested amount in party currency. Set Outward to Initiated and Inward to Requested.

**Conditions**

- Before submission initialize outstanding to requested amount in party currency.

**Evidence** [payment_request.py L336–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L342) `PaymentRequest.before_submit`

**Tests cited** `TestPaymentRequest.test_status`

---

<a id="e-acc-pay-174"></a>

### E-ACC-PAY-174 · Submit delivery

`automation` · trigger `before_submit` · applies to Payment Request · confidence high

For Inward Phone invoke phone collection alone. For other Inward channels try setting the URL then send mail and record communication unless either the request or flag mutes mail. Outward skips this sequence.

**Conditions**

- For other Inward channels try setting the URL then send mail and record communication unless either the request or flag mutes mail.
- Outward skips this sequence.

**Steps**

1. For Inward Phone invoke phone collection alone.
2. For other Inward channels try setting the URL then send mail and record communication unless either the request or flag mutes mail.
3. Outward skips this sequence.

**Evidence** [payment_request.py L344–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L344-L351) `PaymentRequest.before_submit`

**Tests cited** `TestPaymentRequest.test_payment_channels`

---

<a id="e-acc-pay-175"></a>

### E-ACC-PAY-175 · Advance request signal

`state` · trigger `on_submit` · applies to Payment Request · confidence high

On submission refresh the reference’s advance payment status only when its type belongs to the configured advance types. See [E-ACC-PAY-450](/kb/rules/e-acc-pay-4/#e-acc-pay-450) and [E-ACC-PAY-451](/kb/rules/e-acc-pay-4/#e-acc-pay-451) for the order balance and status tests.

**Conditions**

- On submission refresh the reference’s advance payment status only when its type belongs to the configured advance types.

**Evidence** [payment_request.py L353–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L353-L354) `PaymentRequest.on_submit`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`

**Tests cited** `TestPaymentRequest.test_multiple_payment_entries_against_sales_order`

---

<a id="e-acc-pay-176"></a>

### E-ACC-PAY-176 · Phone collection

`integration` · trigger `called-by:PaymentRequest.before_submit` · applies to Payment Request · confidence medium

Resolve the controller, calculate request amount and validate currency before asking for phone payment. Supply request identity, source name, email as sender, currency, gateway and phone number.

**Conditions**

- The submission path selects phone collection only for an inward request with the phone channel.
- Resolve the controller, calculate request amount and validate currency before asking for phone payment.

**Open questions**

- Which currencies and provider failures does each external controller accept?

**Evidence** [payment_request.py L356–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L356-L372) `PaymentRequest.request_phone_payment`; [payment_request.py L336–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L346) `PaymentRequest.before_submit`

**Tests cited** `TestPaymentRequest.test_payment_channels`

---

<a id="e-acc-pay-177"></a>

### E-ACC-PAY-177 · Phone amount

`calculation` · trigger `called-by:PaymentRequest.request_phone_payment` · applies to Payment Request · confidence high

With no Completed Integration Requests for this request use grand total. Otherwise sum `request_amount` from each completed JSON payload, without subtracting from the grand total. This sum assumes valid JSON and numeric amounts. Missing amounts do not default to zero.

**Conditions**

- The submission path selects phone collection only for an inward request with the phone channel.
- With no Completed Integration Requests for this request use grand total.
- Otherwise sum `request_amount` from each completed JSON payload, without subtracting from the grand total.

**Formula**

Phone amount = sum of completed request amounts when present.

**Evidence** [payment_request.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L374-L389) `PaymentRequest.get_request_amount`; [payment_request.py L336–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L346) `PaymentRequest.before_submit`

---

<a id="e-acc-pay-178"></a>

### E-ACC-PAY-178 · Cancel request

`state` · trigger `on_cancel` · applies to Payment Request · confidence high

Only when Paid, block cancellation if any Payment Entry Reference with the same source name has document status below two and report the existing payment. Otherwise store Cancelled and refresh advance status for configured advance references. The existence test takes at most one child and filters neither parent status nor source type.

**Conditions**

- Only when Paid, block cancellation if any Payment Entry Reference with the same source name has document status below two and report the existing payment.
- Otherwise store Cancelled and refresh advance status for configured advance references.

**Refused when**

- Only when Paid, block cancellation if any Payment Entry Reference with the same source name has document status below two and report the existing payment.

**Evidence** [payment_request.py L391–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L391-L394) `PaymentRequest.on_cancel`; [payment_request.py L605–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L605-L606) `PaymentRequest.set_as_cancelled`; [payment_request.py L608–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L608-L616) `PaymentRequest.check_if_payment_entry_exists`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`

**Tests cited** `TestPaymentRequest.test_payment_cancel_process`

---

<a id="e-acc-pay-179"></a>

### E-ACC-PAY-179 · Order invoicing

`automation` · trigger `called-by:PaymentRequest.set_as_paid` · applies to Payment Request · confidence high

Map the source name to a sales invoice bypassing permissions. Enable automatic advance allocation, insert bypassing permissions and submit.

**Evidence** [payment_request.py L396–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L396-L402) `PaymentRequest.make_invoice`

---

<a id="e-acc-pay-180"></a>

### E-ACC-PAY-180 · Gateway approval

`integration` · trigger `called-by:PaymentRequest.set_payment_request_url` · applies to Payment Request · confidence high

Only set the URL when payment account and gateway exist and controller approval succeeds. Call the submission callback if implemented, otherwise accept. Treat any approval exception as false and leave the URL untouched.

**Conditions**

- During submission the request must be inward and the channel must differ from Phone for the URL path to run.
- Only set the URL when payment account and gateway exist and controller approval succeeds.
- Call the submission callback if implemented, otherwise accept.

**Steps**

1. Only set the URL when payment account and gateway exist and controller approval succeeds.
2. Call the submission callback if implemented, otherwise accept.
3. Treat any approval exception as false and leave the URL untouched.

**Evidence** [payment_request.py L404–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L404-L412) `PaymentRequest.payment_gateway_validation`; [payment_request.py L414–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L414-L416) `PaymentRequest.set_payment_request_url`; [payment_request.py L341–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L341-L348) `PaymentRequest.before_submit`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-181"></a>

### E-ACC-PAY-181 · Gateway URL

`integration` · trigger `called-by:PaymentRequest.set_payment_request_url,make_payment_request` · applies to Payment Request · confidence medium

Load source company and customer name except for Fees, which fetches student name and uses default company. Validate currency and any supported minimum against grand total. Request a URL for the field-rounded total, company title, subject, request identity and order ID, email or session user, customer name, currency and gateway.

**Conditions**

- During submission the request must be inward and the channel must differ from Phone for the URL path to run.
- Load source company and customer name except for Fees, which fetches student name and uses default company.

**Steps**

1. Load source company and customer name except for Fees, which fetches student name and uses default company.
2. Validate currency and any supported minimum against grand total.
3. Request a URL for the field-rounded total, company title, subject, request identity and order ID, email or session user, customer name, currency and gateway.

**Edge cases**

- Fees fetches a different name field from the one passed.

**Open questions**

- What does the provider do with a missing payer name?

**Evidence** [payment_request.py L418–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L418-L448) `PaymentRequest.get_payment_url`; [payment_request.py L341–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L341-L348) `PaymentRequest.before_submit`

---

<a id="e-acc-pay-182"></a>

### E-ACC-PAY-182 · Gateway settlement

`state` · trigger `called-by:PaymentRequest.on_payment_authorized` · applies to Payment Request · confidence high

Only Authorized or Completed callbacks on a request not already Paid invoke settlement. Phone directly sets Paid and zero outstanding. Otherwise switch to Administrator, create the payment and optionally invoice, returning the payment. Restore previous user, session and form data even on failure.

**Conditions**

- Only Authorized or Completed callbacks on a request not already Paid invoke settlement.
- Otherwise switch to Administrator, create the payment and optionally invoice, returning the payment.

**Steps**

1. Only Authorized or Completed callbacks on a request not already Paid invoke settlement.
2. Phone directly sets Paid and zero outstanding.
3. Otherwise switch to Administrator, create the payment and optionally invoice, returning the payment.
4. Restore previous user, session and form data even on failure.

**Porting notes**

- There is no explicit lock around the status test.

**Evidence** [payment_request.py L450–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L450-L452) `PaymentRequest.on_payment_authorized`; [payment_request.py L454–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L454-L464) `PaymentRequest.set_as_paid`; [payment_request.py L40–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L40-L51) `run_as_administrator`

**Tests cited** `TestPaymentRequest.test_gateway_payment_authorization_books_payment`, `TestPaymentRequest.test_gateway_payment_authorization_as_guest_books_payment`, `TestPaymentRequest.test_repeated_gateway_payment_authorization_is_ignored`

---

<a id="e-acc-pay-183"></a>

### E-ACC-PAY-183 · Request party account

`defaulting` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

Set the ignore account permission flag. Use `debit_to` on sales and POS invoices, `credit_to` on purchase invoices and otherwise look up the company Customer account. Prefer request party currency then source party currency then ledger currency. The ledger currency lookup returns nothing for a missing account and otherwise falls back to its company currency. The permission flag is not restored in this method.

**Conditions**

- Use `debit_to` on sales and POS invoices, `credit_to` on purchase invoices and otherwise look up the company Customer account.

**Steps**

1. Set the ignore account permission flag.
2. Use `debit_to` on sales and POS invoices, `credit_to` on purchase invoices and otherwise look up the company Customer account.
3. Prefer request party currency then source party currency then ledger currency.

**Evidence** [payment_request.py L466–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L466-L484) `PaymentRequest.create_payment_entry`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Tests cited** `TestPaymentRequest.test_payment_entry_from_request_uses_bank_account_currency`

---

<a id="e-acc-pay-184"></a>

### E-ACC-PAY-184 · Requested bank amount

`calculation` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

Use outstanding as party amount. Only when party currency equals company currency but differs from request currency supply bank amount as outstanding divided by source conversion rate rounded to grand total precision. Build the entry with payment account and request-origin flag and force reference refresh. There is no zero-rate fallback for the division.

**Conditions**

- Only when party currency equals company currency but differs from request currency supply bank amount as outstanding divided by source conversion rate rounded to grand total precision.
- Build the entry with payment account and request-origin flag and force reference refresh.

**Steps**

1. Use outstanding as party amount.
2. Only when party currency equals company currency but differs from request currency supply bank amount as outstanding divided by source conversion rate rounded to grand total precision.
3. Build the entry with payment account and request-origin flag and force reference refresh.

**Formula**

Bank amount = round(outstanding ÷ original conversion rate).

**Evidence** [payment_request.py L485–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L485-L500) `PaymentRequest.create_payment_entry`

**Tests cited** `TestPaymentRequest.test_payment_request_preserves_requested_amount_after_exchange_rate_change`

---

<a id="e-acc-pay-185"></a>

### E-ACC-PAY-185 · Request entry completion

`defaulting` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

Set mode, request identifier as reference, today as reference date and remarks identifying source and request. Assign request links to rows and copy cost center, project and all accounting dimensions. If submission is requested insert ignoring permissions and submit, otherwise just return the prepared document. Submission defaults on. The draft endpoint explicitly disables it. Enabled dimension fields are copied after the foreign amount adjustment.

**Conditions**

- If submission is requested insert ignoring permissions and submit, otherwise just return the prepared document.

**Steps**

1. Set mode, request identifier as reference, today as reference date and remarks identifying source and request.
2. Assign request links to rows and copy cost center, project and all accounting dimensions.
3. If submission is requested insert ignoring permissions and submit, otherwise just return the prepared document.

**Refused when**

- The draft endpoint denies callers without request read permission.

**Evidence** [payment_request.py L502–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L502-L522) `PaymentRequest.create_payment_entry`; [payment_request.py L535–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L535-L542) `PaymentRequest.create_payment_entry`; [payment_request.py L466–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L466-L466) `PaymentRequest.create_payment_entry`; [payment_request.py L1195–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1195-L1199) `<module>`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestPaymentRequest.test_payment_entry`

---

<a id="e-acc-pay-186"></a>

### E-ACC-PAY-186 · Outward foreign adjustment

`calculation` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

For a foreign request only when Outward with source in company currency and target currency different, replace paid and base paid amounts with target rate times received. Otherwise leave them alone.

**Conditions**

- For a foreign request only when Outward with source in company currency and target currency different, replace paid and base paid amounts with target rate times received.
- Otherwise leave them alone.

**Formula**

Paid = base paid = target rate × received.

**Evidence** [payment_request.py L524–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L524-L533) `PaymentRequest.create_payment_entry`

**Tests cited** `TestPaymentRequest.test_payment_entry_from_request_uses_bank_account_currency`

---

<a id="e-acc-pay-187"></a>

### E-ACC-PAY-187 · Resend authorization

`permission` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.PaymentRequest.resend_payment_email` · applies to Payment Request · confidence high

On POST reload persisted values before checking rights. Deny users without request email permission. Deny users without source read permission. Reject resending unless submitted, Inward, non-Phone and neither Initiated nor Paid and report that delivery is unavailable. Otherwise send email.

**Conditions**

- On POST reload persisted values before checking rights.
- Deny users without request email permission.
- Deny users without source read permission.
- Reject resending unless submitted, Inward, non-Phone and neither Initiated nor Paid and report that delivery is unavailable.
- Otherwise send email.

**Steps**

1. On POST reload persisted values before checking rights.
2. Deny users without request email permission.
3. Deny users without source read permission.
4. Reject resending unless submitted, Inward, non-Phone and neither Initiated nor Paid and report that delivery is unavailable.
5. Otherwise send email.

**Refused when**

- Deny users without request email permission.
- Deny users without source read permission.
- Reject resending unless submitted, Inward, non-Phone and neither Initiated nor Paid and report that delivery is unavailable.

**Evidence** [payment_request.py L545–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L545-L559) `PaymentRequest.resend_payment_email`; [payment_request.py L544–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L544-L545) `PaymentRequest`

**Tests cited** `TestPaymentRequest.test_resend_payment_email_uses_saved_values`

---

<a id="e-acc-pay-188"></a>

### E-ACC-PAY-188 · Mail job

`automation` · trigger `called-by:PaymentRequest.before_submit,PaymentRequest.resend_payment_email` · applies to Payment Request · confidence high

Before submitting an inward non-Phone request, attempt URL assignment and, unless either mute flag applies, queue mail and record a Communication. Resend reloads, checks email and source read rights and requires submitted inward non-Phone status outside Initiated and Paid. Queue immediate delivery after commit on short, asynchronously with timeout 300 and request-specific deduplication, using the recipient, default sender, subject, rendered message and named source print in the selected format. Resend bypasses the mute tests and does not create another Communication or regenerate the URL. Skipping URL assignment does not itself suppress initial delivery. URL assignment requires both the payment ledger and gateway and a successful gateway check. An absent submission callback passes and a controller exception fails that check. Without assignment a previously stored URL can remain. A nonempty template is rendered in a restricted context with the source, URL and request. Initial communication insertion bypasses permissions and marks the source communication Sent.

**Conditions**

- Initial delivery requires Inward, a channel other than Phone and neither mute flag. Resend requires email and source read access on the reloaded submitted inward non-Phone request outside Initiated and Paid.

**Refused when**

- Deny users without request email permission.
- Deny users without source read permission.
- Reject resending unless submitted, Inward, non-Phone and neither Initiated nor Paid and report that delivery is unavailable.

**Evidence** [payment_request.py L561–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L561-L588) `PaymentRequest.send_email`; [payment_request.py L344–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L344-L351) `PaymentRequest.before_submit`; [payment_request.py L544–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L544-L559) `PaymentRequest`; [payment_request.py L590–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L590-L600) `PaymentRequest.get_message`; [payment_request.py L618–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L618-L630) `PaymentRequest.make_communication_entry`; [payment_request.py L404–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L404-L416) `PaymentRequest.payment_gateway_validation`

**Tests cited** `TestPaymentRequest.test_resend_payment_email_uses_saved_values`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-189"></a>

### E-ACC-PAY-189 · Communication content

`integration` · trigger `called-by:PaymentRequest.make_communication_entry,PaymentRequest.send_email` · applies to Payment Request · confidence high

Render nonempty message templates with restricted globals and source document, URL and request as context. Otherwise supply no body. Communication creation inserts a Sent record against the source using this content and subject ignoring permissions.

**Conditions**

- Render nonempty message templates with restricted globals and source document, URL and request as context.
- Otherwise supply no body.

**Steps**

1. Render nonempty message templates with restricted globals and source document, URL and request as context.
2. Otherwise supply no body.
3. Communication creation inserts a Sent record against the source using this content and subject ignoring permissions.

**Evidence** [payment_request.py L590–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L590-L600) `PaymentRequest.get_message`; [payment_request.py L618–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L618-L630) `PaymentRequest.make_communication_entry`

---

<a id="e-acc-pay-190"></a>

### E-ACC-PAY-190 · Failure callback

`state` · trigger `called-by:PaymentRequest.set_failed` · applies to Payment Request · confidence high

Calling the failure method performs no update and leaves the stored status unchanged.

**Evidence** [payment_request.py L602–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L602-L603) `PaymentRequest.set_failed`

---

<a id="e-acc-pay-191"></a>

### E-ACC-PAY-191 · Stripe subscription

`integration` · trigger `called-by:PaymentRequest.create_subscription` · applies to Payment Request · confidence high

Only for provider stripe import the guarded integration and return its subscription result for the controller and data. Otherwise return nothing.

**Conditions**

- Only for provider stripe import the guarded integration and return its subscription result for the controller and data.
- Otherwise return nothing.

**Evidence** [payment_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L632-L637) `PaymentRequest.create_subscription`

---

<a id="e-acc-pay-192"></a>

### E-ACC-PAY-192 · Split request coverage

`calculation` · trigger `called-by:PaymentRequest.create_payment_entry` · applies to Payment Request · confidence high

Directly link a sole reference. Otherwise use first allocation precision and walk rows from index one, linking while request outstanding remains and rounding after each subtraction. If a row exceeds remaining outstanding, cap it and insert a copy immediately after it with no request and the rounded remainder. After splitting finish renumbering, otherwise stop at zero.

**Conditions**

- Otherwise use first allocation precision and walk rows from index one, linking while request outstanding remains and rounding after each subtraction.
- If a row exceeds remaining outstanding, cap it and insert a copy immediately after it with no request and the rounded remainder.
- After splitting finish renumbering, otherwise stop at zero.

**Steps**

1. Directly link a sole reference.
2. Otherwise use first allocation precision and walk rows from index one, linking while request outstanding remains and rounding after each subtraction.
3. If a row exceeds remaining outstanding, cap it and insert a copy immediately after it with no request and the rounded remainder.
4. After splitting finish renumbering, otherwise stop at zero.

**Edge cases**

- Empty input cannot supply the first row precision.

**Formula**

Unlinked remainder = round(original allocation − outstanding).

**Evidence** [payment_request.py L644–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L644-L698) `PaymentRequest._allocate_payment_request_to_pe_references`

**Tests cited** `TestPaymentRequest.test_single_payment_with_payment_term_for_same_currency`, `TestPaymentRequest.test_single_payment_with_payment_term_for_multi_currency`

---

<a id="e-acc-pay-193"></a>

### E-ACC-PAY-193 · Creation access

`permission` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

On POST use portal arguments only for Shopping Cart with Customer role and no request create permission. Refuse and name any type outside sales and purchase orders and invoices, POS Invoice and Fees. Reject a truthy nonstring document name and require text. Outside portal flow deny missing create permission. Outside portal flow deny missing source read permission.

**Conditions**

- On POST use portal arguments only for Shopping Cart with Customer role and no request create permission.
- Reject a truthy nonstring document name and require text.

**Steps**

1. On POST use portal arguments only for Shopping Cart with Customer role and no request create permission.
2. Refuse and name any type outside sales and purchase orders and invoices, POS Invoice and Fees.
3. Reject a truthy nonstring document name and require text.
4. Outside portal flow deny missing create permission.
5. Outside portal flow deny missing source read permission.

**Refused when**

- Refuse and name any type outside sales and purchase orders and invoices, POS Invoice and Fees.
- Reject a truthy nonstring document name and require text.
- Outside portal flow deny missing create permission.
- Outside portal flow deny missing source read permission.

**Evidence** [payment_request.py L702–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L702-L723) `make_payment_request`; [payment_request.py L701–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L701-L702) `<module>`; [payment_request.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L26-L33) `<module>`

**Tests cited** `TestPaymentRequest.test_portal_customer_payment_permissions`, `TestPaymentRequest.test_payment_request_reference_doctype_must_be_allowed`, `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`

---

<a id="e-acc-pay-194"></a>

### E-ACC-PAY-194 · Existing payment guard

`validation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Use supplied source or load it, default company from source and resolve gateway. Decode supplied schedules as JSON. Block selected schedules if any draft or submitted payment joins a reference of this source name and explain that payment already exists. Check by name without source type.

**Conditions**

- Block selected schedules if any draft or submitted payment joins a reference of this source name and explain that payment already exists.
- Check by name without source type.

**Steps**

1. Use supplied source or load it, default company from source and resolve gateway.
2. Decode supplied schedules as JSON.
3. Block selected schedules if any draft or submitted payment joins a reference of this source name and explain that payment already exists.
4. Check by name without source type.

**Refused when**

- Block selected schedules if any draft or submitted payment joins a reference of this source name and explain that payment already exists.

**Evidence** [payment_request.py L724–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L724-L743) `make_payment_request`; [payment_request.py L1037–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1037-L1052) `get_existing_payment_entry`

**Tests cited** `TestPaymentRequest.test_schedule_pr_not_allowed_if_payment_entry_exists`

---

<a id="e-acc-pay-195"></a>

### E-ACC-PAY-195 · Prior schedule claims

`validation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

For selected schedules, join requests by source name alone to their references. Include only document status below 2 and Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid. Collect the selected term, due date, amount and first matching request for each overlapping schedule ID, then reject the overlaps together. Otherwise map the selections. The query has no explicit ordering or limit. Use the first matching parent returned per selected row and retain selection order in the rejection.

**Conditions**

- The caller supplied schedules. Compare their names with the joined schedule IDs regardless of source type.

**Refused when**

- Refuse overlaps listing each duplicated term, due date, payment amount and first matching request.

**Evidence** [payment_request.py L745–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L745-L776) `make_payment_request`; [payment_request.py L1508–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1508-L1530) `get_existing_payment_references`; [payment_request.py L1006–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1006-L1022) `set_payment_references`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-196"></a>

### E-ACC-PAY-196 · Initial request total

`calculation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

For selected schedules without payment sum their payment amounts, otherwise use source availability for the gateway ledger. Stop on a false total reporting prior payment. For a sales order with loyalty points subtract the value of the integer points and fetch existing request outstanding. Existing outstanding is fetched even without loyalty input. [E-ACC-PAY-502](/kb/rules/e-acc-pay-5/#e-acc-pay-502) covers the separate payment recheck.

**Conditions**

- For selected schedules without payment sum their payment amounts, otherwise use source availability for the gateway ledger.
- For a sales order with loyalty points subtract the value of the integer points and fetch existing request outstanding.

**Steps**

1. For selected schedules without payment sum their payment amounts, otherwise use source availability for the gateway ledger.
2. Stop on a false total reporting prior payment.
3. For a sales order with loyalty points subtract the value of the integer points and fetch existing request outstanding.

**Refused when**

- Stop on a false total reporting prior payment.

**Formula**

Initial amount = selected sum or source availability, less any redemption.

**Evidence** [payment_request.py L778–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L778-L790) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_payment_request_grand_total_from_selected_schedules`, `TestPaymentRequest.test_loyalty_points_in_payment_request`

---

<a id="e-acc-pay-197"></a>

### E-ACC-PAY-197 · Prior request deduction

`calculation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

With existing outstanding and Shopping Cart, subtract all existing outstanding only if the subset Initiated, Partially Paid, Payment Ordered or Paid also has outstanding. Otherwise cancel old requests with portal permission bypass only for portal calls. Outside carts subtract existing outstanding only without selected schedules. If subtraction leaves zero, refuse and report an existing request.

**Conditions**

- With existing outstanding and Shopping Cart, subtract all existing outstanding only if the subset Initiated, Partially Paid, Payment Ordered or Paid also has outstanding.
- Otherwise cancel old requests with portal permission bypass only for portal calls.
- Outside carts subtract existing outstanding only without selected schedules.
- If subtraction leaves zero, refuse and report an existing request.

**Steps**

1. With existing outstanding and Shopping Cart, subtract all existing outstanding only if the subset Initiated, Partially Paid, Payment Ordered or Paid also has outstanding.
2. Otherwise cancel old requests with portal permission bypass only for portal calls.
3. Outside carts subtract existing outstanding only without selected schedules.
4. If subtraction leaves zero, refuse and report an existing request.

**Refused when**

- If subtraction leaves zero, refuse and report an existing request.

**Formula**

Residual = initial amount − existing outstanding.

**Evidence** [payment_request.py L792–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L792-L796) `make_payment_request.validate_and_calculate_grand_total`; [payment_request.py L798–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L798-L811) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`

---

<a id="e-acc-pay-198"></a>

### E-ACC-PAY-198 · Reuse staff draft

`state` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Only nonportal creation looks up a draft by exact reference type and name. If found use that draft and merge and save selected references if supplied. The new-document insert and submission block belongs to the other branch.

**Conditions**

- Only nonportal creation looks up a draft by exact reference type and name.
- If found use that draft and merge and save selected references if supplied.

**Steps**

1. Only nonportal creation looks up a draft by exact reference type and name.
2. If found use that draft and merge and save selected references if supplied.
3. The new-document insert and submission block belongs to the other branch.

**Evidence** [payment_request.py L813–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L813-L824) `make_payment_request`; [payment_request.py L908–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L908-L915) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

---

<a id="e-acc-pay-199"></a>

### E-ACC-PAY-199 · New request identity

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Default party type to Supplier for purchase orders and invoices or Customer otherwise. Read the normalized party field and fetch its bank only for an explicitly supplied party type. Default purchase direction to Outward and others to Inward. Prefer source party currency then account currency using `find_party_account` for portal and `get_party_account` otherwise. The bank lookup selects one enabled default by party type and party without a company filter. Direction uses the argument type, while the party fallback uses the loaded source. Account currency falls back to the account company currency.

**Conditions**

- Default party type to Supplier for purchase orders and invoices or Customer otherwise.
- Read the normalized party field and fetch its bank only for an explicitly supplied party type.
- Prefer source party currency then account currency using `find_party_account` for portal and `get_party_account` otherwise.

**Steps**

1. Default party type to Supplier for purchase orders and invoices or Customer otherwise.
2. Read the normalized party field and fetch its bank only for an explicitly supplied party type.
3. Default purchase direction to Outward and others to Inward.
4. Prefer source party currency then account currency using `find_party_account` for portal and `get_party_account` otherwise.

**Evidence** [payment_request.py L825–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L825-L845) `make_payment_request`; [bank_account.py L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L114-L119) `get_party_bank_account`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Tests cited** `TestPaymentRequest.test_payment_request_party_follows_reference`

---

<a id="e-acc-pay-200"></a>

### E-ACC-PAY-200 · Request metadata

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

On a new request set gateway and channel details, direction, source identity, company and currency, party type, ID, name, bank, account currency, computed total and payment mode. Use recipient or owner, a subject based on the supplied name, gateway message or fallback and phone or null. For selections append schedules absent from the prior rows and replace the total with the sum of all reference amounts. Set the subscription flag, copy plan quantities, cost center, project and enabled accounting dimensions. Use the argument name in the subject even if it differs from the source name. The fallback message follows [E-ACC-PAY-220](/kb/rules/e-acc-pay-2/#e-acc-pay-220). The direction default tests the argument type and the party type default tests the loaded document. Only an explicitly supplied party type triggers a bank lookup. See [E-ACC-PAY-199](/kb/rules/e-acc-pay-2/#e-acc-pay-199) and [E-ACC-PAY-508](/kb/rules/e-acc-pay-5/#e-acc-pay-508). [E-ACC-PAY-201](/kb/rules/e-acc-pay-2/#e-acc-pay-201) gives the sales invoice and email mute flags.

**Conditions**

- No staff draft was reused. Selections trigger total replacement. Plans require a subscription link and matching plan children.

**Formula**

After merging, grand total = sum of numeric amounts on every retained and added reference.

**Evidence** [payment_request.py L846–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L846-L867) `make_payment_request`; [payment_request.py L878–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L878-L906) `make_payment_request`; [payment_request.py L825–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L825-L845) `make_payment_request`; [payment_request.py L997–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L997-L1003) `apply_payment_references`; [payment_request.py L1346–1362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1346-L1362) `get_subscription_plans`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [payment_request.py L868–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L868-L877) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_payment_request_linkings`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-201"></a>

### E-ACC-PAY-201 · Cart delivery defaults

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

Enable invoicing only for sales orders with an explicit request or Shopping Cart billed below 100 percent. Mute email on explicit mute, cart or a gateway channel other than Email, defaulting an absent channel key to Email. A present null or empty channel differs from Email and mutes delivery.

**Conditions**

- Enable invoicing only for sales orders with an explicit request or Shopping Cart billed below 100 percent.

**Evidence** [payment_request.py L868–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L868-L877) `make_payment_request`

---

<a id="e-acc-pay-202"></a>

### E-ACC-PAY-202 · Persist and redirect

`state` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

For new records set portal flag and insert ignoring permissions when `create_pr_in_draft_status` is active. If submission requested insert unsaved records ignoring permissions then submit with permission bypass only for portal users. For carts commit outside tests and set redirect to a freshly generated URL. Return the document on request or its dictionary otherwise. Draft insertion defaults on. With that setting off and no submission request, a newly built record can remain unsaved. The cart redirect also runs for a reused draft.

**Conditions**

- For new records set portal flag and insert ignoring permissions when `create_pr_in_draft_status` is active.
- If submission requested insert unsaved records ignoring permissions then submit with permission bypass only for portal users.
- Return the document on request or its dictionary otherwise.

**Steps**

1. For new records set portal flag and insert ignoring permissions when `create_pr_in_draft_status` is active.
2. If submission requested insert unsaved records ignoring permissions then submit with permission bypass only for portal users.
3. For carts commit outside tests and set redirect to a freshly generated URL.
4. Return the document on request or its dictionary otherwise.

**Settings**

- Accounts Settings `create_pr_in_draft_status` inserts even without submission.

**Evidence** [payment_request.py L908–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L908-L926) `make_payment_request`; [accounts_settings.json L502–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L502-L507) `<module>`

**Tests cited** `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`

---

<a id="e-acc-pay-203"></a>

### E-ACC-PAY-203 · Portal source isolation

`permission` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Deny types other than Sales Order and Sales Invoice or a nonstring name. Deny nonexistent sources. Deny a source unless submitted and website-readable by the current user. Rebuild arguments from verified source, cart mode and supplied submission choice only.

**Conditions**

- Deny a source unless submitted and website-readable by the current user.
- Rebuild arguments from verified source, cart mode and supplied submission choice only.

**Steps**

1. Deny types other than Sales Order and Sales Invoice or a nonstring name.
2. Deny nonexistent sources.
3. Deny a source unless submitted and website-readable by the current user.
4. Rebuild arguments from verified source, cart mode and supplied submission choice only.

**Refused when**

- Deny types other than Sales Order and Sales Invoice or a nonstring name.
- Deny nonexistent sources.
- Deny a source unless submitted and website-readable by the current user.

**Evidence** [payment_request.py L929–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L929-L943) `get_portal_payment_args`; [payment_request.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L36-L36) `<module>`

**Tests cited** `TestPaymentRequest.test_portal_customer_payment_permissions`

---

<a id="e-acc-pay-204"></a>

### E-ACC-PAY-204 · Loyalty authorization

`validation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Reject redemption outside Shopping Cart orders and explain the cart restriction. Deny users without order write access. If loyalty validation returns no value report missing customer enrollment. Check other commitments before directly updating the order and returning redemption value. A zero converted points input also produces no amount and triggers the enrollment error. See [E-ACC-PAY-505](/kb/rules/e-acc-pay-5/#e-acc-pay-505) for the checks and order writes.

**Conditions**

- Reject redemption outside Shopping Cart orders and explain the cart restriction.
- Deny users without order write access.
- If loyalty validation returns no value report missing customer enrollment.
- Check other commitments before directly updating the order and returning redemption value.

**Steps**

1. Reject redemption outside Shopping Cart orders and explain the cart restriction.
2. Deny users without order write access.
3. If loyalty validation returns no value report missing customer enrollment.
4. Check other commitments before directly updating the order and returning redemption value.

**Refused when**

- Reject redemption outside Shopping Cart orders and explain the cart restriction.
- Deny users without order write access.
- If loyalty validation returns no value report missing customer enrollment.

**Evidence** [payment_request.py L946–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L946-L959) `apply_loyalty_points`; [loyalty_program.py L189–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L189-L189) `validate_loyalty_points`

**Tests cited** `TestPaymentRequest.test_loyalty_points_in_payment_request`

---

<a id="e-acc-pay-205"></a>

### E-ACC-PAY-205 · Reserved points

`calculation` · trigger `called-by:apply_loyalty_points` · applies to Payment Request · confidence high

Sum points on other submitted, completely unbilled, non-Closed Shopping Cart orders for this customer and company. Subtract integer commitments from integer program availability and floor at zero. Reject requested points above that result and explain how many remain free. Use the program on the Customer for this availability calculation. Sum entries for that customer and program posted by today and expiring today or later, filtering by company when present. No rows give zero.

**Conditions**

- Reject requested points above that result and explain how many remain free.

**Steps**

1. Sum points on other submitted, completely unbilled, non-Closed Shopping Cart orders for this customer and company.
2. Subtract integer commitments from integer program availability and floor at zero.
3. Reject requested points above that result and explain how many remain free.

**Refused when**

- Reject requested points above that result and explain how many remain free.

**Formula**

Free = maximum of zero and available less reserved points.

**Evidence** [payment_request.py L962–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L962-L994) `validate_loyalty_points_used_in_other_orders`; [loyalty_program.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L53-L86) `get_loyalty_details`

**Tests cited** `TestPaymentRequest.test_loyalty_points_in_payment_request`

---

<a id="e-acc-pay-206"></a>

### E-ACC-PAY-206 · Merge schedules

`calculation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Append incoming references whose schedule was absent from the original nonempty ID set. Incoming duplicates are not removed against each other here. Replace grand total with the numeric sum over the merged table. Both staff draft reuse and new creation call this step for selections. It replaces even a total already reduced by redemption or existing balances.

**Conditions**

- Replace grand total with the numeric sum over the merged table.

**Steps**

1. Append incoming references whose schedule was absent from the original nonempty ID set.
2. Incoming duplicates are not removed against each other here.
3. Replace grand total with the numeric sum over the merged table.

**Refused when**

- A zero residual on subtraction of existing outstanding blocks the request as already requested.

**Formula**

Grand total = sum of merged row amounts.

**Evidence** [payment_request.py L997–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L997-L1003) `apply_payment_references`; [payment_request.py L818–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L818-L823) `make_payment_request`; [payment_request.py L883–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L883-L884) `make_payment_request`; [payment_request.py L787–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L787-L811) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

---

<a id="e-acc-pay-207"></a>

### E-ACC-PAY-207 · Schedule mapping

`defaulting` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Decode schedules or use an empty list. Preserve order and map term, schedule name, description, due date, payment amount and currency to reference rows.

**Evidence** [payment_request.py L1006–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1006-L1022) `set_payment_references`

**Tests cited** `TestPaymentRequest.test_payment_request_grand_total_from_selected_schedules`

---

<a id="e-acc-pay-208"></a>

### E-ACC-PAY-208 · Rounding allowance

`calculation` · trigger `called-by:PaymentRequest.set_payment_references_within_requestable_amount` · applies to Payment Request · confidence high

Without a schedule return zero. Round each scheduled payment at source grand total precision and compare their sum to the first schedule grand total. Round the smaller of that excess and half a smallest unit per row at the same precision, with no zero floor. The comparison total is the transaction result of [E-ACC-PAY-514](/kb/rules/e-acc-pay-5/#e-acc-pay-514).

**Conditions**

- Without a schedule return zero.
- Round the smaller of that excess and half a smallest unit per row at the same precision, with no zero floor.

**Steps**

1. Without a schedule return zero.
2. Round each scheduled payment at source grand total precision and compare their sum to the first schedule grand total.
3. Round the smaller of that excess and half a smallest unit per row at the same precision, with no zero floor.

**Formula**

Allowance = round(minimum of excess and row count × 0.5 ÷ 10 raised to precision).

**Evidence** [payment_request.py L1025–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1025-L1034) `get_payment_schedule_rounding_difference`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_for_last_term_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_payment_request_for_all_terms_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_rounding_difference_does_not_allow_requesting_more`

---

<a id="e-acc-pay-209"></a>

### E-ACC-PAY-209 · Order availability

`calculation` · trigger `called-by:PaymentRequest.set_payment_references_within_requestable_amount,PaymentRequest.validate_payment_request_amount,make_payment_request` · applies to Payment Request · confidence high

For sales and purchase orders subtract advance paid from nonzero rounded total or grand total. Divide the advance by conversion rate first if party currency differs from document currency. Round positive results to currency precision and return zero otherwise.

**Conditions**

- Divide the advance by conversion rate first if party currency differs from document currency.
- Round positive results to currency precision and return zero otherwise.

**Steps**

1. For sales and purchase orders subtract advance paid from nonzero rounded total or grand total.
2. Divide the advance by conversion rate first if party currency differs from document currency.
3. Round positive results to currency precision and return zero otherwise.

**Formula**

Available = round(preferred total − converted advance) for positive balances.

**Evidence** [payment_request.py L1055–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1055-L1066) `get_amount`; [payment_request.py L1099–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1099-L1099) `get_amount`

**Tests cited** `TestPaymentRequest.test_multiple_payment_entries_against_sales_order`

---

<a id="e-acc-pay-210"></a>

### E-ACC-PAY-210 · Invoice and fee availability

`calculation` · trigger `called-by:PaymentRequest.set_payment_references_within_requestable_amount,PaymentRequest.validate_payment_request_amount,make_payment_request` · applies to Payment Request · confidence high

For POS sales invoices with matching Phone rows sum those amounts for the payment account. Otherwise take sales or purchase outstanding divided by conversion rate if party and transaction currency differ. For POS Invoice take the first matching Phone amount only, default zero. Fees uses outstanding. Round positive results to currency precision and return zero otherwise.

**Conditions**

- For POS sales invoices with matching Phone rows sum those amounts for the payment account.
- Otherwise take sales or purchase outstanding divided by conversion rate if party and transaction currency differ.
- For POS Invoice take the first matching Phone amount only, default zero.
- Round positive results to currency precision and return zero otherwise.

**Steps**

1. For POS sales invoices with matching Phone rows sum those amounts for the payment account.
2. Otherwise take sales or purchase outstanding divided by conversion rate if party and transaction currency differ.
3. For POS Invoice take the first matching Phone amount only, default zero.
4. Fees uses outstanding.
5. Round positive results to currency precision and return zero otherwise.

**Formula**

Available = currency-rounded positive amount or zero.

**Evidence** [payment_request.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1067-L1099) `get_amount`

**Tests cited** `TestPaymentRequest.test_payment_channels`, `TestPaymentRequest.test_payment_entry_against_purchase_invoice`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-211"></a>

### E-ACC-PAY-211 · Retire old requests

`state` · trigger `called-by:cancel_old_payment_requests` · applies to Payment Request · confidence high

Select submitted Draft or Requested records for exact source type and name. If any linked Integration Request is Authorized or Completed, refuse and report prior processing. Otherwise cancel each with the provided permission bypass defaulting false and set each linked Queued integration to Cancelled. Empty inputs produce no integration matches.

**Conditions**

- If any linked Integration Request is Authorized or Completed, refuse and report prior processing.
- Otherwise cancel each with the provided permission bypass defaulting false and set each linked Queued integration to Cancelled.

**Steps**

1. Select submitted Draft or Requested records for exact source type and name.
2. If any linked Integration Request is Authorized or Completed, refuse and report prior processing.
3. Otherwise cancel each with the provided permission bypass defaulting false and set each linked Queued integration to Cancelled.
4. Empty inputs produce no integration matches.

**Refused when**

- If any linked Integration Request is Authorized or Completed, refuse and report prior processing.

**Evidence** [payment_request.py L1102–1114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1102-L1114) `get_irequest_status`; [payment_request.py L1117–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1117-L1139) `cancel_old_payment_requests`; [payment_request.py L1477–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1477-L1488) `get_irequests_of_payment_request`

**Tests cited** `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`

---

<a id="e-acc-pay-212"></a>

### E-ACC-PAY-212 · Committed request balance

`calculation` · trigger `called-by:PaymentRequest.set_payment_references_within_requestable_amount,PaymentRequest.validate_payment_request_amount,make_payment_request` · applies to Payment Request · confidence high

Sum submitted outstanding for matching reference type and name restricted to supplied statuses if nonempty. Treat no amount as zero and divide by reference conversion rate when reference and party currencies differ. Conversion uses no precision argument or protection against zero rate.

**Conditions**

- Sum submitted outstanding for matching reference type and name restricted to supplied statuses if nonempty.
- Treat no amount as zero and divide by reference conversion rate when reference and party currencies differ.

**Formula**

Existing amount = summed outstanding in transaction currency.

**Evidence** [payment_request.py L1142–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1142-L1166) `get_existing_payment_request_amount`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`

---

<a id="e-acc-pay-213"></a>

### E-ACC-PAY-213 · Gateway choice

`defaulting` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Use supplied gateway account filter, defaulting only when absent to the company default. Fetch name, gateway, ledger, channel and message.

**Conditions**

- Use supplied gateway account filter, defaulting only when absent to the company default.

**Evidence** [payment_request.py L1169–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1169-L1174) `get_gateway_details`; [payment_request.py L1177–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1177-L1183) `get_payment_gateway_account`

---

<a id="e-acc-pay-214"></a>

### E-ACC-PAY-214 · Permitted prints

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_print_format_list` · applies to Payment Request · confidence high

Return Standard first followed by visible print format names matching the reference type.

**Evidence** [payment_request.py L1187–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1187-L1192) `get_print_format_list`

**Tests cited** `TestPaymentRequest.test_print_format_list_follows_print_format_permissions`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-215"></a>

### E-ACC-PAY-215 · Draft entry API

`permission` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_entry` · applies to Payment Request · confidence high

Load the named request and return an unsubmitted payment entry as a dictionary. Deny generation without request read permission.

**Conditions**

- Deny generation without request read permission.

**Refused when**

- Deny generation without request read permission.

**Evidence** [payment_request.py L1196–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1196-L1199) `make_payment_entry`

**Tests cited** `TestPaymentRequest.test_payment_entry_against_purchase_invoice`

---

<a id="e-acc-pay-216"></a>

### E-ACC-PAY-216 · Party currency principal

`calculation` · trigger `called-by:PaymentRequest.before_submit,get_payment_requests_with_total_requested` · applies to Payment Request · confidence high

Only with differing currencies, party currency equal to company currency, complete reference and found nonzero reference total, prorate the request against base total. Prefer nonzero rounded totals independently on both sides. Round at request outstanding precision or metadata precision for party currency if no callable precision. Otherwise return numeric request total.

**Conditions**

- Only with differing currencies, party currency equal to company currency, complete reference and found nonzero reference total, prorate the request against base total.
- Round at request outstanding precision or metadata precision for party currency if no callable precision.
- Otherwise return numeric request total.

**Steps**

1. Only with differing currencies, party currency equal to company currency, complete reference and found nonzero reference total, prorate the request against base total.
2. Prefer nonzero rounded totals independently on both sides.
3. Round at request outstanding precision or metadata precision for party currency if no callable precision.
4. Otherwise return numeric request total.

**Formula**

Principal = round(request total ÷ source total × base total).

**Evidence** [payment_request.py L1202–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1202-L1233) `get_requested_amount_in_party_account_currency`

**Tests cited** `TestPaymentRequest.test_requested_amount_currency_based_precision`, `TestPaymentRequest.test_payment_request_preserves_requested_amount_after_exchange_rate_change`

---

<a id="e-acc-pay-217"></a>

### E-ACC-PAY-217 · Apply payment rows

`calculation` · trigger `called-by:PaymentEntry.update_payment_requests` · applies to Payment Request · confidence high

Ignore empty input and unlinked rows. Load distinct requests and process each allocation against the previous result rounded to Payment Entry Reference allocation precision. Add on cancellation and subtract otherwise. Reject a negative result except during cancellation and identify the overallocated request. Bulk write the final balance and derived status per request. Each successive row reads the prior rounded balance. Cancellation has no cap at the requested amount. A named request missing from the loaded mapping is not silently skipped.

**Conditions**

- Add on cancellation and subtract otherwise.
- Reject a negative result except during cancellation and identify the overallocated request.

**Steps**

1. Ignore empty input and unlinked rows.
2. Load distinct requests and process each allocation against the previous result rounded to Payment Entry Reference allocation precision.
3. Add on cancellation and subtract otherwise.
4. Reject a negative result except during cancellation and identify the overallocated request.
5. Bulk write the final balance and derived status per request.

**Refused when**

- Reject a negative result except during cancellation and identify the overallocated request.

**Formula**

New outstanding = round(previous outstanding ± allocation).

**Evidence** [payment_request.py L1236–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1236-L1286) `update_payment_requests_as_per_pe_references`; [payment_entry.py L366–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L366-L390) `PaymentEntry.on_cancel`

**Tests cited** `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_same_currency`, `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_multi_currency`, `TestPaymentRequest.test_payment_cancel_process`, `TestPaymentRequest.test_payment_cancel_process_multi_currency`

---

<a id="e-acc-pay-218"></a>

### E-ACC-PAY-218 · Load principal

`defaulting` · trigger `called-by:update_payment_requests_as_per_pe_references` · applies to Payment Request · confidence high

Retrieve named requests with total, outstanding, direction, currencies, company and reference. Attach the party-currency requested amount to each. The query imposes no status filter and does not lock the rows. [E-ACC-PAY-216](/kb/rules/e-acc-pay-2/#e-acc-pay-216) gives the conversion.

**Conditions**

- Retrieve named requests with total, outstanding, direction, currencies, company and reference.

**Evidence** [payment_request.py L1289–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1289-L1308) `get_payment_requests_with_total_requested`

---

<a id="e-acc-pay-219"></a>

### E-ACC-PAY-219 · Balance status

`state` · trigger `called-by:update_payment_requests_as_per_pe_references` · applies to Payment Request · confidence high

When requested principal is positive and rounded outstanding reaches or exceeds rounded principal at supplied precision, use Initiated for Outward and Requested otherwise. Failing that use Paid for raw nonpositive outstanding and Partially Paid for positive outstanding.

**Conditions**

- When requested principal is positive and rounded outstanding reaches or exceeds rounded principal at supplied precision, use Initiated for Outward and Requested otherwise.

**Evidence** [payment_request.py L1311–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1311-L1315) `get_payment_request_status`

**Tests cited** `TestPaymentRequest.test_status`, `TestPaymentRequest.test_payment_cancel_process`

---

<a id="e-acc-pay-220"></a>

### E-ACC-PAY-220 · Fallback invitation

`defaulting` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

Address the source contact if present or use a generic greeting. Include source type and name, formatted request total, payment link and closing.

**Conditions**

- Address the source contact if present or use a generic greeting.

**Evidence** [payment_request.py L1318–1337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1318-L1337) `get_dummy_message`

---

<a id="e-acc-pay-221"></a>

### E-ACC-PAY-221 · Plan lookup

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_subscription_details` · applies to Payment Request · confidence high

Deny external callers without source read access. Return an empty list without a subscription field or link. Otherwise return plan and quantity for the linked Subscription’s plans children.

**Conditions**

- Deny external callers without source read access.
- Return an empty list without a subscription field or link.
- Otherwise return plan and quantity for the linked Subscription’s plans children.

**Steps**

1. Deny external callers without source read access.
2. Return an empty list without a subscription field or link.
3. Otherwise return plan and quantity for the linked Subscription’s plans children.

**Refused when**

- Deny external callers without source read access.

**Evidence** [payment_request.py L1341–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1341-L1343) `get_subscription_details`; [payment_request.py L1346–1362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1346-L1362) `get_subscription_plans`

---

<a id="e-acc-pay-222"></a>

### E-ACC-PAY-222 · Request to order

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_order` · applies to Payment Request · confidence high

Map to a Payment Request type order, retaining existing target company or falling back to source company. Append the underlying reference with outstanding as amount, party as supplier, request link, payment mode, bank account and account.

**Conditions**

- Append the underlying reference with outstanding as amount, party as supplier, request link, payment mode, bank account and account.

**Evidence** [payment_request.py L1366–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1366-L1401) `make_payment_order`; [payment_request.py L1369–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1369-L1385) `make_payment_order.set_missing_values`

**Tests cited** `TestPaymentOrder.test_payment_order_keeps_payment_request_status`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-223"></a>

### E-ACC-PAY-223 · Integration replay guard

`validation` · trigger `validate` · applies to Integration Request, Payment Request · confidence high

When Integration Request validation references a Payment Request whose saved status is Paid, reject repeated collection and identify the request. Otherwise do nothing.

**Conditions**

- When Integration Request validation references a Payment Request whose saved status is Paid, reject repeated collection and identify the request.
- Otherwise do nothing.

**Refused when**

- When Integration Request validation references a Payment Request whose saved status is Paid, reject repeated collection and identify the request.

**Evidence** [payment_request.py L1404–1414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1404-L1414) `validate_payment`; [hooks.py L510–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L510-L512) `<module>`

---

<a id="e-acc-pay-224"></a>

### E-ACC-PAY-224 · Bank search

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_bank_account_query` · applies to Payment Request · confidence high

Without company or complete party return no results. Search enabled visible accounts owned either by the company as company accounts or by the exact party as noncompany accounts. Match the supplied field by substring, order by name and return name, bank and account with offset and page size. With party alone the empty-name alternative remains. Search text is a pattern with active wildcard characters. See [E-ACC-PAY-511](/kb/rules/e-acc-pay-5/#e-acc-pay-511) and [E-ACC-PAY-512](/kb/rules/e-acc-pay-5/#e-acc-pay-512).

**Conditions**

- Without company or complete party return no results.
- Match the supplied field by substring, order by name and return name, bank and account with offset and page size.

**Steps**

1. Without company or complete party return no results.
2. Search enabled visible accounts owned either by the company as company accounts or by the exact party as noncompany accounts.
3. Match the supplied field by substring, order by name and return name, bank and account with offset and page size.

**Evidence** [payment_request.py L1419–1446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1419-L1446) `get_bank_account_query`

---

<a id="e-acc-pay-225"></a>

### E-ACC-PAY-225 · Open request search

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_open_payment_requests_query` · applies to Payment Request · confidence high

Require source type and name or return nothing. Apply caller filters and optional name substring through permission-aware listing sorted by transaction date then creation ascending. Return name and labeled total and outstanding. No status restriction or pagination parameters are added here. Text replaces any caller name filter. The supplied search field, offset and page length are unused and a missing source key returns an empty list.

**Conditions**

- Require source type and name or return nothing.

**Steps**

1. Require source type and name or return nothing.
2. Apply caller filters and optional name substring through permission-aware listing sorted by transaction date then creation ascending.
3. Return name and labeled total and outstanding.
4. No status restriction or pagination parameters are added here.

**Evidence** [payment_request.py L1450–1474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1450-L1474) `get_open_payment_requests_query`

---

<a id="e-acc-pay-226"></a>

### E-ACC-PAY-226 · Available schedules

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_available_payment_schedules` · applies to Payment Request · confidence high

Deny access without document permission. Return no rows for missing or empty schedules or existing payment. Otherwise preserve source order and exclude already referenced nonempty schedule names.

**Conditions**

- Deny access without document permission.
- Otherwise preserve source order and exclude already referenced nonempty schedule names.

**Steps**

1. Deny access without document permission.
2. Return no rows for missing or empty schedules or existing payment.
3. Otherwise preserve source order and exclude already referenced nonempty schedule names.

**Refused when**

- Deny access without document permission.

**Evidence** [payment_request.py L1492–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1492-L1505) `get_available_payment_schedules`

**Tests cited** `TestPaymentRequest.test_schedule_pr_not_allowed_if_payment_entry_exists`

---

<a id="e-acc-pay-227"></a>

### E-ACC-PAY-227 · Existing schedule query

`integration` · trigger `called-by:get_available_payment_schedules,make_payment_request` · applies to Payment Request · confidence high

Join requests by parent for the same source name without type, below cancelled document status and in Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid. Return term, due date, amount, schedule and parent.

**Conditions**

- Join requests by parent for the same source name without type, below cancelled document status and in Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid.

**Evidence** [payment_request.py L1508–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1508-L1530) `get_existing_payment_references`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

---

<a id="e-acc-pay-228"></a>

### E-ACC-PAY-228 · Request form queries

`defaulting` · trigger `client` · applies to Payment Request · confidence high

Fetch payment account, gateway and message from gateway selection. Query party types, company gateways and banks by company and party. On load with source type fetch print choices. The party type query here supplies no account restriction. Sort names ascending. English applies a contains pattern to the search field before offset and limit. Other languages filter translated names case insensitively before slicing the page.

**Conditions**

- On load with source type fetch print choices.

**Steps**

1. Fetch payment account, gateway and message from gateway selection.
2. Query party types, company gateways and banks by company and party.
3. On load with source type fetch print choices.

**Evidence** [payment_request.js L1–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L1-L45) `<module>`; [party_type.py L34–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L34-L68) `get_party_type`

---

<a id="e-acc-pay-229"></a>

### E-ACC-PAY-229 · Request buttons

`integration` · trigger `client` · applies to Payment Request · confidence high

Show failure reason in red for Failed. For saved submitted Inward non-Phone requests outside Initiated and Paid offer resend, suppress overlapping clicks and show response outcome. For Outward Initiated or Partially Paid open the generated payment draft.

**Steps**

1. Show failure reason in red for Failed.
2. For saved submitted Inward non-Phone requests outside Initiated and Paid offer resend, suppress overlapping clicks and show response outcome.
3. For Outward Initiated or Partially Paid open the generated payment draft.

**Evidence** [payment_request.js L47–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L47-L100) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-230"></a>

### E-ACC-PAY-230 · Subscription toggle

`defaulting` · trigger `client` · applies to Payment Request · confidence high

On subscription flag changes require the gateway account and subscription plans only while enabled. With both reference fields present and the flag on, clear plans after a successful fetch and populate the returned plan and quantity pairs, including an empty result. Disabling the flag or receiving an error leaves the existing plan rows intact. The mandatory link is `payment_gateway_account`. On success refresh the plan grid even if the response supplies no rows.

**Conditions**

- A subscription flag change toggles both required fields. Fetch only with the flag and both source keys, replacing rows only on success.

**Evidence** [payment_request.js L102–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L102-L129) `<module>`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-pay-231"></a>

### E-ACC-PAY-231 · Selected total

`calculation` · trigger `client` · applies to Payment Request · confidence high

Outside draft warn and stop. Reject an empty selection and request selected rows. Mark found selections manual, reset automatic flags on all rows, set grand total to selected sum and save without removing other rows.

**Conditions**

- Reject an empty selection and request selected rows.
- Mark found selections manual, reset automatic flags on all rows, set grand total to selected sum and save without removing other rows.

**Steps**

1. Outside draft warn and stop.
2. Reject an empty selection and request selected rows.
3. Mark found selections manual, reset automatic flags on all rows, set grand total to selected sum and save without removing other rows.

**Refused when**

- Reject an empty selection and request selected rows.

**Formula**

Grand total = sum of matching selected amounts.

**Evidence** [payment_request.js L131–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L131-L155) `<module>`

---

<a id="e-acc-pay-232"></a>

### E-ACC-PAY-232 · Request indicators

`defaulting` · trigger `client` · applies to Payment Request · confidence high

Use orange for partial, red for cancelled, draft or failed, green for initiated or requested and blue for paid. Supply a status filter only for mapped values.

**Conditions**

- Supply a status filter only for mapped values.

**Evidence** [payment_request_list.js L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request_list.js#L1-L18) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-233"></a>

### E-ACC-PAY-233 · Party side

`defaulting` · trigger `called-by:PaymentEntry.__init__,PaymentEntry.validate` · applies to Payment Entry · confidence high

Initialize party context on construction only for existing documents. Reset account field, account and currency to null, then bind Receive to `paid_from` and Pay to `paid_to` with matching currency. Other types retain null context.

**Conditions**

- Initialize party context on construction only for existing documents.
- Reset account field, account and currency to null, then bind Receive to `paid_from` and Pay to `paid_to` with matching currency.

**Steps**

1. Initialize party context on construction only for existing documents.
2. Reset account field, account and currency to null, then bind Receive to `paid_from` and Pay to `paid_to` with matching currency.
3. Other types retain null context.

**Evidence** [payment_entry.py L158–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L158-L161) `PaymentEntry.__init__`; [payment_entry.py L163–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L163-L176) `PaymentEntry.setup_party_account_field`

---

<a id="e-acc-pay-234"></a>

### E-ACC-PAY-234 · Validation sequence

`validation` · trigger `validate` · applies to Payment Entry · confidence high

Check enabled mode, bind party side, fill defaults, select advance ledger and force reference refresh. Validate direction, transfer accounts and party, set rates and validate mandatory numbers, sources and dunning. Calculate and validate amounts, apply taxes and compute post-tax totals. Remove empty allocations, check bank reference, set title and remarks and check duplicates, direction, allocation, paid invoices and supplier blocking. Run withholding validation, status and amount words.

**Steps**

1. Check enabled mode, bind party side, fill defaults, select advance ledger and force reference refresh.
2. Validate direction, transfer accounts and party, set rates and validate mandatory numbers, sources and dunning.
3. Calculate and validate amounts, apply taxes and compute post-tax totals.
4. Remove empty allocations, check bank reference, set title and remarks and check duplicates, direction, allocation, paid invoices and supplier blocking.
5. Run withholding validation, status and amount words.

**Evidence** [payment_entry.py L178–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L178-L206) `PaymentEntry.validate`

---

<a id="e-acc-pay-235"></a>

### E-ACC-PAY-235 · Dunning source

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Batch fetch distinct named dunnings, ignoring unlinked deductions. Reject missing or unsubmitted dunning and identify the row and required submitted record.

**Conditions**

- Reject missing or unsubmitted dunning and identify the row and required submitted record.

**Refused when**

- Reject missing or unsubmitted dunning and identify the row and required submitted record.

**Evidence** [payment_entry.py L208–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L227) `PaymentEntry.validate_dunning_deductions`

---

<a id="e-acc-pay-236"></a>

### E-ACC-PAY-236 · Dunning direction

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

A deduction linked to a dunning is valid only for a receipt from a Customer. Any other payment direction or party type blocks validation and the error identifies the row requiring a customer receipt.

**Conditions**

- The payment has a deduction with a dunning link. Rows without this link bypass the check.
- A deduction linked to a dunning is valid only for a receipt from a Customer.

**Refused when**

- Reject a linked charge unless receiving from a Customer and tell the user which row requires that direction.

**Evidence** [payment_entry.py L229–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L229-L232) `PaymentEntry.validate_dunning_deductions`; [payment_entry.py L208–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L225) `PaymentEntry.validate_dunning_deductions`

---

<a id="e-acc-pay-237"></a>

### E-ACC-PAY-237 · Dunning customer

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For a deduction linked to a dunning, the payment party must equal the dunning customer. A mismatch blocks validation and the error identifies the dunning and row.

**Conditions**

- The payment has a deduction with a dunning link. Rows without this link bypass the check.
- For a deduction linked to a dunning, the payment party must equal the dunning customer.

**Refused when**

- Reject a party different from the dunning customer and identify the mismatched dunning and row.

**Evidence** [payment_entry.py L234–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L234-L237) `PaymentEntry.validate_dunning_deductions`; [payment_entry.py L208–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L225) `PaymentEntry.validate_dunning_deductions`

---

<a id="e-acc-pay-238"></a>

### E-ACC-PAY-238 · Dunning company

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For each linked dunning the validator compares its company with the payment company. A mismatch stops validation and the error identifies the row and dunning.

**Conditions**

- The payment has a deduction with a dunning link. Rows without this link bypass the check.
- For each linked dunning the validator compares its company with the payment company.

**Refused when**

- Reject a dunning belonging to another company and identify the row and dunning.

**Evidence** [payment_entry.py L239–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L239-L242) `PaymentEntry.validate_dunning_deductions`; [payment_entry.py L208–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L225) `PaymentEntry.validate_dunning_deductions`

---

<a id="e-acc-pay-239"></a>

### E-ACC-PAY-239 · Dunning income

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

A deduction linked to a dunning must use the income ledger recorded on that dunning. The validator rejects a different account and tells the user which ledger the row requires.

**Conditions**

- The payment has a deduction with a dunning link. Rows without this link bypass the check.
- A deduction linked to a dunning must use the income ledger recorded on that dunning.
- The validator rejects a different account and tells the user which ledger the row requires.

**Refused when**

- Reject a deduction account different from the dunning income ledger and identify the required account for that row.

**Evidence** [payment_entry.py L244–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L244-L249) `PaymentEntry.validate_dunning_deductions`; [payment_entry.py L208–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L225) `PaymentEntry.validate_dunning_deductions`

---

<a id="e-acc-pay-240"></a>

### E-ACC-PAY-240 · Charge sign

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

A dunning deduction must have a strictly negative amount after numeric conversion. The validator rejects zero and positive amounts and asks for a negative value on the affected row.

**Conditions**

- The payment has a deduction with a dunning link. Rows without this link bypass the check.
- A dunning deduction must have a strictly negative amount after numeric conversion.
- The validator rejects zero and positive amounts and asks for a negative value on the affected row.

**Refused when**

- Reject zero or positive numeric dunning deductions and ask for a negative amount on that row.

**Evidence** [payment_entry.py L251–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L251-L254) `PaymentEntry.validate_dunning_deductions`; [payment_entry.py L208–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L225) `PaymentEntry.validate_dunning_deductions`

---
