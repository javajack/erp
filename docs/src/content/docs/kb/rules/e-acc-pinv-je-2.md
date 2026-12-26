---
title: "E-ACC-PINV-JE: rules 134 to 262"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 2 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-134"></a>

### E-ACC-PINV-JE-134 · Reference existence

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Read the trade document's customer or supplier plus the invoice account where applicable. Require order party equality. After all rows validate order totals before invoice totals.

**Conditions**

- The transaction row has a complete order or invoice reference under [E-ACC-PINV-JE-132](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-132).
- Read the trade document's customer or supplier plus the invoice account where applicable.
- Require order party equality.
- After all rows validate order totals before invoice totals.

**Refused when**

- Missing lookup values identify an invalid reference.
- An order party mismatch requires the referenced order party.

**Evidence** [journal_entry.py L784–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L784-L789) `JournalEntry.validate_reference_doc`; [journal_entry.py L830–835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L830-L835) `JournalEntry.validate_reference_doc`; [journal_entry.py L870–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L870-L881) `JournalEntry.validate_reference_doc`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

---

<a id="e-acc-pinv-je-135"></a>

### E-ACC-PINV-JE-135 · Invoice account match

`validation` · trigger `validate` · applies to Journal Entry · confidence high

For deferred revenue or expense with detail use the deferred booking account for debit if debit exists, otherwise credit, and require blank party. For ordinary sales use the discounting account before invoice receivable and for purchases use invoice payable. Compare party as text and account exactly unless voucher is Exchange Gain Or Loss. For a sales detail debit deferred revenue or credit income. For a purchase detail debit expense or credit deferred expense. The detail lookup matches item name alone. Discount routing follows [E-ACC-PINV-JE-089](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-089).

**Conditions**

- The transaction row has a complete order or invoice reference under [E-ACC-PINV-JE-132](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-132).
- For deferred revenue or expense with detail use the deferred booking account for debit if debit exists, otherwise credit, and require blank party.
- For ordinary sales use the discounting account before invoice receivable and for purchases use invoice payable.
- Compare party as text and account exactly unless voucher is Exchange Gain Or Loss.

**Refused when**

- A mismatch identifies the required invoice party and account.

**Evidence** [journal_entry.py L838–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L838-L868) `JournalEntry.validate_reference_doc`; [deferred_revenue.py L764–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L764-L781) `get_deferred_booking_accounts`; [invoice_discounting.py L357–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L357-L376) `get_party_account_based_on_invoice_discounting`

---

<a id="e-acc-pinv-je-136"></a>

### E-ACC-PINV-JE-136 · Eligible orders

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Check each aggregated sales or purchase order for submission, incomplete billing and nonclosed status before comparing advances.

**Conditions**

- The accumulated reference is a sales or purchase order.
- Check each aggregated sales or purchase order for submission, incomplete billing and nonclosed status before comparing advances.

**Refused when**

- Unsubmitted orders require submission.
- Billing at least 100 percent precludes further allocation.
- Closed orders cannot receive this allocation.

**Evidence** [journal_entry.py L883–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L883-L900) `JournalEntry.validate_orders`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

---

<a id="e-acc-pinv-je-137"></a>

### E-ACC-PINV-JE-137 · Order capacity

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Choose base grand total when account currency equals company currency and order grand total otherwise. Compare numeric amounts without explicit comparison rounding. Format the limit using the chosen field precision and account currency. The account currency falls back to the account company's default when blank.

**Conditions**

- The accumulated reference is a sales or purchase order.
- Choose base grand total when account currency equals company currency and order grand total otherwise.
- Compare numeric amounts without explicit comparison rounding.

**Refused when**

- An excess reports the maximum permissible total including existing advances.

**Formula**

`advance_paid` + allocated total ≤ chosen grand total

**Evidence** [journal_entry.py L901–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L901-L918) `JournalEntry.validate_orders`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

---

<a id="e-acc-pinv-je-138"></a>

### E-ACC-PINV-JE-138 · Invoice capacity

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Except for debit and credit notes require submitted sales and purchase invoices. For a nonzero reference total compare both amounts at invoice outstanding precision. Zero totals skip the ceiling.

**Conditions**

- Except for debit and credit notes require submitted sales and purchase invoices.
- Zero totals skip the ceiling.

**Refused when**

- Unsubmitted invoices require submission.
- A rounded payment above outstanding reports the available amount.

**Edge cases**

- A zero allocation bypasses the amount limit.

**Evidence** [journal_entry.py L920–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L920-L940) `JournalEntry.validate_invoices`

---

<a id="e-acc-pinv-je-139"></a>

### E-ACC-PINV-JE-139 · Held purchase references

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Outside debit and credit notes check the purchase invoice blocking predicate even for zero allocation. Sales invoices skip this check. A purchase invoice counts as blocked when it is on hold (`on_hold`) and has either no `release_date` or a release date after today.

**Conditions**

- Outside debit and credit notes check the purchase invoice blocking predicate even for zero allocation.
- Sales invoices skip this check.

**Refused when**

- A blocked purchase reports the hold and release date if present.

**Edge cases**

- A zero allocation does not exempt a purchase invoice from the blocking check.

**Evidence** [journal_entry.py L925–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L925-L929) `JournalEntry.validate_invoices`; [journal_entry.py L942–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L942-L950) `JournalEntry.validate_invoices`; [purchase_invoice.py L293–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L293-L294) `PurchaseInvoice.invoice_is_blocked`

**Tests cited** `TestJournalEntry.test_jv_against_purchase_invoice_respects_hold_state`, `TestJournalEntry.test_jv_against_blocked_sales_invoice_reference_is_not_checked`

---

<a id="e-acc-pinv-je-141"></a>

### E-ACC-PINV-JE-141 · Nonempty movement

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Each row needs a nonzero numeric base debit or credit except in multicurrency Exchange Gain Or Loss journals.

**Conditions**

- Each row needs a nonzero numeric base debit or credit except in multicurrency Exchange Gain Or Loss journals.

**Refused when**

- A zero pair requires a movement on the identified row.

**Evidence** [journal_entry.py L975–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L975-L979) `JournalEntry.validate_debit_credit_amount`

---

<a id="e-acc-pinv-je-142"></a>

### E-ACC-PINV-JE-142 · Running totals

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

Start totals at zero. Round each debit and credit at its row precision, then round each running sum at the corresponding total precision after each addition. Round the final difference separately.

**Conditions**

- Round each debit and credit at its row precision, then round each running sum at the corresponding total precision after each addition.

**Steps**

1. Start totals at zero.
2. Round each debit and credit at its row precision, then round each running sum at the corresponding total precision after each addition.
3. Round the final difference separately.

**Refused when**

- A row with both debit and credit populated must use a single side.

**Porting notes**

- Rounding at every addition makes row order significant.

**Formula**

difference = round(`total_debit` − `total_credit`, difference precision)

**Evidence** [journal_entry.py L990–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L990-L1003) `JournalEntry.set_total_debit_credit`

**Tests cited** `TestJournalEntry.test_totals_are_rounded_to_precision`, `TestJournalEntry.test_update_after_submit_with_fractional_totals`

---

<a id="e-acc-pinv-je-143"></a>

### E-ACC-PINV-JE-143 · Currency classification

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Refresh account currency and type from cache where available. Substitute company currency when missing. Collect distinct foreign currencies and then set rates if allowed.

**Conditions**

- Refresh account currency and type from cache where available.
- Substitute company currency when missing.
- Collect distinct foreign currencies and then set rates if allowed.

**Refused when**

- Any foreign account with `multi_currency` disabled requires enabling it.

**Evidence** [journal_entry.py L1005–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1005-L1025) `JournalEntry.validate_multi_currency`

**Tests cited** `TestJournalEntry.test_multi_currency`

---

<a id="e-acc-pinv-je-144"></a>

### E-ACC-PINV-JE-144 · Convert movements

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

Skip conversion on multicurrency Exchange Gain Or Loss. Otherwise round each account-currency debit and credit to its own precision before converting and rounding each base field separately. Write the rounded account amounts back to the child. Treat a missing rate as numeric zero in this multiplication under [E-ACC-PINV-JE-655](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-655).

**Conditions**

- Skip conversion on multicurrency Exchange Gain Or Loss.
- Otherwise round each account-currency debit and credit to its own precision before converting and rounding each base field separately.

**Steps**

1. Skip conversion on multicurrency Exchange Gain Or Loss.
2. Otherwise round each account-currency debit and credit to its own precision before converting and rounding each base field separately.

**Formula**

Base side = round(rounded account side × `exchange_rate`, base side precision)

