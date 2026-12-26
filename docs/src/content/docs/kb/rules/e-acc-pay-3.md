---
title: "E-ACC-PAY: rules 241 to 360"
description: "Rule catalogue for Payments, reconciliation, payment requests and terms, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Payments, reconciliation, payment requests and terms](/kb/accounting/e-acc-pay/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pay-241"></a>

### E-ACC-PAY-241 · Dunning successor

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

If the payment has no previous version or the previous version was a draft, the validator checks for a settled successor to the linked dunning. A settled successor blocks payment and the error identifies both dunnings. The check is skipped for a previous version beyond draft. See [E-ACC-PAY-516](/kb/rules/e-acc-pay-5/#e-acc-pay-516) for the successor test.

**Conditions**

- The payment has a deduction with a dunning link. Rows without this link bypass the check.
- If the payment has no previous version or the previous version was a draft, the validator checks for a settled successor to the linked dunning.
- The check is skipped for a previous version beyond draft.

**Steps**

1. If the payment has no previous version or the previous version was a draft, the validator checks for a settled successor to the linked dunning.
2. A settled successor blocks payment and the error identifies both dunnings.
3. The check is skipped for a previous version beyond draft.

**Refused when**

- Only with no previous document or a prior draft, stop if a settled successor exists and report both dunnings.

**Evidence** [payment_entry.py L255–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L255-L261) `PaymentEntry.validate_dunning_deductions`; [payment_entry.py L208–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L208-L225) `PaymentEntry.validate_dunning_deductions`

---

<a id="e-acc-pay-242"></a>

### E-ACC-PAY-242 · Save matches

`state` · trigger `before_save` · applies to Payment Entry · confidence high

Before saving, invoke the response helper to suggest matching requests for references lacking a request link.

**Conditions**

- Before saving, invoke the response helper to suggest matching requests for references lacking a request link.

**Evidence** [payment_entry.py L263–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L263-L264) `PaymentEntry.before_save`

---

<a id="e-acc-pay-243"></a>

### E-ACC-PAY-243 · Submit payment

`state` · trigger `on_submit` · applies to Payment Entry · confidence high

Reject a nonzero difference and require a balanced entry. Run withholding submission, update requests from references, update schedules and post ledgers. Force reference refresh, update linked dunnings, set status and refresh subscriptions.

**Conditions**

- Reject a nonzero difference and require a balanced entry.

**Steps**

1. Reject a nonzero difference and require a balanced entry.
2. Run withholding submission, update requests from references, update schedules and post ledgers.
3. Force reference refresh, update linked dunnings, set status and refresh subscriptions.

**Refused when**

- Reject a nonzero difference and require a balanced entry.

**Evidence** [payment_entry.py L266–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L266-L276) `PaymentEntry.on_submit`; [payment_entry.py L278–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L278-L281) `PaymentEntry.update_linked_dunnings`; [payment_entry.py L392–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L392-L397) `PaymentEntry.update_payment_requests`; [payment_entry.py L399–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L399-L400) `PaymentEntry.update_outstanding_amounts`

**Tests cited** `TestPaymentEntry.test_payment_against_sales_invoice_to_check_status`, `TestPaymentEntry.test_payment_entry_against_payment_terms`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-244"></a>

### E-ACC-PAY-244 · Submitted edits

`automation` · trigger `on_update_after_submit` · applies to Payment Entry · confidence high

Skip automatic repost under `ignore_reposting_on_reconciliation`. Otherwise ask for changed fields including references, taxes and deductions with empty field lists. Only when changes require repost check allowed voucher types and deferred accounting before reposting.

**Conditions**

- Skip automatic repost under `ignore_reposting_on_reconciliation`.
- Otherwise ask for changed fields including references, taxes and deductions with empty field lists.
- Only when changes require repost check allowed voucher types and deferred accounting before reposting.

**Steps**

1. Skip automatic repost under `ignore_reposting_on_reconciliation`.
2. Otherwise ask for changed fields including references, taxes and deductions with empty field lists.
3. Only when changes require repost check allowed voucher types and deferred accounting before reposting.

**Evidence** [payment_entry.py L287–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L287-L298) `PaymentEntry.on_update_after_submit`; [payment_entry.py L283–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L283-L285) `PaymentEntry.validate_for_repost`

---

<a id="e-acc-pay-245"></a>

### E-ACC-PAY-245 · Advance eligibility

`defaulting` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Skip non-drafts and internal transfers. Clear separate advance treatment. For parties other than Customer and Supplier or when Company `book_advance_payments_in_separate_party_account` is off force opening to No and stop. Otherwise enable separate treatment. The company switch defaults off.

**Conditions**

- Skip non-drafts and internal transfers.
- For parties other than Customer and Supplier or when Company `book_advance_payments_in_separate_party_account` is off force opening to No and stop.
- Otherwise enable separate treatment.

**Steps**

1. Skip non-drafts and internal transfers.
2. Clear separate advance treatment.
3. For parties other than Customer and Supplier or when Company `book_advance_payments_in_separate_party_account` is off force opening to No and stop.
4. Otherwise enable separate treatment.

**Settings**

- Company `book_advance_payments_in_separate_party_account` activates separate posting.

**Evidence** [payment_entry.py L300–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L300-L317) `PaymentEntry.set_liability_account`; [company.json L842–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L842-L848) `<module>`

**Tests cited** `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`, `TestPaymentEntry.test_opening_flag_for_advance_as_liability`

---

<a id="e-acc-pay-246"></a>

### E-ACC-PAY-246 · Advance exclusions

`defaulting` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For a Customer Payable or Supplier Receivable account reset opening to No and return without clearing separate treatment. Otherwise any reference outside sales and purchase orders disables separate treatment and resets opening to No. The account type lookup requires both party account name and payment company. The opposite-type early return precedes the reference check.

**Conditions**

- The entry is a draft for a Customer or Supplier, is not an internal transfer and the company enables separate advance booking.
- For a Customer Payable or Supplier Receivable account reset opening to No and return without clearing separate treatment.
- Otherwise any reference outside sales and purchase orders disables separate treatment and resets opening to No.

**Evidence** [payment_entry.py L318–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L318-L336) `PaymentEntry.set_liability_account`; [payment_entry.py L300–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L300-L317) `PaymentEntry.set_liability_account`; [payment_entry.py L317–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L317-L325) `PaymentEntry.set_liability_account`

**Tests cited** `TestPaymentEntry.test_advance_as_liability_against_order`

---

<a id="e-acc-pay-247"></a>

### E-ACC-PAY-247 · Replace party ledger

`defaulting` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For an eligible advance, the payment uses the second party account returned for the company with advances included. If that account is unavailable, validation requests `default_advance_received_account` for a Customer or `default_advance_paid_account` for a Supplier. Otherwise the payment replaces the party ledger for its direction and reports both old and new ledgers. Resolve the advance account by party, group then company and check access on both returned accounts as in [E-ACC-PAY-096](/kb/rules/e-acc-pay-1/#e-acc-pay-096). Only the direction field is assigned here, leaving the earlier party binding intact.

**Conditions**

- The existing ledger is neither a Customer payable nor a Supplier receivable. Any references must all be sales or purchase orders.
- The entry is a draft for a Customer or Supplier, is not an internal transfer and the company enables separate advance booking.
- For an eligible advance, the payment uses the second party account returned for the company with advances included.
- If that account is unavailable, validation requests `default_advance_received_account` for a Customer or `default_advance_paid_account` for a Supplier.
- Otherwise the payment replaces the party ledger for its direction and reports both old and new ledgers.

**Steps**

1. For an eligible advance, the payment uses the second party account returned for the company with advances included.
2. If that account is unavailable, validation requests `default_advance_received_account` for a Customer or `default_advance_paid_account` for a Supplier.
3. Otherwise the payment replaces the party ledger for its direction and reports both old and new ledgers.

**Settings**

- Company `default_advance_received_account` and `default_advance_paid_account` identify the required defaults.

**Refused when**

- If there is no second party account, stop and request the company default advance receipt account for a Customer or advance payment account for a Supplier.
- Insufficient rights to either resolved ledger prevent selection.

**Evidence** [payment_entry.py L338–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L338-L364) `PaymentEntry.set_liability_account`; [payment_entry.py L300–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L300-L317) `PaymentEntry.set_liability_account`; [payment_entry.py L318–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L318-L335) `PaymentEntry.set_liability_account`; [payment_entry.py L180–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L180-L183) `PaymentEntry.validate`; [party.py L511–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L524) `get_party_account`; [party.py L579–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L579-L593) `get_party_advance_account`

**Tests cited** `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`

---

<a id="e-acc-pay-248"></a>

### E-ACC-PAY-248 · Cancel payment

`state` · trigger `on_cancel` · applies to Payment Entry · confidence high

Exclude general, stock, payment, advance and withholding ledgers, payment and accounting repost documents and items and unlink documents and children from link blocking. Run parent cancellation then withholding cancellation. Reverse request, schedule and ledger updates in that order. Refresh references and dunnings, delink advances, synchronize schedules, set status and update subscriptions. The inherited cancellation effects are specified in [E-ACC-PAY-520](/kb/rules/e-acc-pay-5/#e-acc-pay-520) and the final schedule repair in [E-ACC-PAY-466](/kb/rules/e-acc-pay-4/#e-acc-pay-466).

**Steps**

1. Exclude general, stock, payment, advance and withholding ledgers, payment and accounting repost documents and items and unlink documents and children from link blocking.
2. Run parent cancellation then withholding cancellation.
3. Reverse request, schedule and ledger updates in that order.
4. Refresh references and dunnings, delink advances, synchronize schedules, set status and update subscriptions.

**Evidence** [payment_entry.py L366–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L366-L390) `PaymentEntry.on_cancel`; [payment_entry.py L392–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L392-L397) `PaymentEntry.update_payment_requests`; [payment_entry.py L399–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L399-L400) `PaymentEntry.update_outstanding_amounts`

**Tests cited** `TestPaymentRequest.test_payment_cancel_process`, `TestPaymentEntry.test_advance_reverse_payment_reconciliation`

---

<a id="e-acc-pay-249"></a>

### E-ACC-PAY-249 · Duplicate allocation

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Reject repeated combinations of reference type, name, payment term and request and identify the duplicate row and source. Changing any component creates a distinct key.

**Conditions**

- Reject repeated combinations of reference type, name, payment term and request and identify the duplicate row and source.

**Refused when**

- Reject repeated combinations of reference type, name, payment term and request and identify the duplicate row and source.

**Evidence** [payment_entry.py L402–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L402-L413) `PaymentEntry.validate_duplicate_entry`

**Tests cited** `TestPaymentEntry.test_duplicate_payment_entry_allocate_amount`, `TestPaymentEntry.test_duplicate_payment_entry_partial_allocate_amount`

---

<a id="e-acc-pay-250"></a>

### E-ACC-PAY-250 · Company bank defaults

`defaulting` · trigger `called-by:get_payment_entry` · applies to Payment Entry · confidence high

When setting company bank data, return for a blank link. Require read access to the linked Bank Account, copy bank and number and use its ledger only for a missing `paid_from` on Pay or `paid_to` otherwise. Draft generation invokes this helper only for Customer or Supplier after setting the party bank link.

**Conditions**

- The caller is building a draft for Customer or Supplier and has set the party bank link.
- A nonblank company bank link triggers the read. Only a missing ledger on the specified side is assigned.

**Refused when**

- The bank detail lookup denies users without read permission on the linked Bank Account.

**Evidence** [payment_entry.py L415–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L415-L427) `PaymentEntry.set_bank_account_data`; [bank_account.py L148–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_account/bank_account.py#L148-L152) `get_bank_account_details`; [payment_entry.py L3269–3272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3269-L3272) `get_payment_entry`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-251"></a>

### E-ACC-PAY-251 · Negative receipt

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Reject a Customer Receive entry when the signed sum of all allocations is negative and explain the incompatible direction.

**Conditions**

- Reject a Customer Receive entry when the signed sum of all allocations is negative and explain the incompatible direction.

**Refused when**

- Reject a Customer Receive entry when the signed sum of all allocations is negative and explain the incompatible direction.

**Evidence** [payment_entry.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L429-L435) `PaymentEntry.validate_payment_type_with_outstanding`

**Tests cited** `TestPaymentEntry.test_payment_against_negative_sales_invoice`

---

<a id="e-acc-pay-252"></a>

### E-ACC-PAY-252 · Other party limits

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Skip transfers. Check request ceilings and route Customer and Supplier to live validation. For others round row allocation and outstanding at allocation precision. Reject positive allocations above rounded outstanding and identify the excessive row. Reject negative allocations below rounded outstanding and report the row limit.

**Conditions**

- Skip transfers.
- Reject positive allocations above rounded outstanding and identify the excessive row.
- Reject negative allocations below rounded outstanding and report the row limit.

**Steps**

1. Skip transfers.
2. Check request ceilings and route Customer and Supplier to live validation.
3. For others round row allocation and outstanding at allocation precision.
4. Reject positive allocations above rounded outstanding and identify the excessive row.
5. Reject negative allocations below rounded outstanding and report the row limit.

**Refused when**

- Reject positive allocations above rounded outstanding and identify the excessive row.
- Reject negative allocations below rounded outstanding and report the row limit.

**Evidence** [payment_entry.py L437–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L458) `PaymentEntry.validate_allocated_amount`

**Tests cited** `TestPaymentEntry.test_allocation_equal_to_outstanding_at_precision_is_allowed`

---

<a id="e-acc-pay-253"></a>

### E-ACC-PAY-253 · Request limit

`validation` · trigger `called-by:PaymentEntry.validate_allocated_amount` · applies to Payment Entry · confidence high

Skip without references or returned balances. Reject a linked allocation strictly above its request balance and show row and request link. This comparison uses raw amounts independently per child. If only some linked names resolve, direct lookup of a missing key has no fallback.

**Conditions**

- The payment is not an internal transfer.
- Skip without references or returned balances.
- Reject a linked allocation strictly above its request balance and show row and request link.

**Refused when**

- Reject a linked allocation strictly above its request balance and show row and request link.

**Evidence** [payment_entry.py L460–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L460-L479) `PaymentEntry.validate_allocated_amount_as_per_payment_request`; [payment_entry.py L437–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L441) `PaymentEntry.validate_allocated_amount`; [payment_entry.py L2456–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2456-L2477) `get_payment_request_outstanding_set_in_references`

**Tests cited** `TestPaymentRequest.test_partial_paid_invoice_with_payment_request`

---

<a id="e-acc-pay-254"></a>

### E-ACC-PAY-254 · Term switch

`defaulting` · trigger `called-by:PaymentEntry.validate_allocated_amount_with_latest_data` · applies to Payment Entry · confidence high

For named sales and purchase invoices and orders with a template return its `allocate_payment_based_on_payment_terms` value. Return false otherwise.

**Conditions**

- For named sales and purchase invoices and orders with a template return its `allocate_payment_based_on_payment_terms` value.
- Return false otherwise.

**Settings**

- Payment Terms Template `allocate_payment_based_on_payment_terms` requires allocation by term.

**Evidence** [payment_entry.py L481–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L481-L493) `PaymentEntry.term_based_allocation_enabled_for_reference`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_payment_terms`

---

<a id="e-acc-pay-255"></a>

### E-ACC-PAY-255 · Fresh balance index

`integration` · trigger `called-by:PaymentEntry.validate_allocated_amount` · applies to Payment Entry · confidence high

Skip internal transfers. When request balances are available, first reject any linked row exceeding its request’s outstanding amount. For Customer or Supplier with references query unique pairs in validation mode for invoices and orders using posting date, company, party, direction, separate advance flag and source for Receive or target otherwise. Index by pair and term, overwriting duplicates. This internal call bypasses the public create and company checks and final visibility filter in [E-ACC-PAY-350](/kb/rules/e-acc-pay-3/#e-acc-pay-350). The internal party check still applies. Fetch balances by distinct linked request names with no status restriction. Test raw allocations individually. A partially populated map can lack a key, which has no fallback. Only a supplied party type and party trigger the internal read check. An ignored link can reduce it to a type check.

**Conditions**

- Exclude Internal Transfer. Request checks require rows and returned balances. Live validation requires Customer or Supplier and nonempty references.

**Refused when**

- Reject a linked allocation strictly above its request balance and show row and request link.
- The public wrapper denies callers without Payment Entry creation rights.
- The public wrapper denies access to a supplied company without permission.
- The internal lookup denies missing party read access.

**Evidence** [payment_entry.py L495–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L495-L526) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L437–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L445) `PaymentEntry.validate_allocated_amount`; [payment_entry.py L460–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L460-L479) `PaymentEntry.validate_allocated_amount_as_per_payment_request`; [payment_entry.py L2456–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2456-L2477) `get_payment_request_outstanding_set_in_references`; [payment_entry.py L2510–2520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2510-L2520) `<module>`; [payment_entry.py L2542–2551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2542-L2551) `_get_outstanding_reference_documents`

**Tests cited** `TestPaymentEntry.test_allocation_validation_for_sales_order`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-256"></a>

### E-ACC-PAY-256 · Required allocation term

`validation` · trigger `called-by:PaymentEntry.validate_allocated_amount` · applies to Payment Entry · confidence high

If the referenced voucher uses term allocation and the reference term is null or an empty string, validation stops. The error asks for a term and identifies the voucher and reference row. A populated term passes this presence check.

**Conditions**

- The entry has references. The validator processes them in table order.
- The payment is for a Customer or Supplier and is not an internal transfer.
- If the referenced voucher uses term allocation and the reference term is null or an empty string, validation stops.
- The error asks for a term and identifies the voucher and reference row.

**Steps**

1. If the referenced voucher uses term allocation and the reference term is null or an empty string, validation stops.
2. The error asks for a term and identifies the voucher and reference row.
3. A populated term passes this presence check.

**Refused when**

- When term allocation is enabled and the term is null or empty, stop and request a term for the identified row and voucher.

**Evidence** [payment_entry.py L528–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L528-L536) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L437–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L445) `PaymentEntry.validate_allocated_amount`; [payment_entry.py L495–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L495-L499) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L523–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L523-L526) `PaymentEntry.validate_allocated_amount_with_latest_data`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_payment_terms`

---

<a id="e-acc-pay-257"></a>

### E-ACC-PAY-257 · Settled voucher

`validation` · trigger `called-by:PaymentEntry.validate_allocated_amount` · applies to Payment Entry · confidence high

The payment validator first searches the current voucher balances for the selected term and then tries the null term. If both lookups fail, the validator refuses the allocation and reports that the voucher is already settled.

**Conditions**

- The entry has references. The validator processes them in table order.
- The payment is for a Customer or Supplier and is not an internal transfer.
- The payment validator first searches the current voucher balances for the selected term and then tries the null term.
- If both lookups fail, the validator refuses the allocation and reports that the voucher is already settled.

**Refused when**

- If neither yields current details, report that the named voucher is settled and reject.

**Evidence** [payment_entry.py L538–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L538-L544) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L437–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L445) `PaymentEntry.validate_allocated_amount`; [payment_entry.py L495–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L495-L499) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L523–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L523-L526) `PaymentEntry.validate_allocated_amount_with_latest_data`

---

<a id="e-acc-pay-258"></a>

### E-ACC-PAY-258 · Stale partial payment

`validation` · trigger `called-by:PaymentEntry.validate_allocated_amount` · applies to Payment Entry · confidence high

If current outstanding is below invoice amount, row and current outstanding differ at row outstanding precision and term is exactly empty string, reject and ask for refreshed invoice or order balances.

**Conditions**

- The entry has references. The validator processes them in table order.
- The payment is for a Customer or Supplier and is not an internal transfer.
- If current outstanding is below invoice amount, row and current outstanding differ at row outstanding precision and term is exactly empty string, reject and ask for refreshed invoice or order balances.

**Refused when**

- If current outstanding is below invoice amount, row and current outstanding differ at row outstanding precision and term is exactly empty string, reject and ask for refreshed invoice or order balances.

**Evidence** [payment_entry.py L546–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L546-L556) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L437–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L445) `PaymentEntry.validate_allocated_amount`; [payment_entry.py L495–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L495-L499) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L523–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L523-L526) `PaymentEntry.validate_allocated_amount_with_latest_data`

