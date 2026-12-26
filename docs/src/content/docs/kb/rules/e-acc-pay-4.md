---
title: "E-ACC-PAY: rules 363 to 484"
description: "Rule catalogue for Payments, reconciliation, payment requests and terms, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Payments, reconciliation, payment requests and terms](/kb/accounting/e-acc-pay/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pay-363"></a>

### E-ACC-PAY-363 · Account details

`permission` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_account_details, client, called-by:PaymentEntry.set_missing_values` · applies to Payment Entry · confidence high

Require Payment Entry permission or deny lookup. Reject an account absent from the visible listing scoped to Payment Entry and explain its restriction. Return account currency and cached type. Date and center do not alter the lookup. Return at most one visible account. Currency falls back to the account company default, with no result for an empty account. The server calls it while filling missing values of a Payment Entry, so a user without these rights cannot validate an entry whose account currency or type is still blank.

**Conditions**

- Require Payment Entry permission or deny lookup.
- Reject an account absent from the visible listing scoped to Payment Entry and explain its restriction.

**Steps**

1. Require Payment Entry permission or deny lookup.
2. Reject an account absent from the visible listing scoped to Payment Entry and explain its restriction.
3. Return account currency and cached type.
4. Date and center do not alter the lookup.

**Refused when**

- Require Payment Entry permission or deny lookup.
- Reject an account absent from the visible listing scoped to Payment Entry and explain its restriction.

**Evidence** [payment_entry.py L2992–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2992-L3008) `get_account_details`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [payment_entry.py L659–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L659-L667) `PaymentEntry.set_missing_values`

---

<a id="e-acc-pay-364"></a>

### E-ACC-PAY-364 · Company defaults

`permission` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_company_defaults, client` · applies to Payment Entry · confidence high