**Evidence** [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`

**Tests cited** `TestJournalEntry.test_multi_currency`, `TestJournalEntry.test_totals_are_rounded_to_precision`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-145"></a>

### E-ACC-PINV-JE-145 · Resolve row rates

`defaulting` · trigger `validate` · applies to Journal Entry · confidence high

Force company currency to unity. For foreign accounts request a rate if absent, unity or linked to a named sales or purchase invoice with posting date. Suppress that request under `ignore_exchange_rate`. Otherwise preserve the supplied rate. After any suppression or lookup, reject a falsy final rate. The lookup follows [E-ACC-PINV-JE-787](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-787). The journal rate lookup always returns a non-empty rate, falling back to 1, so the missing-rate refusal can normally fire only when the lookup was suppressed. Payment reconciliation suppresses it on the journal it creates for a debit or credit note.

**Conditions**

- For foreign accounts request a rate if absent, unity or linked to a named sales or purchase invoice with posting date.
- Suppress that request under `ignore_exchange_rate`.
- Otherwise preserve the supplied rate.

**Steps**

1. Force company currency to unity.
2. For foreign accounts request a rate if absent, unity or linked to a named sales or purchase invoice with posting date.
3. Suppress that request under `ignore_exchange_rate`.
4. Otherwise preserve the supplied rate.

**Refused when**

- Any remaining falsy rate requires an exchange rate on that row.

**Evidence** [journal_entry.py L1040–1072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1040-L1072) `JournalEntry.set_exchange_rate`; [journal_entry.py L1816–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1816-L1817) `get_exchange_rate`; [payment_reconciliation.py L928–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L928-L933) `reconcile_dr_cr_note`

**Tests cited** `TestJournalEntry.test_multi_currency`

---

<a id="e-acc-pinv-je-146"></a>

### E-ACC-PINV-JE-146 · Reference remarks

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Bypass automatic remarks under `skip_remarks_creation` or `custom_remark`. Otherwise a cheque number starts the narrative with number and formatted date. Payment reconciliation sets the skip flag on the journal it creates for a debit or credit note.

**Conditions**

- Bypass automatic remarks under `skip_remarks_creation` or `custom_remark`.
- Otherwise a cheque number starts the narrative with number and formatted date.

**Refused when**

- A number lacking its date requires adding the reference date.

**Evidence** [journal_entry.py L1074–1087](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1074-L1087) `JournalEntry.create_remarks`; [payment_reconciliation.py L928–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L928-L933) `reconcile_dr_cr_note`

**Tests cited** `TestJournalEntry.test_custom_remark`

---

<a id="e-acc-pinv-je-147"></a>

### E-ACC-PINV-JE-147 · Compose narrative

`defaulting` · trigger `validate` · applies to Journal Entry · confidence high

Unless custom or skipped, append company-currency credits for sales invoices and orders. For purchase invoice debits include amount, bill and date only for a present bill number whose trimmed lowercase value is outside na, not applicable and none. Purchase order debit triggers a line displaying the credit. Join generated lines by newline and leave existing remark if empty. When any line is generated, the whole `remark` is replaced, including text typed earlier. The Purchase Order line shows the row credit although it is triggered by a debit; a purchase order row may not carry a credit, so that line shows a zero amount.

**Conditions**

- Unless custom or skipped, append company-currency credits for sales invoices and orders.
- For purchase invoice debits include amount, bill and date only for a present bill number whose trimmed lowercase value is outside na, not applicable and none.
- Join generated lines by newline and leave existing remark if empty.

**Steps**

1. Unless custom or skipped, append company-currency credits for sales invoices and orders.
2. For purchase invoice debits include amount, bill and date only for a present bill number whose trimmed lowercase value is outside na, not applicable and none.
3. Purchase order debit triggers a line displaying the credit.
4. Join generated lines by newline and leave existing remark if empty.

**Refused when**

- A Purchase Order row with a positive credit is refused before remarks are built, as described in [E-ACC-PINV-JE-133](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-133).

**Evidence** [journal_entry.py L1074–1081](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1074-L1081) `JournalEntry.create_remarks`; [journal_entry.py L1089–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1089-L1131) `JournalEntry.create_remarks`; [journal_entry.py L813–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L813-L818) `JournalEntry.validate_reference_doc`

**Tests cited** `TestJournalEntry.test_custom_remark`

---

<a id="e-acc-pinv-je-148"></a>

### E-ACC-PINV-JE-148 · Printed payment

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

Choose first named customer or supplier ID but use the last encountered party type for its name lookup. Sum only that ID and separately sum other Bank or Cash rows outside the named trade-party branch. With a party prefer nonzero bank sum else party sum and the respective last currency. Without party use zero and absent currency. Store amount, currency and amount in words. Without a qualifying party the method does not clear a previously stored payee name. The payee name is looked up in the party type seen last, so when the journal mixes customers and suppliers and the last type differs from that of the first party, the lookup can find nothing. The amount in words is empty for a negative amount, and with no currency the site default currency is used.

**Conditions**

- Sum only that ID and separately sum other Bank or Cash rows outside the named trade-party branch.
- With a party prefer nonzero bank sum else party sum and the respective last currency.
- Without party use zero and absent currency.

**Steps**

1. Choose first named customer or supplier ID but use the last encountered party type for its name lookup.
2. Sum only that ID and separately sum other Bank or Cash rows outside the named trade-party branch.
3. With a party prefer nonzero bank sum else party sum and the respective last currency.
4. Without party use zero and absent currency.
5. Store amount, currency and amount in words.

**Formula**

Each contribution is `debit_in_account_currency` when nonzero, otherwise `credit_in_account_currency`.

**Evidence** [journal_entry.py L1133–1162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1133-L1162) `JournalEntry.set_print_format_fields`; [journal_entry.py L1164–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1164-L1169) `JournalEntry.set_total_amount`; [data.py L1542–1548](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1542-L1548) `money_in_words`

**Tests cited** `TestJournalEntry.test_pay_to_recd_from`

---

<a id="e-acc-pinv-je-149"></a>

### E-ACC-PINV-JE-149 · Transaction amounts

`calculation` · trigger `called-by:make_gl_entries, repost, payment reconciliation, asset split` · applies to Journal Entry · confidence high

Default transaction currency to company and rate to one. In multicurrency take the first foreign row currency and rate. Use rounded account amounts for matching currency and otherwise divide each rounded base side by that shared rate without additional explicit rounding. The same ledger map and posting are also used when a Repost Accounting Ledger reposts the journal. Payment reconciliation also rebuilds this map for a journal it has changed, and an asset split re-posts an edited journal through the same builder.

**Conditions**

- Default transaction currency to company and rate to one.
- Use rounded account amounts for matching currency and otherwise divide each rounded base side by that shared rate without additional explicit rounding.

**Steps**

1. Default transaction currency to company and rate to one.
2. In multicurrency take the first foreign row currency and rate.
3. Use rounded account amounts for matching currency and otherwise divide each rounded base side by that shared rate without additional explicit rounding.

**Edge cases**

- Additional foreign currencies do not select another transaction rate.

**Formula**

Foreign transaction side = rounded base side / `transaction_exchange_rate` when currencies differ.

**Evidence** [journal_entry.py L1171–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1183) `JournalEntry.build_gl_map`; [journal_entry.py L1199–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1199-L1219) `JournalEntry.build_gl_map`; [repost_accounting_ledger.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L160-L161) `<module>`; [utils.py L562–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L562-L570) `reconcile_against_document`; [asset.py L1867–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1867-L1870) `add_reference_in_jv_on_split`

**Tests cited** `TestJournalEntry.test_transaction_exchange_rate_on_journals`

---

<a id="e-acc-pinv-je-150"></a>

### E-ACC-PINV-JE-150 · Journal ledger rows

`posting` · trigger `called-by:make_gl_entries` · applies to Journal Entry · confidence high

Include nonzero base movements and every Exchange Gain Or Loss row. Carry account, party, due date, counterpart, detail reference, cost center, project and finance book. Join nonempty row then header remarks by newline. Normally use row reference and advance fields. For hooked advances including sales and purchase orders make the journal its own against voucher and move the reference to advance fields. Trade accounts with `party_not_required` set the global exemption. The same ledger map and posting are also used when a Repost Accounting Ledger reposts the journal. Payment reconciliation, after changing a submitted journal, deletes its payment ledger and advance payment ledger entries and recreates them from this map with outstanding updates off and the advance-adjustment flag set.

**Conditions**

- Trade accounts with `party_not_required` set the global exemption.

**Steps**

1. Include nonzero base movements and every Exchange Gain Or Loss row.
2. Carry account, party, due date, counterpart, detail reference, cost center, project and finance book.
3. Join nonempty row then header remarks by newline.
4. Normally use row reference and advance fields.
5. For hooked advances including sales and purchase orders make the journal its own against voucher and move the reference to advance fields.
6. Trade accounts with `party_not_required` set the global exemption.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Row debit account | Row credit account | Base and account amounts at respective field precision | Cancellation passes the journal map for reversal |

**Evidence** [journal_entry.py L1185–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1185-L1207) `JournalEntry.build_gl_map`; [journal_entry.py L1220–1252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1220-L1252) `JournalEntry.build_gl_map`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [repost_accounting_ledger.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L160-L161) `<module>`; [repost_accounting_ledger.py L425–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L425-L428) `_repost_pe_je`; [utils.py L562–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L562-L570) `reconcile_against_document`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`, `TestJournalEntry.test_jv_with_cost_centre`, `TestJournalEntry.test_jv_with_project`, `TestJournalEntry.test_transaction_exchange_rate_on_journals`

---

<a id="e-acc-pinv-je-151"></a>

### E-ACC-PINV-JE-151 · Dispatch journal ledger

`posting` · trigger `on_submit, on_cancel, repost, asset split` · applies to Journal Entry · confidence high

Only send nonempty maps, forwarding cancellation and advance adjustment flags and merge preference. Disable outstanding updates for deferred revenue and expense only. Reset global party exemption after posting. On cancellation also cancel related gain or loss journals. The Accounts Settings merge switch defaults off. For cancellation select submitted reference rows by this voucher type and name, then cancel only submitted system-generated Exchange Gain Or Loss journals among their parents. The same ledger map and posting are also used when a Repost Accounting Ledger reposts the journal. An asset split also uses this routine: it edits a submitted depreciation journal, reverses its ledger and posts it again.

**Conditions**

- Only send nonempty maps, forwarding cancellation and advance adjustment flags and merge preference.
- Disable outstanding updates for deferred revenue and expense only.
- Reset global party exemption after posting.
- On cancellation also cancel related gain or loss journals.

**Steps**

1. Only send nonempty maps, forwarding cancellation and advance adjustment flags and merge preference.
2. Disable outstanding updates for deferred revenue and expense only.
3. Reset global party exemption after posting.
4. On cancellation also cancel related gain or loss journals.

**Settings**

- Accounts Settings `merge_similar_account_heads` controls merging.

**Porting notes**

- The global party exemption is reset only on successful dispatch inside this routine.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Mapped debits | Mapped credits | Journal amounts | Cancel map and exchange journal |

**Evidence** [journal_entry.py L1254–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1254-L1275) `JournalEntry.make_gl_entries`; [accounts_settings.json L404–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L404-L409) `<module>`; [utils.py L872–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L895) `cancel_exchange_gain_loss_journal`; [utils.py L922–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L947) `get_linked_exchange_gain_loss_journal`; [repost_accounting_ledger.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L160-L161) `<module>`; [repost_accounting_ledger.py L425–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L425-L428) `_repost_pe_je`; [asset.py L1857–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1857-L1870) `add_reference_in_jv_on_split`; [asset.py L1788–1796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1788-L1796) `update_finance_books`

**Tests cited** `TestJournalEntry.test_negative_debit_and_credit_with_same_account_head`, `TestJournalEntry.test_toggle_debit_credit_if_negative`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-154"></a>

### E-ACC-PINV-JE-154 · Write-off selection

`defaulting` · trigger `called-by:get_outstanding_invoices` · applies to Journal Entry · confidence high

For receivables select submitted sales invoices and for payables submitted purchase invoices in this company. Require positive outstanding and impose an inclusive ceiling only when numeric `write_off_amount` is positive. Return name, party, posting account and outstanding. There is no explicit ordering, row limit or hold test. An unrecognized basis supplies no iterable invoice result.

**Conditions**

- Require positive outstanding and impose an inclusive ceiling only when numeric `write_off_amount` is positive.

**Steps**

1. For receivables select submitted sales invoices and for payables submitted purchase invoices in this company.
2. Require positive outstanding and impose an inclusive ceiling only when numeric `write_off_amount` is positive.
3. Return name, party, posting account and outstanding.

**Edge cases**

- When `write_off_based_on` is empty or unrecognised, the write-off row builder cannot iterate the result and fails.

**Evidence** [journal_entry.py L1343–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1343-L1365) `JournalEntry.get_values`; [journal_entry.py L1314–1316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1314-L1316) `JournalEntry.get_outstanding_invoices`

---

<a id="e-acc-pinv-je-155"></a>

### E-ACC-PINV-JE-155 · Stock voucher link

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Whenever a stock entry is supplied require submitted status. An existing submitted journal for the same entry causes a warning only.

**Conditions**

- Whenever a stock entry is supplied require submitted status.
- An existing submitted journal for the same entry causes a warning only.

**Refused when**

- A missing or unsubmitted stock entry requires submission.

**Evidence** [journal_entry.py L1367–1379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1367-L1379) `JournalEntry.validate_credit_debit_note`

---

<a id="e-acc-pinv-je-156"></a>

### E-ACC-PINV-JE-156 · Require rows

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Reject a journal without account rows. This check alone imposes no minimum beyond one row.

**Conditions**

- Reject a journal without account rows.

**Refused when**

- A blank account table requires adding rows.

**Evidence** [journal_entry.py L1381–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1381-L1383) `JournalEntry.validate_empty_accounts_table`

---

<a id="e-acc-pinv-je-157"></a>

### E-ACC-PINV-JE-157 · Bank or cash resolution

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_default_bank_cash_account` · applies to Journal Entry · confidence high

Require company select permission. A supplied payment mode replaces even an explicit account with its company default after a permission-filtered lookup. If still unresolved use company Bank or Cash default according to requested type, otherwise the sole company leaf of that type. Multiple fallback matches remain unresolved. The mode check takes one permitted name match. Missing company mapping for a supplied mode fails before any singleton fallback. When an account is resolved, require Account permission on that account and return its name, `account_currency`, `account_type` and, unless `fetch_balance` is false, its `balance`. With no resolved account return an empty mapping.

**Conditions**

- Require company select permission.
- A supplied payment mode replaces even an explicit account with its company default after a permission-filtered lookup.
- If still unresolved use company Bank or Cash default according to requested type, otherwise the sole company leaf of that type.

**Steps**

1. Check Company select permission.
2. Apply the payment mode default when a mode is given, else the company or sole-leaf fallback.
3. Check permission on the resolved account and return its details.

**Settings**

- Company `default_bank_account` and `default_cash_account` take precedence over singleton lookup.

**Refused when**

- Company selection denial blocks lookup.
- An invisible payment mode cannot be selected.
- Missing mode mapping requires a default bank or cash account.
- A resolved account the caller may not access is refused.

**Edge cases**

- Multiple eligible fallback accounts leave the account unresolved.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [journal_entry.py L1386–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1386-L1444) `get_default_bank_cash_account`; [sales_invoice.py L3055–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3055-L3076) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-158"></a>

### E-ACC-PINV-JE-158 · Account response

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_default_bank_cash_account` · applies to Journal Entry · confidence high

Return an empty mapping without an account. Otherwise require account permission even if `fetch_balance` is false. Return account, cached currency and type and include current balance by default. The lookup is also used when the journal voucher type is set to Bank Entry or Cash Entry, by journal templates, and when payment drafts need a bank account.

**Conditions**

- Return an empty mapping without an account.
- Otherwise require account permission even if `fetch_balance` is false.
- Return account, cached currency and type and include current balance by default.

**Refused when**

- An inaccessible resolved account denies the response.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [journal_entry.py L1387–1389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1387-L1389) `get_default_bank_cash_account`; [journal_entry.py L1427–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1427-L1444) `get_default_bank_cash_account`; [journal_entry.js L236–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L236-L248) `<module>`; [journal_entry.py L1577–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1577-L1577) `get_payment_entry`

---

<a id="e-acc-pinv-je-159"></a>

### E-ACC-PINV-JE-159 · Order advance draft

`calculation` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_payment_entry_against_order` · applies to Journal Entry · confidence high

Require reference access and no positive billing at two decimals. Sales orders credit customer and debit bank, others debit supplier and credit bank. Resolve party account and currency. Use a truthy amount override or the remaining order value. Request an advance journal forwarding bank, debit override and return mode. Account selection follows [E-ACC-PINV-JE-668](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-668) and a blank ledger currency defaults to its company's currency. The remark identifies the order as an advance reference.

**Conditions**

- Require reference access and no positive billing at two decimals.

**Steps**

1. Require reference access and no positive billing at two decimals.
2. Sales orders credit customer and debit bank, others debit supplier and credit bank.
3. Resolve party account and currency.
4. Use a truthy amount override or the remaining order value.
5. Request an advance journal forwarding bank, debit override and return mode.

**Refused when**

- An inaccessible order cannot be used.
- Positive rounded billing requires an unbilled order.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Formula**

Default amount = `base_grand_total` for company currency or `grand_total` otherwise, less `advance_paid`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Bank for sales or supplier for purchase | Customer for sales or bank for purchase | Requested or remaining order amount | Proposed journal only. No posting occurs during preparation. |

**Evidence** [journal_entry.py L1447–1490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1447-L1490) `get_payment_entry_against_order`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

---

<a id="e-acc-pinv-je-161"></a>

### E-ACC-PINV-JE-161 · Payment party row

`permission` · trigger `called-by:get_payment_entry` · applies to Journal Entry · confidence high

Require journal creation rights. Choose reference cost center or company default. Use unit rate without party account, otherwise resolve at posting or fallback transaction date with document reference. Build company Bank Entry with supplied remark, party identity, account type, supplied or resolved currency, amount on chosen side, advance flag and reference. The remark given to the draft is replaced on save if the journal generates its own reference lines and `custom_remark` is not set.

**Conditions**

- Require journal creation rights.
- Choose reference cost center or company default.
- Use unit rate without party account, otherwise resolve at posting or fallback transaction date with document reference.
- Build company Bank Entry with supplied remark, party identity, account type, supplied or resolved currency, amount on chosen side, advance flag and reference.

**Refused when**

- Lack of create permission prevents preparing the payment.

**Evidence** [journal_entry.py L1534–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1534-L1572) `get_payment_entry`; [journal_entry.py L1080–1081](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1080-L1081) `JournalEntry.create_remarks`; [journal_entry.py L1130–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1130-L1131) `JournalEntry.create_remarks`

---

<a id="e-acc-pinv-je-162"></a>

### E-ACC-PINV-JE-162 · Payment bank row

`calculation` · trigger `called-by:get_payment_entry` · applies to Journal Entry · confidence high

Append a bank row even without a resolved bank. When resolved apply its details and rate at reference posting or transaction date. Use the same cost center. Prefer truthy debit override to payment amount. Enable multicurrency for foreign party or populated foreign bank currency. Convert and total, returning the document when `journal_entry` is requested or a mapping otherwise. A currency mismatch multiplies by the party rate without dividing by the bank rate. The later base conversion still uses the bank row's own rate. Rounding follows [E-ACC-PINV-JE-144](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-144) and [E-ACC-PINV-JE-142](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-142). When no bank account is resolved, the bank row has no currency, which counts as a mismatch, so the amount is multiplied by the party rate.

**Conditions**

- Append a bank row even without a resolved bank.
- When resolved apply its details and rate at reference posting or transaction date.
- Convert and total, returning the document when `journal_entry` is requested or a mapping otherwise.

**Steps**

1. Append a bank row even without a resolved bank.
2. When resolved apply its details and rate at reference posting or transaction date.
3. Use the same cost center.
4. Prefer truthy debit override to payment amount.
5. Enable multicurrency for foreign party or populated foreign bank currency.
6. Convert and total, returning the document when `journal_entry` is requested or a mapping otherwise.

**Edge cases**

- The bank side is appended even if the account lookup is empty.

**Formula**

Bank amount = selected amount for matching bank and supplied party currencies, otherwise selected amount × party `exchange_rate`.

**Evidence** [journal_entry.py L1574–1607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1574-L1607) `get_payment_entry`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`

---

<a id="e-acc-pinv-je-163"></a>

### E-ACC-PINV-JE-163 · Matchable journal search

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_against_jv` · applies to Journal Entry · confidence high

Sanitize search inputs and return no results for unknown search column. Search permitted submitted journals by substring, child account, unset reference type and matching party or unset party when omitted. Group by name and page descending names, returning name, posting date and remark. Journals whose only free row references a Sales Order or Purchase Order are not offered, although the save-time matching accepts such rows.

**Conditions**

- Search permitted submitted journals by substring, child account, unset reference type and matching party or unset party when omitted.

**Refused when**

- A truthy nonstring account or party is rejected as an unauthorized filter.

**Porting notes**

- Preserve grouped ordering across database engines and permission filtering before pagination.

**Evidence** [journal_entry.py L1612–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1612-L1648) `get_against_jv`; [journal_entry.py L753–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L753-L757) `JournalEntry.validate_against_jv`

---

<a id="e-acc-pinv-je-164"></a>

### E-ACC-PINV-JE-164 · Outstanding access

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_outstanding` · applies to Journal Entry · confidence high

Require Account access before decoding string arguments as JSON. For journals and sales or purchase invoices require read permission on the particular document before looking up company currency.

**Conditions**

- Require Account access before decoding string arguments as JSON.
- For journals and sales or purchase invoices require read permission on the particular document before looking up company currency.

**Refused when**

- Missing account access denies the request.
- Unreadable references prevent disclosure of their outstanding amounts.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [journal_entry.py L1651–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1651-L1663) `get_outstanding`

**Tests cited** `TestJournalEntry.test_get_outstanding_requires_read_on_referenced_invoice`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-165"></a>

### E-ACC-PINV-JE-165 · Journal outstanding

`calculation` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_outstanding` · applies to Journal Entry · confidence high

For the named journal and account include only null or empty reference types and filter by party only when supplied. Return absolute net as account credit for positive net or account debit otherwise, including zero. This sum has no document status condition and a null aggregate converts to zero. Rows that reference a Sales Order or Purchase Order are left out here, although the save-time matching counts them as unmatched.

**Conditions**

- For the named journal and account include only null or empty reference types and filter by party only when supplied.
- Return absolute net as account credit for positive net or account debit otherwise, including zero.

**Steps**

1. For the named journal and account include only null or empty reference types and filter by party only when supplied.
2. Return absolute net as account credit for positive net or account debit otherwise, including zero.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Formula**

Net = sum of `debit_in_account_currency` − sum of `credit_in_account_currency`.

**Evidence** [journal_entry.py L1652–1652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1652-L1652) `get_outstanding`; [journal_entry.py L1665–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1665-L1678) `get_outstanding`; [journal_entry.py L753–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L753-L757) `JournalEntry.validate_against_jv`

**Tests cited** `TestJournalEntry.test_journal_entry_with_against_jv`

---

<a id="e-acc-pinv-je-166"></a>

### E-ACC-PINV-JE-166 · Invoice outstanding

`calculation` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_outstanding` · applies to Journal Entry · confidence high

Return Customer for sales and Supplier for purchase with party and due date. Credit positive sales and nonpositive purchase balances, debit otherwise. Use invoice conversion rate when requested currency differs from company and unity otherwise. For any reference document type other than these two and Journal Entry, nothing is returned.

**Conditions**

- Return Customer for sales and Supplier for purchase with party and due date.
- Credit positive sales and nonpositive purchase balances, debit otherwise.
- Use invoice conversion rate when requested currency differs from company and unity otherwise.

**Steps**

1. Return Customer for sales and Supplier for purchase with party and due date.
2. Credit positive sales and nonpositive purchase balances, debit otherwise.
3. Use invoice conversion rate when requested currency differs from company and unity otherwise.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Formula**

Returned account movement = absolute `outstanding_amount`.

**Evidence** [journal_entry.py L1652–1652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1652-L1652) `get_outstanding`; [journal_entry.py L1679–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1679-L1711) `get_outstanding`

---

<a id="e-acc-pinv-je-167"></a>

### E-ACC-PINV-JE-167 · Party default

`permission` · trigger `api:erpnext.accounts.doctype.journal_entry.journal_entry.get_party_account_and_currency` · applies to Journal Entry · confidence high

After account access validation resolve the party's account by type, identity and company and return it with its cached currency. The selection follows [E-ACC-PINV-JE-668](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-668). The returned currency is the raw account field without a company fallback here.

**Conditions**

- After account access validation resolve the party's account by type, identity and company and return it with its cached currency.

**Refused when**

- Missing account access prevents default lookup.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [journal_entry.py L1714–1724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1714-L1724) `get_party_account_and_currency`

---

<a id="e-acc-pinv-je-173"></a>

### E-ACC-PINV-JE-173 · Reversal chain

`validation` · trigger `called-by:make_reverse_journal_entry` · applies to Journal Entry · confidence high

Check whether the source reverses another journal and whether any submitted reversal points to the source. Draft reversals alone do not fail this test.

**Conditions**

- The user requests reversal of a journal.

**Refused when**

- A reversal must itself be cancelled instead of reversed.
- An existing submitted reversal blocks a duplicate and is linked.

**Edge cases**

- A draft reversal alone does not prevent mapping.

**Evidence** [journal_entry.py L1851–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1851-L1867) `map_reverse_journal_entry`

**Tests cited** `TestJournalEntry.test_reverse_journal_entry`, `TestJournalEntry.test_disallow_reversal_of_a_reversal_journal_entry`

---

<a id="e-acc-pinv-je-174"></a>

### E-ACC-PINV-JE-174 · Reverse mapping

`integration` · trigger `called-by:map_reverse_journal_entry` · applies to Journal Entry · confidence high

Map a submitted journal into the optional target with the caller's permission bypass choice. Swap both base and account debit and credit, retaining currency, exchange rate and reference type and name. Set `reversal_of` and copy series. Also carry cheque number and date for Bank Entry.

**Conditions**

- Map a submitted journal into the optional target with the caller's permission bypass choice.

**Steps**

1. Map a submitted journal into the optional target with the caller's permission bypass choice.
2. Swap both base and account debit and credit, retaining currency, exchange rate and reference type and name.
3. Set `reversal_of` and copy series.
4. Also carry cheque number and date for Bank Entry.

**Refused when**

- Mapping requires a submitted source.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Former credit side | Former debit side | Base and account movements | Proposed journal only. No posting occurs during preparation. |

**Evidence** [journal_entry.py L1871–1902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1871-L1902) `map_reverse_journal_entry`; [journal_entry.py L1871–1876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1871-L1876) `map_reverse_journal_entry.post_process`

**Tests cited** `TestJournalEntry.test_reverse_journal_entry`

---

<a id="e-acc-pinv-je-175"></a>

### E-ACC-PINV-JE-175 · Journal setup

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

Fetch the ledger account from bank account. Restrict periodic difference and stock accounts to company leaves, stock to Stock type. Scope projects to company and additionally customer for Customer rows. Refresh rows after periodic lookup. Exclude invoices, journals, payment and accounting reposts, assets, movements, depreciation schedules, unreconciliation records and entries and bank transactions from bulk cancellation.

**Conditions**

- Refresh rows after periodic lookup.

**Steps**

1. Fetch the ledger account from bank account.
2. Restrict periodic difference and stock accounts to company leaves, stock to Stock type.
3. Scope projects to company and additionally customer for Customer rows.
4. Refresh rows after periodic lookup.
5. Exclude invoices, journals, payment and accounting reposts, assets, movements, depreciation schedules, unreconciliation records and entries and bank transactions from bulk cancellation.

**Evidence** [journal_entry.js L7–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L7-L69) `<module>`

---

<a id="e-acc-pinv-je-176"></a>

### E-ACC-PINV-JE-176 · Journal actions

`state` · trigger `client` · applies to Journal Entry · confidence high

Lock new or draft reversal inputs and rows except posting date, custom remark choice and remark. Offer reverse mapping for submitted originals and quick entry for local records. Positive document status enables ledger by voucher, company and finance book from posting to modification, showing cancelled entries only on cancellation.

**Conditions**

- Lock new or draft reversal inputs and rows except posting date, custom remark choice and remark.
- Positive document status enables ledger by voucher, company and finance book from posting to modification, showing cancelled entries only on cancellation.

**Steps**

1. Lock new or draft reversal inputs and rows except posting date, custom remark choice and remark.
2. Offer reverse mapping for submitted originals and quick entry for local records.
3. Positive document status enables ledger by voucher, company and finance book from posting to modification, showing cancelled entries only on cancellation.

**Evidence** [journal_entry.js L72–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L72-L115) `<module>`; [journal_entry.js L571–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L571-L577) `<module>`; [journal_entry.js L744–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L744-L749) `<module>`

---

<a id="e-acc-pinv-je-177"></a>

### E-ACC-PINV-JE-177 · Other company

`integration` · trigger `client` · applies to Journal Entry · confidence high

Offer counterpart creation only for submitted intercompany journals lacking a reciprocal reference. Require another company, pass current name and voucher type with the selection and open the resulting journal. Invoke the unreconciliation button helper separately.

**Conditions**

- Offer counterpart creation only for submitted intercompany journals lacking a reciprocal reference.
- Require another company, pass current name and voucher type with the selection and open the resulting journal.

**Steps**

1. Offer counterpart creation only for submitted intercompany journals lacking a reciprocal reference.
2. Require another company, pass current name and voucher type with the selection and open the resulting journal.
3. Invoke the unreconciliation button helper separately.

**Evidence** [journal_entry.js L117–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L117-L131) `<module>`; [journal_entry.js L154–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L154-L192) `<module>`

---

<a id="e-acc-pinv-je-178"></a>

### E-ACC-PINV-JE-178 · Manual payment links

`validation` · trigger `client` · applies to Journal Entry · confidence high

Before saving a draft that is not system generated scan account rows for Payment Entry references. Skip this browser guard on other journals.

**Conditions**

- Before saving a draft that is not system generated scan account rows for Payment Entry references.
- Skip this browser guard on other journals.

**Refused when**

- Any such reference blocks manual save and lists the offending rows.

**Evidence** [journal_entry.js L139–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L139-L153) `<module>`

---

<a id="e-acc-pinv-je-179"></a>

### E-ACC-PINV-JE-179 · Company change

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

Changing company replaces each row cost center on successful company lookup, updates dimensions and letterhead and clears withholding rows. Changing `apply_tds` also clears those rows.

**Steps**

1. Changing company replaces each row cost center on successful company lookup, updates dimensions and letterhead and clears withholding rows.
2. Changing `apply_tds` also clears those rows.

**Evidence** [journal_entry.js L207–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L207-L227) `<module>`; [journal_entry.js L278–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L278-L280) `<module>`

---

<a id="e-acc-pinv-je-180"></a>

### E-ACC-PINV-JE-180 · Seed account rows

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

With company and either no rows or one accountless row, switching to Bank or Cash Entry appends a returned nonempty default. Selecting a template clears rows and sets company, voucher type, series, opening and currency mode from it. Append supplied rows excluding identity, order, ownership, timestamps, document type, status and parent metadata.

**Conditions**

- With company and either no rows or one accountless row, switching to Bank or Cash Entry appends a returned nonempty default.

**Steps**

1. With company and either no rows or one accountless row, switching to Bank or Cash Entry appends a returned nonempty default.
2. Selecting a template clears rows and sets company, voucher type, series, opening and currency mode from it.
3. Append supplied rows excluding identity, order, ownership, timestamps, document type, status and parent metadata.

**Evidence** [journal_entry.js L229–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L229-L276) `<module>`; [journal_entry.js L283–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L283-L303) `<module>`

---

<a id="e-acc-pinv-je-181"></a>

### E-ACC-PINV-JE-181 · Journal defaults

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

Apply model defaults to local journals with company and their rows. Unless amending, default a missing posting date to today. Install dimension and account-based party filters. Offer company leaves restricted to company or null currency unless multicurrency.

**Conditions**

- Apply model defaults to local journals with company and their rows.
- Unless amending, default a missing posting date to today.
- Offer company leaves restricted to company or null currency unless multicurrency.

**Steps**

1. Apply model defaults to local journals with company and their rows.
2. Unless amending, default a missing posting date to today.
3. Install dimension and account-based party filters.
4. Offer company leaves restricted to company or null currency unless multicurrency.

**Evidence** [journal_entry.js L305–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L305-L341) `<module>`; [journal_entry.js L728–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L728-L742) `<module>`

---

<a id="e-acc-pinv-je-182"></a>

### E-ACC-PINV-JE-182 · Reference selection

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

For journal references require account and search by account and party. Otherwise require submitted documents. Invoices need nonzero outstanding, matching debit or credit account and blank or matching cost center when specified. Orders require party and type and billing below 100 percent. With both party fields restrict sales by customer and purchases by supplier.

**Conditions**

- For journal references require account and search by account and party.
- Otherwise require submitted documents.
- Invoices need nonzero outstanding, matching debit or credit account and blank or matching cost center when specified.
- Orders require party and type and billing below 100 percent.
- With both party fields restrict sales by customer and purchases by supplier.

**Steps**

1. For journal references require account and search by account and party.
2. Otherwise require submitted documents.
3. Invoices need nonzero outstanding, matching debit or credit account and blank or matching cost center when specified.
4. Orders require party and type and billing below 100 percent.
5. With both party fields restrict sales by customer and purchases by supplier.

**Refused when**

- Missing account prevents journal or invoice lookup.
- Missing party type or party prevents order lookup.

**Evidence** [journal_entry.js L343–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L343-L397) `<module>`

---

<a id="e-acc-pinv-je-183"></a>

### E-ACC-PINV-JE-183 · Fetch open value

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

With a selected reference fetch outstanding for purchases lacking debit, sales lacking credit or journals lacking both. Pass account, party, account currency and company and assign every returned field to that row. Preserve amounts when the triggering side exists.

**Conditions**

- With a selected reference fetch outstanding for purchases lacking debit, sales lacking credit or journals lacking both.
- Preserve amounts when the triggering side exists.

**Steps**

1. With a selected reference fetch outstanding for purchases lacking debit, sales lacking credit or journals lacking both.
2. Pass account, party, account currency and company and assign every returned field to that row.
3. Preserve amounts when the triggering side exists.

**Evidence** [journal_entry.js L399–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L399-L435) `<module>`

---

<a id="e-acc-pinv-je-184"></a>

### E-ACC-PINV-JE-184 · New journal line

`calculation` · trigger `client` · applies to Journal Entry · confidence high

Default missing rate to one. When account is absent copy account, currency, rate and party fields from the last row having account and both party fields. Credit positive header difference or debit negative magnitude, retotal and copy first-row dimensions.

**Conditions**

- Default missing rate to one.
- When account is absent copy account, currency, rate and party fields from the last row having account and both party fields.
- Credit positive header difference or debit negative magnitude, retotal and copy first-row dimensions.

**Steps**

1. Default missing rate to one.
2. When account is absent copy account, currency, rate and party fields from the last row having account and both party fields.
3. Credit positive header difference or debit negative magnitude, retotal and copy first-row dimensions.

**Formula**

Account side = absolute nonzero difference / `exchange_rate`.

**Evidence** [journal_entry.js L437–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L437-L465) `<module>`

---

<a id="e-acc-pinv-je-185"></a>

### E-ACC-PINV-JE-185 · Browser totals

`calculation` · trigger `client` · applies to Journal Entry · confidence high

After base edits, removal, validation or before requesting balance, sum individually rounded row debits and credits. Round each displayed total at header precision and use sums before header rounding for difference.

**Conditions**

- After base edits, removal, validation or before requesting balance, sum individually rounded row debits and credits.
- Round each displayed total at header precision and use sums before header rounding for difference.

**Steps**

1. After base edits, removal, validation or before requesting balance, sum individually rounded row debits and credits.
2. Round each displayed total at header precision and use sums before header rounding for difference.

**Formula**

difference = round(sum of rounded debits − sum of rounded credits, difference precision)

**Evidence** [journal_entry.js L470–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L470-L495) `<module>`; [journal_entry.js L525–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L525-L531) `<module>`; [journal_entry.js L545–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L545-L547) `<module>`

---

<a id="e-acc-pinv-je-186"></a>

### E-ACC-PINV-JE-186 · Party and account edits

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

When both party fields exist without account request party defaults. Account selection fetches details using date, company and amounts, preserving a nonzero nonunit rate only if currency is unchanged. Merge results, balance the last row and convert. Clearing account clears party fields and bank account.

**Conditions**

- When both party fields exist without account request party defaults.
- Account selection fetches details using date, company and amounts, preserving a nonzero nonunit rate only if currency is unchanged.

**Steps**

1. When both party fields exist without account request party defaults.
2. Account selection fetches details using date, company and amounts, preserving a nonzero nonunit rate only if currency is unchanged.
3. Merge results, balance the last row and convert.
4. Clearing account clears party fields and bank account.

**Refused when**

- Party defaulting without company requires company.
- Account selection without company requires company first.
- Without posting date selection requires a date.

**Evidence** [journal_entry.js L496–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L496-L515) `<module>`; [journal_entry.js L753–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L753-L789) `<module>`; [journal_entry.js L812–820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L812-L820) `<module>`

---

<a id="e-acc-pinv-je-187"></a>

### E-ACC-PINV-JE-187 · Last row adjustment

`calculation` · trigger `client` · applies to Journal Entry · confidence high

Only when the edited row is last compute net across earlier base amounts. Positive net sets credit, negative sets debit and zero leaves amounts alone. The handler does not clear the opposite movement and writes the absolute gap directly on the chosen base side before reconversion.

**Conditions**

- Only when the edited row is last compute net across earlier base amounts.
- Positive net sets credit, negative sets debit and zero leaves amounts alone.

**Steps**

1. Only when the edited row is last compute net across earlier base amounts.
2. Positive net sets credit, negative sets debit and zero leaves amounts alone.

**Formula**

Account amount = absolute prior net / `exchange_rate`.

**Evidence** [journal_entry.js L790–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L790-L811) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-188"></a>

### E-ACC-PINV-JE-188 · Browser rates

`calculation` · trigger `client` · applies to Journal Entry · confidence high

Every account amount edit triggers rate handling. Form refresh skips Exchange Gain Or Loss, and date changes also require a populated date and multicurrency. Force unity for company currency or single currency. Otherwise request a rate for missing or unit rates or Bank accounts, converting only on a truthy response. Convert retained rates directly. A rate edit also enforces unity when applicable and converts. Round each account amount times rate at its own base precision and retotal. Show currency, rate and base columns and expand amount labels in multicurrency mode.

**Conditions**

- Amount edits apply to all voucher types.
- Refresh and date triggers exclude Exchange Gain Or Loss.
- Rate lookup requires foreign multicurrency and a missing or unit rate or Bank account.

**Formula**

Base side = round(account side × `exchange_rate`, row side precision)

**Evidence** [journal_entry.js L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L133-L138) `<module>`; [journal_entry.js L194–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L194-L205) `<module>`; [journal_entry.js L517–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L517-L523) `<module>`; [journal_entry.js L533–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L533-L542) `<module>`; [journal_entry.js L549–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L549-L569) `<module>`; [journal_entry.js L579–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L579-L632) `<module>`; [journal_entry.js L114–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L114-L116) `<module>`

---

<a id="e-acc-pinv-je-189"></a>

### E-ACC-PINV-JE-189 · Quick journal

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

Require amount, debit and credit accounts, date defaulting from form and series defaulting to configured or first. Set date and series, enable custom remark only when supplied and clear remark otherwise. Replace all rows with equal account-currency debit and credit on chosen accounts and save. Both account selectors require leaves in the form company. Unless multicurrency is enabled they allow only company currency or a null account currency. The action is offered for local journals.

**Conditions**

- The journal is local.
- Both accounts must be company leaves.
- Single currency restricts both selectors to company currency or null.

**Steps**

1. Require amount, debit and credit accounts, date defaulting from form and series defaulting to configured or first.
2. Set date and series, enable custom remark only when supplied and clear remark otherwise.
3. Replace all rows with equal account-currency debit and credit on chosen accounts and save.

**Evidence** [journal_entry.js L634–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L634-L726) `<module>`; [journal_entry.js L108–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L108-L112) `<module>`; [journal_entry.js L728–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L728-L742) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-190"></a>

### E-ACC-PINV-JE-190 · Journal list

`state` · trigger `client` · applies to Journal Entry · confidence high

Show submitted vouchers in blue with voucher-type filter except revaluation reversals, which have a separate blue reversal indicator. Other states receive no custom indicator.

**Conditions**

- Show submitted vouchers in blue with voucher-type filter except revaluation reversals, which have a separate blue reversal indicator.

**Steps**

1. Show submitted vouchers in blue with voucher-type filter except revaluation reversals, which have a separate blue reversal indicator.
2. Other states receive no custom indicator.

**Evidence** [journal_entry_list.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry_list.js#L1-L15) `<module>`

---

<a id="e-acc-pinv-je-191"></a>

### E-ACC-PINV-JE-191 · Order billing configuration

`state` · trigger `called-by:__init__` · applies to Purchase Invoice · confidence high

Initialize billing status updates from invoice item amount to order item `billed_amt` by `po_detail` and order `per_billed` against amount via `purchase_order`. Configure billing overflow. Include nonreturns and only returns with `update_billed_amount_in_purchase_order` enabled.

**Conditions**

- Include nonreturns and only returns with `update_billed_amount_in_purchase_order` enabled.

**Steps**

1. Initialize billing status updates from invoice item amount to order item `billed_amt` by `po_detail` and order `per_billed` against amount via `purchase_order`.
2. Configure billing overflow.
3. Include nonreturns and only returns with `update_billed_amount_in_purchase_order` enabled.

**Evidence** [purchase_invoice.py L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L258-L276) `PurchaseInvoice.__init__`

**Tests cited** `TestPurchaseInvoice.test_pr_pi_over_billing`

---

<a id="e-acc-pinv-je-192"></a>

### E-ACC-PINV-JE-192 · Withholding hints

`defaulting` · trigger `onload` · applies to Purchase Invoice · confidence high

Run parent load. For a supplier expose cached withholding category or fallback group as `apply_tds` on load. Clear withholding entries for any new invoice.

**Conditions**

- The load hint requires a supplier. New documents always clear withholding entries.

**Steps**

1. Run parent load.
2. For a supplier expose cached withholding category or fallback group as `apply_tds` on load.
3. Clear withholding entries for any new invoice.

**Evidence** [purchase_invoice.py L278–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L278-L287) `PurchaseInvoice.onload`

**Tests cited** `TestPurchaseInvoice.test_purchase_gl_with_tax_withholding_tax`

---

<a id="e-acc-pinv-je-193"></a>

### E-ACC-PINV-JE-193 · Hold expiry

`state` · trigger `before_save, called-by:validate_invoices, called-by:validate_reference_documents, called-by:get_payment_entry` · applies to Purchase Invoice · confidence high

Before saving, the invoice clears its release date (`release_date`) if the hold flag (`on_hold`) is off. The invoice blocks payment only when the flag is set and the date is absent or strictly after today. Expiry changes the result of the payment check without clearing the stored flag. Journal validation rejects a blocked purchase reference outside Debit Note and Credit Note, even for zero allocation. Payment Entry rejects a held invoice during allocated reference validation. Preparing a payment instead displays the hold and skips the ordinary reference branch.

**Conditions**

- Clear the date only when the flag is off.
- Block only a flagged invoice with absent or future release.
- Journal notes bypass this invoice check.
- Payment reference validation skips zero allocations.

**Refused when**

- A blocked journal reference reports the hold and release date if present.
- A blocked allocated Payment Entry invoice is refused as held.

**Edge cases**

- A release date equal to today no longer blocks payment even if the flag remains set.

**Evidence** [purchase_invoice.py L289–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L289-L291) `PurchaseInvoice.before_save`; [purchase_invoice.py L293–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L293-L294) `PurchaseInvoice.invoice_is_blocked`; [journal_entry.py L925–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L925-L929) `JournalEntry.validate_invoices`; [journal_entry.py L942–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L942-L950) `JournalEntry.validate_invoices`; [payment_entry.py L797–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L797-L799) `PaymentEntry.validate_reference_documents`; [payment_entry.py L823–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L823-L823) `PaymentEntry.validate_reference_documents`; [payment_entry.py L847–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L847-L851) `PaymentEntry.validate_reference_documents`; [payment_entry.py L3274–3282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3274-L3282) `get_payment_entry`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_temporary_blocked`, `TestPurchaseInvoice.test_purchase_invoice_explicit_block`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-194"></a>

### E-ACC-PINV-JE-194 · Invoice sequence

`automation` · trigger `validate` · applies to Purchase Invoice · confidence medium

Validation of a Purchase Invoice runs in this order: default a missing opening flag to No; check posting time and order dates; run the inherited buying validation and then reset receipt quantities; skip the order, receipt and supplier bill requirements on returns; check paid cash, deferred service dates, release date, conversion rate and payable account; clear unallocated advances; check order status (receipt-linked rows excluded), closed receipts, source documents and whole units; choose and check expense accounts; check write-off account, cost center and amount; check receipt over-billing; assign the status; check stock update against receipts, exchange rate parity and the intercompany party; reset warehouse defaults; run supplier withholding; compute the received percentage; and finally check hold eligibility. The first refusal stops the chain.

**Conditions**

- The order, receipt and supplier bill requirements apply only to invoices that are not returns.
- The paid cash check applies only when `is_paid` equals one, and the hold check only when `on_hold` is set.

**Open questions**

- Which inherited price, stock and tax validations run inside the parent call?

**Evidence** [purchase_invoice.py L296–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L296-L332) `PurchaseInvoice.validate`; [purchase_invoice.py L346–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L346-L359) `PurchaseInvoice.validate`; [purchase_invoice.py L296–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L296-L359) `PurchaseInvoice.validate`

---

<a id="e-acc-pinv-je-195"></a>

### E-ACC-PINV-JE-195 · Order chronology

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Compare posting date with transaction dates of all distinct linked orders. Accept equal dates and skip when no orders are linked.

**Conditions**

- Compare posting date with transaction dates of all distinct linked orders.
- Accept equal dates and skip when no orders are linked.

**Refused when**

- Any later order blocks the invoice with links and dates for all offending orders.

**Evidence** [purchase_invoice.py L300–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L300-L301) `PurchaseInvoice.validate`; [buying_controller.py L152–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L152-L184) `BuyingController.validate_posting_date_with_po`

---

<a id="e-acc-pinv-je-196"></a>

### E-ACC-PINV-JE-196 · Deferred service dates

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For deferred expense rows compare a supplied stop date against both service bounds and the previous stored stop date by row name. Blank stop dates bypass these comparisons.

**Conditions**

- A deferred expense line has a populated stop date.

**Refused when**

- A stop before start must move forward.
- A stop after end must move back.
- A different populated stop replacing an existing one is refused for that row.

**Evidence** [purchase_invoice.py L315–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L315-L316) `PurchaseInvoice.validate`; [deferred_revenue.py L31–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L31-L59) `validate_service_stop_date`

**Tests cited** `TestPurchaseInvoice.test_deferred_expense_via_journal_entry`

---

<a id="e-acc-pinv-je-197"></a>

### E-ACC-PINV-JE-197 · Receipt reset

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Stock-updating invoices preserve receipt quantities. Otherwise zero both received and rejected quantities on rows lacking receipt detail. On linked returns recompute received at its field precision. Other linked rows retain values. The reset runs right after the inherited buying validation.

**Conditions**

- Otherwise zero both received and rejected quantities on rows lacking receipt detail.

**Steps**

1. Stock-updating invoices preserve receipt quantities.
2. Otherwise zero both received and rejected quantities on rows lacking receipt detail.
3. On linked returns recompute received at its field precision.
4. Other linked rows retain values.

**Formula**

`received_qty` = round(qty + `rejected_qty`, received precision) for linked returns.

**Evidence** [purchase_invoice.py L361–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L361-L372) `PurchaseInvoice.reset_receipt_qty`; [purchase_invoice.py L303–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L304) `PurchaseInvoice.validate`

**Tests cited** `TestPurchaseInvoice.test_partial_debit_note_against_a_receipt_sets_received_qty_from_its_qty`, `TestPurchaseInvoice.test_partial_returns_ignore_received_qty_without_update_stock`, `TestPurchaseInvoice.test_purchase_receipt_from_invoice_after_update_stock_turned_off`

---

<a id="e-acc-pinv-je-198"></a>

### E-ACC-PINV-JE-198 · Received percentage

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Include only rows having receipt, receipt detail and nonzero received quantity. Sum billed and received quantities separately. Set percentage only when both sums are nonzero, leaving prior value otherwise.

**Conditions**

- Include only rows having receipt, receipt detail and nonzero received quantity.
- Set percentage only when both sums are nonzero, leaving prior value otherwise.

**Steps**

1. Include only rows having receipt, receipt detail and nonzero received quantity.
2. Sum billed and received quantities separately.
3. Set percentage only when both sums are nonzero, leaving prior value otherwise.

**Edge cases**

- A zero numerator or denominator preserves the existing percentage.

**Formula**

`per_received` = sum `received_qty` / sum qty × 100

**Evidence** [purchase_invoice.py L374–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L374-L383) `PurchaseInvoice.set_percentage_received`; [purchase_invoice.py L355–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L355-L358) `PurchaseInvoice.validate`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_received_qty`

---

<a id="e-acc-pinv-je-199"></a>

### E-ACC-PINV-JE-199 · Receipt exchange parity

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Skip same-company internal suppliers, companies without perpetual inventory and invoice-rate landed costing. Combine direct stock receipts with indirectly billed receipts. Compare only same-currency receipts with nonzero numeric rate and require exact numeric invoice rate equality. Check direct links even on returns. No receipt status filter applies to this final name search. Empty inputs or no differences end validation silently. Perpetual inventory defaults on and invoice-rate costing off. How indirectly billed receipts are found and allocated is described in [E-ACC-PINV-JE-200](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-200), [E-ACC-PINV-JE-201](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-201).

**Conditions**

- Skip same-company internal suppliers, companies without perpetual inventory and invoice-rate landed costing.
- Combine direct stock receipts with indirectly billed receipts.
- Compare only same-currency receipts with nonzero numeric rate and require exact numeric invoice rate equality.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` bypasses parity.

**Refused when**

- Differences report each receipt and rate and require matching rates or enabling invoice-based landed cost.

**Edge cases**

- An absent or zero receipt rate skips the equality check.
- The comparison runs after the status assignment step of validation.

**Evidence** [purchase_invoice.py L385–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L385-L425) `PurchaseInvoice.validate_exchange_rate_with_purchase_receipt`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [company.json L495–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L495-L498) `<module>`; [buying_settings.json L176–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L176-L181) `<module>`; [purchase_invoice.py L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L348-L348) `PurchaseInvoice.validate`; [purchase_invoice.py L427–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L427-L488) `PurchaseInvoice.get_receipts_billed_through_order`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_with_exchange_rate_difference`, `TestPurchaseInvoice.test_order_invoice_validates_exchange_rate_of_pending_receipts`, `TestPurchaseInvoice.test_purchase_invoice_with_exchange_rate_difference_for_non_stock_item`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-acc-pinv-je-200"></a>

### E-ACC-PINV-JE-200 · Order billing simulation

`calculation` · trigger `called-by:validate_exchange_rate_with_purchase_receipt` · applies to Purchase Invoice · confidence high

Only for purchases with perpetual inventory and receipt-rate costing that are not internal transfers, skip indirect billing on stock updates and returns. Select distinct stock order details lacking receipt detail and stop if none or no submitted nonreturn receipts match. Order by posting timestamp, receipt name and child index. Sum submitted direct amounts by receipt detail and submitted non-stock-updating amounts and quantities with null receipt detail by order detail. Count returns only if they update receipt billing. Add current invoice rows by receipt first, otherwise by selected order, with missing pool values zero. Unless billing rejects, sum absolute submitted return quantities times their conversion factors per original detail, excluding returns from rejected warehouses, and divide by original factor. Deduct this quantity and its value at receipt rate before allocation. The allocation and the parity check that use these pools are described in [E-ACC-PINV-JE-199](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-199), [E-ACC-PINV-JE-201](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-201).

**Conditions**

- Skip same-company internal suppliers, nonperpetual inventory, invoice-rate costing, stock updates and returns.
- Only stock order details without receipt detail select the pool.
- The rejection billing switch defaults on and disables return subtraction.

**Settings**

- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` suppresses return subtraction.

**Formula**

`net_qty` = qty − returned quantity and `net_amount` = amount − returned quantity × rate.

**Evidence** [purchase_invoice.py L427–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L427-L457) `PurchaseInvoice.get_receipts_billed_through_order`; [purchase_receipt.py L1318–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1318-L1359) `<module>`; [purchase_receipt.py L1362–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1362-L1413) `<module>`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`; [purchase_invoice.py L385–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L385-L399) `PurchaseInvoice.validate_exchange_rate_with_purchase_receipt`; [purchase_receipt.py L1831–1857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1831-L1857) `get_returned_qty_of_rows`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [buying_settings.json L141–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L141-L145) `<module>`; [buying_settings.json L176–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L176-L181) `<module>`

**Tests cited** `TestPurchaseInvoice.test_order_invoice_validates_exchange_rate_of_pending_receipts`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-201"></a>

### E-ACC-PINV-JE-201 · Allocate order pool

`calculation` · trigger `called-by:get_receipts_billed_through_order` · applies to Purchase Invoice · confidence high

For each receipt detail allocate only when order amount remains and direct billing is below net value. With no direct billing and nonzero order quantity exceeding net quantity, consume a proportional amount and subtract net quantity. Otherwise consume the smaller of unbilled net amount and remaining order amount, reducing remaining quantity proportionally. Include a parent for rate review only when simulated less stored billed amount is positive at item amount precision. The billing pools and the parity check are described in [E-ACC-PINV-JE-199](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-199), [E-ACC-PINV-JE-200](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-200).

**Conditions**

- For each receipt detail allocate only when order amount remains and direct billing is below net value.
- With no direct billing and nonzero order quantity exceeding net quantity, consume a proportional amount and subtract net quantity.
- Otherwise consume the smaller of unbilled net amount and remaining order amount, reducing remaining quantity proportionally.
- Include a parent for rate review only when simulated less stored billed amount is positive at item amount precision.

**Steps**

1. For each receipt detail allocate only when order amount remains and direct billing is below net value.
2. With no direct billing and nonzero order quantity exceeding net quantity, consume a proportional amount and subtract net quantity.
3. Otherwise consume the smaller of unbilled net amount and remaining order amount, reducing remaining quantity proportionally.
4. Include a parent for rate review only when simulated less stored billed amount is positive at item amount precision.

**Edge cases**

- The final comparison also applies to a receipt line that received no allocation, using the amounts billed directly against it.

**Porting notes**

- The per-order amount and quantity pools are consumed in sequence. Parallel row evaluation changes the allocation.

**Formula**

Proportional amount = remaining order amount × `net_qty` / remaining order quantity. Otherwise multiply quantity by one minus consumed fraction.

**Evidence** [purchase_invoice.py L458–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L458-L488) `PurchaseInvoice.get_receipts_billed_through_order`

**Tests cited** `TestPurchaseInvoice.test_order_invoice_validates_exchange_rate_of_pending_receipts`

---

<a id="e-acc-pinv-je-202"></a>

### E-ACC-PINV-JE-202 · Hold eligibility

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

When marked on hold refuse returns and documents below submitted status. A cleared flag bypasses these checks.

**Conditions**

- When marked on hold refuse returns and documents below submitted status.

**Refused when**

- Returns cannot be held.
- A draft must first be submitted.

**Evidence** [purchase_invoice.py L358–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L358-L359) `PurchaseInvoice.validate`; [purchase_invoice.py L490–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L490-L495) `PurchaseInvoice.validate_invoice_hold`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_cannot_be_held_before_submission`, `TestPurchaseInvoice.test_return_purchase_invoice_cannot_be_held`, `TestPurchaseInvoice.test_return_purchase_invoice_is_not_affected_by_hold_validations`

---

<a id="e-acc-pinv-je-203"></a>

### E-ACC-PINV-JE-203 · Closed receipts

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

After the order status check, validation collects the distinct purchase receipts linked on the items. On returns, or when there is none, nothing happens. Otherwise it reads those receipts whose status is Closed, with no submission filter, ordering or limit, and refuses the invoice naming all of them together.

**Conditions**

- Collect distinct linked receipts and skip returns or an empty set.

**Refused when**

- A nonreturn referencing any closed receipts is refused with their names.

**Evidence** [purchase_invoice.py L497–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L497-L511) `PurchaseInvoice.validate_closed_purchase_receipts`; [purchase_invoice.py L322–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L322-L324) `PurchaseInvoice.validate`

---

<a id="e-acc-pinv-je-204"></a>

### E-ACC-PINV-JE-204 · Release boundary

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Every populated release date (`release_date`) must be strictly later than today's date, also when the hold flag (`on_hold`) is off. The check runs during validation, before the hold eligibility test, so the later before-save step that clears the date of an unheld invoice cannot rescue an expired date. An absent date skips the test.

**Conditions**

- An absent date skips this test.

**Refused when**

- Today or earlier requires a future release date.

**Edge cases**

- Today is too early. A missing release date is allowed.

**Evidence** [purchase_invoice.py L513–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L513-L515) `PurchaseInvoice.validate_release_date`; [purchase_invoice.py L289–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L289-L291) `PurchaseInvoice.before_save`; [purchase_invoice.py L318–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L318-L318) `PurchaseInvoice.validate`; [purchase_invoice.py L358–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L358-L359) `PurchaseInvoice.validate`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_blocked_invoice_must_be_in_future`, `TestPurchaseInvoice.test_release_date_of_held_invoice_must_be_in_future`

---

<a id="e-acc-pinv-je-205"></a>

### E-ACC-PINV-JE-205 · Cash ceiling

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For a paid invoice (`is_paid` equal to one), a nonzero payment requires a cash or bank account. Add payment and write-off and subtract the nonzero rounded total, falling back to grand total if the rounded total is zero or absent. Reject only an excess strictly above the tolerance calculated below.

**Conditions**

- The paid flag equals one.
- The account requirement applies to nonzero payments.
- The amount check uses rounded total only when populated and nonzero.

**Refused when**

- A payment without account requires a cash or bank ledger.
- Excess above tolerance requires reducing paid or written-off value.

**Edge cases**

- A payment exactly at the tolerance boundary passes.

**Formula**

Tolerance = 1 / 10 raised to (`base_grand_total` precision + 1).

**Evidence** [purchase_invoice.py L312–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L312-L313) `PurchaseInvoice.validate`; [purchase_invoice.py L517–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L517-L524) `PurchaseInvoice.validate_cash`

**Tests cited** `TestPurchaseInvoice.test_is_paid_default_paid_amount_is_in_invoice_currency`, `TestPurchaseInvoice.test_purchase_invoice_for_is_paid_and_update_stock_gl_entry_with_perpetual_inventory`

---

<a id="e-acc-pinv-je-206"></a>

### E-ACC-PINV-JE-206 · Supplier narrative

`defaulting` · trigger `before_submit` · applies to Purchase Invoice · confidence high

If remarks are empty and a supplier bill number exists, generate a supplier invoice reference and append formatted date when present. Preserve supplied remarks.

**Conditions**

- If remarks are empty and a supplier bill number exists, generate a supplier invoice reference and append formatted date when present.

**Steps**

1. If remarks are empty and a supplier bill number exists, generate a supplier invoice reference and append formatted date when present.
2. Preserve supplied remarks.

**Evidence** [purchase_invoice.py L526–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L526-L531) `PurchaseInvoice.create_remarks`; [purchase_invoice.py L978–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L978-L979) `PurchaseInvoice.before_submit`

---

<a id="e-acc-pinv-je-207"></a>

### E-ACC-PINV-JE-207 · Supplier defaults

`defaulting` · trigger `called-by:set_missing_values` · applies to Purchase Invoice · confidence high

When payable is absent fetch supplier account by company and its cached currency. For missing due date request terms calculation using posting date, supplier, company, bill date and template. Outside validation only, a supplier withholding category or group enables `apply_tds` and its load hint. Pass the validation flag to parent defaulting. Supplier account selection follows [E-ACC-PINV-JE-668](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-668).

**Conditions**

- When payable is absent fetch supplier account by company and its cached currency.
- For missing due date request terms calculation using posting date, supplier, company, bill date and template.
- Outside validation only, a supplier withholding category or group enables `apply_tds` and its load hint.

**Steps**

1. When payable is absent fetch supplier account by company and its cached currency.
2. For missing due date request terms calculation using posting date, supplier, company, bill date and template.
3. Outside validation only, a supplier withholding category or group enables `apply_tds` and its load hint.
4. Pass the validation flag to parent defaulting.

**Evidence** [purchase_invoice.py L533–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L533-L558) `PurchaseInvoice.set_missing_values`

**Tests cited** `TestPurchaseInvoice.test_purchase_gl_with_tax_withholding_tax`

---

<a id="e-acc-pinv-je-208"></a>

### E-ACC-PINV-JE-208 · Payable classification

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

After the exchange rate check, validation keeps a populated payable account (`credit_to`) and otherwise resolves the supplier account for the company and writes it on the invoice, refusing when none resolves. It reads the account type, report type and currency from cache. The account must be a Balance Sheet account, and when a supplier is set it must be of type Payable. The account currency is then copied to `party_account_currency`, before unallocated advances are cleared.

**Conditions**

- Retry supplier account resolution when missing.
- Require balance sheet classification and, with a supplier, Payable type.

**Refused when**

- An unresolved supplier account requires configuring a party account.
- A nonbalance-sheet account requires reparenting or another selection.
- A supplier with nonpayable account requires Payable classification or another account.

**Evidence** [purchase_invoice.py L560–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L560-L586) `PurchaseInvoice.validate_credit_to_acc`; [purchase_invoice.py L319–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L319-L321) `PurchaseInvoice.validate`; [purchase_invoice.py L560–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L560-L564) `PurchaseInvoice.validate_credit_to_acc`; [accounts_controller.py L2891–2914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2891-L2914) `AccountsController.raise_missing_debit_credit_account_error`; [party.py L510–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L510-L514) `get_party_account`; [purchase_invoice.py L320–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L320-L321) `PurchaseInvoice.validate`; [purchase_invoice.py L566–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L566-L586) `PurchaseInvoice.validate_credit_to_acc`

**Tests cited** `TestPurchaseInvoice.test_set_advances_rejects_credit_to_of_another_company`

---

<a id="e-acc-pinv-je-209"></a>

### E-ACC-PINV-JE-209 · Source consistency

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

During validation the invoice compares populated order and receipt links with their source records, batching the source names per type. Supplier, company and currency must equal those of the order and receipt headers, and project, item code and unit of measure must equal those of the referenced lines. Null and empty source values are skipped, the unit comparison is skipped on returns, repeated order detail references are allowed and a repeated receipt detail is refused. Rate maintenance is checked afterwards, under [E-ACC-PINV-JE-331](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-331).

**Conditions**

- With rate maintenance enabled check order and receipt rates for nonreturns only.

**Settings**

- Buying Settings `maintain_same_rate` activates rate checking.

**Refused when**

- Shared comparison rejects incompatible source values and identifies the mismatched reference.
- Duplicate receipt rows identify the repeated row.
- An unresolved link is reported as invalid.

**Evidence** [purchase_invoice.py L588–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L588-L619) `PurchaseInvoice.validate_with_previous_doc`; [transaction_base.py L108–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L135) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L146-L155) `TransactionBase.compare_prev_doc_values`; [transaction_base.py L170–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L173) `TransactionBase.validate_rate_with_reference_doc`; [purchase_invoice.py L324–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L324-L324) `PurchaseInvoice.validate`; [purchase_invoice.py L588–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L588-L611) `PurchaseInvoice.validate_with_previous_doc`; [transaction_base.py L108–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L137) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L138–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L138-L155) `TransactionBase.compare_values`; [transaction_base.py L157–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L157-L168) `TransactionBase.get_prev_doc_reference_details`; [transaction_base.py L108–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L155) `<module>`