---

<a id="e-acc-pay-259"></a>

### E-ACC-PAY-259 · Aggregate term ceiling

`validation` · trigger `called-by:PaymentEntry.validate_allocated_amount` · applies to Payment Entry · confidence high

Round each allocation at row allocation precision and accumulate by voucher and also by voucher plus current term, rounding each running comparison at that precision. For an explicit term with term allocation enabled reject positive cumulative term amounts above a truthy rounded-comparison term balance and show row, amounts and term. The term accumulator uses the term from the resolved latest record, including null on fallback. The existence test uses the raw term balance before rounding for comparison.

**Conditions**

- The entry has references. The validator processes them in table order.
- The payment is for a Customer or Supplier and is not an internal transfer.
- For an explicit term with term allocation enabled reject positive cumulative term amounts above a truthy rounded-comparison term balance and show row, amounts and term.

**Refused when**

- For an explicit term with term allocation enabled reject positive cumulative term amounts above a truthy rounded-comparison term balance and show row, amounts and term.

**Evidence** [payment_entry.py L558–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L558-L585) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L437–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L445) `PaymentEntry.validate_allocated_amount`; [payment_entry.py L495–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L495-L499) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L523–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L523-L526) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L539–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L539-L539) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L568–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L568-L579) `PaymentEntry.validate_allocated_amount_with_latest_data`

**Tests cited** `TestPaymentEntry.test_payment_term_allocation_currency_rounding`, `TestPaymentEntry.test_overallocation_validation_on_payment_terms`, `TestPaymentEntry.test_overallocation_validation_shouldnt_misfire`

---

<a id="e-acc-pay-260"></a>

### E-ACC-PAY-260 · Aggregate voucher ceiling

`validation` · trigger `called-by:PaymentEntry.validate_allocated_amount` · applies to Payment Entry · confidence high

Use `invoice_outstanding_amount` when present else current outstanding. Round it and the cumulative sum of row-rounded allocations by type and name at allocation precision. For a positive current allocation reject cumulative amounts above outstanding and identify the row. For a negative current allocation reject cumulative amounts below outstanding and identify the row.

**Conditions**

- The entry has references. The validator processes them in table order.
- The payment is for a Customer or Supplier and is not an internal transfer.
- Use `invoice_outstanding_amount` when present else current outstanding.
- For a positive current allocation reject cumulative amounts above outstanding and identify the row.
- For a negative current allocation reject cumulative amounts below outstanding and identify the row.

**Steps**

1. Use `invoice_outstanding_amount` when present else current outstanding.
2. Round it and the cumulative sum of row-rounded allocations by type and name at allocation precision.
3. For a positive current allocation reject cumulative amounts above outstanding and identify the row.
4. For a negative current allocation reject cumulative amounts below outstanding and identify the row.

**Refused when**

- For a positive current allocation reject cumulative amounts above outstanding and identify the row.
- For a negative current allocation reject cumulative amounts below outstanding and identify the row.

**Evidence** [payment_entry.py L560–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L560-L570) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L587–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L587-L592) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L437–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L437-L445) `PaymentEntry.validate_allocated_amount`; [payment_entry.py L495–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L495-L499) `PaymentEntry.validate_allocated_amount_with_latest_data`; [payment_entry.py L523–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L523-L526) `PaymentEntry.validate_allocated_amount_with_latest_data`

**Tests cited** `TestPaymentEntry.test_total_allocation_across_reference_rows`, `TestPaymentEntry.test_allocation_validation_for_sales_order`

---

<a id="e-acc-pay-261"></a>

### E-ACC-PAY-261 · Invoice cleanup

`state` · trigger `called-by:PaymentEntry.on_cancel` · applies to Payment Entry · confidence high

For every sales or purchase invoice reference request removal of this payment’s advances. For schedule synchronization process each distinct invoice type and name once. For each invoice delete advance children by child name when their reference name equals this payment, without checking reference type. Sum all other allocations individually rounded at child allocation precision and persist the invoice total advance without changing its modification time.

**Evidence** [payment_entry.py L594–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L594-L598) `PaymentEntry.sync_payment_schedules`; [payment_entry.py L600–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L600-L604) `PaymentEntry.delink_advance_entry_references`; [accounts_controller.py L3043–3058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3043-L3058) `AccountsController.delink_advance_entries`

**Tests cited** `TestPaymentReconciliation.test_cancelling_journal_then_term_payment_keeps_schedule_rows_valid`

---

<a id="e-acc-pay-262"></a>

### E-ACC-PAY-262 · Subscription refresh

`automation` · trigger `called-by:PaymentEntry.on_cancel,PaymentEntry.on_submit` · applies to Payment Entry · confidence high

For each distinct linked sales or purchase invoice with a subscription, reload and refresh subscription status. Log failures by document and continue.

**Conditions**

- For each distinct linked sales or purchase invoice with a subscription, reload and refresh subscription status.

**Evidence** [payment_entry.py L606–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L606-L620) `PaymentEntry.trigger_invoice_update_for_subscriptions`

---

<a id="e-acc-pay-263"></a>

### E-ACC-PAY-263 · Transfer cleanup

`defaulting` · trigger `called-by:PaymentEntry.validate,get_payment_entry` · applies to Payment Entry · confidence high

Internal transfers null party, allocated totals and unallocated balance and clear references. For other payments reject a missing party type and request it. Then reject a missing party and request it.

**Conditions**

- For other payments reject a missing party type and request it.
- Then reject a missing party and request it.

**Steps**

1. Internal transfers null party, allocated totals and unallocated balance and clear references.
2. For other payments reject a missing party type and request it.
3. Then reject a missing party and request it.

**Refused when**

- For other payments reject a missing party type and request it.
- Then reject a missing party and request it.

**Evidence** [payment_entry.py L622–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L622-L637) `PaymentEntry.set_missing_values`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-264"></a>

### E-ACC-PAY-264 · Party defaults

`defaulting` · trigger `called-by:PaymentEntry.validate,get_payment_entry` · applies to Payment Entry · confidence high