The company defaults lookup requires permission on the named company and refuses otherwise. It returns the cached `write_off_account`, `exchange_gain_loss_account` and `cost_center` of that company, as they are, with blanks when unset. The form uses it when the user books the difference as a write-off (see [E-ACC-PAY-431](/kb/rules/e-acc-pay-4/#e-acc-pay-431)).

**Refused when**

- Deny inaccessible company.

**Evidence** [payment_entry.py L3012–3015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3012-L3015) `get_company_defaults`

---

<a id="e-acc-pay-365"></a>

### E-ACC-PAY-365 · Booked journal rate

`calculation` · trigger `called-by:_get_outstanding_reference_documents,get_reference_details` · applies to Payment Entry · confidence high

Deny users without journal read access. Match rows by journal, party identity, currency and optional account with absent or advance reference type. Divide aggregate base net debit by aggregate account currency net debit, returning one on zero denominator. No status or company condition is added to the child query. A zero net returns one even for multiple offsetting rows.

**Conditions**

- Deny users without journal read access.
- Match rows by journal, party identity, currency and optional account with absent or advance reference type.

**Steps**

1. Deny users without journal read access.
2. Match rows by journal, party identity, currency and optional account with absent or advance reference type.
3. Divide aggregate base net debit by aggregate account currency net debit, returning one on zero denominator.

**Refused when**

- Deny users without journal read access.

**Formula**

Rate = sum of base debits less credits ÷ sum of account debits less credits.

**Evidence** [payment_entry.py L3018–3040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3018-L3040) `get_journal_entry_exchange_rate`

**Tests cited** `TestPaymentEntry.test_journal_payment_uses_booked_exchange_rate`, `TestPaymentEntry.test_journal_reference_rate_requires_read_permission`

---

<a id="e-acc-pay-366"></a>

### E-ACC-PAY-366 · Journal totals

`calculation` · trigger `called-by:get_reference_details` · applies to Payment Entry · confidence high

For a submitted Journal Entry reference, outstanding is the sum of `amount_in_account_currency` over Payment Ledger Entry rows with that journal as `against_voucher_no`, the given party type and party, and `delinked` equal to 0. The total is the same sum over rows with that journal as `voucher_no`. Neither query filters by company, party account or voucher type. When a query yields a row holding no sum, the value stays empty here and the caller converts it to zero (see [E-ACC-PAY-370](/kb/rules/e-acc-pay-4/#e-acc-pay-370)).

**Conditions**

- Delinked payment ledger rows are ignored.

**Steps**

1. Sum linked payment ledger account amounts for party type and party against the journal number for outstanding and separately from that number for total.
2. No voucher type filter applies.
3. A missing result list defaults to zero.

**Formula**

Outstanding = sum of amounts against the journal; Total = sum of amounts posted by the journal; both only where delinked = 0.

**Evidence** [payment_entry.py L3043–3072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3043-L3072) `get_outstanding_on_journal_entry`

**Tests cited** `TestPaymentReconciliation.test_payment_against_journal`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-367"></a>

### E-ACC-PAY-367 · Dunning and journal details

`integration` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_reference_details, client, called-by:PaymentEntry.set_missing_ref_details` · applies to Payment Entry · confidence high

Require read access to the named reference or deny access. Resolve company currency from document then company. Dunning uses its amount for both total and outstanding with rate one. Submitted journals use ledger balances and booked rate only if multi-currency, otherwise one.

**Conditions**

- Require read access to the named reference or deny access.
- Dunning uses its amount for both total and outstanding with rate one.
- Submitted journals use ledger balances and booked rate only if multi-currency, otherwise one.

**Steps**

1. Require read access to the named reference or deny access.
2. Resolve company currency from document then company.
3. Dunning uses its amount for both total and outstanding with rate one.
4. Submitted journals use ledger balances and booked rate only if multi-currency, otherwise one.

**Refused when**

- Require read access to the named reference or deny access.

**Evidence** [payment_entry.py L3076–3100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3100) `get_reference_details`

**Tests cited** `TestPaymentEntry.test_journal_payment_uses_booked_exchange_rate`

---

<a id="e-acc-pay-368"></a>

### E-ACC-PAY-368 · Reverse payment details

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_reference_details, client, called-by:PaymentEntry.set_missing_ref_details` · applies to Payment Entry · confidence high

Read referenced payment direction and registered party account type. Return source rate for Receive and target otherwise, defaulting a false rate to one. No status filter is applied. Total and outstanding remain unset until numeric conversion returns zero.

**Conditions**

- Return source rate for Receive and target otherwise, defaulting a false rate to one.

**Evidence** [payment_entry.py L3102–3118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3102-L3118) `get_reference_details`; [payment_entry.py L3079–3079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3079-L3079) `get_reference_details`; [payment_entry.py L3157–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3157-L3170) `get_reference_details`

**Tests cited** `TestPaymentReconciliation.test_foreign_currency_reverse_payment_entry_against_payment_entry_for_customer`, `TestPaymentReconciliation.test_foreign_currency_reverse_payment_entry_against_payment_entry_for_supplier`

---

<a id="e-acc-pay-369"></a>

### E-ACC-PAY-369 · Ordinary reference amounts

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_reference_details, client, called-by:PaymentEntry.set_missing_ref_details` · applies to Payment Entry · confidence high

For company-currency party prefer base rounded, rounded, base grand then grand total and rate one. Otherwise prefer rounded then grand and conversion rate or posting-date lookup. Sales and purchase invoices supply outstanding and debit or credit account directly. Others subtract advances from total, resolving order ledger from source customer or supplier.

**Conditions**

- Otherwise prefer rounded then grand and conversion rate or posting-date lookup.

**Steps**

1. For company-currency party prefer base rounded, rounded, base grand then grand total and rate one.
2. Otherwise prefer rounded then grand and conversion rate or posting-date lookup.
3. Sales and purchase invoices supply outstanding and debit or credit account directly.
4. Others subtract advances from total, resolving order ledger from source customer or supplier.

**Formula**

Noninvoice outstanding = numeric total − advance paid.

**Evidence** [payment_entry.py L3120–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3120-L3152) `get_reference_details`

**Tests cited** `TestPaymentEntry.test_reference_outstanding_amount_on_advance_pull`

---

<a id="e-acc-pay-370"></a>

### E-ACC-PAY-370 · Reference response

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_reference_details, client, called-by:PaymentEntry.set_missing_ref_details` · applies to Payment Entry · confidence high

For the remaining journal case look up rate at posting date. Return due date, numeric total, outstanding and rate, bill number and reversal account type and direction. Include account only when available. The remaining journal case is a Journal Entry whose `docstatus` is not 1: its total and outstanding come back as zero.

**Conditions**

- Include account only when available.

**Steps**

1. For the remaining journal case look up rate at posting date.
2. Return due date, numeric total, outstanding and rate, bill number and reversal account type and direction.
3. Include account only when available.

**Evidence** [payment_entry.py L3153–3170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3153-L3170) `get_reference_details`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-371"></a>

### E-ACC-PAY-371 · Creation checks

`permission` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

Deny generation without Payment Entry create permission. Deny inaccessible source documents. For Dunning with a settled successor reject generation and identify both documents. The test for a settled successor is described in [E-ACC-PAY-516](/kb/rules/e-acc-pay-5/#e-acc-pay-516). The source document check is the framework default permission check on that document.

**Conditions**

- Deny generation without Payment Entry create permission.
- For Dunning with a settled successor reject generation and identify both documents.

**Steps**

1. Deny generation without Payment Entry create permission.
2. Deny inaccessible source documents.
3. For Dunning with a settled successor reject generation and identify both documents.

**Refused when**

- Deny generation without Payment Entry create permission.
- Deny inaccessible source documents.
- For Dunning with a settled successor reject generation and identify both documents.

**Evidence** [payment_entry.py L3174–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3174-L3190) `get_payment_entry`

---

<a id="e-acc-pay-372"></a>

### E-ACC-PAY-372 · Order billing limit

`validation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

Reject sales or purchase orders whose billed percentage rounded to two places reaches or exceeds 100 plus Accounts Settings `over_billing_allowance` and explain the unbilled requirement. The nonnegative currency setting has no explicit schema default. The cached settings document converts nonnull numeric fields, including this allowance, to numbers. This comparison adds the allowance directly without a null fallback.

**Conditions**

- Reject sales or purchase orders whose billed percentage rounded to two places reaches or exceeds 100 plus Accounts Settings `over_billing_allowance` and explain the unbilled requirement.

**Settings**

- Accounts Settings `over_billing_allowance` increases the billed cutoff.

**Refused when**

- Reject sales or purchase orders whose billed percentage rounded to two places reaches or exceeds 100 plus Accounts Settings `over_billing_allowance` and explain the unbilled requirement.

**Evidence** [payment_entry.py L3192–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3192-L3194) `get_payment_entry`; [accounts_settings.json L224–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L224-L230) `<module>`; [document.py L4203–4215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4215) `get_cached_value`; [document.py L4223–4229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4223-L4229) `get_single_value`; [document.py L505–521](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L505-L521) `Document.load_from_db`; [document.py L3078–3091](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3078-L3091) `Document._fix_numeric_types`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-373"></a>

### E-ACC-PAY-373 · Creation inputs

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

Draft generation takes a caller-supplied party type and direction when given and otherwise derives them ([E-ACC-PAY-383](/kb/rules/e-acc-pay-4/#e-acc-pay-383), [E-ACC-PAY-385](/kb/rules/e-acc-pay-4/#e-acc-pay-385)). It then derives the party ledger and its currency, the total and outstanding amounts (a caller-supplied `party_amount` replaces both), and the bank or cash account ([E-ACC-PAY-382](/kb/rules/e-acc-pay-4/#e-acc-pay-382)). Only for a Customer or Supplier with no result it retries with the ledger of the party default bank account, when there is such a bank account. It calculates paid and received amounts (a caller-supplied `bank_amount` is used when currencies differ, [E-ACC-PAY-387](/kb/rules/e-acc-pay-4/#e-acc-pay-387)) and then applies early payment discounts using the supplied `reference_date`, or today when absent, and the bank ledger currency. An empty bank result does not stop generation (see [E-ACC-PAY-557](/kb/rules/e-acc-pay-5/#e-acc-pay-557)).

**Conditions**

- The create and source permission checks of [E-ACC-PAY-371](/kb/rules/e-acc-pay-4/#e-acc-pay-371) and the billing limit of [E-ACC-PAY-372](/kb/rules/e-acc-pay-4/#e-acc-pay-372) have passed.

**Evidence** [payment_entry.py L3196–3232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3196-L3232) `get_payment_entry`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [payment_entry.py L3627–3636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3627-L3636) `set_paid_amount_and_received_amount`

**Tests cited** `TestPaymentEntry.test_payment_creation_excludes_disabled_bank_default`, `TestPaymentEntry.test_payment_against_sales_order_usd_to_inr`

---

<a id="e-acc-pay-374"></a>

### E-ACC-PAY-374 · Payment draft header

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

Use today as posting date and copy company, center, mode, normalized party, contact and letterhead. Complete contact and check supplier block. Bind party to source for Receive or destination for Pay, bank otherwise, with currencies, fetched ledger types and computed amounts. Set bank account link to enabled default company account. This bank link lookup is independent of the ledger choice and does not filter by ledger. The contact person comes from the source document and its details are completed as in [E-ACC-PAY-521](/kb/rules/e-acc-pay-5/#e-acc-pay-521). Generation is refused for a Supplier party on payment hold ([E-ACC-PAY-400](/kb/rules/e-acc-pay-4/#e-acc-pay-400)).

**Conditions**

- Bind party to source for Receive or destination for Pay, bank otherwise, with currencies, fetched ledger types and computed amounts.

**Steps**

1. Use today as posting date and copy company, center, mode, normalized party, contact and letterhead.
2. Complete contact and check supplier block.
3. Bind party to source for Receive or destination for Pay, bank otherwise, with currencies, fetched ledger types and computed amounts.
4. Set bank account link to enabled default company account.

**Refused when**

- Refuse when the party is a Supplier whose payments are on hold, naming the supplier.

**Evidence** [payment_entry.py L3234–3262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3234-L3262) `get_payment_entry`; [accounts_controller.py L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L220) `AccountsController.ensure_supplier_is_not_blocked`; [accounts_controller.py L230–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L230-L231) `AccountsController.get_supplier_hold_scope`

**Tests cited** `TestPaymentEntry.test_payment_creation_excludes_disabled_bank_default`

---

<a id="e-acc-pay-375"></a>

### E-ACC-PAY-375 · Project and bank

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

For sales or purchase orders and invoices prefer header project then first nonempty item project. For Customer or Supplier set party bank link and populate bank data. Filling the bank data ([E-ACC-PAY-250](/kb/rules/e-acc-pay-3/#e-acc-pay-250)) acts only when a company default bank account was found: it needs read permission on that Bank Account, copies `bank` and `bank_account_no`, and writes the account ledger into `paid_from` for Pay or `paid_to` otherwise only if that side is still blank. Other party types get neither the party bank link nor this step. A missing header and item project leaves `project` blank.

**Refused when**

- Refuse when the user may not read the default company Bank Account.

**Evidence** [payment_entry.py L3264–3272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3264-L3272) `get_payment_entry`; [payment_entry.py L415–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L415-L427) `PaymentEntry.set_bank_account_data`; [bank_account.py L148–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L148-L152) `get_bank_account_details`

**Tests cited** `TestPaymentEntry.test_project_name_in_exchange_gain_loss_entry`

---

<a id="e-acc-pay-376"></a>

### E-ACC-PAY-376 · Reference choice

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

For a blocked purchase invoice warn with release date and skip reference creation. Otherwise for sales or purchase orders and invoices with template allocation enabled append schedule-based references. A purchase invoice is blocked when `on_hold` is set and `release_date` is empty or later than today. A blocked invoice still yields a draft, only without references. When the template flag is set and every term balance is zero, no reference row is added.

**Conditions**

- For a blocked purchase invoice warn with release date and skip reference creation.
- Otherwise for sales or purchase orders and invoices with template allocation enabled append schedule-based references.

**Settings**

- Payment Terms Template `allocate_payment_based_on_payment_terms` chooses schedule allocation.

**Evidence** [payment_entry.py L3274–3291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3274-L3291) `get_payment_entry`; [purchase_invoice.py L293–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L293-L294) `PurchaseInvoice.invoice_is_blocked`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_onhold_purchase_invoice`, `TestPaymentEntry.test_payment_entry_against_payment_terms`

---

<a id="e-acc-pay-377"></a>

### E-ACC-PAY-377 · Dunning and single rows

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

In the nonschedule branch for Dunning append each unpaid overdue sales invoice with term and due date and use its account outstanding for total, balance and allocation. For positive unpaid base dunning charges add a negative deduction on its income account and cost center linked to the dunning. Otherwise for ordinary documents append a single source row with bill number, due date, total and outstanding fully allocated.

**Conditions**

- In the nonschedule branch for Dunning append each unpaid overdue sales invoice with term and due date and use its account outstanding for total, balance and allocation.
- Otherwise for ordinary documents append a single source row with bill number, due date, total and outstanding fully allocated.

**Steps**

1. In the nonschedule branch for Dunning append each unpaid overdue sales invoice with term and due date and use its account outstanding for total, balance and allocation.
2. For positive unpaid base dunning charges add a negative deduction on its income account and cost center linked to the dunning.
3. Otherwise for ordinary documents append a single source row with bill number, due date, total and outstanding fully allocated.

**Evidence** [payment_entry.py L3292–3331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3292-L3331) `get_payment_entry`

---

<a id="e-acc-pay-378"></a>

### E-ACC-PAY-378 · Finish draft

`defaulting` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_payment_entry, client, called-by:PaymentRequest.create_payment_entry, bulk conversion job` · applies to Payment Entry · confidence high

Set party fields, defaults, reference details and enabled dimensions. With party account and bank, optionally split discounts under `book_tax_discount_loss` and add only a nonzero rounded residual, then set rates and amounts. Except for direct request creation allocate open requests at paid precision. Return the draft. Convert the discount at the source document conversion rate for a foreign party, defaulting an absent key to one. Round the balance after subtracting split losses at document grand total precision. [E-ACC-PAY-390](/kb/rules/e-acc-pay-4/#e-acc-pay-390) specifies accounts and sign. A missing dimension value is copied too. Rate and amount setup runs even when the discount is zero if both ledgers are available. A nonzero residual uses the round-off account when splitting, otherwise the discount default. Negate it for Pay and prefer payment center over company center. Before the dimensions are copied, the draft fills its missing values ([E-ACC-PAY-264](/kb/rules/e-acc-pay-3/#e-acc-pay-264), [E-ACC-PAY-265](/kb/rules/e-acc-pay-3/#e-acc-pay-265)) and refreshes each reference row that has a nonzero allocation ([E-ACC-PAY-266](/kb/rules/e-acc-pay-3/#e-acc-pay-266), [E-ACC-PAY-267](/kb/rules/e-acc-pay-3/#e-acc-pay-267)): the exchange rate is overwritten, other fields are filled only when blank, and rows with zero allocation are left as generated. Without both a party ledger and a bank result no discount deduction is added and exchange rates and totals are not computed here.

**Conditions**

- The draft receives defaults and enabled dimensions. A party ledger and bank are required for discount deductions and amount calculation. A truthy discount enables loss processing. Only direct request creation bypasses open request allocation.

**Settings**

- Accounts Settings `book_tax_discount_loss` defaults off. Enabling it splits income and tax and uses the round-off account for a residual.

**Refused when**

- If splitting and round-off ledger missing stop and request company setup.

**Evidence** [payment_entry.py L3333–3356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3333-L3356) `get_payment_entry`; [payment_entry.py L3526–3535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3526-L3535) `update_accounting_dimensions`; [payment_entry.py L3183–3183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3183-L3183) `get_payment_entry`; [payment_entry.py L3709–3743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3709-L3743) `set_pending_discount_loss`; [payment_entry.py L3746–3755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3746-L3755) `split_early_payment_discount_loss`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [accounts_settings.json L391–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L391-L396) `<module>`; [payment_entry.py L681–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L681-L718) `PaymentEntry.set_missing_ref_details`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_discount_amount_with_tax_loss_rounding`, `TestPaymentRequest.test_payment_entry_reference_details_fetched_from_invoice`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-379"></a>

### E-ACC-PAY-379 · Open request queue

`integration` · trigger `called-by:allocate_open_payment_requests_to_references` · applies to Payment Entry · confidence high

For distinct complete allocated reference pairs fetch submitted non-Paid requests with positive outstanding ordered by transaction date falling back to creation. Index balances by pair then request name. Return nothing for no pairs or matches. Rows with a zero allocation are not used to collect pairs. Requests are not filtered by party, company or request type, and no lock is taken.

**Conditions**

- A reference pair needs type, name and a nonzero `allocated_amount`.

**Steps**

1. For distinct complete allocated reference pairs fetch submitted non-Paid requests with positive outstanding ordered by transaction date falling back to creation.
2. Index balances by pair then request name.
3. Return nothing for no pairs or matches.

**Evidence** [payment_entry.py L3359–3403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3359-L3403) `get_open_payment_requests_for_references`

**Tests cited** `TestPaymentRequest.test_partial_paid_invoice_with_payment_request`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-380"></a>

### E-ACC-PAY-380 · First request assignment

`calculation` · trigger `called-by:PaymentEntry.allocate_amount_to_references, get_payment_entry` · applies to Payment Entry · confidence high

Skip without references or matches. Default false precision to first row allocation precision. Renumber in sequence and take the first request for each matching pair. For exact coverage remove the request, for smaller allocations reduce its balance without rounding. For larger allocations cap the row to request balance, remove that request and round remaining allocation. Entry allocation calls this only when the change was not a change of the paid amount; draft generation calls it unless the draft was requested by a Payment Request (`created_from_payment_request`). A request link already on a matched row is overwritten.

**Conditions**

- Allocation on an entry: the paid amount was not what changed.
- Draft generation: `created_from_payment_request` is false.

**Steps**

1. Skip without references or matches.
2. Default false precision to first row allocation precision.
3. Renumber in sequence and take the first request for each matching pair.
4. For exact coverage remove the request, for smaller allocations reduce its balance without rounding.
5. For larger allocations cap the row to request balance, remove that request and round remaining allocation.

**Formula**

Excess = round(allocation − request outstanding).

**Evidence** [payment_entry.py L3435–3486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3435-L3486) `allocate_open_payment_requests_to_references`; [payment_entry.py L2209–2219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2209-L2219) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L3353–3354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3353-L3354) `get_payment_entry`

**Tests cited** `TestPaymentRequest.test_partial_paid_invoice_with_payment_request`, `TestPaymentRequest.test_partial_paid_invoice_with_more_payment_entry`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-381"></a>

### E-ACC-PAY-381 · Split excess coverage

`calculation` · trigger `called-by:PaymentEntry.allocate_amount_to_references, get_payment_entry` · applies to Payment Entry · confidence high

While remainder exists insert a copy next in sequence with next request and lesser of its balance and remainder. With no available balance leave the full remainder there and stop. For sufficient coverage remove equal or decrement larger requests and stop. Otherwise consume the request and repeat with rounded difference. When a positive difference rounds to zero immediately after a cap, no copy is made and the same row index is visited again after removing the exhausted request. The outer loop can overwrite earlier links and includes zero or negative rows for an eligible pair.

**Conditions**

- While remainder exists insert a copy next in sequence with next request and lesser of its balance and remainder.
- With no available balance leave the full remainder there and stop.
- Otherwise consume the request and repeat with rounded difference.

**Steps**

1. While remainder exists insert a copy next in sequence with next request and lesser of its balance and remainder.
2. With no available balance leave the full remainder there and stop.
3. For sufficient coverage remove equal or decrement larger requests and stop.
4. Otherwise consume the request and repeat with rounded difference.

**Formula**

Next remainder = round(previous remainder − exhausted request).

**Evidence** [payment_entry.py L3488–3523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3488-L3523) `allocate_open_payment_requests_to_references`; [payment_entry.py L3452–3489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3452-L3489) `allocate_open_payment_requests_to_references`

**Tests cited** `TestPaymentRequest.test_partial_paid_invoice_with_more_payment_entry`

---

<a id="e-acc-pay-382"></a>

### E-ACC-PAY-382 · Liquidity fallback

`defaulting` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Seek company Bank first and Cash only if that fails. Pass document mode and supplied account to both and disable balance fetching. Require company select permission. A supplied payment mode replaces even an explicit account with the mode’s company default. Check mode visibility by name with a one-row limit. Without a mode use the supplied account, otherwise try the company default of the requested type and then the sole non-group company account of that type, without a disabled filter. Check the chosen ledger and return its cached type and currency or an empty mapping when unresolved.

**Conditions**

- Seek company Bank first and Cash only if that fails.

**Refused when**

- Missing company select rights block the lookup.
- An invisible mode is refused as inaccessible.
- A mode without a company account requires a default cash or bank ledger.
- The resolved ledger requires account permission even without balance retrieval.

**Evidence** [payment_entry.py L3538–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3538-L3556) `get_bank_cash_account`; [journal_entry.py L1387–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1387-L1444) `get_default_bank_cash_account`; [sales_invoice.py L3055–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3055-L3076) `check_mode_of_payment_permission`

---

<a id="e-acc-pay-383"></a>

### E-ACC-PAY-383 · Default party type

`defaulting` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Use Customer for sales invoices, sales orders and dunning. Use Supplier for purchase invoices and orders. No fallback is assigned for other types. These defaults apply only when the caller passed no party type. For any other source type without a supplied party type the generation fails with an internal error.

**Steps**

1. Use Customer for sales invoices, sales orders and dunning.
2. Use Supplier for purchase invoices and orders.
3. No fallback is assigned for other types.

**Edge cases**

- Unsupported source type with no party type: generation aborts.

**Evidence** [payment_entry.py L3559–3564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3559-L3564) `set_party_type`

---

<a id="e-acc-pay-384"></a>

### E-ACC-PAY-384 · Creation party ledger

`defaulting` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

For sales invoices prefer discounted ledger then `debit_to`, for purchase invoices use `credit_to`. Otherwise resolve company account using lowercased party field. Only for those invoice types prefer stored party currency over ledger currency. [E-ACC-PAY-278](/kb/rules/e-acc-pay-3/#e-acc-pay-278) describes discounting priority. Ledger currency uses the company fallback in [E-ACC-PAY-363](/kb/rules/e-acc-pay-4/#e-acc-pay-363). The discounting ledger applies only when a submitted Invoice Discounting containing the invoice is Disbursed or Settled. Looking up a company party ledger for orders and Dunning refuses a user who may not select or read that account.

**Conditions**

- Otherwise resolve company account using lowercased party field.
- Only for those invoice types prefer stored party currency over ledger currency.

**Steps**

1. For sales invoices prefer discounted ledger then `debit_to`, for purchase invoices use `credit_to`.
2. Otherwise resolve company account using lowercased party field.
3. Only for those invoice types prefer stored party currency over ledger currency.

**Refused when**

- Refuse when the user may not select or read the party ledger account resolved from settings.

**Evidence** [payment_entry.py L3567–3574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3567-L3574) `set_party_account`; [payment_entry.py L3577–3582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3577-L3582) `set_party_account_currency`; [invoice_discounting.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L370-L374) `get_party_account_based_on_invoice_discounting`; [party.py L511–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L513) `get_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_pi`

---

<a id="e-acc-pay-385"></a>

### E-ACC-PAY-385 · Default direction

`defaulting` · trigger `called-by:apply_early_payment_discount,get_payment_entry` · applies to Payment Entry · confidence high

Receive for sales orders, positive sales invoices, negative purchase invoices and dunning. Pay otherwise including zero invoice balances.

**Conditions**

- Pay otherwise including zero invoice balances.

**Evidence** [payment_entry.py L3585–3594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3585-L3594) `set_payment_type`

**Tests cited** `TestPaymentEntry.test_payment_against_negative_sales_invoice`

---

<a id="e-acc-pay-386"></a>

### E-ACC-PAY-386 · Initial balances

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

A truthy party override sets both amounts. Otherwise prefer rounded over grand totals, using base fields for company-currency party. Sales and purchase invoices use stored outstanding even if zero, other ordinary documents use truthy outstanding or total less advances. For Dunning use sum of unpaid overdue account amounts plus unpaid charge in matching currency or base otherwise for both values.

**Conditions**

- Otherwise prefer rounded over grand totals, using base fields for company-currency party.
- Sales and purchase invoices use stored outstanding even if zero, other ordinary documents use truthy outstanding or total less advances.
- For Dunning use sum of unpaid overdue account amounts plus unpaid charge in matching currency or base otherwise for both values.

**Steps**

1. A truthy party override sets both amounts.
2. Otherwise prefer rounded over grand totals, using base fields for company-currency party.
3. Sales and purchase invoices use stored outstanding even if zero, other ordinary documents use truthy outstanding or total less advances.
4. For Dunning use sum of unpaid overdue account amounts plus unpaid charge in matching currency or base otherwise for both values.

**Formula**

Ordinary fallback outstanding = preferred total − advance paid.

**Evidence** [payment_entry.py L3597–3624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3597-L3624) `set_grand_total_and_outstanding_amount`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_order`, `TestPaymentEntry.test_payment_entry_against_pi`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-387"></a>

### E-ACC-PAY-387 · Bank conversion

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Use absolute outstanding on both sides for equal currencies. Otherwise keep it on the party side and use a truthy bank override or today’s rate. Divide by bank-to-party for a foreign bank without guarding a zero divisor. For a domestic bank multiply by document-to-company, defaulting an absent document currency key to company currency. Swap the sides for Pay. No explicit amount rounding occurs here. The rate lookup follows [E-ACC-PAY-522](/kb/rules/e-acc-pay-5/#e-acc-pay-522) and [E-ACC-PAY-523](/kb/rules/e-acc-pay-5/#e-acc-pay-523). For unequal currencies and a truthy override the bank amount is the supplied value itself. Only a missing or false override invokes a rate lookup for unequal currencies.

**Conditions**

- Equal party and bank currencies ignore the override. Differing currencies use a truthy override before attempting conversion. Pay swaps the results.

**Refused when**

- Invalid currency identifiers stop conversion.
- An invalid transaction date stops rate lookup.

**Edge cases**

- When no bank or cash account was resolved, the bank currency is empty, so the currencies count as different and the document-currency rate is used unless a bank amount was supplied.

**Formula**

Foreign bank amount = absolute outstanding divided by bank-to-party rate. Domestic bank amount = absolute outstanding times document-to-company rate.

**Evidence** [payment_entry.py L3627–3652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3627-L3652) `set_paid_amount_and_received_amount`; [utils.py L101–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L137) `get_exchange_rate`; [data.py L119–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L128) `getdate`

**Tests cited** `TestPaymentEntry.test_payment_against_sales_order_usd_to_inr`, `TestPaymentEntry.test_payment_entry_against_si_usd_to_usd`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-388"></a>

### E-ACC-PAY-388 · Early discount amount

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Consider only sales and purchase orders and invoices with schedules. Require nonzero outstanding and discount, no existing discounted amount and reference date no later than deadline. For Percentage use grand total for foreign party or base grand otherwise times percentage divided by 100. Otherwise take fixed discount. Multiply bank discount by document conversion rate default one only for foreign party with different bank currency. No separate missing-deadline guard, allocation cap or precision rounding is applied. The conversion default applies to an absent key only. A percentage term is applied to the whole document grand total, not to the term amount, so two eligible percentage terms each take their percentage of the full total. When the party ledger is in company currency but the bank ledger is in another currency, the discount is not converted for the bank side.

**Conditions**

- Consider only sales and purchase orders and invoices with schedules.
- Require nonzero outstanding and discount, no existing discounted amount and reference date no later than deadline.
- For Percentage use grand total for foreign party or base grand otherwise times percentage divided by 100.
- Otherwise take fixed discount.
- Multiply bank discount by document conversion rate default one only for foreign party with different bank currency.

**Formula**

Bank discount = party discount × applicable conversion rate.

**Evidence** [payment_entry.py L3655–3688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3655-L3688) `apply_early_payment_discount`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_payment_terms_with_discount`, `TestPaymentEntry.test_payment_entry_against_payment_terms_with_discount_amount`, `TestPaymentEntry.test_early_payment_discount_on_usd_purchase_invoice_from_usd_bank`

---

<a id="e-acc-pay-389"></a>

### E-ACC-PAY-389 · Discount application

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Use supplied or inferred direction. On Receive subtract party discount from paid and bank discount from received, otherwise reverse the assignments. Accumulate types, terms’ discount values and party discount sum. Alert for a nonzero sum using document currency for foreign party and company currency otherwise. Return adjusted amounts, sum and eligible discounts. No cap keeps the adjusted amounts from becoming zero or negative.

**Conditions**

- On Receive subtract party discount from paid and bank discount from received, otherwise reverse the assignments.
- Alert for a nonzero sum using document currency for foreign party and company currency otherwise.

**Steps**

1. Use supplied or inferred direction.
2. On Receive subtract party discount from paid and bank discount from received, otherwise reverse the assignments.
3. Accumulate types, terms’ discount values and party discount sum.
4. Alert for a nonzero sum using document currency for foreign party and company currency otherwise.
5. Return adjusted amounts, sum and eligible discounts.

**Formula**

Adjusted amount = original amount − applicable discount.

**Evidence** [payment_entry.py L3690–3706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3690-L3706) `apply_early_payment_discount`

**Tests cited** `TestPaymentEntry.test_early_payment_discount_on_usd_purchase_invoice_from_usd_bank`, `TestPaymentEntry.test_early_payment_discount_on_usd_sales_order`, `TestPaymentEntry.test_payment_entry_multicurrency_si_with_base_currency_accounting_early_payment_discount`

---

<a id="e-acc-pay-390"></a>

### E-ACC-PAY-390 · Pending loss

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Convert foreign party discount at document rate default one, subtract split base losses and round to document grand total precision. Skip zero. Use Company `round_off_account` with `book_tax_discount_loss` or `default_discount_account` otherwise. If splitting and round-off ledger missing stop and request company setup. Append residual negated for Pay with payment or company cost center. Without `book_tax_discount_loss` a missing `default_discount_account` is not refused here: the deduction is appended with a blank account.

**Conditions**

- Skip zero.
- Use Company `round_off_account` with `book_tax_discount_loss` or `default_discount_account` otherwise.
- If splitting and round-off ledger missing stop and request company setup.
- Append residual negated for Pay with payment or company cost center.

**Steps**

1. Convert foreign party discount at document rate default one, subtract split base losses and round to document grand total precision.
2. Skip zero.
3. Use Company `round_off_account` with `book_tax_discount_loss` or `default_discount_account` otherwise.
4. If splitting and round-off ledger missing stop and request company setup.
5. Append residual negated for Pay with payment or company cost center.

**Settings**

- Accounts Settings `book_tax_discount_loss` selects the residual ledger.

**Refused when**

- If splitting and round-off ledger missing stop and request company setup.

**Formula**

Residual = round(base discount − total split loss).

**Evidence** [payment_entry.py L3709–3743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3709-L3743) `set_pending_discount_loss`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_discount_amount_with_tax_loss_rounding`, `TestPaymentEntry.test_payment_entry_against_discount_amount_with_tax_loss_negative_rounding`, `TestPaymentEntry.test_payment_entry_against_discount_amount_with_tax_loss_missing_round_off_account`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-391"></a>

### E-ACC-PAY-391 · Income loss

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

Return no rows and zero for zero effective percentage. Otherwise apply percentage to base total, round at total precision and negate for Pay. Use company `default_discount_account` and supplied or company center. The payment wrapper appends all returned rows and returns total loss. The income row is returned even if its amount rounds to zero, and a missing `default_discount_account` is not refused here.

**Conditions**

- Otherwise apply percentage to base total, round at total precision and negate for Pay.

**Steps**

1. Return no rows and zero for zero effective percentage.
2. Otherwise apply percentage to base total, round at total precision and negate for Pay.
3. Use company `default_discount_account` and supplied or company center.
4. The payment wrapper appends all returned rows and returns total loss.

**Settings**

- Company `default_discount_account` receives income loss.

**Formula**

Income loss = direction sign × round(base total × effective percentage ÷ 100 at source total precision).

**Evidence** [payment_entry.py L3746–3755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3746-L3755) `split_early_payment_discount_loss`; [payment_entry.py L3758–3783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3758-L3783) `get_early_payment_discount_loss`

**Tests cited** `TestPaymentEntry.test_early_payment_discount_loss_without_payment_entry`, `TestPaymentEntry.test_payment_entry_against_discount_amount_with_tax_loss_rounding`

---

<a id="e-acc-pay-392"></a>

### E-ACC-PAY-392 · Tax loss

`calculation` · trigger `called-by:split_early_payment_discount_loss` · applies to Payment Entry · confidence high

Apply discount percentage to each base tax after discount, group by account head before rounding and skip exact zero groups. Round at after-discount tax precision and negate for Pay. Sum signed income and tax rows, undo Pay sign and round total at grand total precision. Every tax row of the source takes part, whatever its category and whether it adds to or deducts from the total. Each tax loss row carries the same cost center as the income row: the supplied one, or else the company's `cost_center`.

**Conditions**

- Apply discount percentage to each base tax after discount, group by account head before rounding and skip exact zero groups.
- Round at after-discount tax precision and negate for Pay.

**Steps**

1. Apply discount percentage to each base tax after discount, group by account head before rounding and skip exact zero groups.
2. Round at after-discount tax precision and negate for Pay.
3. Sum signed income and tax rows, undo Pay sign and round total at grand total precision.

**Formula**

Tax loss per account = round(sum of base taxes after discount × percentage ÷ 100).

**Evidence** [payment_entry.py L3785–3809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3785-L3809) `get_early_payment_discount_loss`; [payment_entry.py L3773–3774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3773-L3774) `get_early_payment_discount_loss`

**Tests cited** `TestPaymentEntry.test_early_payment_discount_loss_without_payment_entry`, `TestPaymentEntry.test_payment_entry_against_discount_amount_with_tax_loss_rounding`

---

<a id="e-acc-pay-393"></a>

### E-ACC-PAY-393 · Combined discount rate

`calculation` · trigger `called-by:get_early_payment_discount_loss` · applies to Payment Entry · confidence high

Sum Percentage values. Add the sum of Amount discounts divided by document grand total times 100 only when that sum is nonzero. Other discount types contribute nothing. A nonzero fixed sum has no guard against a zero document grand total.

**Conditions**

- Add the sum of Amount discounts divided by document grand total times 100 only when that sum is nonzero.

**Formula**

Effective percentage = summed percentages + 100 × fixed sum ÷ grand total.

**Evidence** [payment_entry.py L3812–3830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3812-L3830) `get_total_discount_percent`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_payment_terms_with_discount_amount`

---

<a id="e-acc-pay-394"></a>

### E-ACC-PAY-394 · Draft term amounts

`calculation` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

In schedule order round outstanding at term payment precision. Unless both document and party currencies differ from company, multiply by conversion rate and round again. Skip zero term balances. Cap positives by remaining document outstanding using minimum and negatives using maximum then round reduced remainder at term precision. Include original document due date, bill, total and whole outstanding with term and term balance even when allocation reaches zero.

**Conditions**

- Unless both document and party currencies differ from company, multiply by conversion rate and round again.
- Skip zero term balances.
- Include original document due date, bill, total and whole outstanding with term and term balance even when allocation reaches zero.

**Steps**

1. In schedule order round outstanding at term payment precision.
2. Unless both document and party currencies differ from company, multiply by conversion rate and round again.
3. Skip zero term balances.
4. Cap positives by remaining document outstanding using minimum and negatives using maximum then round reduced remainder at term precision.
5. Include original document due date, bill, total and whole outstanding with term and term balance even when allocation reaches zero.

**Formula**

Remaining = round(previous remaining − signed capped allocation).

**Evidence** [payment_entry.py L3833–3875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3833-L3875) `get_reference_as_per_payment_terms`

**Tests cited** `TestPaymentEntry.test_payment_term_allocation_currency_rounding`

---

<a id="e-acc-pay-395"></a>

### E-ACC-PAY-395 · Paid by due date

`calculation` · trigger `called-by:get_paid_amount` · applies to Payment Entry · confidence high

Sum only positive account currency net credits for Customer or net debits otherwise from general ledger by target type and number, party type, party, ledger and exact due date. Return zero for no amounts. The query has no company, submission or cancellation filter.

**Conditions**

- Sum only positive account currency net credits for Customer or net debits otherwise from general ledger by target type and number, party type, party, ledger and exact due date.

**Porting notes**

- No caller of this function was found in the source trees; treat it as a dormant helper.
- The query also does not exclude cancelled ledger rows.

**Formula**

Paid = sum of positive directional net amounts.

**Evidence** [payment_entry.py L3878–3899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3878-L3899) `get_paid_amount`

---

<a id="e-acc-pay-396"></a>

### E-ACC-PAY-396 · Entry to order

`integration` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.make_payment_order, client` · applies to Payment Entry · confidence high

Require a submitted payment or refuse mapping. Exclude naming series and preserve existing target company with source fallback. Set Payment Entry order type and append source identity, party bank, paid amount, destination account, supplier from party and mode. The framework mapper also requires read permission on the payment and, unless strict user permissions are enabled, create permission on the Payment Order. No test of payment direction or party type is made on the server: the party is written as `supplier` whatever its type. The form restricts the choice to non-Receive entries whose order status is Initiated ([E-ACC-PAY-066](/kb/rules/e-acc-pay-1/#e-acc-pay-066)).

**Conditions**

- Require a submitted payment or refuse mapping.
- Exclude naming series and preserve existing target company with source fallback.

**Steps**

1. Require a submitted payment or refuse mapping.
2. Exclude naming series and preserve existing target company with source fallback.
3. Set Payment Entry order type and append source identity, party bank, paid amount, destination account, supplier from party and mode.

**Refused when**

- Refuse mapping when the payment is not submitted.

**Evidence** [payment_entry.py L3903–3937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3903-L3937) `make_payment_order`; [payment_entry.py L3906–3920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3906-L3920) `make_payment_order.set_missing_values`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`

**Tests cited** `TestPaymentOrder.test_payment_order_creation_against_payment_entry`, `TestPaymentOrder.test_payment_order_from_payment_entry_uses_its_own_naming_series`

---

<a id="e-acc-pay-397"></a>

### E-ACC-PAY-397 · Regional posting extension

`integration` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

The regional posting extension of a payment runs while ledger rows are built, after the party, bank, deduction and tax rows. The default does nothing and returns. It can be replaced per region: the India Compliance application registers `update_gl_for_advance_gst_reversal` for it, which, when the entry has `taxes`, adds advance-GST reversal rows for references of type Sales Invoice or Journal Entry. That override belongs to the India GST packages.

**Conditions**

- The override applies only when the India Compliance application is installed and its region applies.

**Evidence** [payment_entry.py L3941–3942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3941-L3942) `add_regional_gl_entries`; [payment_entry.py L1512–1516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1512-L1516) `PaymentEntry.build_gl_map`; [hooks.py L401–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L401-L403) `<module>`; [payment_entry.py L162–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L162-L170) `update_gl_for_advance_gst_reversal`

---

<a id="e-acc-pay-398"></a>

### E-ACC-PAY-398 · Linked bank records

`permission` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_linked_bank_transactions, client` · applies to Payment Entry · confidence high

Deny access without read rights to the payment. Return parent identifiers from matching Bank Transaction Payments where the document kind is Payment Entry and link equals this payment. The list is not filtered by the status of the Bank Transaction, no permission on Bank Transaction is checked, and a transaction with several matching lines appears more than once. The form calls it before cancelling a payment ([E-ACC-PAY-442](/kb/rules/e-acc-pay-4/#e-acc-pay-442)).

**Conditions**

- Deny access without read rights to the payment.
- Return parent identifiers from matching Bank Transaction Payments where the document kind is Payment Entry and link equals this payment.

**Refused when**

- Deny access without read rights to the payment.

**Evidence** [payment_entry.py L3946–3955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3946-L3955) `get_linked_bank_transactions`

---

<a id="e-acc-pay-399"></a>

### E-ACC-PAY-399 · Realized reference exchange

`posting` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence medium

For submitted payments skip zero differences and reference type, name and string index triples already in submitted exchange journals linked to this payment. Use reference ledger for separate advances or direction party ledger otherwise. Debit the party for positive and credit for negative, reversing for purchase invoice or a journal or payment on a Payable account. Offset to company exchange account unless a matching index override supplies another. Pass payment date or supplied argument date, center, dimensions, project and both reference indices. Cancellation cancels all linked submitted exchange journals. Search submitted payment-linked journal children first, then all rows of submitted exchange journals in those parents, without a system flag filter. Use the argument date whenever the argument object is truthy, otherwise the payment date, defaulting a missing result to today. Save, submit and announce a system multicurrency journal. Both base sides use the absolute difference, with zero account amounts and rates of zero for the party and one for the offset. Reference the original voucher on the party side and the payment on the offset. Fall back to company center and apply dimensions last on both rows.

**Conditions**

- For submitted payments skip zero differences and reference type, name and string index triples already in submitted exchange journals linked to this payment.
- Use reference ledger for separate advances or direction party ledger otherwise.
- Offset to company exchange account unless a matching index override supplies another.

**Steps**

1. For submitted payments skip zero differences and reference type, name and string index triples already in submitted exchange journals linked to this payment.
2. Use reference ledger for separate advances or direction party ledger otherwise.
3. Debit the party for positive and credit for negative, reversing for purchase invoice or a journal or payment on a Payable account.
4. Offset to company exchange account unless a matching index override supplies another.
5. Pass payment date or supplied argument date, center, dimensions, project and both reference indices.
6. Cancellation cancels all linked submitted exchange journals.

**Settings**

- Company `exchange_gain_loss_account` supplies the default offset.

**Refused when**

- Without an offset, request the company exchange account.
- If its currency differs from company currency, identify the ledger and required currency.

**Edge cases**

- Only a Purchase Invoice, or a journal or payment on a Payable account, inverts the side; other reference types on a payable ledger such as expense claims do not.
- The already-booked search spells the journal type with a lowercase conjunction, so it matches the created journals only where the database compares text without regard to case.
- Journals are created only for a submitted payment.

**Porting notes**

- The search uses a lowercase conjunction in the exchange voucher type while creation capitalizes it. Case-sensitive comparison can miss bookings.

**Open questions**

- Whether the case-insensitive match holds on every supported database.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party on positive nonpayable or negative payable | Exchange account for those cases, reversed otherwise | Reference exchange difference | Cancel linked journals |

**Evidence** [payment_entry.py L1539–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1539-L1542) `PaymentEntry.make_gl_entries`; [accounts_controller.py L2163–2169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2169) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2322) `AccountsController`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [utils.py L2724–2801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2724-L2801) `create_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [accounts_controller.py L2316–2322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2316-L2322) `AccountsController.is_payable_account`

**Tests cited** `TestPaymentEntry.test_payment_entry_exchange_gain_loss`, `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`, `TestPaymentEntry.test_project_name_in_exchange_gain_loss_entry`, `TestPaymentReconciliation.test_exchange_gain_of_booked_invoice_row_not_rebooked_after_order_advance_reconciliation`

---

<a id="e-acc-pay-400"></a>

### E-ACC-PAY-400 · Supplier hold

`validation` · trigger `validate, called-by:get_payment_entry` · applies to Payment Entry · confidence high

A payment whose party type is Supplier is refused when that supplier is on hold with hold type All or Payments and either has no release date or today is before the release date. The check looks only at the party type, so it applies to Receive payments from a supplier as well as to Pay. Payment Entry has no return flag, so the return exemption of the shared routine does not apply. It runs in validation and also while a draft is being generated from a source document. Release on the current day passes.

**Conditions**

- Party type is Supplier and a party is set.
- The supplier is on hold for All or Payments.

**Refused when**

- The supplier is blocked; the message names the supplier and says the transaction cannot proceed.

**Evidence** [payment_entry.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L203-L203) `PaymentEntry.validate`; [payment_entry.py L3245–3245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3245-L3245) `get_payment_entry`; [accounts_controller.py L210–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L210-L231) `AccountsController`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`

**Tests cited** `TestPaymentEntry.test_payment_entry_for_blocked_supplier_payments`, `TestPaymentEntry.test_payment_entry_for_supplier_released_today`, `TestPaymentEntry.test_payment_entry_for_blocked_supplier_payments_past_date`

---

<a id="e-acc-pay-401"></a>

### E-ACC-PAY-401 · Repost dimensions

`automation` · trigger `on_update_after_submit` · applies to Payment Entry · confidence high

Unless reconciliation suppresses repost, compare configured dimensions, cost center and project on header and by old row index in references, taxes and deductions. On a change after repost validation insert and submit a company accounting repost for this voucher ignoring permissions. Comparison stops at the first change. Newly appended rows beyond the old length are ignored by this test. A shorter table can fail when indexed at a missing position.

**Conditions**

- Unless reconciliation suppresses repost, compare configured dimensions, cost center and project on header and by old row index in references, taxes and deductions.
- On a change after repost validation insert and submit a company accounting repost for this voucher ignoring permissions.

**Porting notes**

- New trailing rows are not compared and shortened tables can fail indexing.

**Evidence** [payment_entry.py L287–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L287-L298) `PaymentEntry.on_update_after_submit`; [accounts_controller.py L3596–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3622) `AccountsController`; [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`; [payment_entry.py L293–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L293-L298) `PaymentEntry.on_update_after_submit`; [accounts_controller.py L3616–3623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3623) `AccountsController.repost_accounting_entries`

---

<a id="e-acc-pay-402"></a>

### E-ACC-PAY-402 · Delete payment

`state` · trigger `on_trash` · applies to Payment Entry · confidence high

When Accounts Settings `enable_immutable_ledger` is active refuse deletion of cancelled records and explain the immutable restriction. Otherwise clean repost and unlink references and serial or batch bundles. With `delete_linked_ledger_entries` also invoke exchange journal deletion and remove own payment, general, stock and advance ledger rows and delinked payment rows targeting the payment. Advance targets also lose incoming advance rows. Immutability defaults off. For exchange deletion find all cancelled journal children referencing this payment by type and name, then delete the cancelled system exchange journals among their parents. No second target is specified. The separate option to delete linked ledger entries also defaults off.

**Conditions**

- When Accounts Settings `enable_immutable_ledger` is active refuse deletion of cancelled records and explain the immutable restriction.
- Otherwise clean repost and unlink references and serial or batch bundles.
- With `delete_linked_ledger_entries` also invoke exchange journal deletion and remove own payment, general, stock and advance ledger rows and delinked payment rows targeting the payment.

**Steps**

1. When Accounts Settings `enable_immutable_ledger` is active refuse deletion of cancelled records and explain the immutable restriction.
2. Otherwise clean repost and unlink references and serial or batch bundles.
3. With `delete_linked_ledger_entries` also invoke exchange journal deletion and remove own payment, general, stock and advance ledger rows and delinked payment rows targeting the payment.
4. Advance targets also lose incoming advance rows.

**Settings**

- Accounts Settings `enable_immutable_ledger` restricts cancelled deletion.
- Accounts Settings `delete_linked_ledger_entries` activates ledger cleanup.

**Refused when**

- When Accounts Settings `enable_immutable_ledger` is active refuse deletion of cancelled records and explain the immutable restriction.

**Evidence** [payment_entry.py L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L68) `PaymentEntry`; [accounts_controller.py L595–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L641) `AccountsController`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [utils.py L897–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L946) `delete_exchange_gain_loss_journal`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`; [accounts_settings.json L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L269-L274) `<module>`

**Tests cited** `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`

---

<a id="e-acc-pay-403"></a>

### E-ACC-PAY-403 · Regional deletion

`permission` · trigger `on_trash` · applies to Payment Entry · confidence high

For a company in Nepal reject deletion of nondraft payments and report the country restriction. The regional check allows drafts.

**Conditions**

- For a company in Nepal reject deletion of nondraft payments and report the country restriction.

**Refused when**

- For a company in Nepal reject deletion of nondraft payments and report the country restriction.

**Evidence** [payment_entry.py L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L68-L68) `PaymentEntry`; [hooks.py L488–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L488-L490) `<module>`; [__init__.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/__init__.py#L12-L15) `check_deletion_permission`

---

<a id="e-acc-pay-404"></a>

### E-ACC-PAY-404 · Withholding gate

`validation` · trigger `validate` · applies to Payment Entry · confidence high

Reset withholding tax rows’ tax and discounted base tax to zero and clear fixed base tax. If `apply_tds` is off, opening is Yes or category is absent, empty withholding entries and skip calculation. Otherwise calculate for the payment party and single category.

**Conditions**

- If `apply_tds` is off, opening is Yes or category is absent, empty withholding entries and skip calculation.
- Otherwise calculate for the payment party and single category.

**Steps**

1. Reset withholding tax rows’ tax and discounted base tax to zero and clear fixed base tax.
2. If `apply_tds` is off, opening is Yes or category is absent, empty withholding entries and skip calculation.
3. Otherwise calculate for the payment party and single category.

**Evidence** [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L1168–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1168-L1196) `TaxWithholdingController`; [tax_withholding_entry.py L1217–1229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1217-L1229) `PaymentTaxWithholding`

---

<a id="e-acc-pay-405"></a>

### E-ACC-PAY-405 · Withholding basis

`calculation` · trigger `validate` · applies to Payment Entry · confidence high

When withholding applies ([E-ACC-PAY-404](/kb/rules/e-acc-pay-4/#e-acc-pay-404)), the taxable basis of the payment's single category is `unallocated_amount` plus the allocated amounts of reference rows whose type is an advance type, multiplied by the source rate for Receive or the target rate otherwise (1 if that rate is empty or zero), rounded at the precision of `withholding_amount`. The threshold is always treated as crossed with nothing unused. When `override_tax_withholding_entries` is off, old entries are cleared and a zero basis creates none; otherwise the basis starts as one over-withheld candidate on this payment with blank taxable document and date, which may then be reduced by a certificate. Tax rows of the payment use a conversion rate of 1 because they are in company currency. In both cases the tax rows are then updated and each entry is checked. See [E-ACC-PAY-528](/kb/rules/e-acc-pay-5/#e-acc-pay-528) to [E-ACC-PAY-532](/kb/rules/e-acc-pay-5/#e-acc-pay-532).

**Conditions**

- Withholding applies to the payment.
- Entries are generated only when `override_tax_withholding_entries` is off.

**Formula**

Taxable base = round((unallocated + advance allocations) × party rate).

**Evidence** [payment_entry.py L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L204-L204) `PaymentEntry.validate`; [tax_withholding_entry.py L354–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L354-L354) `TaxWithholdingController.__init__`; [tax_withholding_entry.py L1231–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1231-L1283) `PaymentTaxWithholding`; [tax_withholding_entry.py L1168–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1168-L1183) `TaxWithholdingController._is_tax_withholding_applicable`; [tax_withholding_entry.py L1194–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1194-L1196) `TaxWithholdingController.on_validate`; [tax_withholding_entry.py L1217–1229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1217-L1229) `PaymentTaxWithholding`; [tax_withholding_entry.py L378–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L378-L433) `TaxWithholdingController.calculate`; [tax_withholding_entry.py L639–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L639-L650) `TaxWithholdingController._evaluate_thresholds`; [tax_withholding_entry.py L1148–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1148-L1155) `TaxWithholdingController._process_withholding_entries`; [tax_withholding_entry.py L388–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L388-L396) `TaxWithholdingController._generate_withholding_entries`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-406"></a>

### E-ACC-PAY-406 · Withholding lifecycle

`state` · trigger `called-by:PaymentEntry.on_submit,PaymentEntry.on_cancel` · applies to Payment Entry · confidence high

Only Settled rows attempt matching on submission. A taxable identity differing from the parent takes priority, otherwise try a differing withholding identity. On cancellation only Settled and Duplicate rows reopen earlier matches. Then recompute status on every current row, including skipped rows. [E-ACC-PAY-535](/kb/rules/e-acc-pay-5/#e-acc-pay-535) through [E-ACC-PAY-537](/kb/rules/e-acc-pay-5/#e-acc-pay-537) give the matching and reversal rules.

**Conditions**

- Submission matches Settled rows with an external identity.
- Cancellation cleans up only Settled or Duplicate links before status derivation.

**Evidence** [payment_entry.py L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L269-L269) `PaymentEntry.on_submit`; [payment_entry.py L381–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L381-L381) `PaymentEntry.on_cancel`; [tax_withholding_entry.py L1157–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1157-L1166) `TaxWithholdingController`; [tax_withholding_entry.py L54–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L54-L73) `TaxWithholdingEntry.set_status`; [tax_withholding_entry.py L99–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L99-L117) `TaxWithholdingEntry`; [tax_withholding_entry.py L254–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L254-L268) `TaxWithholdingEntry._clear_old_references`

---

<a id="e-acc-pay-407"></a>

### E-ACC-PAY-407 · Payment initialization

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Install advance tax filters and checks. Exclude invoices, journals, accounting and payment reposts, unlink documents and children and bank transactions from cancel-all propagation. For local entries clear currencies of missing ledgers. Set dimension filters and scope projects by company and Customer party. For new payments default party type and clear withholding rows. Project lookup excludes Completed, Cancelled and On hold, filters a supplied company and admits either the specified customer or no customer. Without text page visible projects by descending index then name. With text collect all permitted names matching a contains pattern across searchable fields except customer, status and permission-level fields. Rank matches by first occurrence in project name, assigning 99999 when absent, then descending index and name. Apply supplied nonzero limit and offset.

**Steps**

1. Install advance tax filters and checks.
2. Exclude invoices, journals, accounting and payment reposts, unlink documents and children and bank transactions from cancel-all propagation.
3. For local entries clear currencies of missing ledgers.
4. Set dimension filters and scope projects by company and Customer party.
5. For new payments default party type and clear withholding rows.

**Evidence** [payment_entry.js L3–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L3-L46) `<module>`; [queries.py L428–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L428-L498) `get_project_name`

---

<a id="e-acc-pay-408"></a>

### E-ACC-PAY-408 · Direction account filters

`validation` · trigger `client` · applies to Payment Entry · confidence high

Require company before choosing party type or ledgers and prompt when missing. Offer registered types and company leaf accounts. Source uses Bank or Cash for Pay or transfer and destination uses them for Receive or transfer, otherwise use registered party class. Include Equity for Shareholder and exclude opposite ledger for transfers.

**Conditions**

- Require company before choosing party type or ledgers and prompt when missing.
- Source uses Bank or Cash for Pay or transfer and destination uses them for Receive or transfer, otherwise use registered party class.

**Steps**

1. Require company before choosing party type or ledgers and prompt when missing.
2. Offer registered types and company leaf accounts.
3. Source uses Bank or Cash for Pay or transfer and destination uses them for Receive or transfer, otherwise use registered party class.
4. Include Equity for Shareholder and exclude opposite ledger for transfers.

**Refused when**

- Require company before choosing party type or ledgers and prompt when missing.

**Evidence** [payment_entry.js L48–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L48-L80) `<module>`; [payment_entry.js L113–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L113-L133) `<module>`; [payment_entry.js L274–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L274-L278) `<module>`

---

<a id="e-acc-pay-409"></a>

### E-ACC-PAY-409 · Related record selectors

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Payment Entry pickers restrict party bank accounts to non-company accounts of the party type and party, company bank accounts to company-owned accounts of the company, contacts to those linked to the selected party, deduction accounts to company leaf accounts and both tax templates to enabled records of the company. A filter registered under `advance_tax_account` (company leaf accounts with root Asset or Liability) has no effect, because no field of that name exists on the form or its tax grid; the tax account picker is the one described in [E-ACC-PAY-538](/kb/rules/e-acc-pay-5/#e-acc-pay-538).

**Evidence** [payment_entry.js L82–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L82-L111) `<module>`; [payment_entry.js L135–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L135-L152) `<module>`; [payment_entry.js L217–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L217-L233) `<module>`; [accounts.js L23–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L23-L50) `<module>`

---

<a id="e-acc-pay-410"></a>

### E-ACC-PAY-410 · Reference selectors

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Offer journals plus customer sales orders, invoices and dunning or supplier purchase orders and invoices. Scope targets to submitted company documents with party filter for orders, invoices and dunning. Query terms by named invoice. Restrict requests to matching submitted company sources outside Paid with positive outstanding and fetch request balance. The term lookup receives just the invoice name, so it infers parent type from one matching schedule. A missing name or type gives no terms. After checking parent read access, return the term from every matching schedule for that parent type and name up to page length. Ignore search text and offset, with no explicit ordering or deduplication.

**Conditions**

- Scope targets to submitted company documents with party filter for orders, invoices and dunning.
- Restrict requests to matching submitted company sources outside Paid with positive outstanding and fetch request balance.

**Steps**

1. Offer journals plus customer sales orders, invoices and dunning or supplier purchase orders and invoices.
2. Scope targets to submitted company documents with party filter for orders, invoices and dunning.
3. Query terms by named invoice.
4. Restrict requests to matching submitted company sources outside Paid with positive outstanding and fetch request balance.

**Refused when**

- Reject a nonstring reference as invalid.
- Deny term search without permission on the inferred parent.

**Edge cases**

- For a party type other than Customer or Supplier only Journal Entry is offered as a reference type. Journal Entry targets get no party filter.

**Evidence** [payment_entry.js L154–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L154-L215) `<module>`; [payment_entry.js L235–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L235-L241) `<module>`; [queries.py L1185–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1185-L1216) `<module>`

---

<a id="e-acc-pay-411"></a>

### E-ACC-PAY-411 · Payment navigation

`report` · trigger `client` · applies to Payment Entry · confidence high

On refresh offer exchange journals filtered by voucher type and payment name if any reference difference is nonzero. Initialize preview and unlink controls and enable allocation. Nondrafts link to General Ledger by voucher and company from posting through modification date, uncategorized with cancelled rows shown only for cancelled payments.

**Conditions**

- On refresh offer exchange journals filtered by voucher type and payment name if any reference difference is nonzero.
- Nondrafts link to General Ledger by voucher and company from posting through modification date, uncategorized with cancelled rows shown only for cancelled payments.

**Steps**

1. On refresh offer exchange journals filtered by voucher type and payment name if any reference difference is nonzero.
2. Initialize preview and unlink controls and enable allocation.
3. Nondrafts link to General Ledger by voucher and company from posting through modification date, uncategorized with cancelled rows shown only for cancelled payments.

**Evidence** [payment_entry.js L243–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L243-L268) `<module>`; [payment_entry.js L423–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L423-L437) `<module>`

---

<a id="e-acc-pay-412"></a>

### E-ACC-PAY-412 · Visibility and resets

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Company changes rerun party handling, visibility, labels, dimensions and letterhead. Contact change clears email then fetches details. Show foreign source rate with paid and foreign target rate with received and distinct currencies. Show base paid for foreign source, base received for foreign distinct target and differing base amounts, received for transfers or unlike currencies. Show base taxes for nonzero taxes with foreign target on Pay or foreign source otherwise and base allocation for nonzero totals and both amounts with foreign party side. Show write-off only with difference and party when allocation exceeds paid on Receive or received otherwise.

**Conditions**

- Show foreign source rate with paid and foreign target rate with received and distinct currencies.
- Show base taxes for nonzero taxes with foreign target on Pay or foreign source otherwise and base allocation for nonzero totals and both amounts with foreign party side.
- Show write-off only with difference and party when allocation exceeds paid on Receive or received otherwise.

**Steps**

1. Company changes rerun party handling, visibility, labels, dimensions and letterhead.
2. Contact change clears email then fetches details.
3. Show foreign source rate with paid and foreign target rate with received and distinct currencies.
4. Show base paid for foreign source, base received for foreign distinct target and differing base amounts, received for transfers or unlike currencies.
5. Show base taxes for nonzero taxes with foreign target on Pay or foreign source otherwise and base allocation for nonzero totals and both amounts with foreign party side.
6. Show write-off only with difference and party when allocation exceeds paid on Receive or received otherwise.

**Evidence** [payment_entry.js L280–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L280-L353) `<module>`

---

<a id="e-acc-pay-413"></a>

### E-ACC-PAY-413 · Currency labels

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Label base amounts and difference in company currency and paid and received in respective ledger currencies. Bind allocated, unallocated, tax and reference totals and balances to source currency for Receive and destination otherwise. Describe rates in company units per account unit.

**Conditions**

- Bind allocated, unallocated, tax and reference totals and balances to source currency for Receive and destination otherwise.

**Steps**

1. Label base amounts and difference in company currency and paid and received in respective ledger currencies.
2. Bind allocated, unallocated, tax and reference totals and balances to source currency for Receive and destination otherwise.
3. Describe rates in company units per account unit.

**Evidence** [payment_entry.js L355–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L355-L421) `<module>`

---

<a id="e-acc-pay-414"></a>

### E-ACC-PAY-414 · Direction reset

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Without a party default Receive to Customer and Pay to Supplier. On transfer clear party, type, both ledgers, references, total allocation and party name. Otherwise rerun existing party and mode handlers. Mode lookup sets destination on Receive or source otherwise. Mode lookup requires company even before returning for an empty mode. Check company select access, one visible exact mode name and select access on the returned ledger. Take a single default from the company and mode child without an explicit order.

**Conditions**

- Without a party default Receive to Customer and Pay to Supplier.
- Otherwise rerun existing party and mode handlers.
- Mode lookup sets destination on Receive or source otherwise.

**Steps**

1. Without a party default Receive to Customer and Pay to Supplier.
2. On transfer clear party, type, both ledgers, references, total allocation and party name.
3. Otherwise rerun existing party and mode handlers.
4. Mode lookup sets destination on Receive or source otherwise.

**Refused when**

- Require the company before looking up the mode.
- Deny selection without company access.
- Reject an invisible mode and identify it.
- Request a bank or cash default on the mode if the ledger is missing.
- Deny selection if the returned ledger is inaccessible.

**Evidence** [payment_entry.js L439–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L439-L473) `<module>`; [payment_entry.js L1940–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1940-L1951) `<module>`; [accounts.js L271–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L271-L293) `<module>`; [sales_invoice.py L3047–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3047-L3076) `get_bank_cash_account`

---

<a id="e-acc-pay-415"></a>

### E-ACC-PAY-415 · Type change

`validation` · trigger `client` · applies to Payment Entry · confidence high

Clear unregistered types and reject listing supported types. Use employee search for Employee, party search for Customer or Supplier and company filter for Shareholder. If a party exists clear it, ledgers, currencies, references and allocated total.

**Conditions**

- Clear unregistered types and reject listing supported types.
- If a party exists clear it, ledgers, currencies, references and allocated total.

**Steps**

1. Clear unregistered types and reject listing supported types.
2. Use employee search for Employee, party search for Customer or Supplier and company filter for Shareholder.
3. If a party exists clear it, ledgers, currencies, references and allocated total.

**Refused when**

- Clear unregistered types and reject listing supported types.

**Evidence** [payment_entry.js L475–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L475-L514) `<module>`

---

<a id="e-acc-pay-416"></a>

### E-ACC-PAY-416 · Party change

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Clear existing contact details. With direction, type, party and company require posting date or warn, clear party and stop. Fetch employee contact and party defaults while suppressing ledger events. Set party account and currency on receipt source or payment destination, party name, clear references and withholding rows and refresh labels. Release suppression, apply supplied party and company bank links with automatic selection flag, then fetch both rates.

**Conditions**

- With direction, type, party and company require posting date or warn, clear party and stop.
- Fetch employee contact and party defaults while suppressing ledger events.
- Release suppression, apply supplied party and company bank links with automatic selection flag, then fetch both rates.

**Steps**

1. Clear existing contact details.
2. With direction, type, party and company require posting date or warn, clear party and stop.
3. Fetch employee contact and party defaults while suppressing ledger events.
4. Set party account and currency on receipt source or payment destination, party name, clear references and withholding rows and refresh labels.
5. Release suppression, apply supplied party and company bank links with automatic selection flag, then fetch both rates.

**Evidence** [payment_entry.js L516–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L516-L602) `<module>`

---

<a id="e-acc-pay-417"></a>

### E-ACC-PAY-417 · Withholding toggle

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

On disabling withholding clear category. When enabling for Customer or Supplier fetch party category. Clear withholding entries on either change.

**Conditions**

- When enabling for Customer or Supplier fetch party category.

**Steps**

1. On disabling withholding clear category.
2. When enabling for Customer or Supplier fetch party category.
3. Clear withholding entries on either change.

**Evidence** [payment_entry.js L604–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L604-L613) `<module>`

---

<a id="e-acc-pay-418"></a>

### E-ACC-PAY-418 · Account change

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Ignore automatic party-ledger events. Synchronize company bank and with date and account fetch ledger details. On currency change clear bank-side amount if opposite party amount exists. Set currency, require number and date for Bank on Pay source or Receive target and rederive absent bank amount from party. Pay source reruns paid handler. Receive destination mirrors paid and available rate for equal currencies or runs received handler otherwise. Refresh rates and labels.

**Conditions**

- Synchronize company bank and with date and account fetch ledger details.
- On currency change clear bank-side amount if opposite party amount exists.
- Set currency, require number and date for Bank on Pay source or Receive target and rederive absent bank amount from party.
- Receive destination mirrors paid and available rate for equal currencies or runs received handler otherwise.

**Steps**

1. Ignore automatic party-ledger events.
2. Synchronize company bank and with date and account fetch ledger details.
3. On currency change clear bank-side amount if opposite party amount exists.
4. Set currency, require number and date for Bank on Pay source or Receive target and rederive absent bank amount from party.
5. Pay source reruns paid handler.
6. Receive destination mirrors paid and available rate for equal currencies or runs received handler otherwise.
7. Refresh rates and labels.

**Evidence** [payment_entry.js L615–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L615-L726) `<module>`

---

<a id="e-acc-pay-419"></a>

### E-ACC-PAY-419 · Current rates

`calculation` · trigger `client` · applies to Payment Entry · confidence high

On currency changes with company and currency, query conversion into company currency at posting date. Posting date changes rerun both lookups. Round response at the applicable rate field precision. A missing response converts to zero. The rate source follows [E-ACC-PAY-522](/kb/rules/e-acc-pay-5/#e-acc-pay-522) and [E-ACC-PAY-523](/kb/rules/e-acc-pay-5/#e-acc-pay-523). Browser numeric handling follows [E-ACC-PAY-533](/kb/rules/e-acc-pay-5/#e-acc-pay-533) and [E-ACC-PAY-534](/kb/rules/e-acc-pay-5/#e-acc-pay-534).

**Conditions**

- On currency changes with company and currency, query conversion into company currency at posting date.

**Steps**

1. On currency changes with company and currency, query conversion into company currency at posting date.
2. Posting date changes rerun both lookups.
3. Round response at the applicable rate field precision.

**Formula**

Displayed rate = rounded lookup result.

**Evidence** [payment_entry.js L728–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L728-L771) `<module>`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-420"></a>

### E-ACC-PAY-420 · Exchange edits

`calculation` · trigger `client` · applies to Payment Entry · confidence high

With a nonzero edited rate and corresponding amount set both base values to their product. For identical currencies mirror rate and amount, otherwise divide by opposite rate using one for missing domestic rate and skipping absent foreign rate. Recompute allocations. Source rate editing suppresses reciprocal resets. Lock each rate unless boot `allow_stale` converts to true. For a non-Guest session the boot value is the integer form of the Accounts Settings switch, which defaults on. Neither rate edit rounds the product or quotient explicitly.

**Conditions**

- With a nonzero edited rate and corresponding amount set both base values to their product.
- For identical currencies mirror rate and amount, otherwise divide by opposite rate using one for missing domestic rate and skipping absent foreign rate.
- Lock each rate unless boot `allow_stale` converts to true.

**Steps**

1. With a nonzero edited rate and corresponding amount set both base values to their product.
2. For identical currencies mirror rate and amount, otherwise divide by opposite rate using one for missing domestic rate and skipping absent foreign rate.
3. Recompute allocations.
4. Source rate editing suppresses reciprocal resets.
5. Lock each rate unless boot `allow_stale` converts to true.

**Settings**

- Boot `allow_stale` enables manual rates.

**Formula**

Opposite amount = edited side amount × rate ÷ opposite rate.

**Evidence** [payment_entry.js L773–833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L773-L833) `<module>`; [utils.js L144–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L144-L146) `<module>`; [boot.py L29–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L29-L40) `boot_session`; [accounts_settings.json L201–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L201-L209) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-421"></a>

### E-ACC-PAY-421 · Amount edits

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Multiply edited amount by its rate to set corresponding base. Only when opposite amount is absent mirror base, then use base directly for a domestic opposite or divide by available opposite rate. Paid changes additionally mirror amount, base and available rate for equal currencies unless deriving paid from received. Reallocate on paid edits for Receive and received edits for Pay, otherwise recompute unallocated.

**Conditions**

- Only when opposite amount is absent mirror base, then use base directly for a domestic opposite or divide by available opposite rate.
- Paid changes additionally mirror amount, base and available rate for equal currencies unless deriving paid from received.
- Reallocate on paid edits for Receive and received edits for Pay, otherwise recompute unallocated.

**Steps**

1. Multiply edited amount by its rate to set corresponding base.
2. Only when opposite amount is absent mirror base, then use base directly for a domestic opposite or divide by available opposite rate.
3. Paid changes additionally mirror amount, base and available rate for equal currencies unless deriving paid from received.
4. Reallocate on paid edits for Receive and received edits for Pay, otherwise recompute unallocated.

**Formula**

Base = amount × side rate.

**Evidence** [payment_entry.js L835–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L835-L898) `<module>`

---

<a id="e-acc-pay-422"></a>

### E-ACC-PAY-422 · Outstanding prompt

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Invoice and order buttons select separate searches. Default posting dates from 30 days before today through today, minimum amount zero and allocation enabled. Offer due dates, maximum and available dimensions. Validate, copy cost center and request results.

**Conditions**

- Default posting dates from 30 days before today through today, minimum amount zero and allocation enabled.

**Steps**

1. Invoice and order buttons select separate searches.
2. Default posting dates from 30 days before today through today, minimum amount zero and allocation enabled.
3. Offer due dates, maximum and available dimensions.
4. Validate, copy cost center and request results.

**Evidence** [payment_entry.js L900–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L900-L986) `<module>`

---

<a id="e-acc-pay-423"></a>

### E-ACC-PAY-423 · Filter bug

`validation` · trigger `client` · applies to Payment Entry · confidence high

The posting, due and advance checks all inspect the posting dates. Require an end when a start is supplied and identify the missing field. Reject a start later than end and ask for ordered dates. Equality and end alone pass.

**Conditions**

- Require an end when a start is supplied and identify the missing field.
- Reject a start later than end and ask for ordered dates.

**Steps**

1. The posting, due and advance checks all inspect the posting dates.
2. Require an end when a start is supplied and identify the missing field.
3. Reject a start later than end and ask for ordered dates.
4. Equality and end alone pass.

**Refused when**

- Require an end when a start is supplied and identify the missing field.
- Reject a start later than end and ask for ordered dates.

**Evidence** [payment_entry.js L988–1011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L988-L1011) `<module>`

---

<a id="e-acc-pay-424"></a>

### E-ACC-PAY-424 · Retrieval request

`integration` · trigger `client` · applies to Payment Entry · confidence high

Clear references before returning for absent party. Warn on first missing company, party type, party or direction without aborting the outer request. Send date, company, party identity, direction, party ledger, center and prompt filters with invoice or order mode and applicable advance flag. Retain allocation choice globally.

**Conditions**

- Clear references before returning for absent party.
- Warn on first missing company, party type, party or direction without aborting the outer request.
- Send date, company, party identity, direction, party ledger, center and prompt filters with invoice or order mode and applicable advance flag.

**Steps**

1. Clear references before returning for absent party.
2. Warn on first missing company, party type, party or direction without aborting the outer request.
3. Send date, company, party identity, direction, party ledger, center and prompt filters with invoice or order mode and applicable advance flag.
4. Retain allocation choice globally.

**Evidence** [payment_entry.js L1013–1055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1013-L1055) `<module>`; [payment_entry.js L1237–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1237-L1244) `<module>`

---

<a id="e-acc-pay-425"></a>

### E-ACC-PAY-425 · Outstanding suggestion

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Each returned voucher becomes a reference row carrying identity, due date, invoice and outstanding amounts, bill number, payment term and term balance, suggested allocation and ledger. The exchange rate is one when the party account is in company currency and the returned rate otherwise. Sales and purchase orders are left out of the positive and negative outstanding totals. For a Customer receipt, or a Supplier or Employee payment, a positive net fills an empty `paid_amount` and a negative net fills nothing. For every other direction and party combination, a negative net fills an empty `received_amount` with its size and a positive net fills nothing. Allocation then runs with `paid_amount` for Receive and `received_amount` otherwise, with the amount-changed flag false.

**Conditions**

- For Customer with Receive, or Supplier or Employee with Pay, only a positive net fills an amount (`paid_amount`).
- For all other combinations only a negative net fills an amount (`received_amount`).
- An amount already entered is never overwritten.

**Formula**

Net = sum of positive outstanding − sum of absolute negative outstanding, over non-order rows.

**Evidence** [payment_entry.js L1056–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1056-L1131) `<module>`; [payment_entry.js L874–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L874-L876) `<module>`; [payment_entry.js L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L895-L897) `<module>`; [payment_entry.js L1114–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1114-L1123) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-pay-426"></a>

### E-ACC-PAY-426 · Client allocated totals

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Await server allocation with numeric funds, change flag and global choice default false. Sum nonzero signed allocations and separately each allocation converted at source rate for Receive, target for Pay or one otherwise rounded at base paid precision. Take absolute sums then recompute unallocated.

**Conditions**

- Await server allocation with numeric funds, change flag and global choice default false.
- Sum nonzero signed allocations and separately each allocation converted at source rate for Receive, target for Pay or one otherwise rounded at base paid precision.

**Steps**

1. Await server allocation with numeric funds, change flag and global choice default false.
2. Sum nonzero signed allocations and separately each allocation converted at source rate for Receive, target for Pay or one otherwise rounded at base paid precision.
3. Take absolute sums then recompute unallocated.

**Formula**

Base total = absolute sum of individually rounded products.

**Evidence** [payment_entry.js L1133–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1133-L1165) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-427"></a>

### E-ACC-PAY-427 · Client remainder

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Default to zero. With a party use base paid plus nonexchange deductions for Receive or base received less those deductions for Pay. Only if this exceeds base allocation subtract base allocation and included base taxes signed positive for Add and negative otherwise, then divide by source or target respectively. Trigger difference even if result is negative.

**Conditions**

- With a party use base paid plus nonexchange deductions for Receive or base received less those deductions for Pay.
- Only if this exceeds base allocation subtract base allocation and included base taxes signed positive for Add and negative otherwise, then divide by source or target respectively.
- Trigger difference even if result is negative.

**Steps**

1. Default to zero.
2. With a party use base paid plus nonexchange deductions for Receive or base received less those deductions for Pay.
3. Only if this exceeds base allocation subtract base allocation and included base taxes signed positive for Add and negative otherwise, then divide by source or target respectively.
4. Trigger difference even if result is negative.

**Formula**

Remainder = (adjusted base − base allocation − signed included taxes) ÷ party rate.

**Evidence** [payment_entry.js L1167–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1167-L1201) `<module>`; [payment_entry.js L1953–1966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1953-L1966) `<module>`

---

<a id="e-acc-pay-428"></a>

### E-ACC-PAY-428 · Client imbalance

`calculation` · trigger `client` · applies to Payment Entry · confidence high

On unallocated changes combine base allocation with unallocated times source rate on Receive or target otherwise. Use party less base received on Receive, base paid less party on Pay or base paid less base received otherwise. Subtract all deductions and add full base taxes, then refresh visibility.

**Conditions**

- On unallocated changes combine base allocation with unallocated times source rate on Receive or target otherwise.
- Use party less base received on Receive, base paid less party on Pay or base paid less base received otherwise.

**Steps**

1. On unallocated changes combine base allocation with unallocated times source rate on Receive or target otherwise.
2. Use party less base received on Receive, base paid less party on Pay or base paid less base received otherwise.
3. Subtract all deductions and add full base taxes, then refresh visibility.

**Formula**

Displayed difference = directional balance − deductions + base taxes.

**Evidence** [payment_entry.js L1203–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1203-L1235) `<module>`

---

<a id="e-acc-pay-429"></a>

### E-ACC-PAY-429 · Reference change

`validation` · trigger `client` · applies to Payment Entry · confidence high

Ignore missing type. Validate supplied row or iterate vouchers. For Customer outside sales order, sales invoice, journal and dunning clear `reference_doctype` and report allowed types. For Supplier outside purchase order, purchase invoice and journal clear `against_voucher_type` and report choices.

**Steps**

1. Ignore missing type.
2. Validate supplied row or iterate vouchers.
3. For Customer outside sales order, sales invoice, journal and dunning clear `reference_doctype` and report allowed types.
4. For Supplier outside purchase order, purchase invoice and journal clear `against_voucher_type` and report choices.

**Refused when**

- For Customer outside sales order, sales invoice, journal and dunning clear `reference_doctype` and report allowed types.
- For Supplier outside purchase order, purchase invoice and journal clear `against_voucher_type` and report choices.

**Edge cases**

- For a Supplier a disallowed type is reported but the code clears `against_voucher_type`, which is not a field of the reference row, so the invalid type stays in the grid.
- The bulk path walks `vouchers`, which the form does not have; only the single-row check runs in practice.

**Evidence** [payment_entry.js L1246–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1246-L1286) `<module>`; [payment_entry.js L1830–1834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1830-L1834) `<module>`

---

<a id="e-acc-pay-430"></a>

### E-ACC-PAY-430 · Browser exchange deduction

`calculation` · trigger `client` · applies to Payment Entry · confidence high

On validation or either base change wait for pending requests. Default each missing base amount to zero and round paid less received at deduction precision. If zero clear and remove the first exchange row if present. Otherwise reuse the first or add a flagged deduction with company exchange account or a company-filtered prompt and company cost center. Set its amount, refresh deductions and recompute unallocated. The precision comes from the deduction amount metadata. See [E-ACC-PAY-533](/kb/rules/e-acc-pay-5/#e-acc-pay-533) and [E-ACC-PAY-534](/kb/rules/e-acc-pay-5/#e-acc-pay-534) for browser precision and rounding. Clearing the amount allows the removal check to pass and removal recalculates the remainder. Only creation sets ledger and center. The prompt restricts account choices to the company. The creation branch has no separate missing-account exit after the prompt resolves.

**Conditions**

- Validation awaits the update. Either base field change also starts it.
- A rounded zero removes only an existing first flagged row. A nonzero amount creates a row only when none is flagged.

**Settings**

- Company `exchange_gain_loss_account` supplies the ledger.

**Formula**

Exchange amount = round((base paid or zero) − (base received or zero), deduction amount precision).

**Evidence** [payment_entry.js L1292–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1292-L1343) `<module>`; [payment_entry.js L270–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L270-L272) `<module>`; [payment_entry.js L1978–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1978-L2000) `<module>`; [payment_entry.js L1923–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1923-L1937) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-431"></a>

### E-ACC-PAY-431 · Browser write-off

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Round the difference amount at deduction precision and stop when it is zero, before any company lookup. Otherwise fetch the company `write_off_account`, prompting for a company account when it is blank, and stop if there is still none. Reuse the first deduction on that account or create one with the default cost center. Add the rounded difference and recalculate the unallocated amount.

**Conditions**

- A zero rounded difference does nothing and fetches nothing.
- Without a write-off account from the company or the prompt nothing is added.
- Reuse the first matching deduction or create one with the default cost center.

**Steps**

1. Round the difference and stop when zero.
2. Resolve the write-off account.
3. Add the difference to the matching deduction and recalculate.

**Settings**

- Company `write_off_account` supplies the adjustment ledger.

**Formula**

New deduction = previous amount + rounded difference.

**Evidence** [payment_entry.js L1345–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1345-L1367) `<module>`; [payment_entry.js L1968–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1968-L2000) `<module>`

---

<a id="e-acc-pay-432"></a>

### E-ACC-PAY-432 · Bank selection precedence

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Ignore ledger-driven bank changes and consume automatic fill flag once. For Pay or Receive with bank fetch details, ignoring stale callbacks if bank, company, direction or mode changed. Set bank name and number. Manual selection or absent mode sets Pay source or Receive destination. Automatic selection with mode first checks company mode default and only replaces ledger when absent.

**Conditions**

- For Pay or Receive with bank fetch details, ignoring stale callbacks if bank, company, direction or mode changed.
- Automatic selection with mode first checks company mode default and only replaces ledger when absent.

**Steps**

1. Ignore ledger-driven bank changes and consume automatic fill flag once.
2. For Pay or Receive with bank fetch details, ignoring stale callbacks if bank, company, direction or mode changed.
3. Set bank name and number.
4. Manual selection or absent mode sets Pay source or Receive destination.
5. Automatic selection with mode first checks company mode default and only replaces ledger when absent.

**Evidence** [payment_entry.js L1369–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1369-L1433) `<module>`

---

<a id="e-acc-pay-433"></a>

### E-ACC-PAY-433 · Ledger to bank

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

With company and Pay source or Receive destination seek enabled bank by company and ledger. Discard response if ledger, bank, company or direction changed. Set matching link under a temporary recursion guard.

**Conditions**

- With company and Pay source or Receive destination seek enabled bank by company and ledger.
- Discard response if ledger, bank, company or direction changed.

**Steps**

1. With company and Pay source or Receive destination seek enabled bank by company and ledger.
2. Discard response if ledger, bank, company or direction changed.
3. Set matching link under a temporary recursion guard.

**Evidence** [payment_entry.js L1435–1474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1435-L1474) `<module>`

---

<a id="e-acc-pay-434"></a>

### E-ACC-PAY-434 · Tax templates

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

For Supplier choose purchase template and Customer sales template. Without selection stop. On successful retrieval translate On Net Total to On Paid Amount, replace taxes then recompute tax and unallocated balance. Require select rights on the named template. Only sales and purchase tax templates are accepted. Return tax children in document order after stripping framework defaults and child linkage fields.

**Conditions**

- Without selection stop.

**Steps**

1. For Supplier choose purchase template and Customer sales template.
2. Without selection stop.
3. On successful retrieval translate On Net Total to On Paid Amount, replace taxes then recompute tax and unallocated balance.

**Refused when**

- Deny access if template selection is forbidden.
- Reject an unsupported master type as an invalid tax template.

**Evidence** [payment_entry.js L1476–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1476-L1522) `<module>`; [accounts_controller.py L3890–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3890-L3902) `<module>`; [accounts_controller.py L3932–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3932-L3959) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-435"></a>

### E-ACC-PAY-435 · Browser tax initialization

`defaulting` · trigger `client` · applies to Payment Entry · confidence high

Rate, tax amount, reference index, inclusion or charge type edits and removals recalculate taxes then unallocated. Validate each charge and inclusion, zero totals and fractions and clear non-Actual amounts. Set initial paid after tax to base paid within the loop then derive exclusive value and compute taxes. With no rows the initialization loop leaves the paid-after-tax value alone, but calculation still clears both tax totals.

**Conditions**

- Set initial paid after tax to base paid within the loop then derive exclusive value and compute taxes.

**Steps**

1. Rate, tax amount, reference index, inclusion or charge type edits and removals recalculate taxes then unallocated.
2. Validate each charge and inclusion, zero totals and fractions and clear non-Actual amounts.
3. Set initial paid after tax to base paid within the loop then derive exclusive value and compute taxes.

**Edge cases**

- No handler recomputes charges when `add_deduct_tax`, `account_head` or `paid_amount` changes, so the browser totals can stay stale until another tax field changes or the server recalculates on save.

**Evidence** [payment_entry.js L1524–1550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1524-L1550) `<module>`; [payment_entry.js L1881–1911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1881-L1911) `<module>`; [payment_entry.js L1682–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1682-L1685) `<module>`; [payment_entry.js L1555–1558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1555-L1558) `<module>`; [payment_entry.js L1676–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1676-L1678) `<module>`

---

<a id="e-acc-pay-436"></a>

### E-ACC-PAY-436 · Charge dependency

`validation` · trigger `client` · applies to Payment Entry · confidence high

Default missing description from account head excluding its last spaced-hyphen component. Without type but with reference, rate or amount clear all three and require type. For Actual, net or paid methods clear any reference and reject it as inappropriate. For dependent methods on first row clear type and reject missing predecessor. Otherwise default absent index to preceding row or clear an index at least current and reject it. Each error invalidates and refreshes taxes.

**Conditions**

- Without type but with reference, rate or amount clear all three and require type.
- For Actual, net or paid methods clear any reference and reject it as inappropriate.
- For dependent methods on first row clear type and reject missing predecessor.
- Otherwise default absent index to preceding row or clear an index at least current and reject it.

**Steps**

1. Default missing description from account head excluding its last spaced-hyphen component.
2. Without type but with reference, rate or amount clear all three and require type.
3. For Actual, net or paid methods clear any reference and reject it as inappropriate.
4. For dependent methods on first row clear type and reject missing predecessor.
5. Otherwise default absent index to preceding row or clear an index at least current and reject it.
6. Each error invalidates and refreshes taxes.

**Refused when**

- Without type but with reference, rate or amount clear all three and require type.
- For Actual, net or paid methods clear any reference and reject it as inappropriate.
- For dependent methods on first row clear type and reject missing predecessor.
- If the reference index for a dependent charge is at least the current index, clear the reference and tell the user to choose an earlier charge.

**Evidence** [payment_entry.js L1552–1594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1552-L1594) `<module>`

---

<a id="e-acc-pay-437"></a>

### E-ACC-PAY-437 · Browser inclusion

`validation` · trigger `client` · applies to Payment Entry · confidence high

Reject included Actual and identify its row. For included previous amount require inclusion of referenced row or report it. For included previous total reject any excluded row through the referenced index and specify the range.

**Conditions**

- Reject included Actual and identify its row.
- For included previous amount require inclusion of referenced row or report it.
- For included previous total reject any excluded row through the referenced index and specify the range.

**Steps**

1. Reject included Actual and identify its row.
2. For included previous amount require inclusion of referenced row or report it.
3. For included previous total reject any excluded row through the referenced index and specify the range.

**Refused when**

- Reject included Actual and identify its row.
- For included previous amount require inclusion of referenced row or report it.
- For included previous total reject any excluded row through the referenced index and specify the range.

**Edge cases**

- The two previous-row branches read `this.frm`, but the check is invoked as `frm.events.validate_inclusive_tax`, and `frm.events` is a plain handler map with no `frm` member. As written, marking a previous-row charge as included raises a script error before the intended message can be shown.

**Evidence** [payment_entry.js L1596–1632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1596-L1632) `<module>`; [payment_entry.js L1532–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1532-L1533) `<module>`; [form.js L79–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/form.js#L79-L79) `<module>`

---

<a id="e-acc-pay-438"></a>

### E-ACC-PAY-438 · Browser inclusive base

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Skip without included charges. For included rows use percentage ratio on paid basis or multiply it by referenced tax or cumulative fraction for prior amount or total. Otherwise contribute zero. Negate Deduct. Accumulate from one and divide base paid by running cumulative fraction after each row.

**Conditions**

- Skip without included charges.
- Otherwise contribute zero.
- Accumulate from one and divide base paid by running cumulative fraction after each row.

**Steps**

1. Skip without included charges.
2. For included rows use percentage ratio on paid basis or multiply it by referenced tax or cumulative fraction for prior amount or total.
3. Otherwise contribute zero.
4. Negate Deduct.
5. Accumulate from one and divide base paid by running cumulative fraction after each row.

**Formula**

Exclusive = base paid ÷ (1 + signed fraction sum).

**Evidence** [payment_entry.js L1634–1680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1634-L1680) `<module>`

---

<a id="e-acc-pay-439"></a>

### E-ACC-PAY-439 · Browser tax totals

`calculation` · trigger `client` · applies to Payment Entry · confidence high

The browser resets both tax totals and stores Actual amounts rounded at tax amount precision by index. Subtract each computed Actual from its indexed amount and add the residual back only if this Actual is the last row overall. Store the result for each charge in `base_tax_amount` before negating Deduct for the running total. Start with paid after tax, round each successive signed total at that row’s total precision and copy it to `base_total`. For Pay add the signed charge directly when its currency matches the destination, otherwise divide by target rate. For Receive compare with source currency and divide mismatches by source rate. Other directions leave the party sum zero. Add pre-sign base charges independently and refresh the grid and both totals after each row. This pass leaves `tax_amount` unchanged.

**Conditions**

- Tax application has initialized charges and computed the exclusive basis.
- Only a last-row Actual receives a residual. Only Pay and Receive accumulate party taxes.

**Refused when**

- Reject first-row charges referencing predecessors.

**Formula**

Row total = round(previous total or initial paid after tax, plus signed charge, at row total precision). Base taxes = sum of pre-sign charges.

**Evidence** [payment_entry.js L1682–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1682-L1744) `<module>`; [payment_entry.js L1524–1528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1524-L1528) `<module>`; [payment_entry.js L1746–1772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1746-L1772) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-440"></a>

### E-ACC-PAY-440 · Browser tax basis

`calculation` · trigger `client` · applies to Payment Entry · confidence high

Reject first-row charges referencing predecessors. Round Actual to tax amount precision or multiply paid after tax, referenced tax amount or referenced total by percentage ratio for respective types. Unknown types contribute zero. Only Actual uses explicit amount precision. A previous-amount charge reads the referenced tax amount even if initialization reset it to zero. A previous-total charge uses the rounded signed running total.

**Conditions**

- Reject first-row charges referencing predecessors.
- Round Actual to tax amount precision or multiply paid after tax, referenced tax amount or referenced total by percentage ratio for respective types.

**Steps**

1. Reject first-row charges referencing predecessors.
2. Round Actual to tax amount precision or multiply paid after tax, referenced tax amount or referenced total by percentage ratio for respective types.
3. Unknown types contribute zero.

**Refused when**

- Reject first-row charges referencing predecessors.

**Formula**

Percentage tax = basis × rate ÷ 100.

**Evidence** [payment_entry.js L1746–1772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1746-L1772) `<module>`; [payment_entry.js L1530–1549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1530-L1549) `<module>`; [payment_entry.js L1707–1718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1707-L1718) `<module>`

---

<a id="e-acc-pay-441"></a>

### E-ACC-PAY-441 · Post-save suggestions

`integration` · trigger `client` · applies to Payment Entry · confidence high

If response contains matched requests show reference type, name, allocation and request. Accepting invokes matching and marks the form dirty without saving it again.

**Conditions**

- If response contains matched requests show reference type, name, allocation and request.
- Accepting invokes matching and marks the form dirty without saving it again.

**Evidence** [payment_entry.js L1774–1797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1774-L1797) `<module>`

---

<a id="e-acc-pay-442"></a>

### E-ACC-PAY-442 · Cancellation prompt

`validation` · trigger `client` · applies to Payment Entry · confidence high

Before cancellation fetch linked bank transactions. Proceed immediately without links. With links warn about automatic unlinking and abort if the user declines.

**Conditions**

- Before cancellation fetch linked bank transactions.
- Proceed immediately without links.
- With links warn about automatic unlinking and abort if the user declines.

**Steps**

1. Before cancellation fetch linked bank transactions.
2. Proceed immediately without links.
3. With links warn about automatic unlinking and abort if the user declines.

**Refused when**

- With links warn about automatic unlinking and abort if the user declines.

**Evidence** [payment_entry.js L1799–1827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1799-L1827) `<module>`

---

<a id="e-acc-pay-443"></a>

### E-ACC-PAY-443 · Manual reference

`calculation` · trigger `client` · applies to Payment Entry · confidence high

For complete reference identity fetch details using party identity and direction-specific party ledger and currency. Apply all returned fields and set allocation to lesser of unallocated and row outstanding. Recompute totals on allocation edits and removals.

**Steps**

1. For complete reference identity fetch details using party identity and direction-specific party ledger and currency.
2. Apply all returned fields and set allocation to lesser of unallocated and row outstanding.
3. Recompute totals on allocation edits and removals.

**Formula**

Allocation = minimum of unallocated and outstanding.

**Evidence** [payment_entry.js L1836–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1836-L1879) `<module>`

---

<a id="e-acc-pay-444"></a>

### E-ACC-PAY-444 · Withholding edits

`calculation` · trigger `client` · applies to Payment Entry · confidence high

On taxable amount or rate changes compute for draft rows immediately using cached category rounding. With category fetch `round_off_tax_amount` and repeat if changed. Round to zero places when enabled or withholding field precision otherwise. The category switch defaults off.

**Conditions**

- With category fetch `round_off_tax_amount` and repeat if changed.
- Round to zero places when enabled or withholding field precision otherwise.

**Steps**

1. On taxable amount or rate changes compute for draft rows immediately using cached category rounding.
2. With category fetch `round_off_tax_amount` and repeat if changed.
3. Round to zero places when enabled or withholding field precision otherwise.

**Settings**

- Tax Withholding Category `round_off_tax_amount` selects whole units.

**Formula**

Withheld = round(taxable amount × rate ÷ 100).

**Evidence** [payment_entry.js L1913–1921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1913-L1921) `<module>`; [utils.js L596–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L596-L627) `<module>`; [tax_withholding_category.json L74–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.json#L74-L79) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-445"></a>

### E-ACC-PAY-445 · Protect exchange deduction

`validation` · trigger `client` · applies to Payment Entry · confidence high

Prevent removal of a flagged exchange row with nonzero amount and explain the restriction. Recompute unallocated on amount changes and successful removal.

**Conditions**

- Prevent removal of a flagged exchange row with nonzero amount and explain the restriction.

**Refused when**

- Prevent removal of a flagged exchange row with nonzero amount and explain the restriction.

**Evidence** [payment_entry.js L1923–1938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L1923-L1938) `<module>`

---

<a id="e-acc-pay-446"></a>

### E-ACC-PAY-446 · Expand template

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_payment_terms` · applies to Payment Terms Template · confidence high

Return nothing without a template. Convert supplied name to text. Deny callers lacking template read permission. Otherwise expand each detail in template order using the same posting and bill dates and transaction and base totals.

**Conditions**

- Return nothing without a template.
- Otherwise expand each detail in template order using the same posting and bill dates and transaction and base totals.

**Steps**

1. Return nothing without a template.
2. Convert supplied name to text.
3. Deny callers lacking template read permission.
4. Otherwise expand each detail in template order using the same posting and bill dates and transaction and base totals.

**Refused when**

- Deny callers lacking template read permission.

**Evidence** [payment_terms_template.py L24–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_terms_template/payment_terms_template.py#L24-L31) `PaymentTermsTemplate`; [accounts_controller.py L4395–4425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4395-L4425) `<module>`

**Tests cited** `TestPaymentTermsTemplate.test_payment_terms_accept_date_objects`

---

<a id="e-acc-pay-447"></a>

### E-ACC-PAY-447 · Term principal

`calculation` · trigger `api:erpnext.controllers.accounts_controller.get_payment_term_details` · applies to Payment Term · confidence high

For a string term deny blank names or missing select rights. For an object deny missing `payment_term` attribute. Load a named term or copy the object’s term link. Copy description, portion, discount type and value, payment mode, date bases, credit intervals and discount validity. Multiply each numeric grand total by invoice portion divided by 100 and initialize each outstanding to the matching payment amount.

**Steps**

1. For a string term deny blank names or missing select rights.
2. For an object deny missing `payment_term` attribute.
3. Load a named term or copy the object’s term link.
4. Copy description, portion, discount type and value, payment mode, date bases, credit intervals and discount validity.
5. Multiply each numeric grand total by invoice portion divided by 100 and initialize each outstanding to the matching payment amount.

**Refused when**

- For a string term deny blank names or missing select rights.
- For an object deny missing `payment_term` attribute.

**Formula**

Scheduled amount = numeric invoice portion × corresponding total ÷ 100.

**Evidence** [payment_term.py L17–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.py#L17-L35) `PaymentTerm`; [accounts_controller.py L4429–4465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4429-L4465) `get_payment_term_details`

**Tests cited** `TestPaymentTermsTemplate.test_payment_term_details_accept_date_objects`, `TestPaymentTermsTemplate.test_payment_terms_accept_date_objects`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-448"></a>

### E-ACC-PAY-448 · Term dates

`calculation` · trigger `called-by:get_payment_term_details` · applies to Payment Term · confidence high

Prefer bill over posting date and skip dates without either. Add integer days to start or month end, or take month end after adding integer months. Clamp an earlier due date to start. An unknown due basis initially gives no date, but the comparison uses today for that value and sets a future start as due. For nonzero discounts apply the separate validity and basis without clamping, leaving unknown discount dates unset. For intervals try integer conversion, then truncate a numeric conversion toward zero, then use zero if neither works.

**Conditions**

- A bill or posting date is needed. A nonzero numeric discount enables the discount deadline calculation.

**Formula**

For a month interval take the last day of the month containing the start shifted by the integer month count. For a day interval add the integer day count to the start or its month end.

**Evidence** [payment_term.py L17–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term.py#L17-L35) `PaymentTerm`; [accounts_controller.py L4467–4500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4467-L4500) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestPaymentTermsTemplate.test_no_discount_date_without_discount`, `TestPaymentTermsTemplate.test_discount_date_generated_with_discount`, `TestPaymentTermsTemplate.test_payment_term_details_accept_date_objects`, `TestPaymentTermsTemplate.test_payment_terms_accept_date_objects`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-pay-449"></a>

### E-ACC-PAY-449 · Advance principal

`calculation` · trigger `on_update` · applies to Advance Payment Ledger Entry · confidence high

For a refreshed advance target (gate in [E-ACC-PAY-026](/kb/rules/e-acc-pay-1/#e-acc-pay-026)), the amounts of its linked advance ledger rows that are not delinked, for its company and exact type and name, are summed across all events. `advance_paid` is stored as the absolute value of that sum rounded at its precision, or zero. A returned currency is written to `party_account_currency` only if present, and the advance payment status is then recalculated.

**Conditions**

- When target type is registered for advances and refresh flags allow, sum linked advance amounts across events by company and exact target.
- Persist returned currency only if present and refresh advance status.

**Porting notes**

- The aggregate selects currency without grouping. Mixed currencies would be ambiguous.

**Formula**

Advance paid = round(absolute sum of active amounts).

**Evidence** [advance_payment_ledger_entry.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_payment_ledger_entry/advance_payment_ledger_entry.py#L32-L38) `AdvancePaymentLedgerEntry.on_update`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [utils.py L2324–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2330) `update_voucher_outstanding`; [accounts_controller.py L2804–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2831) `AccountsController`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestAdvancePaymentLedgerEntry.test_po_advance_paid_and_currency_with_payment`

---

<a id="e-acc-pay-450"></a>

### E-ACC-PAY-450 · Advance payment measure

`calculation` · trigger `called-by:PaymentRequest.update_reference_advance_payment_status` · applies to Payment Request · confidence high

For an advance document sum submitted request grand totals less outstanding for this exact target. When advance paid is nonzero and party currency differs from transaction currency convert it by party-to-company rate on transaction date divided by document conversion rate. If no such exchange rate is available stop and identify missing currencies and date. Use the greater of converted advance and numeric request payment without adding them.

**Conditions**

- When advance paid is nonzero and party currency differs from transaction currency convert it by party-to-company rate on transaction date divided by document conversion rate.
- If no such exchange rate is available stop and identify missing currencies and date.
- Use the greater of converted advance and numeric request payment without adding them.

**Steps**

1. For an advance document sum submitted request grand totals less outstanding for this exact target.
2. When advance paid is nonzero and party currency differs from transaction currency convert it by party-to-company rate on transaction date divided by document conversion rate.
3. If no such exchange rate is available stop and identify missing currencies and date.
4. Use the greater of converted advance and numeric request payment without adding them.

**Refused when**

- If no such exchange rate is available stop and identify missing currencies and date.

**Edge cases**

- The request net figure subtracts the outstanding amount (party currency) from the grand total (request currency) without conversion, so it mixes currencies for foreign-currency requests settled in company currency.
- A missing advance leaves the request net figure as the measure.

**Formula**

Paid measure = maximum of converted advance and request net.

**Evidence** [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`; [accounts_controller.py L2833–2862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2833-L2862) `AccountsController.set_advance_payment_status`

**Tests cited** `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_same_currency`, `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_multi_currency`

---

<a id="e-acc-pay-451"></a>

### E-ACC-PAY-451 · Order advance status

`state` · trigger `called-by:PaymentRequest.update_reference_advance_payment_status; also AccountsController.set_total_advance_paid` · applies to Payment Request · confidence high

The payment measure is the greater of the advance paid (`advance_paid`, converted as in [E-ACC-PAY-450](/kb/rules/e-acc-pay-4/#e-acc-pay-450)) and the numeric sum of submitted request grand totals less outstanding amounts for this order. When the measure is zero, a receivable order becomes Not Requested, or Requested when the request sum exists, and a payable order becomes Not Initiated, or Initiated. Otherwise the order is Fully Paid when the measure rounded at `grand_total` precision reaches `rounded_total`, or `grand_total` if that is empty, and Partially Paid if not. Only a changed status is saved, without touching the modified time, then status is refreshed and listeners are notified. The same calculation also runs after the advance total is recalculated from the advance ledger.

**Conditions**

- The source type is one of the advance document types, Sales Order (receivable) or Purchase Order (payable).
- A new status equal to the current one changes nothing.

**Steps**

1. Take the greater of the converted advance paid and the submitted request net sum.
2. Choose the zero-measure or nonzero-measure status.
3. Save and announce it only when it changed.

**Edge cases**

- For other source types the request does not trigger this update.

**Formula**

Payment measure = max(converted advance paid, sum(request grand total − request outstanding)).

**Evidence** [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`; [accounts_controller.py L2862–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2862-L2882) `AccountsController.set_advance_payment_status`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [accounts_controller.py L2816–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2816-L2831) `AccountsController.set_total_advance_paid`

**Tests cited** `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_same_currency`, `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_multi_currency`, `TestPaymentRequest.test_payment_cancel_process`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-pay-452"></a>

### E-ACC-PAY-452 · Journal events

`state` · trigger `called-by:JournalEntry.on_submit,JournalEntry.on_cancel,JournalEntry.on_trash` · applies to Journal Entry, Payment Order, Payment Request · confidence high

Journal submission updates requests after withholding and before schedule sync. Cancellation passes cancellation mode before schedule sync. On deletion after inherited cleanup clear matching payment references for linked orders.

**Conditions**

- Journal submission updates requests after withholding and before schedule sync.
- Cancellation passes cancellation mode before schedule sync.
- On deletion after inherited cleanup clear matching payment references for linked orders.

**Steps**

1. Journal submission updates requests after withholding and before schedule sync.
2. Cancellation passes cancellation mode before schedule sync.
3. On deletion after inherited cleanup clear matching payment references for linked orders.

**Evidence** [payment_order.py L336–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L336-L345) `update_payment_requests_from_journal_entry`; [payment_order.py L326–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L326-L333) `clear_payment_reference`; [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`; [journal_entry.py L333–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L354) `JournalEntry`

**Tests cited** `TestPaymentOrder.test_journal_entry_from_payment_order_updates_payment_request`, `TestPaymentOrder.test_partial_journal_entry_from_payment_order_updates_payment_request`

---

<a id="e-acc-pay-453"></a>

### E-ACC-PAY-453 · Payment candidates

`integration` · trigger `called-by:PaymentReconciliation.get_payment_entries` · applies to Payment Reconciliation · confidence high

In the default regional provider include submitted party payments, Receive for registered Receivable and Pay otherwise. Match respective source or destination ledger to selected account or to supplied advance ledger with separate booking. Return currency and rate from that side. Append matching order allocations with child identity first, then positive unallocated balances as separate candidates. The two queries also return name, date, remarks, selected ledger and separate booking flag. Order rows carry the order name and are not filtered on allocation sign. An order list restricts names when supplied.

**Conditions**

- In the default regional provider include submitted party payments, Receive for registered Receivable and Pay otherwise.
- Match respective source or destination ledger to selected account or to supplied advance ledger with separate booking.
- Append matching order allocations with child identity first, then positive unallocated balances as separate candidates.

**Steps**

1. In the default regional provider include submitted party payments, Receive for registered Receivable and Pay otherwise.
2. Match respective source or destination ledger to selected account or to supplied advance ledger with separate booking.
3. Return currency and rate from that side.
4. Append matching order allocations with child identity first, then positive unallocated balances as separate candidates.

**Evidence** [payment_reconciliation.py L190–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L190-L233) `PaymentReconciliation.get_payment_entries`; [accounts_controller.py L4178–4287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4178-L4287) `<module>`

**Tests cited** `TestPaymentReconciliation.test_payment_against_invoice`, `TestPaymentReconciliation.test_reconciliation_from_purchase_order_to_multiple_invoices`

---

<a id="e-acc-pay-454"></a>

### E-ACC-PAY-454 · Payment candidate filters

`integration` · trigger `called-by:PaymentReconciliation.get_payment_entries` · applies to Payment Reconciliation · confidence high

Restrict to company with optional name substring, inclusive payment date bounds and selected center. Require scalar dimensions exactly and list dimensions by membership allowing null and empty values unless strict. Apply truthy inclusive payment limits to unallocated amount even on order rows. Sort each query by posting date with supplied nonzero limit.

**Conditions**

- Restrict to company with optional name substring, inclusive payment date bounds and selected center.
- Require scalar dimensions exactly and list dimensions by membership allowing null and empty values unless strict.
- Sort each query by posting date with supplied nonzero limit.

**Steps**

1. Restrict to company with optional name substring, inclusive payment date bounds and selected center.
2. Require scalar dimensions exactly and list dimensions by membership allowing null and empty values unless strict.
3. Apply truthy inclusive payment limits to unallocated amount even on order rows.
4. Sort each query by posting date with supplied nonzero limit.

**Settings**

- System Settings `apply_strict_user_permissions` excludes empty dimension values.

**Evidence** [payment_reconciliation.py L190–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L190-L233) `PaymentReconciliation.get_payment_entries`; [accounts_controller.py L4289–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4289-L4335) `get_common_query`

**Tests cited** `TestPaymentReconciliation.test_filter_min_max`, `TestPaymentReconciliation.test_user_permission_on_accounting_dimension_filters_vouchers`

---

<a id="e-acc-pay-455"></a>

### E-ACC-PAY-455 · Concurrent changes

`validation` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

Use unadjusted as fallback for false unreconciled amount. For journals require the submitted parent and selected line for this account and party with blank, absent or order reference. For payments require submitted matching party. A selected child must match identity, blank or order or Employee Advance type and exact initial allocation. Only when no child was selected compare header unallocated and original balance rounded at unallocated precision. If lookup fails stop and request fresh payment data. The journal query selects the indicated side without comparing its value. The no-child comparison uses database rounding at unallocated precision. After a match refuse any raw negative allocation, then refuse an allocation above unadjusted after rounding both at the supplied truthy precision or System Settings currency precision.

**Conditions**

- Each ordinary allocation is checked. For payments use the header comparison only when the child identifier is absent.

**Steps**

1. Use unadjusted as fallback for false unreconciled amount.
2. For journals require the submitted parent and selected line for this account and party with blank, absent or order reference.
3. For payments require submitted matching party.
4. A selected child must match identity, blank or order or Employee Advance type and exact initial allocation. Only when no child was selected compare header unallocated and original balance rounded at unallocated precision.
5. If lookup fails stop and request fresh payment data.

**Refused when**

- If the lookup finds no matching voucher or line, the user is told the payment entry has been modified and must be fetched again.
- A negative allocated amount is refused.
- An allocated amount above the unadjusted amount after rounding is refused.

**Edge cases**

- The refusal for a changed voucher speaks of the payment entry even when the voucher is a journal.
- A selected payment reference row must still hold exactly the original amount; no rounding is applied to that comparison.

**Evidence** [payment_reconciliation.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L593-L594) `PaymentReconciliation.reconcile_allocations`; [utils.py L531–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L531-L533) `reconcile_against_document`; [utils.py L585–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L585-L654) `check_if_advance_entry_modified`; [utils.py L657–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L657-L662) `validate_allocated_amount`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-457"></a>

### E-ACC-PAY-457 · Journal row split

`calculation` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

If the opposite account amount exists change side and negate both allocation and unadjusted amount. For partial use allocate base at row exchange rate rounded at side precision, leaving original less allocated in both currencies and rounding base residual. For full use remove the old row and reuse original base at its position. Copy row values to a submitted target row, zero opposite side, retain original advance identity for advance types and suppress edit checks and implicit repost. Save ignoring permissions. The account residual uses unadjusted less allocation without additional rounding. The new row stringifies the opposing account and advance marker. Suppress the individual save only if requested.

**Conditions**

- If the opposite account amount exists change side and negate both allocation and unadjusted amount.

**Steps**

1. If the opposite account amount exists change side and negate both allocation and unadjusted amount.
2. For partial use allocate base at row exchange rate rounded at side precision, leaving original less allocated in both currencies and rounding base residual.
3. For full use remove the old row and reuse original base at its position.
4. Copy row values to a submitted target row, zero opposite side, retain original advance identity for advance types and suppress edit checks and implicit repost.
5. Save ignoring permissions.

**Formula**

Partial base remainder = round(original base − round(allocation × row rate)).

**Evidence** [payment_reconciliation.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L593-L594) `PaymentReconciliation.reconcile_allocations`; [utils.py L537–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L537-L543) `reconcile_against_document`; [utils.py L665–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L665-L739) `update_reference_in_journal_entry`

**Tests cited** `TestPaymentReconciliation.test_journal_against_invoice`, `TestPaymentReconciliation.test_negative_debit_or_credit_journal_against_invoice`

---

<a id="e-acc-pay-458"></a>

### E-ACC-PAY-458 · Payment reference split

`state` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

Append a submitted target reference one above maximum index or one if empty. Use supplied rate if difference is non-null else payment rate. Preserve difference, account and supplied target balances and derive effective date when separately booked. With source child reduce original by allocation at row precision before appending. Reject a negative rounded remainder and display the available amount. Carry source advance identity and request to new row only for advance types. Include the supplied dimensions. For separate booking use payment date by default or for Advance Payment Date. Reconciliation Date uses today. Oldest Of Invoice Or Advance reads the target posting date (transaction date for sales or purchase orders) but replaces an earlier date with payment date, effectively taking the later date when both exist.

**Conditions**

- Append a submitted target reference one above maximum index or one if empty.
- Use supplied rate if difference is non-null else payment rate.
- Preserve difference, account and supplied target balances and derive effective date when separately booked.
- With source child reduce original by allocation at row precision before appending.
- Reject a negative rounded remainder and display the available amount.
- Carry source advance identity and request to new row only for advance types.

**Steps**

1. Append a submitted target reference one above maximum index or one if empty.
2. Use supplied rate if difference is non-null else payment rate.
3. Preserve difference, account and supplied target balances and derive effective date when separately booked.
4. With source child reduce original by allocation at row precision before appending.
5. Reject a negative rounded remainder and display the available amount.
6. Carry source advance identity and request to new row only for advance types.

**Settings**

- Company `reconciliation_takes_effect_on` sets the effect date of the reference when the payment books advances separately: Advance Payment Date keeps the payment date, Reconciliation Date uses today, Oldest Of Invoice Or Advance uses the later of the target date and the payment date. Any other value keeps the payment date.

**Refused when**

- Reject a negative rounded remainder and display the available amount.

**Edge cases**

- A payment with unallocated money and no reference row gets the new row appended without reducing any existing row.

**Evidence** [payment_reconciliation.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L593-L594) `PaymentReconciliation.reconcile_allocations`; [utils.py L544–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L544-L555) `reconcile_against_document`; [utils.py L742–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L742-L791) `update_reference_in_payment_entry`; [utils.py L832–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L832-L846) `get_remaining_reference_amount`; [utils.py L849–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L849-L869) `get_reconciliation_effect_date`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`, `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`

---

<a id="e-acc-pay-459"></a>

### E-ACC-PAY-459 · Payment refresh after linking

`state` · trigger `called-by:PaymentReconciliation.reconcile_allocations` · applies to Payment Reconciliation · confidence high

Bypass submitted edit checks, remove empty rows, rebind party and fill defaults. Unless instructed to skip, refresh just the new target with explicit rate override for journals with a rate. Recalculate totals, process exchange journals with difference date, account, new index and dimensions, suppress repost and defer saving when requested.

**Conditions**

- Unless instructed to skip, refresh just the new target with explicit rate override for journals with a rate.
- Recalculate totals, process exchange journals with difference date, account, new index and dimensions, suppress repost and defer saving when requested.

**Steps**

1. Bypass submitted edit checks, remove empty rows, rebind party and fill defaults.
2. Unless instructed to skip, refresh just the new target with explicit rate override for journals with a rate.
3. Recalculate totals, process exchange journals with difference date, account, new index and dimensions, suppress repost and defer saving when requested.

**Evidence** [payment_reconciliation.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L593-L594) `PaymentReconciliation.reconcile_allocations`; [utils.py L544–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L544-L555) `reconcile_against_document`; [utils.py L793–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L793-L829) `update_reference_in_payment_entry`

**Tests cited** `TestPaymentReconciliation.test_exchange_gain_of_booked_invoice_row_not_rebooked_after_order_advance_reconciliation`

---

<a id="e-acc-pay-460"></a>

### E-ACC-PAY-460 · Journal exchange adjustment

`posting` · trigger `called-by:reconcile_against_document` · applies to Payment Reconciliation · confidence high

Only on submitted journals with arguments, process a row with difference account and a nonzero difference or exchange gain at currency precision. Prefer difference over gain, debit the party for positive and credit otherwise. Invert for payable unless the target is journal or payment. Skip already booked account, amount, journal and row combinations. Offset to difference account on supplied difference date or voucher date with dimensions, center and project.

**Conditions**

- Only on submitted journals with arguments, process a row with difference account and a nonzero difference or exchange gain at currency precision.
- Prefer difference over gain, debit the party for positive and credit otherwise.
- Invert for payable unless the target is journal or payment.
- Skip already booked account, amount, journal and row combinations.
- Offset to difference account on supplied difference date or voucher date with dimensions, center and project.

**Steps**

1. Only on submitted journals with arguments, process a row with difference account and a nonzero difference or exchange gain at currency precision.
2. Prefer difference over gain, debit the party for positive and credit otherwise.
3. Invert for payable unless the target is journal or payment.
4. Skip already booked account, amount, journal and row combinations.
5. Offset to difference account on supplied difference date or voucher date with dimensions, center and project.

**Edge cases**

- The exchange journal is skipped when one with the same account, amount, journal and referenced row already exists.
- After booking, the user is shown the exchange journal that was created.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for positive normal direction | Difference ledger for positive normal direction | Absolute exchange difference with indicated side inversions | Linked journal cancellation |

**Evidence** [payment_reconciliation.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L593-L594) `PaymentReconciliation.reconcile_allocations`; [utils.py L537–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L537-L543) `reconcile_against_document`; [accounts_controller.py L2163–2227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2227) `AccountsController.make_exchange_gain_loss_journal`

**Tests cited** `TestPaymentReconciliation.test_difference_amount_via_journal_entry`, `TestPaymentReconciliation.test_difference_amount_via_negative_debit_or_credit_journal_entry`

---

<a id="e-acc-pay-461"></a>

### E-ACC-PAY-461 · Clear journal references and pair exchange journals

`state` · trigger `on_submit` · applies to Unreconcile Payment · confidence high

Unlinking a reference runs journal cleanup, payment entry cleanup, ledger cleanup and invoice advance removal in that order. Journal cleanup finds journal rows below cancelled status pointing at the reference, narrowed to the selected voucher, and clears reference and advance voucher type and number on that journal's matching rows, stamping user and time and announcing the journals. Later, submitted system exchange journals are cancelled when they have exactly two rows naming both the reference and the voucher.

**Conditions**

- Exchange journal cancellation applies only when the reference is a sales invoice, purchase invoice, payment entry or journal entry.

**Steps**

1. Run the four cleanup routines for the reference and voucher.
2. Find journals whose rows point at the reference and submitted system exchange journals among them.
3. Cancel each one whose two rows contain both identities.

**Edge cases**

- The update of journal rows has no status filter of its own.
- A voucher that is not a journal matches no journal rows here.

**Evidence** [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1067-L1099) `remove_ref_doc_link_from_jv`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [unreconcile_payment.py L101–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L101-L102) `UnreconcilePayment.on_submit`

**Tests cited** `TestUnreconcilePayment.test_unreconcile_advance_from_journal_entry`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-462"></a>

### E-ACC-PAY-462 · Restore collected order advances

`state` · trigger `on_submit` · applies to Unreconcile Payment · confidence high

Take noncancelled Payment Entry children matching target and supplied payment name. For each with request, complete advance identity and nonzero allocation add allocation to the first submitted same-payment advance row for that request. If absent insert a submitted replacement at original index with allocation as outstanding and allocated, copying request, account and rate. Use rounded or grand order total in base if party currency equals company currency and document totals otherwise. Mark these transfers to preserve request settlement. No matches end payment processing. The first matching advance has no specified ordering. Party currency comes from the paid-from side on Receive and paid-to otherwise. A zero rounded total falls back to grand total.

**Conditions**

- For each with request, complete advance identity and nonzero allocation add allocation to the first submitted same-payment advance row for that request.
- If absent insert a submitted replacement at original index with allocation as outstanding and allocated, copying request, account and rate.
- Use rounded or grand order total in base if party currency equals company currency and document totals otherwise.

**Steps**

1. Take noncancelled Payment Entry children matching target and supplied payment name.
2. For each with request, complete advance identity and nonzero allocation add allocation to the first submitted same-payment advance row for that request.
3. If absent insert a submitted replacement at original index with allocation as outstanding and allocated, copying request, account and rate.
4. Use rounded or grand order total in base if party currency equals company currency and document totals otherwise.
5. Mark these transfers to preserve request settlement.

**Evidence** [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [utils.py L1109–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1205) `remove_ref_doc_link_from_pe`

**Tests cited** `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`

---

<a id="e-acc-pay-463"></a>

### E-ACC-PAY-463 · Release allocations

`state` · trigger `on_submit` · applies to Unreconcile Payment · confidence high

Reverse request allocations only for rows not transferred. Zero selected allocations and stamp audit metadata. For each payment recalculate amounts, temporarily restore each removed amount to reverse its advance posting, zero again, prune and check direction. If processing fails stop and advise manual payment cancellation. For submitted payments outside separate booking rebuild advance ledger rows from the general map ignoring permissions. Persist allocation totals, unallocated and audit metadata and refresh distinct source advances. After refreshing advances, announce the affected payments.

**Conditions**

- Reverse request allocations only for rows not transferred.
- If processing fails stop and advise manual payment cancellation.

**Steps**

1. Reverse request allocations only for rows not transferred.
2. Zero selected allocations and stamp audit metadata.
3. For each payment recalculate amounts, temporarily restore each removed amount to reverse its advance posting, zero again, prune and check direction.
4. If processing fails stop and advise manual payment cancellation.
5. For submitted payments outside separate booking rebuild advance ledger rows from the general map ignoring permissions.
6. Persist allocation totals, unallocated and audit metadata and refresh distinct source advances.

**Refused when**

- If processing fails stop and advise manual payment cancellation.

**Evidence** [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`; [utils.py L1207–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1283) `<module>`; [utils.py L1271–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1271-L1274) `remove_ref_doc_link_from_pe`

**Tests cited** `TestPaymentRequest.test_payment_request_on_unreconcile`, `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`, `TestUnreconcilePayment.test_01_unreconcile_invoice`

---

<a id="e-acc-pay-464"></a>

### E-ACC-PAY-464 · Unlink ledger identities

`posting` · trigger `on_submit` · applies to Unreconcile Payment · confidence high

After journal and payment cleanup, general ledger rows targeting the reference have their against fields cleared, live payment ledger rows targeting it are redirected to their own voucher, and live advance ledger rows naming it on either side are delinked, each narrowed to the voucher number when given and stamped with user and time. For a sales or purchase invoice the advance table rows naming that voucher are then deleted.

**Steps**

1. Clear general ledger against fields for the reference and voucher.
2. Point still-live payment ledger rows back at their own voucher.
3. Delink live advance ledger rows matching the reference.
4. Delete invoice advance rows naming the voucher.

**Edge cases**

- Ledger rows are changed in place; no reversing entries are posted.
- The general ledger update does not filter out cancelled rows.
- The advance rows are deleted directly and the invoice's advance total is not recalculated by this path.

**Evidence** [unreconcile_payment.py L101–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L101-L101) `UnreconcilePayment.on_submit`; [utils.py L989–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1040) `update_accounting_ledgers_after_reference_removal`; [utils.py L1043–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1043-L1057) `remove_ref_from_advance_section`; [utils.py L1063–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1063-L1064) `unlink_ref_doc_from_payment_entries`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`, `TestUnreconcilePayment.test_unreconcile_advance_from_journal_entry`

---

<a id="e-acc-pay-465"></a>

### E-ACC-PAY-465 · Refresh target

`state` · trigger `on_submit` · applies to Unreconcile Payment · confidence high

Without complete voucher identity stop. For configured advances refresh total advance paid and return. Otherwise require sales or purchase invoice or Fees and complete party identity. Query ledger outstanding with party and optional account and stop if absent. Persist first account-currency balance rounded at target precision, synchronize schedule on request, refresh dunnings with previous balance, update status and notify.

**Conditions**

- Without complete voucher identity stop.
- Otherwise require sales or purchase invoice or Fees and complete party identity.
- Query ledger outstanding with party and optional account and stop if absent.
- Persist first account-currency balance rounded at target precision, synchronize schedule on request, refresh dunnings with previous balance, update status and notify.

**Steps**

1. Without complete voucher identity stop.
2. For configured advances refresh total advance paid and return.
3. Otherwise require sales or purchase invoice or Fees and complete party identity.
4. Query ledger outstanding with party and optional account and stop if absent.
5. Persist first account-currency balance rounded at target precision, synchronize schedule on request, refresh dunnings with previous balance, update status and notify.

**Evidence** [unreconcile_payment.py L105–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L105-L112) `UnreconcilePayment.on_submit`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2372) `update_voucher_outstanding`

**Tests cited** `TestUnreconcilePayment.test_01_unreconcile_invoice`

---

<a id="e-acc-pay-466"></a>

### E-ACC-PAY-466 · Synchronize schedule to balance

`calculation` · trigger `on_cancel and called-by:update_voucher_outstanding` · applies to Payment Entry · confidence high

Only for submitted nonreturn documents with schedules, divide outstanding by conversion rate default one if party currency differs from transaction currency. Round schedule outstanding sum less converted balance at document outstanding precision. Positive gaps consume earliest due then lowest index outstanding into paid. Negative gaps reverse latest due and highest index first, exhausting paid across all terms before discounted. Cap each move by remaining gap and available field, round gap after each and stop at zero. Decrease term outstanding by signed move, increase selected field, decrease base outstanding by converted move rounded at term base outstanding precision and increase base paid only for paid moves, preserving modification time. Payment Entry cancellation does this once per distinct sales or purchase invoice pair after ledger reversal and advance delinking. A missing term date sorts as today. For a positive gap the signed move is the lesser of gap and outstanding, otherwise the greater of gap and negated available field. Skip a zero move. A zero or missing numeric conversion rate becomes one. A zero initial gap changes no terms. If a gap remains after the eligible fields are exhausted, this helper performs no additional correction.

**Conditions**

- Cancellation deduplicates invoice pairs. The helper also runs for explicit schedule refreshes and skips drafts, cancelled documents, returns and empty schedules.

**Steps**

1. Only for submitted nonreturn documents with schedules, divide outstanding by conversion rate default one if party currency differs from transaction currency.
2. Round schedule outstanding sum less converted balance at document outstanding precision.
3. Positive gaps consume earliest due then lowest index outstanding into paid.
4. Negative gaps reverse latest due and highest index first, exhausting paid across all terms before discounted.
5. Cap each move by remaining gap and available field, round gap after each and stop at zero.
6. Decrease term outstanding by signed move, increase selected field, decrease base outstanding by converted move rounded at term base outstanding precision and increase base paid only for paid moves, preserving modification time.

**Formula**

Gap = round(sum of term balances − converted document balance).

**Evidence** [payment_entry.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L594-L598) `PaymentEntry.sync_payment_schedules`; [utils.py L2375–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2421) `sync_payment_schedule_outstanding`; [payment_entry.py L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L390) `PaymentEntry.on_cancel`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [utils.py L2367–2368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2367-L2368) `update_voucher_outstanding`

**Tests cited** `TestPaymentReconciliation.test_journal_reconciliation_updates_payment_schedule`, `TestPaymentReconciliation.test_cancelling_journal_then_term_payment_keeps_schedule_rows_valid`, `TestPaymentReconciliation.test_unreconciling_discounted_payment_restores_payment_schedule`, `TestPaymentReconciliation.test_cancelling_journal_then_discounted_term_payment_keeps_schedule_rows_valid`, `TestPaymentReconciliation.test_foreign_currency_reconciliation_keeps_base_amounts_of_payment_schedule`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-467"></a>

### E-ACC-PAY-467 · Server tax references

`validation` · trigger `called-by:PaymentEntry.apply_taxes` · applies to Payment Entry · confidence high

Reject row links on Actual, net total or paid amount methods as unsupported. Reject prior-row methods on the first row for lack of predecessor. Reject a missing prior-row link and require a valid row index. Reject integer indices at least the current row and require an earlier row. Clear the rate for Actual.

**Conditions**

- Reject row links on Actual, net total or paid amount methods as unsupported.
- Reject prior-row methods on the first row for lack of predecessor.
- Reject a missing prior-row link and require a valid row index.
- Reject integer indices at least the current row and require an earlier row.

**Steps**

1. Reject row links on Actual, net total or paid amount methods as unsupported.
2. Reject prior-row methods on the first row for lack of predecessor.
3. Reject a missing prior-row link and require a valid row index.
4. Reject integer indices at least the current row and require an earlier row.
5. Clear the rate for Actual.

**Refused when**

- Reject row links on Actual, net total or paid amount methods as unsupported.
- Reject prior-row methods on the first row for lack of predecessor.
- Reject a missing prior-row link and require a valid row index.
- Reject integer indices at least the current row and require an earlier row.

**Evidence** [payment_entry.py L1965–1966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1965-L1966) `PaymentEntry.initialize_taxes`; [accounts_controller.py L3975–3997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3975-L3997) `validate_taxes_and_charges`

---

<a id="e-acc-pay-468"></a>

### E-ACC-PAY-468 · Repost eligibility

`validation` · trigger `called-by:PaymentEntry.on_update_after_submit` · applies to Payment Entry · confidence high

Reject Payment Entry when absent from distinct Repost Allowed Types and request enabling it through Accounts Settings. If submitted Sales Invoice Items with this payment name as parent have deferred revenue enabled, refuse repost and identify deferred documents. No purchase names are passed.

**Conditions**

- Reject Payment Entry when absent from distinct Repost Allowed Types and request enabling it through Accounts Settings.
- If submitted Sales Invoice Items with this payment name as parent have deferred revenue enabled, refuse repost and identify deferred documents.

**Steps**

1. Reject Payment Entry when absent from distinct Repost Allowed Types and request enabling it through Accounts Settings.
2. If submitted Sales Invoice Items with this payment name as parent have deferred revenue enabled, refuse repost and identify deferred documents.
3. No purchase names are passed.

**Settings**

- Accounts Settings allowed document types control repost.

**Refused when**

- Reject Payment Entry when absent from distinct Repost Allowed Types and request enabling it through Accounts Settings.
- If submitted Sales Invoice Items with this payment name as parent have deferred revenue enabled, refuse repost and identify deferred documents.

**Edge cases**

- The deferred-revenue query passes the payment's own name as a sales invoice parent, so it matches only if a sales invoice happened to share that name.

**Evidence** [payment_entry.py L283–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L283-L285) `PaymentEntry.validate_for_repost`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L470–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L470-L515) `<module>`

---

<a id="e-acc-pay-469"></a>

### E-ACC-PAY-469 · Company-restricted parties

`permission` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_party_details` · applies to Payment Entry · confidence high

Only with company and Customer or Supplier check company restrictions. When `restrict_to_companies` is set without a matching `allowed_companies` child for the party and company reject and identify the restricted master and company.

**Conditions**

- Only with company and Customer or Supplier check company restrictions.
- When `restrict_to_companies` is set without a matching `allowed_companies` child for the party and company reject and identify the restricted master and company.

**Refused when**

- When `restrict_to_companies` is set without a matching `allowed_companies` child for the party and company reject and identify the restricted master and company.

**Evidence** [payment_entry.py L2971–2971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2971-L2971) `get_party_details`; [party.py L230–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L230-L238) `validate_party_company`; [company_restriction.py L260–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L260-L270) `validate_masters_for_company`; [company_restriction.py L293–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L293-L312) `get_blocked_masters`

---

<a id="e-acc-pay-470"></a>

### E-ACC-PAY-470 · Ledger dispatch

`integration` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence medium

For a nonempty payment map outside cancellation run budget validation unless using legacy controller. Add dimension offsets, validate period and enabled accounts and process map. For more than one remaining row create payment ledger entries before saving general entries. Empty results do nothing. Reject exactly one surviving row and advise checking account choice. Cancellation routes directly to reversal. Ordinary payments process the map before dispatch even on cancellation, then again after offsets on forward posting. Separate advance posting uses the default of merging enabled, while its cancellation calls partial reversal directly. The legacy budget option defaults off, so the initial forward budget check normally runs.

**Conditions**

- For a nonempty payment map outside cancellation run budget validation unless using legacy controller.
- For more than one remaining row create payment ledger entries before saving general entries.
- Reject exactly one surviving row and advise checking account choice.

**Steps**

1. For a nonempty payment map outside cancellation run budget validation unless using legacy controller.
2. Add dimension offsets, validate period and enabled accounts and process map.
3. For more than one remaining row create payment ledger entries before saving general entries.
4. Empty results do nothing.
5. Reject exactly one surviving row and advise checking account choice.
6. Cancellation routes directly to reversal.

**Settings**

- Accounts Settings `use_legacy_budget_controller` bypasses this budget validator.

**Refused when**

- Reject exactly one surviving row and advise checking account choice.

**Open questions**

- Which additional budget policies and site-specific validators affect the generated ledger rows?

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L30–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L70) `make_gl_entries`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [general_ledger.py L30–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L51) `make_gl_entries`; [accounts_settings.json L626–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L626-L632) `<module>`

**Tests cited** `TestPaymentEntry.test_payment_entry_merges_gl_entries_with_same_account_head`, `TestPaymentEntry.test_payment_entry_does_not_merge_gl_entries_when_setting_disabled`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-pay-471"></a>

### E-ACC-PAY-471 · Payment ledger signs

`posting` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence high

For batch-company Receivable accounts use debit less credit and for Payable use credit less debit in both currencies. Default target type and number independently to the source. Copy company, party, account and currency, dates, voucher detail, project, center, book, remarks and dimensions. On cancellation negate both nets and initially mark delinked. For mutable ledgers delink originals matching company, account type and account, party identity and both voucher identities, including detail for partial cancellation. For immutable ledgers submit the reversal linked with the supplied reversal date or today. Mutable cancellation stamps the matched originals with current user and time and leaves the reversing entry delinked. Submit ignoring permissions with adjustment, repost and outstanding flags. The account type lookup covers all companies represented by the incoming general entries, without status or leaf filtering. Copy the posting and due dates and each configured dimension from that row.

**Conditions**

- The map contains a Receivable or Payable ledger belonging to a company in the batch.
- Only cancellation negates amounts. Immutability is off by default and changes delinking and dates.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Receivable debit increases outstanding | Payable credit increases outstanding | Directional net in base and account currency | Negate the signed amounts. Mutable books delink originals and reversal. Immutable books keep the reversal linked on the supplied date or today. |

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L51–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L51-L61) `make_gl_entries`; [utils.py L2163–2236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2236) `get_payment_ledger_entries`; [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`; [utils.py L2445–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2445-L2468) `delink_original_entry`; [general_ledger.py L755–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L767) `make_reverse_gl_entries`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`

**Tests cited** `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`, `TestPaymentEntry.test_advance_reverse_payment_reconciliation`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-472"></a>

### E-ACC-PAY-472 · Advance event rows

`posting` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence high

For an eligible receivable or payable line with an advance number, emit the advance before the ordinary row. Carry company, voucher and detail, target the advance and use the signed account net, negated on cancellation. Submit requires both effective target fields to match the source, otherwise use Adjustment. Employee Advance also takes the signed base net and available transaction rate. Initialize delinked from cancellation. On mutable cancellation delink originals matching both voucher pairs and event and change their event to Cancel. On immutable cancellation keep the reversing entry linked and use the supplied date or today. Mutable cancellation stamps the matched originals with current user and time and leaves the reversing entry delinked. Submit ignoring permissions with adjustment, repost and outstanding flags. Default missing target type and number independently to the source for the event comparison. Use debit less credit for Receivable, the opposite for Payable. Use the ledger currency and include each extra Employee Advance value only when nonnull. The advance cancellation lookup adds no detail filter even for partial cancellation.

**Conditions**

- The map contains a Receivable or Payable ledger belonging to a company in the batch. An advance number is required.
- Only cancellation negates amounts. Immutability is off by default and changes delinking and dates.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Debit increases the Receivable net and decreases the Payable net. | Credit increases the Payable net and decreases the Receivable net. | Signed account currency net plus the base net and nonnull transaction rate for Employee Advance. | Negate the signed amounts. Mutable books delink originals and reversal. Immutable books keep the reversal linked on the supplied date or today. |

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [utils.py L2237–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2237-L2287) `<module>`; [utils.py L2290–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2290-L2316) `create_payment_ledger_entry`; [utils.py L2163–2206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2206) `get_payment_ledger_entries`; [utils.py L2424–2443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2443) `delink_original_entry`; [general_ledger.py L755–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L767) `make_reverse_gl_entries`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

**Tests cited** `TestAdvancePaymentLedgerEntry.test_so_advance_paid_and_currency_with_payment`, `TestAdvancePaymentLedgerEntry.test_po_advance_paid_and_currency_with_payment`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-pay-474"></a>

### E-ACC-PAY-474 · Reverse general rows

`posting` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence high

Cancelling a payment reverses the ledger map rebuilt from the current document, not the stored general entries. Stored unreversed rows are read and locked only when no rows are supplied. With immutable ledger the reversal is dated on the supplied date or today. Reversing payment ledger rows are created first, then period, freeze and closing checks run. In mutable books a partial reversal marks originals matching company, ledger, party, both voucher identities and detail, and a full reversal marks by row names when all rows have names and otherwise every live row of the voucher. Each supplied row with a base or account amount is copied with debit and credit swapped in base, account and transaction currency, its name cleared and its remarks replaced by a cancellation note.

**Conditions**

- Cancellation with a nonempty map.

**Steps**

1. Create the reversing payment ledger rows.
2. Check the accounting period, freeze date and period closing.
3. Mark originals in mutable books.
4. Submit swapped copies of rows that have a base or account amount.

**Settings**

- Accounts Settings `enable_immutable_ledger` changes dating and cancellation markers.

**Edge cases**

- Rebuilt rows have no names, so a mutable full cancellation marks the whole voucher.
- If the document changed after posting, the reversing amounts come from the current document.
- Partial cancellation stamps matching rows with time and user even under immutability, but sets the cancelled mark only in mutable books.
- Rows carrying only transaction amounts are not submitted.
- A regional override can leave already posted rows out of the rebuilt map ([E-ACC-PAY-555](/kb/rules/e-acc-pay-5/#e-acc-pay-555)); those receive no reversing entry, so only the mutable whole-voucher cancel mark neutralises them.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credits | Original debits | All three currency representations | Swap sides and preserve audit history |

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [general_ledger.py L902–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L902-L911) `set_as_cancel`; [payment_entry.py L1532–1538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1538) `PaymentEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`

**Tests cited** `TestPaymentEntry.test_advance_reverse_payment_reconciliation`, `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`

---

<a id="e-acc-pay-475"></a>

### E-ACC-PAY-475 · Frozen reversal date

`validation` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence high

Unless an advance adjustment, check the supplied date or first posting date against company freeze. On or before `accounts_frozen_till_date` refuse users missing `role_allowed_for_frozen_entries` and always refuse Administrator, explaining the date restriction.

**Conditions**

- Unless an advance adjustment, check the supplied date or first posting date against company freeze.
- On or before `accounts_frozen_till_date` refuse users missing `role_allowed_for_frozen_entries` and always refuse Administrator, explaining the date restriction.

**Settings**

- Company `accounts_frozen_till_date` includes the cutoff and `role_allowed_for_frozen_entries` grants exceptions.

**Refused when**

- On or before `accounts_frozen_till_date` refuse users missing `role_allowed_for_frozen_entries` and always refuse Administrator, explaining the date restriction.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L770–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L770-L775) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`

---

<a id="e-acc-pay-476"></a>

### E-ACC-PAY-476 · Precision selection

`defaulting` · trigger `called-by:PaymentEntry.set_amounts,PaymentEntry.set_gain_or_loss` · applies to Payment Entry · confidence high

An explicit truthy field precision wins. For currency fields use configured currency precision if not null, else format precision, using currency-specific format when `use_number_format_from_currency` is active and a format exists. Other fields use `float_precision` or three. The separate ERP currency precision lookup uses nonblank `currency_precision` or `number_format` precision with two decimal places by default. Currency-specific formatting defaults off. A configured currency precision of zero remains valid.

**Conditions**

- For currency fields use configured currency precision if not null, else format precision, using currency-specific format when `use_number_format_from_currency` is active and a format exists.
- The separate ERP currency precision lookup uses nonblank `currency_precision` or `number_format` precision with two decimal places by default.

**Steps**

1. An explicit truthy field precision wins.
2. For currency fields use configured currency precision if not null, else format precision, using currency-specific format when `use_number_format_from_currency` is active and a format exists.
3. Other fields use `float_precision` or three.
4. The separate ERP currency precision lookup uses nonblank `currency_precision` or `number_format` precision with two decimal places by default.

**Settings**

- System Settings `use_number_format_from_currency` enables currency formats.
- Defaults `currency_precision`, `float_precision` and `number_format` supply precision.

**Evidence** [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `<module>`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [system_settings.json L730–735](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L730-L735) `<module>`

**Tests cited** `TestPaymentEntry.test_unallocated_amount_uses_party_currency_precision`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pay-477"></a>

### E-ACC-PAY-477 · Server numeric conversion

`calculation` · trigger `called-by:PaymentEntry.set_amounts,PaymentEntry.set_gain_or_loss` · applies to Payment Entry · confidence high

Numeric conversion removes string commas and treats null and ordinary conversion failures as zero. Without precision retain the float. With precision use specified method then system `rounding_method` then legacy banker rounding. Legacy scales by ten to the integer precision and rounds to eight places before nearest integer rounding. Exact halves at zero precision go to even and at other precisions go to the next greater integer. Undo scaling. Reject an unrecognized rounding method and identify it. The default system method is legacy banker rounding. At positive precision a negative exact half moves toward zero on the server. The browser rounds magnitude before restoring the sign as described in [E-ACC-PAY-534](/kb/rules/e-acc-pay-5/#e-acc-pay-534).

**Conditions**

- Without precision retain the float.
- With precision use specified method then system `rounding_method` then legacy banker rounding.
- Legacy scales by ten to the integer precision and rounds to eight places before nearest integer rounding.
- Reject an unrecognized rounding method and identify it.

**Steps**

1. Numeric conversion removes string commas and treats null and ordinary conversion failures as zero.
2. Without precision retain the float.
3. With precision use specified method then system `rounding_method` then legacy banker rounding.
4. Legacy scales by ten to the integer precision and rounds to eight places before nearest integer rounding.
5. Exact halves at zero precision go to even and at other precisions go to the next greater integer.
6. Undo scaling.
7. Reject an unrecognized rounding method and identify it.

**Settings**

- System Settings `rounding_method` selects legacy banker, banker or commercial.

**Refused when**

- Reject an unrecognized rounding method and identify it.

**Formula**

Rounded result = selected integer divided by scale in legacy mode.

**Evidence** [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1242–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1279) `<module>`; [system_settings.json L574–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L574-L580) `<module>`; [number_format.js L208–222](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L222) `<module>`

**Tests cited** `TestPaymentEntry.test_foreign_unallocated_amount_precision`

---

<a id="e-acc-pay-478"></a>

### E-ACC-PAY-478 · Alternative rounding

`calculation` · trigger `called-by:PaymentEntry.set_amounts,PaymentEntry.set_gain_or_loss` · applies to Payment Entry · confidence high

For banker rounding scale magnitude by ten to the precision and round to 12 places. Use even ties if distance from half is below scaled magnitude divided by two to power 52 and that tolerance is below half, otherwise nearest integer, then restore sign and scale. For commercial rounding add one signed floating point unit in the last place before rounding to requested places. For finite values where that unit reaches a quarter of the rounding step use exact decimal quantization with half away from zero instead. Zero returns zero. Scaling a nonzero value to zero at twelve places also returns zero. The commercial decimal branch quantizes the actual binary float value.

**Conditions**

- Use even ties if distance from half is below scaled magnitude divided by two to power 52 and that tolerance is below half, otherwise nearest integer, then restore sign and scale.
- For commercial rounding add one signed floating point unit in the last place before rounding to requested places.
- For finite values where that unit reaches a quarter of the rounding step use exact decimal quantization with half away from zero instead.

**Steps**

1. For banker rounding scale magnitude by ten to the precision and round to 12 places.
2. Use even ties if distance from half is below scaled magnitude divided by two to power 52 and that tolerance is below half, otherwise nearest integer, then restore sign and scale.
3. For commercial rounding add one signed floating point unit in the last place before rounding to requested places.
4. For finite values where that unit reaches a quarter of the rounding step use exact decimal quantization with half away from zero instead.
5. Zero returns zero.

**Formula**

Step = ten raised to negative precision.

**Evidence** [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [data.py L1282–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1337) `<module>`; [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `rounded`

---

<a id="e-acc-pay-479"></a>

### E-ACC-PAY-479 · Scheduler configuration bounds

`validation` · trigger `validate` · applies to Accounts Settings, Process Payment Reconciliation · confidence high

When `auto_reconciliation_job_trigger` changes, reject integer values outside 1 through 59 minutes and specify the range. Synchronize cron registration whenever `auto_reconcile_payments` is enabled. If `reconciliation_queue_size` changes, reject integer values outside 5 through 100 and display the bounds. Automatic reconciliation defaults off, the interval to 15 minutes and the queue size to five.

**Conditions**

- When `auto_reconciliation_job_trigger` changes, reject integer values outside 1 through 59 minutes and specify the range.
- Synchronize cron registration whenever `auto_reconcile_payments` is enabled.
- If `reconciliation_queue_size` changes, reject integer values outside 5 through 100 and display the bounds.

**Steps**

1. When `auto_reconciliation_job_trigger` changes, reject integer values outside 1 through 59 minutes and specify the range.
2. Synchronize cron registration whenever `auto_reconcile_payments` is enabled.
3. If `reconciliation_queue_size` changes, reject integer values outside 5 through 100 and display the bounds.

**Settings**

- Accounts Settings `auto_reconcile_payments` gates registration and the interval and queue fields limit dispatch.

**Refused when**

- When `auto_reconciliation_job_trigger` changes, reject integer values outside 1 through 59 minutes and specify the range.
- If `reconciliation_queue_size` changes, reject integer values outside 5 through 100 and display the bounds.

**Evidence** [process_payment_reconciliation.py L194–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L194-L199) `trigger_reconciliation_for_queued_docs`; [accounts_settings.py L164–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L164-L165) `AccountsSettings.validate`; [accounts_settings.py L188–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L188-L198) `AccountsSettings.validate_and_sync_auto_reconcile_config`; [accounts_settings.json L415–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L415-L420) `<module>`; [accounts_settings.json L517–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L517-L530) `<module>`

---

<a id="e-acc-pay-480"></a>

### E-ACC-PAY-480 · Journal navigation

`integration` · trigger `called-by:get_data` · applies to Payment Entry · confidence high

The payment dashboard links Journal Entry through `reference_name` instead of the default `payment_entry` field.

**Evidence** [payment_entry_dashboard.py L4–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry_dashboard.py#L4-L11) `get_data`

**Tests cited** `TestPaymentEntry.test_dashboard_shows_linked_exchange_gain_loss_journal`

---

<a id="e-acc-pay-481"></a>

### E-ACC-PAY-481 · Gateway navigation

`integration` · trigger `called-by:get_data` · applies to Payment Gateway Account · confidence high

Show requests through `payment_gateway_account` and subscription plans through `payment_gateway` on the gateway dashboard.

**Evidence** [payment_gateway_account_dashboard.py L1–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_gateway_account/payment_gateway_account_dashboard.py#L1-L6) `get_data`

---

<a id="e-acc-pay-482"></a>

### E-ACC-PAY-482 · Order navigation

`integration` · trigger `called-by:get_data` · applies to Payment Order · confidence high

Use `payment_order` as the shared link to payments and journals from the order dashboard.

**Evidence** [payment_order_dashboard.py L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order_dashboard.py#L1-L5) `get_data`

---

<a id="e-acc-pay-483"></a>

### E-ACC-PAY-483 · Request navigation

`integration` · trigger `called-by:get_data` · applies to Payment Request · confidence high

Show entries and orders under payments. Internal lookup uses references with `payment_request` for entries and `payment_order` for orders.

**Conditions**

- Internal lookup uses references with `payment_request` for entries and `payment_order` for orders.

**Open questions**

- The dashboard declares internal links through a `references` table, which this part of the code does not show on Payment Request itself; whether the counts ever appear could not be established.

**Evidence** [payment_request_dashboard.py L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request_dashboard.py#L4-L14) `get_data`

---

<a id="e-acc-pay-484"></a>

### E-ACC-PAY-484 · Term navigation

`integration` · trigger `called-by:get_data` · applies to Payment Term · confidence high

Use `payment_term` to link sales and purchase invoices and orders, quotations and payment terms templates.

**Evidence** [payment_term_dashboard.py L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_term/payment_term_dashboard.py#L4-L12) `get_data`

---