**Tests cited** `TestPurchaseInvoice.test_same_item_from_different_receipts`, `TestPurchaseInvoice.test_same_item_from_different_orders_in_one_receipt`

---

<a id="e-acc-pinv-je-210"></a>

### E-ACC-PINV-JE-210 · Warehouse requirement

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For stock updates during validation require a warehouse on every stock item. After the local check run inherited warehouse validation even outside validation mode when the routine is invoked. The inherited check covers distinct populated warehouse, target and source links across items and packed items. It checks disabled state, company and group status.

**Conditions**

- For stock updates during validation require a warehouse on every stock item.
- After the local check run inherited warehouse validation even outside validation mode when the routine is invoked.

**Refused when**

- A missing stock destination identifies row and item and requests a default warehouse for the company.

**Edge cases**

- The inherited buying validation calls this method without an argument, so on a stock-updating invoice the missing-warehouse refusal can already fire there, before the expense account step.

**Evidence** [purchase_invoice.py L621–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L621-L633) `PurchaseInvoice.validate_warehouse`; [purchase_invoice.py L650–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L650-L652) `PurchaseInvoice.set_expense_account`; [stock_controller.py L2010–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2010-L2028) `StockController.validate_warehouse`; [buying_controller.py L71–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L71-L71) `BuyingController.validate`