Use Shareholder title or the lowercased type plus name suffix when that column exists, otherwise use record name. For a party clear Employee contact or default a missing contact for others, then complete contact data. If party ledger is absent fetch it by type, party and company and update both binding and field. [E-ACC-PAY-521](/kb/rules/e-acc-pay-5/#e-acc-pay-521) describes contact lookup and the fields updated.

**Conditions**

- Use Shareholder title or the lowercased type plus name suffix when that column exists, otherwise use record name.
- If party ledger is absent fetch it by type, party and company and update both binding and field.

**Steps**

1. Use Shareholder title or the lowercased type plus name suffix when that column exists, otherwise use record name.
2. For a party clear Employee contact or default a missing contact for others, then complete contact data.
3. If party ledger is absent fetch it by type, party and company and update both binding and field.

**Evidence** [payment_entry.py L639–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L639-L657) `PaymentEntry.set_missing_values`

**Tests cited** `TestPaymentEntry.test_payment_entry_for_employee`, `TestPaymentEntry.test_shareholder_payment_with_equity_account`

---

<a id="e-acc-pay-265"></a>

### E-ACC-PAY-265 · Ledger metadata

`defaulting` · trigger `called-by:PaymentEntry.validate,get_payment_entry` · applies to Payment Entry · confidence high

For each named account missing either type or currency, fetch both by account, date and cost center and overwrite both. Set party currency from source for Receive and target otherwise. Account details are permission checked under [E-ACC-PAY-363](/kb/rules/e-acc-pay-4/#e-acc-pay-363). The currency assignment also runs for transfers.

**Conditions**

- Set party currency from source for Receive and target otherwise.

**Evidence** [payment_entry.py L659–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L659-L673) `PaymentEntry.set_missing_values`

---

<a id="e-acc-pay-266"></a>

### E-ACC-PAY-266 · Reference refresh selection

`defaulting` · trigger `called-by:PaymentEntry.update_outstanding_amounts,PaymentEntry.validate,get_payment_entry` · applies to Payment Entry · confidence high

Skip zero allocations and pairs outside a supplied nonempty update list. Fetch reference details using party currency, identity and ledger. A supplied matching exchange override replaces the fetched rate.

**Conditions**

- Skip zero allocations and pairs outside a supplied nonempty update list.

**Steps**

1. Skip zero allocations and pairs outside a supplied nonempty update list.
2. Fetch reference details using party currency, identity and ledger.
3. A supplied matching exchange override replaces the fetched rate.

**Evidence** [payment_entry.py L675–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L675-L706) `PaymentEntry.set_missing_ref_details`

**Tests cited** `TestPaymentEntry.test_details_update_on_reference_table`

---

<a id="e-acc-pay-267"></a>

### E-ACC-PAY-267 · Preserve booked differences

`state` · trigger `called-by:PaymentEntry.update_outstanding_amounts,PaymentEntry.validate,get_payment_entry` · applies to Payment Entry · confidence high

Skip all detail fields for rows with exchange gain or loss outside draft unless submitting. Otherwise update rate always and other fields only if currently false or forced. Persist nonempty changes directly on existing submit or cancel, otherwise update in memory.

**Conditions**

- Skip all detail fields for rows with exchange gain or loss outside draft unless submitting.
- Otherwise update rate always and other fields only if currently false or forced.
- Persist nonempty changes directly on existing submit or cancel, otherwise update in memory.

**Steps**

1. Skip all detail fields for rows with exchange gain or loss outside draft unless submitting.
2. Otherwise update rate always and other fields only if currently false or forced.
3. Persist nonempty changes directly on existing submit or cancel, otherwise update in memory.

**Evidence** [payment_entry.py L708–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L708-L723) `PaymentEntry.set_missing_ref_details`

**Tests cited** `TestPaymentReconciliation.test_exchange_gain_of_booked_invoice_row_not_rebooked_after_order_advance_reconciliation`

---

<a id="e-acc-pay-268"></a>

### E-ACC-PAY-268 · Allowed directions

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Reject directions outside Receive, Pay and Internal Transfer and identify the three allowed choices.

**Conditions**

- Reject directions outside Receive, Pay and Internal Transfer and identify the three allowed choices.

**Refused when**

- Reject directions outside Receive, Pay and Internal Transfer and identify the three allowed choices.

**Evidence** [payment_entry.py L725–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L725-L727) `PaymentEntry.validate_payment_type`

---

<a id="e-acc-pay-269"></a>

### E-ACC-PAY-269 · Distinct transfer accounts

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For Internal Transfer with a source account reject an identical destination and require distinct accounts.

**Conditions**

- For Internal Transfer with a source account reject an identical destination and require distinct accounts.

**Refused when**

- For Internal Transfer with a source account reject an identical destination and require distinct accounts.

**Evidence** [payment_entry.py L729–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L729-L731) `PaymentEntry.validate_internal_transfer_accounts`

**Tests cited** `TestPaymentEntry.test_internal_transfer_rejects_same_account`

---

<a id="e-acc-pay-270"></a>

### E-ACC-PAY-270 · Registered party

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

If a supplied party type lacks a Party Type record reject it and identify the invalid type.

**Conditions**

- If a supplied party type lacks a Party Type record reject it and identify the invalid type.

**Refused when**

- If a supplied party type lacks a Party Type record reject it and identify the invalid type.

**Evidence** [payment_entry.py L733–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L733-L736) `PaymentEntry.validate_party_details`

**Tests cited** `TestPaymentEntry.test_unregistered_party_type_is_rejected`

---

<a id="e-acc-pay-271"></a>

### E-ACC-PAY-271 · Account class

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For a supplied party ledger outside Employee reject a mismatch with registered account type unless Shareholder uses Equity or separate advance treatment is enabled. Report the conflicting ledger and party type.

**Conditions**

- The payment specifies a party type.
- For a supplied party ledger outside Employee reject a mismatch with registered account type unless Shareholder uses Equity or separate advance treatment is enabled.

**Refused when**

- For a supplied party ledger outside Employee reject a mismatch with registered account type unless Shareholder uses Equity or separate advance treatment is enabled. Report the conflicting ledger and party type.

**Evidence** [payment_entry.py L738–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L738-L750) `PaymentEntry.validate_party_details`; [payment_entry.py L733–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L733-L734) `PaymentEntry.validate_party_details`

**Tests cited** `TestPaymentEntry.test_party_account_type_must_match`, `TestPaymentEntry.test_registered_party_with_matching_account_is_accepted`, `TestPaymentEntry.test_shareholder_payment_with_equity_account`

---

<a id="e-acc-pay-272"></a>

### E-ACC-PAY-272 · Existing party

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

If a named party does not exist under its specified type reject it and identify the missing record.

**Conditions**

- The payment specifies a party type.
- If a named party does not exist under its specified type reject it and identify the missing record.

**Refused when**

- If a named party does not exist under its specified type reject it and identify the missing record.

**Evidence** [payment_entry.py L752–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L752-L753) `PaymentEntry.validate_party_details`; [payment_entry.py L733–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L733-L734) `PaymentEntry.validate_party_details`

---

<a id="e-acc-pay-273"></a>

### E-ACC-PAY-273 · Source rate

`defaulting` · trigger `called-by:PaymentEntry.validate,get_payment_entry` · applies to Payment Entry · confidence high

Set source before target. With a source ledger force one in company currency, else when matching a supplied source document currency take its exchange or conversion rate. If still false fetch a posting-date rate to company currency. A matching foreign reference can overwrite an existing rate even before fallback. The posting-date resolver follows [E-ACC-PAY-522](/kb/rules/e-acc-pay-5/#e-acc-pay-522) and [E-ACC-PAY-523](/kb/rules/e-acc-pay-5/#e-acc-pay-523).

**Conditions**

- Set source before target.
- With a source ledger force one in company currency, else when matching a supplied source document currency take its exchange or conversion rate.
- If still false fetch a posting-date rate to company currency.

**Steps**

1. Set source before target.
2. With a source ledger force one in company currency, else when matching a supplied source document currency take its exchange or conversion rate.
3. If still false fetch a posting-date rate to company currency.

**Evidence** [payment_entry.py L755–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L755-L757) `PaymentEntry.set_exchange_rate`; [payment_entry.py L759–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L759-L769) `PaymentEntry.set_source_exchange_rate`

**Tests cited** `TestPaymentEntry.test_payment_entry_retrieves_last_exchange_rate`

---

<a id="e-acc-pay-274"></a>

### E-ACC-PAY-274 · Target rate

`defaulting` · trigger `called-by:PaymentEntry.set_exchange_rate` · applies to Payment Entry · confidence high

For matching account currencies always copy source rate. Otherwise only with a destination and missing target rate take matching document exchange or conversion rate then fall back to posting-date rate to company currency.

**Conditions**

- Otherwise only with a destination and missing target rate take matching document exchange or conversion rate then fall back to posting-date rate to company currency.

**Evidence** [payment_entry.py L771–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L771-L781) `PaymentEntry.set_target_exchange_rate`

**Tests cited** `TestPaymentEntry.test_internal_transfer_usd_to_inr`

---

<a id="e-acc-pay-275"></a>

### E-ACC-PAY-275 · Positive amounts and rates

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Convert paid amount, received amount, source rate then target rate to numbers. Reject false or zero as a missing mandatory value naming the field. Reject negatives and request a positive value for that field.

**Conditions**

- Reject false or zero as a missing mandatory value naming the field.
- Reject negatives and request a positive value for that field.

**Steps**

1. Convert paid amount, received amount, source rate then target rate to numbers.
2. Reject false or zero as a missing mandatory value naming the field.
3. Reject negatives and request a positive value for that field.

**Refused when**

- Reject false or zero as a missing mandatory value naming the field.
- Reject negatives and request a positive value for that field.

**Evidence** [payment_entry.py L783–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L783-L789) `PaymentEntry.validate_mandatory`

---

<a id="e-acc-pay-276"></a>

### E-ACC-PAY-276 · Reference types

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Skip unallocated rows and types without a configured list. Customers allow sales orders, sales invoices, journals, dunning and payments. Suppliers allow purchase orders, purchase invoices, journals and payments. Employees and shareholders allow journals alone. Reject other references in a restricted list and display allowed choices.

**Conditions**

- Skip unallocated rows and types without a configured list.
- Reject other references in a restricted list and display allowed choices.

**Steps**

1. Skip unallocated rows and types without a configured list.
2. Customers allow sales orders, sales invoices, journals, dunning and payments.
3. Suppliers allow purchase orders, purchase invoices, journals and payments.
4. Employees and shareholders allow journals alone.
5. Reject other references in a restricted list and display allowed choices.

**Refused when**

- Reject other references in a restricted list and display allowed choices.

**Evidence** [payment_entry.py L791–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L805) `PaymentEntry.validate_reference_documents`; [payment_entry.py L858–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L858-L864) `PaymentEntry.get_valid_reference_doctypes`

---

<a id="e-acc-pay-277"></a>

### E-ACC-PAY-277 · Reference party

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Reject a named reference that does not exist and identify it. For nonjournals reject a normalized party field different from this party and report the mismatch. For journals run journal validation. These checks require a configured allowed list and nonzero allocation. A missing name skips document loading after the type check. Journal validation scans all allocated journal rows each time it is invoked.

**Conditions**

- The party has a restricted set of reference types, the allocation is nonzero and the reference has an allowed type and a name.
- Reject a named reference that does not exist and identify it.
- For nonjournals reject a normalized party field different from this party and report the mismatch.

**Steps**

1. Reject a named reference that does not exist and identify it.
2. For nonjournals reject a normalized party field different from this party and report the mismatch.
3. For journals run journal validation.

**Refused when**

- Reject a named reference that does not exist and identify it.
- For nonjournals reject a normalized party field different from this party and report the mismatch.
- Reject other references in a restricted list and display allowed choices.

**Evidence** [payment_entry.py L807–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L807-L821) `PaymentEntry.validate_reference_documents`; [payment_entry.py L791–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L800) `PaymentEntry.validate_reference_documents`; [payment_entry.py L807–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L807-L807) `PaymentEntry.validate_reference_documents`; [payment_entry.py L791–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L821) `PaymentEntry.validate_reference_documents`; [payment_entry.py L897–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L897-L900) `PaymentEntry.validate_journal_entry`

---

<a id="e-acc-pay-278"></a>

### E-ACC-PAY-278 · Invoice ledger

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

For configured invoice types use discounting account or `debit_to` for Customer, `credit_to` for Supplier and `payable_account` for Employee. Unless separate advance booking is active reject unequal party accounts and identify both. ERPNext registers Sales Invoice and Purchase Invoice. The Employee case is unreachable through the standard journal-only list. Discounting uses the first unordered submitted parent joined to the sales invoice. Disbursed supplies discounted receivables and Settled supplies unpaid receivables, otherwise fall back to the invoice.

**Conditions**

- The party has a restricted set of reference types, the allocation is nonzero and the reference has an allowed type and a name.
- Unless separate advance booking is active reject unequal party accounts and identify both.

**Refused when**

- Unless separate advance booking is active reject unequal party accounts and identify both.

**Evidence** [payment_entry.py L823–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L823-L845) `PaymentEntry.validate_reference_documents`; [payment_entry.py L791–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L800) `PaymentEntry.validate_reference_documents`; [payment_entry.py L807–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L807-L807) `PaymentEntry.validate_reference_documents`; [hooks.py L636–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L636-L636) `<module>`; [payment_entry.py L858–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L858-L864) `PaymentEntry.get_valid_reference_doctypes`; [invoice_discounting.py L357–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L357-L376) `get_party_account_based_on_invoice_discounting`

---

<a id="e-acc-pay-279"></a>

### E-ACC-PAY-279 · Held invoice

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

If the referenced purchase invoice is on hold with no release date or a release date after today, refuse payment and identify the invoice on hold.

**Conditions**

- The type must also belong to the configured invoice types.
- The party has a restricted set of reference types, the allocation is nonzero and the reference has an allowed type and a name.
- If the referenced purchase invoice is on hold with no release date or a release date after today, refuse payment and identify the invoice on hold.

**Refused when**

- If the referenced purchase invoice is on hold with no release date or a release date after today, refuse payment and identify the invoice on hold.

**Evidence** [payment_entry.py L847–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L847-L851) `PaymentEntry.validate_reference_documents`; [purchase_invoice.py L293–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L293-L294) `PurchaseInvoice.invoice_is_blocked`; [payment_entry.py L791–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L800) `PaymentEntry.validate_reference_documents`; [payment_entry.py L807–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L807-L807) `PaymentEntry.validate_reference_documents`; [payment_entry.py L823–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L823-L823) `PaymentEntry.validate_reference_documents`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_onhold_purchase_invoice`

---

<a id="e-acc-pay-280"></a>

### E-ACC-PAY-280 · Submitted target

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Reject a loaded target with document status other than submitted and name the document requiring submission.

**Conditions**

- The party has a restricted set of reference types, the allocation is nonzero and the reference has an allowed type and a name.
- Reject a loaded target with document status other than submitted and name the document requiring submission.

**Refused when**

- Reject a loaded target with document status other than submitted and name the document requiring submission.

**Evidence** [payment_entry.py L853–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L853-L856) `PaymentEntry.validate_reference_documents`; [payment_entry.py L791–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L791-L800) `PaymentEntry.validate_reference_documents`; [payment_entry.py L807–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L807-L807) `PaymentEntry.validate_reference_documents`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-281"></a>

### E-ACC-PAY-281 · Settled invoice warning

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Group allocated invoice names by sales and purchase type. For nonreturns already at zero or negative outstanding, warn by type about a negative balance and possible cancellation without blocking.

**Conditions**

- For nonreturns already at zero or negative outstanding, warn by type about a negative balance and possible cancellation without blocking.

**Evidence** [payment_entry.py L866–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L866-L895) `PaymentEntry.validate_paid_invoices`

---

<a id="e-acc-pay-282"></a>

### E-ACC-PAY-282 · Open journal row

`validation` · trigger `called-by:PaymentEntry.validate_reference_documents` · applies to Payment Entry · confidence high

For allocated journals seek submitted rows matching parent, ledger and party with null, blank, sales order or purchase order reference type. If absent reject and report a missing or already matched ledger on that row. There is no party type predicate. The comparison uses base debit and credit, with no explicit ordering or limit.

**Conditions**

- For allocated journals seek submitted rows matching parent, ledger and party with null, blank, sales order or purchase order reference type.
- If absent reject and report a missing or already matched ledger on that row.

**Refused when**

- If absent reject and report a missing or already matched ledger on that row.

**Evidence** [payment_entry.py L897–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L897-L914) `PaymentEntry.validate_journal_entry`

---

<a id="e-acc-pay-283"></a>

### E-ACC-PAY-283 · Journal side

`validation` · trigger `called-by:PaymentEntry.validate_reference_documents` · applies to Payment Entry · confidence high

Require at least one positive debit for Receive or positive credit otherwise. If absent reject and identify the unmatched side required.

**Conditions**

- The row allocates money to a journal with eligible submitted ledger lines matching this party and account.
- Require at least one positive debit for Receive or positive credit otherwise.
- If absent reject and identify the unmatched side required.

**Refused when**

- Require at least one positive debit for Receive or positive credit otherwise. If absent reject and identify the unmatched side required.

**Evidence** [payment_entry.py L916–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L916-L926) `PaymentEntry.validate_journal_entry`; [payment_entry.py L897–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L897-L909) `PaymentEntry.validate_journal_entry`

---

<a id="e-acc-pay-284"></a>

### E-ACC-PAY-284 · Term buckets

`state` · trigger `called-by:PaymentEntry.on_cancel,PaymentEntry.on_submit` · applies to Payment Entry · confidence high

Compute discounts only outside cancellation. Skip missing terms or reference names and aggregate allocations by term, source name and type. On missing bucket load schedules by parent name, retaining outstanding, paid and discounted amounts per term with later duplicates winning. There is no parent type or ordering filter on the schedule fetch. Updates match every row with the same parent and term, even though the balance map keeps the last values.

**Conditions**

- Compute discounts only outside cancellation.
- Skip missing terms or reference names and aggregate allocations by term, source name and type.
- On missing bucket load schedules by parent name, retaining outstanding, paid and discounted amounts per term with later duplicates winning.

**Steps**

1. Compute discounts only outside cancellation.
2. Skip missing terms or reference names and aggregate allocations by term, source name and type.
3. On missing bucket load schedules by parent name, retaining outstanding, paid and discounted amounts per term with later duplicates winning.

**Evidence** [payment_entry.py L928–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L928-L962) `PaymentEntry.update_payment_schedule`; [payment_entry.py L1011–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1011-L1031) `PaymentEntry.update_payment_schedule`; [payment_entry.py L1040–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1040-L1060) `PaymentEntry.update_payment_schedule`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_payment_terms`

---

<a id="e-acc-pay-285"></a>

### E-ACC-PAY-285 · Recorded discounts

`calculation` · trigger `called-by:PaymentEntry.on_cancel,PaymentEntry.on_submit` · applies to Payment Entry · confidence high

If `payment_term_discounts_calculated` is true accumulate reference `payment_term_discount` per known bucket. Otherwise for schedules with both type and discount use reference total times percentage divided by 100 or the fixed discount.

**Conditions**

- The schedule process groups references only when both a term and a reference name exist.
- If `payment_term_discounts_calculated` is true accumulate reference `payment_term_discount` per known bucket.
- Otherwise for schedules with both type and discount use reference total times percentage divided by 100 or the fixed discount.

**Formula**

Legacy percentage amount = reference total × discount ÷ 100.

**Evidence** [payment_entry.py L964–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L964-L977) `PaymentEntry.update_payment_schedule`; [payment_entry.py L928–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L928-L942) `PaymentEntry.update_payment_schedule`

**Tests cited** `TestPaymentEntry.test_payment_schedule_records_only_applied_discounts`, `TestPaymentEntry.test_payment_entry_against_payment_terms_with_discount`

---

<a id="e-acc-pay-286"></a>

### E-ACC-PAY-286 · Term existence

`validation` · trigger `called-by:PaymentEntry.on_cancel,PaymentEntry.on_submit` · applies to Payment Entry · confidence high

For each group of allocations by term and voucher, the schedule update requires a matching installment. If it is missing, the update stops and identifies the document and term. Otherwise it converts the grouped amount to document currency before applying it. For a currency mismatch divide by the source conversion rate and round at payment total allocation precision, with no zero-rate fallback. Otherwise retain the unrounded group sum.

**Conditions**

- The schedule process groups references only when both a term and a reference name exist.
- For each group of allocations by term and voucher, the schedule update requires a matching installment.
- If it is missing, the update stops and identifies the document and term.
- Otherwise it converts the grouped amount to document currency before applying it.

**Steps**

1. For each group of allocations by term and voucher, the schedule update requires a matching installment.
2. If it is missing, the update stops and identifies the document and term.
3. Otherwise it converts the grouped amount to document currency before applying it.

**Refused when**

- Reject a missing schedule bucket and identify the unused term and document.

**Evidence** [payment_entry.py L979–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L979-L988) `PaymentEntry.update_payment_schedule`; [payment_entry.py L928–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L928-L942) `PaymentEntry.update_payment_schedule`; [payment_entry.py L1136–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1136-L1144) `PaymentEntry.get_allocated_amount_in_transaction_currency`

---

<a id="e-acc-pay-287"></a>

### E-ACC-PAY-287 · Reverse term application

`calculation` · trigger `on_cancel` · applies to Payment Entry · confidence high

On cancellation cap discount at current discounted amount and paid reversal at the lesser of allocation net of discount and current paid, floored at zero. Reduce paid and discounted amounts and restore their sum to outstanding for matching parent and term. Convert net and gross separately at source conversion rate rounded to respective base paid and outstanding field precisions and reverse those too.

**Conditions**

- The schedule process groups references only when both a term and a reference name exist.

**Steps**

1. On cancellation cap discount at current discounted amount and paid reversal at the lesser of allocation net of discount and current paid, floored at zero.
2. Reduce paid and discounted amounts and restore their sum to outstanding for matching parent and term.
3. Convert net and gross separately at source conversion rate rounded to respective base paid and outstanding field precisions and reverse those too.

**Formula**

Restored outstanding = capped discount + maximum of zero and capped paid.

**Evidence** [payment_entry.py L990–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L990-L1031) `PaymentEntry.update_payment_schedule`; [payment_entry.py L928–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L928-L942) `PaymentEntry.update_payment_schedule`

**Tests cited** `TestPaymentReconciliation.test_cancelling_journal_then_term_payment_keeps_schedule_rows_valid`, `TestPaymentReconciliation.test_cancelling_journal_then_discounted_term_payment_keeps_schedule_rows_valid`

---

<a id="e-acc-pay-288"></a>

### E-ACC-PAY-288 · Apply schedule amounts

`calculation` · trigger `on_submit` · applies to Payment Entry · confidence high

Outside cancellation reject allocations above term outstanding and display row, term and maximum. When both values are nonzero add allocation less discount to paid, add discount to discounted and subtract full allocation from outstanding by parent and term. Convert paid and outstanding changes independently using document conversion rate rounded to their respective base field precisions.

**Conditions**

- The schedule process groups references only when both a term and a reference name exist.
- Outside cancellation reject allocations above term outstanding and display row, term and maximum.
- When both values are nonzero add allocation less discount to paid, add discount to discounted and subtract full allocation from outstanding by parent and term.

**Steps**

1. Outside cancellation reject allocations above term outstanding and display row, term and maximum.
2. When both values are nonzero add allocation less discount to paid, add discount to discounted and subtract full allocation from outstanding by parent and term.
3. Convert paid and outstanding changes independently using document conversion rate rounded to their respective base field precisions.

**Refused when**

- Outside cancellation reject allocations above term outstanding and display row, term and maximum.

**Formula**

Base paid change = round((allocation − discount) × rate). Base outstanding reduction = round(allocation × rate).

**Evidence** [payment_entry.py L998–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L998-L1009) `PaymentEntry.update_payment_schedule`; [payment_entry.py L1032–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1032-L1060) `PaymentEntry.update_payment_schedule`; [payment_entry.py L928–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L928-L942) `PaymentEntry.update_payment_schedule`

**Tests cited** `TestPaymentEntry.test_payment_entry_against_payment_terms`, `TestPaymentEntry.test_payment_schedule_records_only_applied_discounts`, `TestPaymentReconciliation.test_foreign_currency_reconciliation_keeps_base_amounts_of_payment_schedule`

---

<a id="e-acc-pay-289"></a>

### E-ACC-PAY-289 · Discount eligibility

`calculation` · trigger `called-by:PaymentEntry.update_payment_schedule` · applies to Payment Entry · confidence high

Budget each nonexchange nondunning deduction at its positive part after negating Pay values. Reset each reference discount, skipping absent term or allocation. Cache documents by pair and use the first matching schedule. Once per term allow a nonzero unused discount with deadline on or after reference date or fallback posting date. Use document grand total times percentage divided by 100 or fixed amount, persisting zero if nothing remains.

**Conditions**

- The schedule update calculates discounts only outside cancellation.
- Budget each nonexchange nondunning deduction at its positive part after negating Pay values.
- Reset each reference discount, skipping absent term or allocation.
- Once per term allow a nonzero unused discount with deadline on or after reference date or fallback posting date.
- Use document grand total times percentage divided by 100 or fixed amount, persisting zero if nothing remains.

**Steps**

1. Budget each nonexchange nondunning deduction at its positive part after negating Pay values.
2. Reset each reference discount, skipping absent term or allocation.
3. Cache documents by pair and use the first matching schedule.
4. Once per term allow a nonzero unused discount with deadline on or after reference date or fallback posting date.
5. Use document grand total times percentage divided by 100 or fixed amount, persisting zero if nothing remains.

**Formula**

Budget = maximum of zero and direction-adjusted deduction.

**Evidence** [payment_entry.py L1062–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1062-L1100) `PaymentEntry.set_payment_term_discounts`; [payment_entry.py L928–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L928-L930) `PaymentEntry.update_payment_schedule`

**Tests cited** `TestPaymentEntry.test_payment_schedule_records_only_applied_discounts`

---

<a id="e-acc-pay-290"></a>

### E-ACC-PAY-290 · Consume actual deductions

`calculation` · trigger `called-by:PaymentEntry.update_payment_schedule` · applies to Payment Entry · confidence high

The forward schedule update budgets deductions by row name. Negate Pay amounts before flooring each budget at zero and exclude exchange and Dunning rows. In reference order reset the discount to zero in memory and skip a missing term or false allocation. Cache source documents by type and name. For each document and term take the first matching schedule and establish a shared benefit once, only if a discount and deadline exist, no discount has been used and the reference date or fallback posting date is on or before the deadline. Use grand total times the percentage divided by 100 for Percentage or the fixed value otherwise. Persist zero immediately for a false remaining benefit.

**Conditions**

- Only a forward schedule update calculates discounts.
- Consumption requires a term, a nonzero allocation and remaining benefit.
- Only nonexchange, nondunning deductions on the company discount or round-off ledger or a source tax ledger qualify.

**Steps**

1. If party and document currencies differ, divide the allocation by the reference conversion rate and round at payment total allocated precision. Otherwise use the raw allocation. Cap the remaining benefit at this transaction amount.
2. In payment order consume only deductions on the company discount or round-off ledger or any source tax head. Take the smaller of the remaining base budget and the positive part of the unfilled cap times document conversion rate.
3. Add consumption divided by the rate to the reference discount and reduce that deduction budget by the base consumption. No zero-rate fallback applies.
4. After all deductions round the combined benefit at schedule discounted amount precision, subtract it from the shared benefit and write the reference discount. After all rows persist the calculated flag.

**Settings**

- Company `default_discount_account` and `round_off_account` qualify alongside tax heads.

**Formula**

Benefit cap = lesser of remaining benefit and transaction allocation. Consumed base = lesser of remaining deduction and the nonnegative unfilled cap times conversion rate.

**Evidence** [payment_entry.py L1102–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1102-L1123) `PaymentEntry.set_payment_term_discounts`; [payment_entry.py L928–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L928-L930) `PaymentEntry.update_payment_schedule`; [payment_entry.py L1062–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1062-L1101) `PaymentEntry.set_payment_term_discounts`; [payment_entry.py L1125–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1125-L1144) `PaymentEntry.get_allocated_amount_in_transaction_currency`

**Tests cited** `TestPaymentEntry.test_payment_schedule_records_only_applied_discounts`, `TestPaymentEntry.test_payment_entry_against_discount_amount_with_tax_loss_rounding`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-291"></a>

### E-ACC-PAY-291 · Transaction allocation

`calculation` · trigger `called-by:PaymentEntry.set_payment_term_discounts,PaymentEntry.update_payment_schedule` · applies to Payment Entry · confidence high

Return allocation unchanged when party and document currencies match. Otherwise divide by document conversion rate and round to total allocation precision.

**Conditions**

- Return allocation unchanged when party and document currencies match.
- Otherwise divide by document conversion rate and round to total allocation precision.

**Formula**

Document allocation = round(allocation ÷ conversion rate).

**Evidence** [payment_entry.py L1125–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1125-L1144) `PaymentEntry.get_allocated_amount_in_transaction_currency`

**Tests cited** `TestPaymentEntry.test_payment_term_allocation_currency_rounding`

---

<a id="e-acc-pay-292"></a>

### E-ACC-PAY-292 · Payment state

`state` · trigger `called-by:PaymentEntry.on_cancel,PaymentEntry.on_submit,PaymentEntry.validate` · applies to Payment Entry · confidence high

Map document status two to Cancelled, one to Submitted and all others to Draft. Only for existing records persist immediately and update modified time.

**Conditions**

- Only for existing records persist immediately and update modified time.

**Evidence** [payment_entry.py L1146–1156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1146-L1156) `PaymentEntry.set_status`

**Tests cited** `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`

---

<a id="e-acc-pay-293"></a>

### E-ACC-PAY-293 · Amount words

`defaulting` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Spell absolute paid and base paid for Pay or Internal Transfer using source and company currencies. For Receive spell absolute received and base received in target and company currencies.

**Evidence** [payment_entry.py L1158–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1158-L1171) `PaymentEntry.set_total_in_words`

---

<a id="e-acc-pay-294"></a>

### E-ACC-PAY-294 · Calculation order

`automation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Set received, company values, allocated totals, unallocated, exchange difference then balancing difference. Tax processing initializes rows, derives exclusive rate and calculates taxes in that order.

**Evidence** [payment_entry.py L1173–1176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1173-L1176) `PaymentEntry.apply_taxes`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`

---

<a id="e-acc-pay-295"></a>

### E-ACC-PAY-295 · Receipt ceiling

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

When both payment accounts use the same currency, the received amount cannot exceed the paid amount. Validation reports the paid amount as the limit when the receipt is larger. Equal amounts and different currencies pass this check. During ordinary validation [E-ACC-PAY-296](/kb/rules/e-acc-pay-3/#e-acc-pay-296) already equalizes matching-currency nontransfers, so the greater-than test matters particularly for transfers.

**Conditions**

- When both payment accounts use the same currency, the received amount cannot exceed the paid amount.
- Validation reports the paid amount as the limit when the receipt is larger.

**Steps**

1. When both payment accounts use the same currency, the received amount cannot exceed the paid amount.
2. Validation reports the paid amount as the limit when the receipt is larger.
3. Equal amounts and different currencies pass this check.

**Refused when**

- Only for equal currencies reject received above paid and explain the paid amount limit.

**Evidence** [payment_entry.py L1186–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1186-L1187) `PaymentEntry.validate_amounts`; [payment_entry.py L1189–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1189-L1192) `PaymentEntry.validate_received_amount`; [payment_entry.py L191–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L191-L192) `PaymentEntry.validate`; [payment_entry.py L1178–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1200) `PaymentEntry.set_amounts`

---

<a id="e-acc-pay-296"></a>

### E-ACC-PAY-296 · Mirror receipt

`defaulting` · trigger `called-by:PaymentEntry.set_amounts` · applies to Payment Entry · confidence high

Initialize base received to base paid. For matching currencies except Internal Transfer overwrite received with paid.

**Conditions**

- For matching currencies except Internal Transfer overwrite received with paid.

**Evidence** [payment_entry.py L1194–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1194-L1200) `PaymentEntry.set_received_amount`

---

<a id="e-acc-pay-297"></a>

### E-ACC-PAY-297 · Post-tax amounts

`calculation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Sum base tax amounts excluding included rows and negating Deduct. Add the total to both base amounts and add it divided by source and target rates to paid and received respectively. Round each result at its destination field precision.

**Steps**

1. Sum base tax amounts excluding included rows and negating Deduct.
2. Add the total to both base amounts and add it divided by source and target rates to paid and received respectively.
3. Round each result at its destination field precision.

**Formula**

After tax = round(original + signed excluded base tax ÷ applicable rate), using one for base.

**Evidence** [payment_entry.py L1202–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1202-L1222) `PaymentEntry.set_amounts_after_tax`

**Tests cited** `TestPaymentEntry.test_payment_amounts_after_tax_use_bank_currency`

---

<a id="e-acc-pay-298"></a>

### E-ACC-PAY-298 · Company amounts

`calculation` · trigger `called-by:PaymentEntry.set_amounts` · applies to Payment Entry · confidence high

Zero base amounts and difference. For truthy paid and received values multiply by source and target rates respectively, rounding each to its base field precision.

**Formula**

Base amount = round(account amount × corresponding rate).

**Evidence** [payment_entry.py L1224–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1224-L1235) `PaymentEntry.set_amounts_in_company_currency`

**Tests cited** `TestPaymentEntry.test_internal_transfer_usd_to_inr`

---

<a id="e-acc-pay-299"></a>

### E-ACC-PAY-299 · Reference valuation

`calculation` · trigger `called-by:PaymentEntry.add_advance_gl_for_reference,PaymentEntry.add_party_gl_entries,PaymentEntry.set_total_allocated_amount` · applies to Payment Entry · confidence high

For every allocation use source rate for Receive, target for Pay or one otherwise, rounded after multiplication at base paid precision. For nonadvance types only, default a null row rate to one and subtract a separately rounded product at row rate to set exchange gain or loss.

**Conditions**

- For every allocation use source rate for Receive, target for Pay or one otherwise, rounded after multiplication at base paid precision.
- For nonadvance types only, default a null row rate to one and subtract a separately rounded product at row rate to set exchange gain or loss.

**Formula**

Row difference = round(allocation × payment rate) − round(allocation × row rate).

**Evidence** [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`

**Tests cited** `TestPaymentEntry.test_payment_entry_exchange_gain_loss`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-300"></a>

### E-ACC-PAY-300 · Absolute totals

`calculation` · trigger `called-by:PaymentEntry.set_amounts` · applies to Payment Entry · confidence high

Skip Internal Transfer. Sum signed nonzero allocations and their individual base valuations separately then round each absolute sum at its own total field precision.

**Conditions**

- Skip Internal Transfer.

**Formula**

Total = round(absolute value of signed sum).

**Evidence** [payment_entry.py L1278–1293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1278-L1293) `PaymentEntry.set_total_allocated_amount`

**Tests cited** `TestPaymentEntry.test_total_allocation_across_reference_rows`

---

<a id="e-acc-pay-301"></a>

### E-ACC-PAY-301 · Unallocated balance

`calculation` · trigger `called-by:PaymentEntry.set_amounts,PaymentEntry.set_gain_or_loss` · applies to Payment Entry · confidence high

Base remainder is zero without party or for transfers. Otherwise start with base paid plus nonexchange deductions for Receive or base received less those deductions for others. Subtract base allocated total and included taxes. Floor at zero before dividing by payment rate and round at unallocated field precision for party currency. The rate is the source rate for Receive and the target rate otherwise. This calculation runs before tax initialization in ordinary validation.

**Conditions**

- Base remainder is zero without party or for transfers.
- Otherwise start with base paid plus nonexchange deductions for Receive or base received less those deductions for others.
- Floor at zero before dividing by payment rate and round at unallocated field precision for party currency.

**Steps**

1. Base remainder is zero without party or for transfers.
2. Otherwise start with base paid plus nonexchange deductions for Receive or base received less those deductions for others.
3. Subtract base allocated total and included taxes.
4. Floor at zero before dividing by payment rate and round at unallocated field precision for party currency.

**Formula**

Unallocated = round(maximum of raw base remainder and zero, divided by the direction rate).

**Evidence** [payment_entry.py L1295–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1295-L1301) `PaymentEntry.set_unallocated_amount`; [payment_entry.py L1303–1313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1303-L1313) `PaymentEntry.get_base_unallocated_amount`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`; [payment_entry.py L191–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L191-L194) `PaymentEntry.validate`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`

**Tests cited** `TestPaymentEntry.test_foreign_unallocated_amount_precision`, `TestPaymentEntry.test_unallocated_amount_uses_party_currency_precision`

---

<a id="e-acc-pay-302"></a>

### E-ACC-PAY-302 · Residual rounding

`calculation` · trigger `called-by:PaymentEntry.build_gl_map,PaymentEntry.set_difference_amount` · applies to Payment Entry · confidence high

Subtract rounded unallocated times payment rate from raw base remainder. If negative and total allocation exceeds the sum of base allocation and raw remainder divided by rate rounded at party-currency unallocated precision, return zero. Otherwise negate for Pay and round to difference precision.

**Conditions**

- If negative and total allocation exceeds the sum of base allocation and raw remainder divided by rate rounded at party-currency unallocated precision, return zero.
- Otherwise negate for Pay and round to difference precision.

**Steps**

1. Subtract rounded unallocated times payment rate from raw base remainder.
2. If negative and total allocation exceeds the sum of base allocation and raw remainder divided by rate rounded at party-currency unallocated precision, return zero.
3. Otherwise negate for Pay and round to difference precision.

**Formula**

Adjustment = round(direction sign × (raw remainder − unallocated × rate)).

**Evidence** [payment_entry.py L1315–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1315-L1328) `PaymentEntry.get_unallocated_amount_rounding`

**Tests cited** `TestPaymentEntry.test_reconcile_rounded_foreign_advance`, `TestPaymentEntry.test_reconcile_rounded_foreign_advance_with_deduction`

---

<a id="e-acc-pay-303"></a>

### E-ACC-PAY-303 · Exchange deduction uniqueness

`calculation` · trigger `called-by:PaymentEntry.set_amounts` · applies to Payment Entry · confidence high

Round base paid less base received at deduction amount precision. Remove all exchange deductions except the first and remove that too when the result is zero.

**Conditions**

- Remove all exchange deductions except the first and remove that too when the result is zero.

**Formula**

Exchange deduction = round(base paid − base received).

**Evidence** [payment_entry.py L1330–1346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1330-L1346) `PaymentEntry.set_exchange_gain_loss`

**Tests cited** `TestPaymentEntry.test_payment_entry_exchange_gain_loss`

---

<a id="e-acc-pay-304"></a>

### E-ACC-PAY-304 · Exchange defaults

`defaulting` · trigger `called-by:PaymentEntry.set_amounts` · applies to Payment Entry · confidence high

A nonzero exchange difference requires a deduction. If no exchange row remains, the payment looks up the company `exchange_gain_loss_account` and `cost_center`. If either default is missing, the routine identifies the missing setting and stops, raising an error on a submitted payment and warning otherwise. With both defaults it creates a flagged deduction. A new or retained row receives the calculated difference.

**Conditions**

- A nonzero exchange difference requires a deduction.
- If no exchange row remains, the payment looks up the company `exchange_gain_loss_account` and `cost_center`.
- If either default is missing, the routine identifies the missing setting and stops, raising an error on a submitted payment and warning otherwise.
- With both defaults it creates a flagged deduction.

**Steps**

1. A nonzero exchange difference requires a deduction.
2. If no exchange row remains, the payment looks up the company `exchange_gain_loss_account` and `cost_center`.
3. If either default is missing, the routine identifies the missing setting and stops, raising an error on a submitted payment and warning otherwise.
4. With both defaults it creates a flagged deduction.
5. A new or retained row receives the calculated difference.

**Settings**

- Company `exchange_gain_loss_account` and `cost_center` supply new exchange rows.

**Refused when**

- When a submitted payment needs a new exchange deduction but either company default is missing, stop and identify the missing exchange ledger or cost center. An unsubmitted entry receives a warning.

**Evidence** [payment_entry.py L1348–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1348-L1376) `PaymentEntry.set_exchange_gain_loss`; [payment_entry.py L1330–1346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1330-L1346) `PaymentEntry.set_exchange_gain_loss`

**Tests cited** `TestPaymentEntry.test_payment_entry_exchange_gain_loss`

---

<a id="e-acc-pay-305"></a>

### E-ACC-PAY-305 · Payment difference

`calculation` · trigger `called-by:PaymentEntry.set_amounts,PaymentEntry.set_gain_or_loss` · applies to Payment Entry · confidence high

Base party amount is base allocation plus unallocated times source rate for Receive or target otherwise. Start Receive at party less base received plus included taxes, Pay at base paid less party less included taxes and transfers at base paid less base received less included taxes. Subtract all deductions and add unallocated rounding then round at difference precision.

**Conditions**

- Base party amount is base allocation plus unallocated times source rate for Receive or target otherwise.

**Steps**

1. Base party amount is base allocation plus unallocated times source rate for Receive or target otherwise.
2. Start Receive at party less base received plus included taxes, Pay at base paid less party less included taxes and transfers at base paid less base received less included taxes.
3. Subtract all deductions and add unallocated rounding then round at difference precision.

**Formula**

Difference = round(direction balance − deductions + rounding).

**Evidence** [payment_entry.py L1378–1400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1378-L1400) `PaymentEntry.set_difference_amount`

**Tests cited** `TestPaymentEntry.test_payment_entry_write_off_difference`, `TestPaymentEntry.test_multi_currency_payment_entry_with_taxes`

---

<a id="e-acc-pay-306"></a>

### E-ACC-PAY-306 · Included base tax

`calculation` · trigger `called-by:PaymentEntry.get_base_unallocated_amount,PaymentEntry.set_difference_amount` · applies to Payment Entry · confidence high

Skip taxes outside paid amount. Add base tax for Add and subtract for all other included rows.

**Conditions**

- Skip taxes outside paid amount.

**Formula**

Included tax = sum of signed included base tax amounts.

**Evidence** [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `PaymentEntry.get_included_taxes`

**Tests cited** `TestPaymentEntry.test_payment_entry_with_inclusive_tax`

---

<a id="e-acc-pay-307"></a>

### E-ACC-PAY-307 · Prune zero rows

`state` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Drop zero, null and empty-string allocations from memory. For existing documents only delete persisted zero allocations by parent.

**Conditions**

- For existing documents only delete persisted zero allocations by parent.

**Porting notes**

- Skipping new records avoids insert gap locking.

**Evidence** [payment_entry.py L1417–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1417-L1425) `PaymentEntry.clear_unallocated_reference_document_rows`

---

<a id="e-acc-pay-308"></a>

### E-ACC-PAY-308 · Payment title

`defaulting` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Keep a populated title during import. Otherwise use party for Receive and Pay or source and destination separated by a spaced hyphen for transfers.

**Conditions**

- Otherwise use party for Receive and Pay or source and destination separated by a spaced hyphen for transfers.

**Evidence** [payment_entry.py L1427–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1427-L1435) `PaymentEntry.set_title`

---

<a id="e-acc-pay-309"></a>

### E-ACC-PAY-309 · Bank evidence

`validation` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Check destination on Receive and source otherwise. If its cached type is Bank reject either missing reference number or missing reference date and require both. The schema independently marks both fields required if either ledger type is Bank. See [E-ACC-PAY-005](/kb/rules/e-acc-pay-1/#e-acc-pay-005).

**Conditions**

- Check destination on Receive and source otherwise.
- If its cached type is Bank reject either missing reference number or missing reference date and require both.

**Refused when**

- If its cached type is Bank reject either missing reference number or missing reference date and require both.

**Evidence** [payment_entry.py L1437–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1437-L1443) `PaymentEntry.validate_transaction_reference`

---

<a id="e-acc-pay-310"></a>

### E-ACC-PAY-310 · Generated remarks

`defaulting` · trigger `called-by:PaymentEntry.validate` · applies to Payment Entry · confidence high

Leave custom remarks alone. Describe transfer using source currency, paid and both accounts, Receive using source paid and party or Pay using destination received and party. Append reference and date if numbered, nonzero party allocations with voucher identities for Receive and Pay, then nonzero company currency deductions with accounts, each on a new line.

**Conditions**

- Append reference and date if numbered, nonzero party allocations with voucher identities for Receive and Pay, then nonzero company currency deductions with accounts, each on a new line.

**Steps**

1. Leave custom remarks alone.
2. Describe transfer using source currency, paid and both accounts, Receive using source paid and party or Pay using destination received and party.
3. Append reference and date if numbered, nonzero party allocations with voucher identities for Receive and Pay, then nonzero company currency deductions with accounts, each on a new line.

**Evidence** [payment_entry.py L1445–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1445-L1492) `PaymentEntry.set_remarks`

---

<a id="e-acc-pay-311"></a>

### E-ACC-PAY-311 · Transaction currency

`defaulting` · trigger `called-by:PaymentEntry.build_gl_map,PaymentEntry.make_advance_gl_entries` · applies to Payment Entry · confidence high

Start with company currency and one. Prefer foreign source currency and source rate, else foreign destination and target rate. Fill only missing transaction currency and rate keys on each ledger row.

**Conditions**

- Start with company currency and one.
- Fill only missing transaction currency and rate keys on each ledger row.

**Steps**

1. Start with company currency and one.
2. Prefer foreign source currency and source rate, else foreign destination and target rate.
3. Fill only missing transaction currency and rate keys on each ledger row.

**Evidence** [payment_entry.py L1494–1504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1494-L1504) `PaymentEntry.set_transaction_currency_and_rate`; [payment_entry.py L1527–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1527-L1530) `PaymentEntry.set_transaction_currency_and_rate_in_gl_map`

---

<a id="e-acc-pay-312"></a>

### E-ACC-PAY-312 · Posting sequence

`integration` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence high

Initialize missing party binding for Receive or Pay and select transaction currency. Append party, bank, deduction, tax and regional rows in order. For nonzero unallocated rounding request a round-off row with base residual, residual divided by transaction rate and difference precision. Fill transaction defaults last.

**Conditions**

- For nonzero unallocated rounding request a round-off row with base residual, residual divided by transaction rate and difference precision.

**Steps**

1. Initialize missing party binding for Receive or Pay and select transaction currency.
2. Append party, bank, deduction, tax and regional rows in order.
3. For nonzero unallocated rounding request a round-off row with base residual, residual divided by transaction rate and difference precision.
4. Fill transaction defaults last.

**Evidence** [payment_entry.py L1506–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1525) `PaymentEntry.build_gl_map`

**Tests cited** `TestPaymentEntry.test_reconcile_rounded_foreign_advance`

---

<a id="e-acc-pay-313"></a>

### E-ACC-PAY-313 · Post or reverse

`integration` · trigger `called-by:PaymentEntry.on_submit,PaymentEntry.on_cancel` · applies to Payment Entry · confidence high

Build the map and pass Accounts Settings `merge_similar_account_heads` to both processing and posting along with cancellation and advance adjustment flags for posting. On cancellation cancel linked exchange journals, otherwise create exchange journals. Finally process separate advance entries in the same cancellation mode. Merging defaults off. Cancellation selects system-generated submitted exchange journals through submitted reference rows matching this payment type and number and cancels them all.

**Conditions**

- Build the map and pass Accounts Settings `merge_similar_account_heads` to both processing and posting along with cancellation and advance adjustment flags for posting.
- On cancellation cancel linked exchange journals, otherwise create exchange journals.

**Steps**

1. Build the map and pass Accounts Settings `merge_similar_account_heads` to both processing and posting along with cancellation and advance adjustment flags for posting.
2. On cancellation cancel linked exchange journals, otherwise create exchange journals.
3. Finally process separate advance entries in the same cancellation mode.

**Settings**

- Accounts Settings `merge_similar_account_heads` controls ledger merging.

**Evidence** [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [accounts_settings.json L403–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L403-L409) `<module>`; [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`

**Tests cited** `TestPaymentEntry.test_payment_entry_merges_gl_entries_with_same_account_head`, `TestPaymentEntry.test_payment_entry_does_not_merge_gl_entries_when_setting_disabled`, `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-314"></a>

### E-ACC-PAY-314 · Round-off balance

`posting` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence high

For nonzero residual use ordinary or opening round-off ledger according to map opening entries. Reject missing opening ledger for opening balances and request company setup. Subtract existing round-off net debits in each currency, round base at the supplied precision and remove the last existing row if absolute base is below one precision unit. Otherwise update that row or append one using first-row voucher data, round-off cost center, no party or target and matching opening state. Debit negative and credit positive differences independently in base and transaction currencies. First require the company round-off ledger or fallback expense default and a center. Prefer the stored voucher center when supported and populated, then the company round-off center. Any opening row selects the opening ledger. Copy base amounts to the account pair. If all enabled dimensions exist on the voucher, copy their stored values. Otherwise use matching company defaults for dimensions mandatory for the account report type, profit and loss or balance sheet. The payment map supplies unallocated rounding divided by the transaction rate for the transaction difference. The subsequent ledger balance check instead supplies both computed differences and uses company debit precision as in [E-ACC-PAY-524](/kb/rules/e-acc-pay-5/#e-acc-pay-524).

**Conditions**

- Reject missing opening ledger for opening balances and request company setup.
- Subtract existing round-off net debits in each currency, round base at the supplied precision and remove the last existing row if absolute base is below one precision unit.
- Otherwise update that row or append one using first-row voucher data, round-off cost center, no party or target and matching opening state.

**Steps**

1. For nonzero residual use ordinary or opening round-off ledger according to map opening entries.
2. Reject missing opening ledger for opening balances and request company setup.
3. Subtract existing round-off net debits in each currency, round base at the supplied precision and remove the last existing row if absolute base is below one precision unit.
4. Otherwise update that row or append one using first-row voucher data, round-off cost center, no party or target and matching opening state.
5. Debit negative and credit positive differences independently in base and transaction currencies.

**Refused when**

- Reject missing opening ledger for opening balances and request company setup.
- If neither ledger is set, request the company round-off account.
- If both centers are missing, request the company round-off center.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Round-off for negative excess | Round-off for positive excess | Absolute adjusted imbalance | Reverse with payment |

**Evidence** [payment_entry.py L1517–1523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1517-L1523) `PaymentEntry.build_gl_map`; [general_ledger.py L591–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L591-L661) `make_round_off_gle`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L584–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L584-L588) `has_opening_entries`; [general_ledger.py L664–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L664-L691) `update_accounting_dimensions`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`; [general_ledger.py L510–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L542) `process_debit_credit_difference`; [general_ledger.py L510–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L533) `process_debit_credit_difference`

**Tests cited** `TestPaymentEntry.test_reconcile_rounded_foreign_advance`

---

<a id="e-acc-pay-315"></a>

### E-ACC-PAY-315 · Party posting side

`posting` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

Skip without party account. Offset against destination for Receive and source otherwise. For each reference reset to credit on Receive and debit otherwise. Use payment cost center or sales invoice center if missing. Reverse the chosen side before signed posting only for negative sales or purchase invoice allocations with Receivable Pay or Payable Receive.

**Conditions**

- Skip without party account.
- Offset against destination for Receive and source otherwise.
- For each reference reset to credit on Receive and debit otherwise.
- Use payment cost center or sales invoice center if missing.
- Reverse the chosen side before signed posting only for negative sales or purchase invoice allocations with Receivable Pay or Payable Receive.

**Steps**

1. Skip without party account.
2. Offset against destination for Receive and source otherwise.
3. For each reference reset to credit on Receive and debit otherwise.
4. Use payment cost center or sales invoice center if missing.
5. Reverse the chosen side before signed posting only for negative sales or purchase invoice allocations with Receivable Pay or Payable Receive.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party on Pay | Party on Receive | Signed allocation with specified negative exceptions | Reverse with payment |

**Evidence** [payment_entry.py L1546–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1590) `PaymentEntry.add_party_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`

**Tests cited** `TestPaymentEntry.test_payment_against_negative_sales_invoice`, `TestPaymentEntry.test_receive_payment_from_payable_party_type`

---

<a id="e-acc-pay-316"></a>

### E-ACC-PAY-316 · Party posting identity

`posting` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

The party ledger is required to build these rows. Reset to credit against the destination on Receive or debit against the source otherwise for each reference. Prefer the payment center and fall back only for Sales Invoice to its center. Before normalizing signs, switch sides only on a negative sales or purchase invoice allocation for Receivable Pay or Payable Receive. Multiply the signed party amount by source rate on Receive, target on Pay or one otherwise and round at base paid precision as in [E-ACC-PAY-299](/kb/rules/e-acc-pay-3/#e-acc-pay-299). Use the allocation in matching transaction currency or divide base by transaction rate otherwise, but store the target rate. Carry advance links, replacing them with the reference for advance types. Target the payment for advance types or separate booking and the reference otherwise. Apply negative-side normalization and optional netting as in [E-ACC-PAY-493](/kb/rules/e-acc-pay-5/#e-acc-pay-493). Cancellation creates payment reversals and checks period, freeze and closing restrictions before swapping all three pairs on rows with base or account activity. [E-ACC-PAY-474](/kb/rules/e-acc-pay-4/#e-acc-pay-474) specifies selection and cancellation flags. The switch tests the account class registered for the party type. In each currency pair first make equal negative sides positive. Move negative debit to credit, then any remaining negative credit to debit. With net posting enabled and both sides nonzero retain only the excess on its side. Mutable cancellations mark originals and reversals cancelled, matching voucher detail for partial cancellation. Immutable offsets stay active on the supplied date or today.

**Conditions**

- A party ledger exists and the payment has references.
- The negative switch requires an invoice, negative allocation and the stated account class and direction.
- Reversal requires cancellation and a nonempty map.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Initially the party for Pay, subject to the invoice switch and sign normalization. | Initially the party for Receive, subject to the invoice switch and sign normalization. | Signed allocation in party currency and its base and transaction equivalents, normalized after map construction. | Swap all pairs. Mutable books mark originals and reversals cancelled, matching detail for partial cancellation. Immutable reversals stay active on the supplied date or today. |

**Evidence** [payment_entry.py L1592–1636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1592-L1636) `PaymentEntry.add_party_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [payment_entry.py L1546–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1590) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1546–1548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1548) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L777–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L777-L817) `make_reverse_gl_entries`

**Tests cited** `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`, `TestPaymentEntry.test_advance_as_liability_against_order`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-317"></a>

### E-ACC-PAY-317 · Unallocated posting

`posting` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

For nonzero unallocated amount credit the party on Receive and debit otherwise at payment rate with header cost center. Use unallocated directly for matching transaction currency else base divided by transaction rate. Point to this payment explicitly only for separate advances. Without a party ledger this branch is skipped too. The base product has no explicit precision rounding here.

**Conditions**

- The payment has a party ledger. Without one the posting routine returns immediately.
- For nonzero unallocated amount credit the party on Receive and debit otherwise at payment rate with header cost center.
- Point to this payment explicitly only for separate advances.

**Steps**

1. For nonzero unallocated amount credit the party on Receive and debit otherwise at payment rate with header cost center.
2. Use unallocated directly for matching transaction currency else base divided by transaction rate.
3. Point to this payment explicitly only for separate advances.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Party for outgoing | Party for incoming | Unallocated times payment rate in base | Reverse with payment |

**Evidence** [payment_entry.py L1638–1670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1638-L1670) `PaymentEntry.add_party_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [payment_entry.py L1546–1548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1548) `PaymentEntry.add_party_gl_entries`; [payment_entry.py L1546–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1546-L1554) `PaymentEntry.add_party_gl_entries`

**Tests cited** `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`

---

<a id="e-acc-pay-318"></a>

### E-ACC-PAY-318 · Advance transfer scope

`integration` · trigger `called-by:PaymentEntry.make_gl_entries` · applies to Payment Entry · confidence high

Initialize transaction currency and build transfers only with separate booking. Restrict to a supplied reference name if present and sales invoices, purchase invoices, journals or payments. On cancellation use partial reversal, otherwise post with `update_outstanding` default Yes.

**Conditions**

- Initialize transaction currency and build transfers only with separate booking.
- Restrict to a supplied reference name if present and sales invoices, purchase invoices, journals or payments.
- On cancellation use partial reversal, otherwise post with `update_outstanding` default Yes.

**Steps**

1. Initialize transaction currency and build transfers only with separate booking.
2. Restrict to a supplied reference name if present and sales invoices, purchase invoices, journals or payments.
3. On cancellation use partial reversal, otherwise post with `update_outstanding` default Yes.

**Evidence** [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`

**Tests cited** `TestPaymentEntry.test_reverse_payment_reconciliation`, `TestPaymentEntry.test_advance_reverse_payment_reconciliation`

---

<a id="e-acc-pay-319"></a>

### E-ACC-PAY-319 · Advance target selection

`defaulting` · trigger `called-by:PaymentEntry.add_advance_gl_for_reference` · applies to Payment Entry · confidence high

Credit the sales invoice account and debit the purchase invoice account. For payment references use own party ledger and credit only for a referenced Receivable Pay, otherwise debit. For journals use reference account and credit only for Customer Receive, otherwise debit.

**Conditions**

- Separate booking must be enabled. Only sales invoices, purchase invoices, journals and payments qualify. A supplied reference restricts processing to the matching child name.
- For payment references use own party ledger and credit only for a referenced Receivable Pay, otherwise debit.
- For journals use reference account and credit only for Customer Receive, otherwise debit.

**Steps**

1. Credit the sales invoice account and debit the purchase invoice account.
2. For payment references use own party ledger and credit only for a referenced Receivable Pay, otherwise debit.
3. For journals use reference account and credit only for Customer Receive, otherwise debit.

**Evidence** [payment_entry.py L1702–1720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1702-L1720) `PaymentEntry.get_dr_and_account_for_advances`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`

**Tests cited** `TestPaymentReconciliation.test_advance_payment_reconciliation_against_journal_for_customer`, `TestPaymentReconciliation.test_advance_payment_reconciliation_against_journal_for_supplier`

---

<a id="e-acc-pay-320"></a>

### E-ACC-PAY-320 · Effective posting date

`defaulting` · trigger `called-by:PaymentEntry.add_advance_gl_entries` · applies to Payment Entry · confidence high

Use existing `reconcile_effect_on`, otherwise derive and store it. Default to payment posting date including Advance Payment Date. For Oldest Of Invoice Or Advance take the later of target date and payment date, using transaction date for orders and posting date otherwise. Reconciliation Date uses today. Company configuration defaults to Oldest Of Invoice Or Advance.

**Conditions**

- Separate booking must be enabled. Only sales invoices, purchase invoices, journals and payments qualify. A supplied reference restricts processing to the matching child name.
- Use existing `reconcile_effect_on`, otherwise derive and store it.
- For Oldest Of Invoice Or Advance take the later of target date and payment date, using transaction date for orders and posting date otherwise.

**Steps**

1. Use existing `reconcile_effect_on`, otherwise derive and store it.
2. Default to payment posting date including Advance Payment Date.
3. For Oldest Of Invoice Or Advance take the later of target date and payment date, using transaction date for orders and posting date otherwise.
4. Reconciliation Date uses today.

**Settings**

- Company `reconciliation_takes_effect_on` controls fallback date.

**Evidence** [payment_entry.py L1722–1740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1740) `PaymentEntry.add_advance_gl_for_reference`; [utils.py L849–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L849-L869) `get_reconciliation_effect_date`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [company.json L971–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L971-L980) `<module>`

**Tests cited** `TestPaymentReconciliation.test_advance_payment_reconciliation_date`, `TestPaymentReconciliation.test_advance_payment_reconciliation_date_for_older_date`

---

<a id="e-acc-pay-321"></a>

### E-ACC-PAY-321 · Separate advance pair

`posting` · trigger `called-by:PaymentEntry.add_advance_gl_entries` · applies to Payment Entry · confidence high

Post selected side against referenced voucher and opposite side on party ledger against this payment, preserving advance identity. Use base allocation, signed account allocation and either matching party allocation or base divided by transaction rate. The reused arguments clear original base and account amounts but retain the earlier transaction side. Both rows carry company posting context, payment identity, reference child name as detail, party type and party, party currency, cost center and the selected effective date. Each base allocation is rounded at base paid precision under [E-ACC-PAY-299](/kb/rules/e-acc-pay-3/#e-acc-pay-299).

**Conditions**

- Separate booking must be enabled. Only sales invoices, purchase invoices, journals and payments qualify. A supplied reference restricts processing to the matching child name.

**Steps**

1. Post selected side against referenced voucher and opposite side on party ledger against this payment, preserving advance identity.
2. Use base allocation, signed account allocation and either matching party allocation or base divided by transaction rate.
3. The reused arguments clear original base and account amounts but retain the earlier transaction side.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase invoice ledger or the debit-side target chosen for a journal or payment. Otherwise use the party ledger. | Sales invoice ledger or the credit-side target chosen for a journal or payment. Otherwise use the party ledger. | Signed allocation in account currency, its base valuation and the matching or converted transaction value. | Reverse the applicable advance rows using partial cancellation. |

**Evidence** [payment_entry.py L1742–1791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1742-L1791) `PaymentEntry.add_advance_gl_for_reference`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [payment_entry.py L1702–1720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1702-L1720) `PaymentEntry.get_dr_and_account_for_advances`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1722–1743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1743) `PaymentEntry.add_advance_gl_for_reference`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`

**Tests cited** `TestPaymentEntry.test_advance_reverse_payment_reconciliation`, `TestPaymentReconciliation.test_advance_payment_reconciliation_against_journal_for_customer`

---

<a id="e-acc-pay-322"></a>

### E-ACC-PAY-322 · Bank legs

`posting` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

Pay and Internal Transfer credit source for paid amount with net posting enabled. Receive and Internal Transfer debit destination for received amount. Use party as opposing identity except transfers use the other account. Carry header cost center and corresponding base amounts. Transaction amounts use matching account amount else base divided by transaction rate.

**Conditions**

- Pay and Internal Transfer credit source for paid amount with net posting enabled.
- Use party as opposing identity except transfers use the other account.

**Steps**

1. Pay and Internal Transfer credit source for paid amount with net posting enabled.
2. Receive and Internal Transfer debit destination for received amount.
3. Use party as opposing identity except transfers use the other account.
4. Carry header cost center and corresponding base amounts.
5. Transaction amounts use matching account amount else base divided by transaction rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Destination on receipt or transfer | Source on payment or transfer | Paid and received in respective account currencies | Reverse with payment |

**Evidence** [payment_entry.py L1793–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1793-L1828) `PaymentEntry.add_bank_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`

**Tests cited** `TestPaymentEntry.test_internal_transfer_usd_to_inr`, `TestPaymentEntry.test_gl_of_multi_currency_payment_transaction`

---

<a id="e-acc-pay-323"></a>

### E-ACC-PAY-323 · Tax ledger

`posting` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

Reject a tax head outside company currency and identify required currency. For Pay and Internal Transfer debit Add and credit otherwise, reversing these sides for Receive. Offset against party or fallback source for outgoing and destination for receipt. Use row cost center, net posting, tax amount in base field, base tax in account field and base tax divided by transaction rate in transaction field.

**Conditions**

- Reject a tax head outside company currency and identify required currency.
- For Pay and Internal Transfer debit Add and credit otherwise, reversing these sides for Receive.

**Steps**

1. Reject a tax head outside company currency and identify required currency.
2. For Pay and Internal Transfer debit Add and credit otherwise, reversing these sides for Receive.
3. Offset against party or fallback source for outgoing and destination for receipt.
4. Use row cost center, net posting, tax amount in base field, base tax in account field and base tax divided by transaction rate in transaction field.

**Refused when**

- Reject a tax head outside company currency and identify required currency.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Add outgoing or Deduct incoming | Add incoming or Deduct outgoing | Row tax amount | Reverse with payment |

**Evidence** [payment_entry.py L1830–1866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1830-L1866) `PaymentEntry.add_tax_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`

**Tests cited** `TestPaymentEntry.test_gl_of_multi_currency_payment_with_taxes`

---

<a id="e-acc-pay-324"></a>

### E-ACC-PAY-324 · Tax counterleg

`posting` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

Only for excluded taxes post opposite on destination for Receive or source for Pay and transfer. Keep tax amount as base. Use base tax for company payment currency, otherwise tax divided by target rate for Receive or source rate otherwise rounded at paid precision. Divide that account amount by transaction rate for transaction value. Pass tax ledger currency and header cost center with net posting. The reverse entry uses the same opposing identity as the tax side. The currency argument remains the tax ledger currency even for foreign payment accounts.

**Conditions**

- Only for excluded taxes post opposite on destination for Receive or source for Pay and transfer.
- Use base tax for company payment currency, otherwise tax divided by target rate for Receive or source rate otherwise rounded at paid precision.
- Pass tax ledger currency and header cost center with net posting.

**Steps**

1. Only for excluded taxes post opposite on destination for Receive or source for Pay and transfer.
2. Keep tax amount as base.
3. Use base tax for company payment currency, otherwise tax divided by target rate for Receive or source rate otherwise rounded at paid precision.
4. Divide that account amount by transaction rate for transaction value.
5. Pass tax ledger currency and header cost center with net posting.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Payment ledger opposite tax credit | Payment ledger opposite tax debit | Excluded tax | Reverse with payment |

**Evidence** [payment_entry.py L1868–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1868-L1893) `PaymentEntry.add_tax_gl_entries`; [payment_entry.py L1919–1923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1919-L1923) `PaymentEntry.get_party_account_for_taxes`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [payment_entry.py L1836–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1836-L1847) `PaymentEntry.add_tax_gl_entries`

**Tests cited** `TestPaymentEntry.test_gl_of_multi_currency_payment_with_taxes`

---

<a id="e-acc-pay-325"></a>

### E-ACC-PAY-325 · Adjustment legs

`posting` · trigger `called-by:PaymentEntry.build_gl_map` · applies to Payment Entry · confidence high

Skip zero deductions. Reject accounts outside company currency and name required currency. Debit signed amount in base and account currency against party or source with row cost center. Divide by transaction rate for transaction amount.

**Conditions**

- Skip zero deductions.
- Reject accounts outside company currency and name required currency.
- Debit signed amount in base and account currency against party or source with row cost center.

**Steps**

1. Skip zero deductions.
2. Reject accounts outside company currency and name required currency.
3. Debit signed amount in base and account currency against party or source with row cost center.
4. Divide by transaction rate for transaction amount.

**Refused when**

- Reject accounts outside company currency and name required currency.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Deduction ledger | Negative deduction after normalization | Signed deduction in company currency | Reverse with payment |

**Evidence** [payment_entry.py L1895–1917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1895-L1917) `PaymentEntry.add_deductions_gl_entries`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`

**Tests cited** `TestPaymentEntry.test_payment_entry_write_off_difference`

---

<a id="e-acc-pay-326"></a>

### E-ACC-PAY-326 · Transaction conversion

`calculation` · trigger `called-by:PaymentEntry.get_value_in_transaction_currency` · applies to Payment Entry · confidence high

Divide the requested ledger field, default zero, by source rate when source is foreign and target rate otherwise. Fall back to one for a false rate. The account currency parameter does not influence this choice.

**Conditions**

- Divide the requested ledger field, default zero, by source rate when source is foreign and target rate otherwise.

**Steps**

1. Divide the requested ledger field, default zero, by source rate when source is foreign and target rate otherwise.
2. Fall back to one for a false rate.
3. The account currency parameter does not influence this choice.

**Porting notes**

- The shared ledger builder excludes Payment Entry from its automatic transaction currency calculation. Preserve this helper for direct calls.

**Formula**

Value = field ÷ selected rate.

**Evidence** [payment_entry.py L1925–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1925-L1931) `PaymentEntry.get_value_in_transaction_currency`; [accounts_controller.py L1768–1782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1768-L1782) `AccountsController.get_gl_dict`

---

<a id="e-acc-pay-327"></a>

### E-ACC-PAY-327 · Recurring evidence

`defaulting` · trigger `on_recurring` · applies to Payment Entry · confidence high

Set reference number to original document name and reference date to today on recurrence.

**Evidence** [payment_entry.py L1933–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1933-L1935) `PaymentEntry.on_recurring`

---

<a id="e-acc-pay-328"></a>

### E-ACC-PAY-328 · Tax deduction suggestion

`calculation` · trigger `called-by:PaymentEntry.calculate_deductions` · applies to Payment Entry · confidence high

Return the tax head, company cost center and percentage of total allocated as deduction amount.

**Porting notes**

- This rule describes a direct invocation. No automatic call from the package workflow was established.

**Formula**

Amount = total allocated × tax rate ÷ 100.

**Evidence** [payment_entry.py L1937–1942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1937-L1942) `PaymentEntry.calculate_deductions`

---

<a id="e-acc-pay-329"></a>

### E-ACC-PAY-329 · Append difference

`defaulting` · trigger `called-by:PaymentEntry.set_gain_or_loss` · applies to Payment Entry · confidence high

If the payment difference is zero or absent, the payment recalculates it. The proposed deduction starts at that amount, then uses any replacement values supplied with the account details. Only a nonzero resulting amount causes the payment to append the deduction and recompute the unallocated amount.

**Conditions**

- If the payment difference is zero or absent, the payment recalculates it.
- The proposed deduction starts at that amount, then uses any replacement values supplied with the account details.
- Only a nonzero resulting amount causes the payment to append the deduction and recompute the unallocated amount.

**Steps**

1. If the payment difference is zero or absent, the payment recalculates it.
2. The proposed deduction starts at that amount, then uses any replacement values supplied with the account details.
3. Only a nonzero resulting amount causes the payment to append the deduction and recompute the unallocated amount.

**Porting notes**

- This rule describes a direct invocation. No automatic call from the package workflow was established.

**Evidence** [payment_entry.py L1944–1958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1944-L1958) `PaymentEntry.set_gain_or_loss`

---

<a id="e-acc-pay-330"></a>

### E-ACC-PAY-330 · Party exchange rate

`defaulting` · trigger `called-by:PaymentEntry.allocate_amount_to_references,PaymentEntry.set_unallocated_amount,PaymentEntry.add_party_gl_entries,PaymentEntry.get_unallocated_amount_rounding` · applies to Payment Entry · confidence high

A receipt uses the source exchange rate as the payment rate. Every other payment direction uses the target exchange rate.

**Evidence** [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

---

<a id="e-acc-pay-331"></a>

### E-ACC-PAY-331 · Tax reset

`defaulting` · trigger `called-by:PaymentEntry.apply_taxes` · applies to Payment Entry · confidence high

Validate charges and inclusion for each row. Zero total and both item fractions and clear amount except for Actual. Initialize paid after tax from base paid. See [E-ACC-PAY-467](/kb/rules/e-acc-pay-4/#e-acc-pay-467) and [E-ACC-PAY-347](/kb/rules/e-acc-pay-3/#e-acc-pay-347) through [E-ACC-PAY-349](/kb/rules/e-acc-pay-3/#e-acc-pay-349) for the two validation passes.

**Conditions**

- Zero total and both item fractions and clear amount except for Actual.
- Initialize paid after tax from base paid.

**Steps**

1. Validate charges and inclusion for each row.
2. Zero total and both item fractions and clear amount except for Actual.
3. Initialize paid after tax from base paid.

**Evidence** [payment_entry.py L1963–1976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1963-L1976) `PaymentEntry.initialize_taxes`

---

<a id="e-acc-pay-332"></a>

### E-ACC-PAY-332 · Extract inclusive tax

`calculation` · trigger `called-by:PaymentEntry.apply_taxes` · applies to Payment Entry · confidence high

Skip if no included row. Compute each row fraction and running grand fraction starting at one plus first fraction. Divide base paid by one plus all fractions without field rounding.

**Conditions**

- Skip if no included row.
- Divide base paid by one plus all fractions without field rounding.

**Steps**

1. Skip if no included row.
2. Compute each row fraction and running grand fraction starting at one plus first fraction.
3. Divide base paid by one plus all fractions without field rounding.

**Formula**

Exclusive = base paid ÷ (1 + sum of fractions).

**Evidence** [payment_entry.py L1978–1995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1978-L1995) `PaymentEntry.determine_exclusive_rate`

**Tests cited** `TestPaymentEntry.test_payment_entry_with_inclusive_tax`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-333"></a>

### E-ACC-PAY-333 · Tax accumulation

`calculation` · trigger `called-by:PaymentEntry.apply_taxes` · applies to Payment Entry · confidence high

Reset both tax totals. Capture Actual amounts rounded at row tax precision by index. Compute each charge, subtract it from its Actual remainder when applicable and add remainder back only for a final Actual row. Store amount and base amount before negating Deduct for accumulation. Add signed charge to initial paid after tax or previous total, round to row total precision and copy to base total.

**Conditions**

- Compute each charge, subtract it from its Actual remainder when applicable and add remainder back only for a final Actual row.
- Store amount and base amount before negating Deduct for accumulation.
- Add signed charge to initial paid after tax or previous total, round to row total precision and copy to base total.

**Steps**

1. Reset both tax totals.
2. Capture Actual amounts rounded at row tax precision by index.
3. Compute each charge, subtract it from its Actual remainder when applicable and add remainder back only for a final Actual row.
4. Store amount and base amount before negating Deduct for accumulation.
5. Add signed charge to initial paid after tax or previous total, round to row total precision and copy to base total.

**Formula**

Row total = round(previous running balance + signed charge).

**Evidence** [payment_entry.py L1997–2032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1997-L2032) `PaymentEntry.calculate_taxes`

**Tests cited** `TestPaymentEntry.test_multi_currency_payment_entry_with_taxes`

---

<a id="e-acc-pay-334"></a>

### E-ACC-PAY-334 · Tax currency totals

`calculation` · trigger `called-by:PaymentEntry.apply_taxes` · applies to Payment Entry · confidence high

For Pay divide signed tax by target rate if tax currency differs from destination, for Receive divide by source rate if different from source. Otherwise use unchanged charge for those directions. Transfers accumulate only base. Always add signed charge to base taxes and set paid after tax to last base total if rows exist.

**Conditions**

- For Pay divide signed tax by target rate if tax currency differs from destination, for Receive divide by source rate if different from source.
- Otherwise use unchanged charge for those directions.
- Transfers accumulate only base.
- Always add signed charge to base taxes and set paid after tax to last base total if rows exist.

**Steps**

1. For Pay divide signed tax by target rate if tax currency differs from destination, for Receive divide by source rate if different from source.
2. Otherwise use unchanged charge for those directions.
3. Transfers accumulate only base.
4. Always add signed charge to base taxes and set paid after tax to last base total if rows exist.

**Formula**

Base taxes = sum of signed charges.

**Evidence** [payment_entry.py L2034–2048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2034-L2048) `PaymentEntry.calculate_taxes`

**Tests cited** `TestPaymentEntry.test_multi_currency_payment_entry_with_taxes`

---

<a id="e-acc-pay-335"></a>

### E-ACC-PAY-335 · Charge basis

`calculation` · trigger `called-by:PaymentEntry.calculate_taxes` · applies to Payment Entry · confidence high

Reject previous amount or previous total methods on the first row and explain the missing predecessor. Default a missing row identifier for these types to the preceding index. Round Actual at tax precision. For paid, previous amount or previous total methods multiply initial paid after tax, referenced charge or referenced running total respectively by rate divided by 100. Previous amount uses the stored charge before the Deduct sign. Previous total uses the already rounded running total. Percentage results have no explicit field rounding here.

**Conditions**

- Reject previous amount or previous total methods on the first row and explain the missing predecessor.
- For paid, previous amount or previous total methods multiply initial paid after tax, referenced charge or referenced running total respectively by rate divided by 100.

**Steps**

1. Reject previous amount or previous total methods on the first row and explain the missing predecessor.
2. Default a missing row identifier for these types to the preceding index.
3. Round Actual at tax precision.
4. For paid, previous amount or previous total methods multiply initial paid after tax, referenced charge or referenced running total respectively by rate divided by 100.

**Refused when**

- Reject previous amount or previous total methods on the first row and explain the missing predecessor.

**Formula**

Percentage charge = basis × rate ÷ 100.

**Evidence** [payment_entry.py L2050–2075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2050-L2075) `PaymentEntry.get_current_tax_amount`; [payment_entry.py L1997–2032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1997-L2032) `PaymentEntry.calculate_taxes`; [payment_entry.py L2017–2032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2017-L2032) `PaymentEntry.calculate_taxes`

**Tests cited** `TestPaymentEntry.test_payment_entry_with_inclusive_tax`

---

<a id="e-acc-pay-336"></a>

### E-ACC-PAY-336 · Inclusive fractions

`calculation` · trigger `called-by:PaymentEntry.determine_exclusive_rate` · applies to Payment Entry · confidence high

Unincluded or unhandled charges contribute zero. For included paid-basis use rate divided by 100. For previous amount or total multiply that ratio by the one-based referenced tax fraction or grand fraction respectively. Negate Deduct.

**Steps**

1. Unincluded or unhandled charges contribute zero.
2. For included paid-basis use rate divided by 100.
3. For previous amount or total multiply that ratio by the one-based referenced tax fraction or grand fraction respectively.
4. Negate Deduct.

**Formula**

Fraction = signed percentage ratio × applicable fraction.

**Evidence** [payment_entry.py L2077–2097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2077-L2097) `PaymentEntry.get_current_tax_fraction`

**Tests cited** `TestPaymentEntry.test_payment_entry_with_inclusive_tax`

---

<a id="e-acc-pay-337"></a>

### E-ACC-PAY-337 · Suggest unique requests

`integration` · trigger `called-by:PaymentEntry.before_save` · applies to Payment Entry · confidence high

Match complete unlinked reference pairs with nonzero allocation to submitted requests outside Paid on exact type, name and outstanding. Group by this triple and expose only unique matches with request name in the response. Leave response alone without matches.

**Conditions**

- Match complete unlinked reference pairs with nonzero allocation to submitted requests outside Paid on exact type, name and outstanding.
- Group by this triple and expose only unique matches with request name in the response.
- Leave response alone without matches.

**Steps**

1. Match complete unlinked reference pairs with nonzero allocation to submitted requests outside Paid on exact type, name and outstanding.
2. Group by this triple and expose only unique matches with request name in the response.
3. Leave response alone without matches.

**Evidence** [payment_entry.py L2099–2114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2099-L2114) `PaymentEntry.set_matched_unset_payment_requests_to_response`; [payment_entry.py L2328–2380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2328-L2380) `get_matched_payment_request_of_references`

---

<a id="e-acc-pay-338"></a>

### E-ACC-PAY-338 · Allocation funds

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.PaymentEntry.allocate_amount_to_references` · applies to Payment Entry · confidence high

Without references return. When allocation is disabled zero every allocation and stop. Otherwise convert nonexchange deductions by payment rate, add for Receive or subtract otherwise and round funds at paid precision. Sum absolute balances separately for positive and nonpositive rows including orders. Start both allocation pools at zero. Only a nonzero deduction sum triggers division. Disabling allocation preserves request links. The deduction divisor is the source exchange rate for Receive and target rate otherwise, with no fallback for zero.

**Conditions**

- Without references return.
- When allocation is disabled zero every allocation and stop.
- Otherwise convert nonexchange deductions by payment rate, add for Receive or subtract otherwise and round funds at paid precision.

**Steps**

1. Without references return.
2. When allocation is disabled zero every allocation and stop.
3. Otherwise convert nonexchange deductions by payment rate, add for Receive or subtract otherwise and round funds at paid precision.
4. Sum absolute balances separately for positive and nonpositive rows including orders.
5. Start both allocation pools at zero.

**Formula**

Funds = round(input ± nonexchange deductions ÷ rate).

**Evidence** [payment_entry.py L2117–2155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2117-L2155) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

**Tests cited** `TestPaymentEntry.test_reallocation_with_deductions`

---

<a id="e-acc-pay-339"></a>

### E-ACC-PAY-339 · Normal allocation pools

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.PaymentEntry.allocate_amount_to_references` · applies to Payment Entry · confidence high

For Customer Receive or Supplier or Employee Pay use negative funds only when positive outstanding exceeds paid. Cap them at the lesser of rounded shortfall and total negative magnitude. Add this offset to paid to form positive funds.

**Conditions**

- For Customer Receive or Supplier or Employee Pay use negative funds only when positive outstanding exceeds paid.

**Steps**

1. For Customer Receive or Supplier or Employee Pay use negative funds only when positive outstanding exceeds paid.
2. Cap them at the lesser of rounded shortfall and total negative magnitude.
3. Add this offset to paid to form positive funds.

**Formula**

Positive pool = paid + negative pool.

**Evidence** [payment_entry.py L2157–2168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2157-L2168) `PaymentEntry.allocate_amount_to_references`

**Tests cited** `TestPaymentEntry.test_payment_against_partial_return_invoice`

---

<a id="e-acc-pay-340"></a>

### E-ACC-PAY-340 · Reverse allocation pools

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.PaymentEntry.allocate_amount_to_references` · applies to Payment Entry · confidence high

For other Customer or Supplier directions warn and return if paid exceeds total negative magnitude, distinguishing missing negatives from insufficient negatives. Otherwise positive pool is rounded negative magnitude less paid and negative pool is paid plus the smaller of positive outstanding and positive pool. Other party and direction combinations retain zero pools. The warning path exits before either reference pass.

**Conditions**

- For other Customer or Supplier directions warn and return if paid exceeds total negative magnitude, distinguishing missing negatives from insufficient negatives.
- Otherwise positive pool is rounded negative magnitude less paid and negative pool is paid plus the smaller of positive outstanding and positive pool.

**Formula**

Negative pool = paid + minimum of positive balance and positive pool.

**Evidence** [payment_entry.py L2169–2191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2169-L2191) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L2153–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2153-L2161) `PaymentEntry.allocate_amount_to_references`

**Tests cited** `TestPaymentEntry.test_receive_payment_from_payable_party_type`

---

<a id="e-acc-pay-341"></a>

### E-ACC-PAY-341 · Initial allocation

`calculation` · trigger `called-by:PaymentEntry.allocate_amount_to_references` · applies to Payment Entry · confidence high

When paid amount has not changed walk all rows. For positive outstanding with nonnegative positive pool assign the lesser. For negative outstanding and nonzero negative pool assign negative of the lesser magnitude. Reduce each used pool by magnitude rounded at working precision. Leave other rows untouched. Then assign open requests using paid precision.

**Conditions**

- When paid amount has not changed walk all rows.
- For positive outstanding with nonnegative positive pool assign the lesser.

**Steps**

1. When paid amount has not changed walk all rows.
2. For positive outstanding with nonnegative positive pool assign the lesser.
3. For negative outstanding and nonzero negative pool assign negative of the lesser magnitude.
4. Reduce each used pool by magnitude rounded at working precision.
5. Leave other rows untouched.
6. Then assign open requests using paid precision.

**Formula**

Magnitude = minimum of applicable pool and absolute outstanding.

**Evidence** [payment_entry.py L2194–2207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2194-L2207) `PaymentEntry.allocate_amount_to_references._allocation_to_unset_pr_row`; [payment_entry.py L2210–2219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2210-L2219) `PaymentEntry.allocate_amount_to_references`

**Tests cited** `TestPaymentEntry.test_reallocation_with_deductions`

---

<a id="e-acc-pay-342"></a>

### E-ACC-PAY-342 · Reallocation priority

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.PaymentEntry.allocate_amount_to_references` · applies to Payment Entry · confidence high

On changed amount load request and reference balances and copy remaining reference balances. Process complete references with request first. For positive original term or document balance and nonnegative positive pool take the minimum of original balance, request remainder and pool. Decrement pool, reference remainder and request remainder with rounding. Round each reduction at paid amount precision. Both linked passes read original term balances even after earlier linked rows reduced the remaining map. A missing request or reference key has no fallback.

**Conditions**

- Process complete references with request first.
- Decrement pool, reference remainder and request remainder with rounding.

**Steps**

1. On changed amount load request and reference balances and copy remaining reference balances.
2. Process complete references with request first.
3. For positive original term or document balance and nonnegative positive pool take the minimum of original balance, request remainder and pool.
4. Decrement pool, reference remainder and request remainder with rounding.

**Formula**

Allocation = minimum of original reference, remaining request and positive pool.

**Evidence** [payment_entry.py L2221–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2221-L2258) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L2133–2133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2133-L2133) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L2221–2238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2221-L2238) `PaymentEntry.allocate_amount_to_references`

**Tests cited** `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_same_currency`

---

<a id="e-acc-pay-343"></a>

### E-ACC-PAY-343 · Negative reallocation and leftovers

`calculation` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.PaymentEntry.allocate_amount_to_references` · applies to Payment Entry · confidence high

Return if there are no references. If allocation is disabled, set every allocation to zero and return. With allocation enabled, use this priority pass only when paid amount changed. For complete linked negative rows with a nonzero negative pool negate the least of pool, original term magnitude and request balance. Round pool and request reductions at paid precision, add magnitude to the term remainder unrounded, then allocate complete unlinked rows from those per-term remainders, reducing only the signed pools. Initial allocation uses row balances before assigning open requests. A positive remainder takes the lesser of itself and a nonnegative positive pool. A negative remainder with a nonzero negative pool takes the negative of the lesser magnitude. Round the resulting pool at paid precision. Other rows keep their prior allocations. The warning exit in [E-ACC-PAY-340](/kb/rules/e-acc-pay-3/#e-acc-pay-340) precedes this pass. Both linked and unlinked lookups key remainders by reference type, name and actual payment term. Repeated unlinked keys reuse the same term remainder.

**Conditions**

- References exist, allocation is enabled and the payment amount changed. Linked negative rows require a complete identity and request, negative original balance and nonzero negative pool. The second pass requires complete rows without requests.

**Formula**

Linked allocation = negated minimum of negative pool, original balance magnitude and request remainder.

**Evidence** [payment_entry.py L2260–2292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2260-L2292) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L2124–2134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2124-L2134) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L2194–2237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2194-L2237) `PaymentEntry.allocate_amount_to_references._allocation_to_unset_pr_row`; [payment_entry.py L2157–2192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2157-L2192) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L2238–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2238-L2258) `PaymentEntry.allocate_amount_to_references`

**Tests cited** `TestPaymentRequest.test_multiple_payment_if_partially_paid_for_multi_currency`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-pay-344"></a>

### E-ACC-PAY-344 · Accept matches

`state` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.PaymentEntry.set_matched_payment_requests` · applies to Payment Entry · confidence high

Ignore empty references or suggestions. Decode string suggestions and map type, name and amount to request, last duplicate winning. Assign to the first matching unlinked row and remove that key to prevent reuse.

**Steps**

1. Ignore empty references or suggestions.
2. Decode string suggestions and map type, name and amount to request, last duplicate winning.
3. Assign to the first matching unlinked row and remove that key to prevent reuse.

**Evidence** [payment_entry.py L2295–2325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2295-L2325) `PaymentEntry.set_matched_payment_requests`

---

<a id="e-acc-pay-345"></a>

### E-ACC-PAY-345 · Allocation balance keys

`defaulting` · trigger `called-by:PaymentEntry.allocate_amount_to_references` · applies to Payment Entry · confidence high

Without references return nothing. Fetch schedule outstanding for complete type, name and term triples with last duplicate winning. For rows without term keep first supplied outstanding per type, name and null term. Merge the latter over schedule results. The lookup normalizes false terms to null for the no-term mapping, but the reallocation caller uses the actual term value. An empty string can therefore miss the key.

**Conditions**

- Without references return nothing.
- Fetch schedule outstanding for complete type, name and term triples with last duplicate winning.
- For rows without term keep first supplied outstanding per type, name and null term.

**Steps**

1. Without references return nothing.
2. Fetch schedule outstanding for complete type, name and term triples with last duplicate winning.
3. For rows without term keep first supplied outstanding per type, name and null term.
4. Merge the latter over schedule results.

**Evidence** [payment_entry.py L2383–2397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2383-L2397) `get_references_outstanding_amount`; [payment_entry.py L2400–2428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2400-L2428) `get_outstanding_of_references_with_payment_term`; [payment_entry.py L2431–2453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2431-L2453) `get_outstanding_of_references_with_no_payment_term`; [payment_entry.py L2233–2236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2233-L2236) `PaymentEntry.allocate_amount_to_references`; [payment_entry.py L2280–2286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2280-L2286) `PaymentEntry.allocate_amount_to_references`

---

<a id="e-acc-pay-346"></a>

### E-ACC-PAY-346 · Linked request balances

`integration` · trigger `called-by:PaymentEntry.allocate_amount_to_references,PaymentEntry.validate_allocated_amount_as_per_payment_request` · applies to Payment Entry · confidence high

Return no value without linked names or results. Otherwise retrieve current outstanding by distinct request name without filtering status.

**Conditions**

- Return no value without linked names or results.
- Otherwise retrieve current outstanding by distinct request name without filtering status.

**Evidence** [payment_entry.py L2456–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2456-L2477) `get_payment_request_outstanding_set_in_references`

---

<a id="e-acc-pay-347"></a>

### E-ACC-PAY-347 · Actual inclusion

`validation` · trigger `called-by:PaymentEntry.initialize_taxes` · applies to Payment Entry · confidence high

If a tax is included in the paid amount, the validator rejects a fixed Actual charge. The error identifies the tax row that must be treated as exclusive.

**Conditions**

- If a tax is included in the paid amount, the validator rejects a fixed Actual charge.
- The error identifies the tax row that must be treated as exclusive.

**Refused when**

- For an included tax reject Actual charges and identify the row that requires exclusive treatment.

**Evidence** [payment_entry.py L2480–2480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2480-L2480) `validate_inclusive_tax`; [payment_entry.py L2488–2495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2488-L2495) `validate_inclusive_tax`

---

<a id="e-acc-pay-348"></a>

### E-ACC-PAY-348 · Dependent inclusion

`validation` · trigger `called-by:validate_inclusive_tax` · applies to Payment Entry · confidence high

For an inclusive previous amount reject a noninclusive referenced row and indicate required row. For previous total the check converts a generator itself to an integer, which falls back to zero, triggering the inclusion error for the indicated range. Reject this failed previous total check and identify the preceding range.

**Conditions**

- For an inclusive previous amount reject a noninclusive referenced row and indicate required row.
- Reject this failed previous total check and identify the preceding range.

**Steps**

1. For an inclusive previous amount reject a noninclusive referenced row and indicate required row.
2. For previous total the check converts a generator itself to an integer, which falls back to zero, triggering the inclusion error for the indicated range.
3. Reject this failed previous total check and identify the preceding range.

**Refused when**

- For an inclusive previous amount reject a noninclusive referenced row and indicate required row.
- For an inclusive charge based on the previous total, reject the failed inclusion test and identify the preceding range.

**Evidence** [payment_entry.py L2481–2486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2481-L2486) `validate_inclusive_tax._on_previous_row_error`; [payment_entry.py L2496–2505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2496-L2505) `validate_inclusive_tax`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="e-acc-pay-349"></a>

### E-ACC-PAY-349 · Valuation inclusion

`validation` · trigger `called-by:PaymentEntry.initialize_taxes` · applies to Payment Entry · confidence high

When the inclusive checks reach Valuation category reject it and explain that valuation cannot be included.

**Conditions**

- When the inclusive checks reach Valuation category reject it and explain that valuation cannot be included.

**Refused when**

- When the inclusive checks reach Valuation category reject it and explain that valuation cannot be included.

**Evidence** [payment_entry.py L2506–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2506-L2507) `validate_inclusive_tax`

---

<a id="e-acc-pay-350"></a>

### E-ACC-PAY-350 · Outstanding API visibility

`permission` · trigger `api:erpnext.accounts.doctype.payment_entry.payment_entry.get_outstanding_reference_documents` · applies to Payment Entry · confidence high

Decode string arguments. Deny callers lacking Payment Entry creation rights. Deny inaccessible supplied company. After retrieval group voucher names by type, skip types lacking read rights and retain only rows returned by unrestricted-length permission-aware name lookup in original order.

**Conditions**

- After retrieval group voucher names by type, skip types lacking read rights and retain only rows returned by unrestricted-length permission-aware name lookup in original order.

**Steps**

1. Decode string arguments.
2. Deny callers lacking Payment Entry creation rights.
3. Deny inaccessible supplied company.
4. After retrieval group voucher names by type, skip types lacking read rights and retain only rows returned by unrestricted-length permission-aware name lookup in original order.

**Refused when**

- Deny callers lacking Payment Entry creation rights.
- Deny inaccessible supplied company.

**Evidence** [payment_entry.py L2511–2520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2511-L2520) `get_outstanding_reference_documents`; [payment_entry.py L2523–2539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2523-L2539) `filter_readable_vouchers`

**Tests cited** `TestPaymentEntry.test_outstanding_documents_need_payment_entry_and_voucher_read`

---

<a id="e-acc-pay-351"></a>

### E-ACC-PAY-351 · Outstanding eligibility

`permission` · trigger `called-by:PaymentEntry.validate_allocated_amount_with_latest_data,get_outstanding_reference_documents` · applies to Payment Entry · confidence high

Member returns nothing. When type and party exist require party read access or deny, checking type alone for ignored fields. Default to invoice search when neither search mode is selected. Return an empty list for suppliers blocked for payments. An ignored field must be a link to the type, or a dynamic link whose resolved options include the type or DocType, marked to ignore user permissions.

**Conditions**

- When type and party exist require party read access or deny, checking type alone for ignored fields.
- Default to invoice search when neither search mode is selected.

**Steps**

1. Member returns nothing.
2. When type and party exist require party read access or deny, checking type alone for ignored fields.
3. Default to invoice search when neither search mode is selected.
4. Return an empty list for suppliers blocked for payments.

**Refused when**

- When type and party exist require party read access or deny, checking type alone for ignored fields.

**Evidence** [payment_entry.py L2542–2561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2542-L2561) `_get_outstanding_reference_documents`; [queries.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L77-L93) `has_ignored_field`

**Tests cited** `TestPaymentEntry.test_payment_entry_for_blocked_supplier_payments`, `TestPaymentEntry.test_outstanding_invoices_listed_after_supplier_release_date`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-352"></a>

### E-ACC-PAY-352 · Outstanding criteria

`defaulting` · trigger `called-by:PaymentEntry.validate_allocated_amount_with_latest_data,get_outstanding_reference_documents` · applies to Payment Entry · confidence high

Resolve original party and company currencies. A complete individual voucher pair overrides supplied voucher list. Apply specified cost center and dimensions by equality, inclusive lower and upper posting and due dates independently and supplied company to both ledger and direct invoice filters.

**Steps**

1. Resolve original party and company currencies.
2. A complete individual voucher pair overrides supplied voucher list.
3. Apply specified cost center and dimensions by equality, inclusive lower and upper posting and due dates independently and supplied company to both ledger and direct invoice filters.

**Evidence** [payment_entry.py L2563–2607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2563-L2607) `_get_outstanding_reference_documents`

**Tests cited** `TestPaymentEntry.test_outstanding_documents_filtered_by_voucher`

---

<a id="e-acc-pay-353"></a>

### E-ACC-PAY-353 · Invoice retrieval

`integration` · trigger `called-by:PaymentEntry.validate_allocated_amount_with_latest_data,get_outstanding_reference_documents` · applies to Payment Entry · confidence high

When separate advances are enabled substitute main ledger if the requested ledger is the advance account. For invoice search request outstanding with this ledger, party, common, date, amount, dimension and voucher filters then split by terms. Only the positive invoice branch receives the voucher list and the substituted ledger. The original account currency stays in use. [E-ACC-PAY-497](/kb/rules/e-acc-pay-5/#e-acc-pay-497) and [E-ACC-PAY-499](/kb/rules/e-acc-pay-5/#e-acc-pay-499) describe the aggregate and hold filters.

**Conditions**

- When separate advances are enabled substitute main ledger if the requested ledger is the advance account.
- For invoice search request outstanding with this ledger, party, common, date, amount, dimension and voucher filters then split by terms.

**Evidence** [payment_entry.py L2612–2637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2612-L2637) `_get_outstanding_reference_documents`; [payment_entry.py L2563–2564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2563-L2564) `_get_outstanding_reference_documents`; [payment_entry.py L2655–2666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2655-L2666) `_get_outstanding_reference_documents`

**Tests cited** `TestPaymentEntry.test_outstanding_invoices_api`

---

<a id="e-acc-pay-354"></a>

### E-ACC-PAY-354 · Invoice enrichment

`defaulting` · trigger `called-by:PaymentEntry.validate_allocated_amount_with_latest_data,get_outstanding_reference_documents` · applies to Payment Entry · confidence high

Default rate to one. For foreign party currency fetch configured invoice conversion rate or journal booked rate. Fetch purchase bill numbers. Except for Employee fetch negative invoices using original party account and individual voucher filters. The booked journal rate uses the substituted ledger when supplied. [E-ACC-PAY-365](/kb/rules/e-acc-pay-4/#e-acc-pay-365) details its filters. ERPNext registers sales and purchase invoices.

**Conditions**

- Except for Employee fetch negative invoices using original party account and individual voucher filters.

**Steps**

1. Default rate to one.
2. For foreign party currency fetch configured invoice conversion rate or journal booked rate.
3. Fetch purchase bill numbers.
4. Except for Employee fetch negative invoices using original party account and individual voucher filters.

**Evidence** [payment_entry.py L2639–2666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2639-L2666) `_get_outstanding_reference_documents`; [hooks.py L636–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L636-L636) `<module>`

**Tests cited** `TestPaymentEntry.test_journal_payment_uses_booked_exchange_rate`, `TestPaymentEntry.test_negative_outstanding_invoice_currency_multicurrency`

---

<a id="e-acc-pay-355"></a>

### E-ACC-PAY-355 · Outstanding output

`integration` · trigger `called-by:PaymentEntry.validate_allocated_amount_with_latest_data,get_outstanding_reference_documents` · applies to Payment Entry · confidence high

If orders requested fetch and split them. Concatenate negative invoices, positive results then orders. For empty results outside validation display a message specific to the requested categories and party.

**Conditions**

- If orders requested fetch and split them.

**Steps**

1. If orders requested fetch and split them.
2. Concatenate negative invoices, positive results then orders.
3. For empty results outside validation display a message specific to the requested categories and party.

**Evidence** [payment_entry.py L2668–2702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2668-L2702) `_get_outstanding_reference_documents`

**Tests cited** `TestPaymentEntry.test_outstanding_orders_split_by_payment_terms`

---

<a id="e-acc-pay-356"></a>

### E-ACC-PAY-356 · Expand terms

`defaulting` · trigger `called-by:_get_outstanding_reference_documents` · applies to Payment Entry · confidence high

For sales or purchase invoices or orders with templates replace each by its split results, dropping it if none and alerting with count if multiple. Preserve other entries and input sequence.

**Conditions**

- For sales or purchase invoices or orders with templates replace each by its split results, dropping it if none and alerting with count if multiple.

**Evidence** [payment_entry.py L2705–2732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2705-L2732) `split_refdocs_based_on_payment_terms`

**Tests cited** `TestPaymentEntry.test_outstanding_orders_split_by_payment_terms`, `TestPaymentEntry.test_outstanding_orders_no_split_when_allocate_disabled`

---

<a id="e-acc-pay-357"></a>

### E-ACC-PAY-357 · Currency cache

`defaulting` · trigger `called-by:split_refdocs_based_on_payment_terms` · applies to Payment Entry · confidence high

Batch read sales invoices, purchase invoices, sales orders then purchase orders. Key currency, party currency, conversion rate and supplied company currency or null by document name alone. Skip empty type sets. Later document types overwrite same-name records from earlier types. There is no company predicate on those document reads.

**Evidence** [payment_entry.py L2735–2757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2735-L2757) `get_currency_data`

**Tests cited** `TestPaymentEntry.test_outstanding_multicurrency_sales_order_split`

---

<a id="e-acc-pay-358"></a>

### E-ACC-PAY-358 · Outstanding terms

`calculation` · trigger `called-by:split_refdocs_based_on_payment_terms` · applies to Payment Entry · confidence high

Without template allocation return original row. Otherwise read schedules by parent name ordered by due date and skip outstanding at or below 0.1. When both transaction and party currencies differ from company retain schedule outstanding, otherwise multiply by conversion rate. Keep original voucher dates including due date, identity, currency, invoice amount and whole outstanding. Include schedule amount, term and converted balance, falling back to whole outstanding for the displayed balance if converted value is false.

**Conditions**

- Without template allocation return original row.
- Otherwise read schedules by parent name ordered by due date and skip outstanding at or below 0.1.
- When both transaction and party currencies differ from company retain schedule outstanding, otherwise multiply by conversion rate.
- Include schedule amount, term and converted balance, falling back to whole outstanding for the displayed balance if converted value is false.

**Steps**

1. Without template allocation return original row.
2. Otherwise read schedules by parent name ordered by due date and skip outstanding at or below 0.1.
3. When both transaction and party currencies differ from company retain schedule outstanding, otherwise multiply by conversion rate.
4. Keep original voucher dates including due date, identity, currency, invoice amount and whole outstanding.
5. Include schedule amount, term and converted balance, falling back to whole outstanding for the displayed balance if converted value is false.

**Settings**

- Payment Terms Template `allocate_payment_based_on_payment_terms` enables splitting.

**Formula**

Term outstanding = schedule outstanding × applicable multiplier.

**Evidence** [payment_entry.py L2760–2805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2760-L2805) `get_split_invoice_rows`

**Tests cited** `TestPaymentEntry.test_outstanding_orders_split_by_payment_terms`, `TestPaymentEntry.test_outstanding_orders_no_split_when_allocate_disabled`, `TestPaymentEntry.test_outstanding_multicurrency_sales_order_split`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-pay-359"></a>

### E-ACC-PAY-359 · Open orders

`calculation` · trigger `called-by:_get_outstanding_reference_documents` · applies to Payment Entry · confidence high

Select sales orders for Customer and purchase orders for Supplier, else none. Match company, party, supplied dimensions, submitted status and exclude Closed. Prefer rounded over grand totals using base fields when party currency equals company currency. Require total above advances and absolute distance from 100 percent billed above 0.01. Order by transaction date then name. The dimension list includes project and cost center. There is no voucher, date or row limit restriction. Transaction date becomes posting date.

**Conditions**

- Prefer rounded over grand totals using base fields when party currency equals company currency.
- Require total above advances and absolute distance from 100 percent billed above 0.01.

**Steps**

1. Select sales orders for Customer and purchase orders for Supplier, else none.
2. Match company, party, supplied dimensions, submitted status and exclude Closed.
3. Prefer rounded over grand totals using base fields when party currency equals company currency.
4. Require total above advances and absolute distance from 100 percent billed above 0.01.
5. Order by transaction date then name.

**Formula**

Outstanding = preferred total − advance paid.

**Evidence** [payment_entry.py L2808–2871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2808-L2871) `get_orders_to_be_billed`; [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`

**Tests cited** `TestPaymentEntry.test_allocation_validation_for_sales_order`

---

<a id="e-acc-pay-360"></a>

### E-ACC-PAY-360 · Order bounds

`defaulting` · trigger `called-by:_get_outstanding_reference_documents` · applies to Payment Entry · confidence high

Only when both amount bounds are truthy exclude balances outside their inclusive range. Set voucher type and party-to-company rate at supplied posting date on each survivor.

**Conditions**

- Only when both amount bounds are truthy exclude balances outside their inclusive range.

**Evidence** [payment_entry.py L2873–2892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2873-L2892) `get_orders_to_be_billed`

---
