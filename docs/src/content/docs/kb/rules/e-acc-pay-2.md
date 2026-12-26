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

Payment entry candidates come from the advance-payment provider, which regional applications can override. The request is for the selected party, the main ledger and the optional default advance ledger, against all orders (Sales Order for a Customer, Purchase Order otherwise), limited to `payment_limit`. Its conditions carry the company, the fetch-payments flag, cost center, payment date bounds, payment amount bounds, the optional payment name and, per accounting dimension, either the selected value (after the permission check of [E-ACC-PAY-119](/kb/rules/e-acc-pay-1/#e-acc-pay-119)) or the list of values the user is permitted to use for Payment Entry. A dimension with neither adds no condition. See [E-ACC-PAY-453](/kb/rules/e-acc-pay-4/#e-acc-pay-453) and [E-ACC-PAY-454](/kb/rules/e-acc-pay-4/#e-acc-pay-454) for the core provider and [E-ACC-PAY-560](/kb/rules/e-acc-pay-5/#e-acc-pay-560) for the India override.

**Conditions**

- The mandatory selections have been checked.

**Refused when**

- A selected dimension value the user is not permitted to use is refused as a permission error ([E-ACC-PAY-119](/kb/rules/e-acc-pay-1/#e-acc-pay-119)).

**Open questions**

- Which regional extensions alter the advance query?

**Evidence** [payment_reconciliation.py L190–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L190-L233) `PaymentReconciliation.get_payment_entries`; [payment_reconciliation.py L152–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L152-L172) `PaymentReconciliation.get_nonreconciled_payment_entries`; [accounts_controller.py L4178–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4178-L4237) `<module>`; [accounts_controller.py L4321–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4321-L4335) `get_common_query`

**Tests cited** `TestPaymentReconciliation.test_filter_min_max`, `TestPaymentReconciliation.test_user_permission_on_accounting_dimension_filters_vouchers`

---

<a id="e-acc-pay-122"></a>

### E-ACC-PAY-122 · Journal payment filters

`calculation` · trigger `called-by:PaymentReconciliation.get_nonreconciled_payment_entries` · applies to Payment Reconciliation · confidence high

Journal payment candidates are restricted to the company, to posting dates inside the payment date bounds (inclusive) and to journals whose header `total_debit` lies inside the payment amount bounds (inclusive). Each selected dimension value must match the journal line, after a permission check, otherwise a user restriction on that dimension limits the line values. An entered payment name matches as a substring of the journal name, the cost center matches exactly and the cash ledger matches as a substring of `against_account`. The candidate amount is credit minus debit in account currency for a Receivable ledger and debit minus credit for a Payable ledger, and only lines where it is above zero are kept.

**Conditions**

- A bound or filter applies only when its value is set.

**Refused when**

- A selected dimension value the user is not permitted to use is refused as a permission error.

**Edge cases**

- The amount bounds test the whole journal total in company currency, not the party line that is offered for matching.
- A selected ledger whose account type is neither Receivable nor Payable leaves the amount expression undefined and the fetch fails with a programming error.
- Wildcard characters typed in the name filter are not escaped.

**Formula**

Receivable ledger: amount = credit_in_account_currency − debit_in_account_currency. Payable ledger: amount = debit_in_account_currency − credit_in_account_currency.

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

`integration` · trigger `called-by:PaymentReconciliation.get_unreconciled_entries, called-by:reconcile` · applies to Payment Reconciliation · confidence high

Open invoices are read from the payment ledger for the main ledger and, when set, the default advance ledger, with the common, date and dimension filters of [E-ACC-PAY-144](/kb/rules/e-acc-pay-2/#e-acc-pay-144), the invoice amount bounds when set, the optional `invoice_name` text and, when the caller passes them, an explicit voucher list. `invoice_limit` applies to the query and again to the result only when no vouchers are passed. For Customer and Supplier, any voucher whose number equals that of a return found by the payment search is removed before the second cut. The rest are sorted by posting date, today standing in for a missing date, and replace the invoices grid with voucher type, number, date, numeric invoice amount, currency and numeric outstanding amount. [E-ACC-PAY-497](/kb/rules/e-acc-pay-5/#e-acc-pay-497) to [E-ACC-PAY-499](/kb/rules/e-acc-pay-5/#e-acc-pay-499) give the ledger selection and eligibility.

**Conditions**

- The payment search must have run first for Customer and Supplier, because the list of returns is taken from it.

**Steps**

1. Build the ledger filters.
2. Query outstanding vouchers.
3. Drop known returns.
4. Apply the invoice limit.
5. Sort and rebuild the invoices grid.

**Edge cases**

- Removal of returns compares only the voucher number, not the voucher type.
- The automatic job passes the vouchers of the allocations it is about to post, so no limit applies there.

**Evidence** [payment_reconciliation.py L384–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L384-L424) `PaymentReconciliation.get_invoice_entries`; [payment_reconciliation.py L426–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L426-L437) `PaymentReconciliation.add_invoice_entries`; [process_payment_reconciliation.py L419–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L419-L424) `reconcile`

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

`integration` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.is_auto_process_enabled, client` · applies to Payment Reconciliation · confidence high

An externally callable method returns the Accounts Settings value `auto_reconcile_payments` and changes nothing. The setting is off by default. The form uses the answer to decide whether to look for a running automatic reconciliation job and warn the user.

**Settings**

- Accounts Settings `auto_reconcile_payments`, default off.

**Evidence** [payment_reconciliation.py L476–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L476-L477) `PaymentReconciliation.is_auto_process_enabled`; [accounts_settings.json L416–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L416-L420) `<module>`; [payment_reconciliation.js L118–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.js#L118-L151) `<module>`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-130"></a>

### E-ACC-PAY-130 · Sequential allocation

`calculation` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.allocate_entries, client, called-by:fetch_and_allocate` · applies to Payment Reconciliation · confidence high

Automatic allocation requires non-empty invoice and payment grids, then works through the payments in the order supplied. For each payment it remembers the starting amount as `unreconciled_amount` and visits the invoices in the order supplied. When the payment's remaining amount covers the invoice's outstanding, the outstanding is allocated and the invoice is zeroed, otherwise the whole remainder is allocated and the payment is zeroed. A zeroed payment ends its invoice walk and the next payment starts again at the first invoice. If the invoice list is exhausted while the payment still has a remainder, no later payment is processed. The allocation grid is replaced with the results whose allocated amount is not zero.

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

**Edge cases**

- Invoices already consumed by an earlier payment produce zero allocations that are filtered out.
- Differences are converted to numbers for subtraction and are not rounded, so float residue can remain.

**Formula**

Allocation = minimum of remaining payment and invoice outstanding.

**Evidence** [payment_reconciliation.py L492–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L492-L515) `PaymentReconciliation.allocate_entries`; [payment_reconciliation.py L530–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L530-L544) `PaymentReconciliation.allocate_entries`; [payment_reconciliation.py L661–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L661-L666) `PaymentReconciliation.validate_entries`; [process_payment_reconciliation.py L351–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L351-L354) `fetch_and_allocate`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`, `TestPaymentReconciliation.test_cr_note_split_across_invoices_floating_point_precision`

---

<a id="e-acc-pay-131"></a>

### E-ACC-PAY-131 · Allocation rates and dates

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.PaymentReconciliation.allocate_entries` · applies to Payment Reconciliation · confidence high

Every allocation produced by automatic allocation takes its `exchange_rate` from the invoice side of the rate map ([E-ACC-PAY-139](/kb/rules/e-acc-pay-2/#e-acc-pay-139)); the payment's own rate is replaced from that map only when the payment is a Sales Invoice or Purchase Invoice. The `difference_amount` is computed for it ([E-ACC-PAY-127](/kb/rules/e-acc-pay-2/#e-acc-pay-127)) and `difference_account` is always the Company `exchange_gain_loss_account`, even when the difference is zero. The gain or loss posting date defaults to the payment's posting date. For a payment without `is_advance`, Accounts Settings `exchange_gain_loss_posting_date` changes it to the invoice date when set to Invoice or to today when set to Reconciliation Date.

**Conditions**

- The date override applies only to payments whose `is_advance` is empty.
- The setting value Payment, which is the default, keeps the payment date.

**Settings**

- Accounts Settings `exchange_gain_loss_posting_date` selects the nonadvance date.
- Company `exchange_gain_loss_account` supplies the difference account.

**Edge cases**

- Because of how the payments grid fills `is_advance` ([E-ACC-PAY-118](/kb/rules/e-acc-pay-1/#e-acc-pay-118)), journal advances are treated as ordinary payments here.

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

`integration` · trigger `called-by:PaymentReconciliation.reconcile, called-by:reconcile` · applies to Payment Reconciliation · confidence high

Applying allocations first runs the regional tax adjustment hook, which does nothing in the core application and is replaced for India ([E-ACC-PAY-561](/kb/rules/e-acc-pay-5/#e-acc-pay-561)). The ledger side used for matching is credit for a Receivable ledger and debit for any other. Only allocation rows with an invoice number and a non-zero allocated amount are used. Rows whose payment is a Sales Invoice or Purchase Invoice are collected as note reconciliations and all others as ordinary ones. Ordinary rows are linked first, then the note journals are made for the company, and both steps receive the accounting dimensions.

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

**Edge cases**

- The automatic job calls this step directly, with the flag that skips refreshing reference details set according to its own currency check.

**Evidence** [payment_reconciliation.py L573–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L573-L597) `PaymentReconciliation.reconcile_allocations`; [payment_reconciliation.py L966–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L966-L967) `adjust_allocations_for_taxes`; [process_payment_reconciliation.py L425–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L425-L429) `reconcile`; [hooks.py L392–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L392-L394) `<module>`

**Tests cited** `TestPaymentReconciliation.test_payment_against_invoice`, `TestPaymentReconciliation.test_journal_against_invoice`, `TestPaymentReconciliation.test_cr_note_against_invoice`

---

<a id="e-acc-pay-134"></a>

### E-ACC-PAY-134 · Rebuild linked balances

`posting` · trigger `called-by:PaymentReconciliation.reconcile` · applies to Payment Reconciliation · confidence high

Ordinary allocations are grouped by payment voucher type and number, with party validation switched off. For each allocation the voucher is checked for concurrent change ([E-ACC-PAY-455](/kb/rules/e-acc-pay-4/#e-acc-pay-455)) and the amount floors are checked, then the journal line or payment reference is split ([E-ACC-PAY-457](/kb/rules/e-acc-pay-4/#e-acc-pay-457), [E-ACC-PAY-458](/kb/rules/e-acc-pay-4/#e-acc-pay-458)). A journal is saved inside the loop and gets its exchange journal there; a payment entry is saved once per group. A payment entry that books advances in a separate party account posts advance ledger entries for each changed reference. Every other voucher has its payment ledger and advance payment ledger rows deleted and its payment ledger rebuilt from a freshly built and balanced general-ledger map, flagged as an advance adjustment and without automatic outstanding updates. Finally the outstanding amount and payment schedule of each newly linked target are refreshed.

**Conditions**

- Check each source and allocation, build dimensions and update journal links with exchange journals or defer payment saves and reduce a truthy new outstanding by allocation if no outstanding supplied.
- For separate advances post each changed row, otherwise delete both payment ledger sets, rebuild and balance the general map and recreate payment entries as advance adjustments without automatic outstanding updates.

**Steps**

1. Group ordinary rows by voucher type and number and suspend party validation.
2. Check each source and allocation, build dimensions and update journal links with exchange journals or defer payment saves and reduce a truthy new outstanding by allocation if no outstanding supplied.
3. Save bypassing permissions.
4. For separate advances post each changed row, otherwise delete both payment ledger sets, rebuild and balance the general map and recreate payment entries as advance adjustments without automatic outstanding updates.
5. Refresh linked targets and schedules and restore party validation.

**Edge cases**

- This routine writes no new general-ledger rows for the relinked voucher itself, except through the separate advance posting and the exchange gain or loss journals.
- Party validation is restored after each successful group only; there is no guard that restores it after an error.

**Porting notes**

- The flag reset is outside a finally block.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | As in the rebuilt voucher map | As in the rebuilt voucher map | Voucher amounts after the split | Unlinking or cancelling the voucher |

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

**Edge cases**

- The reload after success refreshes the payments and invoices grids through the same fetch as [E-ACC-PAY-117](/kb/rules/e-acc-pay-1/#e-acc-pay-117); the allocation grid is cleared by the form, not by this method.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

`validation` · trigger `called-by:PaymentReconciliation.reconcile, called-by:reconcile` · applies to Payment Reconciliation · confidence high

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

**Edge cases**

- Allocations of several rows from the same payment are not added up here; each row is compared only with its own `amount`.
- A negative allocated amount passes this check. It is rejected later for ordinary rows ([E-ACC-PAY-455](/kb/rules/e-acc-pay-4/#e-acc-pay-455)), while the note journal of [E-ACC-PAY-146](/kb/rules/e-acc-pay-2/#e-acc-pay-146) uses absolute values.

**Evidence** [payment_reconciliation.py L757–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L757-L775) `PaymentReconciliation.validate_allocation`; [process_payment_reconciliation.py L425–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L425-L425) `reconcile`

**Tests cited** `TestPaymentReconciliation.test_allocation_cannot_exceed_invoice_balance`

---

<a id="e-acc-pay-141"></a>

### E-ACC-PAY-141 · Remaining invoice

`validation` · trigger `called-by:PaymentReconciliation.reconcile, called-by:reconcile` · applies to Payment Reconciliation · confidence high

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

**Evidence** [payment_reconciliation.py L777–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L777-L789) `PaymentReconciliation.validate_allocation`; [payment_reconciliation.py L765–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L765-L769) `PaymentReconciliation.validate_allocation`; [process_payment_reconciliation.py L425–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L425-L425) `reconcile`

**Tests cited** `TestPaymentReconciliation.test_allocation_cannot_exceed_invoice_balance`, `TestProcessPaymentReconciliation.test_worker_rejects_allocation_after_invoice_balance_changes`

---

<a id="e-acc-pay-142"></a>

### E-ACC-PAY-142 · No usable rows

`validation` · trigger `called-by:PaymentReconciliation.reconcile, called-by:reconcile` · applies to Payment Reconciliation · confidence high

If no allocation supplies invoice type, number and nonzero amount, refuse and report an empty allocation table.

**Conditions**

- If no allocation supplies invoice type, number and nonzero amount, refuse and report an empty allocation table.

**Refused when**

- If no allocation supplies invoice type, number and nonzero amount, refuse and report an empty allocation table.

**Evidence** [payment_reconciliation.py L791–792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L791-L792) `PaymentReconciliation.validate_allocation`; [payment_reconciliation.py L765–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L765-L769) `PaymentReconciliation.validate_allocation`; [process_payment_reconciliation.py L425–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L425-L425) `reconcile`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-144"></a>

### E-ACC-PAY-144 · Ledger windows

`defaulting` · trigger `called-by:PaymentReconciliation.get_dr_or_cr_notes,PaymentReconciliation.get_invoice_entries` · applies to Payment Reconciliation · confidence high

Before querying the payment ledger the service clears all earlier filters and restricts to the company. For invoice or return searches a selected cost center is added to the dimension filters. An invoice search uses the invoice date bounds on posting date, a return search uses the payment date bounds, each bound inclusive and applied only when set. The permitted dimension filters of [E-ACC-PAY-143](/kb/rules/e-acc-pay-2/#e-acc-pay-143) are then added.

**Conditions**

- Use inclusive supplied invoice dates for invoices, otherwise inclusive payment dates for returns, then add dimension restrictions.

**Steps**

1. Reset all common, dimension and posting conditions and match company.
2. Apply a supplied cost center for invoices or returns.
3. Use inclusive supplied invoice dates for invoices, otherwise inclusive payment dates for returns, then add dimension restrictions.

**Edge cases**

- Dimension filters, including the cost center, restrict the voucher-amount side of the ledger query and the invoice shortlist but not the outstanding side ([E-ACC-PAY-497](/kb/rules/e-acc-pay-5/#e-acc-pay-497), [E-ACC-PAY-498](/kb/rules/e-acc-pay-5/#e-acc-pay-498)).

**Evidence** [payment_reconciliation.py L808–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L808-L831) `PaymentReconciliation.build_qb_filter_conditions`

**Tests cited** `TestPaymentReconciliation.test_filter_posting_date`, `TestPaymentReconciliation.test_filter_posting_date_case2`

---

<a id="e-acc-pay-145"></a>

### E-ACC-PAY-145 · Note recheck

`validation` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

Before a note reconciliation journal is made, the current `outstanding_amount` of the return invoice is read from the database. If its absolute value minus the allocated amount, rounded at the precision of the allocation `allocated_amount` field, is below zero, the operation stops and asks the user to fetch the entries again.

**Conditions**

- If current absolute note outstanding less allocation rounds below zero at allocation precision, stop and ask for a fresh retrieval because the note changed.

**Refused when**

- If current absolute note outstanding less allocation rounds below zero at allocation precision, stop and ask for a fresh retrieval because the note changed.

**Edge cases**

- Only the return invoice is rechecked, not the invoice it is applied to.
- Rows are handled one at a time, so journals submitted for earlier rows already affect the value read for later ones; a refusal aborts the request.

**Evidence** [payment_reconciliation.py L854–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L854-L869) `reconcile_dr_cr_note`

**Tests cited** `TestPaymentReconciliation.test_cr_note_partial_against_invoice`

---

<a id="e-acc-pay-146"></a>

### E-ACC-PAY-146 · Note reconciliation journal

`posting` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

For each note allocation the service builds a journal of type Credit Note when the return is a Sales Invoice and Debit Note otherwise, dated on the supplied note date or today. Both lines use the party ledger, party and the allocation's invoice exchange rate. The first line books the absolute allocated amount on the matching side against the target invoice. The second books, on the opposite side against the return invoice, the absolute allocated amount or, if smaller, the absolute unadjusted amount. Both lines get the allocation cost center or the company default, then every active dimension value of the allocation is written over both lines, including empty ones. The journal is submitted as system generated, ignoring mandatory fields and exchange-rate defaulting and creating no header remark.

**Conditions**

- The note recheck of [E-ACC-PAY-145](/kb/rules/e-acc-pay-2/#e-acc-pay-145) has passed.

**Steps**

1. Create Credit Note for sales returns and Debit Note otherwise on supplied note date or today.
2. Set multi-currency on differing currency.
3. Use the same party ledger and invoice rate twice, applying absolute allocation on the supplied side against the target and the smaller absolute allocation or unadjusted amount opposite against the return.
4. Use supplied or default cost center, company-currency row remarks and overlay active dimensions on both.
5. Submit as system generated ignoring mandatory and exchange rate checks with journal remark generation disabled.

**Edge cases**

- The payload built by [E-ACC-PAY-136](/kb/rules/e-acc-pay-2/#e-acc-pay-136) carries no currency, so the multi-currency flag is set even for a company-currency ledger.
- Line remarks format the allocated amount with the company currency whatever the ledger currency is.
- `cost_center` is one of the dimensions, so an empty allocation cost center can replace the company default.

**Porting notes**

- The journal is created and submitted within the same request and transaction as the other allocations.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Receivable ledger: the return invoice line. Payable ledger: the target invoice line | Receivable ledger: the target invoice line. Payable ledger: the return invoice line | Absolute allocated amount in account currency, the return leg capped at the unadjusted amount | Cancelling the journal |

**Evidence** [payment_reconciliation.py L871–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L871-L933) `reconcile_dr_cr_note`; [payment_reconciliation.py L625–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L625-L654) `PaymentReconciliation.get_payment_details`; [payment_reconciliation.py L77–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L77-L77) `PaymentReconciliation.__init__`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-148"></a>

### E-ACC-PAY-148 · Dimension queries

`integration` · trigger `api:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.get_queries_for_dimension_filters, client` · applies to Payment Reconciliation · confidence high

An externally callable method returns, for each enabled accounting dimension, its field name and the link filters the form should apply. A company filter is added only when a company was passed and the dimension's document type has a company field, and tree document types are restricted to non-group records. Cost center and project are not added to this list, and the method performs no permission check of its own.

**Evidence** [payment_reconciliation.py L971–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L971-L984) `get_queries_for_dimension_filters`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`

---

<a id="e-acc-pay-149"></a>

### E-ACC-PAY-149 · Manual account pickers

`defaulting` · trigger `client` · applies to Payment Reconciliation · confidence high

On load the reconciliation form sets the default company and clears party type, party and receivable or payable account. It offers registered party types and leaf accounts of the company: the main account must have the account class of the party type with root Asset for Customer and Liability otherwise, except Employee accepts Receivable or Payable under either root, and the advance account must be Receivable under Liability for Customer and Payable under Asset otherwise. The bank or cash filter offers leaf Bank and Cash accounts.

**Steps**

1. Cost centers are limited to leaves of the company on the header, in the payments grid and in the allocation grid.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

Validation of a payment request runs these steps in order. It refuses a disabled mode of payment, sets the status to Draft when the record is new, checks the reference type and name ([E-ACC-PAY-165](/kb/rules/e-acc-pay-2/#e-acc-pay-165)), loads the reference and, unless the portal payment flag is set, requires the user's read permission on it. It then checks company, party, bank account and print format, trims a schedule rounding excess, checks the payment references, checks the requested amount and checks subscriptions. The currency check is commented out and does not run.

**Conditions**

- The read check is skipped only when `portal_payment` is set.

**Steps**

1. Check the mode of payment is enabled.
2. Set Draft on a new record.
3. Check the reference identity and read access.
4. Check company, party, bank account and print format.
5. Adjust the schedule excess, then check references, amount and subscriptions.

**Refused when**

- A mode of payment that is set and not enabled is refused, naming it as disabled.
- Without the portal flag, a user who cannot read the reference document is denied.

**Evidence** [payment_request.py L132–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L132-L148) `PaymentRequest.validate`; [mode_of_payment.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L86-L88) `validate_enabled_mode_of_payment`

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

**Audit** round 3 (after the re-read): faithful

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-169"></a>

### E-ACC-PAY-169 · Request ceiling

`validation` · trigger `validate` · applies to Payment Request · confidence high

Unless the reference has `order_type` Shopping Cart, the requested amount is limited by what is still payable. The available amount is computed from the reference for the request's payment ledger ([E-ACC-PAY-209](/kb/rules/e-acc-pay-2/#e-acc-pay-209), [E-ACC-PAY-210](/kb/rules/e-acc-pay-2/#e-acc-pay-210)), and when it is zero the request is refused. The outstanding of other submitted requests for the same reference, converted to transaction currency ([E-ACC-PAY-212](/kb/rules/e-acc-pay-2/#e-acc-pay-212)), plus the new `grand_total` rounded at its field precision is rounded at currency precision. A result strictly above the available amount is refused; equality passes.

**Conditions**

- The reference has no `order_type` or it is not Shopping Cart.

**Refused when**

- When the available amount for this payment ledger is zero, the user is told a payment entry already exists.
- When the total would exceed the available amount, the user is told total payment requests cannot exceed the reference document amount.

**Edge cases**

- A draft request is not part of the existing total, which counts submitted requests only.

**Formula**

rounded at currency precision (existing outstanding + grand_total rounded at field precision) ≤ available amount

**Evidence** [payment_request.py L268–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L268-L286) `PaymentRequest.validate_payment_request_amount`; [payment_request.py L1148–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1148-L1166) `get_existing_payment_request_amount`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`, `TestPaymentRequest.test_schedule_payment_request_counts_credit_note`, `TestPaymentRequest.test_schedule_rounding_difference_does_not_allow_requesting_more`

---

<a id="e-acc-pay-170"></a>

### E-ACC-PAY-170 · Schedule adjustment

`calculation` · trigger `called-by:PaymentRequest.validate` · applies to Payment Request · confidence high

When a request has payment reference rows and the source is not a Shopping Cart order, the service computes how much the rows exceed the still requestable amount (available amount of [E-ACC-PAY-209](/kb/rules/e-acc-pay-2/#e-acc-pay-209) or [E-ACC-PAY-210](/kb/rules/e-acc-pay-2/#e-acc-pay-210) minus existing request outstanding of [E-ACC-PAY-212](/kb/rules/e-acc-pay-2/#e-acc-pay-212)), rounded at `grand_total` precision. If the excess is above zero and not above the schedule rounding allowance of [E-ACC-PAY-208](/kb/rules/e-acc-pay-2/#e-acc-pay-208), it is subtracted from the last reference row and from `grand_total`, each rounded at that precision. Otherwise nothing changes and the later amount checks apply.

**Conditions**

- Payment reference rows exist and the reference `order_type` is not Shopping Cart.

**Formula**

excess = round(sum of row amounts − (available − existing outstanding)). When excess is positive and within the allowance, reduce the last row and grand_total by excess.

**Evidence** [payment_request.py L288–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L288-L302) `PaymentRequest.set_payment_references_within_requestable_amount`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_for_last_term_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_payment_request_for_all_terms_of_rounded_up_schedule`

---

<a id="e-acc-pay-171"></a>

### E-ACC-PAY-171 · Optional currency check

`validation` · trigger `called-by:none (the call in PaymentRequest.validate is disabled)` · applies to Payment Request · confidence high

The request has a currency check that compares the currency of the reference document with the account currency of the request's payment ledger and refuses a difference. Its only call, in validation, is commented out, so no currency match is enforced there.

**Conditions**

- A payment ledger is set.

**Refused when**

- If the check were invoked with a differing ledger currency, it would refuse and ask for the transaction currency to match the payment gateway currency.

**Porting notes**

- This rule describes a direct invocation. No automatic call from the package workflow was established.

**Evidence** [payment_request.py L304–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L304-L309) `PaymentRequest.validate_currency`; [payment_request.py L146–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L146-L148) `PaymentRequest.validate`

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

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-pay-173"></a>

### E-ACC-PAY-173 · Submit direction

`state` · trigger `before_submit` · applies to Payment Request · confidence high

Before submission the request's `outstanding_amount` is set to the requested amount expressed in party account currency ([E-ACC-PAY-216](/kb/rules/e-acc-pay-2/#e-acc-pay-216)). The status becomes Initiated for an Outward request and Requested for an Inward request. Any other request type leaves the status unchanged.

**Evidence** [payment_request.py L336–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L342) `PaymentRequest.before_submit`; [payment_request.py L1202–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1202-L1209) `get_requested_amount_in_party_account_currency`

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

On submission the request refreshes the advance payment status of its reference document, but only when the reference type is one of the registered advance document types, which in the core application are Sales Order and Purchase Order. Other reference types are left alone. [E-ACC-PAY-450](/kb/rules/e-acc-pay-4/#e-acc-pay-450) and [E-ACC-PAY-451](/kb/rules/e-acc-pay-4/#e-acc-pay-451) give the order balance and status calculation.

**Conditions**

- On submission refresh the reference’s advance payment status only when its type belongs to the configured advance types.

**Evidence** [payment_request.py L353–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L353-L354) `PaymentRequest.on_submit`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

**Tests cited** `TestPaymentRequest.test_multiple_payment_entries_against_sales_order`

---

<a id="e-acc-pay-176"></a>

### E-ACC-PAY-176 · Phone collection

`integration` · trigger `called-by:PaymentRequest.before_submit, api:erpnext.accounts.doctype.pos_invoice.pos_invoice.POSInvoice.create_payment_request` · applies to Payment Request · confidence medium

Phone collection resolves the gateway controller of the request's `payment_gateway`, computes the amount to ask for ([E-ACC-PAY-177](/kb/rules/e-acc-pay-2/#e-acc-pay-177)) and has the controller validate the currency and then start the collection. The controller receives Payment Request and the request name as the document, the source document name as `payment_reference`, the amount, `email_to` as sender, currency, gateway and `phone_number`. It runs when an inward Phone request is submitted, and again when a POS Invoice asks to collect with its first Phone payment row and a matching request already exists.

**Conditions**

- Submission path: the request is Inward and its channel is Phone.
- POS path: the payment amount is above zero and the invoice has a `contact_mobile`; the user needs email permission on the existing request.

**Refused when**

- The POS path refuses a Phone payment amount of zero or less.
- The POS path refuses when no contact phone number is entered.
- The POS path refuses a user without email permission on the existing request.

**Edge cases**

- The existing request is found by reference, gateway account and contact number only, with no status or document status filter.

**Open questions**

- Which currencies and provider failures does each external controller accept?

**Evidence** [payment_request.py L356–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L356-L372) `PaymentRequest.request_phone_payment`; [payment_request.py L336–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L346) `PaymentRequest.before_submit`; [pos_invoice.py L831–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L831-L848) `POSInvoice.create_payment_request`; [pos_invoice.py L897–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L897-L905) `POSInvoice.get_existing_payment_request`

**Tests cited** `TestPaymentRequest.test_payment_channels`

---

<a id="e-acc-pay-177"></a>

### E-ACC-PAY-177 · Phone amount

`calculation` · trigger `called-by:PaymentRequest.request_phone_payment (from PaymentRequest.before_submit and from the point-of-sale invoice action create_payment_request)` · applies to Payment Request · confidence high

With no Completed Integration Requests for this request use grand total. Otherwise sum `request_amount` from each completed JSON payload, without subtracting from the grand total. This sum assumes valid JSON and numeric amounts. Missing amounts do not default to zero.

**Conditions**

- A phone collection is being requested for this payment request.
- Only Integration Requests with reference type equal to this document type, this request as reference and status Completed are counted.

**Edge cases**

- The result of this calculation is the amount handed to the gateway, so when completed records exist a repeat collection asks for the sum already completed, not for what is still unpaid.

**Formula**

Phone amount = sum of completed request amounts when present.

**Evidence** [payment_request.py L374–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L374-L389) `PaymentRequest.get_request_amount`; [payment_request.py L336–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L346) `PaymentRequest.before_submit`; [payment_request.py L356–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L356-L372) `PaymentRequest.request_phone_payment`; [payment_request.py L336–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L348) `PaymentRequest.before_submit`; [pos_invoice.py L828–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L828-L849) `POSInvoice.create_payment_request`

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

**Edge cases**

- A request in any status other than Paid, including Partially Paid, is cancelled without looking for payment entries.
- The same cancellation runs when an older cart request is retired ([E-ACC-PAY-211](/kb/rules/e-acc-pay-2/#e-acc-pay-211)).

**Evidence** [payment_request.py L391–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L391-L394) `PaymentRequest.on_cancel`; [payment_request.py L605–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L605-L606) `PaymentRequest.set_as_cancelled`; [payment_request.py L608–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L608-L616) `PaymentRequest.check_if_payment_entry_exists`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`

**Tests cited** `TestPaymentRequest.test_payment_cancel_process`

---

<a id="e-acc-pay-179"></a>

### E-ACC-PAY-179 · Order invoicing

`automation` · trigger `called-by:PaymentRequest.set_as_paid` · applies to Payment Request · confidence high

After a gateway payment has been booked for a request with `make_sales_invoice` set, the system creates a sales invoice from the referenced order, bypassing permission checks. It switches on `allocate_advances_automatically` on the new invoice, inserts it ignoring permissions and submits it.

**Conditions**

- The request is settled through a channel other than Phone and its `make_sales_invoice` flag is set.
- The payment entry is created and submitted before the invoice is built.

**Edge cases**

- A failure while inserting or submitting the invoice is not caught here.

**Evidence** [payment_request.py L396–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L396-L402) `PaymentRequest.make_invoice`; [payment_request.py L454–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L454-L464) `PaymentRequest.set_as_paid`

**Tests cited** `TestPaymentRequest.test_gateway_payment_authorization_as_guest_books_payment`

---

<a id="e-acc-pay-180"></a>

### E-ACC-PAY-180 · Gateway approval

`integration` · trigger `called-by:PaymentRequest.set_payment_request_url` · applies to Payment Request · confidence high

Before an inward request on a non-phone channel is submitted, a payment link is set only when both `payment_account` and `payment_gateway` are filled and the gateway approves. The gateway controller approves through its `on_payment_request_submission` callback, whose result is used as the answer; a controller without that callback approves. Any exception while loading the controller or running the callback counts as a refusal, without a message, and the link is left as it was.

**Conditions**

- During submission the request must be inward and the channel must differ from Phone for the URL path to run.
- Only set the URL when payment account and gateway exist and controller approval succeeds.
- Call the submission callback if implemented, otherwise accept.

**Steps**

1. Only set the URL when payment account and gateway exist and controller approval succeeds.
2. Call the submission callback if implemented, otherwise accept.
3. Treat any approval exception as false and leave the URL untouched.

**Edge cases**

- A refused approval does not stop submission, so the invitation e-mail can be sent with no payment link ([E-ACC-PAY-188](/kb/rules/e-acc-pay-2/#e-acc-pay-188)).

**Evidence** [payment_request.py L404–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L404-L412) `PaymentRequest.payment_gateway_validation`; [payment_request.py L414–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L414-L416) `PaymentRequest.set_payment_request_url`; [payment_request.py L341–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L341-L348) `PaymentRequest.before_submit`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-181"></a>

### E-ACC-PAY-181 · Gateway URL

`integration` · trigger `called-by:PaymentRequest.set_payment_request_url,make_payment_request (cart redirect)` · applies to Payment Request · confidence medium

To obtain a payment link, the system reads `company` and `customer_name` from the source document. For Fees it instead reads `student_name` and takes the company from the site defaults. The gateway controller first validates the request currency and, when it supports a minimum, the unrounded `grand_total`. The link is then requested with the amount `grand_total` rounded to field precision, the company as title, the subject as description, the request as reference and order id, the request e-mail or else the session user as payer e-mail, the source customer name as payer name, the currency and the gateway.

**Conditions**

- During submission the request must be inward and the channel must differ from Phone for the URL path to run.
- Load source company and customer name except for Fees, which fetches student name and uses default company.

**Steps**

1. Load source company and customer name except for Fees, which fetches student name and uses default company.
2. Validate currency and any supported minimum against grand total.
3. Request a URL for the field-rounded total, company title, subject, request identity and order ID, email or session user, customer name, currency and gateway.

**Refused when**

- The gateway controller can refuse an unsupported currency.
- A gateway controller that enforces a minimum can refuse an amount below it.

**Edge cases**

- Fees reads `student_name` but the payer name is taken from `customer_name`, so no payer name is passed.
- The amount is the requested total, not the outstanding amount, so it is not reduced after part payments.
- When this runs for a cart redirect there is no prior gateway approval check and errors are not caught.

**Open questions**

- What does the provider do with a missing payer name?

**Evidence** [payment_request.py L418–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L418-L448) `PaymentRequest.get_payment_url`; [payment_request.py L341–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L341-L348) `PaymentRequest.before_submit`; [payment_request.py L917–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L917-L921) `make_payment_request`

---

<a id="e-acc-pay-182"></a>

### E-ACC-PAY-182 · Gateway settlement

`state` · trigger `called-by:PaymentRequest.on_payment_authorized` · applies to Payment Request · confidence high

A gateway callback settles a request only when the reported status is Authorized or Completed and the request status is not already Paid. For the Phone channel the system only writes status Paid and zero outstanding directly, without creating a payment entry, an invoice or an advance status update. For other channels it temporarily acts as Administrator, creates and submits a payment entry, and then creates an invoice if `make_sales_invoice` is set. The previous user, session and form data are restored even when an error occurs.

**Conditions**

- Only Authorized or Completed callbacks on a request not already Paid invoke settlement.
- Otherwise switch to Administrator, create the payment and optionally invoice, returning the payment.

**Steps**

1. Only Authorized or Completed callbacks on a request not already Paid invoke settlement.
2. Phone directly sets Paid and zero outstanding.
3. Otherwise switch to Administrator, create the payment and optionally invoice, returning the payment.
4. Restore previous user, session and form data even on failure.

**Edge cases**

- The document status is not checked, so a cancelled request (status Cancelled) that receives an Authorized or Completed callback still goes through settlement.
- A Partially Paid request is settled for its remaining outstanding amount.
- Any other callback status is ignored. A repeated callback after the request became Paid does nothing.
- `set_as_paid` returns the payment entry but the callback method does not pass it on.

**Porting notes**

- There is no row lock around the status test, so two concurrent callbacks can both pass it.
- A gateway callback may arrive as a user without accounting rights, so the elevation is deliberate and must be limited to this block.
- The guard around the elevation copies the session values and keeps the request form data before switching the user, and puts both back on leaving (`run_as_administrator`); a re-implementation needs the same restore on every exit path.

**Evidence** [payment_request.py L450–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L450-L452) `PaymentRequest.on_payment_authorized`; [payment_request.py L454–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L454-L464) `PaymentRequest.set_as_paid`; [payment_request.py L40–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L40-L51) `run_as_administrator`

**Tests cited** `TestPaymentRequest.test_gateway_payment_authorization_books_payment`, `TestPaymentRequest.test_gateway_payment_authorization_as_guest_books_payment`, `TestPaymentRequest.test_repeated_gateway_payment_authorization_is_ignored`

---

<a id="e-acc-pay-183"></a>

### E-ACC-PAY-183 · Request party account

`defaulting` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

When building a payment from a request, the system first sets the global flag that skips account permission checks. The party ledger is `debit_to` for Sales Invoice and POS Invoice and `credit_to` for Purchase Invoice. For every other source type, including Purchase Order and Fees, it looks up the Customer account using the source `customer` field; when that field is empty the company default receivable account is used. The party currency is the request `party_account_currency`, else the source value, else the currency of that ledger (which falls back to the company currency of the account).

**Conditions**

- A payment entry is being generated from a payment request.

**Steps**

1. Set the ignore account permission flag.
2. Use `debit_to` on sales and POS invoices, `credit_to` on purchase invoices and otherwise look up the company Customer account.
3. Prefer request party currency then source party currency then ledger currency.

**Edge cases**

- For a Purchase Order the Customer lookup only serves as a currency fallback; the payment entry accounts are chosen by the payment entry builder.
- The permission flag is not restored by this method.

**Evidence** [payment_request.py L466–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L466-L484) `PaymentRequest.create_payment_entry`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [party.py L527–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L527-L541) `find_party_account`

**Tests cited** `TestPaymentRequest.test_payment_entry_from_request_uses_bank_account_currency`

---

<a id="e-acc-pay-184"></a>

### E-ACC-PAY-184 · Requested bank amount

`calculation` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

The payment builder is called with the request outstanding amount as the party amount, the request `payment_account` as the bank ledger and a marker that the call comes from a payment request, after which reference details are refreshed by force. When the party currency equals the company currency but differs from the request currency, the bank amount is also passed, as outstanding divided by the source `conversion_rate`, rounded to the precision of `grand_total`. The builder uses this bank amount only when the bank ledger currency differs from the party currency. Because of the marker, the builder does not search for other open payment requests.

**Conditions**

- Only when party currency equals company currency but differs from request currency supply bank amount as outstanding divided by source conversion rate rounded to grand total precision.
- Build the entry with payment account and request-origin flag and force reference refresh.

**Steps**

1. Use outstanding as party amount.
2. Only when party currency equals company currency but differs from request currency supply bank amount as outstanding divided by source conversion rate rounded to grand total precision.
3. Build the entry with payment account and request-origin flag and force reference refresh.

**Edge cases**

- An outstanding amount of zero counts as not supplied by the builder, which then falls back to the amounts of the source document, so a draft made from a fully paid request can carry the source balance.
- A zero or missing source conversion rate is not guarded.

**Formula**

Bank amount = round(outstanding ÷ original conversion rate).

**Evidence** [payment_request.py L485–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L485-L500) `PaymentRequest.create_payment_entry`; [payment_entry.py L3597–3601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3597-L3601) `set_grand_total_and_outstanding_amount`; [payment_entry.py L3627–3644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3627-L3644) `set_paid_amount_and_received_amount`; [payment_entry.py L3351–3354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3351-L3354) `get_payment_entry`

**Tests cited** `TestPaymentRequest.test_payment_request_preserves_requested_amount_after_exchange_rate_change`, `TestPaymentRequest.test_payment_request_preserves_requested_amount_after_exchange_rate_change`, `TestPaymentRequest.test_payment_entry_from_request_uses_bank_account_currency`

---

<a id="e-acc-pay-185"></a>

### E-ACC-PAY-185 · Request entry completion

`defaulting` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

The generated payment entry takes the request mode of payment, the request name as reference number, today as reference date and a remark naming the source and the request. Its reference rows are linked to the request ([E-ACC-PAY-192](/kb/rules/e-acc-pay-2/#e-acc-pay-192)). The request `cost_center`, `project` and every enabled accounting dimension then overwrite the values on the entry, even when the request value is blank. With submission requested, which is the default, the entry is inserted ignoring permissions and submitted; otherwise the unsaved entry is returned. The builder itself requires create permission on Payment Entry and read permission on the source.

**Conditions**

- If submission is requested insert ignoring permissions and submit, otherwise just return the prepared document.

**Steps**

1. Set mode, request identifier as reference, today as reference date and remarks identifying source and request.
2. Assign request links to rows and copy cost center, project and all accounting dimensions.
3. If submission is requested insert ignoring permissions and submit, otherwise just return the prepared document.

**Settings**

- Accounts Settings `over_billing_allowance` sets how far a billed order can still be paid against.

**Refused when**

- The draft-entry endpoint refuses a caller without read permission on the payment request.
- The payment builder refuses a caller without permission to create a Payment Entry.
- For a Sales Order or Purchase Order billed at or above 100 percent plus the Accounts Settings over-billing allowance, the builder refuses the payment.

**Evidence** [payment_request.py L502–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L502-L522) `PaymentRequest.create_payment_entry`; [payment_request.py L535–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L535-L542) `PaymentRequest.create_payment_entry`; [payment_request.py L466–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L466-L466) `PaymentRequest.create_payment_entry`; [payment_request.py L1195–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1195-L1199) `<module>`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [payment_entry.py L3185–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3185-L3194) `get_payment_entry`

**Tests cited** `TestPaymentRequest.test_payment_entry`

---

<a id="e-acc-pay-186"></a>

### E-ACC-PAY-186 · Outward foreign adjustment

`calculation` · trigger `called-by:PaymentRequest.set_as_paid,make_payment_entry` · applies to Payment Request · confidence high

For a foreign request only when Outward with source in company currency and target currency different, replace paid and base paid amounts with target rate times received. Otherwise leave them alone.

**Conditions**

- For a foreign request only when Outward with source in company currency and target currency different, replace paid and base paid amounts with target rate times received.
- Otherwise leave them alone.

**Edge cases**

- The product is stored without any explicit rounding.
- A request in company currency is never adjusted.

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

**Edge cases**

- Values sent by the caller for the document are discarded by the reload, so the stored recipient is used.

**Evidence** [payment_request.py L545–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L545-L559) `PaymentRequest.resend_payment_email`; [payment_request.py L544–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L544-L545) `PaymentRequest`

**Tests cited** `TestPaymentRequest.test_resend_payment_email_uses_saved_values`, `TestPaymentRequest.test_resend_payment_email_uses_saved_values`

---

<a id="e-acc-pay-188"></a>

### E-ACC-PAY-188 · Invitation mail

`automation` · trigger `called-by:PaymentRequest.before_submit,PaymentRequest.resend_payment_email` · applies to Payment Request · confidence high

The payment invitation is sent to `email_to` with the request subject, the rendered request message and a print of the source document in the request `print_format` attached. The code passes it to the background job helper with queue `short`, timeout 300, a job id built from the request name, deduplication and after-commit options, but it also passes the option `now`, so the helper calls the mail routine immediately inside the current transaction instead of queuing a job. The mail routine delays delivery by default, so it creates e-mail queue records that are delivered later. At submission this happens only for an inward non-Phone request with neither mute flag set, and a Communication is then recorded ([E-ACC-PAY-189](/kb/rules/e-acc-pay-2/#e-acc-pay-189)); a resend sends the mail only.

**Conditions**

- At submission the request is Inward, the channel is not Phone, and both the `mute_email` field and the `mute_email` run flag are false.
- For a resend the checks of [E-ACC-PAY-187](/kb/rules/e-acc-pay-2/#e-acc-pay-187) pass.

**Edge cases**

- Because no job is ever queued under that job id, the deduplication option does not stop repeated sends.
- A resend ignores the mute flags and does not create another Communication or regenerate the payment link.
- An empty message template yields no message body.

**Porting notes**

- The print and the mail record are prepared during the request itself, so an error raised while preparing them propagates to the submission or resend.

**Evidence** [payment_request.py L561–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L561-L588) `PaymentRequest.send_email`; [payment_request.py L336–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L336-L351) `PaymentRequest.before_submit`; [payment_request.py L545–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L545-L559) `PaymentRequest.resend_payment_email`; [payment_request.py L590–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L590-L600) `PaymentRequest.get_message`; [background_jobs.py L124–141](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L124-L141) `enqueue`; [background_jobs.py L200–202](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L200-L202) `enqueue`; [__init__.py L129–136](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/email/__init__.py#L129-L136) `sendmail`; [__init__.py L278–283](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/email/__init__.py#L278-L283) `sendmail`

**Tests cited** `TestPaymentRequest.test_resend_payment_email_uses_saved_values`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 3 (after the re-read): faithful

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
- With exactly one reference row the request is linked without splitting, even when the row amount exceeds the request outstanding.
- A negative row amount is always at or below a positive outstanding amount, so it is linked and increases the remaining amount.
- Rows after the outstanding amount is used up keep no request link.

**Formula**

Unlinked remainder = round(original allocation − outstanding).

**Evidence** [payment_request.py L644–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L644-L698) `PaymentRequest._allocate_payment_request_to_pe_references`

**Tests cited** `TestPaymentRequest.test_single_payment_with_payment_term_for_same_currency`, `TestPaymentRequest.test_single_payment_with_payment_term_for_multi_currency`

**Audit** round 3 (after the re-read): faithful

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

**Edge cases**

- A staff user who sends `order_type` Shopping Cart is not treated as a portal user, but the cart rules for billing, muting, older requests and redirect still apply to the call.

**Evidence** [payment_request.py L702–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L702-L723) `make_payment_request`; [payment_request.py L701–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L701-L702) `<module>`; [payment_request.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L26-L33) `<module>`

**Tests cited** `TestPaymentRequest.test_portal_customer_payment_permissions`, `TestPaymentRequest.test_payment_request_reference_doctype_must_be_allowed`, `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`, `TestPaymentRequest.test_portal_customer_payment_permissions`, `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`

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

**Edge cases**

- Payment entries are found through any reference row carrying the source name, and cancelled payments do not count.
- Requests made without selected schedules are not blocked by this guard.

**Evidence** [payment_request.py L724–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L724-L743) `make_payment_request`; [payment_request.py L1037–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1037-L1052) `get_existing_payment_entry`

**Tests cited** `TestPaymentRequest.test_schedule_pr_not_allowed_if_payment_entry_exists`, `TestPaymentRequest.test_schedule_pr_not_allowed_if_payment_entry_exists`

---

<a id="e-acc-pay-195"></a>

### E-ACC-PAY-195 · Prior schedule claims

`validation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

For selected schedules, join requests by source name alone to their references. Include only document status below 2 and Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid. Collect the selected term, due date, amount and first matching request for each overlapping schedule ID, then reject the overlaps together. Otherwise map the selections. The query has no explicit ordering or limit. Use the first matching parent returned per selected row and retain selection order in the rejection.

**Conditions**

- The caller supplied schedules. Compare their names with the joined schedule IDs regardless of source type.

**Refused when**

- Refuse overlaps listing each duplicated term, due date, payment amount and first matching request.

**Edge cases**

- A conflict reported against several requests names whichever matching request the query returned first.

**Evidence** [payment_request.py L745–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L745-L776) `make_payment_request`; [payment_request.py L1508–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1508-L1530) `get_existing_payment_references`; [payment_request.py L1006–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1006-L1022) `set_payment_references`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-196"></a>

### E-ACC-PAY-196 · Initial request total

`calculation` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

With selected schedules and no payment entry for the source name, the initial requested total is the plain sum of the `payment_amount` values sent by the caller; they are not re-read from the source schedule. The existence of a payment is queried a second time for this decision, so a payment that appears after the first guard keeps the selected rows but switches the total to the source availability ([E-ACC-PAY-209](/kb/rules/e-acc-pay-2/#e-acc-pay-209), [E-ACC-PAY-210](/kb/rules/e-acc-pay-2/#e-acc-pay-210), using the gateway `payment_account`). Without selections the source availability is used. A zero total is refused as already paid. For a Sales Order with `loyalty_points` supplied, the redemption value is then subtracted ([E-ACC-PAY-204](/kb/rules/e-acc-pay-2/#e-acc-pay-204)).

**Conditions**

- For selected schedules without payment sum their payment amounts, otherwise use source availability for the gateway ledger.
- For a sales order with loyalty points subtract the value of the integer points and fetch existing request outstanding.

**Steps**

1. For selected schedules without payment sum their payment amounts, otherwise use source availability for the gateway ledger.
2. Stop on a false total reporting prior payment.
3. For a sales order with loyalty points subtract the value of the integer points and fetch existing request outstanding.

**Refused when**

- A zero initial total is refused with a message that a payment entry already exists.

**Edge cases**

- The redemption value is bounded by the order total, not by the remaining availability, so the result can become negative.
- The sum is not rounded.

**Formula**

Initial total = sum of selected payment amounts, or source availability; minus loyalty redemption value.

**Evidence** [payment_request.py L778–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L778-L790) `make_payment_request`; [payment_request.py L743–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L743-L743) `make_payment_request`; [payment_request.py L1037–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1037-L1052) `get_existing_payment_entry`

**Tests cited** `TestPaymentRequest.test_payment_request_grand_total_from_selected_schedules`, `TestPaymentRequest.test_loyalty_points_in_payment_request`, `TestPaymentRequest.test_payment_request_grand_total_from_selected_schedules`, `TestPaymentRequest.test_loyalty_points_in_payment_request`

---

<a id="e-acc-pay-197"></a>

### E-ACC-PAY-197 · Prior request deduction

`calculation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

The system reads the outstanding total of all submitted requests on the source ([E-ACC-PAY-212](/kb/rules/e-acc-pay-2/#e-acc-pay-212)). When it is not zero and the call is a cart call, it reads the total again for requests in status Initiated, Partially Paid, Payment Ordered or Paid only. If that subset is not zero, the whole first total, not just the subset, is subtracted from the new amount; otherwise the older Draft and Requested requests are cancelled ([E-ACC-PAY-211](/kb/rules/e-acc-pay-2/#e-acc-pay-211)) and nothing is subtracted. Outside carts the first total is subtracted only when no schedules were selected. A subtraction that leaves exactly zero is refused.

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

- A residual of exactly zero is refused with a message that a payment request already exists.

**Edge cases**

- A negative residual is not refused here and no rounding is applied before the zero test.
- Submitted requests in other statuses, such as Failed, count in the first total.

**Formula**

Residual = initial amount − existing outstanding.

**Evidence** [payment_request.py L792–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L792-L796) `make_payment_request.validate_and_calculate_grand_total`; [payment_request.py L798–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L798-L811) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`, `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-198"></a>

### E-ACC-PAY-198 · Reuse staff draft

`state` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

A non-portal call looks up one draft request with the same reference type and name, without filtering by party, amount or direction and without an ordering. If one is found it is reused: its other fields are left alone, and only when schedules were selected are the new references merged into it ([E-ACC-PAY-206](/kb/rules/e-acc-pay-2/#e-acc-pay-206)) and the draft saved. The computed total is otherwise discarded. A requested submission (`submit_doc`) is ignored for a reused draft.

**Conditions**

- Only nonportal creation looks up a draft by exact reference type and name.
- If found use that draft and merge and save selected references if supplied.

**Steps**

1. Only nonportal creation looks up a draft by exact reference type and name.
2. If found use that draft and merge and save selected references if supplied.
3. The new-document insert and submission block belongs to the other branch.

**Edge cases**

- The amount guards earlier in the call still apply although their result is not stored on the reused draft.
- Selecting a schedule that the draft already holds is refused before reuse, because draft requests count as existing claims ([E-ACC-PAY-195](/kb/rules/e-acc-pay-2/#e-acc-pay-195)).
- For a cart call by a staff user a reused draft still gets a redirect to a payment link.

**Evidence** [payment_request.py L813–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L813-L824) `make_payment_request`; [payment_request.py L908–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L908-L915) `make_payment_request`; [payment_request.py L917–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L917-L921) `make_payment_request`; [payment_request.py L1525–1528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1525-L1528) `get_existing_payment_references`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`, `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

---

<a id="e-acc-pay-199"></a>

### E-ACC-PAY-199 · New request identity

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

For a new request, a truthy `party_type` from the caller is kept, else it is Supplier when the loaded source is a Purchase Order or Purchase Invoice and Customer otherwise. The party is always read from the matching field of the source document; a `party` or `party_name` sent by the caller is ignored. A bank account is looked up only when the caller supplied `party_type`, choosing the enabled default account of that party with no company filter. A truthy `payment_request_type` is kept, else it is Outward when the `dt` argument is a purchase order or invoice and Inward otherwise. The party currency is the source `party_account_currency`, else the currency of the party ledger in the source company, found with `find_party_account` for portal calls and `get_party_account` otherwise.

**Conditions**

- Default party type to Supplier for purchase orders and invoices or Customer otherwise.
- Read the normalized party field and fetch its bank only for an explicitly supplied party type.
- Prefer source party currency then account currency using `find_party_account` for portal and `get_party_account` otherwise.

**Steps**

1. Default party type to Supplier for purchase orders and invoices or Customer otherwise.
2. Read the normalized party field and fetch its bank only for an explicitly supplied party type.
3. Default purchase direction to Outward and others to Inward.
4. Prefer source party currency then account currency using `find_party_account` for portal and `get_party_account` otherwise.

**Edge cases**

- Direction is derived from the `dt` argument while the party type is derived from the loaded document, so a caller that supplies its own source document can get inconsistent values.
- Without a supplied party type the bank account is set to an empty value.

**Evidence** [payment_request.py L825–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L825-L845) `make_payment_request`; [bank_account.py L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L114-L119) `get_party_bank_account`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [payment_request.py L846–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L846-L867) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_payment_request_party_follows_reference`, `TestPaymentRequest.test_payment_request_party_follows_reference`

---

<a id="e-acc-pay-200"></a>

### E-ACC-PAY-200 · Request metadata

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_request` · applies to Payment Request · confidence high

A new request takes the gateway account, gateway, payment ledger and channel from the chosen gateway record; the direction; the source currency and party currency; the computed total (before any schedule merge, without rounding); the payment mode; the party identity, bank account and party name from the source; and the source type, name and company. The recipient is `recipient_id`, else the source owner. The subject names the `dn` argument, even if a supplied source document has a different name. The message is the gateway message, else the fallback of [E-ACC-PAY-220](/kb/rules/e-acc-pay-2/#e-acc-pay-220). It also takes a phone number or blank, a subscription flag set when the source has subscription plans, those plans with their quantities, the source cost center and project, and every enabled accounting dimension.

**Conditions**

- No staff draft was reused. Selections trigger total replacement. Plans require a subscription link and matching plan children.

**Edge cases**

- Selected schedules replace the computed total by the sum of their amounts ([E-ACC-PAY-206](/kb/rules/e-acc-pay-2/#e-acc-pay-206)).

**Evidence** [payment_request.py L846–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L846-L906) `make_payment_request`; [payment_request.py L1346–1362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1346-L1362) `get_subscription_plans`; [accounting_dimension.py L301–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L311) `get_accounting_dimensions`

**Tests cited** `TestPaymentRequest.test_payment_request_linkings`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

A newly built request is marked with the portal flag. When Accounts Settings `create_pr_in_draft_status` is on, it is inserted ignoring permissions. When submission is requested, an unsaved record is first inserted ignoring permissions and then submitted, bypassing permissions only for portal users. For any cart call the transaction is committed (except in tests) and the response is set to redirect to a payment link generated by a new gateway call. The document is returned when `return_doc` is set, else its dictionary form.

**Conditions**

- The insert and submit steps apply only when no staff draft was reused.
- The redirect applies when `order_type` is Shopping Cart.

**Steps**

1. For new records set portal flag and insert ignoring permissions when `create_pr_in_draft_status` is active.
2. If submission requested insert unsaved records ignoring permissions then submit with permission bypass only for portal users.
3. For carts commit outside tests and set redirect to a freshly generated URL.
4. Return the document on request or its dictionary otherwise.

**Settings**

- Accounts Settings `create_pr_in_draft_status`, on by default, decides whether a new request is saved immediately.

**Refused when**

- A non-portal user who lacks permission to submit is refused when submission is requested.

**Edge cases**

- With the setting off and no submission requested, the request is returned unsaved.
- The cart link is generated even for a request that was not submitted, and again for one whose link was already set at submission.

**Evidence** [payment_request.py L908–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L908-L926) `make_payment_request`; [accounts_settings.json L502–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L502-L507) `<module>`; [payment_request.py L813–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L813-L816) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`, `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`

---

<a id="e-acc-pay-203"></a>

### E-ACC-PAY-203 · Portal source isolation

`permission` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

For a portal cart payment, all caller arguments except the source type, source name and `submit_doc` are discarded, so amounts, schedules, loyalty points and recipient cannot be chosen by the portal user. The source must be a Sales Order or Sales Invoice with a text name, must exist, must be submitted and must be readable by the user through the website rule. The rebuilt call is marked as Shopping Cart and carries the loaded document. The website rule requires the Customer or Supplier role and a record matching the parties the user is a portal user for. The portal order page offers the pay button only when the payments application is installed, the source is submitted, the user has website read access (or may create payment requests and read the document) and the available amount is above zero.

**Conditions**

- Deny a source unless submitted and website-readable by the current user.
- Rebuild arguments from verified source, cart mode and supplied submission choice only.

**Steps**

1. Deny types other than Sales Order and Sales Invoice or a nonstring name.
2. Deny nonexistent sources.
3. Deny a source unless submitted and website-readable by the current user.
4. Rebuild arguments from verified source, cart mode and supplied submission choice only.

**Refused when**

- A source type other than Sales Order or Sales Invoice, or a name that is not text, is refused as not permitted.
- A source that does not exist is refused as not permitted.
- A source that is not submitted or not readable on the website is refused as not permitted.

**Evidence** [payment_request.py L929–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L929-L943) `get_portal_payment_args`; [payment_request.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L36-L36) `<module>`; [payment_request.py L705–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L705-L712) `make_payment_request`; [payment_request.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L36-L36) `<module>`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [order.py L94–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L94-L107) `get_payment_details`

**Tests cited** `TestPaymentRequest.test_portal_customer_payment_permissions`, `TestPaymentRequest.test_portal_customer_payment_permissions`

---

<a id="e-acc-pay-204"></a>

### E-ACC-PAY-204 · Loyalty authorization

`validation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

A truthy `loyalty_points` value on a Sales Order request is converted to an integer (decimals are truncated and unreadable text becomes zero). Redemption is allowed only for a Shopping Cart order by a user with write permission on the order. The points are valued and recorded on the order ([E-ACC-PAY-505](/kb/rules/e-acc-pay-5/#e-acc-pay-505)), checked against points reserved by other cart orders ([E-ACC-PAY-205](/kb/rules/e-acc-pay-2/#e-acc-pay-205)), the order row is written directly to the database, and the value is returned to be subtracted from the requested amount.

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

- Redemption on an order that is not a Shopping Cart order is refused.
- A user without write permission on the order is refused.
- If no redemption value results (no loyalty program, or zero points after conversion) the customer is reported as not enrolled.

**Edge cases**

- The order write happens before the existing-request checks and runs no validation or events on the order.

**Evidence** [payment_request.py L946–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L946-L959) `apply_loyalty_points`; [loyalty_program.py L189–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L189-L189) `validate_loyalty_points`; [payment_request.py L787–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L787-L788) `make_payment_request`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestPaymentRequest.test_loyalty_points_in_payment_request`, `TestPaymentRequest.test_loyalty_points_in_payment_request`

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

**Tests cited** `TestPaymentRequest.test_loyalty_points_in_payment_request`, `TestPaymentRequest.test_loyalty_points_in_payment_request`

---

<a id="e-acc-pay-206"></a>

### E-ACC-PAY-206 · Merge schedules

`calculation` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

When selected schedules are applied to a request, its existing reference rows are kept and incoming rows are appended unless their schedule id was among the non-empty ids of the existing rows. The requested total is then replaced by the sum of the amounts of all resulting rows, overriding any amount already reduced for loyalty points or existing requests. This happens both for a reused staff draft, which is then saved, and for a new request.

**Conditions**

- Replace grand total with the numeric sum over the merged table.

**Steps**

1. Append incoming references whose schedule was absent from the original nonempty ID set.
2. Incoming duplicates are not removed against each other here.
3. Replace grand total with the numeric sum over the merged table.

**Refused when**

- A zero residual on subtraction of existing outstanding blocks the request as already requested.

**Edge cases**

- Incoming rows are not compared with each other, so a repeated incoming schedule is added twice and is caught only by document validation.
- No rounding is applied to the sum.

**Formula**

Grand total = sum of merged row amounts.

**Evidence** [payment_request.py L997–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L997-L1003) `apply_payment_references`; [payment_request.py L818–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L818-L823) `make_payment_request`; [payment_request.py L883–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L883-L884) `make_payment_request`; [payment_request.py L787–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L787-L811) `make_payment_request`

**Tests cited** `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`, `TestPaymentRequest.test_draft_pr_reuse_merges_payment_references`

**Audit** round 3 (after the re-read): faithful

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

**Edge cases**

- When the schedule rows add up to less than the document total the allowance is negative; there is no floor at zero.

**Formula**

Allowance = round(minimum of excess and row count × 0.5 ÷ 10 raised to precision).

**Evidence** [payment_request.py L1025–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1025-L1034) `get_payment_schedule_rounding_difference`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_for_last_term_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_payment_request_for_all_terms_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_rounding_difference_does_not_allow_requesting_more`, `TestPaymentRequest.test_schedule_payment_request_for_last_term_of_rounded_up_schedule`, `TestPaymentRequest.test_schedule_rounding_difference_does_not_allow_requesting_more`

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

**Edge cases**

- The positivity test is made before rounding, so a tiny positive balance can round to zero.
- A source of any other type that is not handled yields zero.

**Formula**

Available = round(preferred total − converted advance) for positive balances.

**Evidence** [payment_request.py L1055–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1055-L1066) `get_amount`; [payment_request.py L1099–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1099-L1099) `get_amount`

**Tests cited** `TestPaymentRequest.test_multiple_payment_entries_against_sales_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-210"></a>

### E-ACC-PAY-210 · Invoice and fee availability

`calculation` · trigger `called-by:PaymentRequest.set_payment_references_within_requestable_amount,PaymentRequest.validate_payment_request_amount,make_payment_request` · applies to Payment Request · confidence high

For a Sales Invoice that is a point-of-sale invoice and has payment rows of type Phone on the given payment ledger, the available amount is the sum of those row amounts, with no currency conversion. Otherwise, for Sales Invoice and Purchase Invoice it is `outstanding_amount`, divided by the `conversion_rate` when the party currency differs from the invoice currency. For POS Invoice it is the amount of the first Phone row on the payment ledger, or zero. For Fees it is `outstanding_amount`. A positive result is rounded to the system currency precision; anything else returns zero.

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

**Edge cases**

- A POS Invoice without a matching Phone row has nothing available.
- A credit balance returns zero.

**Formula**

Available = currency-rounded positive amount or zero.

**Evidence** [payment_request.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1067-L1099) `get_amount`

**Tests cited** `TestPaymentRequest.test_payment_channels`, `TestPaymentRequest.test_payment_entry_against_purchase_invoice`, `TestPaymentRequest.test_schedule_payment_request_counts_credit_note`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-211"></a>

### E-ACC-PAY-211 · Retire old requests

`state` · trigger `called-by:make_payment_request (cart branch)` · applies to Payment Request · confidence high

Retiring old requests selects submitted requests of the exact source type and name in status Draft or Requested. Before any cancellation, if any of them has an Integration Request that is Authorized or Completed, the whole operation is refused. Otherwise each request is cancelled through its normal cancellation, which records status Cancelled and refreshes the advance status, and each of its Queued Integration Requests is set to Cancelled by a direct write. Permission checks are bypassed only when the caller asks for it, which the request builder does for portal calls.

**Conditions**

- If any linked Integration Request is Authorized or Completed, refuse and report prior processing.
- Otherwise cancel each with the provided permission bypass defaulting false and set each linked Queued integration to Cancelled.

**Steps**

1. Select submitted Draft or Requested records for exact source type and name.
2. If any linked Integration Request is Authorized or Completed, refuse and report prior processing.
3. Otherwise cancel each with the provided permission bypass defaulting false and set each linked Queued integration to Cancelled.
4. Empty inputs produce no integration matches.

**Refused when**

- If any selected request already has an Authorized or Completed integration, the call is refused because another payment request has been processed.

**Edge cases**

- A staff user without cancel permission on Payment Request is refused by the framework when an older request has to be cancelled.
- No matching request means nothing happens.

**Evidence** [payment_request.py L1102–1114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1102-L1114) `get_irequest_status`; [payment_request.py L1117–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1117-L1139) `cancel_old_payment_requests`; [payment_request.py L1477–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1477-L1488) `get_irequests_of_payment_request`; [payment_request.py L798–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L798-L809) `make_payment_request`; [payment_request.py L391–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L391-L394) `PaymentRequest.on_cancel`

**Tests cited** `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`, `TestPaymentRequest.test_make_payment_request_checks_submit_and_cancel_permission`

---

<a id="e-acc-pay-212"></a>

### E-ACC-PAY-212 · Committed request balance

`calculation` · trigger `called-by:PaymentRequest.set_payment_references_within_requestable_amount,PaymentRequest.validate_payment_request_amount,make_payment_request` · applies to Payment Request · confidence high

Sum submitted outstanding for matching reference type and name restricted to supplied statuses if nonempty. Treat no amount as zero and divide by reference conversion rate when reference and party currencies differ. Conversion uses no precision argument or protection against zero rate.

**Conditions**

- Sum submitted outstanding for matching reference type and name restricted to supplied statuses if nonempty.
- Treat no amount as zero and divide by reference conversion rate when reference and party currencies differ.

**Edge cases**

- The status list is applied only when not empty; without it every submitted request counts, including Paid and Failed ones.
- Outstanding amounts are stored in party currency, so the division converts them to the transaction currency using the current rate of the source document.

**Formula**

Existing amount = summed outstanding in transaction currency.

**Evidence** [payment_request.py L1142–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1142-L1166) `get_existing_payment_request_amount`

**Tests cited** `TestPaymentRequest.test_schedule_payment_request_counts_existing_payment_requests`

---

<a id="e-acc-pay-213"></a>

### E-ACC-PAY-213 · Gateway choice

`defaulting` · trigger `called-by:make_payment_request` · applies to Payment Request · confidence high

The gateway record for a new request is found with the filter given in `payment_gateway_account`; the company default (`is_default` for that company) is used only when that key is absent. The name, gateway, payment ledger, channel and message are read. When nothing is found, construction continues with no gateway data.

**Conditions**

- Use supplied gateway account filter, defaulting only when absent to the company default.

**Edge cases**

- A key that is present with an empty value is used as given and does not fall back to the default.
- The point-of-sale caller always passes the key, even when no gateway account matched the payment ledger.

**Evidence** [payment_request.py L1169–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1169-L1174) `get_gateway_details`; [payment_request.py L1177–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1177-L1183) `get_payment_gateway_account`; [payment_request.py L725–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L725-L728) `make_payment_request`; [pos_invoice.py L867–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L867-L886) `POSInvoice.get_new_payment_request`

---

<a id="e-acc-pay-214"></a>

### E-ACC-PAY-214 · Permitted prints

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_print_format_list` · applies to Payment Request · confidence high

The print format choices for a request are returned under the key `print_format`: the word Standard first, followed by the names of the print formats for the source type that the user may list. The request form loads them when it opens.

**Edge cases**

- A portal user or guest without permission to list print formats is refused by the framework.

**Evidence** [payment_request.py L1187–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1187-L1192) `get_print_format_list`; [payment_request.js L35–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L35-L45) `<module>`

**Tests cited** `TestPaymentRequest.test_print_format_list_follows_print_format_permissions`, `TestPaymentRequest.test_print_format_list_follows_print_format_permissions`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-215"></a>

### E-ACC-PAY-215 · Draft entry API

`permission` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.make_payment_entry` · applies to Payment Request · confidence high

The draft-entry endpoint loads the named request, checks read permission on it and returns the unsaved payment entry built by [E-ACC-PAY-185](/kb/rules/e-acc-pay-2/#e-acc-pay-185) as a dictionary. It does not check the document status, business status, direction or remaining outstanding of the request; only the form button restricts it to Outward requests in status Initiated or Partially Paid.

**Conditions**

- Deny generation without request read permission.

**Refused when**

- A caller without read permission on the request is refused.

**Edge cases**

- A draft, cancelled or Paid request can still be used to build an entry through a direct call.

**Evidence** [payment_request.py L1196–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1196-L1199) `make_payment_entry`; [payment_request.js L75–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L75-L99) `<module>`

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

**Edge cases**

- The source totals are read at the time of the call, not when the request was made.
- A source with a zero total, or one that cannot be found, leaves the request total unconverted and unrounded.

**Formula**

Principal = round(request total ÷ source total × base total).

**Evidence** [payment_request.py L1202–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1202-L1233) `get_requested_amount_in_party_account_currency`

**Tests cited** `TestPaymentRequest.test_requested_amount_currency_based_precision`, `TestPaymentRequest.test_payment_request_preserves_requested_amount_after_exchange_rate_change`

---

<a id="e-acc-pay-217"></a>

### E-ACC-PAY-217 · Apply payment rows

`calculation` · trigger `called-by:PaymentEntry.on_submit and on_cancel (update_payment_requests), update_payment_requests_from_journal_entry (journal entries made from a payment order), unreconcile and unlinking of advance payment references` · applies to Payment Request · confidence high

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

**Edge cases**

- The update does not check the request document status or current business status, so it rewrites the status of whatever request a row names.
- On unlinking, rows that were transferred to another reference are left out of the reversal.

**Porting notes**

- Balances are read without a row lock and written in one bulk update, so concurrent payments against one request can overwrite each other. The bulk update runs no document events and does not refresh the advance status of the source.

**Formula**

New outstanding = round(previous outstanding ± allocation).

**Evidence** [payment_request.py L1236–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1236-L1286) `update_payment_requests_as_per_pe_references`; [payment_entry.py L366–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L366-L390) `PaymentEntry.on_cancel`; [payment_entry.py L392–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L392-L397) `PaymentEntry.update_payment_requests`; [payment_order.py L336–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L336-L345) `update_payment_requests_from_journal_entry`; [utils.py L1217–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1217-L1224) `<module>`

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

A submitted or other payment request can be mapped into a Payment Order. The order gets `payment_order_type` Payment Request, keeps its own company when an existing order is supplied (else takes the request company), and gains one reference row with the source type and name, the request outstanding amount, the party as supplier, the request name, payment mode, bank account and ledger. The server does not check the request status; the order form offers only submitted requests in status Initiated for the chosen company and bank.

**Conditions**

- The user may create the target Payment Order and read the request (checks made by the framework mapping routine).

**Refused when**

- A user who cannot create a Payment Order or read the request is refused.

**Evidence** [payment_request.py L1366–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1366-L1401) `make_payment_order`; [payment_request.py L1369–1385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1369-L1385) `make_payment_order.set_missing_values`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [payment_order.js L98–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.js#L98-L115) `<module>`

**Tests cited** `TestPaymentOrder.test_payment_order_keeps_payment_request_status`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-223"></a>

### E-ACC-PAY-223 · Integration replay guard

`validation` · trigger `validate` · applies to Integration Request, Payment Request · confidence high

When Integration Request validation references a Payment Request whose saved status is Paid, reject repeated collection and identify the request. Otherwise do nothing.

**Conditions**

- When Integration Request validation references a Payment Request whose saved status is Paid, reject repeated collection and identify the request.
- Otherwise do nothing.
- The check is wired to the validate event of Integration Request, so it runs on every validated save of such a record.

**Refused when**

- Saving an Integration Request that references a Paid Payment Request is refused as a second payment.

**Edge cases**

- The check also blocks later validated saves of an older integration record once the request is Paid.
- Direct database status writes, such as the cancellation of queued records, do not run it.

**Evidence** [payment_request.py L1404–1414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1404-L1414) `validate_payment`; [hooks.py L510–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L510-L512) `<module>`

---

<a id="e-acc-pay-224"></a>

### E-ACC-PAY-224 · Bank search

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_bank_account_query` · applies to Payment Request · confidence high

The bank account lookup for a request returns nothing unless a company, or both a party type and a party, are given. It searches enabled Bank Accounts that the user is permitted to see and that are either company accounts of the given company or non-company accounts of the given party. The text is matched with wildcards on both sides against the search field; percent and underscore characters typed by the user stay active wildcards. Rows are ordered by name, paged by offset and page size, and return name, bank and ledger account. Without a company the ownership condition also admits an account with an empty name, which normally matches nothing.

**Conditions**

- Without company or complete party return no results.
- Match the supplied field by substring, order by name and return name, bank and account with offset and page size.

**Steps**

1. Without company or complete party return no results.
2. Search enabled visible accounts owned either by the company as company accounts or by the exact party as noncompany accounts.
3. Match the supplied field by substring, order by name and return name, bank and account with offset and page size.

**Edge cases**

- The framework wrapper sanitises the search field name, converts offset and page size to integers and returns nothing for an unknown document type.

**Evidence** [payment_request.py L1419–1446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1419-L1446) `get_bank_account_query`; [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `validate_and_sanitize_search_inputs`; [payment_request.py L1417–1419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1417-L1419) `<module>`

---

<a id="e-acc-pay-225"></a>

### E-ACC-PAY-225 · Open request search

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_open_payment_requests_query` · applies to Payment Request · confidence high

Require source type and name or return nothing. Apply caller filters and optional name substring through permission-aware listing sorted by transaction date then creation ascending. Return name and labeled total and outstanding. No status restriction or pagination parameters are added here. Text replaces any caller name filter. The supplied search field, offset and page length are unused and a missing source key returns an empty list.

**Conditions**

- Require source type and name or return nothing.
- The Payment Entry form supplies filters for the row reference, the company, status other than Paid, outstanding above zero and submitted documents only.

**Steps**

1. Require source type and name or return nothing.
2. Apply caller filters and optional name substring through permission-aware listing sorted by transaction date then creation ascending.
3. Return name and labeled total and outstanding.
4. No status restriction or pagination parameters are added here.

**Edge cases**

- A direct caller that sends only the reference gets requests of every status, including drafts and cancelled ones.
- The two amounts in the labels are shown without currency formatting.

**Evidence** [payment_request.py L1450–1474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1450-L1474) `get_open_payment_requests_query`; [payment_entry.js L202–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L202-L215) `<module>`

---

<a id="e-acc-pay-226"></a>

### E-ACC-PAY-226 · Available schedules

`integration` · trigger `api:erpnext.accounts.doctype.payment_request.payment_request.get_available_payment_schedules` · applies to Payment Request · confidence high

Deny access without document permission. Return no rows for missing or empty schedules or existing payment. Otherwise preserve source order and exclude already referenced nonempty schedule names.

**Conditions**

- Deny access without document permission.
- Otherwise preserve source order and exclude already referenced nonempty schedule names.
- The caller needs read permission on the source document.

**Steps**

1. Deny access without document permission.
2. Return no rows for missing or empty schedules or existing payment.
3. Otherwise preserve source order and exclude already referenced nonempty schedule names.

**Refused when**

- A caller without read permission on the source is refused.

**Edge cases**

- Claimed schedules and existing payments are matched by the source name only.

**Evidence** [payment_request.py L1492–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1492-L1505) `get_available_payment_schedules`

**Tests cited** `TestPaymentRequest.test_schedule_pr_not_allowed_if_payment_entry_exists`

---

<a id="e-acc-pay-227"></a>

### E-ACC-PAY-227 · Existing schedule query

`integration` · trigger `called-by:get_available_payment_schedules,make_payment_request` · applies to Payment Request · confidence high

Existing schedule claims are found by joining payment reference rows to their requests where the request has the given source name, whatever the source type, is not cancelled (document status below two) and has status Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid. Each result carries the term, due date, amount, schedule id and request name. No ordering or limit is applied.

**Conditions**

- Join requests by parent for the same source name without type, below cancelled document status and in Draft, Requested, Initiated, Partially Paid, Payment Ordered or Paid.

**Edge cases**

- Draft requests claim their schedules; Failed and Cancelled requests do not.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-230"></a>

### E-ACC-PAY-230 · Subscription toggle

`defaulting` · trigger `client` · applies to Payment Request · confidence high

On subscription flag changes require the gateway account and subscription plans only while enabled. With both reference fields present and the flag on, clear plans after a successful fetch and populate the returned plan and quantity pairs, including an empty result. Disabling the flag or receiving an error leaves the existing plan rows intact. The mandatory link is `payment_gateway_account`. On success refresh the plan grid even if the response supplies no rows.

**Conditions**

- A subscription flag change toggles both required fields. Fetch only with the flag and both source keys, replacing rows only on success.

**Evidence** [payment_request.js L102–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L102-L129) `<module>`

**Audit** round 1 (before the re-read): inaccurate, then corrected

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

**Open questions**

- No button, field or other script in this repository was found to fire the `calculate_total_amount_by_selected_rows` form event, so the handler may only be reachable from customisations.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-233"></a>

### E-ACC-PAY-233 · Party side

`defaulting` · trigger `called-by:PaymentEntry.__init__,PaymentEntry.validate,PaymentEntry.build_gl_map,update_reference_in_payment_entry,get_payment_entry` · applies to Payment Entry · confidence high

The party side of a payment is derived from its direction. The helper first resets the party account field, party account and party account currency to empty, then for Receive binds them to `paid_from` and for Pay to `paid_to`, with the matching account currency; other payment types keep the empty values. Construction of an already stored payment runs it at once, a new unsaved one does not. Validation, draft generation and reconciliation run it again, and ledger building runs it for Receive or Pay when the field is not yet set. The values are a snapshot: a later change to `paid_from` or `paid_to` in the same run does not refresh them.

**Conditions**

- On construction it runs only for documents that are not new.

**Evidence** [payment_entry.py L158–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L158-L161) `PaymentEntry.__init__`; [payment_entry.py L163–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L163-L176) `PaymentEntry.setup_party_account_field`; [payment_entry.py L1506–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1508) `PaymentEntry.build_gl_map`; [payment_entry.py L3333–3335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3333-L3335) `get_payment_entry`; [utils.py L794–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L794-L796) `update_reference_in_payment_entry`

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