---

<a id="e-acc-pinv-je-211"></a>

### E-ACC-PINV-JE-211 · Stock item identity

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

While resolving stock-updating expenses require an item code on every line including nonstock items. The local check is skipped without stock update.

**Conditions**

- While resolving stock-updating expenses require an item code on every line including nonstock items.
- The local check is skipped without stock update.

**Refused when**

- An uncoded row requires an item code.

**Evidence** [purchase_invoice.py L635–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L635-L638) `PurchaseInvoice.validate_item_code`; [purchase_invoice.py L650–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L650-L652) `PurchaseInvoice.set_expense_account`

---

<a id="e-acc-pinv-je-212"></a>

### E-ACC-PINV-JE-212 · Inventory expense

`defaulting` · trigger `validate, called-by:set_missing_item_details` · applies to Purchase Invoice · confidence high

With perpetual inventory load the stock clearing default and stock items. Reset cached asset clearing and build inventory map only for stock updates under perpetual inventory. For nonopening perpetual stock excluding fixed assets and supplier-delivered order lines, a stock update with warehouse but no source warehouse forces mapped inventory account. Alert only during validation when replacing a different existing expense.

**Conditions**

- With perpetual inventory load the stock clearing default and stock items.
- Reset cached asset clearing and build inventory map only for stock updates under perpetual inventory.
- For nonopening perpetual stock excluding fixed assets and supplier-delivered order lines, a stock update with warehouse but no source warehouse forces mapped inventory account.
- Alert only during validation when replacing a different existing expense.

**Steps**

1. With perpetual inventory load the stock clearing default and stock items.
2. Reset cached asset clearing and build inventory map only for stock updates under perpetual inventory.
3. For nonopening perpetual stock excluding fixed assets and supplier-delivered order lines, a stock update with warehouse but no source warehouse forces mapped inventory account.
4. Alert only during validation when replacing a different existing expense.
5. In validation mode, first reset the cached asset clearing account, read the stock clearing default and the stock item codes under perpetual inventory, check item codes and warehouses when stock is updated, and only then build the inventory account map.

**Settings**

- Company `stock_received_but_not_billed` supplies stock clearing.

**Refused when**

- Under perpetual inventory, the step is refused when the company has no default stock received but not billed account.

**Edge cases**

- The same selection also runs when missing item details are filled on a Purchase Invoice, where the alerts and the mandatory expense refusal apply only if that caller asks for validation mode.

**Evidence** [purchase_invoice.py L640–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L640-L684) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L621–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L621-L632) `PurchaseInvoice.validate_warehouse`; [purchase_invoice.py L635–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L635-L655) `PurchaseInvoice.validate_item_code`; [stock_controller.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L370-L374) `StockController.get_inventory_account_map`; [purchase_invoice.py L660–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L660-L683) `PurchaseInvoice.set_expense_account`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [stock_controller.py L327–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L368) `StockController.get_inventory_account_dict`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [utils.py L1292–1300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1300) `_get_company_default`; [accounts_controller.py L1510–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1510-L1511) `AccountsController.set_missing_item_details`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestPurchaseInvoice.test_purchase_invoice_update_stock_gl_entry_with_perpetual_inventory`

---

<a id="e-acc-pinv-je-213"></a>

### E-ACC-PINV-JE-213 · Receipt clearing expense

`defaulting` · trigger `validate, called-by:set_missing_item_details` · applies to Purchase Invoice · confidence high

For eligible nonopening perpetual stock excluding fixed assets and supplier delivery, outside the direct warehouse branch use stock clearing if no receipt exists or any receipt ledger row uses that account. The query does not filter cancelled entries or signs. Otherwise preserve expense. Alert during validation only when changing an existing expense.

**Conditions**

- For eligible nonopening perpetual stock excluding fixed assets and supplier delivery, outside the direct warehouse branch use stock clearing if no receipt exists or any receipt ledger row uses that account.
- Otherwise preserve expense.
- Alert during validation only when changing an existing expense.

**Steps**

1. For eligible nonopening perpetual stock excluding fixed assets and supplier delivery, outside the direct warehouse branch use stock clearing if no receipt exists or any receipt ledger row uses that account.
2. The query does not filter cancelled entries or signs.
3. Otherwise preserve expense.
4. Alert during validation only when changing an existing expense.

**Edge cases**

- Even cancelled receipt ledger evidence can influence selection.

**Evidence** [purchase_invoice.py L660–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L660-L670) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L684–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L684-L728) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L660–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L660-L672) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L683–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L683-L728) `PurchaseInvoice.set_expense_account`; [accounts_controller.py L1510–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1510-L1511) `AccountsController.set_missing_item_details`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory_against_pr`

---

<a id="e-acc-pinv-je-214"></a>

### E-ACC-PINV-JE-214 · Asset clearing

`defaulting` · trigger `validate, called-by:set_missing_item_details` · applies to Purchase Invoice · confidence high

For a fixed asset lacking receipt detail but linked to order detail, take a cached submitted receipt item matching order and detail and populate both receipt links if found. With receipt detail load company asset clearing once and use it if a receipt ledger entry exists on that account, without sign or cancellation filters.

**Conditions**

- For a fixed asset lacking receipt detail but linked to order detail, take a cached submitted receipt item matching order and detail and populate both receipt links if found.
- With receipt detail load company asset clearing once and use it if a receipt ledger entry exists on that account, without sign or cancellation filters.

**Steps**

1. For a fixed asset lacking receipt detail but linked to order detail, take a cached submitted receipt item matching order and detail and populate both receipt links if found.
2. With receipt detail load company asset clearing once and use it if a receipt ledger entry exists on that account, without sign or cancellation filters.

**Settings**

- Company `asset_received_but_not_billed` supplies asset clearing.

**Refused when**

- Resolving asset clearing is refused when the company has no default asset received but not billed account.

**Evidence** [purchase_invoice.py L729–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L729-L763) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [utils.py L1292–1300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1300) `_get_company_default`; [accounts_controller.py L1510–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1510-L1511) `AccountsController.set_missing_item_details`

---

<a id="e-acc-pinv-je-215"></a>

### E-ACC-PINV-JE-215 · Asset account fallback

`defaulting` · trigger `validate, called-by:set_missing_item_details` · applies to Purchase Invoice · confidence high

When no asset clearing account was selected, resolve the category account for item and company. Use capital work in progress when the category enables it and fixed asset otherwise. Assign the result as expense. The row category controls the work-in-progress switch. For a fixed-asset master the lookup itself uses the item's category and filters Asset Category Account by that category and company.

**Conditions**

- When no asset clearing account was selected, resolve the category account for item and company.
- Use capital work in progress when the category enables it and fixed asset otherwise.

**Steps**

1. When no asset clearing account was selected, resolve the category account for item and company.
2. Use capital work in progress when the category enables it and fixed asset otherwise.
3. Assign the result as expense.

**Refused when**

- Unresolved category account requires company asset account configuration on the linked category.

**Evidence** [purchase_invoice.py L729–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L729-L730) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L765–782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L765-L782) `PurchaseInvoice.set_expense_account`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `is_cwip_accounting_enabled`; [asset_category.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L204-L225) `get_asset_category_account`; [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L765–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L765-L784) `PurchaseInvoice.set_expense_account`; [accounts_controller.py L1510–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1510-L1511) `AccountsController.set_missing_item_details`

---

<a id="e-acc-pinv-je-216"></a>

### E-ACC-PINV-JE-216 · Expense eligibility

`validation` · trigger `validate, called-by:set_missing_item_details` · applies to Purchase Invoice · confidence high

In the remaining expense selection branch require a populated account during validation. For every expense check company ownership, leaf status and nonparty classification.

**Conditions**

- In the remaining expense selection branch require a populated account during validation.
- For every expense check company ownership, leaf status and nonparty classification.

**Refused when**

- Missing expense requires selecting one for the item.
- Foreign expense accounts must belong to the invoice company.
- Group accounts require a posting leaf.
- Receivable and Payable accounts require a nonparty replacement.

**Evidence** [purchase_invoice.py L783–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L783-L784) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L786–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L786-L789) `PurchaseInvoice.validate_expense_account`; [accounts_controller.py L4000–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4027) `<module>`; [purchase_invoice.py L327–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L329) `PurchaseInvoice.validate`; [accounts_controller.py L4000–4028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4028) `validate_account_head`; [accounts_controller.py L1510–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1510-L1511) `AccountsController.set_missing_item_details`

---

<a id="e-acc-pinv-je-217"></a>

### E-ACC-PINV-JE-217 · Expense counterpart list

`defaulting` · trigger `validate, called-by:_repost_invoices` · applies to Purchase Invoice · confidence high

Join nonblank unique expenses in first occurrence order with commas and no spaces. The force setter also persists this recomputed value directly. The optional force argument does not alter collection.

**Conditions**

- Join nonblank unique expenses in first occurrence order with commas and no spaces.

**Steps**

1. Join nonblank unique expenses in first occurrence order with commas and no spaces.
2. The force setter also persists this recomputed value directly.
3. The optional force argument does not alter collection.

**Edge cases**

- Reposting the ledger of an invoice stores this list again before rebuilding the entries.

**Evidence** [purchase_invoice.py L791–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L791-L797) `PurchaseInvoice.set_against_expense_account`; [purchase_invoice.py L799–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L799-L801) `PurchaseInvoice.force_set_against_expense_account`; [purchase_invoice.py L328–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L328-L330) `PurchaseInvoice.validate`; [purchase_invoice.py L791–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L791-L801) `PurchaseInvoice.set_against_expense_account`; [repost_accounting_ledger.py L408–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L408-L413) `_repost_invoices`

---

<a id="e-acc-pinv-je-218"></a>

### E-ACC-PINV-JE-218 · Require orders

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On nonreturns when order requirement is Yes, require an order for every item unless internal transfer or supplier exemption applies.

**Conditions**

- On nonreturns when order requirement is Yes, require an order for every item unless internal transfer or supplier exemption applies.

**Settings**

- Buying Settings `po_required` enables this rule unless Supplier `allow_purchase_invoice_creation_without_purchase_order` applies.

**Refused when**

- A missing order identifies the item and explains how to disable the requirement.

**Evidence** [purchase_invoice.py L306–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L306-L309) `PurchaseInvoice.validate`; [purchase_invoice.py L803–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L803-L822) `PurchaseInvoice.po_required`

**Tests cited** `TestPurchaseInvoice.test_create_purchase_invoice_without_mandatory`

---

<a id="e-acc-pinv-je-219"></a>

### E-ACC-PINV-JE-219 · Require receipts

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On nonreturns when receipt requirement is Yes and stock update disabled, require receipt links for stock and asset items except exempt suppliers. Other items pass. Stock status comes from the Item master. Asset codes come from invoice rows flagged as fixed assets. Neither test exempts an internal supplier by itself.

**Conditions**

- On nonreturns when receipt requirement is Yes and stock update disabled, require receipt links for stock and asset items except exempt suppliers.

**Settings**

- Buying Settings `pr_required` enables this rule unless Supplier `allow_purchase_invoice_creation_without_purchase_receipt` applies.

**Refused when**

- A missing receipt identifies the item and the setting to relax.

**Evidence** [purchase_invoice.py L306–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L306-L309) `PurchaseInvoice.validate`; [purchase_invoice.py L824–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L824-L844) `PurchaseInvoice.pr_required`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [buying_controller.py L772–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L772-L776) `BuyingController.get_asset_items`

**Tests cited** `TestPurchaseInvoice.test_purchase_receipt_not_required_when_invoice_updates_stock`, `TestPurchaseInvoice.test_create_purchase_invoice_without_mandatory`

---

<a id="e-acc-pinv-je-220"></a>

### E-ACC-PINV-JE-220 · Write-off ledger

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Require an account for any nonzero write-off. Check any selected account even for zero amount. The selected account must exist, belong to this company and be a nongroup Profit and Loss account.

**Conditions**

- Require an account for any nonzero write-off.

**Refused when**

- A nonzero write-off without account requires one.
- A nonexistent, group, foreign or non-profit-and-loss account requires a valid company expense or income leaf.

**Evidence** [purchase_invoice.py L846–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L846-L858) `PurchaseInvoice.validate_write_off_account`; [purchase_invoice.py L330–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L330-L330) `PurchaseInvoice.validate`

---

<a id="e-acc-pinv-je-221"></a>

### E-ACC-PINV-JE-221 · Write-off center

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

An omitted write-off cost center passes. When supplied it must exist, belong to the invoice company and be a leaf.

**Conditions**

- When supplied it must exist, belong to the invoice company and be a leaf.

**Refused when**

- An unknown, group or foreign center requires a valid write-off cost center.

**Evidence** [purchase_invoice.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L860-L869) `PurchaseInvoice.validate_write_off_cost_center`; [purchase_invoice.py L330–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L330-L332) `PurchaseInvoice.validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-222"></a>

### E-ACC-PINV-JE-222 · Write-off magnitude

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Use rounded total when truthy, otherwise grand total. Round both amounts at grand total precision and compare absolute values so returns follow the same limit.

**Conditions**

- Use rounded total when truthy, otherwise grand total.

**Refused when**

- An excessive magnitude reports the formatted invoice currency ceiling.

**Edge cases**

- Negative write-offs and negative invoice totals use the same magnitude comparison.

**Formula**

Absolute rounded `write_off_amount` ≤ absolute rounded chosen total.

**Evidence** [purchase_invoice.py L871–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L871-L881) `PurchaseInvoice.validate_write_off_amount`; [purchase_invoice.py L332–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L332-L333) `PurchaseInvoice.validate`

---

<a id="e-acc-pinv-je-223"></a>

### E-ACC-PINV-JE-223 · Submitted sources

`validation` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Check every linked order and receipt independently by name for submitted status. Missing links are skipped.

**Conditions**

- Missing links are skipped.

**Refused when**

- A missing or unsubmitted order requires a submitted purchase order.
- A missing or unsubmitted receipt requires a submitted purchase receipt.

**Evidence** [purchase_invoice.py L883–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L883-L897) `PurchaseInvoice.check_prev_docstatus`; [purchase_invoice.py L985–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L985-L985) `PurchaseInvoice.on_submit`

---

<a id="e-acc-pinv-je-224"></a>

### E-ACC-PINV-JE-224 · Order receipt tracking

`state` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

For stock updates augment order received quantity and percentage tracking by order detail using stock-updating invoices plus receipt items. Use target conversion factor and ordered quantity for receipt overflow processing.

**Conditions**

- The invoice updates stock.

**Steps**

1. For stock updates augment order received quantity and percentage tracking by order detail using stock-updating invoices plus receipt items.
2. Use target conversion factor and ordered quantity for receipt overflow processing.

**Formula**

Each source contributes `received_qty` × `conversion_factor` before target conversion.

**Evidence** [purchase_invoice.py L899–920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L899-L920) `PurchaseInvoice.update_status_updater_args`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_received_qty`

---

<a id="e-acc-pinv-je-225"></a>

### E-ACC-PINV-JE-225 · Request receipt tracking

`state` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

With stock update combine stock-updating invoice and receipt rows by material request item. Update received quantity and parent percentage against stock quantity without overflow validation. Round the accumulated source to target precision for editable purchase stock quantities or mandatory whole stock units.

**Conditions**

- The invoice updates stock.
- With stock update combine stock-updating invoice and receipt rows by material request item.
- Update received quantity and parent percentage against stock quantity without overflow validation.

**Steps**

1. With stock update combine stock-updating invoice and receipt rows by material request item.
2. Update received quantity and parent percentage against stock quantity without overflow validation.
3. Round the accumulated source to target precision for editable purchase stock quantities or mandatory whole stock units.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` or UOM `must_be_whole_number` requests target rounding.

**Formula**

Each contribution = qty × `conversion_factor`.

**Evidence** [purchase_invoice.py L899–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L899-L900) `PurchaseInvoice.update_status_updater_args`; [purchase_invoice.py L921–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L921-L939) `PurchaseInvoice.update_status_updater_args`; [buying_controller.py L2290–2301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2290-L2301) `<module>`

**Tests cited** `TestPurchaseInvoice.test_update_received_qty_in_material_request`, `TestPurchaseInvoice.test_material_request_received_qty_with_mixed_receipts`

---

<a id="e-acc-pinv-je-226"></a>

### E-ACC-PINV-JE-226 · Returned order quantities

`state` · trigger `on_submit,on_cancel` · applies to Purchase Invoice · confidence high

With stock update and return enabled configure returned quantity from stock-updating return invoices and purchase return receipts by order line with target conversion factor and receipt overflow classification.

**Conditions**

- The invoice updates stock.
- With stock update and return enabled configure returned quantity from stock-updating return invoices and purchase return receipts by order line with target conversion factor and receipt overflow classification.

**Formula**

Each source contributes −qty × `conversion_factor`.

**Evidence** [purchase_invoice.py L899–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L899-L900) `PurchaseInvoice.update_status_updater_args`; [purchase_invoice.py L940–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L940-L958) `PurchaseInvoice.update_status_updater_args`

**Tests cited** `TestPurchaseInvoice.test_update_stock_and_purchase_return`

---

<a id="e-acc-pinv-je-227"></a>

### E-ACC-PINV-JE-227 · Duplicate stock receipt

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

An invoice that updates stock may not have a purchase receipt on any item. Buying validation checks this first, and the invoice checks it again after status assignment, which also catches receipt links that the fixed asset expense step has just filled. Without stock update linked receipts are allowed.

**Conditions**

- Without stock update this restriction is inactive.

**Refused when**

- Any linked receipt identifies both documents and requires disabling stock update.

**Evidence** [purchase_invoice.py L960–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L960-L969) `PurchaseInvoice.validate_purchase_receipt_if_update_stock`; [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L346–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L346-L347) `PurchaseInvoice.validate`; [purchase_invoice.py L729–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L729-L744) `PurchaseInvoice.set_expense_account`; [buying_controller.py L78–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L78-L81) `BuyingController.validate`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-228"></a>

### E-ACC-PINV-JE-228 · Approve and update billing

`automation` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Run parent and withholding submission then verify source status. For returns without order billing clear the original updater before adding stock trackers. Update previous documents then check approval by voucher type, company and base grand total. Only for nonreturns update referenced journals and zero-value receipt and order billing. Then refresh receipt billing. Nonreturn parent processing creates eligible draft assets and maintains last purchase rates under [E-ACC-PINV-JE-755](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-755) through [E-ACC-PINV-JE-759](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-759).

**Conditions**

- For returns without order billing clear the original updater before adding stock trackers.
- Only for nonreturns update referenced journals and zero-value receipt and order billing.

**Steps**

1. Run parent and withholding submission then verify source status.
2. For returns without order billing clear the original updater before adding stock trackers.
3. Update previous documents then check approval by voucher type, company and base grand total.
4. Only for nonreturns update referenced journals and zero-value receipt and order billing.
5. Then refresh receipt billing.

**Refused when**

- Failure of the delegated authority check prevents submission at that value.

**Edge cases**

- The journal reference update, the zero-value billing update, the intercompany link, common party accounting and the order quantity update are each described in their own rules ([E-ACC-PINV-JE-794](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-794) to [E-ACC-PINV-JE-798](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-798)).

**Porting notes**

- Previous status writes occur before authorization. They depend on transactional rollback when authorization fails.

**Evidence** [purchase_invoice.py L981–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L1003) `PurchaseInvoice.on_submit`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`

---

<a id="e-acc-pinv-je-229"></a>

### E-ACC-PINV-JE-229 · Stock and project sequence

`automation` · trigger `on_submit` · applies to Purchase Invoice · confidence high

With stock update prepare return bundles then old serial and batch field bundles before updating stock. For legacy subcontracting also set order consumption. Post accounting next and repost future stock and accounting only for stock updates. In per-transaction mode refresh costs for distinct nonblank item projects. Update intercompany link, process common party accounting and refresh original status for linked returns.

**Conditions**

- With stock update prepare return bundles then old serial and batch field bundles before updating stock.
- Post accounting next and repost future stock and accounting only for stock updates.

**Steps**

1. With stock update prepare return bundles then old serial and batch field bundles before updating stock.
2. For legacy subcontracting also set order consumption.
3. Post accounting next and repost future stock and accounting only for stock updates.
4. In per-transaction mode refresh costs for distinct nonblank item projects.
5. Update intercompany link, process common party accounting and refresh original status for linked returns.

**Settings**

- Buying Settings `project_update_frequency` equal to Each Transaction triggers project refresh.

**Evidence** [purchase_invoice.py L1005–1029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1005-L1029) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2156–2157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2156-L2157) `PurchaseInvoice.update_project`

**Tests cited** `TestPurchaseInvoice.test_total_purchase_cost_for_project`, `TestPurchaseInvoice.test_auto_batch`, `TestPurchaseInvoice.test_update_stock_and_purchase_return`, `TestPurchaseInvoice.test_purchase_invoice_return_common_party_je_has_no_negative_amounts`, `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`

---

<a id="e-acc-pinv-je-230"></a>

### E-ACC-PINV-JE-230 · Invoice repost

`automation` · trigger `on_update_after_submit` · applies to Purchase Invoice · confidence high

Monitor cash or bank, write-off and unrealized accounts and opening flag, plus item expenses and tax heads. Only on detected change recheck write-off account and center and expenses, validate voucher and deferred accounting eligibility and repost. Compare the saved and current header and children also on accounting dimensions, cost center and project. Compare old children by position, so appended rows alone escape detection and a shorter table risks an invalid index. When eligible create, insert and submit a Repost Accounting Ledger for this company with this voucher type and number, ignoring permissions. Require Purchase Invoice among the distinct allowed repost types. Look for submitted items of this invoice with deferred expense enabled.

**Conditions**

- Only on detected change recheck write-off account and center and expenses, validate voucher and deferred accounting eligibility and repost.

**Steps**

1. Monitor cash or bank, write-off and unrealized accounts and opening flag, plus item expenses and tax heads.
2. Only on detected change recheck write-off account and center and expenses, validate voucher and deferred accounting eligibility and repost.

**Refused when**

- A disallowed invoice type requires enabling repost in Accounts Settings.
- An invoice with submitted deferred expense items cannot be reposted.

**Evidence** [purchase_invoice.py L971–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L971-L976) `PurchaseInvoice.validate_for_repost`; [purchase_invoice.py L1031–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1031-L1042) `PurchaseInvoice.on_update_after_submit`; [accounts_controller.py L3596–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3622) `AccountsController.check_if_fields_updated`; [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L470–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L470-L497) `validate_docs_for_deferred_accounting`; [repost_accounting_ledger.py L500–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L500-L515) `validate_docs_for_voucher_types`

**Tests cited** `TestPurchaseInvoice.test_repost_accounting_entries`

---

<a id="e-acc-pinv-je-231"></a>

### E-ACC-PINV-JE-231 · Subscription refresh

`integration` · trigger `called-by:trigger_invoice_update_for_subscriptions` · applies to Purchase Invoice · confidence high

The invoice forwards its populated `subscription` to the subscription status refresher and does nothing without one. Payment Entry calls this method for each referenced invoice that has a subscription. The refresher recomputes the status of the Subscription and saves it without permission checks.

**Conditions**

- Without a subscription this method has no effect.

**Evidence** [purchase_invoice.py L1044–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1044-L1046) `PurchaseInvoice.refresh_subscription_status`; [payment_entry.py L608–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L608-L616) `PaymentEntry.trigger_invoice_update_for_subscriptions`; [utils.py L2953–2956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2953-L2956) `refresh_subscription_status`

---

<a id="e-acc-pinv-je-232"></a>

### E-ACC-PINV-JE-232 · Invoice dispatch

`posting` · trigger `on_submit, on_cancel, called-by:_repost_invoices` · applies to Purchase Invoice · confidence high

Disable automatic outstanding updates for a paid invoice or any write-off account. On submission retire provisional rows, take supplied rows or build them when empty, and only with rows post without merging, forwarding repost mode, then create the exchange journal. Cancellation skips exchange journal cancellation during repost. In either mode dispatch invoice cancellation only if any ledger row exists for the voucher type and number, including cancelled rows. Reverse by voucher before retiring provisions. At the end of dispatch, only with automatic updates disabled, recalculate supplier outstanding for the linked original on returns or this invoice otherwise.

**Conditions**

- Paid status is interpreted numerically. A write-off ledger suffices regardless of amount.
- Submission needs a nonempty map to post.
- The cancellation dispatcher checks ledger existence even during repost.
- A linked return changes the manual outstanding target.

**Edge cases**

- Repost Accounting Ledger reaches the same method again after setting the invoice back to submitted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Invoice map | Invoice map | Mapped values | Reverse voucher rows on cancellation |

**Evidence** [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L2127–2127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2127-L2127) `PurchaseInvoice.on_cancel`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [repost_accounting_ledger.py L408–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L408-L413) `_repost_invoices`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_without_perpetual_inventory`, `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestPurchaseInvoice.test_gain_loss_with_advance_entry`, `TestPurchaseInvoice.test_purchase_invoice_cancellation_post_account_freezing_date`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-233"></a>

### E-ACC-PINV-JE-233 · Retire provisional rows

`state` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice · confidence high

Collect distinct linked receipts and their invoice item names. If any, mark receipt general ledger rows cancelled where voucher is in the receipt set and detail is in the invoice row set. No account restriction is used.

**Conditions**

- If any, mark receipt general ledger rows cancelled where voucher is in the receipt set and detail is in the invoice row set.

**Steps**

1. Collect distinct linked receipts and their invoice item names.
2. If any, mark receipt general ledger rows cancelled where voucher is in the receipt set and detail is in the invoice row set.
3. No account restriction is used.

**Evidence** [purchase_invoice.py L1069–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1069-L1089) `PurchaseInvoice.cancel_provisional_entries`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-234"></a>

### E-ACC-PINV-JE-234 · Explicit outstanding

`state` · trigger `called-by:make_gl_entries` · applies to Purchase Invoice · confidence high

Only with automatic outstanding disabled for payment or write-off account request supplier outstanding recalculation on `credit_to`. Use the original invoice for a linked return and this invoice otherwise. Skip missing voucher or supplier. Filter payment balances by invoice, supplier and payable if supplied. With a result round the first outstanding in account currency to target outstanding precision and update the document and database. Leave schedule synchronization off, pass the previous amount to linked dunning processing, persist status and notify. Without a result leave the target unchanged.

**Conditions**

- Only with automatic outstanding disabled for payment or write-off account request supplier outstanding recalculation on `credit_to`.
- Use the original invoice for a linked return and this invoice otherwise.

**Steps**

1. Only with automatic outstanding disabled for payment or write-off account request supplier outstanding recalculation on `credit_to`.
2. Use the original invoice for a linked return and this invoice otherwise.

**Evidence** [purchase_invoice.py L1048–1049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1049) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [utils.py L2319–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2374) `update_voucher_outstanding`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_for_is_paid_and_update_stock_gl_entry_with_perpetual_inventory`, `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`, `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-235"></a>

### E-ACC-PINV-JE-235 · Ledger assembly

`automation` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Resolve stock clearing only for perpetual inventory and reset negative expense to zero. Build supplier, item, precision, tax, internal and withholding rows in sequence. Run regional extension then merge similar rows. Append payment, write-off and rounding rows. Set invoice currency and conversion rate or unity on all existing rows before optional purchase expense entries. The final stock expense pair follows [E-ACC-PINV-JE-753](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-753) and therefore misses the earlier transaction currency stamping.

**Conditions**

- Resolve stock clearing only for perpetual inventory and reset negative expense to zero.
- Set invoice currency and conversion rate or unity on all existing rows before optional purchase expense entries.

**Steps**

1. Resolve stock clearing only for perpetual inventory and reset negative expense to zero.
2. Build supplier, item, precision, tax, internal and withholding rows in sequence.
3. Run regional extension then merge similar rows.
4. Append payment, write-off and rounding rows.
5. Set invoice currency and conversion rate or unity on all existing rows before optional purchase expense entries.

**Evidence** [purchase_invoice.py L1103–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1103-L1131) `PurchaseInvoice.get_gl_entries`; [accounts_controller.py L3627–3630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3627-L3630) `AccountsController.set_transaction_currency_and_rate_in_gl_map`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_without_perpetual_inventory`, `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestPurchaseInvoice.test_multi_currency_gle`, `TestPurchaseInvoice.test_trx_currency_debit_credit_for_high_precision`

---

<a id="e-acc-pinv-je-236"></a>

### E-ACC-PINV-JE-236 · Work in progress detection

`defaulting` · trigger `called-by:check_asset_cwip_enabled` · applies to Purchase Invoice · confidence high

Inspect coded fixed assets only. Return one at the first cached item category enabling work in progress and zero if none qualifies.

**Conditions**

- Inspect coded fixed assets only.
- Return one at the first cached item category enabling work in progress and zero if none qualifies.

**Steps**

1. Inspect coded fixed assets only.
2. Return one at the first cached item category enabling work in progress and zero if none qualifies.

**Evidence** [purchase_invoice.py L1133–1140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1133-L1140) `PurchaseInvoice.check_asset_cwip_enabled`

---

<a id="e-acc-pinv-je-237"></a>

### E-ACC-PINV-JE-237 · Payable basis

`calculation` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Choose rounded total only if both adjustment and rounded total are truthy. Make this choice independently in base currency and round the result to base grand total precision. Skip the supplier row for zero transaction total or internal transfer.

**Conditions**

- Choose rounded total only if both adjustment and rounded total are truthy.
- Skip the supplier row for zero transaction total or internal transfer.

**Steps**

1. Choose rounded total only if both adjustment and rounded total are truthy.
2. Make this choice independently in base currency and round the result to base grand total precision.
3. Skip the supplier row for zero transaction total or internal transfer.

**Edge cases**

- A rounded total without an adjustment is insufficient to select it.

**Formula**

Base credit = round(selected base total, `base_grand_total` precision).

**Evidence** [purchase_invoice.py L1142–1156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1142-L1156) `PurchaseInvoice.make_supplier_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_multi_currency_gle`, `TestPurchaseInvoice.test_rounding_adjustment_in_foreign_currency`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-238"></a>

### E-ACC-PINV-JE-238 · Supplier liability

`posting` · trigger `called-by:add_supplier_gl_entry` · applies to Purchase Invoice · confidence high

Append a supplier row on `credit_to` with party and due date. The ledger credit is always the base total. The account-currency credit is that base total for a company-currency payable and the invoice total otherwise, and the transaction credit is the invoice total. The counterpart is the supplied account or the expense account list. The row is set against this invoice, except that a return with `return_against` and without `update_outstanding_for_self` is set against the original. Carry header project and cost center, remarks when supplied, and the merge exclusion flag.

**Conditions**

- The caller supplies the base and invoice totals.
- A linked return keeps its own reference only when `update_outstanding_for_self` is set.

**Steps**

1. Choose the against voucher.
2. Build the row with base, account and transaction amounts.
3. Append it through the common ledger row constructor.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Counterpart supplied separately | Supplier payable | Base and transaction totals with signed returns | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1158–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1158-L1187) `PurchaseInvoice.add_supplier_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_return_purchase_invoice_with_perpetual_inventory`, `TestPurchaseInvoice.test_multi_currency_gle`, `TestPurchaseInvoice.test_debit_note`, `TestPurchaseInvoice.test_purchase_gl_with_tax_withholding_tax`, `TestPurchaseInvoice.test_trx_currency_debit_credit_for_high_precision`

---

<a id="e-acc-pinv-je-239"></a>

### E-ACC-PINV-JE-239 · Item posting inputs

`defaulting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Before looping over items, collect the posting inputs. For stock updates under perpetual accounting load the inventory account map, which holds item-wise accounts when the company enables item-wise inventory accounts and warehouse accounts otherwise. Collect landed cost charges under [E-ACC-PINV-JE-729](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-729) only when some item carries a landed cost and submitted vouchers link this invoice, grouped by item code, receipt detail, expense account and accounting dimensions. For stock updates read the active stock ledger rows of this invoice and keep only the first value difference for each detail and warehouse. Collect the account heads of valuation and combined taxes with a nonzero discounted base amount, fetch the linked receipt exchange and net rates, load provisional accounts only when the company enables them, and read the invoice-rate costing switch.

**Conditions**

- Inventory mapping requires stock update and perpetual accounting.
- Landed costs require a nonzero item charge and submitted voucher links.
- Stock differences require stock update.
- Provision lookup requires the company setting.

**Settings**

- Company `enable_provisional_accounting_for_non_stock_items` activates provision lookup.
- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` controls incoming adjustment.
- Company `enable_item_wise_inventory_account`, the provision switch and the buying switch all default off.

**Edge cases**

- Multiple stock differences for one detail and warehouse are not summed.

**Porting notes**

- No order is specified for stock differences. Multiple movements for a detail and warehouse make the chosen first value sensitive to database order.

**Evidence** [purchase_invoice.py L1189–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1189-L1233) `PurchaseInvoice.make_item_gl_entries`; [stock_controller.py L302–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L302-L315) `StockController.get_item_wise_inventory_account_map`; [stock_controller.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L370-L374) `StockController.get_inventory_account_map`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [stock_controller.py L1627–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1627-L1704) `StockController.has_landed_cost_amount`; [company.json L1015–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1015-L1020) `<module>`; [company.json L796–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L796-L800) `<module>`; [buying_settings.json L176–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L176-L181) `<module>`; [purchase_invoice.py L2358–2392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2358-L2392) `get_purchase_document_details`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`, `TestPurchaseInvoice.test_adjust_incoming_rate`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-240"></a>

### E-ACC-PINV-JE-240 · Item posting gate

`state` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

Enter main posting for nonzero base net or for stock update with valuation rate or nonzero destination stock value. Use stock adjustment only with both stock update and perpetual inventory and a stock or fixed asset item. Obtain expense currency and adjusted warehouse amount first.

**Conditions**

- Enter main posting for nonzero base net or for stock update with valuation rate or nonzero destination stock value.
- Use stock adjustment only with both stock update and perpetual inventory and a stock or fixed asset item.

**Steps**

1. Enter main posting for nonzero base net or for stock update with valuation rate or nonzero destination stock value.
2. Use stock adjustment only with both stock update and perpetual inventory and a stock or fixed asset item.
3. Obtain expense currency and adjusted warehouse amount first.

**Evidence** [purchase_invoice.py L1234–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1234-L1251) `PurchaseInvoice.make_item_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`, `TestPurchaseInvoice.test_purchase_invoice_update_stock_gl_entry_with_perpetual_inventory`, `TestPurchaseInvoice.test_stock_updating_invoice_rejects_every_unit_of_a_row`, `TestPurchaseInvoice.test_return_of_an_unvalued_fully_rejected_invoice`

---

<a id="e-acc-pinv-je-241"></a>

### E-ACC-PINV-JE-241 · Warehouse transfer

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For a perpetual stock update on stock or fixed assets with a source warehouse debit destination by adjusted amount and process rejects. Use transit value when available. Otherwise take base net or, for internal supplier with valuation rate, valuation rate times stock quantity, then add returned rejected value. Record source as negative debit at base net precision. Both rows carry unnegated item net as transaction debit, item center and item project before header.

**Conditions**

- The item enters the stock branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- For a perpetual stock update on stock or fixed assets with a source warehouse debit destination by adjusted amount and process rejects.
- Use transit value when available.
- Otherwise take base net or, for internal supplier with valuation rate, valuation rate times stock quantity, then add returned rejected value.
- Record source as negative debit at base net precision.
- Both rows carry unnegated item net as transaction debit, item center and item project before header.

**Steps**

1. For a perpetual stock update on stock or fixed assets with a source warehouse debit destination by adjusted amount and process rejects.
2. Use transit value when available.
3. Otherwise take base net or, for internal supplier with valuation rate, valuation rate times stock quantity, then add returned rejected value.
4. Record source as negative debit at base net precision.
5. Both rows carry unnegated item net as transaction debit, item center and item project before header.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Destination inventory | Source via negative debit | Adjusted destination and rounded transit or fallback | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1242–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1301) `PurchaseInvoice.make_item_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`, `TestPurchaseInvoice.test_internal_transfer_invoice_with_every_unit_rejected`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_in_another_uom`

---

<a id="e-acc-pinv-je-242"></a>

### E-ACC-PINV-JE-242 · Warehouse expense

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

In the warehouse branch with source, additionally debit expense against supplier for noninternal movements at rounded base net, transaction net and row project. Without source process rejected warehouse first, then for noninternal movements debit expense for adjusted warehouse value with project falling back to header. Use item cost center. Internal transfers skip these expense debits.

**Conditions**

- The item enters the stock branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- In the warehouse branch with source, additionally debit expense against supplier for noninternal movements at rounded base net, transaction net and row project.
- Without source process rejected warehouse first, then for noninternal movements debit expense for adjusted warehouse value with project falling back to header.
- Internal transfers skip these expense debits.

**Steps**

1. In the warehouse branch with source, additionally debit expense against supplier for noninternal movements at rounded base net, transaction net and row project.
2. Without source process rejected warehouse first, then for noninternal movements debit expense for adjusted warehouse value with project falling back to header.
3. Use item cost center.
4. Internal transfers skip these expense debits.

**Formula**

Without source transaction debit = round(`warehouse_debit_amount` / `conversion_rate`, `net_amount` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item expense | Supplier separately | Warehouse debit without source, base net with source | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1253–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1253-L1254) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1303–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1303-L1344) `PurchaseInvoice.make_item_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_update_stock_gl_entry_with_perpetual_inventory`, `TestPurchaseInvoice.test_stock_updating_invoice_bills_the_rejected_quantity`

---

<a id="e-acc-pinv-je-243"></a>

### E-ACC-PINV-JE-243 · Landed charges

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For perpetual stock-updating stock or assets look up landed costs by item code and row name. Skip entries with neither base nor account amount. Credit charge expense against item expense, preferring charge dimensions over row and then header for project. Apply custom dimension overrides. Use charge amount for transaction credit when charge currency matches invoice.

**Conditions**

- The item enters the stock branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Skip entries with neither base nor account amount.
- Use charge amount for transaction credit when charge currency matches invoice.

**Steps**

1. For perpetual stock-updating stock or assets look up landed costs by item code and row name.
2. Skip entries with neither base nor account amount.
3. Credit charge expense against item expense, preferring charge dimensions over row and then header for project.
4. Apply custom dimension overrides.
5. Use charge amount for transaction credit when charge currency matches invoice.

**Formula**

Otherwise transaction credit = round(`base_amount` / `conversion_rate`, `net_amount` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item expense separately | Landed expense | Base and account amounts from charge | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1242–1246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1246) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1346–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1346-L1375) `PurchaseInvoice.make_item_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_return_with_lcv`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`

---

<a id="e-acc-pinv-je-244"></a>

### E-ACC-PINV-JE-244 · Subcontract consumption

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For perpetual stock-updating stock or assets with nonzero supplied material cost credit supplier warehouse inventory against item expense. Use item center and row project before header. Skip zero cost.

**Conditions**

- The item enters the stock branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- For perpetual stock-updating stock or assets with nonzero supplied material cost credit supplier warehouse inventory against item expense.
- Use item center and row project before header.
- Skip zero cost.

**Steps**

1. For perpetual stock-updating stock or assets with nonzero supplied material cost credit supplier warehouse inventory against item expense.
2. Use item center and row project before header.
3. Skip zero cost.

**Refused when**

- Missing supplier inventory ledger requires assigning the warehouse account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item expense separately | Supplier warehouse | Base `rm_supp_cost` and transaction `net_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1242–1246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1246) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1377–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1377-L1402) `PurchaseInvoice.make_item_gl_entries`

---

<a id="e-acc-pinv-je-245"></a>

### E-ACC-PINV-JE-245 · Other item expense

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For qualifying rows outside perpetual stock update of stock or assets, choose deferred expense only if enabled and not returning. Otherwise use item expense. Run provisional reversal when enabled before excluding internal transfers from supplier-facing expense. Debit net values without adding discounts back, with item cost center and row project before header.

**Conditions**

- The item enters the other expense branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- For qualifying rows outside perpetual stock update of stock or assets, choose deferred expense only if enabled and not returning.
- Otherwise use item expense.
- Run provisional reversal when enabled before excluding internal transfers from supplier-facing expense.
- Debit net values without adding discounts back, with item cost center and row project before header.

**Steps**

1. For qualifying rows outside perpetual stock update of stock or assets, choose deferred expense only if enabled and not returning.
2. Otherwise use item expense.
3. Run provisional reversal when enabled before excluding internal transfers from supplier-facing expense.
4. Debit net values without adding discounts back, with item cost center and row project before header.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense or deferred account | Supplier separately | `base_net_amount` and `net_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1234–1246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1234-L1246) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1404–1436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1436) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L2488–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2488-L2512) `AccountsController.get_amount_and_base_amount`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_without_perpetual_inventory`, `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory_against_pr`, `TestPurchaseInvoice.test_gl_entries_for_non_stock_items_with_perpetual_inventory`, `TestPurchaseInvoice.test_deferred_expense_via_journal_entry`, `TestPurchaseInvoice.test_trx_currency_debit_credit_for_high_precision`

---

<a id="e-acc-pinv-je-246"></a>

### E-ACC-PINV-JE-246 · Receipt rate difference

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

On the noninternal expense path, post an exchange difference when incoming adjustment is off, the row names a receipt, perpetual inventory is on, the receipt has a nonzero exchange rate that differs from the invoice rate, the row net rate equals the receipt row net rate and the item is a stock item. The amount is quantity times net rate, multiplied by the receipt rate less the invoice rate. Debit the expense account and credit the company exchange gain or loss account, both with counterpart supplier, item cost center and item project or header project. Both rows are given the expense account currency. The account-currency amount of each is the base amount in company currency, or otherwise the base amount divided by the invoice conversion rate and rounded to two places.

**Conditions**

- The item enters the other expense branch in [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Within ordinary noninternal expense posting require incoming adjustment disabled, linked receipt, perpetual inventory, stock item, nonzero differing receipt conversion rate and equal net rates.
- Debit expense and credit company exchange account with the signed difference.
- Pass expense currency to both rows and use item center and project with header project fallback.

**Steps**

1. Within ordinary noninternal expense posting require incoming adjustment disabled, linked receipt, perpetual inventory, stock item, nonzero differing receipt conversion rate and equal net rates.
2. Debit expense and credit company exchange account with the signed difference.
3. Pass expense currency to both rows and use item center and project with header project fallback.

**Settings**

- Company `exchange_gain_loss_account` supplies the credit.

**Refused when**

- An absent conversion rate prevents a foreign account posting.

**Edge cases**

- Equal conversion rates add no exchange posting.

**Formula**

Difference = qty × `net_rate` × (receipt `conversion_rate` − invoice `conversion_rate`). Foreign account amount = round(base / `conversion_rate`, 2).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense | Exchange gain or loss | Signed base difference | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1417–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1417-L1417) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1438–1479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1438-L1479) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1404–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1417) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L1744–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1744-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_with_exchange_rate_difference`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-247"></a>

### E-ACC-PINV-JE-247 · Valuation clearing

`posting` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

Independently for nonopening perpetual stock with item tax, receipt and eligible valuation heads check any receipt ledger row on those heads. Only when absent debit stock clearing against supplier at item tax precision and accumulate that rounded amount as negative expense. Use header cost center and item project before header. A fixed asset clearing lookup does not replace the posted account.

**Conditions**

- Independently for nonopening perpetual stock with item tax, receipt and eligible valuation heads check any receipt ledger row on those heads.
- Only when absent debit stock clearing against supplier at item tax precision and accumulate that rounded amount as negative expense.
- Use header cost center and item project before header.

**Steps**

1. Independently for nonopening perpetual stock with item tax, receipt and eligible valuation heads check any receipt ledger row on those heads.
2. Only when absent debit stock clearing against supplier at item tax precision and accumulate that rounded amount as negative expense.
3. Use header cost center and item project before header.
4. A fixed asset clearing lookup does not replace the posted account.

**Edge cases**

- The receipt ledger lookup does not filter cancelled rows, so a cancelled entry on those heads also suppresses the clearing debit.

**Formula**

Transaction debit = round(`item_tax_amount` / `conversion_rate`, item tax precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock clearing | Valuation tax offset separately | Rounded item tax | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1213–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1213-L1218) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1481–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1481-L1522) `PurchaseInvoice.make_item_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory_against_pr`, `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-248"></a>

### E-ACC-PINV-JE-248 · Asset landed cost

`calculation` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

For fixed assets with landed cost update both net and gross purchase amounts on assets matching invoice, item code and either this row name or empty invoice item. Skip all other assets.

**Conditions**

- For fixed assets with landed cost update both net and gross purchase amounts on assets matching invoice, item code and either this row name or empty invoice item.
- Skip all other assets.

**Steps**

1. For fixed assets with landed cost update both net and gross purchase amounts on assets matching invoice, item code and either this row name or empty invoice item.
2. Skip all other assets.

**Formula**

Purchase value = `valuation_rate` × (`conversion_factor` or one) × `asset_quantity`.

**Evidence** [purchase_invoice.py L1524–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1524-L1525) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1606–1627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1606-L1627) `PurchaseInvoice.update_net_purchase_amount_for_linked_assets`

---

<a id="e-acc-pinv-je-249"></a>

### E-ACC-PINV-JE-249 · Provisional evidence

`defaulting` · trigger `called-by:get_provisional_accounts` · applies to Purchase Invoice · confidence high

Initialize order reversals before checking for direct receipt links. For each linked receipt item retain quantity, rate, base rate and provisional expense account or company fallback. Flag only names appearing as detail on uncancelled ledger rows of linked receipts in the collected account set.

**Conditions**

- Initialize order reversals before checking for direct receipt links.
- For each linked receipt item retain quantity, rate, base rate and provisional expense account or company fallback.
- Flag only names appearing as detail on uncancelled ledger rows of linked receipts in the collected account set.

**Steps**

1. Initialize order reversals before checking for direct receipt links.
2. For each linked receipt item retain quantity, rate, base rate and provisional expense account or company fallback.
3. Flag only names appearing as detail on uncancelled ledger rows of linked receipts in the collected account set.

**Settings**

- Company `default_provisional_account` fills absent receipt accounts.

**Edge cases**

- The company default provisional account is required whenever any row links a receipt, even if every receipt row carries its own account.

**Evidence** [purchase_invoice.py L1527–1571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1527-L1571) `PurchaseInvoice.get_provisional_accounts`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`

---

<a id="e-acc-pinv-je-250"></a>

### E-ACC-PINV-JE-250 · Direct provision reversal

`posting` · trigger `called-by:make_provisional_gl_entry` · applies to Purchase Invoice · confidence high

For a linked receipt reverse only a detail flagged with a provisional entry. Use invoice date and detail, center and project. Negate provisional credit and receipt expense debit, reading expense currency from the invoice item before resolving receipt expense. Never try order allocation for a direct receipt. The append helper omits the currency argument from the map, so the selected accounts determine their currencies. Use header project when item project is empty. Negative value restores provisional credit and expense debit. 

**Conditions**

- Provision lookup and expense reversal are enabled as described in [E-ACC-PINV-JE-239](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-239) and [E-ACC-PINV-JE-245](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-245).
- For a linked receipt reverse only a detail flagged with a provisional entry.
- Negate provisional credit and receipt expense debit, reading expense currency from the invoice item before resolving receipt expense.

**Steps**

1. For a linked receipt reverse only a detail flagged with a provisional entry.
2. Use invoice date and detail, center and project.
3. Negate provisional credit and receipt expense debit, reading expense currency from the invoice item before resolving receipt expense.
4. Never try order allocation for a direct receipt.

**Porting notes**

- The expense account is replaced after resolving its currency. A port must distinguish the invoice currency lookup from the receipt account identity.

**Formula**

Value = minimum of item and receipt qty × receipt rate × receipt `conversion_rate`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Provisional for positive value, receipt expense for negative | Receipt expense for positive value, provisional for negative | Absolute signed receipt valuation in company currency | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1573–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1573-L1592) `PurchaseInvoice.make_provisional_gl_entry`; [purchase_receipt.py L2169–2215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2169-L2215) `post_provisional_gl_entry`; [purchase_invoice.py L1404–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1417) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1222–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1222-L1232) `PurchaseInvoice.make_item_gl_entries`; [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [accounts_controller.py L1717–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1717) `AccountsController.get_gl_dict`; [accounts_controller.py L1742–1745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1742-L1745) `AccountsController.get_gl_dict`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`, `TestPurchaseInvoice.test_provisional_accounting_entry_for_over_billing`, `TestPurchaseInvoice.test_provisional_accounting_entry_for_partial_billing`, `TestPurchaseInvoice.test_provisional_accounting_entry_multi_currency`

---

<a id="e-acc-pinv-je-251"></a>

### E-ACC-PINV-JE-251 · Indirect provision reversal

`posting` · trigger `called-by:make_provisional_gl_entry` · applies to Purchase Invoice · confidence high

For a row with an order detail and no direct receipt, reverse the provision on the receipt rows of that order line. A nonnegative quantity consumes the rows forward and a negative quantity releases them in reverse order, giving negative slices. Consumption is scaled by posted open value over replayed open value. A release is scaled by posted reversal over replayed reversal, except that a return linked to an original invoice row with nonzero quantity uses that row's reversed amount times the returned fraction, capped at one, over the negated released value. Each ratio is zero when either operand rounds to nonpositive at nine places and is otherwise rounded to nine places. Slices whose product with the ratio rounds to zero at nine places are dropped; the surviving unrounded signed quantity is multiplied by receipt rate and receipt conversion rate. The negative of that value is posted as provisional account credit and receipt expense debit, so a positive value debits the provision and credits expense and a release restores the provision. Rows use invoice date, invoice row, item cost center and item project, and read the expense account from the receipt row.

**Conditions**

- Provision lookup and expense reversal are enabled as described in [E-ACC-PINV-JE-239](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-239) and [E-ACC-PINV-JE-245](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-245).
- The invoice item has an order detail without receipt detail, no direct receipt, and a matching receipt allocation.
- The scaled quantity remains nonzero when rounded to nine decimals.

**Edge cases**

- [E-ACC-PINV-JE-644](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-644) through [E-ACC-PINV-JE-648](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-648) specify selection and replay. [E-ACC-PINV-JE-252](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-252) specifies the factors.

**Formula**

Signed value = allocated quantity × factor × receipt rate × receipt conversion rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Provisional account for consumption, receipt expense for release | Receipt expense for consumption, provisional account for release | Absolute scaled quantity times receipt rate and receipt conversion rate in company currency | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1576–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1576-L1604) `PurchaseInvoice.make_provisional_gl_entry`; [purchase_receipt.py L2169–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2169-L2245) `<module>`; [purchase_invoice.py L1404–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1404-L1417) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1222–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1222-L1232) `PurchaseInvoice.make_item_gl_entries`; [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [accounts_controller.py L1717–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1717) `AccountsController.get_gl_dict`; [accounts_controller.py L1742–1745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1742-L1745) `AccountsController.get_gl_dict`; [purchase_receipt.py L2248–2285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2248-L2285) `get_posted_to_replayed_factors`; [purchase_receipt.py L2480–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2480-L2507) `allocate_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`, `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-252"></a>

### E-ACC-PINV-JE-252 · Provision scaling

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Invoice · confidence high

Per order detail value remaining positive quantities and kept less remaining quantities at receipt rate times conversion. For consumption divide booked less reversed by replayed open value. For release divide posted reversed by replayed reversal unless a linked original with quantity exists. Then divide original reversed value times the smaller of unity and negative return quantity over original quantity by negated allocated value.

**Conditions**

- Per order detail value remaining positive quantities and kept less remaining quantities at receipt rate times conversion.
- For release divide posted reversed by replayed reversal unless a linked original with quantity exists.
- Then divide original reversed value times the smaller of unity and negative return quantity over original quantity by negated allocated value.

**Steps**

1. Per order detail value remaining positive quantities and kept less remaining quantities at receipt rate times conversion.
2. For consumption divide booked less reversed by replayed open value.
3. For release divide posted reversed by replayed reversal unless a linked original with quantity exists.
4. Then divide original reversed value times the smaller of unity and negative return quantity over original quantity by negated allocated value.

**Formula**

Each ratio is zero if either operand at nine places is nonpositive, else the quotient rounded to nine places.

**Evidence** [purchase_invoice.py L1594–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1594-L1604) `PurchaseInvoice.make_provisional_gl_entry`; [purchase_receipt.py L2236–2285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2236-L2285) `<module>`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_clears_the_whole_open_provision`, `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-acc-pinv-je-253"></a>

### E-ACC-PINV-JE-253 · Rejected value

`posting` · trigger `called-by:make_rejected_warehouse_gl_entry` · applies to Purchase Invoice · confidence high

Require rejected warehouse, nonzero rejected quantity and nonzero stock difference there rounded at base net precision. Otherwise return zero without posting. Debit rejected inventory against item expense for internal transfers or supplier otherwise. Use item center and project before header project. Return the posted amount only for internal transfers and zero otherwise.

**Conditions**

- Require rejected warehouse, nonzero rejected quantity and nonzero stock difference there rounded at base net precision.
- Otherwise return zero without posting.
- Debit rejected inventory against item expense for internal transfers or supplier otherwise.
- Use item center and project before header project.
- Return the posted amount only for internal transfers and zero otherwise.

**Steps**

1. Require rejected warehouse, nonzero rejected quantity and nonzero stock difference there rounded at base net precision.
2. Otherwise return zero without posting.
3. Debit rejected inventory against item expense for internal transfers or supplier otherwise.
4. Use item center and project before header project.
5. Return the posted amount only for internal transfers and zero otherwise.

**Formula**

Transaction debit = round(`rejected_amount` / `conversion_rate`, `net_amount` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Rejected inventory | Transit or supplier separately | Rounded warehouse difference | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1629–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1629-L1669) `PurchaseInvoice.make_rejected_warehouse_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`, `TestPurchaseInvoice.test_internal_transfer_invoice_with_every_unit_rejected`, `TestPurchaseInvoice.test_stock_updating_invoice_rejects_every_unit_of_a_row`, `TestPurchaseInvoice.test_return_of_a_stock_updating_invoice_that_rejected_every_unit`, `TestPurchaseInvoice.test_return_of_an_unvalued_fully_rejected_invoice`, `TestPurchaseInvoice.test_return_without_a_reference_books_both_warehouses`

---

<a id="e-acc-pinv-je-254"></a>

### E-ACC-PINV-JE-254 · Transit sign

`calculation` · trigger `called-by:get_transit_stock_value` · applies to Purchase Invoice · confidence high

Only use a populated source on an internal transfer with rejected warehouse different from source. Missing stock difference or failing these conditions yields null. Preserve a numeric zero as available.

**Conditions**

- Only use a populated source on an internal transfer with rejected warehouse different from source.
- Missing stock difference or failing these conditions yields null.

**Steps**

1. Only use a populated source on an internal transfer with rejected warehouse different from source.
2. Missing stock difference or failing these conditions yields null.
3. Preserve a numeric zero as available.

**Edge cases**

- A zero source difference is available for the transit calculation.

**Formula**

Transit value = negative source warehouse stock difference.

**Evidence** [purchase_invoice.py L1671–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1671-L1683) `PurchaseInvoice.get_transit_stock_value`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_that_rejected_everything`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-255"></a>

### E-ACC-PINV-JE-255 · Variance priority

`defaulting` · trigger `called-by:get_stock_variance_account` · applies to Purchase Invoice · confidence high

For coded Standard Cost items request the purchase price variance account. Otherwise prefer company expense, then item expense on returns if present. Next use asset or stock received-but-unbilled according to fixed asset status and finally item expense. Company fallback lookups suppress validation. Resolve valuation method from item then company. For Standard Cost use the first populated purchase price variance account in company-specific item, group and brand defaults, then the company default.

**Conditions**

- Otherwise prefer company expense, then item expense on returns if present.

**Steps**

1. For coded Standard Cost items request the purchase price variance account.
2. Otherwise prefer company expense, then item expense on returns if present.
3. Next use asset or stock received-but-unbilled according to fixed asset status and finally item expense.
4. Company fallback lookups suppress validation.

**Settings**

- Company `default_expense_account` precedes `asset_received_but_not_billed` or `stock_received_but_not_billed`.

**Refused when**

- Missing Standard Cost variance configuration requires setting an item or company variance account.

**Evidence** [purchase_invoice.py L1685–1711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1685-L1711) `PurchaseInvoice.get_stock_variance_account`; [item_standard_cost.py L388–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L388-L402) `get_purchase_price_variance_account`; [item_standard_cost.py L422–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L422-L434) `get_variance_account`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Tests cited** `TestPurchaseInvoice.test_stock_adjustment_account_fallbacks_when_default_expense_account_unset`

---

<a id="e-acc-pinv-je-256"></a>

### E-ACC-PINV-JE-256 · Expected warehouse debit

`calculation` · trigger `called-by:make_stock_adjustment_entry` · applies to Purchase Invoice · confidence high

Round quantity times conversion factor at stock quantity precision before multiplying by valuation rate. Round result at base net precision. When transit value exists replace this calculation using separately rounded transit and rejected values, adding landed cost before final rounding.

**Conditions**

- The warehouse adjustment is requested under [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Round quantity times conversion factor at stock quantity precision before multiplying by valuation rate.
- When transit value exists replace this calculation using separately rounded transit and rejected values, adding landed cost before final rounding.

**Steps**

1. Round quantity times conversion factor at stock quantity precision before multiplying by valuation rate.
2. Round result at base net precision.
3. When transit value exists replace this calculation using separately rounded transit and rejected values, adding landed cost before final rounding.

**Formula**

Transfer debit = round(round(transit value) − round(rejected value) + `landed_cost_voucher_amount`), all at base net precision.

**Evidence** [purchase_invoice.py L1713–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1731) `PurchaseInvoice.make_stock_adjustment_entry`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestPurchaseInvoice.test_invoice_qty_below_stock_qty_precision_is_valued`, `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`, `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-257"></a>

### E-ACC-PINV-JE-257 · Return variance

`posting` · trigger `called-by:make_stock_adjustment_entry` · applies to Purchase Invoice · confidence high

When there is no transit value and a stock-updating return comes from an internal supplier or names no original, the warehouse debit becomes the rounded ledger value of the accepted warehouse. Expected value is base net plus item tax plus landed cost. When a sales incoming rate exists, base net is replaced by the accepted and rejected transit amounts, each the separately rounded stock quantity times incoming rate divided by conversion factor. Compare the expected value with the accepted value plus the separately rounded rejected value, both at base net precision. Only when they differ, append one signed variance debit of the expected value less the combined ledger value on the variance account. Its counterpart field names the item expense account, but this step adds no credit row; the warehouse entry that follows may itself debit item expense. The transaction debit is the gap divided by the invoice conversion rate without rounding. Use the supplied account currency, item cost center and item project or header project.

**Conditions**

- The warehouse adjustment is requested under [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- With no transit value, stock update and a return from internal supplier or without original, replace warehouse debit with rounded accepted ledger value.
- When sales incoming rate exists substitute accepted and rejected transit amounts for base net, each rounded stock quantity times incoming rate divided by conversion factor.
- Only on rounded mismatch debit variance for the unrounded expected less combined actual value.

**Steps**

1. With no transit value, stock update and a return from internal supplier or without original, replace warehouse debit with rounded accepted ledger value.
2. Compare accepted plus separately rounded rejected value against base net plus item tax and landed cost at base net precision.
3. When sales incoming rate exists substitute accepted and rejected transit amounts for base net, each rounded stock quantity times incoming rate divided by conversion factor.
4. Only on rounded mismatch debit variance for the unrounded expected less combined actual value.

**Formula**

Stock quantity for each portion = round(qty × `conversion_factor`, `stock_qty` precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock variance account, signed | No separate credit in this step | Expected value less accepted and rejected ledger value in company currency | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1713–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1714) `PurchaseInvoice.make_stock_adjustment_entry`; [purchase_invoice.py L1733–1774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1733-L1774) `PurchaseInvoice.make_stock_adjustment_entry`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [purchase_invoice.py L1242–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1251) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1713–1718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1718) `PurchaseInvoice.make_stock_adjustment_entry`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_for_standalone_debit_note`, `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`, `TestPurchaseInvoice.test_return_of_an_internal_transfer_invoice_that_rejected_everything`, `TestPurchaseInvoice.test_return_without_a_reference_books_both_warehouses`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="e-acc-pinv-je-258"></a>

### E-ACC-PINV-JE-258 · Ordinary variance

`posting` · trigger `called-by:make_stock_adjustment_entry` · applies to Purchase Invoice · confidence high

Outside the special return branch require stock update and either available transit or truthy destination ledger value. If expected debit differs from rounded destination value debit variance against expense and replace warehouse debit with actual destination value. Otherwise retain the computed debit. Use row center, row project before header and supplied account currency. Append just one signed variance debit here. Item expense is its `against` reference. The separate warehouse entry can debit item expense. Divide the gap by invoice conversion rate without explicit rounding for the transaction debit. Pass the supplied account currency, item center and item project or header project.

**Conditions**

- The warehouse adjustment is requested under [E-ACC-PINV-JE-240](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-240).
- Outside the special return branch require stock update and either available transit or truthy destination ledger value.
- If expected debit differs from rounded destination value debit variance against expense and replace warehouse debit with actual destination value.
- Otherwise retain the computed debit.
- Use row center, row project before header and supplied account currency.

**Steps**

1. Outside the special return branch require stock update and either available transit or truthy destination ledger value.
2. If expected debit differs from rounded destination value debit variance against expense and replace warehouse debit with actual destination value.
3. Otherwise retain the computed debit.
4. Use row center, row project before header and supplied account currency.

**Formula**

`stock_adjustment_amt` = `warehouse_debit_amount` − rounded destination value.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock variance, signed | No separate credit in this step | Signed base gap and transaction quotient at invoice conversion rate | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1776–1804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1776-L1804) `PurchaseInvoice.make_stock_adjustment_entry`; [purchase_invoice.py L1242–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1242-L1251) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [purchase_invoice.py L1713–1718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1713-L1718) `PurchaseInvoice.make_stock_adjustment_entry`

**Tests cited** `TestPurchaseInvoice.test_stock_adjustment_account_fallbacks_when_default_expense_account_unset`, `TestPurchaseInvoice.test_internal_transfer_invoice_credits_transit_with_its_stock_value`

---

<a id="e-acc-pinv-je-259"></a>

### E-ACC-PINV-JE-259 · Total taxes

`posting` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

Use post-discount amounts. For Total or Valuation and Total with nonzero base, debit additions and credit other charges on the tax head against supplier with tax center. Use base amount for company-currency accounts and transaction amount otherwise.

**Conditions**

- For Total or Valuation and Total with nonzero base, debit additions and credit other charges on the tax head against supplier with tax center.
- Use base amount for company-currency accounts and transaction amount otherwise.

**Steps**

1. Use post-discount amounts.
2. For Total or Valuation and Total with nonzero base, debit additions and credit other charges on the tax head against supplier with tax center.
3. Use base amount for company-currency accounts and transaction amount otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Add tax | Other tax | Post-discount base and transaction amounts | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1806–1836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1806-L1836) `PurchaseInvoice.make_tax_gl_entries`; [accounts_controller.py L2514–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2514-L2527) `AccountsController.get_tax_amounts`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestPurchaseInvoice.test_apply_discount_on_grand_total`, `TestPurchaseInvoice.test_apply_discount_on_grand_total_with_previous_row_total_tax`

---

<a id="e-acc-pinv-je-260"></a>

### E-ACC-PINV-JE-260 · Valuation tax map

`validation` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

Only for nonopening noninternal documents collect Valuation or Valuation and Total rows with nonzero base by tax row name. Store capitalized amount or zero. Perpetual inventory additionally requires a tax cost center.

**Conditions**

- Only for nonopening noninternal documents collect Valuation or Valuation and Total rows with nonzero base by tax row name.

**Refused when**

- A missing center in perpetual accounting identifies the valuation row and category requiring one.

**Evidence** [purchase_invoice.py L1837–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1837-L1850) `PurchaseInvoice.make_tax_gl_entries`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-261"></a>

### E-ACC-PINV-JE-261 · Capitalizable share

`calculation` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

For valuation or combined categories start from nonzero discounted base negated for deductions. For item quantity charges or previous amount or total charges with `allocate_by_item_wise_tax` use the stock and asset subset of item-wise amounts by tax index or saved tax and item links. For Actual without `allocate_full_amount_to_stock_items` spread across coded items and keep only stock and asset shares. Otherwise keep full signed charge.

**Conditions**

- For item quantity charges or previous amount or total charges with `allocate_by_item_wise_tax` use the stock and asset subset of item-wise amounts by tax index or saved tax and item links.
- For Actual without `allocate_full_amount_to_stock_items` spread across coded items and keep only stock and asset shares.
- Otherwise keep full signed charge.

**Steps**

1. For valuation or combined categories start from nonzero discounted base negated for deductions.
2. For item quantity charges or previous amount or total charges with `allocate_by_item_wise_tax` use the stock and asset subset of item-wise amounts by tax index or saved tax and item links.
3. For Actual without `allocate_full_amount_to_stock_items` spread across coded items and keep only stock and asset shares.
4. Otherwise keep full signed charge.

**Formula**

Capitalized value = sum of qualifying shares when apportioned, else signed base charge.

**Evidence** [purchase_invoice.py L1810–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1810-L1812) `PurchaseInvoice.make_tax_gl_entries`; [buying_controller.py L1176–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1176-L1208) `BuyingController.get_capitalized_valuation_tax`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L1104–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1104-L1119) `BuyingController.get_item_wise_tax_amounts`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

---

<a id="e-acc-pinv-je-262"></a>

### E-ACC-PINV-JE-262 · Valuation allocation residue

`calculation` · trigger `called-by:make_tax_gl_entries` · applies to Purchase Invoice · confidence high

For spread charges weight coded rows by base net, falling back to invoice quantities if net sums to zero. Skip zero charge, no items or zero fallback sum. For nonzero weights round each share at row tax precision and give the final participating row the rounded residual.

**Conditions**

- For spread charges weight coded rows by base net, falling back to invoice quantities if net sums to zero.
- Skip zero charge, no items or zero fallback sum.

**Steps**

1. For spread charges weight coded rows by base net, falling back to invoice quantities if net sums to zero.
2. Skip zero charge, no items or zero fallback sum.
3. For nonzero weights round each share at row tax precision and give the final participating row the rounded residual.

**Formula**

Share = total charge × row basis / total basis.

**Evidence** [purchase_invoice.py L1812–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1812-L1812) `PurchaseInvoice.make_tax_gl_entries`; [buying_controller.py L1121–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1154) `<module>`; [buying_controller.py L1198–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1198-L1204) `BuyingController.get_capitalized_valuation_tax`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

---
